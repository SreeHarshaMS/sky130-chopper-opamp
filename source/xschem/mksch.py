"""Writes the xschem schematics + symbols of the chopper op-amp (hand-style: rails, columns, real wires).
usage: python3 tools/mksch.py   (from the project dir)"""
import os
PRJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HDR = 'v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nE {}\n'
PR = 'sky130_fd_pr/'


def xf(px, py, rot, flip):
    if flip:
        px = -px
    return [(px, py), (-py, px), (-px, -py), (py, -px)][rot]


class Sch:
    def __init__(s, name):
        s.name, s.L, s.k = name, [HDR], 0

    def C(s, sym, x, y, rot=0, flip=0, pins=None, **p):
        prop = ' '.join(f'{k}={v}' for k, v in p.items())
        s.L.append(f'C {{{sym}}} {x:g} {y:g} {rot} {flip} {{{prop}}}\n')
        out = {}
        for n, (px, py) in (pins or {}).items():
            dx, dy = xf(px, py, rot, flip)
            out[n] = (x + dx, y + dy)
        return out

    def W(s, *pts):                      # polyline of orthogonal segments
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            s.L.append(f'N {x1:g} {y1:g} {x2:g} {y2:g} {{}}\n')

    def lab(s, pt, net, right=False):    # net label; text left of the point (or right)
        s.k += 1
        s.C('lab_pin.sym', pt[0], pt[1], 0, 1 if right else 0, name=f'l{s.k}', sig_type='std_logic', lab=net)

    def port(s, kind, x, y, net):
        s.k += 1
        s.C(f'{kind}.sym', x, y, 0, 0, name=f'p{s.k}', lab=net)

    def T(s, txt, x, y, size=0.4):
        s.L.append(f'T {{{txt}}} {x:g} {y:g} 0 0 {size} {size} {{}}\n')

    def save(s):
        open(os.path.join(PRJ, s.name + '.sch'), 'w').write(''.join(s.L))


FETP = {'D': (20, -30), 'G': (-20, 0), 'S': (20, 30)}           # nfet3: D top, S bottom
PFETP = {'D': (20, 30), 'G': (-20, 0), 'S': (20, -30)}          # pfet3: S top, D bottom
RESP = {'P': (0, -30), 'M': (0, 30), 'B': (-20, 0)}
CAPP = {'c0': (0, -30), 'c1': (0, 30)}


def fet(sc, kind, name, x, y, W, L, mult=1, flip=0, rot=0, lvt=False):
    n = kind == 'n'
    model = ('nfet_01v8' if n else 'pfet_01v8') + ('_lvt' if lvt else '')
    sym = PR + ('nfet3_' if n else 'pfet3_') + model.split('_', 1)[1] + '.sym'
    return sc.C(sym, x, y, rot, flip, FETP if n else PFETP, name=name, W=W, L=L, nf=1, mult=mult,
                body='VSS' if n else 'VDD', model=model, spiceprefix='X')


def res(sc, name, x, y, L):
    p = sc.C('rx_xhigh.sym', x, y, 0, 0, RESP, name=name, L=L, model='res_xhigh_po_0p35',
             spiceprefix='X', mult=1)
    q = (p['B'][0] - 20, p['B'][1])
    sc.W(p['B'], q)
    sc.lab(q, 'VSS')
    return p


def cap(sc, name, x, y, W, L, rot=0, MF=1):
    return sc.C(PR + 'cap_mim_m3_1.sym', x, y, rot, 0, CAPP, name=name, W=W, L=L, MF=MF, model='cap_mim_m3_1',
                spiceprefix='X')


