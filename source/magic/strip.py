"""Row + channel layout generator (sky130A, Magic .mag output).

Structure of one strip (bottom -> top), internal units (1 = 5 nm):
  GND rail : met1 y 0..96 over a p-tap (psubdiff/li/mcon)
  VCC rail : met2 y 160..320 (P-unit n-taps via1 into it)
  row      : single-finger devices / macros, bottoms at y = ROW_Y; power S/D strips run straight
             down in met1 to their rail
  pins     : every signal pin -> via stack (m1->m2) -> met2 jog to its own slot x -> via2 -> met3
  channel  : met3 verticals rise to one met4 track per net (left-edge packed), via3 at the crossing
  ports    : met3 from the track up to the strip top edge, pad + port label there
Slots are on a CP grid and unique, so met3 verticals never meet.
"""
import math, os
from magtools import Mag, um, merge


def bbox_of(rs):
    return (min(r[0] for r in rs), min(r[1] for r in rs), max(r[2] for r in rs), max(r[3] for r in rs))
import devlib

CP = 160          # slot pitch 0.8 um
TP = 160          # met4 track pitch 0.8 um
W3 = 80           # met3 vertical width, met4 track width 0.4 um
ROW_Y = 440       # device bottoms (2.2 um)
GND_R = (0, 96)
VCC_R = (160, 320)


class Pin:
    def __init__(self, net, x, y, layer, band, xr=None):
        self.net, self.x, self.y, self.layer, self.band = net, x, y, layer, band
        self.xr = xr            # allowed x range of the via point inside the pin shape
        self.slot = None


