# Tang Nano 20K compatibility matrix

Source revision `3d38264969cea0de4ee5c6dfdd23c37ef37a5977`. Working directory for compilation is the chapter folder. Upstream test recipes run VVP from their chapter’s `build` subdirectory. The command lines below are Make dry runs with default inputs. Virtual-board status is documented separately from upstream simulation coverage.

| Chapter | 20K board targets | Test / assembly entries | Virtual board |
|---|---|---|---|
| [01-box-of-gates](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/01-box-of-gates/Makefile) | `blink`, `gate`, `gates` | — | Supported (M1) |
| [02-logic-that-computes](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/02-logic-that-computes/Makefile) | `add_bits`, `add_numbers` | `test-gates`, `test-half_adder`, `test-full_adder`, `test-adder8` | Supported (M1) |
| [03-logic-that-remembers](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/03-logic-that-remembers/Makefile) | `count`, `scan` | `test-flipflop`, `test-swap`, `test-register`, `test-counter`, `test-timer`, `test-scanner` | Supported (M1) |
| [04-how-a-screen-is-drawn](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/04-how-a-screen-is-drawn/Makefile) | `two_clocks` | `test-raster`, `test-pattern`, `test-frame` | `raster`, `two_clocks` |
| [05-driving-an-hdmi-screen](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/05-driving-an-hdmi-screen/Makefile) | `screen` | `test-tmds`, `test-screen` | `05-screen` |
| [06-320-by-200](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/06-320-by-200/Makefile) | `screen` | `test-palette`, `test-memory`, `test-frame`, `picture`, `palette`, `title`, `photo` | `06-screen` |
| [07-what-a-processor-really-does](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/07-what-a-processor-really-does/Makefile) | — | `program`, `check`, `listing`, `disassembly` | `make example-07` |
| [08-memory-the-bus-and-the-first-fetch](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/08-memory-the-bus-and-the-first-fetch/Makefile) | — | `test-rom`, `test-ram`, `test-computer` | `make example-08` |
| [09-the-alu](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/09-the-alu/Makefile) | — | `test-alu`, `test-rom`, `test-ram`, `test-computer` | `make example-09` |
| [10-first-instructions](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/10-first-instructions/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-ports`, `test-board` | `10-board` |
| [11-addressing-modes](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/11-addressing-modes/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-modes`, `test-ports`, `test-board` | `11-board` |
| [12-arithmetic-compares-and-decimal-mode](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/12-arithmetic-compares-and-decimal-mode/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-modes`, `test-arithmetic`, `test-ports`, `test-board` | `12-board` |
| [13-branches-and-loops](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/13-branches-and-loops/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-modes`, `test-arithmetic`, `test-branches`, `test-ports`, `test-board` | `13-board` |
| [14-the-stack-and-subroutines](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/14-the-stack-and-subroutines/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-ports`, `test-board` | `14-board` |
| [15-reset-and-interrupts](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/15-reset-and-interrupts/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `15-board` |
| [16-is-it-really-a-6502](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/16-is-it-really-a-6502/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `16-board` |
| [17-the-processor-draws](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/17-the-processor-draws/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-frame`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `17-board` |
| [18-letters-made-of-pixels](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/18-letters-made-of-pixels/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-computer`, `test-frame`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `18-board` |
| [19-talking-to-your-computer](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/19-talking-to-your-computer/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-serial`, `test-computer`, `test-frame`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `19-board` |
| [20-our-own-monitor](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/20-our-own-monitor/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-serial`, `test-computer`, `test-frame`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `20-board` |
| [21-a-real-usb-keyboard](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/21-a-real-usb-keyboard/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-serial`, `test-queue`, `test-computer`, `test-frame`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `21-board` |
| [22-from-key-codes-to-characters](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/22-from-key-codes-to-characters/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-serial`, `test-queue`, `test-computer`, `test-cursor`, `test-frame`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `22-board` |
| [23-running-the-basic-bill-gates-wrote](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/23-running-the-basic-bill-gates-wrote/Makefile) | `board` | `test-alu`, `test-rom`, `test-ram`, `test-serial`, `test-queue`, `test-computer`, `test-keyboard`, `test-frame`, `test-modes`, `test-arithmetic`, `test-branches`, `test-stack`, `test-interrupts`, `test-ports`, `test-board` | `23-board` |

## Clock, reset and probe notes

| Targets | Clock and reset | Simulation signals |
|---|---|---|
| 01 `gate`, `gates`; 02 `add_bits`, `add_numbers` | Combinational | Top button inputs and active-low LED outputs |
| 01 `blink` | 27 MHz, initial register state, `ONE_SECOND=27000000` | `clk`, `led`, internal `ticks` and `on` |
| 03 `count`, `scan` | 27 MHz, divider periods 6,750,000 and 2,700,000. S1 resets `count`, and S2 inhibits its enable. | `step_timer.pulse`, `step_counter.count` or `light_scanner.light` |
| 04 `two_clocks` | 27 MHz and 25.2 MHz, both counted to one simulated second | `crystal_second`, `pixel_second`, two LED outputs |
| 05–06 `screen` | 27 MHz input, `rPLL` at 126 MHz and `CLKDIV` at 25.2 MHz. PLL lock releases divider and serializers. | Encoder RGB, sync and visible inputs. Three `OSER10` instances and four `TLVDS_OBUF` pairs. |
| 10–14 `board` | 27 MHz and one CPU step per 540,000 ticks by default. S1 resets the CPU. | `step`, `our_computer.processor` and the computer bus |
| 15–16 `board` | 27 MHz. Chapter 15 uses period 540,000, and chapter 16 uses period 2. S1 resets the CPU and S2 drives NMI. | CPU step and bus, interrupt state and LED writes |
| 17–23 `board` | 27 MHz input into 126 MHz and 25.2 MHz PLL outputs. The CPU steps every two pixel-clock ticks. S1 resets and S2 drives NMI. | `step`, `our_computer.processor`, pixel RGB and aligned sync, plus UART for 19–23 and keyboard RX for 21–23 |

The hardware recipes use GW2AR-LV18QN88C8/I7, family GW2A-18C, and the per-target CST listed below. Their nextpnr frequency is 27 MHz for chapters 1–16 where a board target exists, and 25.2 MHz for chapters 17–23. The applicable recipes call `flash-<target>` for volatile programming and `keep-<target>` to program flash. Testbench clock overrides and fixture paths appear in the named upstream source files.

## Per-chapter source and recipe details

### 01-box-of-gates

The chapter has no HDL include files. The chapter has no checked-in ROM, fixture or raster files.

**`blink`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/01-box-of-gates/blink.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/01-box-of-gates/blink.cst)

Top `top` with `input wire clk`, `output wire led`. Top parameters are `parameter ONE_SECOND = 27_000_000`.
Package pin assignments are `clk → 4`, `led → 15`.

```sh
yosys -q -p "read_verilog blink.v; synth_gowin -top top -json build/blink.json"
```

**`gate`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/01-box-of-gates/gate.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/01-box-of-gates/gate.cst)

Top `top` with `input wire btn1`, `input wire btn2`, `output wire led`. The top declares no parameters.
Package pin assignments are `btn1 → 88`, `btn2 → 87`, `led → 15`.

```sh
yosys -q -p "read_verilog gate.v; synth_gowin -top top -json build/gate.json"
```

**`gates`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/01-box-of-gates/gates.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/01-box-of-gates/gates.cst)

Top `top` with `input wire btn1`, `input wire btn2`, `output wire [5:0] led`. The top declares no parameters.
Package pin assignments are `btn1 → 88`, `btn2 → 87`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
yosys -q -p "read_verilog gates.v; synth_gowin -top top -json build/gates.json"
```

### 02-logic-that-computes

The chapter has no HDL include files. The chapter has no checked-in ROM, fixture or raster files.

**`add_bits`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/02-logic-that-computes/add_bits.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/02-logic-that-computes/add_bits.cst)

Top `top` with `input wire btn1`, `input wire btn2`, `output wire [5:0] led`. The top declares no parameters.
Package pin assignments are `btn1 → 88`, `btn2 → 87`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
yosys -q -p "read_verilog add_bits.v gates.v half_adder.v full_adder.v adder8.v; synth_gowin -top top -json build/add_bits.json"
```

**`add_numbers`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/02-logic-that-computes/add_numbers.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/02-logic-that-computes/add_numbers.cst)

Top `top` with `input wire btn1`, `input wire btn2`, `output wire [5:0] led`. Top parameters are `parameter FIRST  = 23`, `parameter SECOND = 19`.
Package pin assignments are `btn1 → 88`, `btn2 → 87`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
yosys -q -p "read_verilog add_numbers.v gates.v half_adder.v full_adder.v adder8.v; synth_gowin -top top -json build/add_numbers.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s gates_tb -o build/gates_tb.vvp gates_tb.v gates.v half_adder.v full_adder.v adder8.v
cd build && vvp gates_tb.vvp
mkdir -p build
iverilog -s half_adder_tb -o build/half_adder_tb.vvp half_adder_tb.v gates.v half_adder.v full_adder.v adder8.v
cd build && vvp half_adder_tb.vvp
mkdir -p build
iverilog -s full_adder_tb -o build/full_adder_tb.vvp full_adder_tb.v gates.v half_adder.v full_adder.v adder8.v
cd build && vvp full_adder_tb.vvp
mkdir -p build
iverilog -s adder8_tb -o build/adder8_tb.vvp adder8_tb.v gates.v half_adder.v full_adder.v adder8.v
cd build && vvp adder8_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-gates` | `gates_tb.vcd` | `PASS: gates, 4 rows checked` |
| `test-half_adder` | `half_adder_tb.vcd` | `PASS: half_adder, 4 additions checked` |
| `test-full_adder` | `full_adder_tb.vcd` | `PASS: full_adder, 8 additions checked` |
| `test-adder8` | `adder8_tb.vcd` | `PASS: adder8, %0d additions checked` |

### 03-logic-that-remembers

The chapter has no HDL include files. The chapter has no checked-in ROM, fixture or raster files.

**`count`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/03-logic-that-remembers/count.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/03-logic-that-remembers/count.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `output wire [5:0] led`. The top declares no parameters.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
yosys -q -p "read_verilog count.v flipflop.v swap.v register.v counter.v timer.v scanner.v; synth_gowin -top top -json build/count.json"
```

**`scan`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/03-logic-that-remembers/scan.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/03-logic-that-remembers/scan.cst)

Top `top` with `input wire clk`, `output wire [5:0] led`. The top declares no parameters.
Package pin assignments are `clk → 4`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
yosys -q -p "read_verilog scan.v flipflop.v swap.v register.v counter.v timer.v scanner.v; synth_gowin -top top -json build/scan.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s flipflop_tb -o build/flipflop_tb.vvp flipflop_tb.v flipflop.v swap.v register.v counter.v timer.v scanner.v
cd build && vvp flipflop_tb.vvp
mkdir -p build
iverilog -s swap_tb -o build/swap_tb.vvp swap_tb.v flipflop.v swap.v register.v counter.v timer.v scanner.v
cd build && vvp swap_tb.vvp
mkdir -p build
iverilog -s register_tb -o build/register_tb.vvp register_tb.v flipflop.v swap.v register.v counter.v timer.v scanner.v
cd build && vvp register_tb.vvp
mkdir -p build
iverilog -s counter_tb -o build/counter_tb.vvp counter_tb.v flipflop.v swap.v register.v counter.v timer.v scanner.v
cd build && vvp counter_tb.vvp
mkdir -p build
iverilog -s timer_tb -o build/timer_tb.vvp timer_tb.v flipflop.v swap.v register.v counter.v timer.v scanner.v
cd build && vvp timer_tb.vvp
mkdir -p build
iverilog -s scanner_tb -o build/scanner_tb.vvp scanner_tb.v flipflop.v swap.v register.v counter.v timer.v scanner.v
cd build && vvp scanner_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-flipflop` | `flipflop_tb.vcd` | `PASS: flipflop, 6 checks` |
| `test-swap` | `swap_tb.vcd` | `PASS: swap, 5 checks` |
| `test-register` | `register_tb.vcd` | `PASS: register, 7 checks` |
| `test-counter` | `counter_tb.vcd` | `PASS: counter, %0d checks` |
| `test-timer` | `timer_tb.vcd` | `PASS: timer, %0d pulses in %0d ticks, 5 ticks apart` |
| `test-scanner` | `scanner_tb.vcd` | `PASS: scanner, %0d checks` |

### 04-how-a-screen-is-drawn

The chapter has no HDL include files. The chapter has no checked-in ROM, fixture or raster files.

**`two_clocks`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/04-how-a-screen-is-drawn/two_clocks.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/04-how-a-screen-is-drawn/two_clocks.cst)

Top `top` with `input wire clk`, `output wire [5:0] led`. The top declares no parameters.
Package pin assignments are `clk → 4`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
yosys -q -p "read_verilog two_clocks.v raster.v pattern.v timer.v pll.v; synth_gowin -top top -json build/two_clocks.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s raster_tb -o build/raster_tb.vvp raster_tb.v raster.v pattern.v timer.v pll.v
cd build && vvp raster_tb.vvp
mkdir -p build
iverilog -s pattern_tb -o build/pattern_tb.vvp pattern_tb.v raster.v pattern.v timer.v pll.v
cd build && vvp pattern_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v raster.v pattern.v timer.v pll.v
cd build && vvp frame_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-raster` | `raster_tb.vcd` | `PASS: raster, %0d lines and %0d frames checked` |
| `test-pattern` | `pattern_tb.vcd` | `PASS: pattern, %0d places checked` |
| `test-frame` | `frame.bmp` | `PASS: frame, one picture of 640 x 480` |

### 05-driving-an-hdmi-screen

The chapter has no HDL include files. The chapter has no checked-in ROM, fixture or raster files.

**`screen`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/05-driving-an-hdmi-screen/screen.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/05-driving-an-hdmi-screen/screen.cst)

Top `top` with `input wire clk`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. The top declares no parameters.
Package pin assignments are `clk → 4`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
yosys -q -p "read_verilog screen.v raster.v pattern.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/screen.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s tmds_tb -o build/tmds_tb.vvp tmds_tb.v raster.v pattern.v tmds.v serializer.v pll.v
cd build && vvp tmds_tb.vvp
mkdir -p build
iverilog -s screen_tb -o build/screen_tb.vvp screen_tb.v raster.v pattern.v tmds.v serializer.v pll.v
cd build && vvp screen_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-tmds` | `tmds_tb.vcd` | `PASS: tmds, %0d codes checked` |
| `test-screen` | `decoded.bmp` | `PASS: screen, one picture of 640 x 480 found back from the codes` |

### 06-320-by-200

The chapter has no HDL include files. ROM, fixture and raster files at checkout are `bitmap.hex`, `colors.hex`, `palette-c64.hex`, `palette-modern.hex`, `palette-spectrum.hex`, `palette.hex`, `photo.bmp`, `picture.bmp`.

**`screen`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/06-320-by-200/screen.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/06-320-by-200/screen.cst)

Top `top` with `input wire clk`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. The top declares no parameters.
Package pin assignments are `clk → 4`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
yosys -q -p "read_verilog screen.v raster.v memory.v palette.v display.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/screen.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s palette_tb -o build/palette_tb.vvp palette_tb.v raster.v memory.v palette.v display.v tmds.v serializer.v pll.v
cp bitmap.hex colors.hex palette.hex build
cd build && vvp palette_tb.vvp
mkdir -p build
iverilog -s memory_tb -o build/memory_tb.vvp memory_tb.v raster.v memory.v palette.v display.v tmds.v serializer.v pll.v
cp bitmap.hex colors.hex palette.hex build
cd build && vvp memory_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v raster.v memory.v palette.v display.v tmds.v serializer.v pll.v
cp bitmap.hex colors.hex palette.hex build
cd build && vvp frame_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-palette` | `palette_tb.vcd` | `PASS: palette, %0d colors checked` |
| `test-memory` | `memory_tb.vcd` | `PASS: memory, %0d bytes read, each one tick after its address` |
| `test-frame` | `frame.bmp` | `PASS: frame, %0d pixels checked against the two files` |

Picture-generation recipes use the chosen input image and generate `picture.hex` and the palette. Default tests use the tracked HEX files.

```sh
python3 tools/picture.py picture.bmp
cp palette-c64.hex palette.hex
python3 tools/title.py
python3 tools/picture.py picture.bmp
python3 tools/title.py
python3 tools/picture.py photo.bmp --strip
```

### 07-what-a-processor-really-does

The chapter has no HDL include files. ROM, fixture and raster files at checkout are `count-by-hand.hex`, `count-by-hand.txt`, `memory.cfg`, `rom.hex`.

```sh
mkdir -p build
ca65 -l build/count.lst -o build/count.o count.s
ld65 -C memory.cfg -o build/count.bin build/count.o
python3 tools/compare.py count-by-hand.hex build/count.bin
```

### 08-memory-the-bus-and-the-first-fetch

The chapter has no HDL include files. ROM, fixture and raster files at checkout are `count-by-hand.hex`, `count-by-hand.txt`, `memory.cfg`, `rom.hex`.

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
ca65 -l build/count.lst -o build/count.o count.s
ld65 -C memory.cfg -o build/count.bin build/count.o
python3 tools/hex.py build/count.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v cpu.v computer.v
cd build && vvp computer_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | `computer_tb.vcd` | `PASS: computer, %0d cycles, the program read in order from C000` |

### 09-the-alu

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `count-by-hand.hex`, `count-by-hand.txt`, `memory.cfg`, `rom.hex`.

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/count.lst -o build/count.o count.s
ld65 -C memory.cfg -o build/count.bin build/count.o
python3 tools/hex.py build/count.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | `computer_tb.vcd` | `PASS: computer, %0d cycles, the program read in order from C000` |

### 10-first-instructions

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `count-by-hand.hex`, `count-by-hand.txt`, `memory.cfg`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/10-first-instructions/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/10-first-instructions/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `output wire [5:0] led`. Top parameters are `parameter PERIOD = 540_000`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
ca65 -l build/count.lst -o build/count.o count.s
ld65 -C memory.cfg -o build/count.bin build/count.o
python3 tools/hex.py build/count.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v alu.v cpu.v computer.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/count.lst -o build/count.o count.s
ld65 -C memory.cfg -o build/count.bin build/count.o
python3 tools/hex.py build/count.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v board.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | `computer_tb.vcd` | `PASS: computer, %0d cycles as a 6502 does them, and LEDs that count` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | `board_tb.vcd` | `PASS: board, %0d changes of the LEDs, %0d ticks apart` |

### 11-addressing-modes

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/11-addressing-modes/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/11-addressing-modes/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `output wire [5:0] led`. Top parameters are `parameter PERIOD = 540_000`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
ca65 -l build/sweep.lst -o build/sweep.o sweep.s
ld65 -C memory.cfg -o build/sweep.bin build/sweep.o
python3 tools/hex.py build/sweep.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v alu.v cpu.v computer.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/sweep.lst -o build/sweep.o sweep.s
ld65 -C memory.cfg -o build/sweep.bin build/sweep.o
python3 tools/hex.py build/sweep.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v board.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | `computer_tb.vcd` | `PASS: computer, %0d cycles as a 6502 does them, %0d laps one cycle longer, and LEDs that follow the table` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | `board_tb.vcd` | `PASS: board, %0d changes of the LEDs, %0d or %0d ticks apart` |

### 12-arithmetic-compares-and-decimal-mode

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/12-arithmetic-compares-and-decimal-mode/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/12-arithmetic-compares-and-decimal-mode/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `output wire [5:0] led`. Top parameters are `parameter PERIOD = 540_000`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
ca65 -l build/stopwatch.lst -o build/stopwatch.o stopwatch.s
ld65 -C memory.cfg -o build/stopwatch.bin build/stopwatch.o
python3 tools/hex.py build/stopwatch.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v alu.v cpu.v computer.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/stopwatch.lst -o build/stopwatch.o stopwatch.s
ld65 -C memory.cfg -o build/stopwatch.bin build/stopwatch.o
python3 tools/hex.py build/stopwatch.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v board.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | `computer_tb.vcd` | `PASS: computer, %0d cycles as a 6502 does them, and a stopwatch that counts in decimal` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | `board_tb.vcd` | `PASS: board, %0d changes of the LEDs, one second every %0d ticks` |

### 13-branches-and-loops

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/13-branches-and-loops/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/13-branches-and-loops/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `output wire [5:0] led`. Top parameters are `parameter PERIOD = 540_000`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
ca65 -l build/collatz.lst -o build/collatz.o collatz.s
ld65 -C memory.cfg -o build/collatz.bin build/collatz.o
python3 tools/hex.py build/collatz.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v alu.v cpu.v computer.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/collatz.lst -o build/collatz.o collatz.s
ld65 -C memory.cfg -o build/collatz.bin build/collatz.o
python3 tools/hex.py build/collatz.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v board.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | `computer_tb.vcd` | `PASS: computer, %0d cycles as a 6502 does them, 17 numbers, and a loop that stops by itself` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | `board_tb.vcd` | `PASS: board, %0d changes of the LEDs, the numbers from 7 down to 1, and then nothing` |

### 14-the-stack-and-subroutines

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/14-the-stack-and-subroutines/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/14-the-stack-and-subroutines/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `output wire [5:0] led`. Top parameters are `parameter PERIOD = 540_000`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
ca65 -l build/deeper.lst -o build/deeper.o deeper.s
ld65 -C memory.cfg -o build/deeper.bin build/deeper.o
python3 tools/hex.py build/deeper.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v alu.v cpu.v computer.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/deeper.lst -o build/deeper.o deeper.s
ld65 -C memory.cfg -o build/deeper.bin build/deeper.o
python3 tools/hex.py build/deeper.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v board.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | `computer_tb.vcd` | `PASS: computer, %0d cycles as a 6502 does them, calls six deep and back, and the LEDs` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | `board_tb.vcd` | `PASS: board, %0d changes of the LEDs, the bar up and down, and S1` |

### 15-reset-and-interrupts

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/15-reset-and-interrupts/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/15-reset-and-interrupts/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `output wire [5:0] led`. Top parameters are `parameter PERIOD = 540_000`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
ca65 -l build/walk.lst -o build/walk.o walk.s
ld65 -C memory.cfg -o build/walk.bin build/walk.o
python3 tools/hex.py build/walk.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v alu.v cpu.v computer.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/walk.lst -o build/walk.o walk.s
ld65 -C memory.cfg -o build/walk.bin build/walk.o
python3 tools/hex.py build/walk.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v board.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | `computer_tb.vcd` | `PASS: computer, %0d cycles as a 6502 does them, from the reset, with six NMIs and S1` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | `board_tb.vcd` | `PASS: board, %0d changes of the LEDs, the light, S2 with its bounces, and S1` |

### 16-is-it-really-a-6502

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/16-is-it-really-a-6502/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/16-is-it-really-a-6502/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `output wire [5:0] led`. Top parameters are `parameter PERIOD = 2`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`.

```sh
curl -L -o 6502_functional_test.bin https://raw.githubusercontent.com/Klaus2m5/6502_65C02_functional_tests/7954e2dbb49c469ea286070bf46cdd71aeb29e4b/bin_files/6502_functional_test.bin
ca65 -l build/functional.lst -o build/functional.o functional.s
ld65 -C memory.cfg -o build/functional.bin build/functional.o
python3 tools/hex.py build/functional.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v alu.v cpu.v computer.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
curl -L -o 6502_functional_test.bin https://raw.githubusercontent.com/Klaus2m5/6502_65C02_functional_tests/7954e2dbb49c469ea286070bf46cdd71aeb29e4b/bin_files/6502_functional_test.bin
mkdir -p build
ca65 -l build/functional.lst -o build/functional.o functional.s
ld65 -C memory.cfg -o build/functional.bin build/functional.o
python3 tools/hex.py build/functional.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v alu.v cpu.v computer.v board.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | — | `PASS: computer, the functional test of Klaus Dormann went well: from $0400 to $3469 in %0d cycles; the LEDs show 1 at cycle %0d; %0d instructions` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | — | `PASS: board, one cycle every two ticks; S2 stops the test in its trap; S1 starts it again`, `PASS: board, the LEDs show 1 after %0d ticks, %0.3f seconds of the board, one cycle every two ticks` |

### 17-the-processor-draws

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `palette.hex`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/17-the-processor-draws/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/17-the-processor-draws/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `output wire [5:0] led`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. Top parameters are `parameter PERIOD = 2`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
ca65 -l build/draw.lst -o build/draw.o draw.s
ld65 -C memory.cfg -o build/draw.bin build/draw.o
python3 tools/hex.py build/draw.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v raster.v display.v palette.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/draw.lst -o build/draw.o draw.s
ld65 -C memory.cfg -o build/draw.bin build/draw.o
python3 tools/hex.py build/draw.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v raster.v display.v palette.v
mkdir -p build
cp palette.hex build
cd build && vvp frame_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v board.v raster.v display.v palette.v tmds.v serializer.v pll.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | — | `PASS: computer, the 128 lines of draw.s are the expected picture, %0d pixels, drawn by cycle %0d; then the colors change` |
| `test-frame` | `frame.bmp` | `PASS: frame, %0d pixels checked against the two memories of the picture, the colors %h` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | — | `PASS: board, one cycle every two ticks of the pixel clock; S2 with its bounces: the 32 steps without waiting, 32 on the LEDs at tick %0d; S1 starts everything again` |

### 18-letters-made-of-pixels

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `palette.hex`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/18-letters-made-of-pixels/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/18-letters-made-of-pixels/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `output wire [5:0] led`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. Top parameters are `parameter PERIOD = 2`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
ca65 -l build/type.lst -o build/type.o type.s
ld65 -C memory.cfg -o build/type.bin build/type.o
python3 tools/hex.py build/type.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v raster.v display.v palette.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/type.lst -o build/type.o type.s
ld65 -C memory.cfg -o build/type.bin build/type.o
python3 tools/hex.py build/type.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp computer_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v raster.v display.v palette.v
mkdir -p build
cp palette.hex build
cd build && vvp frame_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v computer.v board.v raster.v display.v palette.v tmds.v serializer.v pll.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-computer` | — | `PASS: computer, the screen reads as expected before the first scroll and after the 48 lines of stripes, by cycle %0d` |
| `test-frame` | `frame.bmp` | `PASS: frame, %0d pixels checked against the two memories of the picture, the colors %h` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | — | `PASS: board, one cycle every two ticks of the pixel clock; S2 with its bounces: no waiting, 24 on the LEDs at tick %0d; S1 starts everything again` |

### 19-talking-to-your-computer

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `palette.hex`, `ram.cfg`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/19-talking-to-your-computer/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/19-talking-to-your-computer/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `input wire uart_rx`, `output wire uart_tx`, `output wire [5:0] led`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. Top parameters are `parameter PERIOD = 2`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `uart_rx → 70`, `uart_tx → 69`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
ca65 -l build/load.lst -o build/load.o load.s
ld65 -C memory.cfg -o build/load.bin build/load.o
python3 tools/hex.py build/load.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v raster.v display.v palette.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/load.lst -o build/load.o load.s
ld65 -C memory.cfg -o build/load.bin build/load.o
python3 tools/hex.py build/load.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s serial_tb -o build/serial_tb.vvp serial_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp serial_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v mac.v
mkdir -p build
ca65 -l build/maze.lst -o build/maze.o maze.s
ld65 -C ram.cfg -o build/maze.bin build/maze.o
python3 tools/send.py build/maze.bin --show > build/maze.txt
cd build && vvp computer_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v raster.v display.v palette.v mac.v
mkdir -p build
cp palette.hex build
cd build && vvp frame_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v board.v raster.v display.v palette.v tmds.v serializer.v pll.v mac.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-serial` | — | `PASS: serial, 256 bytes out bit by bit, 1,024 heard right, the dip and the byte without its stop bit thrown away` |
| `test-computer` | — | `PASS: computer, load.s took maze.s line by line, every character came back, the RAM holds it, and it drew its maze, by cycle %0d` |
| `test-frame` | `frame.bmp` | `PASS: frame, %0d pixels checked against the two memories of the picture, the colors %h` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | — | `PASS: board, one cycle every two ticks of the pixel clock; maze.s sent through pins 70 and 69, every line back; S2 with its bounces: the maze drawn without waiting by tick %0d; S1 starts everything again` |

### 20-our-own-monitor

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `explore.txt`, `memory.cfg`, `palette.hex`, `ram.cfg`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/20-our-own-monitor/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/20-our-own-monitor/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `input wire uart_rx`, `output wire uart_tx`, `output wire [5:0] led`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. Top parameters are `parameter PERIOD = 2`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `uart_rx → 70`, `uart_tx → 69`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
ca65 -l build/monitor.lst -o build/monitor.o monitor.s
ld65 -C memory.cfg -o build/monitor.bin build/monitor.o
python3 tools/hex.py build/monitor.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v raster.v display.v palette.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/monitor.lst -o build/monitor.o monitor.s
ld65 -C memory.cfg -o build/monitor.bin build/monitor.o
python3 tools/hex.py build/monitor.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s serial_tb -o build/serial_tb.vvp serial_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp serial_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v mac.v
mkdir -p build
ca65 -l build/maze.lst -o build/maze.o maze.s
ld65 -C ram.cfg -o build/maze.bin build/maze.o
python3 tools/send.py build/maze.bin --show > build/maze.txt
cat explore.txt build/maze.txt > build/session.txt
mkdir -p build
ca65 -l build/characters.lst -o build/characters.o characters.s
ld65 -C ram.cfg -o build/characters.bin build/characters.o
cd build && vvp computer_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v raster.v display.v palette.v mac.v
mkdir -p build
cp palette.hex build
cd build && vvp frame_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v computer.v board.v raster.v display.v palette.v tmds.v serializer.v pll.v mac.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-serial` | — | `PASS: serial, 256 bytes out bit by bit, 1,024 heard right, the dip and the byte without its stop bit thrown away` |
| `test-computer` | `heard.txt` | `PASS: computer, the monitor answered every line of explore.txt as the memory says, stored and ran characters.s, took maze.s from the Mac and ran it, by cycle %0d` |
| `test-frame` | `frame.bmp` | `PASS: frame, %0d pixels checked against the two memories of the picture, the colors %h` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | — | `PASS: board, one cycle every two ticks of the pixel clock; explore.txt and maze.s typed through pins 70 and 69, every prompt back; S2 with its bounces: the maze drawn without waiting by tick %0d; S1 starts the monitor again` |

### 21-a-real-usb-keyboard

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `palette.hex`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/21-a-real-usb-keyboard/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/21-a-real-usb-keyboard/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `input wire uart_rx`, `output wire uart_tx`, `input wire keyboard_rx`, `output wire [5:0] led`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. Top parameters are `parameter PERIOD = 2`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `uart_rx → 70`, `uart_tx → 69`, `keyboard_rx → 42`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
ca65 -l build/keys.lst -o build/keys.o keys.s
ld65 -C memory.cfg -o build/keys.bin build/keys.o
python3 tools/hex.py build/keys.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v raster.v display.v palette.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/keys.lst -o build/keys.o keys.s
ld65 -C memory.cfg -o build/keys.bin build/keys.o
python3 tools/hex.py build/keys.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s serial_tb -o build/serial_tb.vvp serial_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp serial_tb.vvp
mkdir -p build
iverilog -s queue_tb -o build/queue_tb.vvp queue_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp queue_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v ch9350.v
cd build && vvp computer_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v raster.v display.v palette.v ch9350.v
mkdir -p build
cp palette.hex build
cd build && vvp frame_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v board.v raster.v display.v palette.v tmds.v serializer.v pll.v ch9350.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-serial` | — | `PASS: serial, 256 bytes out bit by bit, 1,024 heard right, the dip and the byte without its stop bit thrown away` |
| `test-queue` | — | `PASS: queue, ready right at every tick, first right the %0d times it was looked at, the 256th byte lost` |
| `test-computer` | — | `PASS: computer, keys.s wrote the %0d reports that changed, and what it skipped, on the screen and to the Mac, by cycle %0d` |
| `test-frame` | `frame.bmp` | `PASS: frame, %0d pixels checked against the two memories of the picture, the colors %h` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | — | `PASS: board, one cycle every two ticks of the pixel clock; the keyboard's frames through pin 42, every line to the Mac through pin 69; S2 with its bounces changes nothing; S1 starts everything again` |

### 22-from-key-codes-to-characters

HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `memory.cfg`, `palette.hex`, `ram.cfg`, `readback.txt`, `rom.hex`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/22-from-key-codes-to-characters/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/22-from-key-codes-to-characters/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `input wire uart_rx`, `output wire uart_tx`, `input wire keyboard_rx`, `output wire [5:0] led`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. Top parameters are `parameter PERIOD = 2`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `uart_rx → 70`, `uart_tx → 69`, `keyboard_rx → 42`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
ca65 -l build/monitor.lst -o build/monitor.o monitor.s
ld65 -C memory.cfg -o build/monitor.bin build/monitor.o
python3 tools/hex.py build/monitor.bin rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v raster.v display.v palette.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/monitor.lst -o build/monitor.o monitor.s
ld65 -C memory.cfg -o build/monitor.bin build/monitor.o
python3 tools/hex.py build/monitor.bin rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s serial_tb -o build/serial_tb.vvp serial_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp serial_tb.vvp
mkdir -p build
iverilog -s queue_tb -o build/queue_tb.vvp queue_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp queue_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v ch9350.v mac.v
mkdir -p build
cp readback.txt build/readback.txt
cd build && vvp computer_tb.vvp
mkdir -p build
iverilog -s cursor_tb -o build/cursor_tb.vvp cursor_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v ch9350.v mac.v
cd build && vvp cursor_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v raster.v display.v palette.v ch9350.v mac.v
mkdir -p build
cp palette.hex build
cd build && vvp frame_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v board.v raster.v display.v palette.v tmds.v serializer.v pll.v ch9350.v mac.v
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-serial` | — | `PASS: serial, 256 bytes out bit by bit, 1,024 heard right, the dip and the byte without its stop bit thrown away` |
| `test-queue` | — | `PASS: queue, ready right at every tick, first right the %0d times it was looked at, the 256th byte lost` |
| `test-computer` | `heard.txt` | `PASS: computer, every key typed on the keyboard came back as its character, Backspace rubbed out, the key held down repeated in time, the Mac read back what the keyboard stored, by cycle %0d` |
| `test-cursor` | `heard-cursor.txt`, `turns.txt` | `PASS: cursor, it showed after a quarter of a second of waiting, blinked twice a second, hid before each character, never while a key was held down, and left no cell turned over, by cycle %0d` |
| `test-frame` | `frame.bmp` | `PASS: frame, %0d pixels checked against the two memories of the picture, the colors %h` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | — | `PASS: board, one cycle every two ticks of the pixel clock; the keys typed through pin 42 and the lines typed through pin 70 answered on pin 69; S2 with its bounces changes nothing; S1 starts everything again` |

### 23-running-the-basic-bill-gates-wrote

[Chapter README](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/23-running-the-basic-bill-gates-wrote/README.md).
HDL include files are `alu_operations.vh`. ROM, fixture and raster files at checkout are `basic.cfg`, `board.txt`, `keyboard.txt`, `memory.cfg`, `palette.hex`, `ram.cfg`, `session.txt`.

**`board`** · [RTL](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/23-running-the-basic-bill-gates-wrote/board.v) · [constraints](https://github.com/yvesrob/6502-gate-by-gate/blob/3d38264969cea0de4ee5c6dfdd23c37ef37a5977/23-running-the-basic-bill-gates-wrote/board.cst)

Top `top` with `input wire clk`, `input wire btn1`, `input wire btn2`, `input wire uart_rx`, `output wire uart_tx`, `input wire keyboard_rx`, `output wire [5:0] led`, `output wire tmds_clk_p`, `output wire tmds_clk_n`, `output wire [2:0] tmds_d_p`, `output wire [2:0] tmds_d_n`. Top parameters are `parameter PERIOD = 2`.
Package pin assignments are `clk → 4`, `btn1 → 88`, `btn2 → 87`, `uart_rx → 70`, `uart_tx → 69`, `keyboard_rx → 42`, `led[0] → 15`, `led[1] → 16`, `led[2] → 17`, `led[3] → 18`, `led[4] → 19`, `led[5] → 20`, `tmds_clk_p → 33`, `tmds_clk_n → 34`, `tmds_d_p[0] → 35`, `tmds_d_n[0] → 36`, `tmds_d_p[1] → 37`, `tmds_d_n[1] → 38`, `tmds_d_p[2] → 39`, `tmds_d_n[2] → 40`.

```sh
ca65 -l build/monitor.lst -o build/monitor.o monitor.s
ld65 -C memory.cfg -o build/monitor.bin build/monitor.o
curl -sSL https://codeload.github.com/mist64/msbasic/tar.gz/2a0bc2fe0db13f8cf1b5c40b1d5617263cdb9cb4 | tar -xz -C build/msbasic --strip-components 1
ca65 -I build/msbasic -l build/basic.lst -o build/basic.o basic.s
ld65 -C basic.cfg -m build/basic.map -o build/basic.bin build/basic.o
python3 tools/rom.py build/monitor.bin build/basic.bin D000 rom.hex
yosys -q -p "read_verilog board.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v raster.v display.v palette.v tmds.v serializer.v pll.v; synth_gowin -top top -json build/board.json"
```

<details>
<summary>Simulation, asset build and copy commands</summary>

```sh
mkdir -p build
iverilog -s alu_tb -o build/alu_tb.vvp alu_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp alu_tb.vvp
mkdir -p build
ca65 -l build/monitor.lst -o build/monitor.o monitor.s
ld65 -C memory.cfg -o build/monitor.bin build/monitor.o
mkdir -p build/msbasic
curl -sSL https://codeload.github.com/mist64/msbasic/tar.gz/2a0bc2fe0db13f8cf1b5c40b1d5617263cdb9cb4 | tar -xz -C build/msbasic --strip-components 1
ca65 -I build/msbasic -l build/basic.lst -o build/basic.o basic.s
ld65 -C basic.cfg -m build/basic.map -o build/basic.bin build/basic.o
python3 tools/rom.py build/monitor.bin build/basic.bin D000 rom.hex
mkdir -p build
cp rom.hex build
mkdir -p build
iverilog -s rom_tb -o build/rom_tb.vvp rom_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp rom_tb.vvp
mkdir -p build
iverilog -s ram_tb -o build/ram_tb.vvp ram_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp ram_tb.vvp
mkdir -p build
iverilog -s serial_tb -o build/serial_tb.vvp serial_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp serial_tb.vvp
mkdir -p build
iverilog -s queue_tb -o build/queue_tb.vvp queue_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp queue_tb.vvp
mkdir -p build
iverilog -s computer_tb -o build/computer_tb.vvp computer_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v mac.v
mkdir -p build
cp session.txt build/session.txt
cd build && vvp computer_tb.vvp
mkdir -p build
iverilog -s keyboard_tb -o build/keyboard_tb.vvp keyboard_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v ch9350.v
mkdir -p build
cp keyboard.txt build/keyboard.txt
cd build && vvp keyboard_tb.vvp
mkdir -p build
iverilog -s frame_tb -o build/frame_tb.vvp frame_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v raster.v display.v palette.v mac.v
mkdir -p build
cp palette.hex build
cd build && vvp frame_tb.vvp
mkdir -p build
ca65 --relax-checks -l build/modes.lst -o build/modes.o modes.s
mkdir -p build
ca65 -l build/vectors.lst -o build/vectors.o vectors.s
ld65 -C memory.cfg -o build/modes.bin build/modes.o build/vectors.o
python3 tools/hex.py build/modes.bin build/modes.hex
mkdir -p build
iverilog -s modes_tb -o build/modes_tb.vvp modes_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp modes_tb.vvp
mkdir -p build
ca65 -l build/arithmetic.lst -o build/arithmetic.o arithmetic.s
ld65 -C memory.cfg -o build/arithmetic.bin build/arithmetic.o build/vectors.o
python3 tools/hex.py build/arithmetic.bin build/arithmetic.hex
mkdir -p build
iverilog -s arithmetic_tb -o build/arithmetic_tb.vvp arithmetic_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp arithmetic_tb.vvp
mkdir -p build
ca65 -l build/branches.lst -o build/branches.o branches.s
ld65 -C memory.cfg -o build/branches.bin build/branches.o build/vectors.o
python3 tools/hex.py build/branches.bin build/branches.hex
mkdir -p build
iverilog -s branches_tb -o build/branches_tb.vvp branches_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp branches_tb.vvp
mkdir -p build
ca65 -l build/stack.lst -o build/stack.o stack.s
ld65 -C memory.cfg -o build/stack.bin build/stack.o build/vectors.o
python3 tools/hex.py build/stack.bin build/stack.hex
mkdir -p build
iverilog -s stack_tb -o build/stack_tb.vvp stack_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp stack_tb.vvp
mkdir -p build
ca65 -l build/interrupts.lst -o build/interrupts.o interrupts.s
ld65 -C memory.cfg -o build/interrupts.bin build/interrupts.o
python3 tools/hex.py build/interrupts.bin build/interrupts.hex
mkdir -p build
iverilog -s interrupts_tb -o build/interrupts_tb.vvp interrupts_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp interrupts_tb.vvp
mkdir -p build
ca65 -l build/ports.lst -o build/ports.o ports.s
ld65 -C memory.cfg -o build/ports.bin build/ports.o build/vectors.o
python3 tools/hex.py build/ports.bin build/ports.hex
mkdir -p build
iverilog -s ports_tb -o build/ports_tb.vvp ports_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v
cd build && vvp ports_tb.vvp
mkdir -p build
iverilog -s board_tb -o build/board_tb.vvp board_tb.v timer.v rom.v ram.v picture_ram.v alu.v cpu.v receiver.v transmitter.v queue.v computer.v board.v raster.v display.v palette.v tmds.v serializer.v pll.v mac.v
mkdir -p build
cp board.txt build/board.txt
cd build && vvp board_tb.vvp
```

</details>

| Target | Artifacts named in testbench | Pass marker formats |
|---|---|---|
| `test-alu` | `alu_tb.vcd` | `PASS: alu, %0d operations checked` |
| `test-rom` | `rom_tb.vcd` | `PASS: rom, %0d bytes read, each one tick after its address` |
| `test-ram` | `ram_tb.vcd` | `PASS: ram, %0d bytes read back` |
| `test-serial` | — | `PASS: serial, 256 bytes out bit by bit, 1,024 heard right, the dip and the byte without its stop bit thrown away` |
| `test-queue` | — | `PASS: queue, ready right at every tick, first right the %0d times it was looked at, the 256th byte lost` |
| `test-computer` | `heard.txt`, `keys.txt` | `PASS: computer, the monitor started Microsoft's BASIC, which answered the %0d lines of session.txt, by cycle %0d` |
| `test-keyboard` | `heard-keyboard.txt` | `PASS: keyboard, the BASIC typed to on the keyboard: a wave of stars, a program stopped by S2, LIST, POKE 32768,63, by cycle %0d` |
| `test-frame` | `frame.bmp`, `heard-frame.txt` | `PASS: frame, %0d pixels checked against the two memories of the picture, the colors %h` |
| `test-modes` | `modes_tb.vcd` | `PASS: modes, %0d cycles of %0d instructions, as the tables of 64doc say` |
| `test-arithmetic` | `arithmetic_tb.vcd` | `PASS: arithmetic, %0d cycles of %0d instructions as the tables of 64doc say, and A and the flags after each` |
| `test-branches` | `branches_tb.vcd` | `PASS: branches, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y and the flags after each` |
| `test-stack` | `stack_tb.vcd` | `PASS: stack, %0d cycles of %0d instructions as the tables of 64doc say, and A, X, Y, S and the flags after each` |
| `test-interrupts` | `interrupts_tb.vcd` | `PASS: interrupts, %0d cycles of %0d instructions and interrupts as 64doc says, %0d IRQs, %0d NMIs, %0d BRK, 2 resets, and A, X, Y, S and the six flags after each` |
| `test-ports` | `ports_tb.vcd` | `PASS: ports, %0d bytes stored, only those at 8000 reach the LEDs` |
| `test-board` | — | `PASS: board, one cycle every two ticks of the pixel clock; board.txt typed through pins 70 and 69; S2 with its bounces stops the program, which LIST still shows; S1 starts the monitor again, and D000R the BASIC, by tick %0d` |