# ---------------------------------------------------------------- symbols
def sym(name, w, h, pins, title=None):
    """pins: list of (name, side, offset, dir); side L/R/T/B, offset along the edge from the centre."""
    L = ['v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {type=subcircuit\nformat="@name @pinlist @symname"\n'
         'template="name=x1"\n}\nV {}\nS {}\nE {}\n']
    hw, hh = w / 2, h / 2
    L.append(f'P 4 5 {-hw} {-hh} {hw} {-hh} {hw} {hh} {-hw} {hh} {-hw} {-hh} {{}}\n')
    pts = {}
    for n, side, o, d in pins:
        if side == 'L':
            x1, y1, x2, y2, tx, ty, fl = -hw - 20, o, -hw, o, -hw + 4, o - 6, 0
        elif side == 'R':
            x1, y1, x2, y2, tx, ty, fl = hw + 20, o, hw, o, hw - 4, o - 6, 1
        elif side == 'T':
            x1, y1, x2, y2, tx, ty, fl = o, -hh - 20, o, -hh, o + 3, -hh + 2, 0
        else:
            x1, y1, x2, y2, tx, ty, fl = o, hh + 20, o, hh, o + 3, hh - 14, 0
        L.append(f'L 4 {x1} {y1} {x2} {y2} {{}}\n')
        L.append(f'B 5 {x1 - 2.5} {y1 - 2.5} {x1 + 2.5} {y1 + 2.5} {{name={n} dir={d}}}\n')
        L.append(f'T {{{n}}} {tx} {ty} 0 {fl} 0.2 0.2 {{}}\n')
        pts[n] = (x1, y1)
    L.append(f'T {{{title or name}}} 10 {-hh - 34} 0 0 0.22 0.22 {{}}\n')
    L.append(f'T {{@name}} {-hw} {hh + 24} 0 0 0.2 0.2 {{}}\n')
    open(os.path.join(PRJ, name + '.sym'), 'w').write(''.join(L))
    return pts


TGP = sym('tg', 40, 40, [('A', 'L', 0, 'inout'), ('B', 'R', 0, 'inout'), ('EN', 'T', -10, 'in'),
                         ('ENB', 'B', -10, 'in'), ('VDD', 'T', 10, 'inout'), ('VSS', 'B', 10, 'inout')], 'TG')
CHOPPINS = [('A1', 'T', -80, 'inout'), ('A2', 'T', 80, 'inout'), ('B1', 'B', -80, 'inout'), ('B2', 'B', 80, 'inout'),
            ('CK', 'L', -20, 'in'), ('CKB', 'L', 20, 'in')]
CTG = sym('chop_tg', 160, 120, CHOPPINS + [('VDD', 'R', -20, 'inout'), ('VSS', 'R', 20, 'inout')], 'chopper (TG)')
CP = sym('chop_p', 160, 120, CHOPPINS + [('VDD', 'R', 0, 'inout')], 'chopper (PMOS)')
CN = sym('chop_n', 160, 120, CHOPPINS + [('VSS', 'R', 0, 'inout')], 'chopper (NMOS)')
AMP = sym('chopamp', 200, 260, [('INP', 'L', -100, 'in'), ('INN', 'L', -60, 'in'), ('CK', 'L', 0, 'in'),
                                ('CKB', 'L', 20, 'in'), ('P1', 'L', 60, 'in'), ('P1B', 'L', 80, 'in'),
                                ('P2', 'L', 100, 'in'), ('P2B', 'L', 120, 'in'), ('OUT', 'R', -60, 'out'),
                                ('VDD', 'T', 0, 'inout'), ('VSS', 'B', 0, 'inout')], 'chopamp (zero-drift)')


def stub(s, pt, net, dx=0, dy=0, right=False):
    q = (pt[0] + dx, pt[1] + dy)
    s.W(pt, q)
    s.lab(q, net, right)


def tg_labels(s, q, en, enb):
    stub(s, q['EN'], en, dy=-20)
    stub(s, q['ENB'], enb, dy=20)
    stub(s, q['VDD'], 'VDD', dy=-20, right=True)
    stub(s, q['VSS'], 'VSS', dy=20, right=True)