class Strip:
    def __init__(self, name, power=('VCC', 'GND')):
        self.name = name
        self.m = Mag(name)
        self.VCC, self.GND = power
        self.x = CP * 4          # cursor; slots 0..3 reserved for power/port use
        self.pins = []
        self.used = set()        # used slot indices
        self.ports = []
        self.pwell_units = []    # (x1, x2) of P units (nwell islands)
        self.devs = []
        self.no_vcc2 = []        # x ranges without the met2 VCC rail (std-cell sections)
        self.no_tap = []         # x ranges without the parent's p-tap (macros bring their own)
        self.m2shapes = []       # met2 rects of the current std-cell section (conflict check)
        self.sec = None          # current std-cell section: dict(x0, last_tap)
        self.port_xy = {}
        self.vcc_vias = []       # x of P source-strap via1s on the VCC rail (tap vias keep clear)
        self.entries = []        # (net, requested x, 'b' | 't'): connections through the bottom / top edge
        self.share_nets = set()  # nets whose std-cell pins may share one slot (antenna diode next to its gate)
        self.slot_net = {}       # slot -> net, for std-cell pins

    # ------------------------------------------------------------------ placement
    def slot_x(self, k):
        return k * CP

    def take(self, k):
        assert k not in self.used, ('slot reuse', k)
        self.used.add(k)
        return k * CP

    def dev(self, kind, w, l, d, g, s, name=''):
        """Single-finger FET at the cursor. kind: n / p / nl. Returns unit centre x."""
        dn = devlib.dev_name(kind, w, l)
        P = devlib.pins(dn)
        rail = self.VCC if kind[0] == 'p' else self.GND
        ks = 0 if s == rail else max(1, math.ceil(-((P['S'][0] + P['S'][2]) // 2) / CP))
        kd = 0 if d == rail else max(1, math.ceil(((P['D'][0] + P['D'][2]) // 2) / CP))
        bb = P['bbox']
        # unit centre on the slot grid, left margin: device bbox and the S slot
        left = max(-bb[0] + 70, ks * CP + CP // 2)
        right = max(bb[2] + 70, kd * CP + CP // 2)
        if kind[0] == 'p':                       # nwell island margin
            left += 80; right += 80
        kc = math.ceil((self.x + left) / CP)
        cx = kc * CP
        self.x = cx + right
        ty = ROW_Y - bb[1]
        self.m.use(dn, name or f'M{len(self.devs)}', cx, ty, bb)
        self.devs.append((name, kind, w, l, d, g, s))
        S = [v + o for v, o in zip(P['S'], (cx, ty, cx, ty))]
        D = [v + o for v, o in zip(P['D'], (cx, ty, cx, ty))]
        G = [v + o for v, o in zip(P['G'], (cx, ty, cx, ty))]
        # power strips straight down to the rail; other S/D: pin near the strip top
        for strip, net, k in ((S, s, -ks), (D, d, kd)):
            sx = (strip[0] + strip[2]) // 2
            if net == rail:
                if kind[0] == 'p':
                    self.m.rect('metal1', strip[0], VCC_R[0] + 20, strip[2], strip[1] + 2)
                    self.via1(sx, (VCC_R[0] + VCC_R[1]) // 2)
                    self.vcc_vias.append(sx)
                else:
                    self.m.rect('metal1', strip[0], GND_R[1] - 2, strip[2], strip[1] + 2)
            else:
                p = Pin(net, sx, strip[3] - 40, 'metal1', 'sd')
                p.slot = self.take(kc + k)
                self.pins.append(p)
        p = Pin(g, cx, G[1] + 40, 'metal1', 'g')
        p.slot = self.take(kc)
        self.pins.append(p)
        if kind[0] == 'p':
            self.pwell_units.append((cx + bb[0] - 60, cx + bb[2] + 60, ty + bb[3]))
        return cx

    def diode(self, anode, cathode, cell='pd2nw_w20_l20', name='D1'):
        """sky130 pd2nw diode (gencell, its own nwell = cathode, p-sub ring). Anode = VCC rail strap,
        cathode pin on the n-ring corner. Margin 1.5 um so its nwell stays clear of the VCC nwells."""
        from magtools import read_mag
        m = read_mag(os.path.join(devlib.LIB, cell + '.mag'))
        allr = [r for rs in m['paint'].values() for r in rs]
        bb = (min(r[0] for r in allr), min(r[1] for r in allr), max(r[2] for r in allr), max(r[3] for r in allr))
        assert anode == self.VCC
        kc = math.ceil((self.x + 300 - bb[0]) / CP)
        cx = kc * CP
        ty = ROW_Y - bb[1]
        self.m.use(cell, name, cx, ty, bb)
        self.devs.append((name, 'diode', 0, 0, anode, cathode, ''))
        # anode: m1 frame bottom (y -1994) down to the VCC rail
        self.m.rect('metal1', cx - 200, VCC_R[0] + 20, cx + 200, ty - 1994 + 2)
        for xv in (cx - 120, cx, cx + 120):
            self.pad('via1', xv, (VCC_R[0] + VCC_R[1]) // 2, 26)
        # 0.28 um from the (>3 um wide) anode frame -> pad centre at (2084, 2084)
        p = Pin(cathode, cx + 2084, ty + 2084, 'locali', 'sd')
        p.slot = self.take(math.ceil((cx + 2084) / CP))
        self.pins.append(p)
        self.x = cx + bb[2] + 300
        return cx

    # ------------------------------------------------------------------ passives (MIM cap, poly resistor)
    def mim(self, top_net, bot_net, cell, name):
        """sky130 MIM cap (gencell, no extra straps). Bottom plate (met3) -> met3 pin on its top edge;
        top plate (capm / mimcapcontact = met4) -> met4 strap up past the plate, via3 to a met3 pad = pin.
        All slots over the plate are reserved so no other met3 vertical crosses it."""
        from magtools import read_mag
        self.end_section()
        mm = read_mag(os.path.join(devlib.LIB, cell + '.mag'))
        p3 = bbox_of(mm['paint']['metal3'])
        pc = bbox_of(mm['paint']['mimcapcontact'])
        allr = [r for k, rs in mm['paint'].items() if k != 'checkpaint' for r in rs]
        bb = (min(r[0] for r in allr), min(r[1] for r in allr), max(r[2] for r in allr), max(r[3] for r in allr))
        kc = math.ceil((self.x + 600 - bb[0]) / CP)
        cx = kc * CP
        ty = ROW_Y + 200 - bb[1]
        self.m.use(cell, name, cx, ty, bb)
        self.devs.append((name, 'mim', 0, 0, top_net, bot_net, ''))
        k0, k1 = math.ceil((cx + p3[0]) / CP), math.floor((cx + p3[2]) / CP)
        ytop3 = ty + p3[3]
        kb = k0 + 2
        kt = math.floor((cx + pc[2]) / CP) - 2
        for k in range(k0 - 2, k1 + 3):            # capm.11: 1.34 um from unrelated met3
            assert k not in self.used
            self.used.add(k)
        pb = Pin(bot_net, kb * CP, ytop3 - 40, 'metal3', 'macro'); pb.slot = kb * CP; self.pins.append(pb)
        yv = ytop3 + 320
        self.m.rect('metal4', kt * CP - 40, ty + pc[3] - 200, kt * CP + 40, yv + 40)
        self.via3(kt * CP, yv)
        pt = Pin(top_net, kt * CP, yv, 'metal3', 'macro'); pt.slot = kt * CP; self.pins.append(pt)
        self.x = cx + bb[2] + 600
        return cx

    def res(self, a_net, b_net, cell, name):
        """sky130 xhigh-poly resistor (gencell, vertical, met1 contact pads at both ends). Top pad = P (a_net),
        bottom pad = M (b_net); body = substrate (GND)."""
        from magtools import read_mag
        self.end_section()
        mm = read_mag(os.path.join(devlib.LIB, cell + '.mag'))
        m1 = merge(mm['paint']['metal1'])
        top = max(m1, key=lambda r: r[3]); bot = min(m1, key=lambda r: r[1])
        allr = [r for k, rs in mm['paint'].items() if k != 'checkpaint' for r in rs]
        bb = (min(r[0] for r in allr), min(r[1] for r in allr), max(r[2] for r in allr), max(r[3] for r in allr))
        kc = math.ceil((self.x + 3 * CP - bb[0]) / CP)
        cx = kc * CP
        ty = ROW_Y + 200 - bb[1]
        self.m.use(cell, name, cx, ty, bb)
        self.devs.append((name, 'res', 0, 0, a_net, b_net, ''))
        for net, r, k in ((a_net, top, kc + 1), (b_net, bot, kc - 1)):
            p = Pin(net, cx, ty + (r[1] + r[3]) // 2, 'metal1', 'sd')
            p.slot = self.take(k)
            self.pins.append(p)
        self.used.add(kc)
        self.x = cx + bb[2] + 3 * CP
        return cx

    def entry(self, net, xreq, side):
        """Bring `net` in through the bottom ('b') or top ('t') edge near x = xreq: finish() runs met3 on the
        nearest free slot from the net's track to that edge (not through macros for 'b')."""
        self.entries.append((net, xreq, side))

    def gap(self, um_):
        self.end_section()
        self.x += um(um_)

    # ------------------------------------------------------------------ macros (child strips)
    def macro(self, cell, info, inst, conns):
        """Place a child strip (info = its finish() result) at the cursor; conns: child port -> net."""
        self.end_section()
        x0 = math.ceil((self.x + CP) / CP) * CP
        self.m.use(cell, inst, x0, 0, info['bbox'])
        for port, (px, py) in info['port_xy'].items():
            net = conns.get(port, port)
            p = Pin(net, x0 + px, py, 'metal3', 'macro')
            p.slot = self.take(x0 + px) if False else x0 + px
            assert (x0 + px) % CP == 0 and (x0 + px) // CP not in self.used
            self.used.add((x0 + px) // CP)
            self.pins.append(p)
        self.x = x0 + info['bbox'][2]
        self.no_tap.append((x0, self.x))
        return x0

    # ------------------------------------------------------------------ std cells
    def end_section(self):
        if self.sec:
            xe = max([self.x] + [r[2] for r in self.m2shapes])     # pin jogs may stick out of the section
            self.no_vcc2.append((self.sec['x0'], xe + 40))
            # VPWR (met1, y 544..640) -> VCC track through one slot at the section start
            self.sec = None

    def _place_std(self, cell, inst, x):
        import stdcells
        self.m.use(f'sky130_fd_sc_hd__{cell}', inst, x, 48, (0, 0, stdcells.info(cell)['w'], 544))
        return stdcells.info(cell)['w']

    def cell(self, cell, inst, conns):
        """Std cell (sky130_fd_sc_hd) at the cursor, abutting the previous cell of the section."""
        import stdcells
        if not self.sec:
            x0 = math.ceil(self.x / 92) * 92 + 92 * 2
            self.x = x0
            self.sec = dict(x0=x0, last_tap=-10**9)
            self.m2shapes = []
            self.x += self._place_std('tapvpwrvgnd_1', f'tap{x0}', self.x)
            self.sec['last_tap'] = self.x
            # VPWR -> VCC: via1 + jog to a slot just left of the section
            k = math.floor((x0 - 60) / CP)
            p = Pin(self.VCC, x0 + 46, 592, 'metal1', 'vpwr'); p.slot = self.take(k); self.pins.append(p)
        info = stdcells.info(cell)
        for attempt in range(40):
            if self.x - self.sec['last_tap'] > 2000:          # tap every ~10 um
                self.x += self._place_std('tapvpwrvgnd_1', f'tap{self.x}', self.x)
                self.sec['last_tap'] = self.x
            x = self.x
            prev = max([k for k in self.used] + [-1])
            pl = sorted(info['pins'].items(), key=lambda t: t[1][0])
            ov = lambda r, q: r[0] < q[2] + 28 and q[0] < r[2] + 28 and r[1] < q[3] + 28 and q[1] < r[3] + 28
            best = [None]

            def dfs(i, prevk, shapes, plan, cost):
                if best[0] and cost >= best[0][0]:
                    return
                if i == len(pl):
                    best[0] = (cost, list(plan), list(shapes)); return
                pin, (px, py) = pl[i]
                ax, ay = x + px, 48 + py
                k0 = round(ax / CP)
                sh = lambda k: conns[pin] in self.share_nets and self.slot_net.get(k) == conns[pin]
                for k in sorted(range(k0 - 3, k0 + 4), key=lambda k: (not sh(k), abs(k * CP - ax))):
                    if not sh(k) and (k <= prevk or k in self.used):
                        continue
                    jog = (min(ax - 26, k * CP - 40), ay - 40, max(ax + 26, k * CP + 40), ay + 40)
                    if any(ov(jog, r) for r in self.m2shapes + shapes):
                        continue
                    plan.append((conns[pin], ax, ay, k, pin)); shapes.append(jog)
                    dfs(i + 1, max(k, prevk), shapes, plan, cost + (0 if sh(k) else abs(k * CP - ax)))
                    plan.pop(); shapes.pop()

            dfs(0, prev, [], [], 0)
            ok = best[0] is not None
            if ok:
                _, plan, shapes = best[0]
                pin_of = {(ax, ay): pin for _, ax, ay, _, pin in plan}
                plan = [t[:4] for t in plan]
            if ok:
                break
            self.x += self._place_std('fill_1', f'fill{self.x}', self.x)
        else:
            raise RuntimeError(f'cannot place {inst}')
        self.m2shapes += shapes
        self.x += self._place_std(cell, inst, x)
        for net, ax, ay, k in plan:
            p = Pin(net, ax, ay, info['layers'][pin_of[(ax, ay)]], 'std')
            p.slot = k * CP if k in self.used and self.slot_net.get(k) == net else self.take(k)
            self.slot_net[k] = net; self.pins.append(p)
        self.devs.append((inst, cell, conns))

    # ------------------------------------------------------------------ primitives
    def pad(self, layer, x, y, hw, hh=None):
        hh = hw if hh is None else hh
        self.m.rect(layer, x - hw, y - hh, x + hw, y + hh)

    def via1(self, x, y):
        # via1 contact area 0.26 includes the 0.055 enclosure; extra 0.03 is needed in one direction (y)
        self.pad('metal1', x, y, 26, 40)
        self.pad('via1', x, y, 26)
        self.pad('metal2', x, y, 26, 40)

    def via2(self, x, y):
        self.pad('metal2', x, y, 40)
        self.pad('via2', x, y, 28)
        self.pad('metal3', x, y, 40)

    def via3(self, x, y):
        self.pad('metal3', x, y, 40)
        self.pad('via3', x, y, 32)
        self.pad('metal4', x, y, 40)

    # ------------------------------------------------------------------ routing + finish
    def finish(self, ports=(), path=None, spines=None):
        """Route all pins, draw rails/taps/wells, add port pads and labels; write <name>.mag.
        spines: {net: x} -> that net gets its own wide-pitch met4 track running to x, with a via4 + met5
        pad there (the parent draws the met5 spine through all rows)."""
        spines = spines or {}
        m = self.m
        nets = {}
        for p in self.pins:
            nets.setdefault(p.net, []).append(p)
        # power nets reaching the channel: connect the rails with a slot each
        if self.GND in nets:
            k = self.take(1)
            self.via1(k, 48); self.via2(k, 48)
            nets[self.GND].append(Pin(self.GND, k, 48, 'metal3', 'rail')); nets[self.GND][-1].slot = k
        if self.VCC in nets:
            k = self.take(2)
            self.via2(k, 240)
            nets[self.VCC].append(Pin(self.VCC, k, 240, 'metal3', 'rail')); nets[self.VCC][-1].slot = k
        self.entry_slot = {}
        for net, xreq, side in self.entries:
            k0 = round(xreq / CP)
            bad = lambda k: k in self.used or k < 4 or (side == 'b' and any(a - CP <= k * CP <= b + CP for a, b in self.no_tap))
            k = min((k for k in range(k0 - 60, k0 + 61) if not bad(k)), key=lambda k: abs(k * CP - xreq))
            if abs(k - k0) > 3:
                print(f'  note: {self.name}: entry {net} ({side}) is {(k - k0) * CP / 200:+.1f} um from its pin', flush=True)
            self.used.add(k)
            ep = Pin(net, k * CP, 0, 'metal3', 'entry_' + side); ep.slot = k * CP
            nets.setdefault(net, []).append(ep)
            self.entry_slot[(net, side)] = k * CP
        tops = []                # (x, track y) of top entries: met3 up to the strip top, drawn once ytop is known
        xend = math.ceil((self.x + CP) / CP)
        port_slot = {}
        for n in ports:
            if n in (self.VCC, self.GND):
                continue
            port_slot[n] = self.take(xend) ; xend += 1
        self.end_section()
        # a VCC rail piece between two std-cell sections reaches neither end of the row: tie it to the VCC track
        cuts_ = sorted((b0 - 60, b1 + 60) for b0, b1 in self.no_vcc2)
        for (a0, a1), (b0, b1) in zip(cuts_, cuts_[1:]):
            if b0 - a1 > 4 * CP:
                k = next(k for k in range(math.ceil((a1 + 200) / CP), (b0 - 200) // CP) if k not in self.used)
                self.used.add(k)
                self.via2(k * CP, 240)
                rp = Pin(self.VCC, k * CP, 240, 'metal3', 'rail'); rp.slot = k * CP
                nets.setdefault(self.VCC, []).append(rp)
        # single-pin nets (unused outputs, e.g. Q of the PC3 capture FFs): no routing at all
        lone = {n for n, ps in nets.items() if len(ps) < 2 and n not in port_slot and n not in spines}
        for n in lone:
            print(f'  note: {self.name}: net {n} has a single pin (left unrouted)')
            del nets[n]
        self.pins = [p for p in self.pins if p.net not in lone]
        # pin stacks and met2 jogs
        for p in self.pins:
            if p.layer == 'metal3':
                continue
            if p.layer == 'locali':
                self.pad('viali', p.x, p.y, 17)
            self.via1(p.x, p.y)
            if p.slot != p.x:
                m.rect('metal2', min(p.x, p.slot) - 26, p.y - 40, max(p.x, p.slot) + 26, p.y + 40)
            self.via2(p.slot, p.y)
        ytop_pins = max(p.y for p in self.pins) + 40
        # left-edge track assignment
        ivs, gnets = [], []
        for n, ps in nets.items():
            if n in spines:
                gnets.append(n)
                continue
            xs = [p.slot for p in ps] + ([port_slot[n]] if n in port_slot else [])
            ivs.append((min(xs) - 40, max(xs) + 40, n))
        ivs.sort()
        tracks_end, track_of = [], {}
        for a, b, n in ivs:
            for i, e in enumerate(tracks_end):
                if e + 60 <= a:
                    tracks_end[i] = b; track_of[n] = i; break
            else:
                tracks_end.append(b); track_of[n] = len(tracks_end) - 1
        y0 = ytop_pins + 120
        ty = lambda i: y0 + 40 + i * TP
        for a, b, n in ivs:
            y = ty(track_of[n])
            m.rect('metal4', a, y - 40, b, y + 40)
            for p in nets[n]:
                if p.band == 'entry_t':
                    tops.append((p.slot, y))
                else:
                    m.rect('metal3', p.slot - 40, p.y, p.slot + 40, y)
                self.via3(p.slot, y)
        self.ytop = ty(len(tracks_end)) + 80 if tracks_end else y0 + 160
        # global (spine) nets: one track each, pitch 1.4 um, ordered so that longer tracks are higher
        self.junctions = {}
        gy = self.ytop + 200
        for n in sorted(gnets, key=lambda n: spines[n]):
            xs = [p.slot for p in nets[n]]
            xa, xb = min(xs + [spines[n]]) - 40, max(xs + [spines[n]]) + 40
            m.rect('metal4', xa, gy - 40, xb, gy + 40)
            for p in nets[n]:
                if p.band == 'entry_t':
                    tops.append((p.slot, gy))
                else:
                    m.rect('metal3', p.slot - 40, p.y, p.slot + 40, gy)
                self.via3(p.slot, gy)
            X = spines[n]
            self.via3(X, gy)                 # the parent draws the met3 spine through this junction
            self.junctions[n] = (X, gy)
            self.xspine_max = max(getattr(self, 'xspine_max', 0), xb)
            gy += TP
        if gnets:
            self.ytop = gy - TP + 120
        for x, y in tops:
            m.rect('metal3', x - 40, y, x + 40, self.ytop)
        port_xy = {}
        for n, k in port_slot.items():
            y = ty(track_of[n])
            m.rect('metal3', k - 40, y, k + 40, self.ytop)
            self.via3(k, y)
            port_xy[n] = (k, self.ytop - 40)
            m.label('metal3', (k - 40, self.ytop - 80, k + 40, self.ytop), n, port=len(self.ports) + 1)
            self.ports.append(n)
        self.xmax = max(xend * CP, getattr(self, 'xspine_max', 0) + 200)
        # rails and substrate tap
        X0, X1 = 0, self.xmax
        m.rect('metal1', X0, GND_R[0], X1, GND_R[1])
        # p-tap and met2 VCC rail everywhere except under std-cell sections (they have tap cells
        # and their pins sit where the met2 rail would be)
        # macros bring their own rails: the parent rail stops exactly at the macro edges (abutting)
        cuts = sorted([(b0 - 60, b1 + 60) for b0, b1 in self.no_vcc2] + list(self.no_tap))
        segs, a = [], X0
        for b0, b1 in cuts:
            if b0 > a:
                segs.append((a, b0))
            a = max(a, b1)
        if X1 > a:
            segs.append((a, X1))
        for a, b in segs:
            m.rect('metal2', a, VCC_R[0], b, VCC_R[1])
        tsegs, a = [], X0
        for b0, b1 in sorted(self.no_vcc2 + self.no_tap):
            if b0 - 60 > a:
                tsegs.append((a, b0 - 60))
            a = max(a, b1 + 60)
        if X1 > a:
            tsegs.append((a, X1))
        for a, b in tsegs:
            if b - a < 300:
                continue
            m.rect('psubdiff', a + 20, 8, b - 20, 88)
            m.rect('psubdiffcont', a + 50, 31, b - 50, 65)
            m.rect('locali', a + 30, 23, b - 30, 73)
            m.rect('viali', a + 50, 31, b - 50, 65)
        isl = []
        for x1, x2, top in sorted(self.pwell_units):
            if isl and x1 - isl[-1][1] < 280:          # nwell spacing 1.27 um: merge close islands
                isl[-1] = (isl[-1][0], max(isl[-1][1], x2), max(isl[-1][2], top))
            else:
                isl.append((x1, x2, top))
        for x1, x2, top in isl:
            m.rect('nwell', x1, 154, x2, top)
            m.rect('nsubdiff', x1 + 40, 190, x2 - 40, 290)
            m.rect('nsubdiffcont', x1 + 70, 223, x2 - 70, 257)
            m.rect('locali', x1 + 50, 215, x2 - 50, 265)
            m.rect('viali', x1 + 70, 223, x2 - 70, 257)
            m.rect('metal1', x1 + 40, 200, x2 - 40, 280)
            for xv in range(x1 + 100, x2 - 99, 120):
                if all(abs(xv - v) >= 120 for v in self.vcc_vias):
                    self.pad('via1', xv, 240, 26)
        np = len(self.ports)
        m.label('metal1', (X0, GND_R[0], X0 + 200, GND_R[1]), self.GND, port=np + 1, use='ground')
        m.label('metal2', (X0, VCC_R[0], X0 + 200, VCC_R[1]), self.VCC, port=np + 2, use='power')
        self.ports += [self.GND, self.VCC]
        m.write(path or f'{self.name}.mag')
        return dict(width=self.xmax / 200, height=self.ytop / 200, tracks=len(tracks_end), pins=len(self.pins),
                    bbox=(0, 0, self.xmax, self.ytop), port_xy=port_xy, vcc_segs=segs,
                    junctions=self.junctions, entries=self.entry_slot)
