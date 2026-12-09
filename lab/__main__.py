import argparse
import json
import signal
import subprocess
import sys

from .simulator import DEFAULT_BACKEND, LabError, Simulator, TARGETS


def stop_on_signal(_signal, _frame):
    raise KeyboardInterrupt


def main():
    parser = argparse.ArgumentParser(description="Run tutorial Verilog on a virtual Tang Nano 20K")
    parser.add_argument("mode", choices=("inspect", "headless", "serve"))
    parser.add_argument("target", choices=TARGETS)
    parser.add_argument("--chapter-dir", help="Path to the chapter containing your Verilog")
    parser.add_argument("--sandbox", choices=("auto", "inherited"), default="auto",
                        help="Use inherited inside an existing restricted offline environment")
    parser.add_argument("--port", type=int, default=0, help="Loopback port for serve")
    parser.add_argument("--backend", choices=("auto", "iverilog", "cxxrtl"),
                        default=DEFAULT_BACKEND, help="Simulation backend (default: %(default)s)")
    args = parser.parse_args()

    signal.signal(signal.SIGTERM, stop_on_signal)
    try:
        with Simulator(args.target, args.chapter_dir, args.sandbox, args.backend) as simulator:
            if args.mode == "serve":
                from .server import serve
                serve(simulator, args.port)
            else:
                print(json.dumps(simulator.info()), flush=True)
                if args.mode == "headless":
                    for line in sys.stdin:
                        action = json.loads(line)
                        if not isinstance(action, dict) or set(action) - {"cycles", "buttons", "cpu_step", "breakpoint", "peek", "serial", "reports"}:
                            raise LabError("Use a JSON object with supported board commands")
                        print(json.dumps(simulator.action(**action)), flush=True)
    except (LabError, OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")
    except KeyboardInterrupt:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
