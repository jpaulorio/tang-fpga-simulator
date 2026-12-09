#include <cinttypes>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>

#include "board.cc"
#ifdef LAB_VIDEO
#include "monitor.hpp"
#endif
#ifdef LAB_UART
#include "serial.hpp"
#endif

struct Command {
    unsigned cycles = 0;
    unsigned buttons = 0;
    unsigned mode = 0;
    int breakpoint = -1;
    int peek = -1;
    std::string serial;
    std::string reports;
};

class Board {
public:
    cxxrtl_design::p_tang__lab design;
    uint64_t cycles = 0;

    Board() {
        design.p_clk.set(false);
        design.p_buttons.set(0u);
        design.p_uartrx.set(true);
        design.p_keyboardrx.set(true);
#ifdef LAB_PLL
        design.p_pixelclk.set(false);
#endif
#ifdef LAB_KEYBOARD
        for (unsigned byte : {0x57, 0xab, 0x86, 0x57, 0xab, 0x80, 0xff,
                              0x57, 0xab, 0x89, 0x57, 0xab, 0x80}) {
            keyboard.push(byte);
        }
        keyboard.push(0xff, keyboard_gap);
#endif
        design.step();
    }

    uint64_t time_fs() const {
#ifdef LAB_PLL
        constexpr unsigned grid_hz = 1'512'000'000;
        return settled_inputs + static_cast<uint64_t>(
            static_cast<unsigned __int128>(grid_time) * femtoseconds_per_second / grid_hz);
#else
        return settled_inputs + static_cast<uint64_t>(
            static_cast<unsigned __int128>(cycles) * femtoseconds_per_second / LAB_CLOCK_HZ);
#endif
    }

