v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
C {ipin.sym} -200 -480 0 0 {name=p1 lab=INP}
C {ipin.sym} -200 -440 0 0 {name=p2 lab=INN}
C {ipin.sym} -200 -400 0 0 {name=p3 lab=CK}
C {ipin.sym} -200 -360 0 0 {name=p4 lab=CKB}
C {ipin.sym} -200 -320 0 0 {name=p5 lab=P1}
C {ipin.sym} -200 -280 0 0 {name=p6 lab=P1B}
C {ipin.sym} -200 -240 0 0 {name=p7 lab=P2}
C {ipin.sym} -200 -200 0 0 {name=p8 lab=P2B}
C {opin.sym} -200 -160 0 0 {name=p9 lab=OUT}
C {iopin.sym} -200 -120 0 0 {name=p10 lab=VDD}
C {iopin.sym} -200 -80 0 0 {name=p11 lab=VSS}
T {BIAS: resistor reference, 0.5 uA units} 60 -620 0 0 0.35 0.35 {}
C {rx_xhigh.sym} 150 -440 0 0 {name=RR1 L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 130 -440 110 -440 {}
C {lab_pin.sym} 110 -440 0 0 {name=l12 sig_type=std_logic lab=VSS}
N 150 -470 150 -500 {}
C {rx_xhigh.sym} 150 -370 0 0 {name=RR2 L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 130 -370 110 -370 {}
C {lab_pin.sym} 110 -370 0 0 {name=l13 sig_type=std_logic lab=VSS}
N 150 -410 150 -400 {}
C {rx_xhigh.sym} 150 -300 0 0 {name=RR3 L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 130 -300 110 -300 {}
C {lab_pin.sym} 110 -300 0 0 {name=l14 sig_type=std_logic lab=VSS}
N 150 -340 150 -330 {}
C {rx_xhigh.sym} 150 -230 0 0 {name=RR4 L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 130 -230 110 -230 {}
C {lab_pin.sym} 110 -230 0 0 {name=l15 sig_type=std_logic lab=VSS}
N 150 -270 150 -260 {}
C {rx_xhigh.sym} 150 -160 0 0 {name=RR5 L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 130 -160 110 -160 {}
C {lab_pin.sym} 110 -160 0 0 {name=l16 sig_type=std_logic lab=VSS}
N 150 -200 150 -190 {}
C {sky130_fd_pr/nfet3_01v8.sym} 130 -40 0 0 {name=MB0 W=5 L=4 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 150 -10 150 220 {}
N 150 -130 150 -90 {}
N 150 -90 150 -70 {}
N 150 -90 110 -90 {}
N 110 -90 110 -40 {}
N 110 -90 70 -90 {}
C {lab_pin.sym} 70 -90 0 0 {name=l17 sig_type=std_logic lab=NB}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 330 -470 0 0 {name=MB2 W=2 L=16 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
N 350 -500 350 -500 {}
C {sky130_fd_pr/nfet3_01v8.sym} 330 -170 0 0 {name=MB1 W=1 L=4 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 350 -140 350 220 {}
N 350 -440 350 -420 {}
N 350 -420 350 -200 {}
N 350 -420 310 -420 {}
N 310 -420 310 -470 {}
N 310 -420 270 -420 {}
C {lab_pin.sym} 270 -420 0 0 {name=l18 sig_type=std_logic lab=PB}
N 310 -170 290 -170 {}
C {lab_pin.sym} 290 -170 0 0 {name=l19 sig_type=std_logic lab=NB}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 510 -470 0 0 {name=MB4 W=0.5 L=8 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
N 530 -500 530 -500 {}
C {sky130_fd_pr/nfet3_01v8.sym} 510 -170 0 0 {name=MB3 W=1 L=4 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 530 -140 530 220 {}
N 530 -440 530 -420 {}
N 530 -420 530 -200 {}
N 530 -420 490 -420 {}
N 490 -420 490 -470 {}
N 490 -420 450 -420 {}
C {lab_pin.sym} 450 -420 0 0 {name=l20 sig_type=std_logic lab=PC}
N 490 -170 470 -170 {}
C {lab_pin.sym} 470 -170 0 0 {name=l21 sig_type=std_logic lab=NB}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 690 -470 0 0 {name=MB5 W=2 L=16 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
N 710 -500 710 -500 {}
C {sky130_fd_pr/nfet3_01v8.sym} 690 -170 0 0 {name=MB6 W=0.42 L=20 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 710 -140 710 220 {}
N 710 -440 710 -230 {}
N 710 -230 710 -200 {}
N 710 -230 670 -230 {}
N 670 -230 670 -170 {}
N 670 -230 630 -230 {}
C {lab_pin.sym} 630 -230 0 0 {name=l22 sig_type=std_logic lab=NC}
N 670 -470 650 -470 {}
C {lab_pin.sym} 650 -470 0 0 {name=l23 sig_type=std_logic lab=PB}
T {STAGE 1a: input chopper + degenerated NMOS pair} 880 -620 0 0 0.35 0.35 {}
C {chop_tg.sym} 1000 -300 0 0 {name=XCH1}
N 920 -380 920 -420 {}
C {lab_pin.sym} 920 -420 0 0 {name=l24 sig_type=std_logic lab=INN}
N 1080 -380 1080 -420 {}
C {lab_pin.sym} 1080 -420 0 1 {name=l25 sig_type=std_logic lab=INP}
N 920 -220 920 -180 {}
C {lab_pin.sym} 920 -180 0 0 {name=l26 sig_type=std_logic lab=G1}
N 1080 -220 1080 -180 {}
C {lab_pin.sym} 1080 -180 0 1 {name=l27 sig_type=std_logic lab=G2}
N 900 -320 880 -320 {}
C {lab_pin.sym} 880 -320 0 0 {name=l28 sig_type=std_logic lab=CK}
N 900 -280 880 -280 {}
C {lab_pin.sym} 880 -280 0 0 {name=l29 sig_type=std_logic lab=CKB}
N 1100 -320 1120 -320 {}
C {lab_pin.sym} 1120 -320 0 1 {name=l30 sig_type=std_logic lab=VDD}
N 1100 -280 1120 -280 {}
C {lab_pin.sym} 1120 -280 0 1 {name=l31 sig_type=std_logic lab=VSS}
C {sky130_fd_pr/nfet3_01v8_lvt.sym} 1230 -300 0 0 {name=M1 W=10 L=1 nf=1 mult=1 body=VSS model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet3_01v8_lvt.sym} 1430 -300 0 1 {name=M2 W=10 L=1 nf=1 mult=1 body=VSS model=nfet_01v8_lvt spiceprefix=X}
N 1210 -300 1190 -300 {}
C {lab_pin.sym} 1190 -300 0 0 {name=l32 sig_type=std_logic lab=G1}
N 1450 -300 1470 -300 {}
C {lab_pin.sym} 1470 -300 0 1 {name=l33 sig_type=std_logic lab=G2}
N 1250 -330 1250 -400 {}
N 1250 -400 1230 -400 {}
C {lab_pin.sym} 1230 -400 0 0 {name=l34 sig_type=std_logic lab=D1}
N 1410 -330 1410 -400 {}
N 1410 -400 1430 -400 {}
C {lab_pin.sym} 1430 -400 0 1 {name=l35 sig_type=std_logic lab=D2}
C {lab_pin.sym} 1250 -270 0 0 {name=l36 sig_type=std_logic lab=S1}
C {rx_xhigh.sym} 1250 -210 0 0 {name=RS1a L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 1230 -210 1210 -210 {}
C {lab_pin.sym} 1210 -210 0 0 {name=l37 sig_type=std_logic lab=VSS}
N 1250 -270 1250 -240 {}
C {rx_xhigh.sym} 1250 -140 0 0 {name=RS1b L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 1230 -140 1210 -140 {}
C {lab_pin.sym} 1210 -140 0 0 {name=l38 sig_type=std_logic lab=VSS}
N 1250 -180 1250 -170 {}
C {rx_xhigh.sym} 1250 -70 0 0 {name=RS1c L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 1230 -70 1210 -70 {}
C {lab_pin.sym} 1210 -70 0 0 {name=l39 sig_type=std_logic lab=VSS}
N 1250 -110 1250 -100 {}
C {rx_xhigh.sym} 1250 0 0 0 {name=RS1d L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 1230 0 1210 0 {}
C {lab_pin.sym} 1210 0 0 0 {name=l40 sig_type=std_logic lab=VSS}
N 1250 -40 1250 -30 {}
N 1250 30 1250 60 {}
N 1250 60 1330 60 {}
C {lab_pin.sym} 1410 -270 0 1 {name=l41 sig_type=std_logic lab=S2}
C {rx_xhigh.sym} 1410 -210 0 0 {name=RS2a L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 1390 -210 1370 -210 {}
C {lab_pin.sym} 1370 -210 0 0 {name=l42 sig_type=std_logic lab=VSS}
N 1410 -270 1410 -240 {}
C {rx_xhigh.sym} 1410 -140 0 0 {name=RS2b L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 1390 -140 1370 -140 {}
C {lab_pin.sym} 1370 -140 0 0 {name=l43 sig_type=std_logic lab=VSS}
N 1410 -180 1410 -170 {}
C {rx_xhigh.sym} 1410 -70 0 0 {name=RS2c L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 1390 -70 1370 -70 {}
C {lab_pin.sym} 1370 -70 0 0 {name=l44 sig_type=std_logic lab=VSS}
N 1410 -110 1410 -100 {}
C {rx_xhigh.sym} 1410 0 0 0 {name=RS2d L=17.5 model=res_xhigh_po_0p35 spiceprefix=X mult=1}
N 1390 0 1370 0 {}
C {lab_pin.sym} 1370 0 0 0 {name=l45 sig_type=std_logic lab=VSS}
N 1410 -40 1410 -30 {}
N 1410 30 1410 60 {}
N 1410 60 1330 60 {}
C {sky130_fd_pr/nfet3_01v8.sym} 1310 90 0 0 {name=MT W=1 L=4 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 1290 90 1270 90 {}
C {lab_pin.sym} 1270 90 0 0 {name=l46 sig_type=std_logic lab=NB}
N 1330 120 1330 220 {}
C {lab_pin.sym} 1330 60 0 1 {name=l47 sig_type=std_logic lab=TL}
T {STAGE 1b: chopped folded cascode} 1560 -620 0 0 0.35 0.35 {}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 1680 -470 0 0 {name=MP1 W=2 L=16 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
N 1700 -500 1700 -500 {}
N 1660 -470 1640 -470 {}
C {lab_pin.sym} 1640 -470 0 0 {name=l48 sig_type=std_logic lab=PB}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 1880 -470 0 1 {name=MP2 W=2 L=16 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
N 1860 -500 1860 -500 {}
N 1900 -470 1920 -470 {}
C {lab_pin.sym} 1920 -470 0 1 {name=l49 sig_type=std_logic lab=PB}
C {chop_p.sym} 1780 -340 0 0 {name=XCH2}
N 1700 -440 1700 -420 {}
N 1700 -420 1700 -420 {}
N 1700 -420 1640 -420 {}
C {lab_pin.sym} 1640 -420 0 0 {name=l50 sig_type=std_logic lab=D1}
N 1860 -440 1860 -420 {}
N 1860 -420 1860 -420 {}
N 1860 -420 1920 -420 {}
C {lab_pin.sym} 1920 -420 0 1 {name=l51 sig_type=std_logic lab=D2}
N 1680 -360 1660 -360 {}
C {lab_pin.sym} 1660 -360 0 0 {name=l52 sig_type=std_logic lab=CK}
N 1680 -320 1660 -320 {}
C {lab_pin.sym} 1660 -320 0 0 {name=l53 sig_type=std_logic lab=CKB}
N 1880 -340 1900 -340 {}
C {lab_pin.sym} 1900 -340 0 1 {name=l54 sig_type=std_logic lab=VDD}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 1680 -230 0 0 {name=MPC1 W=2 L=2 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
N 1660 -230 1640 -230 {}
C {lab_pin.sym} 1640 -230 0 0 {name=l55 sig_type=std_logic lab=PC}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 1880 -230 0 1 {name=MPC2 W=2 L=2 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
N 1900 -230 1920 -230 {}
C {lab_pin.sym} 1920 -230 0 1 {name=l56 sig_type=std_logic lab=PC}
N 1700 -260 1700 -260 {}
N 1860 -260 1860 -260 {}
C {sky130_fd_pr/nfet3_01v8.sym} 1680 -110 0 0 {name=MNC1 W=1 L=4 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 1660 -110 1640 -110 {}
C {lab_pin.sym} 1640 -110 0 0 {name=l57 sig_type=std_logic lab=NC}
C {sky130_fd_pr/nfet3_01v8.sym} 1880 -110 0 1 {name=MNC2 W=1 L=4 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 1900 -110 1920 -110 {}
C {lab_pin.sym} 1920 -110 0 1 {name=l58 sig_type=std_logic lab=NC}
N 1700 -200 1700 -170 {}
N 1700 -170 1700 -140 {}
N 1700 -170 1620 -170 {}
C {lab_pin.sym} 1620 -170 0 0 {name=l59 sig_type=std_logic lab=O1}
N 1860 -200 1860 -170 {}
N 1860 -170 1860 -140 {}
N 1860 -170 1960 -170 {}
C {lab_pin.sym} 1960 -170 0 1 {name=l60 sig_type=std_logic lab=X}
C {chop_n.sym} 1780 20 0 0 {name=XCH3}
N 1700 -80 1700 -60 {}
N 1860 -80 1860 -60 {}
N 1680 0 1660 0 {}
C {lab_pin.sym} 1660 0 0 0 {name=l61 sig_type=std_logic lab=CK}
N 1680 40 1660 40 {}
C {lab_pin.sym} 1660 40 0 0 {name=l62 sig_type=std_logic lab=CKB}
N 1880 20 1900 20 {}
C {lab_pin.sym} 1900 20 0 1 {name=l63 sig_type=std_logic lab=VSS}
C {sky130_fd_pr/nfet3_01v8.sym} 1680 130 0 0 {name=MN1 W=1 L=16 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet3_01v8.sym} 1840 130 0 0 {name=MN2 W=1 L=16 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 1700 100 1700 100 {}
N 1860 100 1860 100 {}
N 1700 160 1700 220 {}
N 1860 160 1860 220 {}
N 1660 130 1640 130 {}
C {lab_pin.sym} 1640 130 0 0 {name=l64 sig_type=std_logic lab=O1}
N 1820 130 1800 130 {}
C {lab_pin.sym} 1800 130 0 0 {name=l65 sig_type=std_logic lab=O1}
T {STAGE 2: CS + Miller} 2150 -620 0 0 0.35 0.35 {}
C {sky130_fd_pr/pfet3_01v8.sym} 2230 -470 0 0 {name=M6 W=8 L=1.5 nf=1 mult=1 body=VDD model=pfet_01v8 spiceprefix=X}
N 2250 -500 2250 -500 {}
N 2210 -470 2190 -470 {}
C {lab_pin.sym} 2190 -470 0 0 {name=l66 sig_type=std_logic lab=X}
C {sky130_fd_pr/nfet3_01v8.sym} 2230 -170 0 0 {name=M7 W=10 L=4 nf=1 mult=2 body=VSS model=nfet_01v8 spiceprefix=X}
N 2250 -140 2250 220 {}
N 2210 -170 2190 -170 {}
C {lab_pin.sym} 2190 -170 0 0 {name=l67 sig_type=std_logic lab=NB}
N 2250 -440 2250 -320 {}
N 2250 -320 2250 -200 {}
C {sky130_fd_pr/cap_mim_m3_1.sym} 2330 -380 0 0 {name=CM W=28 L=28 MF=3 model=cap_mim_m3_1 spiceprefix=X}
N 2330 -410 2330 -430 {}
C {lab_pin.sym} 2330 -430 0 1 {name=l68 sig_type=std_logic lab=X}
N 2250 -320 2330 -320 {}
N 2330 -320 2420 -320 {}
N 2330 -350 2330 -320 {}
C {lab_pin.sym} 2330 -320 0 1 {name=l69 sig_type=std_logic lab=Y}
T {NOTCH: ping-pong T/H at mid chop phase} 2420 -620 0 0 0.35 0.35 {}
C {tg.sym} 2500 -380 0 0 {name=XSTA}
C {tg.sym} 2500 -180 0 0 {name=XSTB}
N 2420 -380 2420 -320 {}
N 2420 -320 2420 -180 {}
N 2420 -380 2460 -380 {}
N 2420 -180 2460 -180 {}
C {tg.sym} 2700 -380 0 0 {name=XSOA}
C {tg.sym} 2700 -180 0 0 {name=XSOB}
N 2490 -420 2490 -440 {}
C {lab_pin.sym} 2490 -440 0 0 {name=l70 sig_type=std_logic lab=P1}
N 2490 -340 2490 -320 {}
C {lab_pin.sym} 2490 -320 0 0 {name=l71 sig_type=std_logic lab=P1B}
N 2510 -420 2510 -440 {}
C {lab_pin.sym} 2510 -440 0 1 {name=l72 sig_type=std_logic lab=VDD}
N 2510 -340 2510 -320 {}
C {lab_pin.sym} 2510 -320 0 1 {name=l73 sig_type=std_logic lab=VSS}
N 2490 -220 2490 -240 {}
C {lab_pin.sym} 2490 -240 0 0 {name=l74 sig_type=std_logic lab=P2}
N 2490 -140 2490 -120 {}
C {lab_pin.sym} 2490 -120 0 0 {name=l75 sig_type=std_logic lab=P2B}
N 2510 -220 2510 -240 {}
C {lab_pin.sym} 2510 -240 0 1 {name=l76 sig_type=std_logic lab=VDD}
N 2510 -140 2510 -120 {}
C {lab_pin.sym} 2510 -120 0 1 {name=l77 sig_type=std_logic lab=VSS}
N 2690 -420 2690 -440 {}
C {lab_pin.sym} 2690 -440 0 0 {name=l78 sig_type=std_logic lab=P2}
N 2690 -340 2690 -320 {}
C {lab_pin.sym} 2690 -320 0 0 {name=l79 sig_type=std_logic lab=P2B}
N 2710 -420 2710 -440 {}
C {lab_pin.sym} 2710 -440 0 1 {name=l80 sig_type=std_logic lab=VDD}
N 2710 -340 2710 -320 {}
C {lab_pin.sym} 2710 -320 0 1 {name=l81 sig_type=std_logic lab=VSS}
N 2690 -220 2690 -240 {}
C {lab_pin.sym} 2690 -240 0 0 {name=l82 sig_type=std_logic lab=P1}
N 2690 -140 2690 -120 {}
C {lab_pin.sym} 2690 -120 0 0 {name=l83 sig_type=std_logic lab=P1B}
N 2710 -220 2710 -240 {}
C {lab_pin.sym} 2710 -240 0 1 {name=l84 sig_type=std_logic lab=VDD}
N 2710 -140 2710 -120 {}
C {lab_pin.sym} 2710 -120 0 1 {name=l85 sig_type=std_logic lab=VSS}
C {sky130_fd_pr/cap_mim_m3_1.sym} 2600 -280 0 0 {name=CHA W=14 L=14 MF=1 model=cap_mim_m3_1 spiceprefix=X}
C {sky130_fd_pr/cap_mim_m3_1.sym} 2600 -80 0 0 {name=CHB W=14 L=14 MF=1 model=cap_mim_m3_1 spiceprefix=X}
N 2540 -380 2600 -380 {}
N 2600 -380 2660 -380 {}
N 2600 -380 2600 -310 {}
N 2540 -180 2600 -180 {}
N 2600 -180 2660 -180 {}
N 2600 -180 2600 -110 {}
N 2600 -250 2600 -230 {}
C {lab_pin.sym} 2600 -230 0 1 {name=l86 sig_type=std_logic lab=VSS}
N 2600 -50 2600 -30 {}
C {lab_pin.sym} 2600 -30 0 1 {name=l87 sig_type=std_logic lab=VSS}
C {lab_pin.sym} 2600 -380 0 1 {name=l88 sig_type=std_logic lab=HA}
C {lab_pin.sym} 2600 -180 0 1 {name=l89 sig_type=std_logic lab=HB}
N 2740 -380 2780 -380 {}
N 2780 -380 2780 -280 {}
N 2780 -280 2780 -180 {}
N 2780 -180 2740 -180 {}
T {OUTPUT: 5T OTA follower} 2880 -620 0 0 0.35 0.35 {}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 2970 -470 0 1 {name=M10 W=4 L=1 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/pfet3_01v8_lvt.sym} 3090 -470 0 0 {name=M11 W=4 L=1 nf=1 mult=1 body=VDD model=pfet_01v8_lvt spiceprefix=X}
N 2950 -500 2950 -500 {}
N 3110 -500 3110 -500 {}
N 2990 -470 3030 -470 {}
N 3030 -470 3070 -470 {}
N 2950 -440 2950 -420 {}
N 2950 -420 3030 -420 {}
N 3030 -420 3030 -470 {}
C {sky130_fd_pr/nfet3_01v8_lvt.sym} 2930 -300 0 0 {name=M8 W=4 L=1 nf=1 mult=1 body=VSS model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet3_01v8_lvt.sym} 3130 -300 0 1 {name=M9 W=4 L=1 nf=1 mult=1 body=VSS model=nfet_01v8_lvt spiceprefix=X}
N 2950 -420 2950 -330 {}
N 2780 -280 2860 -280 {}
N 2860 -280 2860 -300 {}
N 2860 -300 2910 -300 {}
C {lab_pin.sym} 2780 -280 0 1 {name=l90 sig_type=std_logic lab=Z}
N 3110 -440 3110 -380 {}
N 3110 -380 3110 -330 {}
N 3110 -380 3230 -380 {}
N 3230 -380 3230 -300 {}
N 3230 -300 3150 -300 {}
N 3230 -380 3300 -380 {}
C {lab_pin.sym} 3300 -380 0 1 {name=l91 sig_type=std_logic lab=OUT}
C {sky130_fd_pr/nfet3_01v8.sym} 3010 -210 0 0 {name=M12 W=10 L=4 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
N 2990 -210 2970 -210 {}
C {lab_pin.sym} 2970 -210 0 0 {name=l92 sig_type=std_logic lab=NB}
N 3030 -180 3030 220 {}
N 2950 -270 2950 -240 {}
N 2950 -240 3030 -240 {}
N 3030 -240 3030 -240 {}
N 3110 -270 3110 -240 {}
N 3110 -240 3030 -240 {}
T {P8} 2960 -415 0 0 0.2 0.2 {}
N 40 -500 150 -500 {}
N 150 -500 350 -500 {}
N 350 -500 530 -500 {}
N 530 -500 710 -500 {}
N 710 -500 1700 -500 {}
N 1700 -500 1860 -500 {}
N 1860 -500 2250 -500 {}
N 2250 -500 2950 -500 {}
N 2950 -500 3110 -500 {}
C {lab_pin.sym} 40 -500 0 0 {name=l93 sig_type=std_logic lab=VDD}
N 40 220 150 220 {}
N 150 220 350 220 {}
N 350 220 530 220 {}
N 530 220 710 220 {}
N 710 220 1330 220 {}
N 1330 220 1700 220 {}
N 1700 220 1860 220 {}
N 1860 220 2250 220 {}
N 2250 220 3030 220 {}
C {lab_pin.sym} 40 220 0 0 {name=l94 sig_type=std_logic lab=VSS}
T {chopamp - chopper-stabilised zero-drift op-amp (architecture after Burt and Zhang, TI, JSSC 2006) - team chipverse} 0 -720 0 0 0.5 0.5 {}
