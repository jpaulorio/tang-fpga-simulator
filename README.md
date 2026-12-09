# Tang Nano 20K Simulator

Run Yves Robert’s *Our Own 6502, Gate by Gate* tutorial in a browser or headless. The lab covers all 23 chapters through virtual boards and standalone assembly or simulation examples.

## Credits

Yves Robert created the original tutorial, Verilog and 6502 implementation, assembly programs, testbenches, and video series. The simulator runs that work from a separate pinned checkout and preserves its MIT notice. [Original GitHub repository](https://github.com/yvesrob/6502-gate-by-gate) · [YouTube playlist](https://www.youtube.com/playlist?list=PLUe5uP3A3_Vw) · [Upstream MIT license](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/LICENSE)

**Tang Nano 20K is a Sipeed product name.** The board name and associated branding are Sipeed’s intellectual property. This is an independent simulator. [Sipeed’s board documentation](https://wiki.sipeed.com/hardware/en/tang/tang-nano-20k/nano-20k.html)

The editor bundles CodeMirror 5.65.21 under its [MIT license](lab/vendor/codemirror/LICENSE).

## Run a chapter

The default CXXRTL backend needs Python 3.9 or newer, Yosys with CXXRTL headers, and a C++20 compiler. The simulator was verified with Yosys 0.69 on macOS. The optional Icarus backend needs a C compiler and `iverilog`, `vvp` and `iverilog-vpi`. The standalone assembly and CPU ROM builds also use `ca65` and `ld65` from cc65. The launcher checks the workspace’s `.toolchain/` before looking on `PATH`.

From this project’s root, clone the tutorial and launch an example.

```sh
git clone https://github.com/yvesrob/6502-gate-by-gate.git upstream
git -C upstream switch --detach 3d38264969cea0de4ee5c6dfdd23c37ef37a5977
make simulate-gate
```

Open the localhost URL printed by Make. The switches stay pressed until clicked again. On the counter, S1 resets the count at the next rising edge and S2 holds the count. **Pause** stops at the end of the current batch and **Step 1 cycle** advances one rising and falling edge.

The browser paces **Run** against wall-clock time at 27 MHz. The stock periods for `blink`, `count` and `scan` are one second, 250 ms and 100 ms respectively. The board shows the active backend and reports when the host falls behind. The four combinational examples settle when a switch changes.

CXXRTL runs synthesizable Verilog, including edited designs, with two-state logic. Select Icarus for timed or four-state Verilog.

```sh
make simulate-count LAB_FLAGS='--backend iverilog'
```

With `--backend auto`, the launcher uses CXXRTL for targets with a clock, video or CPU adapter and for the stock clocked designs when available. The other targets use Icarus. The later adapters require CXXRTL.

| Chapter | Virtual targets |
| --- | --- |
| 1 | `gate`, `gates`, `blink` |
| 2 | `add_bits`, `add_numbers` |
| 3 | `count`, `scan` |
| 4 | `raster`, `two_clocks` |
| 5–6 | `05-screen`, `06-screen` |
| 7–9 | Standalone commands `make example-07`, `make example-08` and `make example-09` |
| 10–23 | One board per chapter, from `10-board` through `23-board` |

Run the chapter’s own Makefile from that chapter for its upstream tests or hardware build. The virtual targets live in this project’s Makefile.

### Edit and save designs

1. Use **Open design** to load a tutorial board or a saved design. Use **New design** for a starter wired to the board’s buttons and LED0.
2. Select a source or pin-constraint file under **File**. Use **Add file** to add a Verilog, SystemVerilog or include file. The editor supports syntax highlighting, bracket matching, search, undo and suggestions for project symbols, keywords and snippets. Press **Ctrl+Space** or click **Suggestions**.
3. Click **Recompile & reload** or press **Ctrl+Enter** / **Cmd+Enter**. A successful build starts a fresh simulation. If a build fails, the previous board stays available and **Go to error** opens the compiler’s source location when one is reported.
4. Use **Save** or **Ctrl+S** / **Cmd+S** to store your design under `designs/`. Saving a tutorial example creates an editable copy. **Save as…** creates another named design.

### Graphics and the 6502

**Run** and **Step 1 cycle** sit below the LEDs. For examples with video output, **Detach monitor** opens the live display in a resizable window while the simulation controls stay on the board. Click **Dock monitor** or close the window to return the display to the board.

![Chapter 23 running in the Tang Nano 20K Simulator with the virtual monitor in a separate window](docs/detached-monitor.png)

The monitor shows the live 640 × 480 raster sampled before HDMI encoding. Chapter 6’s 320 × 200 picture runs inside that raster. Chapter 4’s two LEDs use the simulated 27 MHz and 25.2 MHz clocks.

CPU chapters show the active registers, fetch and bus state, and stack where available. **Step CPU cycle** advances to the next CPU enable. **Step instruction** stops before the next opcode fetch. Set a hexadecimal breakpoint before pressing **Run**. **Inspect** reads RAM or ROM directly and shows `--` at devices and unmapped addresses.

Chapters 19–23 have a serial terminal. With the board running, **Send text** uses the selected line ending and **Send file** sends raw bytes. **Upload and run .bin at $0300** waits for the echo of each data line before starting the program. Use the keyboard capture button on chapters 21–23 to send HID input.

For chapter 23, start the board, focus the keyboard button and type `D000R`. Press Return at the memory-size and terminal-width prompts, then enter `10 PRINT 2+2` and `RUN` on separate lines. The result appears on the monitor and the serial terminal.

Chapters 16 and 23 can build their ROMs offline from the pinned files in `.toolchain/downloads/`. If that cache is unavailable, use the chapter’s `make program` recipe to stage its ROM before launching. See the [source audit](docs/audit.md) for the fixture revisions and licenses.

## Run headless

```sh
python3 -m lab inspect gate
printf '%s\n' '{"buttons":0}' '{"buttons":1}' '{"buttons":2}' '{"buttons":3}' |
  python3 -m lab headless gate
python3 -m lab serve count --chapter-dir /path/to/03-logic-that-remembers
make test
```

The headless launcher prints the selected top, the pin bindings and the initial state. It then accepts one JSON command per line. `buttons` is a bit mask with S1 at bit 0 and S2 at bit 1. `cycles` advances the clock on clocked targets. An empty object reads the current settled state. An input-only command allows one femtosecond for the design to settle. LED values are in pin order LED5 through LED0. A mapped `0` means the LED is lit, `1` means it is off, and `x` or `z` indicates unknown or high impedance.

The headless launcher also defaults to CXXRTL. Headless commands advance by the requested cycle count without wall-clock pacing. Run the acceptance checks against Icarus with `make test LAB_FLAGS='--backend iverilog'`.

Use `make test-examples` to check the later adapters. Add `LAB_FLAGS='--full'` to include the Klaus and BASIC demos.
Use `make test-workspace` to check editor compilation and saved designs.

The worker runs in a private temporary directory with a clean environment and uses the macOS sandbox by default. On systems where you supply an existing restricted offline sandbox around the invocation, use `--sandbox inherited` or `LAB_FLAGS='--sandbox inherited'`. The simulator executes the supplied HDL, so keep it inside that restricted environment.

See the [source audit](docs/audit.md), [23-chapter compatibility matrix](docs/compatibility.md) and [verification logs](docs/evidence/).