    void advance(const Command& command) {
        const bool buttons_changed = design.p_buttons.get<unsigned>() != command.buttons;
        design.p_buttons.set(command.buttons);
        design.step();
        settled_inputs += buttons_changed && !command.cycles;
#ifdef LAB_CPU
        stopped = "";
        const auto start_cpu = cpu_cycles;
#endif
#ifdef LAB_UART
        enqueue(command);
#endif
#ifdef LAB_PLL
        const auto requested = cycles + command.cycles;
        while (cycles < requested) {
            const auto next = clock_edge < pixel_edge ? clock_edge : pixel_edge;
            const bool pixel_rises = pixel_edge == next && !pixel;
#ifdef LAB_CPU
            const bool cpu_edge = pixel_rises && design.p_cpuenable.get<bool>();
            if (cpu_edge && stop_before(command, start_cpu)) return;
#endif
            grid_time = next;
            if (clock_edge == next) {
                clock = !clock;
                design.p_clk.set(clock);
                clock_edge += 28;
                cycles += !clock;
            }
            if (pixel_edge == next) {
                if (pixel_rises) {
#ifdef LAB_VIDEO
                    sample();
#endif
#ifdef LAB_UART
                    serial_rx.tick(design.p_uarttx.get<bool>());
                    design.p_uartrx.set(serial_tx.tick());
#endif
#ifdef LAB_KEYBOARD
                    design.p_keyboardrx.set(keyboard.tick());
#endif
                }
                pixel = !pixel;
                design.p_pixelclk.set(pixel);
                pixel_edge += 30;
            }
            design.step();
#ifdef LAB_CPU
            if (cpu_edge && stop_after(command)) return;
#endif
        }
#else
        for (unsigned cycle = 0; cycle < command.cycles; ++cycle) {
#ifdef LAB_CPU
            const bool cpu_edge = design.p_cpuenable.get<bool>();
            if (cpu_edge && stop_before(command, start_cpu)) return;
#endif
#ifdef LAB_VIDEO
            sample();
#endif
            design.p_clk.set(true);
            design.step();
            design.p_clk.set(false);
            design.step();
            ++cycles;
#ifdef LAB_CPU
            if (cpu_edge && stop_after(command)) return;
#endif
        }
#endif
    }

#ifdef LAB_CPU
    void print_cpu(int peek) const {
        const auto bit = [](const auto& wire) { return wire.template get<unsigned>(); };
        const auto flags = (bit(design.p_cpunegative) << 7)
            | (bit(design.p_cpuoverflow) << 6) | 0x20
            | (bit(design.p_cpuzero) << 1) | bit(design.p_cpucarry)
#if LAB_CPU >= 12
            | (bit(design.p_cpudecimal) << 3)
#endif
#if LAB_CPU >= 15
            | (bit(design.p_cpuinterrupt) << 2)
#endif
            ;
        std::printf(",\"cpu\":{\"cycles\":%" PRIu64 ",\"pc\":%u,\"a\":%u"
                    ",\"flags\":%u,\"address\":%u,\"data_in\":%u,\"data_out\":%u"
                    ",\"write\":%u,\"fetch\":%s,\"stop\":\"%s\"",
                    cpu_cycles, bit(design.p_cpupc), bit(design.p_cpua),
                    flags, bit(design.p_cpuaddress), bit(design.p_cpudatain),
                    bit(design.p_cpudataout), bit(design.p_cpuwrite),
                    fetch() ? "true" : "false", stopped);
#if LAB_CPU >= 11
        std::printf(",\"x\":%u,\"y\":%u", bit(design.p_cpux), bit(design.p_cpuy));
#endif
#if LAB_CPU >= 14
        const auto stack = bit(design.p_cpus);
        std::printf(",\"s\":%u,\"stack\":\"", stack);
        for (unsigned offset = 1; offset <= 8; ++offset) {
            std::printf("%02x", static_cast<unsigned>(memory(0x100 | ((stack + offset) & 255))));
        }
        std::printf("\"");
#endif
        if (peek >= 0) {
            std::printf(",\"peek_address\":%d,\"peek\":\"", peek);
            for (unsigned address = static_cast<unsigned>(peek);
                 address < static_cast<unsigned>(peek) + 16 && address <= 65535; ++address) {
                const auto byte = memory(address);
                if (byte < 0) std::printf("--");
                else std::printf("%02x", static_cast<unsigned>(byte));
            }
            std::printf("\"");
        }
        std::printf("}");
    }
#endif
#ifdef LAB_VIDEO
    Monitor monitor;
#endif
#ifdef LAB_UART
    SerialRx serial_rx;
    bool queue_full = false;
#endif

private:
    static constexpr uint64_t femtoseconds_per_second = 1'000'000'000'000'000;
    uint64_t settled_inputs = 0;
#ifdef LAB_PLL
    uint64_t grid_time = 0;
    uint64_t clock_edge = 28;
    uint64_t pixel_edge = 30;
    bool clock = false;
    bool pixel = false;
#endif
#ifdef LAB_CPU
    uint64_t cpu_cycles = 0;
    bool resume_breakpoint = false;
    const char* stopped = "";

    bool fetch() const {
        return design.p_cpustate.get<unsigned>() == 1 && !design.p_cpureset.get<bool>()
#if LAB_CPU >= 15
            && !design.p_cpuasking.get<bool>()
#endif
            ;
    }

    bool stop_before(const Command& command, uint64_t start) {
        if (command.mode == 2 && cpu_cycles != start && fetch()) {
            stopped = "instruction";
            return true;
        }
        if (!command.mode && command.breakpoint >= 0 && !resume_breakpoint && fetch()
            && design.p_cpuaddress.get<unsigned>() == static_cast<unsigned>(command.breakpoint)) {
            stopped = "breakpoint";
            resume_breakpoint = true;
            return true;
        }
        return false;
    }

    bool stop_after(const Command& command) {
        ++cpu_cycles;
        resume_breakpoint = false;
        if (command.mode != 1) return false;
        stopped = "cycle";
        return true;
    }

