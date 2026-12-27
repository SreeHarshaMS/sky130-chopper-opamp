"""Tiny Tapeout 1x2 analog top cell for the chopper op-amp (sky130A: 161.00 x 225.76 um, all pins on met4, no met5).

Rows (bottom -> top), each a Strip (rails at the bottom, routing channel above):
  row0: input chopper, ripple-notch T/H switches + hold caps, stage 2, output buffer   (analog pins enter here)
  row1: stage 1: degenerated input pair, folded cascode, folding/mirror choppers, degeneration resistors
  row2: bias network + reference resistor, Miller cap
  row3: clock generator + clock monitors (std cells)                                   (digital pins enter here)
Right of the rows: one met3 spine per net used in several rows.  Left: two met4 power stripes over met1/met2 buses.
Top: a tie row (one conb_1 under every unused output).
"""
import os, sys, math
import devlib, netlist, stdcells, magtools
from strip import Strip, CP
from magtools import Mag
from blockflow import MAG, LAY

TOP = os.environ.get('TT_TOP', 'tt_um_fabx_chopamp')
W, H = 32200, 45152                 # 161.00 x 225.76 um
XR = 1440                           # x of the rows' origin
Y0 = 600
ROW_GAP = 40                        # rows sit 0.2 um apart (facing layers differ)
VCC, GND = 'VDPWR', 'VGND'
POWER = ('VGND', 'VNB', 'VPB', 'VPWR')
FMAX = 5.0                           # widest finger (um); wider devices are split (netgen merges parallel fingers)

devlib.GEN['pl'] = 'sky130_fd_pr__pfet_01v8_lvt'
devlib.PASSIVES.update({
    'mim_w14_l14': 'sky130::sky130_fd_pr__cap_mim_m3_1 x w 14 l 14 nx 1 ny 1 dc 0 bconnect 0 tconnect 0 ccov 100',
    'mim_w28_l28': 'sky130::sky130_fd_pr__cap_mim_m3_1 x w 28 l 28 nx 1 ny 1 dc 0 bconnect 0 tconnect 0 ccov 100',
})
import json
FILL = json.load(open(os.path.join(os.path.dirname(LAY), 'fillers.json')))
for _w, _l in FILL.values():
    devlib.PASSIVES[f'mim_w{_w}_l{_l}'] = (f'sky130::sky130_fd_pr__cap_mim_m3_1 x w {_w} l {_l} nx 1 ny 1 dc 0 '
                                         'bconnect 0 tconnect 0 ccov 100')
KIND = {'sky130_fd_pr__nfet_01v8': 'n', 'sky130_fd_pr__pfet_01v8': 'p', 'sky130_fd_pr__nfet_01v8_lvt': 'nl',
        'sky130_fd_pr__pfet_01v8_lvt': 'pl'}

ENT_B = {'ua[0]': 'ua[0]', 'ua[1]': 'ua[1]', 'ua[2]': 'ua[2]'}
ENT_T = ['clk', 'rst_n', 'ui_in[0]', 'ui_in[1]', 'ui_in[2]', 'ui_in[3]', 'uo_out[0]', 'uo_out[1]']
TIED = [f'uo_out[{i}]' for i in range(2, 8)] + [f'uio_out[{i}]' for i in range(8)] + [f'uio_oe[{i}]' for i in range(8)]


def pins():
    """Template pins (tt_analog_1x2.def): name -> (x1, y1, x2, y2) on met4, internal units."""
    names = (['ena', 'clk', 'rst_n'] + [f'ui_in[{i}]' for i in range(8)] + [f'uio_in[{i}]' for i in range(8)]
             + [f'uo_out[{i}]' for i in range(8)] + [f'uio_out[{i}]' for i in range(8)] + [f'uio_oe[{i}]' for i in range(8)])
    p = {n: (29348 - 552 * k - 30, H - 200, 29348 - 552 * k + 30, H) for k, n in enumerate(names)}
    p.update({f'ua[{i}]': (30452 - 3864 * i - 90, 0, 30452 - 3864 * i + 90, 200) for i in range(8)})
    return p


