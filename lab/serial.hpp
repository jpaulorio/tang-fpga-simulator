#pragma once
#include <cstddef>
#include <deque>
#include <string>
#include <vector>

inline constexpr unsigned serial_bit_ticks = 219;

inline std::vector<unsigned char> decode_bytes(const std::string& text) {
    if (text == "-") return {};
    std::vector<unsigned char> bytes;
    for (std::size_t at = 0; at < text.size(); at += 2) {
        bytes.push_back(static_cast<unsigned char>(std::stoul(text.substr(at, 2), nullptr, 16)));
    }
    return bytes;
}

inline void append_hex(std::string& text, unsigned byte) {
    constexpr char digits[] = "0123456789abcdef";
    text += digits[byte >> 4];
    text += digits[byte & 15];
}

class SerialTx {
public:
    void push(unsigned byte, unsigned gap = 0) {
        queue.push_back({byte, gap});
    }

    std::size_t pending() const {
        return queue.size() + (phase < 10);
    }

    bool tick() {
        if (!remaining) {
            if (phase == 10 && gap) {
                remaining = gap;
                gap = 0;
                level = true;
            } else {
                if (phase == 10) {
                    if (queue.empty()) return true;
                    const auto byte = queue.front();
                    queue.pop_front();
                    word = (1u << 9) | (byte.value << 1);
                    gap = byte.gap;
                    phase = 0;
                }
                level = (word >> phase++) & 1;
                remaining = serial_bit_ticks;
            }
        }
        --remaining;
        return level;
    }

private:
    struct Byte { unsigned value, gap; };
    std::deque<Byte> queue;
    unsigned word = 0;
    unsigned phase = 10;
    unsigned remaining = 0;
    unsigned gap = 0;
    bool level = true;
};

class SerialRx {
public:
    std::string received;
    unsigned framing_errors = 0;

    void tick(bool level) {
        if (phase == 10) {
            if (!level) {
                phase = 0;
                remaining = serial_bit_ticks / 2;
            }
            return;
        }
        if (--remaining) return;
        remaining = serial_bit_ticks;
        if (phase == 0) {
            if (level) {
                phase = 10;
                return;
            }
            word = 0;
        } else if (phase < 9) {
            word |= static_cast<unsigned>(level) << (phase - 1);
        } else if (level) {
            append_hex(received, word);
        } else {
            ++framing_errors;
        }
        ++phase;
    }

private:
    unsigned phase = 10;
    unsigned remaining = 0;
    unsigned word = 0;
};