    int memory(unsigned address) const {
        if (address < 0x8000) {
            return design.memory_p_dut_2e_our__computer_2e_the__ram_2e_cells[address].get<unsigned>();
        }
        if (address >= 0xc000) {
            return design.memory_p_dut_2e_our__computer_2e_the__rom_2e_cells[address - 0xc000].get<unsigned>();
        }
        return -1;
    }
#endif
#ifdef LAB_VIDEO
    void sample() {
        monitor.sample(design.p_visible.get<bool>(), design.p_hsync.get<bool>(),
                       design.p_vsync.get<bool>(), design.p_red.get<unsigned>(),
                       design.p_green.get<unsigned>(), design.p_blue.get<unsigned>());
    }
#endif
#ifdef LAB_UART
    SerialTx serial_tx;
#ifdef LAB_KEYBOARD
    SerialTx keyboard;
    static constexpr unsigned keyboard_gap = LAB_KEYBOARD * 25200;
#endif

    void enqueue(const Command& command) {
        queue_full = false;
        const auto serial = decode_bytes(command.serial);
        if (serial.size() + serial_tx.pending() <= 8192) {
            for (unsigned byte : serial) serial_tx.push(byte);
        } else {
            queue_full = true;
        }
#ifdef LAB_KEYBOARD
        const auto reports = decode_bytes(command.reports);
        if (reports.size() / 8 * 11 + keyboard.pending() <= 8192) {
            for (std::size_t offset = 0; offset < reports.size(); offset += 8) {
                keyboard.push(0x57);
                keyboard.push(0xab);
                keyboard.push(0x01);
                for (unsigned index = 0; index < 8; ++index) {
                    keyboard.push(reports[offset + index], index == 7 ? keyboard_gap : 0);
                }
            }
        } else {
            queue_full = true;
        }
#endif
    }
#endif
};

int main(int argc, char** argv)
{
    if (argc != 2) return 1;
    const auto mapped_leds = std::strtoul(argv[1], nullptr, 10);
    Board board;
    Command command;
#ifdef LAB_VIDEO
    unsigned published_frames = 0;
#endif
    while (true) {
        const auto pins = board.design.p_leds.get<unsigned>();
        char leds[7] = {};
        for (unsigned bit = 0; bit < 6; ++bit) {
            leds[5 - bit] = (mapped_leds & (1u << bit))
                ? ((pins & (1u << bit)) ? '1' : '0') : 'z';
        }
        std::printf("LAB {\"time_fs\":%" PRIu64 ",\"cycles\":%" PRIu64
                    ",\"buttons\":%u,\"leds\":\"%s\"",
                    board.time_fs(), board.cycles, command.buttons, leds);
#ifdef LAB_VIDEO
        if (published_frames != board.monitor.frames) {
            if (!board.monitor.publish()) {
                std::fputs("Could not write the captured monitor frame\n", stderr);
                return 1;
            }
            published_frames = board.monitor.frames;
        }
        std::printf(",\"frames\":%u", published_frames);
#endif
#ifdef LAB_CPU
        board.print_cpu(command.peek);
#endif
#ifdef LAB_UART
        std::printf(",\"serial\":\"%s\",\"framing_errors\":%u,\"queue_full\":%s",
                    board.serial_rx.received.c_str(), board.serial_rx.framing_errors,
                    board.queue_full ? "true" : "false");
        board.serial_rx.received.clear();
#endif
        std::puts("}");
        std::fflush(stdout);

        std::string line;
        if (!std::getline(std::cin, line)) break;
        std::istringstream input(line);
        if (!(input >> command.cycles >> command.buttons >> command.mode >> command.breakpoint
                    >> command.peek >> command.serial >> command.reports)
            || command.cycles > 2'000'000 || command.buttons > 3 || command.mode > 2) {
            std::fputs("Invalid simulator command\n", stderr);
            return 1;
        }
        board.advance(command);
    }
}
