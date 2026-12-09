"""Bind the chapter's board ports and run one offline simulation worker."""
import hashlib
import json
import os
from pathlib import Path
import re
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import time

LAB = Path(__file__).resolve().parent
ROOT = LAB.parent
MANIFEST = json.loads((LAB / "targets.json").read_text())
TARGETS = MANIFEST["targets"]
DEFAULT_BACKEND = "cxxrtl"
MAX_CYCLES = 2_000_000
CLOCK_HZ = 27_000_000
TOOL_PATH = os.pathsep.join([str(ROOT / ".toolchain/iverilog/bin"),
                            str(ROOT / ".toolchain/yosys/bin"),
                            str(ROOT / ".toolchain/cc65/bin"),
                            os.environ.get("PATH", os.defpath)])
MAX_JOB_MEMORY = 1024**3


class LabError(Exception):
    pass


def check_macos_job(process):
    """macOS does not provide a usable RLIMIT_AS. Sample the process group."""
    import ctypes

    proc = ctypes.CDLL("/usr/lib/libproc.dylib")
    process_ids = (ctypes.c_int * 64)()
    proc_pgrp_only = 2
    size = proc.proc_listpids(proc_pgrp_only, process.pid, process_ids, ctypes.sizeof(process_ids))
    if size >= ctypes.sizeof(process_ids):
        raise LabError("The simulator job exceeded its process limit")
    memory = 0
    for pid in process_ids[:size // ctypes.sizeof(ctypes.c_int)]:
        # rusage_info_v0 has a 16-byte UUID followed by ten uint64_t fields.
        usage = (ctypes.c_uint64 * 12)()
        if pid and proc.proc_pid_rusage(pid, 0, usage) == 0:
            memory += usage[9]  # ri_phys_footprint
    if memory > MAX_JOB_MEMORY:
        raise LabError("The simulator job exceeded its memory limit")


def design_sources(target, chapter):
    spec = TARGETS[target]
    sources = [chapter / name for name in spec["sources"]]
    if "model" in spec:
        sources.insert(0, LAB / "models" / spec["model"])
    return sources


def source_text(path, edits):
    return edits[path.name] if path.name in edits else path.read_text()


def bind(target, chapter, edits):
    spec = TARGETS[target]
    sources = design_sources(target, chapter)
    original_names = {source.name for source in sources}
    sources.extend(chapter / name for name in edits if Path(name).suffix in {".v", ".sv"}
                   and name not in original_names)
    rtl = re.sub(r"/\*.*?\*/|//[^\n]*", "", source_text(sources[0], edits), flags=re.S)
    top = re.search(rf"\bmodule\s+{spec['top']}\s*\((.*?)\);", rtl, flags=re.S)
    if not top:
        raise LabError(f"{sources[0].name} must declare the ANSI-style top {spec['top']}")
    ports = {}
    for declaration in top[1].split(","):
        match = re.fullmatch(r"\s*(input|output)\s+(?:(?:wire|reg)\s+)?(?:\[(\d+)\s*:\s*0\]\s*)?(\w+)\s*", declaration)
        if not match or match[3] in ports:
            raise LabError(f"Unsupported or duplicate port declaration {declaration.strip()!r}")
        ports[match[3]] = (match[1], int(match[2]) + 1 if match[2] is not None else None)

    pins = {name: str(number) for name, number in spec.get("pins", {}).items()}
    if not pins:
        constraints = source_text(chapter / spec.get("constraints", f"{target}.cst"), edits)
        for name, number in re.findall(r'(?m)^\s*IO_LOC\s+"([^"]+)"\s+(\d+)\s*;', constraints):
            if name in pins or number in pins.values():
                raise LabError(f"Conflicting constraints for {name} on pin {number}")
            pins[name] = number

    rows, connections, instances, verify = [], [], [], []
    uart_tx = "1'b1"
    used_leds = set()
    used_ports = set()
    for name, (direction, width) in ports.items():
        instances.append(f".{name}(pin_{name})")
        verify.append(f'"{name}:{width or 1}"')
        vector = f"[{width - 1}:0] " if width is not None else ""
        connections.append(f"wire {vector}pin_{name};")
        for bit in range(width or 1):
            label = f"{name}[{bit}]" if width is not None else name
            used_ports.add(label)
            number = pins.get(label)
            binding = MANIFEST["board"].get(number)
            if not binding or direction != binding["direction"]:
                raise LabError(f"{label} needs a supported {direction} pin, got {number or 'no mapping'}")
            signal_name = "pin_" + label
            control = binding["control"]
            if control == "clock":
                connections.append(f"assign {signal_name} = clk;")
            elif control == "UART RX":
                connections.append(f"assign {signal_name} = uartrx;")
            elif control == "Keyboard RX":
                connections.append(f"assign {signal_name} = keyboardrx;")
            elif control == "UART TX":
                uart_tx = signal_name
            elif direction == "input":
                connections.append(f"assign {signal_name} = buttons[{int(control[1]) - 1}];")
            elif control.startswith("LED"):
                index = int(control[3:])
                connections.append(f"assign leds[{index}] = {signal_name};")
                used_leds.add(index)
            rows.append({"port": label, "pin": int(number), **binding})
    if set(pins) != used_ports:
        raise LabError(f"Constraints name missing DUT ports {', '.join(sorted(set(pins) - used_ports))}")
    markers = {
        "TOP": spec["top"], "CONNECTIONS": "\n    ".join(connections),
        "PORTS": ", ".join(instances), "VERIFY": ", ".join(verify), "UARTTX": uart_tx,
    }
    return sources, markers, rows, used_leds


def sandbox_prefix(mode, scratch, worker=False):
    if mode == "inherited":
        return []
    if sys.platform != "darwin":
        raise LabError("Use --sandbox inherited inside an existing offline OS sandbox on this platform")
    scratch_rule = f"(subpath {json.dumps(str(scratch.resolve()))})"
    tools = {str((ROOT / ".toolchain/iverilog").resolve()),
             str(Path(sys.executable).resolve().parent.parent)}
    for name in ("iverilog", "iverilog-vpi", "vvp", "yosys", "ca65", "ld65"):
        if executable := shutil.which(name, path=TOOL_PATH):
            tools.add(str(Path(executable).resolve().parent.parent))
    tool_rules = " ".join(f"(subpath {json.dumps(path)})" for path in sorted(tools))
    worker_rule = "(deny process-fork)" if worker else ""
    profile = f"""
        (version 1)
        (allow default)
        (deny network*)
        {worker_rule}
        (deny file-read* (subpath "/Users") (subpath "/Volumes") (subpath "/dev"))
        (allow file-read* {tool_rules} {scratch_rule}
            (literal "/dev/null") (literal "/dev/urandom"))
        (deny file-write*)
        (allow file-write* {scratch_rule} (literal "/dev/null"))
    """
    return ["/usr/bin/sandbox-exec", "-p", profile]


class Simulator:
    def __init__(self, target, chapter=None, sandbox="auto", backend=DEFAULT_BACKEND, edits=None):
        self.target = target
        self.chapter = Path(chapter or ROOT / "upstream" / TARGETS[target]["chapter"]).resolve()
        self.sandbox = sandbox
        self.requested_backend = backend
        self.edits = dict(edits or {})
        self.process = None
        self.directory = None
        self.pending = bytearray()

    def __enter__(self):
        try:
            return self.start()
        except BaseException:
            self.close()
            raise

    def __exit__(self, *_):
        self.close()

    def start(self):
        self.spec = TARGETS[self.target]
        sources, markers, self.ports, used_leds = bind(self.target, self.chapter, self.edits)
        self.clocked = any(row["control"] == "clock" for row in self.ports)
        self.button_mask = sum(1 << (int(row["control"][1]) - 1) for row in self.ports if row["control"] in ("S1", "S2"))
        self.directory = tempfile.TemporaryDirectory(prefix="tang-lab-")
        self.scratch = Path(self.directory.name).resolve()
        self.env = {"PATH": TOOL_PATH, "HOME": str(self.scratch), "TMPDIR": str(self.scratch), "LC_ALL": "C"}
        shutil.copyfile(LAB / "limits.py", self.scratch / "limits.py")
        for name in self.spec.get("assets", []):
            if name == "rom.hex" and self.spec.get("build_rom") and not (self.chapter / name).exists():
                self.build_rom()
            elif name in self.edits:
                (self.scratch / name).write_text(self.edits[name])
            else:
                shutil.copyfile(self.chapter / name, self.scratch / name)
        for name, contents in self.edits.items():
            if Path(name).suffix in {".vh", ".svh"}:
                (self.scratch / name).write_text(contents)
        source_digest = hashlib.sha256()
        for source in sources:
            contents = self.edits[source.name].encode() if source.name in self.edits else source.read_bytes()
            (self.scratch / source.name).write_bytes(contents)
            source_digest.update(hashlib.sha256(contents).digest())
        stock_digest = TARGETS[self.target].get("cxxrtl_sources_sha256")
        self.backend = self.requested_backend
        compiled_only = any(self.spec.get(capability) for capability in ("pll", "video", "cpu"))
        if self.backend == "auto":
            stock_compiled = (source_digest.hexdigest() == stock_digest
                              and shutil.which("yosys", path=TOOL_PATH))
            self.backend = "cxxrtl" if compiled_only or stock_compiled else "iverilog"
        if compiled_only and self.backend != "cxxrtl":
            raise LabError(f"{self.target} uses the CXXRTL board adapter")
        names = [source.name for source in sources]
        try:
            command = self.build_worker(names, markers, used_leds)
        except (LabError, OSError) as error:
            if compiled_only or self.requested_backend != "auto" or self.backend != "cxxrtl":
                raise
            print(f"Compiled simulation unavailable. Using Icarus. {error}", file=sys.stderr)
            self.backend = "iverilog"
            command = self.build_worker(names, markers, used_leds)
        with (self.scratch / "worker.log").open("wb") as log:
            self.process = self.spawn(command, worker=True,
                                      stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=log)
        self.seq = 0
        self.state = self.receive()
        return self

    def build_rom(self):
        for pattern in ("*.s", "*.cfg", "Makefile"):
            for source in self.chapter.glob(pattern):
                shutil.copyfile(source, self.scratch / source.name)
        shutil.copytree(self.chapter / "tools", self.scratch / "tools")
        if self.spec["cpu"] == 16:
            self.stage_fixture("6502_functional_test.bin",
                               "fa12bfc761e6f9057e4cc01a665a7b800ff01ae91f598af1e39a1201d01953fd")
        else:
            self.stage_fixture("msbasic.tar.gz",
                               "e7cdaa8ecdbaf592d2b16b5ca10246ffdc2476052f0af69a9629ea32a056967b")
            (self.scratch / "build/msbasic").mkdir(parents=True)
            self.compile(["tar", "-xf", "msbasic.tar.gz", "-C", "build/msbasic", "--strip-components", "1"])
        self.compile(["make", "program"])

    def stage_fixture(self, name, digest):
        fixture = ROOT / ".toolchain/downloads" / name
        if not fixture.is_file():
            raise LabError(f"Stage {name} in {fixture.parent} or build rom.hex in {self.chapter}")
        data = fixture.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise LabError(f"Checksum mismatch for {fixture}")
        (self.scratch / name).write_bytes(data)

    def build_worker(self, sources, markers, used_leds):
        native = self.backend == "cxxrtl"
        wrapper = (LAB / ("compiled.v.in" if native else "wrapper.v.in")).read_text()
        unused_level = "0" if native else "z"
        connections = [markers["CONNECTIONS"], *(
            f"assign leds[{index}] = 1'b{unused_level};"
            for index in range(6) if index not in used_leds)]
        for marker, value in {**markers, "CONNECTIONS": "\n    ".join(connections)}.items():
            wrapper = wrapper.replace(f"@{marker}@", value)
        (self.scratch / "wrapper.v").write_text(wrapper)
        if native:
            return self.build_compiled(sources, used_leds)
        shutil.copyfile(LAB / "bridge.c", self.scratch / "bridge.c")
        self.compile(["iverilog-vpi", "bridge.c"])
        self.compile(["iverilog", "-g2012", "-s", "tang_lab", "-o", "board.vvp",
                      "wrapper.v", *sources])
        return ["vvp", "-M.", "-mbridge", "board.vvp"]

    def build_compiled(self, sources, used_leds):
        yosys = shutil.which("yosys", path=TOOL_PATH)
        if not yosys:
            raise LabError("Compiled simulation requires Yosys on PATH")
        runtime = (Path(yosys).resolve().parent.parent / "share/yosys/include/backends/cxxrtl/runtime")
        if not (runtime / "cxxrtl/cxxrtl.h").is_file():
            data = self.compile(["yosys-config", "--datdir"]).strip()
            runtime = Path(data) / "include/backends/cxxrtl/runtime"
        if not (runtime / "cxxrtl/cxxrtl.h").is_file():
            raise LabError("Yosys CXXRTL headers were not found")
        adapters = []
        define = [f"-DLAB_CLOCK_HZ={self.spec.get('clock_hz', CLOCK_HZ)}"]
        if self.spec.get("pll"):
            shutil.copyfile(LAB / "models/gowin_video.v", self.scratch / "gowin_video.v")
            sources = [*sources, "gowin_video.v"]
            adapters.extend(["select -assert-count 1 w:dut.pixel_clk",
                             "expose -input w:dut.pixel_clk", "rename dut.pixel_clk pixelclk"])
            define.append("-DLAB_PLL")
        if video := self.spec.get("video"):
            suffix = "_delayed" if video == "delayed" else ""
            signals = {color: color for color in ("red", "green", "blue")}
            signals.update({name: name + suffix for name in ("visible", "hsync", "vsync")})
            adapters.extend(f"rename -output dut.{wire} {port}" for port, wire in signals.items())
            shutil.copyfile(LAB / "monitor.hpp", self.scratch / "monitor.hpp")
            define.append("-DLAB_VIDEO")
        if chapter := self.spec.get("cpu"):
            prefix = "dut.our_computer.processor."
            signals = {"cpuenable": "dut.step"}
            signals.update({f"cpu{name.replace('_', '')}": prefix + name for name in
                            ("pc", "a", "state", "address", "write", "data_in", "data_out",
                             "reset", "carry", "zero", "overflow", "negative")})
            if chapter >= 11:
                signals.update({f"cpu{name}": prefix + name for name in ("x", "y")})
            if chapter >= 12:
                signals["cpudecimal"] = prefix + "decimal"
            if chapter >= 14:
                signals["cpus"] = prefix + "s"
            if chapter >= 15:
                signals["cpuasking"] = prefix + "asking"
                signals["cpuinterrupt"] = prefix + "interrupt_disable"
            adapters.extend(f"rename -output {wire} {port}" for port, wire in signals.items())
            define.append(f"-DLAB_CPU={chapter}")
        if self.spec.get("uart"):
            shutil.copyfile(LAB / "serial.hpp", self.scratch / "serial.hpp")
            define.append("-DLAB_UART")
        if gap := self.spec.get("keyboard_gap_ms"):
            define.append(f"-DLAB_KEYBOARD={gap}")
        script = ["read_verilog -sv wrapper.v " + " ".join(sources), "hierarchy -check -top tang_lab"]
        if adapters:
            script.extend(["proc", "flatten -noscopeinfo", "select -module tang_lab", *adapters,
                           "select -clear", "opt -purge"])
        script.append("write_cxxrtl -O6 -g0 board.cc")
        self.compile(["yosys", "-Qq", "-p", "; ".join(script)])
        shutil.copyfile(LAB / "compiled.cpp", self.scratch / "compiled.cpp")
        self.compile(["c++", "-std=c++20", "-O3", "-DNDEBUG", *define, "-isystem", str(runtime),
                      "compiled.cpp", "-o", "compiled-board"])
        return [str(self.scratch / "compiled-board"), str(sum(1 << index for index in used_leds))]

    def spawn(self, command, worker=False, **streams):
        tool = shutil.which(command[0], path=TOOL_PATH)
        if not tool:
            raise LabError(f"{command[0]} is required on PATH")
        prefix = sandbox_prefix(self.sandbox, self.scratch, worker)
        return subprocess.Popen([*prefix, sys.executable, str(self.scratch / "limits.py"),
                                 tool, *command[1:]], cwd=self.scratch, env=self.env,
                                start_new_session=True, **streams)

    def compile(self, command):
        path = self.scratch / "build.log"
        with path.open("wb") as log:
            job = self.spawn(command, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
            deadline = time.monotonic() + 30
            try:
                while True:
                    try:
                        status = job.wait(timeout=min(1, max(0, deadline - time.monotonic())))
                        break
                    except subprocess.TimeoutExpired:
                        if time.monotonic() >= deadline:
                            raise LabError(f"{command[0]} timed out")
                        self.check_job(job)
            except BaseException:
                stop(job)
                raise
        output = path.read_bytes()[:4096].decode(errors="replace")
        if status or re.search(r"warning: Port .*expects", output):
            raise LabError(f"{command[0]} failed or found a port mismatch\n{output}")
        return output

    def receive(self):
        fd = self.process.stdout.fileno()
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            while b"\n" in self.pending:
                line, _, self.pending = self.pending.partition(b"\n")
                if line.startswith(b"LAB {"):
                    state = json.loads(line[4:])
                    state["sequence"] = self.seq
                    return state
            timeout = min(1, max(0, deadline - time.monotonic()))
            ready, _, _ = select.select([fd], [], [], timeout)
            if not ready:
                self.check_job(self.process)
                continue
            chunk = os.read(fd, 4096)
            if not chunk:
                error = (self.scratch / "worker.log").read_bytes()[:4096].decode(errors="replace")
                raise LabError(f"Simulator stopped before producing a sample\n{error}")
            self.pending.extend(chunk)
            if len(self.pending) > 16384:
                raise LabError("Simulator emitted an oversized message")
        raise LabError("Simulator sample timed out")

    def check_job(self, process):
        if sys.platform == "darwin" and self.sandbox == "auto":
            check_macos_job(process)

    def action(self, cycles=0, buttons=None, cpu_step=None, breakpoint=None, peek=None,
               serial="", reports=None):
        if type(cycles) is not int or not 0 <= cycles <= MAX_CYCLES:
            raise LabError(f"Cycles must be an integer from 0 to {MAX_CYCLES}")
        if cycles and not self.clocked:
            raise LabError("This target has no board clock")
        if buttons is None:
            buttons = self.state["buttons"]
        if type(buttons) is not int or not 0 <= buttons <= 3 or buttons & ~self.button_mask:
            raise LabError("Button mask refers to an unconnected button")
        if cpu_step is not None:
            if not self.spec.get("cpu") or cpu_step not in ("cycle", "instruction") or cycles:
                raise LabError("CPU step requires a CPU target and no board cycles")
            cycles = MAX_CYCLES
        for value in (breakpoint, peek):
            if value is not None and (not self.spec.get("cpu") or type(value) is not int
                                      or not 0 <= value <= 65535):
                raise LabError("Use a 16-bit address on a CPU target")
        if not isinstance(serial, str) or len(serial) > 2048 or not re.fullmatch(r"(?:[0-9a-fA-F]{2})*", serial):
            raise LabError("UART input must be up to 1024 hex-encoded bytes")
        if serial and not self.spec.get("uart"):
            raise LabError("This board has no UART")
        if reports is not None:
            if not self.spec.get("keyboard_gap_ms") or not isinstance(reports, str) or len(reports) > 512 or not re.fullmatch(r"(?:[0-9a-fA-F]{16})+", reports):
                raise LabError("Keyboard input must contain up to 32 hex-encoded eight-byte HID reports")
        if not cycles and buttons == self.state["buttons"] and peek is None and not serial and not reports:
            return self.state
        command = f"{cycles} {buttons}"
        if self.backend == "cxxrtl":
            mode = {"cycle": 1, "instruction": 2}.get(cpu_step, 0)
            address = lambda value: -1 if value is None else value
            command += f" {mode} {address(breakpoint)} {address(peek)} {serial or '-'} {reports or '-'}"
        try:
            self.process.stdin.write(f"{command}\n".encode())
            self.process.stdin.flush()
            self.seq += 1
            self.state = self.receive()
            return self.state
        except (OSError, LabError, ValueError):
            stop(self.process)
            raise

    def info(self):
        hz = self.spec.get("clock_hz", CLOCK_HZ)
        return {"target": self.target, "top": TARGETS[self.target]["top"], "clocked": self.clocked,
                "backend": self.backend, "clock_hz": hz if self.clocked else 0,
                "browser_batch_cycles": hz // 50 if self.backend == "cxxrtl" else 25_000,
                "monitor": {"width": 640, "height": 480} if self.spec.get("video") else None,
                "cpu": self.spec.get("cpu"), "uart": bool(self.spec.get("uart")),
                "keyboard": bool(self.spec.get("keyboard_gap_ms")),
                "buttons": TARGETS[self.target]["buttons"], "ports": self.ports, "state": self.state}

    def frame(self):
        if not self.state.get("frames"):
            return None
        return (self.scratch / "monitor.rgba").read_bytes()

    def close(self):
        if self.process is not None:
            stop(self.process)
            self.process.stdin.close()
            self.process.stdout.close()
            self.process = None
        if self.directory is not None:
            self.directory.cleanup()
            self.directory = None


def stop(process):
    if process.poll() is None:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.wait()
