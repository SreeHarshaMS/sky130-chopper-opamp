v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {CLOCK GENERATOR: Johnson divide-by-16 (CLK = 16 x f_chop), sample phase T/4 + S1S0 x T/16} 0 -220 0 0 0.45 0.45 {}
C {sky130_stdcells/dfrtp_1.sym} 300 0 0 0 {name=XF0 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/dfrtp_1.sym} 560 0 0 0 {name=XF1 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/dfrtp_1.sym} 820 0 0 0 {name=XF2 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/dfrtp_1.sym} 1080 0 0 0 {name=XF3 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/dfrtp_1.sym} 1340 0 0 0 {name=XF4 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/dfrtp_1.sym} 1600 0 0 0 {name=XF5 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/dfrtp_1.sym} 1860 0 0 0 {name=XF6 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/dfrtp_1.sym} 2120 0 0 0 {name=XF7 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/inv_1.sym} 110 0 0 0 {name=XI7 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
N 150 0 210 0 {}
N 70 0 50 0 {}
C {lab_pin.sym} 50 0 0 0 {name=l1 sig_type=std_logic lab=Q7}
N 390 -20 430 -20 {}
N 430 -20 430 0 {}
N 430 0 470 0 {}
N 430 -20 430 -40 {}
C {lab_pin.sym} 430 -40 0 1 {name=l2 sig_type=std_logic lab=Q0}
N 650 -20 690 -20 {}
N 690 -20 690 0 {}
N 690 0 730 0 {}
N 690 -20 690 -40 {}
C {lab_pin.sym} 690 -40 0 1 {name=l3 sig_type=std_logic lab=Q1}
N 910 -20 950 -20 {}
N 950 -20 950 0 {}
N 950 0 990 0 {}
N 950 -20 950 -40 {}
C {lab_pin.sym} 950 -40 0 1 {name=l4 sig_type=std_logic lab=Q2}
N 1170 -20 1210 -20 {}
N 1210 -20 1210 0 {}
N 1210 0 1250 0 {}
N 1210 -20 1210 -40 {}
C {lab_pin.sym} 1210 -40 0 1 {name=l5 sig_type=std_logic lab=Q3}
N 1430 -20 1470 -20 {}
N 1470 -20 1470 0 {}
N 1470 0 1510 0 {}
N 1470 -20 1470 -40 {}
C {lab_pin.sym} 1470 -40 0 1 {name=l6 sig_type=std_logic lab=Q4}
N 1690 -20 1730 -20 {}
N 1730 -20 1730 0 {}
N 1730 0 1770 0 {}
N 1730 -20 1730 -40 {}
C {lab_pin.sym} 1730 -40 0 1 {name=l7 sig_type=std_logic lab=Q5}
N 1950 -20 1990 -20 {}
N 1990 -20 1990 0 {}
N 1990 0 2030 0 {}
N 1990 -20 1990 -40 {}
C {lab_pin.sym} 1990 -40 0 1 {name=l8 sig_type=std_logic lab=Q6}
N 2210 -20 2250 -20 {}
C {lab_pin.sym} 2250 -20 0 1 {name=l9 sig_type=std_logic lab=Q7}
N 60 -80 210 -80 {}
N 210 -80 470 -80 {}
N 470 -80 730 -80 {}
N 730 -80 990 -80 {}
N 990 -80 1250 -80 {}
N 1250 -80 1510 -80 {}
N 1510 -80 1770 -80 {}
N 1770 -80 2030 -80 {}
C {ipin.sym} 60 -80 0 0 {name=p10 lab=CLK}
N 210 -80 210 -20 {}
N 470 -80 470 -20 {}
N 730 -80 730 -20 {}
N 990 -80 990 -20 {}
N 1250 -80 1250 -20 {}
N 1510 -80 1510 -20 {}
N 1770 -80 1770 -20 {}
N 2030 -80 2030 -20 {}
N 60 50 210 50 {}
N 210 50 470 50 {}
N 470 50 730 50 {}
N 730 50 990 50 {}
N 990 50 1250 50 {}
N 1250 50 1510 50 {}
N 1510 50 1770 50 {}
N 1770 50 2030 50 {}
C {ipin.sym} 60 50 0 0 {name=p11 lab=RSTB}
N 210 50 210 20 {}
N 470 50 470 20 {}
N 730 50 730 20 {}
N 990 50 990 20 {}
N 1250 50 1250 20 {}
N 1510 50 1510 20 {}
N 1770 50 1770 20 {}
N 2030 50 2030 20 {}
T {CLK} 70 -100 0 0 0.25 0.25 {}
T {RSTB} 70 54 0 0 0.25 0.25 {}
T {sample phase select} 220 180 0 0 0.3 0.3 {}
T {non-overlapping track phases} 600 150 0 0 0.3 0.3 {}
C {sky130_stdcells/mux4_1.sym} 300 330 0 0 {name=XMX VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
N 260 270 240 270 {}
C {lab_pin.sym} 240 270 0 0 {name=l12 sig_type=std_logic lab=Q4}
N 260 310 240 310 {}
C {lab_pin.sym} 240 310 0 0 {name=l13 sig_type=std_logic lab=Q5}
N 260 350 240 350 {}
C {lab_pin.sym} 240 350 0 0 {name=l14 sig_type=std_logic lab=Q6}
N 260 390 240 390 {}
C {lab_pin.sym} 240 390 0 0 {name=l15 sig_type=std_logic lab=Q7}
N 260 430 220 430 {}
C {ipin.sym} 220 430 0 0 {name=p16 lab=S0}
N 260 460 220 460 {}
C {ipin.sym} 220 460 0 0 {name=p17 lab=S1}
C {sky130_stdcells/inv_1.sym} 480 250 0 0 {name=XIS VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/nor2_1.sym} 680 250 0 0 {name=XN1 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/nor2_1.sym} 680 410 0 0 {name=XN2 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/clkdlybuf4s25_1.sym} 900 250 0 0 {name=XD1 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/clkdlybuf4s25_1.sym} 900 410 0 0 {name=XD2 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
N 340 330 400 330 {}
N 400 330 400 250 {}
N 400 250 440 250 {}
N 400 330 400 390 {}
N 400 390 620 390 {}
T {S} 405 320 0 0 0.25 0.25 {}
N 520 250 560 250 {}
N 560 250 560 230 {}
N 560 230 620 230 {}
T {SB} 525 232 0 0 0.2 0.2 {}
N 740 250 800 250 {}
N 800 250 860 250 {}
N 740 410 800 410 {}
N 800 410 860 410 {}
N 940 250 960 250 {}
C {lab_pin.sym} 960 250 0 1 {name=l18 sig_type=std_logic lab=P1D}
N 940 410 960 410 {}
C {lab_pin.sym} 960 410 0 1 {name=l19 sig_type=std_logic lab=P2D}
N 620 270 600 270 {}
C {lab_pin.sym} 600 270 0 0 {name=l20 sig_type=std_logic lab=P2D}
N 620 430 600 430 {}
C {lab_pin.sym} 600 430 0 0 {name=l21 sig_type=std_logic lab=P1D}
C {sky130_stdcells/or2_1.sym} 1120 170 0 0 {name=XO1 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/or2_1.sym} 1120 490 0 0 {name=XO2 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
N 800 250 800 150 {}
N 800 150 1060 150 {}
N 800 410 800 470 {}
N 800 470 1060 470 {}
T {P1N} 805 235 0 0 0.2 0.2 {}
T {P2N} 805 395 0 0 0.2 0.2 {}
N 1060 190 1040 190 {}
C {lab_pin.sym} 1040 190 0 0 {name=l22 sig_type=std_logic lab=NENB}
N 1060 510 1040 510 {}
C {lab_pin.sym} 1040 510 0 0 {name=l23 sig_type=std_logic lab=NENB}
C {sky130_stdcells/inv_1.sym} 1300 170 0 0 {name=XI1 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/inv_1.sym} 1300 490 0 0 {name=XI2 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
N 1180 170 1210 170 {}
N 1210 170 1260 170 {}
N 1210 170 1210 130 {}
N 1210 130 1420 130 {}
C {opin.sym} 1420 130 0 0 {name=p24 lab=P1}
N 1340 170 1420 170 {}
C {opin.sym} 1420 170 0 0 {name=p25 lab=P1B}
N 1180 490 1210 490 {}
N 1210 490 1260 490 {}
N 1210 490 1210 450 {}
N 1210 450 1420 450 {}
C {opin.sym} 1420 450 0 0 {name=p26 lab=P2}
N 1340 490 1420 490 {}
C {opin.sym} 1420 490 0 0 {name=p27 lab=P2B}
C {sky130_stdcells/inv_1.sym} 1120 620 0 0 {name=XIN VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
N 1080 620 1040 620 {}
C {ipin.sym} 1040 620 0 0 {name=p28 lab=NEN}
N 1160 620 1180 620 {}
C {lab_pin.sym} 1180 620 0 1 {name=l29 sig_type=std_logic lab=NENB}
T {NEN=0: both T/H switches stay closed (notch off)} 1000 660 0 0 0.25 0.25 {}
T {chopper clock (CHEN=0 holds the choppers straight)} 220 740 0 0 0.3 0.3 {}
C {sky130_stdcells/inv_1.sym} 300 840 0 0 {name=XIC VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/or2_1.sym} 500 840 0 0 {name=XOC VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/inv_2.sym} 680 840 0 0 {name=XIK VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
C {sky130_stdcells/inv_2.sym} 840 840 0 0 {name=XIK2 VGND=VSS VNB=VSS VPB=VDD VPWR=VDD prefix=sky130_fd_sc_hd__}
N 260 840 220 840 {}
C {ipin.sym} 220 840 0 0 {name=p30 lab=CHEN}
N 340 840 380 840 {}
N 380 840 380 860 {}
N 380 860 440 860 {}
N 440 820 420 820 {}
C {lab_pin.sym} 420 820 0 0 {name=l31 sig_type=std_logic lab=Q0}
N 560 840 640 840 {}
T {CKI} 570 822 0 0 0.2 0.2 {}
N 720 840 750 840 {}
N 750 840 800 840 {}
N 750 840 750 900 {}
N 750 900 960 900 {}
C {opin.sym} 960 900 0 0 {name=p32 lab=CKB}
N 880 840 960 840 {}
C {opin.sym} 960 840 0 0 {name=p33 lab=CK}
C {iopin.sym} 60 980 0 0 {name=p34 lab=VDD}
C {iopin.sym} 60 1020 0 0 {name=p35 lab=VSS}
