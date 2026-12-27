v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
C {sky130_fd_pr/nfet3_01v8.sym} 200 0 1 0 {name=MN W=1 L=0.15 nf=1 mult=1 body=VSS model=nfet_01v8 spiceprefix=X}
C {sky130_fd_pr/pfet3_01v8.sym} 200 100 3 0 {name=MP W=1 L=0.15 nf=1 mult=1 body=VDD model=pfet_01v8 spiceprefix=X}
N 170 20 170 50 {}
N 170 50 170 80 {}
N 170 50 100 50 {}
C {iopin.sym} 100 50 0 0 {name=p1 lab=A}
N 230 20 230 50 {}
N 230 50 230 80 {}
N 230 50 300 50 {}
C {iopin.sym} 300 50 0 0 {name=p2 lab=B}
N 200 -20 200 -50 {}
C {ipin.sym} 200 -50 0 0 {name=p3 lab=EN}
N 200 120 200 150 {}
C {ipin.sym} 200 150 0 0 {name=p4 lab=ENB}
C {iopin.sym} 20 -50 0 0 {name=p5 lab=VDD}
C {iopin.sym} 20 150 0 0 {name=p6 lab=VSS}
T {transmission gate (on when EN=1)} 20 -110 0 0 0.3 0.3 {}