# ---------------------------------------------------------------- tg.sch
s = Sch('tg')
n = fet(s, 'n', 'MN', 200, 0, 1, 0.15, rot=1)          # S left (170,20), D right (230,20), G top
p = fet(s, 'p', 'MP', 200, 100, 1, 0.15, rot=3)          # S left (170,80), D right (230,80), G bottom
s.W(n['S'], (170, 50), p['S']); s.W((170, 50), (100, 50)); s.port('iopin', 100, 50, 'A')
s.W(n['D'], (230, 50), p['D']); s.W((230, 50), (300, 50)); s.port('iopin', 300, 50, 'B')
s.W(n['G'], (200, -50)); s.port('ipin', 200, -50, 'EN')
s.W(p['G'], (200, 150)); s.port('ipin', 200, 150, 'ENB')
s.port('iopin', 20, -50, 'VDD'); s.port('iopin', 20, 150, 'VSS')
s.T('transmission gate (on when EN=1)', 20, -110, 0.3)
s.save()


# ---------------------------------------------------------------- chopper crossbars
def crossbar(name, cell, title, supplies):
    s = Sch(name)
    ys = [0, 150, 300, 450]                        # rows: a1-b1, a1-b2, a2-b1, a2-b2
    conn = [('a1', 'b1', 0), ('a1', 'b2', 1), ('a2', 'b1', 1), ('a2', 'b2', 0)]   # 0: on when CK=1
    bus = {'a1': 80, 'a2': 120, 'b1': 420, 'b2': 380}
    taps = {k: [] for k in bus}
    for i, ((a, b, inv), y) in enumerate(zip(conn, ys)):
        if cell == 'tg':
            q = s.C('tg.sym', 250, y, 0, 0, TGP, name=f'X{i + 1}')
            tg_labels(s, q, *(('CKB', 'CK') if inv else ('CK', 'CKB')))
            pa, pb = q['A'], q['B']
        else:
            q = fet(s, cell, f'M{i + 1}', 250, y - 20, 0.5 if cell == 'n' else 1, 0.15, rot=1)  # S left, D right
            on_ck = (cell == 'n') != bool(inv)       # nmos conducts at gate=1, pmos at gate=0
            stub(s, q['G'], 'CK' if on_ck else 'CKB', dy=-20)
            pa, pb = sorted((q['S'], q['D']))          # left terminal, right terminal
        s.W(pa, (bus[a], pa[1])); s.W(pb, (bus[b], pb[1]))
        taps[a].append(pa[1]); taps[b].append(pb[1])
    ports = {'a1': (0, 0, 'A1'), 'a2': (0, 450, 'A2'), 'b1': (500, 0, 'B1'), 'b2': (500, 450, 'B2')}
    for k, x in bus.items():
        px, py, pn = ports[k]
        yy = sorted(set(taps[k] + [py]))
        s.W(*[(x, v) for v in yy])
        s.W((x, py), (px, py)); s.port('iopin', px, py, pn)
    s.port('ipin', -120, 580, 'CK'); s.port('ipin', -120, 620, 'CKB')
    for i, sp in enumerate(supplies):
        s.port('iopin', 80, 580 + 40 * i, sp)
    s.T(title, -120, -140, 0.35)
    s.T('CK=1: A1-B1, A2-B2 (straight)    CK=0: A1-B2, A2-B1 (crossed)', -120, -100, 0.25)
    s.save()


crossbar('chop_tg', 'tg', 'input chopper (transmission gates)', ['VDD', 'VSS'])
crossbar('chop_p', 'p', 'output chopper at the PMOS folding nodes', ['VDD'])
crossbar('chop_n', 'n', 'chopper at the NMOS mirror', ['VSS'])

# ---------------------------------------------------------------- chopamp.sch (core)
s = Sch('chopamp')
VDDY, VSSY = -500, 220
vt, gt = [], []                                    # rail taps (x)


