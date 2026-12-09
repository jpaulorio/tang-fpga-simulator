// The chapter 4 frame testbench circuit, with an externally paced clock.
module top (input wire clk);
    wire [9:0] x, y;
    wire visible, hsync, vsync;
    wire [7:0] red, green, blue;

    raster scan (.clk(clk), .x(x), .y(y), .visible(visible), .hsync(hsync), .vsync(vsync));
    pattern picture (.x(x), .y(y), .visible(visible), .red(red), .green(green), .blue(blue));
endmodule
