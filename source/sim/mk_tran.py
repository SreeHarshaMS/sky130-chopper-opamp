# transient testbench generator (ideal clocks): python3 mk_tran.py  (writes t_*.cir)
# env: MC_T chop period (s), MC_NET netlist, MC_CK1D -> separate input-chopper clock CK1 delayed by this (s)
import os
tpl = '''* tran: unity follower, offset vos={vos} chop={chop} notch={notch}
.lib "{pdk}/libs.tech/ngspice/sky130.lib.spice" {corner}
.include {net}
.include res_xhigh_vclamp.spice
.temp {temp}
VDD VDD 0 {vdd}
VIN INP 0 {vin}
XA VDD 0 INP OUT OUT CK CKB P1 P1B P2 P2B {ck1ports}chopamp vos={vos}
CL OUT 0 20p
{clk}
.option method=gear reltol=1e-4
.control
tran 5n {tstop}u
meas tran vavg avg v(out) from={t0}u to={tstop}u
meas tran vmax max v(out) from={t0}u to={tstop}u
meas tran vmin min v(out) from={t0}u to={tstop}u
wrdata {name}.dat v(out) v(xa.y) v(xa.z)
.endc
.end
'''
T = float(os.environ.get('MC_T', '2e-6')); tr = 5e-9; nov = 20e-9


def pulse(n, delay, width, period, inv=False):
    v0, v1 = (0, 1.8) if not inv else (1.8, 0)
    return f'V{n} {n} 0 PULSE({v0} {v1} {delay} {tr} {tr} {width} {period})'


def clocks(chop, notch, sd=0):
    L = []
    if chop:
        L += [pulse('CK', 0, T / 2 - tr, T), pulse('CKB', 0, T / 2 - tr, T, True)]
    else:
        L += ['VCK CK 0 1.8', 'VCKB CKB 0 0']
    if notch:
        w = T / 2 - 2 * nov - tr
        L += [pulse('P1', T / 4 + nov + sd, w, T), pulse('P1B', T / 4 + nov + sd, w, T, True),
              pulse('P2', 3 * T / 4 + nov + sd, w, T), pulse('P2B', 3 * T / 4 + nov + sd, w, T, True)]
    else:
        L += ['VP1 P1 0 1.8', 'VP1B P1B 0 0', 'VP2 P2 0 1.8', 'VP2B P2B 0 0']
    d = os.environ.get('MC_CK1D')
    if d is not None:
        if chop:
            L += [pulse('CK1', float(d), T / 2 - tr, T), pulse('CK1B', float(d), T / 2 - tr, T, True)]
        else:
            L += ['VCK1 CK1 0 1.8', 'VCK1B CK1B 0 0']
    return '\n'.join(L)


def make(name, vos, chop, notch, corner='tt', temp=27, vdd=1.8, vin=1.0, tstop=300, t0=200, sd=0):
    ck1 = 'CK1 CK1B ' if os.environ.get('MC_CK1D') is not None else ''
    open(name + '.cir', 'w').write(tpl.format(
        net=os.environ.get('MC_NET', 'chopamp_vc.spice'), pdk=os.path.expanduser('~/sky130A'), vos=vos, chop=chop,
        notch=notch, corner=corner, temp=temp, vdd=vdd, vin=vin, clk=clocks(chop, notch, sd), ck1ports=ck1,
        name=name, tstop=tstop, t0=t0))


if __name__ == '__main__':
    for a in [('t_off', 3e-3, 0, 0), ('t_chop', 3e-3, 1, 0), ('t_both', 3e-3, 1, 1), ('t_zero', 0, 1, 1)]:
        make(*a)