def tovdd(pt):
    s.W(pt, (pt[0], VDDY)); vt.append(pt[0])


def tovss(pt):
    s.W(pt, (pt[0], VSSY)); gt.append(pt[0])


def gl(pt, net, right=False, d=20):                # gate label on a short stub
    stub(s, pt, net, dx=d if right else -d, right=right)


for i, (k, nm) in enumerate([('ipin', 'INP'), ('ipin', 'INN'), ('ipin', 'CK'), ('ipin', 'CKB'), ('ipin', 'P1'),
                             ('ipin', 'P1B'), ('ipin', 'P2'), ('ipin', 'P2B'), ('opin', 'OUT'), ('iopin', 'VDD'),
                             ('iopin', 'VSS')]):
    s.port(k, -200, -480 + 40 * i, nm)

# A. bias
s.T('BIAS: resistor reference, 0.5 uA units', 60, -620, 0.35)
prev = None
for k in range(5):                                          # RREF: 5 x 17.5 um xhigh-poly segments
    r = res(s, f'RR{k + 1}', 150, -440 + 70 * k, 17.5)
    if prev is None:
        tovdd(r['P'])
    else:
        s.W(prev['M'], r['P'])
    prev = r
m = fet(s, 'n', 'MB0', 130, -40, 5, 4); tovss(m['S'])
s.W(prev['M'], (150, -90), m['D']); s.W((150, -90), (110, -90), m['G']); stub(s, (110, -90), 'NB', dx=-40)


def bias_col(x, top, bot, lvt_top=True):
    pp = fet(s, 'p', top[0], x - 20, -470, top[1], top[2], lvt=lvt_top); tovdd(pp['S'])
    nn = fet(s, 'n', bot[0], x - 20, -170, bot[1], bot[2]); tovss(nn['S'])
    return pp, nn


p, nn = bias_col(350, ('MB2', 2, 16), ('MB1', 1, 4))
s.W(p['D'], (350, -420), nn['D']); s.W((350, -420), (310, -420), p['G']); stub(s, (310, -420), 'PB', dx=-40)
gl(nn['G'], 'NB')
p, nn = bias_col(530, ('MB4', 0.5, 8), ('MB3', 1, 4))
s.W(p['D'], (530, -420), nn['D']); s.W((530, -420), (490, -420), p['G']); stub(s, (490, -420), 'PC', dx=-40)
gl(nn['G'], 'NB')
p, nn = bias_col(710, ('MB5', 2, 16), ('MB6', 0.42, 20))
s.W(p['D'], (710, -230), nn['D']); s.W((710, -230), (670, -230), nn['G']); stub(s, (670, -230), 'NC', dx=-40)
gl(p['G'], 'PB')

# B. input chopper + degenerated NMOS pair
s.T('STAGE 1a: input chopper + degenerated NMOS pair', 880, -620, 0.35)
c = s.C('chop_tg.sym', 1000, -300, 0, 0, CTG, name='XCH1')
stub(s, c['A1'], 'INN', dy=-40); stub(s, c['A2'], 'INP', dy=-40, right=True)
stub(s, c['B1'], 'G1', dy=40); stub(s, c['B2'], 'G2', dy=40, right=True)
gl(c['CK'], 'CK'); gl(c['CKB'], 'CKB'); gl(c['VDD'], 'VDD', True); gl(c['VSS'], 'VSS', True)
m1 = fet(s, 'n', 'M1', 1230, -300, 10, 1, lvt=True); m2 = fet(s, 'n', 'M2', 1430, -300, 10, 1, lvt=True, flip=1)
gl(m1['G'], 'G1'); gl(m2['G'], 'G2', True)
s.W(m1['D'], (1250, -400)); stub(s, (1250, -400), 'D1', dx=-20)
s.W(m2['D'], (1410, -400)); stub(s, (1410, -400), 'D2', dx=20, right=True)
for col, nm, src in ((1250, 'RS1', m1), (1410, 'RS2', m2)):   # 4 x 17.5 um segments per side
    prev = src['S']
    s.lab(src['S'], 'S1' if nm == 'RS1' else 'S2', right=(nm == 'RS2'))
    for k, t in enumerate('abcd'):
        r = res(s, nm + t, col, -210 + 70 * k, 17.5)
        s.W(prev, r['P']); prev = r['M']
    s.W(prev, (col, 60), (1330, 60))