def flatten(sub, cell, prefix='', conn=None):
    """Flat instance list of `cell` (hierarchical names joined by '_', internal nets prefixed)."""
    conn = conn or {}
    out = {}
    for i in sub[cell]['inst']:
        m = i['model']
        nets = {k: conn.get(v, (prefix + v) if prefix and v not in (VCC, GND) else v) for k, v in i['conn'].items()}
        name = prefix + i['name']
        if m in sub:
            ports = sub[m]['ports']
            inner = dict(zip(ports, [nets[p] for p in ports]))
            out.update(flatten(sub, m, name + '_', inner))
        else:
            out[name] = dict(name=name, model=m, conn=nets, params=i['params'])
    return out


def core():
    sub = netlist.read(os.path.join(LAY, 'tt_lvs.spice'))
    return flatten(sub, TOP)


def sel(top, *prefixes, order=None):
    names = [n for n in top if n.startswith(prefixes)]
    return sorted(names, key=order) if order else names


def rows_of(top):
    a = 'xamp_'
    # row0: notch, stage 2 and output first; the input chopper CH1 last (right end): its CK/CKB and G1/G2 tracks
    # stay short and never pass the hold capacitors, and it sits next to the IN+/IN- pads
    row0 = ([a + t + '_' + d for t in ('XSTA', 'XSTB') for d in ('XMN', 'XMP')] + [a + 'XCHA', a + 'XCHB']
            + [a + t + '_' + d for t in ('XSOA', 'XSOB') for d in ('XMN', 'XMP')]
            + [a + n for n in ('XM6', 'XM8', 'XM9', 'XM10', 'XM11', 'XM12')]
            + [a + 'XCH1_' + x for x in ('X1_XMN', 'X1_XMP', 'X2_XMN', 'X2_XMP', 'X3_XMN', 'X3_XMP', 'X4_XMN', 'X4_XMP')])
    row1 = ([a + n for n in ('XM1', 'XMT', 'XM2')] + [a + 'XCH2_XM%d' % k for k in (1, 2, 3, 4)]
            + [a + n for n in ('XMPC1', 'XMPC2', 'XMNC1', 'XMNC2')] + [a + 'XCH3_XM%d' % k for k in (1, 2, 3, 4)]
            + [a + n for n in ('XMN1', 'XMN2')])
    row2 = [a + n for n in ('XMB0', 'XMB1', 'XMB2', 'XMB3', 'XMB4', 'XMB5', 'XMB6', 'XM7')]
    row3 = [a + 'XCM']
    rowr = ([a + 'XRR%d' % k for k in range(1, 6)] + [a + n for n in ('XMP1', 'XMP2')]
            + [a + n for n in ('XRS1a', 'XRS1b', 'XRS1c', 'XRS1d', 'XRS2a', 'XRS2b', 'XRS2c', 'XRS2d')])
    clk = ['xclk_XI7'] + ['xclk_XF%d' % k for k in range(8)] + ['xclk_' + n for n in (
        'XMX', 'XIS', 'XN1', 'XD1', 'XN2', 'XD2', 'XIN', 'XO1', 'XI1', 'XO2', 'XI2', 'XIC', 'XOC', 'XIK', 'XIK2')]
    row4 = clk + ['xmon0', 'xmon1']
    rowd = ['XDEC1', 'XDEC2']                      # decoupling row: fills the band under the std cells
    rows = {'row1': row1, 'row2': row2, 'row3': row3, 'rowr': rowr}
    for r in sorted(FILL):                         # row-end filler decaps (fillers.json)
        rows[r].append('XFILL_' + r)
    return [('row0', row0), ('row1', row1), ('row2', row2), ('row3', row3), ('rowr', rowr), ('rowd', rowd),
            ('row4', row4)]


def place(s, inst):
    m, c = inst['model'], inst['conn']
    if m.startswith('sky130_fd_sc_hd__'):
        s.cell(m.replace('sky130_fd_sc_hd__', ''), inst['name'], {k: v for k, v in c.items() if k not in POWER})
    elif 'cap_mim' in m:
        cell = 'mim_w%s_l%s' % (inst['params']['W'], inst['params']['L'])
        for k in range(int(inst['params'].get('m', inst['params'].get('MF', 1)))):
            s.mim(c['c0'], c['c1'], cell, f"{inst['name']}_{k}")
    elif 'res_xhigh' in m:
        assert c['B'] == GND and float(inst['params']['L']) == 17.5, inst
        s.res(c['P'], c['M'], 'rx_l17p5', inst['name'])
    else:
        s.end_section()
        Wd, L = float(inst['params']['W']), float(inst['params']['L'])
        mult = int(inst['params'].get('mult', inst['params'].get('m', 1))) * int(inst['params'].get('nf', 1))
        nfin = math.ceil(Wd / FMAX - 1e-9)
        for u in range(mult):
            for k in range(nfin):
                s.dev(KIND[m], round(Wd / nfin, 3), L, d=c['D'], g=c['G'], s=c['S'], name=f'{inst["name"]}_{u}_{k}')


