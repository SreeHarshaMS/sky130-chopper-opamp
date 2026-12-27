"""Monte Carlo (sky130 tt_mm device mismatch), unity-gain follower at 1.0 V, ideal clocks, sample delay 125 ns.
Per seed: static offset with chopping off (op) and averaged offset with chopping + notch on (tran).
usage: python3 mc.py N [jobs]   -> mc.txt
"""
import subprocess, re, sys, os
from concurrent.futures import ThreadPoolExecutor
import mk_tran

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
TAG = os.environ.get("MC_TAG", "")
J = int(sys.argv[2]) if len(sys.argv) > 2 else 4


def deck(seed):
    mk_tran.make(f'mc{TAG}{seed}', 0, 1, 1, tstop=160, t0=110, sd=125e-9)
    s = open(f'mc{TAG}{seed}.cir').read()
    s = s.replace('sky130.lib.spice" tt', 'sky130.lib.spice" tt_mm').replace('.option method=gear', f'.option seed={seed}\n.option method=gear')
    # chopping-off offset: op with CK static high, both T/H closed (source values at t=0 are CK=0 ... use separate alter)
    s = s.replace('.control\n', '.control\nsave v(out)\n')
    s = s.replace('wrdata', '* wrdata')
    open(f'mc{TAG}{seed}.cir', 'w').write(s)
    o = s.replace('tran 5n 160u', 'alter VCK dc=1.8\nalter VCKB dc=0\nop\nprint v(out)')
    o = re.sub(r'meas tran .*\n', '', o)
    # make the clock sources static so op uses the straight chopper state
    o = re.sub(r'VCK CK 0 PULSE\([^)]*\)', 'VCK CK 0 1.8', o)
    o = re.sub(r'VCKB CKB 0 PULSE\([^)]*\)', 'VCKB CKB 0 0', o)
    o = re.sub(r'VCK1 CK1 0 PULSE\([^)]*\)', 'VCK1 CK1 0 1.8', o)
    o = re.sub(r'VCK1B CK1B 0 PULSE\([^)]*\)', 'VCK1B CK1B 0 0', o)
    o = re.sub(r'V(P1|P2) (P1|P2) 0 PULSE\([^)]*\)', lambda m: f'V{m.group(1)} {m.group(2)} 0 1.8', o)
    o = re.sub(r'V(P1B|P2B) (P1B|P2B) 0 PULSE\([^)]*\)', lambda m: f'V{m.group(1)} {m.group(2)} 0 0', o)
    open(f'mco{TAG}{seed}.cir', 'w').write(o)


def run(seed):
    deck(seed)
    a = subprocess.run(['ngspice', '-b', f'mco{TAG}{seed}.cir'], capture_output=True, text=True).stdout
    b = subprocess.run(['ngspice', '-b', f'mc{TAG}{seed}.cir'], capture_output=True, text=True).stdout
    off = re.search(r'^v\(out\)\s*=\s*(\S+)', a, re.M)
    ch = re.search(r'^vavg\s*=\s*(\S+)', b, re.M)
    vmax = re.search(r'^vmax\s*=\s*(\S+)', b, re.M); vmin = re.search(r'^vmin\s*=\s*(\S+)', b, re.M)
    for f in (f'mc{TAG}{seed}.cir', f'mco{TAG}{seed}.cir'):
        os.remove(f)
    r = lambda m: (float(m.group(1)) - 1.0) * 1e6 if m else float('nan')
    return seed, r(off), r(ch), (r(vmax) - r(vmin)) if vmax and vmin else float('nan')


def main():
    with ThreadPoolExecutor(J) as ex:
        res = list(ex.map(run, range(1, N + 1)))
    report(res)


def report(res):
    import statistics as st
    f = open('mc%s.txt' % os.environ.get('MC_TAG', ''), 'w')
    for s_, a, b, p in res:
        f.write(f'seed {s_:3d}  offset chop off {a:9.1f} uV   chop+notch on {b:7.1f} uV   ripple p-p {p:6.1f} uV\n')
    A = [x[1] for x in res if x[1] == x[1]]; B = [x[2] for x in res if x[2] == x[2]]; P = [x[3] for x in res if x[3] == x[3]]
    line = (f'N={len(A)}: chop off mean {st.mean(A):.1f} sigma {st.pstdev(A):.1f} max|.| {max(map(abs, A)):.1f} uV;  '
            f'chop on mean {st.mean(B):.1f} sigma {st.pstdev(B):.1f} max|.| {max(map(abs, B)):.1f} uV;  ripple p-p max {max(P):.1f} uV')
    f.write(line + '\n')
    f.close()
    print(open('mc%s.txt' % os.environ.get('MC_TAG', '')).read())


if __name__ == '__main__':
    main()