mt = fet(s, 'n', 'MT', 1310, 90, 1, 4); gl(mt['G'], 'NB'); tovss(mt['S'])
s.lab((1330, 60), 'TL', right=True)

# C. folded cascode with output choppers
s.T('STAGE 1b: chopped folded cascode', 1560, -620, 0.35)
xl, xr = 1700, 1860
mp1 = fet(s, 'p', 'MP1', xl - 20, -470, 2, 16, lvt=True); tovdd(mp1['S']); gl(mp1['G'], 'PB')
mp2 = fet(s, 'p', 'MP2', xr + 20, -470, 2, 16, lvt=True, flip=1); tovdd(mp2['S']); gl(mp2['G'], 'PB', True)
c2 = s.C('chop_p.sym', 1780, -340, 0, 0, CP, name='XCH2')
s.W(mp1['D'], (xl, -420), c2['A1']); stub(s, (xl, -420), 'D1', dx=-60)
s.W(mp2['D'], (xr, -420), c2['A2']); stub(s, (xr, -420), 'D2', dx=60, right=True)
gl(c2['CK'], 'CK'); gl(c2['CKB'], 'CKB'); gl(c2['VDD'], 'VDD', True)
mpc1 = fet(s, 'p', 'MPC1', xl - 20, -230, 2, 2, lvt=True); gl(mpc1['G'], 'PC')
mpc2 = fet(s, 'p', 'MPC2', xr + 20, -230, 2, 2, lvt=True, flip=1); gl(mpc2['G'], 'PC', True)
s.W(c2['B1'], mpc1['S']); s.W(c2['B2'], mpc2['S'])
mnc1 = fet(s, 'n', 'MNC1', xl - 20, -110, 1, 4); gl(mnc1['G'], 'NC')
mnc2 = fet(s, 'n', 'MNC2', xr + 20, -110, 1, 4, flip=1); gl(mnc2['G'], 'NC', True)
s.W(mpc1['D'], (xl, -170), mnc1['D']); stub(s, (xl, -170), 'O1', dx=-80)
s.W(mpc2['D'], (xr, -170), mnc2['D']); stub(s, (xr, -170), 'X', dx=100, right=True)
c3 = s.C('chop_n.sym', 1780, 20, 0, 0, CN, name='XCH3')
s.W(mnc1['S'], c3['A1']); s.W(mnc2['S'], c3['A2'])
gl(c3['CK'], 'CK'); gl(c3['CKB'], 'CKB'); gl(c3['VSS'], 'VSS', True)
mn1 = fet(s, 'n', 'MN1', xl - 20, 130, 1, 16); mn2 = fet(s, 'n', 'MN2', xr - 20, 130, 1, 16)
s.W(c3['B1'], mn1['D']); s.W(c3['B2'], mn2['D']); tovss(mn1['S']); tovss(mn2['S'])
gl(mn1['G'], 'O1'); gl(mn2['G'], 'O1')

# D. stage 2 + Miller cap
s.T('STAGE 2: CS + Miller', 2150, -620, 0.35)
m6 = fet(s, 'p', 'M6', 2230, -470, 8, 1.5); tovdd(m6['S']); gl(m6['G'], 'X')
m7 = fet(s, 'n', 'M7', 2230, -170, 10, 4, mult=2); tovss(m7['S']); gl(m7['G'], 'NB')
s.W(m6['D'], (2250, -320), m7['D'])
cm = cap(s, 'CM', 2330, -380, 28, 28, MF=3)
stub(s, cm['c0'], 'X', dy=-20, right=True)
s.W((2250, -320), (2330, -320), (2420, -320)); s.W(cm['c1'], (2330, -320))
s.lab((2330, -320), 'Y', right=True)

