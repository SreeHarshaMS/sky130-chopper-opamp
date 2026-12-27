v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
C {sky130_fd_pr/pfet3_01v8.sym} 250 -20 1 0 {name=M1 W=1 L=0.15 nf=1 mult=1 body=VDD model=pfet_01v8 spiceprefix=X}
N 250 -40 250 -60 {}
C {lab_pin.sym} 250 -60 0 0 {name=l1 sig_type=std_logic lab=CKB}
N 220 0 80 0 {}
N 280 0 420 0 {}
C {sky130_fd_pr/pfet3_01v8.sym} 250 130 1 0 {name=M2 W=1 L=0.15 nf=1 mult=1 body=VDD model=pfet_01v8 spiceprefix=X}
N 250 110 250 90 {}
C {lab_pin.sym} 250 90 0 0 {name=l2 sig_type=std_logic lab=CK}
N 220 150 80 150 {}
N 280 150 380 150 {}
C {sky130_fd_pr/pfet3_01v8.sym} 250 280 1 0 {name=M3 W=1 L=0.15 nf=1 mult=1 body=VDD model=pfet_01v8 spiceprefix=X}
N 250 260 250 240 {}
C {lab_pin.sym} 250 240 0 0 {name=l3 sig_type=std_logic lab=CK}
N 220 300 120 300 {}
N 280 300 420 300 {}
C {sky130_fd_pr/pfet3_01v8.sym} 250 430 1 0 {name=M4 W=1 L=0.15 nf=1 mult=1 body=VDD model=pfet_01v8 spiceprefix=X}
N 250 410 250 390 {}
C {lab_pin.sym} 250 390 0 0 {name=l4 sig_type=std_logic lab=CKB}
N 220 450 120 450 {}
N 280 450 380 450 {}
N 80 0 80 150 {}
N 80 0 0 0 {}
C {iopin.sym} 0 0 0 0 {name=p5 lab=A1}
N 120 300 120 450 {}
N 120 450 0 450 {}
C {iopin.sym} 0 450 0 0 {name=p6 lab=A2}
N 420 0 420 300 {}
N 420 0 500 0 {}
C {iopin.sym} 500 0 0 0 {name=p7 lab=B1}
N 380 150 380 450 {}
N 380 450 500 450 {}
C {iopin.sym} 500 450 0 0 {name=p8 lab=B2}
C {ipin.sym} -120 580 0 0 {name=p9 lab=CK}
C {ipin.sym} -120 620 0 0 {name=p10 lab=CKB}
C {iopin.sym} 80 580 0 0 {name=p11 lab=VDD}
T {output chopper at the PMOS folding nodes} -120 -140 0 0 0.35 0.35 {}
T {CK=1: A1-B1, A2-B2 (straight)    CK=0: A1-B2, A2-B1 (crossed)} -120 -100 0 0 0.25 0.25 {}
