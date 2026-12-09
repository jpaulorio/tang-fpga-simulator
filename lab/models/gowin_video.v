// Digital boundary models for the RGB monitor adapter. The worker supplies
// the 25.2 MHz pixel clock at the original PLL output.
module rPLL #(
    parameter FCLKIN = "27",
    parameter IDIV_SEL = 2, FBDIV_SEL = 13, ODIV_SEL = 4
)(
    input CLKIN, RESET, RESET_P, CLKFB,
    input [5:0] FBDSEL, IDSEL, ODSEL,
    input [3:0] PSDA, DUTYDA, FDLY,
    output CLKOUT, LOCK, CLKOUTP, CLKOUTD, CLKOUTD3
);
    assign CLKOUT = CLKIN;
    assign LOCK = !(RESET || RESET_P);
    assign {CLKOUTP, CLKOUTD, CLKOUTD3} = 3'b000;
endmodule

module CLKDIV #(parameter DIV_MODE = "5")(
    input HCLKIN, RESETN, CALIB,
    output CLKOUT
);
    assign CLKOUT = HCLKIN & RESETN;
endmodule

// The monitor taps the encoder inputs. Pin-level serialization is outside
// this pixel capture path.
module OSER10 (
    input PCLK, FCLK, RESET,
    input D0, D1, D2, D3, D4, D5, D6, D7, D8, D9,
    output Q
);
    assign Q = 1'b0;
endmodule

module TLVDS_OBUF (input I, output O, OB);
    assign O = I;
    assign OB = ~I;
endmodule
