"""Tiny Tapeout layout gates: Magic DRC of the OTA, every row and the top cell; netgen LVS of the top cell
against the xschem netlist of <TOP>.sch (layout/tt_lvs.spice).

usage: python3 gates_tt.py [export] [drc] [lvs] [cells...]      (no arguments: export + drc + lvs of everything)
Writes layout/tt_drc_lvs_summary.txt; exit 1 if any DRC count != 0 or the LVS is not a unique match.
"""
import os, subprocess, sys
import blockflow, netlist
import top_chop as T

LAY = blockflow.LAY
PRJ = os.path.dirname(LAY)
REF = os.path.join(LAY, 'tt_lvs.spice')


def export():
    """xschem LVS netlist of the TT top, plus the std cells it uses (netgen does not expand $PDK_ROOT)."""
    subprocess.run(['xschem', '-n', '-s', '-q', '-x', '--rcfile', 'xschemrc', '--tcl',
                    'set lvs_netlist 1; set top_is_subckt 1; set spiceprefix 1', '-o', 'layout', '-N', 'tt_lvs.spice',
                    f'{T.TOP}.sch'], cwd=PRJ, stdin=subprocess.DEVNULL, timeout=180, check=True, capture_output=True)
    subprocess.run([sys.executable, 'layout/scripts/std_subset.py', netlist.STD_SPICE, 'layout/tt_lvs.spice',
                    'layout/sky130_fd_sc_hd_lvs.spice'], cwd=PRJ, check=True, capture_output=True)
    txt = open(REF).read()
    if not txt.startswith('.include'):
        open(REF, 'w').write('.include sky130_fd_sc_hd_lvs.spice\n' + txt)
    print('exported', REF, flush=True)


def main(args):
    do = {a for a in args if a in ('export', 'drc', 'lvs')} or {'export', 'drc', 'lvs'}
    cells = [a for a in args if a not in ('export', 'drc', 'lvs')] or ['row0', 'row1', 'row2', 'row3', 'row4', T.TOP]
    if 'export' in do:
        export()
    bad, rows = 0, []
    for c in cells:
        n, why, res = None, {}, ''
        if 'drc' in do:
            n, why = blockflow.drc(c)
            bad += n != 0
            print(f'{c:22s} DRC {n:5d}', flush=True)
            for w, k in sorted(why.items(), key=lambda t: -t[1])[:12]:
                print(f'      {k:5d}  {w}', flush=True)
        if 'lvs' in do and c == T.TOP:
            blockflow.extract(c)
            ok, fin, _ = blockflow.lvs(c, REF, c, out=os.path.join(LAY, 'tt_lvs_report.out'))
            bad += not ok
            res = 'Circuits match uniquely' if ok else 'FAIL: ' + (fin[-1] if fin else 'no result')
            print(f'{c:22s} LVS {res}', flush=True)
        rows.append((c, n, res))
    with open(os.path.join(LAY, 'tt_drc_lvs_summary.txt'), 'w') as f:
        for c, n, res in rows:
            f.write(f'{c:22s}  magic_DRC {n}  {res}\n')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1:]) else 0)
