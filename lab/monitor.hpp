#pragma once
#include <cstdio>
#include <utility>
#include <vector>

class Monitor {
public:
    static constexpr unsigned width = 640;
    static constexpr unsigned height = 480;
    unsigned frames = 0;

    void sample(bool visible, bool hsync, bool vsync, unsigned red, unsigned green, unsigned blue)
    {
        if (!hsync && previous_hsync && pixels_in_line) {
            valid &= pixels_in_line == width;
            ++lines;
            pixels_in_line = 0;
        }
        if (!vsync && previous_vsync) {
            if (valid && lines == height && position == frame_size) {
                std::swap(pixels, ready);
                ++frames;
            }
            valid = true;
            position = lines = pixels_in_line = 0;
        }
        previous_hsync = hsync;
        previous_vsync = vsync;
        if (visible) {
            ++pixels_in_line;
            if (position == frame_size) {
                valid = false;
                return;
            }
            pixels[position++] = static_cast<unsigned char>(red);
            pixels[position++] = static_cast<unsigned char>(green);
            pixels[position++] = static_cast<unsigned char>(blue);
            pixels[position++] = 255;
        }
    }

    bool publish() const
    {
        auto* file = std::fopen("monitor.tmp", "wb");
        if (!file) return false;
        const bool written = std::fwrite(ready.data(), 1, ready.size(), file) == ready.size();
        const bool closed = std::fclose(file) == 0;
        return written && closed && std::rename("monitor.tmp", "monitor.rgba") == 0;
    }

private:
    static constexpr unsigned frame_size = width * height * 4;
    std::vector<unsigned char> pixels = std::vector<unsigned char>(frame_size);
    std::vector<unsigned char> ready = std::vector<unsigned char>(frame_size);
    unsigned position = 0;
    unsigned lines = 0;
    unsigned pixels_in_line = 0;
    bool valid = true;
    bool previous_hsync = true;
    bool previous_vsync = true;
};
