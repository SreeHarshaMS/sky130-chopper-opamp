"""clkgen.sch / clkgen.sym (std cells). Imported helpers from mksch.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location('mksch', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mksch.py'))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
Sch, sym, stub = M.Sch, M.sym, M.stub
SC = 'sky130_stdcells/'
STD = dict(VGND='VSS', VNB='VSS', VPB='VDD', VPWR='VDD', prefix='sky130_fd_sc_hd__')
PINS = {
    'dfrtp_1': {'CLK': (-90, -20), 'D': (-90, 0), 'RESET_B': (-90, 20), 'Q': (90, -20)},
    'mux4_1': {'A0': (-40, -60), 'A1': (-40, -20), 'A2': (-40, 20), 'A3': (-40, 60), 'S0': (-40, 100), 'S1': (-40, 130), 'X': (40, 0)},
    'nor2_1': {'A': (-60, -20), 'B': (-60, 20), 'Y': (60, 0)},
    'or2_1': {'A': (-60, -20), 'B': (-60, 20), 'X': (60, 0)},
    'inv_1': {'A': (-40, 0), 'Y': (40, 0)}, 'inv_2': {'A': (-40, 0), 'Y': (40, 0)},
    'clkdlybuf4s25_1': {'A': (-40, 0), 'X': (40, 0)},
}
def cell(s, c, name, x, y):
    return s.C(SC + c + '.sym', x, y, 0, 0, PINS[c], name=name, **STD)

CG = sym('clkgen', 200, 300, [('CLK', 'L', -110, 'in'), ('RSTB', 'L', -80, 'in'), ('CHEN', 'L', -30, 'in'),
                              ('NEN', 'L', 0, 'in'), ('S0', 'L', 50, 'in'), ('S1', 'L', 80, 'in'),
                              ('CK', 'R', -110, 'out'), ('CKB', 'R', -80, 'out'), ('P1', 'R', -30, 'out'),
                              ('P1B', 'R', 0, 'out'), ('P2', 'R', 50, 'out'), ('P2B', 'R', 80, 'out'),
                              ('VDD', 'T', 0, 'inout'), ('VSS', 'B', 0, 'inout')], 'clkgen (div16 + non-overlap)')

s = Sch('clkgen')
s.T('CLOCK GENERATOR: Johnson divide-by-16 (CLK = 16 x f_chop), sample phase T/4 + S1S0 x T/16', 0, -220, 0.45)
# row 1: Johnson counter
xs = [300 + 260 * k for k in range(8)]
ff = [cell(s, 'dfrtp_1', f'XF{k}', x, 0) for k, x in enumerate(xs)]
inv7 = cell(s, 'inv_1', 'XI7', 110, 0)
s.W(inv7['Y'], ff[0]['D']); stub(s, inv7['A'], 'Q7', dx=-20)
for k in range(8):
    q = ff[k]['Q']; corner = (q[0] + 40, q[1])
    if k < 7:
        s.W(q, corner, (corner[0], 0), ff[k + 1]['D']); s.W(corner, (corner[0], -40)); s.lab((corner[0], -40), f'Q{k}', right=True)
    else:
        s.W(q, corner); s.lab(corner, 'Q7', right=True)
# clock and reset buses
cx = [f['CLK'][0] for f in ff]; s.W(*[(x, -80) for x in [60] + cx]); s.port('ipin', 60, -80, 'CLK')
for f in ff: s.W((f['CLK'][0], -80), f['CLK'])
s.W(*[(x, 50) for x in [60] + cx]); s.port('ipin', 60, 50, 'RSTB')
for f in ff: s.W((f['CLK'][0], 50), f['RESET_B'])
s.T('CLK', 70, -100, 0.25); s.T('RSTB', 70, 54, 0.25)

# row 2: phase select + non-overlap + notch enable
s.T('sample phase select', 220, 180, 0.3); s.T('non-overlapping track phases', 600, 150, 0.3)
mx = cell(s, 'mux4_1', 'XMX', 300, 330)
for i, pn in enumerate(['A0', 'A1', 'A2', 'A3']): stub(s, mx[pn], f'Q{4 + i}', dx=-20)
s.W(mx['S0'], (220, mx['S0'][1])); s.port('ipin', 220, mx['S0'][1], 'S0')
s.W(mx['S1'], (220, mx['S1'][1])); s.port('ipin', 220, mx['S1'][1], 'S1')
inv_s = cell(s, 'inv_1', 'XIS', 480, 250)
n1 = cell(s, 'nor2_1', 'XN1', 680, 250); n2 = cell(s, 'nor2_1', 'XN2', 680, 410)
d1 = cell(s, 'clkdlybuf4s25_1', 'XD1', 900, 250); d2 = cell(s, 'clkdlybuf4s25_1', 'XD2', 900, 410)
s.W(mx['X'], (400, 330), (400, 250), inv_s['A']); s.W((400, 330), (400, 390), n2['A'])
s.T('S', 405, 320, 0.25)
s.W(inv_s['Y'], (560, 250), (560, 230), n1['A']); s.T('SB', 525, 232, 0.2)
s.W(n1['Y'], (800, 250), d1['A']); s.W(n2['Y'], (800, 410), d2['A'])
stub(s, d1['X'], 'P1D', dx=20, right=True); stub(s, d2['X'], 'P2D', dx=20, right=True)
stub(s, n1['B'], 'P2D', dx=-20); stub(s, n2['B'], 'P1D', dx=-20)
o1 = cell(s, 'or2_1', 'XO1', 1120, 170); o2 = cell(s, 'or2_1', 'XO2', 1120, 490)
s.W((800, 250), (800, 150), o1['A']); s.W((800, 410), (800, 470), o2['A'])
s.T('P1N', 805, 235, 0.2); s.T('P2N', 805, 395, 0.2)
stub(s, o1['B'], 'NENB', dx=-20); stub(s, o2['B'], 'NENB', dx=-20)
i1 = cell(s, 'inv_1', 'XI1', 1300, 170); i2 = cell(s, 'inv_1', 'XI2', 1300, 490)
for o, i, pn in ((o1, i1, 'P1'), (o2, i2, 'P2')):
    t = (o['X'][0] + 30, o['X'][1])
    s.W(o['X'], t, i['A']); s.W(t, (t[0], t[1] - 40), (1420, t[1] - 40)); s.port('opin', 1420, t[1] - 40, pn)
    s.W(i['Y'], (1420, i['Y'][1])); s.port('opin', 1420, i['Y'][1], pn + 'B')
inen = cell(s, 'inv_1', 'XIN', 1120, 620)
s.W(inen['A'], (1040, 620)); s.port('ipin', 1040, 620, 'NEN'); stub(s, inen['Y'], 'NENB', dx=20, right=True)
s.T('NEN=0: both T/H switches stay closed (notch off)', 1000, 660, 0.25)

# row 3: chopper clock
s.T('chopper clock (CHEN=0 holds the choppers straight)', 220, 740, 0.3)
ic = cell(s, 'inv_1', 'XIC', 300, 840); oc = cell(s, 'or2_1', 'XOC', 500, 840)
ik = cell(s, 'inv_2', 'XIK', 680, 840); ik2 = cell(s, 'inv_2', 'XIK2', 840, 840)
s.W(ic['A'], (220, 840)); s.port('ipin', 220, 840, 'CHEN')
s.W(ic['Y'], (380, 840), (380, 860), oc['B']); stub(s, oc['A'], 'Q0', dx=-20)
s.W(oc['X'], ik['A']); s.T('CKI', 570, 822, 0.2)
s.W(ik['Y'], (750, 840), ik2['A']); s.W((750, 840), (750, 900), (960, 900)); s.port('opin', 960, 900, 'CKB')
s.W(ik2['Y'], (960, 840)); s.port('opin', 960, 840, 'CK')
s.port('iopin', 60, 980, 'VDD'); s.port('iopin', 60, 1020, 'VSS')
s.save()
print('clkgen ok')
