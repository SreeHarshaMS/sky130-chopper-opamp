v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
C {tg.sym} 250 0 0 0 {name=X1}
N 240 -40 240 -60 {}
C {lab_pin.sym} 240 -60 0 0 {name=l1 sig_type=std_logic lab=CK}
N 240 40 240 60 {}
C {lab_pin.sym} 240 60 0 0 {name=l2 sig_type=std_logic lab=CKB}
N 260 -40 260 -60 {}
C {lab_pin.sym} 260 -60 0 1 {name=l3 sig_type=std_logic lab=VDD}
N 260 40 260 60 {}
C {lab_pin.sym} 260 60 0 1 {name=l4 sig_type=std_logic lab=VSS}
N 210 0 80 0 {}
N 290 0 420 0 {}
C {tg.sym} 250 150 0 0 {name=X2}
N 240 110 240 90 {}
C {lab_pin.sym} 240 90 0 0 {name=l5 sig_type=std_logic lab=CKB}
N 240 190 240 210 {}
C {lab_pin.sym} 240 210 0 0 {name=l6 sig_type=std_logic lab=CK}
N 260 110 260 90 {}
C {lab_pin.sym} 260 90 0 1 {name=l7 sig_type=std_logic lab=VDD}
N 260 190 260 210 {}
C {lab_pin.sym} 260 210 0 1 {name=l8 sig_type=std_logic lab=VSS}
N 210 150 80 150 {}
N 290 150 380 150 {}
C {tg.sym} 250 300 0 0 {name=X3}
N 240 260 240 240 {}
C {lab_pin.sym} 240 240 0 0 {name=l9 sig_type=std_logic lab=CKB}
N 240 340 240 360 {}
C {lab_pin.sym} 240 360 0 0 {name=l10 sig_type=std_logic lab=CK}
N 260 260 260 240 {}
C {lab_pin.sym} 260 240 0 1 {name=l11 sig_type=std_logic lab=VDD}
N 260 340 260 360 {}
C {lab_pin.sym} 260 360 0 1 {name=l12 sig_type=std_logic lab=VSS}
N 210 300 120 300 {}
N 290 300 420 300 {}
C {tg.sym} 250 450 0 0 {name=X4}
N 240 410 240 390 {}
C {lab_pin.sym} 240 390 0 0 {name=l13 sig_type=std_logic lab=CK}
N 240 490 240 510 {}
C {lab_pin.sym} 240 510 0 0 {name=l14 sig_type=std_logic lab=CKB}
N 260 410 260 390 {}
C {lab_pin.sym} 260 390 0 1 {name=l15 sig_type=std_logic lab=VDD}
N 260 490 260 510 {}
C {lab_pin.sym} 260 510 0 1 {name=l16 sig_type=std_logic lab=VSS}
N 210 450 120 450 {}
N 290 450 380 450 {}
N 80 0 80 150 {}
N 80 0 0 0 {}
C {iopin.sym} 0 0 0 0 {name=p17 lab=A1}
N 120 300 120 450 {}
N 120 450 0 450 {}
C {iopin.sym} 0 450 0 0 {name=p18 lab=A2}
N 420 0 420 300 {}
N 420 0 500 0 {}
C {iopin.sym} 500 0 0 0 {name=p19 lab=B1}
N 380 150 380 450 {}
N 380 450 500 450 {}
C {iopin.sym} 500 450 0 0 {name=p20 lab=B2}
C {ipin.sym} -120 580 0 0 {name=p21 lab=CK}
C {ipin.sym} -120 620 0 0 {name=p22 lab=CKB}
C {iopin.sym} 80 580 0 0 {name=p23 lab=VDD}
C {iopin.sym} 80 620 0 0 {name=p24 lab=VSS}
T {input chopper (transmission gates)} -120 -140 0 0 0.35 0.35 {}
T {CK=1: A1-B1, A2-B2 (straight)    CK=0: A1-B2, A2-B1 (crossed)} -120 -100 0 0 0.25 0.25 {}
