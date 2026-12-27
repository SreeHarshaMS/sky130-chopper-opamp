"""PVT sweep of the open-loop AC response (static clocks, clamped xhigh model). Writes pvt_ac.txt."""
import subprocess, itertools, re, os
from concurrent.futures import ThreadPoolExecutor

base = open('tb_ac.cir').read()
assert 'VIN INP 0 1.0' in base and ' tt\n' in base


def num(o, k):
    m = re.search(r'^%s\s*=\s*(\S+)' % k, o, re.M)
    return float(m.group(1)) if m else float('nan')


def run(c, t, v):
    s = base.replace(' tt\n', ' %s\n' % c, 1).replace('VDD VDD 0 1.8', 'VDD VDD 0 %g' % v)
    s = s.replace('VIN INP 0 1.0', 'VIN INP 0 1.0\n.temp %g' % t)
    s = s.replace('meas ac pm find ph when g=0', 'let phd=ph-180\nmeas ac pm find phd when g=0')
    n = 'pvt_%s_%g_%g.cir' % (c, t, v)
    open(n, 'w').write(s)
    o = subprocess.run(['ngspice', '-b', n], capture_output=True, text=True).stdout
    os.remove(n)
    pm = num(o, 'pm')
    while pm < 0:
        pm += 360
    return c, t, v, num(o, 'a0'), num(o, 'fu') / 1e3, pm


cs = list(itertools.product(['tt', 'ss', 'ff', 'sf', 'fs'], [-40, 27, 125], [1.62, 1.8, 1.98]))
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(lambda a: run(*a), cs))
with open('pvt_ac.txt', 'w') as f:
    for r in res:
        f.write('%s %4d %.2f  A0 %6.1f dB  fu %6.1f kHz  PM %5.1f deg\n' % r)
a = [r[3] for r in res]; fu = [r[4] for r in res]; pm = [r[5] for r in res]
print(f'{len(res)} corners: A0 {min(a):.1f}..{max(a):.1f} dB, fu {min(fu):.1f}..{max(fu):.1f} kHz, PM {min(pm):.1f}..{max(pm):.1f} deg')