def devices(top):
    devs = set()
    for i in top.values():
        if i['model'] in KIND:
            Wd, L = float(i['params']['W']), float(i['params']['L'])
            nfin = math.ceil(Wd / FMAX - 1e-9)
            devs.add((KIND[i['model']], round(Wd / nfin, 3), L))
    return sorted(devs)


def via1(m, x, y):
    m.rect('metal1', x - 26, y - 40, x + 26, y + 40); m.rect('via1', x - 26, y - 26, x + 26, y + 26)
    m.rect('metal2', x - 26, y - 40, x + 26, y + 40)


def via2(m, x, y):
    m.rect('metal2', x - 40, y - 40, x + 40, y + 40); m.rect('via2', x - 28, y - 28, x + 28, y + 28)
    m.rect('metal3', x - 40, y - 40, x + 40, y + 40)


def via3(m, x, y):
    m.rect('metal3', x - 40, y - 40, x + 40, y + 40); m.rect('via3', x - 32, y - 32, x + 32, y + 32)
    m.rect('metal4', x - 40, y - 40, x + 40, y + 40)


def nets_of(names, top):
    return {v for x in names for k, v in top[x]['conn'].items() if k not in POWER} - {VCC, GND}


def build(dry=False):
    top = core()
    ROWS = rows_of(top)
    placed = {n for _, insts in ROWS for n in insts}
    ties = {n for n in top if n.startswith('xtie')}
    assert placed | ties == set(top), ('unplaced', sorted(set(top) - placed - ties), sorted(placed - set(top)))
    devlib.build(devices(top))
    devlib.build_passives()
    rx = os.path.join(devlib.LIB, 'rx_l17p5.mag')      # URPM mask hint (2 kohm/sq implant): urpm/rpm.1 need a 1.27 um wide region
    t = open(rx).read()
    if 'MASKHINTS_URPM' not in t:
        open(rx, 'w').write(t.replace('string library sky130\n', 'string library sky130\nstring MASKHINTS_URPM -150 -2210 150 2210\n'))
    P = pins()
    cx = lambda r: (r[0] + r[2]) // 2
    ent = {'row0': [(n, 0, 'b') for n in ENT_B], 'row4': [(n, 0, 't') for n in ENT_T]}
    rownets = {r: nets_of(insts, top) | {e[0] for e in ent.get(r, [])} for r, insts in ROWS}
    allnets = sorted(set().union(*rownets.values()))
    gl = [n for n in allnets if sum(n in r for r in rownets.values()) > 1]
    widths = {}
    for r, insts in ROWS:
        s = Strip(r, power=(VCC, GND))
        for x in insts:
            place(s, top[x])
        widths[r] = s.x
    if dry:
        return widths, gl
    LIM_T = widths['row4'] - 400
    ent = {'row0': [(n, cx(P[n]) - XR, 'b') for n in ENT_B], 'row4': [(n, min(cx(P[n]) - XR, LIM_T - 160 * k), 't') for k, n in enumerate(sorted(ENT_T, key=lambda n: -P[n][0]))]}
    rownets = {r: nets_of(insts, top) | {e[0] for e in ent.get(r, [])} for r, insts in ROWS}
    xs0 = math.ceil((max(widths.values()) + 600) / CP) * CP
    # spine order: clocks together at the left, DC bias nets as shields between them and the sensitive nets;
    # the input-pair gates G1/G2 sit side by side with a DC net on each side (symmetric coupling)
    ORDER = ['CK', 'CKB', 'P1', 'P1B', 'P2', 'P2B', 'xamp_NB', 'xamp_NC', 'xamp_Y', 'xamp_X', 'xamp_PB',
             'xamp_D1', 'xamp_D2', 'xamp_PC', 'xamp_G1', 'xamp_G2', 'xamp_TL', 'xamp_S1', 'xamp_S2']
    gl = sorted(gl, key=lambda n: ORDER.index(n) if n in ORDER else len(ORDER))
    spines = {n: xs0 + k * CP for k, n in enumerate(gl)}
    rows, y = [], Y0
    for r, insts in ROWS:
        s = Strip(r, power=(VCC, GND))
        for x in insts:
            place(s, top[x])
        for e in ent.get(r, []):
            s.entry(*e)
        info = s.finish(path=os.path.join(MAG, f'{r}.mag'), spines={n: x for n, x in spines.items() if n in rownets[r]})
        rows.append([r, info, y])
        y += info['bbox'][3] + ROW_GAP
    ytop3 = H - 2200
    assert rows[-1][2] + rows[-1][1]['bbox'][3] <= ytop3, ('rows too tall', (rows[-1][2] + rows[-1][1]['bbox'][3]) / 200, ytop3 / 200)
    rows[-1][2] = ytop3 - rows[-1][1]['bbox'][3]
    return assemble(rows, spines, P), rows, spines, widths