# E. ripple notch: ping-pong track/hold sampled at mid chop phase
s.T('NOTCH: ping-pong T/H at mid chop phase', 2420, -620, 0.35)
sta = s.C('tg.sym', 2500, -380, 0, 0, TGP, name='XSTA'); stb = s.C('tg.sym', 2500, -180, 0, 0, TGP, name='XSTB')
s.W((2420, -380), (2420, -320), (2420, -180)); s.W((2420, -380), sta['A']); s.W((2420, -180), stb['A'])
soa = s.C('tg.sym', 2700, -380, 0, 0, TGP, name='XSOA'); sob = s.C('tg.sym', 2700, -180, 0, 0, TGP, name='XSOB')
for q, en, enb in ((sta, 'P1', 'P1B'), (stb, 'P2', 'P2B'), (soa, 'P2', 'P2B'), (sob, 'P1', 'P1B')):
    tg_labels(s, q, en, enb)
cha = cap(s, 'CHA', 2600, -280, 14, 14); chb = cap(s, 'CHB', 2600, -80, 14, 14)
s.W(sta['B'], (2600, -380), soa['A']); s.W((2600, -380), cha['c0'])
s.W(stb['B'], (2600, -180), sob['A']); s.W((2600, -180), chb['c0'])
stub(s, cha['c1'], 'VSS', dy=20, right=True); stub(s, chb['c1'], 'VSS', dy=20, right=True)
s.lab((2600, -380), 'HA', right=True); s.lab((2600, -180), 'HB', right=True)
s.W(soa['B'], (2780, -380), (2780, -280), (2780, -180), sob['B'])

# F. output buffer (5T follower)
s.T('OUTPUT: 5T OTA follower', 2880, -620, 0.35)
m10 = fet(s, 'p', 'M10', 2970, -470, 4, 1, lvt=True, flip=1); m11 = fet(s, 'p', 'M11', 3090, -470, 4, 1, lvt=True)
tovdd(m10['S']); tovdd(m11['S'])
s.W(m10['G'], (3030, -470), m11['G']); s.W(m10['D'], (2950, -420), (3030, -420), (3030, -470))
m8 = fet(s, 'n', 'M8', 2930, -300, 4, 1, lvt=True); m9 = fet(s, 'n', 'M9', 3130, -300, 4, 1, lvt=True, flip=1)
s.W((2950, -420), m8['D']); s.W((2780, -280), (2860, -280), (2860, -300), m8['G']); s.lab((2780, -280), 'Z', right=True)
s.W(m11['D'], (3110, -380), m9['D']); s.W((3110, -380), (3230, -380), (3230, -300), m9['G'])
s.W((3230, -380), (3300, -380)); s.lab((3300, -380), 'OUT', right=True)
m12 = fet(s, 'n', 'M12', 3010, -210, 10, 4); gl(m12['G'], 'NB'); tovss(m12['S'])
s.W(m8['S'], (2950, -240), (3030, -240), m12['D']); s.W(m9['S'], (3110, -240), (3030, -240))
s.T('P8', 2960, -415, 0.2)

# rails
for y, taps, net in ((VDDY, vt, 'VDD'), (VSSY, gt, 'VSS')):
    xs = sorted(set(taps + [40]))
    s.W(*[(x, y) for x in xs]); s.lab((40, y), net)
s.T('chopamp - chopper-stabilised zero-drift op-amp (architecture after Burt and Zhang, TI, JSSC 2006) - team chipverse',
    0, -720, 0.5)
s.save()
print('ok')
