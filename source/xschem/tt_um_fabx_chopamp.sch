v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {tt_um_fabx_chopamp: Tiny Tapeout 1x2 analog wrapper of the chopper-stabilised zero-drift op-amp (team chipverse)} -1400 -760 0 0 0.45 0.45 {}
T {ua[0]=IN+  ua[1]=IN-  ua[2]=OUT   clk = 16 x f_chop   ui_in[0]=CHOP_EN  ui_in[1]=NOTCH_EN  ui_in[3:2]=sample phase   uo_out[0]=chop clock  uo_out[1]=track phase P1   unused outputs tied low} -1400 -710 0 0 0.3 0.3 {}
C {ipin.sym} -1300 -600 0 0 {name=p1 lab=clk}
C {ipin.sym} -1300 -570 0 0 {name=p2 lab=ena}
C {ipin.sym} -1300 -540 0 0 {name=p3 lab=rst_n}
C {ipin.sym} -1300 -510 0 0 {name=p4 lab=ui_in[0]}
C {ipin.sym} -1300 -480 0 0 {name=p5 lab=ui_in[1]}
C {ipin.sym} -1300 -450 0 0 {name=p6 lab=ui_in[2]}
C {ipin.sym} -1300 -420 0 0 {name=p7 lab=ui_in[3]}
C {ipin.sym} -1300 -390 0 0 {name=p8 lab=ui_in[4]}
C {ipin.sym} -1300 -360 0 0 {name=p9 lab=ui_in[5]}
C {ipin.sym} -1300 -330 0 0 {name=p10 lab=ui_in[6]}
C {ipin.sym} -1300 -300 0 0 {name=p11 lab=ui_in[7]}
C {ipin.sym} -1300 -270 0 0 {name=p12 lab=uio_in[0]}
C {ipin.sym} -1300 -240 0 0 {name=p13 lab=uio_in[1]}
C {ipin.sym} -1300 -210 0 0 {name=p14 lab=uio_in[2]}
C {ipin.sym} -1300 -180 0 0 {name=p15 lab=uio_in[3]}
C {ipin.sym} -1300 -150 0 0 {name=p16 lab=uio_in[4]}
C {ipin.sym} -1300 -120 0 0 {name=p17 lab=uio_in[5]}
C {ipin.sym} -1300 -90 0 0 {name=p18 lab=uio_in[6]}
C {ipin.sym} -1300 -60 0 0 {name=p19 lab=uio_in[7]}
C {opin.sym} -780 -600 0 0 {name=p20 lab=uo_out[0]}
C {opin.sym} -780 -570 0 0 {name=p21 lab=uo_out[1]}
C {opin.sym} -780 -540 0 0 {name=p22 lab=uo_out[2]}
C {opin.sym} -780 -510 0 0 {name=p23 lab=uo_out[3]}
C {opin.sym} -780 -480 0 0 {name=p24 lab=uo_out[4]}
C {opin.sym} -780 -450 0 0 {name=p25 lab=uo_out[5]}
C {opin.sym} -780 -420 0 0 {name=p26 lab=uo_out[6]}
C {opin.sym} -780 -390 0 0 {name=p27 lab=uo_out[7]}
C {opin.sym} -780 -360 0 0 {name=p28 lab=uio_out[0]}
C {opin.sym} -780 -330 0 0 {name=p29 lab=uio_out[1]}
C {opin.sym} -780 -300 0 0 {name=p30 lab=uio_out[2]}
C {opin.sym} -780 -270 0 0 {name=p31 lab=uio_out[3]}
C {opin.sym} -520 -600 0 0 {name=p32 lab=uio_out[4]}
C {opin.sym} -520 -570 0 0 {name=p33 lab=uio_out[5]}
C {opin.sym} -520 -540 0 0 {name=p34 lab=uio_out[6]}
C {opin.sym} -520 -510 0 0 {name=p35 lab=uio_out[7]}
C {opin.sym} -520 -480 0 0 {name=p36 lab=uio_oe[0]}
C {opin.sym} -520 -450 0 0 {name=p37 lab=uio_oe[1]}
C {opin.sym} -520 -420 0 0 {name=p38 lab=uio_oe[2]}
C {opin.sym} -520 -390 0 0 {name=p39 lab=uio_oe[3]}
C {opin.sym} -520 -360 0 0 {name=p40 lab=uio_oe[4]}
C {opin.sym} -520 -330 0 0 {name=p41 lab=uio_oe[5]}
C {opin.sym} -520 -300 0 0 {name=p42 lab=uio_oe[6]}
C {opin.sym} -520 -270 0 0 {name=p43 lab=uio_oe[7]}
C {iopin.sym} -260 -600 0 0 {name=p44 lab=ua[0]}
C {iopin.sym} -260 -570 0 0 {name=p45 lab=ua[1]}
C {iopin.sym} -260 -540 0 0 {name=p46 lab=ua[2]}
C {iopin.sym} -260 -510 0 0 {name=p47 lab=ua[3]}
C {iopin.sym} -260 -480 0 0 {name=p48 lab=ua[4]}
C {iopin.sym} -260 -450 0 0 {name=p49 lab=ua[5]}
C {iopin.sym} -260 -420 0 0 {name=p50 lab=ua[6]}
C {iopin.sym} -260 -390 0 0 {name=p51 lab=ua[7]}
C {iopin.sym} -260 -320 0 0 {name=p52 lab=VDPWR}
C {iopin.sym} -260 -290 0 0 {name=p53 lab=VGND}
C {clkgen.sym} 100 100 0 0 {name=xclk}
N -20 -10 -60 -10 {}
C {lab_pin.sym} -60 -10 0 0 {name=l54 sig_type=std_logic lab=clk}
N -20 20 -60 20 {}
C {lab_pin.sym} -60 20 0 0 {name=l55 sig_type=std_logic lab=rst_n}
N -20 70 -60 70 {}
C {lab_pin.sym} -60 70 0 0 {name=l56 sig_type=std_logic lab=ui_in[0]}
N -20 100 -60 100 {}
C {lab_pin.sym} -60 100 0 0 {name=l57 sig_type=std_logic lab=ui_in[1]}
N -20 150 -60 150 {}
C {lab_pin.sym} -60 150 0 0 {name=l58 sig_type=std_logic lab=ui_in[2]}
N -20 180 -60 180 {}
C {lab_pin.sym} -60 180 0 0 {name=l59 sig_type=std_logic lab=ui_in[3]}
N 220 -10 260 -10 {}
C {lab_pin.sym} 260 -10 0 1 {name=l60 sig_type=std_logic lab=CK}
N 220 20 260 20 {}
C {lab_pin.sym} 260 20 0 1 {name=l61 sig_type=std_logic lab=CKB}
N 220 70 260 70 {}
C {lab_pin.sym} 260 70 0 1 {name=l62 sig_type=std_logic lab=P1}
N 220 100 260 100 {}
C {lab_pin.sym} 260 100 0 1 {name=l63 sig_type=std_logic lab=P1B}
N 220 150 260 150 {}
C {lab_pin.sym} 260 150 0 1 {name=l64 sig_type=std_logic lab=P2}
N 220 180 260 180 {}
C {lab_pin.sym} 260 180 0 1 {name=l65 sig_type=std_logic lab=P2B}
N 100 -70 100 -100 {}
C {lab_pin.sym} 100 -100 0 1 {name=l66 sig_type=std_logic lab=VDPWR}
N 100 270 100 300 {}
C {lab_pin.sym} 100 300 0 1 {name=l67 sig_type=std_logic lab=VGND}
C {chopamp.sym} 700 100 0 0 {name=xamp}
N 580 0 540 0 {}
C {lab_pin.sym} 540 0 0 0 {name=l68 sig_type=std_logic lab=ua[0]}
N 580 40 540 40 {}
C {lab_pin.sym} 540 40 0 0 {name=l69 sig_type=std_logic lab=ua[1]}
N 580 100 540 100 {}
C {lab_pin.sym} 540 100 0 0 {name=l70 sig_type=std_logic lab=CK}
N 580 120 540 120 {}
C {lab_pin.sym} 540 120 0 0 {name=l71 sig_type=std_logic lab=CKB}
N 580 160 540 160 {}
C {lab_pin.sym} 540 160 0 0 {name=l72 sig_type=std_logic lab=P1}
N 580 180 540 180 {}
C {lab_pin.sym} 540 180 0 0 {name=l73 sig_type=std_logic lab=P1B}
N 580 200 540 200 {}
C {lab_pin.sym} 540 200 0 0 {name=l74 sig_type=std_logic lab=P2}
N 580 220 540 220 {}
C {lab_pin.sym} 540 220 0 0 {name=l75 sig_type=std_logic lab=P2B}
N 820 40 880 40 {}
C {lab_pin.sym} 880 40 0 1 {name=l76 sig_type=std_logic lab=ua[2]}
N 700 -50 700 -80 {}
C {lab_pin.sym} 700 -80 0 1 {name=l77 sig_type=std_logic lab=VDPWR}
N 700 250 700 280 {}
C {lab_pin.sym} 700 280 0 1 {name=l78 sig_type=std_logic lab=VGND}
T {clock monitors} 1000 -160 0 0 0.3 0.3 {}
C {sky130_stdcells/buf_2.sym} 1100 -80 0 0 {name=xmon0 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N 1060 -80 1020 -80 {}
C {lab_pin.sym} 1020 -80 0 0 {name=l79 sig_type=std_logic lab=CK}
N 1140 -80 1180 -80 {}
C {lab_pin.sym} 1180 -80 0 1 {name=l80 sig_type=std_logic lab=uo_out[0]}
C {sky130_stdcells/buf_2.sym} 1100 0 0 0 {name=xmon1 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N 1060 0 1020 0 {}
C {lab_pin.sym} 1020 0 0 0 {name=l81 sig_type=std_logic lab=P1}
N 1140 0 1180 0 {}
C {lab_pin.sym} 1180 0 0 1 {name=l82 sig_type=std_logic lab=uo_out[1]}
T {unused outputs tied low (one conb_1 each)} -1300 160 0 0 0.3 0.3 {}
C {sky130_stdcells/conb_1.sym} -1240 260 0 0 {name=xtie0 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -1180 280 -1150 280 {}
C {lab_pin.sym} -1150 280 0 1 {name=l83 sig_type=std_logic lab=uo_out[2]}
C {sky130_stdcells/conb_1.sym} -1040 260 0 0 {name=xtie1 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -980 280 -950 280 {}
C {lab_pin.sym} -950 280 0 1 {name=l84 sig_type=std_logic lab=uo_out[3]}
C {sky130_stdcells/conb_1.sym} -840 260 0 0 {name=xtie2 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -780 280 -750 280 {}
C {lab_pin.sym} -750 280 0 1 {name=l85 sig_type=std_logic lab=uo_out[4]}
C {sky130_stdcells/conb_1.sym} -640 260 0 0 {name=xtie3 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -580 280 -550 280 {}
C {lab_pin.sym} -550 280 0 1 {name=l86 sig_type=std_logic lab=uo_out[5]}
C {sky130_stdcells/conb_1.sym} -440 260 0 0 {name=xtie4 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -380 280 -350 280 {}
C {lab_pin.sym} -350 280 0 1 {name=l87 sig_type=std_logic lab=uo_out[6]}
C {sky130_stdcells/conb_1.sym} -240 260 0 0 {name=xtie5 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -180 280 -150 280 {}
C {lab_pin.sym} -150 280 0 1 {name=l88 sig_type=std_logic lab=uo_out[7]}
C {sky130_stdcells/conb_1.sym} -1240 380 0 0 {name=xtie6 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -1180 400 -1150 400 {}
C {lab_pin.sym} -1150 400 0 1 {name=l89 sig_type=std_logic lab=uio_out[0]}
C {sky130_stdcells/conb_1.sym} -1040 380 0 0 {name=xtie7 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -980 400 -950 400 {}
C {lab_pin.sym} -950 400 0 1 {name=l90 sig_type=std_logic lab=uio_out[1]}
C {sky130_stdcells/conb_1.sym} -840 380 0 0 {name=xtie8 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -780 400 -750 400 {}
C {lab_pin.sym} -750 400 0 1 {name=l91 sig_type=std_logic lab=uio_out[2]}
C {sky130_stdcells/conb_1.sym} -640 380 0 0 {name=xtie9 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -580 400 -550 400 {}
C {lab_pin.sym} -550 400 0 1 {name=l92 sig_type=std_logic lab=uio_out[3]}
C {sky130_stdcells/conb_1.sym} -440 380 0 0 {name=xtie10 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -380 400 -350 400 {}
C {lab_pin.sym} -350 400 0 1 {name=l93 sig_type=std_logic lab=uio_out[4]}
C {sky130_stdcells/conb_1.sym} -240 380 0 0 {name=xtie11 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -180 400 -150 400 {}
C {lab_pin.sym} -150 400 0 1 {name=l94 sig_type=std_logic lab=uio_out[5]}
C {sky130_stdcells/conb_1.sym} -1240 500 0 0 {name=xtie12 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -1180 520 -1150 520 {}
C {lab_pin.sym} -1150 520 0 1 {name=l95 sig_type=std_logic lab=uio_out[6]}
C {sky130_stdcells/conb_1.sym} -1040 500 0 0 {name=xtie13 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -980 520 -950 520 {}
C {lab_pin.sym} -950 520 0 1 {name=l96 sig_type=std_logic lab=uio_out[7]}
C {sky130_stdcells/conb_1.sym} -840 500 0 0 {name=xtie14 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -780 520 -750 520 {}
C {lab_pin.sym} -750 520 0 1 {name=l97 sig_type=std_logic lab=uio_oe[0]}
C {sky130_stdcells/conb_1.sym} -640 500 0 0 {name=xtie15 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -580 520 -550 520 {}
C {lab_pin.sym} -550 520 0 1 {name=l98 sig_type=std_logic lab=uio_oe[1]}
C {sky130_stdcells/conb_1.sym} -440 500 0 0 {name=xtie16 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -380 520 -350 520 {}
C {lab_pin.sym} -350 520 0 1 {name=l99 sig_type=std_logic lab=uio_oe[2]}
C {sky130_stdcells/conb_1.sym} -240 500 0 0 {name=xtie17 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -180 520 -150 520 {}
C {lab_pin.sym} -150 520 0 1 {name=l100 sig_type=std_logic lab=uio_oe[3]}
C {sky130_stdcells/conb_1.sym} -1240 620 0 0 {name=xtie18 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -1180 640 -1150 640 {}
C {lab_pin.sym} -1150 640 0 1 {name=l101 sig_type=std_logic lab=uio_oe[4]}
C {sky130_stdcells/conb_1.sym} -1040 620 0 0 {name=xtie19 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -980 640 -950 640 {}
C {lab_pin.sym} -950 640 0 1 {name=l102 sig_type=std_logic lab=uio_oe[5]}
C {sky130_stdcells/conb_1.sym} -840 620 0 0 {name=xtie20 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -780 640 -750 640 {}
C {lab_pin.sym} -750 640 0 1 {name=l103 sig_type=std_logic lab=uio_oe[6]}
C {sky130_stdcells/conb_1.sym} -640 620 0 0 {name=xtie21 VGND=VGND VNB=VGND VPB=VDPWR VPWR=VDPWR prefix=sky130_fd_sc_hd__}
N -580 640 -550 640 {}
C {lab_pin.sym} -550 640 0 1 {name=l104 sig_type=std_logic lab=uio_oe[7]}
T {supply decoupling (fills the free layout area)} 300 300 0 0 0.3 0.3 {}
C {sky130_fd_pr/cap_mim_m3_1.sym} 360 420 0 0 {name=FILL_row1 W=23 L=14 MF=1 model=cap_mim_m3_1 spiceprefix=X}
N 360 390 360 360 {}
C {lab_pin.sym} 360 360 0 1 {name=l105 sig_type=std_logic lab=VDPWR}
N 360 450 360 480 {}
C {lab_pin.sym} 360 480 0 1 {name=l106 sig_type=std_logic lab=VGND}
C {sky130_fd_pr/cap_mim_m3_1.sym} 520 420 0 0 {name=FILL_row3 W=10 L=24 MF=1 model=cap_mim_m3_1 spiceprefix=X}
N 520 390 520 360 {}
C {lab_pin.sym} 520 360 0 1 {name=l107 sig_type=std_logic lab=VDPWR}
N 520 450 520 480 {}
C {lab_pin.sym} 520 480 0 1 {name=l108 sig_type=std_logic lab=VGND}
C {sky130_fd_pr/cap_mim_m3_1.sym} 680 420 0 0 {name=FILL_rowr W=9 L=12 MF=1 model=cap_mim_m3_1 spiceprefix=X}
N 680 390 680 360 {}
C {lab_pin.sym} 680 360 0 1 {name=l109 sig_type=std_logic lab=VDPWR}
N 680 450 680 480 {}
C {lab_pin.sym} 680 480 0 1 {name=l110 sig_type=std_logic lab=VGND}
C {sky130_fd_pr/cap_mim_m3_1.sym} 840 420 0 0 {name=DEC1 W=27 L=27 MF=3 model=cap_mim_m3_1 spiceprefix=X}
N 840 390 840 360 {}
C {lab_pin.sym} 840 360 0 1 {name=l111 sig_type=std_logic lab=VDPWR}
N 840 450 840 480 {}
C {lab_pin.sym} 840 480 0 1 {name=l112 sig_type=std_logic lab=VGND}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1000 420 0 0 {name=DEC2 W=14 L=14 MF=1 model=cap_mim_m3_1 spiceprefix=X}
N 1000 390 1000 360 {}
C {lab_pin.sym} 1000 360 0 1 {name=l113 sig_type=std_logic lab=VDPWR}
N 1000 450 1000 480 {}
C {lab_pin.sym} 1000 480 0 1 {name=l114 sig_type=std_logic lab=VGND}