def assemble(rows, spines, P):
    m = Mag(TOP)
    xmax = XR + max(spines.values()) + 400
    assert xmax <= W - 200, ('too wide', xmax / 200)
    jy = {}
    for r, info, y in rows:
        m.use(r, r, XR, y, info['bbox'])
        m.rect('metal1', 600, y, XR, y + 96)
        m.rect('metal2', 1200, y + 160, XR, y + 320)
        for n, (x, yy) in info['junctions'].items():
            jy.setdefault(n, []).append(y + yy)
    # power: GND bus (met1) under the VGND stripe, VCC bus (met2) under the VDPWR stripe; met4 stripes, stitched
    ylo, yhi = 500, H - 500
    for x1, kind in ((200, 'g'), (800, 'v')):
        m.rect('metal4', x1, ylo, x1 + 400, yhi)
        m.rect('metal3', x1 + 50, ylo, x1 + 350, yhi)
        if kind == 'g':
            m.rect('metal1', x1, 300, x1 + 400, H - 300); m.rect('metal2', x1 + 50, ylo, x1 + 350, yhi)
        else:
            m.rect('metal2', x1, 300, x1 + 400, H - 300)
        for yv in range(ylo + 200, yhi - 150, 400):
            if kind == 'g':
                via1(m, x1 + 200, yv)
            via2(m, x1 + 200, yv); via3(m, x1 + 200, yv)
    m.label('metal4', (200, ylo, 600, yhi), 'VGND', port=1, use='ground')
    m.label('metal4', (800, ylo, 1200, yhi), 'VDPWR', port=2, use='power')
    np_ = 3
    for n, ys in jy.items():
        if len(ys) > 1:
            m.rect('metal3', XR + spines[n] - 40, min(ys) - 40, XR + spines[n] + 40, max(ys) + 40)
    r0, r3 = rows[0], rows[-1]
    lab = {}
    for n in ENT_B:                                  # analog: met4 pad above the pin, via3, met3 riser into row0
        pr = P[n]
        xs = XR + r0[1]['entries'][(n, 'b')]
        m.rect('metal4', *pr)
        m.rect('metal4', min(pr[0], xs - 40), 200, max(pr[2], xs + 40), 460)
        via3(m, xs, 380)
        m.rect('metal3', xs - 40, 340, xs + 40, r0[2])
        lab[n] = pr
    xs_of = {n: XR + r3[1]['entries'][(n, 't')] for n in ENT_T}
    xp_of = {n: (P[n][0] + P[n][2]) // 2 for n in ENT_T}
    # jog k must lie below the stub of every pin j inside its x span (stub j runs from its jog level up to the pin)
    below = {k: {j for j in ENT_T if j != k and min(xs_of[k], xp_of[k]) - 120 <= xp_of[j] <= max(xs_of[k], xp_of[k]) + 120}
             for k in ENT_T}
    order, left = [], set(ENT_T)
    while left:
        free = sorted([k for k in left if not any(k in below[j] for j in left if j != k)], key=lambda n: -xp_of[n])
        assert free, ('jog level cycle', {k: below[k] for k in left})
        order.append(free[0]); left.remove(free[0])
    for k, n in enumerate(order):
        pr = P[n]
        xp = (pr[0] + pr[2]) // 2
        xs = XR + r3[1]['entries'][(n, 't')]
        y = H - 2160 + 160 * k
        m.rect('metal4', *pr)
        m.rect('metal4', xp - 40, y - 40, xp + 40, H - 200)
        if xs != xp:
            m.rect('metal4', min(xp, xs) - 40, y - 40, max(xp, xs) + 40, y + 40)
        via3(m, xs, y)
        m.rect('metal3', xs - 40, r3[2] + r3[1]['bbox'][3], xs + 40, y + 40)
        lab[n] = pr
    # tie row
    info = stdcells.info('conb_1')
    lx, ly = info['pins']['LO']
    yt = H - 900
    tied = sorted(TIED, key=lambda n: P[n][0])
    x0 = (P[tied[0]][0] + P[tied[0]][2]) // 2 - lx
    xe = (P[tied[-1]][0] + P[tied[-1]][2]) // 2 - lx + 552
    at = {(P[n][0] + P[n][2]) // 2 - lx: n for n in tied}
    tnames = {n: f'xtie{k}' for k, n in enumerate(TIED)}
    x = x0
    while x < xe:
        if x in at:
            n = at[x]
            m.use('sky130_fd_sc_hd__conb_1', tnames[n], x, yt, (0, 0, 276, 544))
            X, Y = x + lx, yt + ly
            m.rect('viali', X - 17, Y - 17, X + 17, Y + 17)
            via1(m, X, Y); via2(m, X, Y); via3(m, X, Y)
            m.rect('metal3', X - 40, Y - 70, X + 40, Y + 70)
            m.rect('metal4', X - 40, Y - 40, X + 40, H - 200)
            m.rect('metal4', *P[n])
            lab[n] = P[n]
        else:
            m.use('sky130_fd_sc_hd__fill_2', f'xtf2_{x}', x, yt, (0, 0, 184, 544))
            m.use('sky130_fd_sc_hd__fill_1', f'xtf1_{x}', x + 184, yt, (0, 0, 92, 544))
        m.use('sky130_fd_sc_hd__tapvpwrvgnd_1', f'xtt_{x}', x + 276, yt, (0, 0, 92, 544))
        m.use('sky130_fd_sc_hd__fill_2', f'xtg_{x}', x + 368, yt, (0, 0, 184, 544))
        x += 552
    m.rect('metal1', 600, yt - 24, x0, yt + 24)
    m.rect('metal1', 1000, yt + 520, x0, yt + 568)
    for dx in (0, 120):
        via1(m, 900 + dx, yt + 544)
    for n, pr in P.items():
        if n not in lab:
            m.rect('metal4', *pr)
            lab[n] = pr
    for n in sorted(lab):
        m.label('metal4', lab[n], n, port=np_)
        np_ += 1
    path = os.path.join(MAG, TOP + '.mag')
    m.write(path)
    txt = open(path).read().replace('<< end >>', f'<< properties >>\nstring FIXED_BBOX 0 0 {W} {H}\n<< end >>')
    open(path, 'w').write(txt)
    return dict(bbox=m.bbox(), xmax=xmax)


magtools.PIN_DIR.update({n: 'input' for n in pins() if n.startswith(('ui_in', 'uio_in', 'clk', 'ena', 'rst_n'))})
magtools.PIN_DIR.update({n: 'output' for n in pins() if n.startswith(('uo_out', 'uio_out', 'uio_oe'))})

if __name__ == '__main__':
    if '--dry' in sys.argv:
        widths, gl = build(dry=True)
        print('widths um', {r: round(w / 200, 1) for r, w in widths.items()}, 'spines', len(gl), gl)
        sys.exit()
    info, rows, spines, widths = build()
    print(TOP, 'bbox um', [v / 200 for v in info['bbox']], 'die', W / 200, H / 200, 'xmax', info['xmax'] / 200)
    for r, i, y in rows:
        print(f'  {r}: y={y / 200:.2f}  content {widths[r] / 200:.1f} um  cell {i["width"]:.1f} x {i["height"]:.1f} um  tracks={i["tracks"]}')
    print('  spines:', len(spines), sorted(spines))
