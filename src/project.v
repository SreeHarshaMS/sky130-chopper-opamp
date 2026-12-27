/*
 * Copyright (c) 2026 Sree Harsha MS, Vaishnavi B (team chipverse)
 * SPDX-License-Identifier: Apache-2.0
 *
 * Zero-drift chopper op-amp, analog project. This file only declares the pins: the design is the custom
 * layout in gds/tt_um_fabx_chopamp.gds (schematics in source/xschem, see docs/info.md).
 *
 *   clk       16 x chopping frequency (8 MHz -> 500 kHz)     ua[0]  IN+
 *   rst_n     low resets the clock divider                    ua[1]  IN-
 *   ui_in[0]  CHOP_EN   (0 = choppers held straight)          ua[2]  OUT
 *   ui_in[1]  NOTCH_EN  (0 = both track/hold switches closed)
 *   ui_in[3:2] sample phase: T/4 + n x T/16                  uo_out[0] chopper clock, uo_out[1] track phase A
 *   All other outputs are tied low inside the layout.
 */

`default_nettype none

module tt_um_fabx_chopamp (
    input  wire       VGND,
    input  wire       VDPWR,    // 1.8v power supply
//    input  wire       VAPWR,    // 3.3v power supply
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    inout  wire [7:0] ua,       // Analog pins, only ua[5:0] can be used
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

endmodule
