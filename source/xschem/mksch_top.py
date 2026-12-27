"""tt_um_fabx_chopamp.sch: Tiny Tapeout 1x2 analog wrapper (chopamp + clkgen + clock monitors + ties)."""
import os
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))


def load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join(HERE, n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


M = load('mksch')
C = load('mksch_clk')
Sch, stub = M.Sch, M.stub
TOP = os.environ.get('TT_TOP', 'tt_um_fabx_chopamp')
PWR = dict(VGND='VGND', VNB='VGND', VPB='VDPWR', VPWR='VDPWR', prefix='sky130_fd_sc_hd__')

s = Sch(TOP)
s.T(f'{TOP}: Tiny Tapeout 1x2 analog wrapper of the chopper-stabilised zero-drift op-amp (team chipverse)', -1400, -760, 0.45)
s.T('ua[0]=IN+  ua[1]=IN-  ua[2]=OUT   clk = 16 x f_chop   ui_in[0]=CHOP_EN  ui_in[1]=NOTCH_EN  ui_in[3:2]=sample phase'
    '   uo_out[0]=chop clock  uo_out[1]=track phase P1   unused outputs tied low', -1400, -710, 0.3)

# ports (all template pins)
names = (['clk', 'ena', 'rst_n'] + [f'ui_in[{i}]' for i in range(8)] + [f'uio_in[{i}]' for i in range(8)])
for k, n in enumerate(names):
    s.port('ipin', -1300 + 260 * (k // 20), -600 + 30 * (k % 20), n)
outs = [f'uo_out[{i}]' for i in range(8)] + [f'uio_out[{i}]' for i in range(8)] + [f'uio_oe[{i}]' for i in range(8)]
for k, n in enumerate(outs):
    s.port('opin', -780 + 260 * (k // 12), -600 + 30 * (k % 12), n)
for i in range(8):
    s.port('iopin', -260, -600 + 30 * i, f'ua[{i}]')
s.port('iopin', -260, -320, 'VDPWR'); s.port('iopin', -260, -290, 'VGND')

# clock generator
cg = s.C('clkgen.sym', 100, 100, 0, 0, C.CG, name='xclk')
for pin, net in (('CLK', 'clk'), ('RSTB', 'rst_n'), ('CHEN', 'ui_in[0]'), ('NEN', 'ui_in[1]'), ('S0', 'ui_in[2]'),
                 ('S1', 'ui_in[3]')):
    stub(s, cg[pin], net, dx=-40)
for pin in ('CK', 'CKB', 'P1', 'P1B', 'P2', 'P2B'):
    stub(s, cg[pin], pin, dx=40, right=True)
stub(s, cg['VDD'], 'VDPWR', dy=-30, right=True); stub(s, cg['VSS'], 'VGND', dy=30, right=True)

# op-amp core
am = s.C('chopamp.sym', 700, 100, 0, 0, M.AMP, name='xamp')
for pin, net in (('INP', 'ua[0]'), ('INN', 'ua[1]'), ('CK', 'CK'), ('CKB', 'CKB'), ('P1', 'P1'), ('P1B', 'P1B'),
                 ('P2', 'P2'), ('P2B', 'P2B')):
    stub(s, am[pin], net, dx=-40)
stub(s, am['OUT'], 'ua[2]', dx=60, right=True)
stub(s, am['VDD'], 'VDPWR', dy=-30, right=True); stub(s, am['VSS'], 'VGND', dy=30, right=True)

# clock monitors on uo_out[0..1]
s.T('clock monitors', 1000, -160, 0.3)
for k, (src, dst) in enumerate((('CK', 'uo_out[0]'), ('P1', 'uo_out[1]'))):
    b = s.C('sky130_stdcells/buf_2.sym', 1100, -80 + 80 * k, 0, 0, {'A': (-40, 0), 'X': (40, 0)}, name=f'xmon{k}', **PWR)
    stub(s, b['A'], src, dx=-40); stub(s, b['X'], dst, dx=40, right=True)

# ties: every unused output low
tied = [f'uo_out[{i}]' for i in range(2, 8)] + [f'uio_out[{i}]' for i in range(8)] + [f'uio_oe[{i}]' for i in range(8)]
s.T('unused outputs tied low (one conb_1 each)', -1300, 160, 0.3)
for k, n in enumerate(tied):
    x, y = -1240 + 200 * (k % 6), 260 + 120 * (k // 6)
    t = s.C('sky130_stdcells/conb_1.sym', x, y, 0, 0, {'HI': (60, -20), 'LO': (60, 20)}, name=f'xtie{k}', **PWR)
    stub(s, t['LO'], n, dx=30, right=True)
# supply decoupling: MIM capacitors that fill the free area of the layout (about 5.5 pF)
s.T('supply decoupling (fills the free layout area)', 300, 300, 0.3)
import json
FILL = json.load(open(os.path.join(os.path.dirname(HERE), 'fillers.json')))
ROWORDER = ['row0', 'row1', 'row2', 'row3', 'rowr', 'rowd']   # same order as the layout rows (netgen parallel merge)
DECS = ([('FILL_' + r, *FILL[r], 1) for r in ROWORDER if r in FILL] + [('DEC1', 27, 27, 3), ('DEC2', 14, 14, 1)])
for k, (nm, w, l, mf) in enumerate(DECS):
    c = M.cap(s, nm, 360 + 160 * k, 420, w, l, MF=mf)
    stub(s, c['c0'], 'VDPWR', dy=-30, right=True); stub(s, c['c1'], 'VGND', dy=30, right=True)
s.save()
print('top ok')
