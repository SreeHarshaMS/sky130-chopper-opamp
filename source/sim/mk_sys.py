# system testbench: clkgen + chopamp, unity follower. python3 mk_sys.py
import os
PDK=os.path.expanduser('~/sky130A')
tpl='''* sys: vos={vos} chen={chen} nen={nen} sel={sel} {corner} {temp}C {vdd}V
.lib "{pdk}/libs.tech/ngspice/sky130.lib.spice" {corner}
.include "{pdk}/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice"
.include chopamp_vc.spice
.include res_xhigh_vclamp.spice
.include clkgen.spice
.temp {temp}
VDD VDD 0 {vdd}
VIN INP 0 {vin}
VCLK CLK 0 PULSE(0 {vdd} 0 2n 2n {th} {tc})
VRST RSTB 0 PULSE(0 {vdd} 50n 2n 2n 1 2)
VCE CHEN 0 {ce}
VNE NEN 0 {ne}
VS0 S0 0 {s0}
VS1 S1 0 {s1}
XG CLK RSTB CHEN NEN S0 S1 CK CKB P1 P1B P2 P2B VDD 0 clkgen
XA VDD 0 INP OUT OUT CK CKB P1 P1B P2 P2B chopamp vos={vos}
CL OUT 0 20p
.option method=gear reltol=1e-4
.control
save v(out) v(xa.y) v(ck) v(p1) v(p2) vdd#branch
tran 5n {tstop}u
meas tran vavg avg v(out) from={t0}u to={tstop}u
meas tran vmax max v(out) from={t0}u to={tstop}u
meas tran vmin min v(out) from={t0}u to={tstop}u
meas tran idd avg vdd#branch from={t0}u to={tstop}u
wrdata {name}.dat v(out) v(xa.y) v(ck) v(p1) v(p2)
.endc
.end
'''
def make(name,vos=3e-3,chen=1,nen=1,sel=1,corner='tt',temp=27,vdd=1.8,vin=1.0,fclk=8e6,tstop=300,t0=200):
    tc=1/fclk
    open(name+'.cir','w').write(tpl.format(pdk=PDK,vos=vos,chen=chen,nen=nen,sel=sel,corner=corner,temp=temp,vdd=vdd,vin=vin,
        th=tc/2-2e-9,tc=tc,ce=vdd*chen,ne=vdd*nen,s0=vdd*(sel&1),s1=vdd*(sel>>1&1),tstop=tstop,t0=t0,name=name))
if __name__=='__main__':
    make('s_off',chen=0,nen=0); make('s_chop',nen=0)
    for k in range(4): make('s_sel%d'%k,sel=k)
    make('s_zero',vos=0,sel=1)
