"""F5, Chapter 2, fig:turm-busy-beaver. The champions with three states, as space-time diagrams.

Left, the machine with three states that runs longest on the blank tape before it halts: 21 steps, S(3) = 21. Right,
a machine with three states that leaves the most 1s: 6, Σ(3) = 6, after 14 steps. A filled cell holds 1, an empty
cell the blank, the framed cell is under the head. Both machines were found by alg:turm-busy-beaver, the search over
all 16 777 216 machines with three states. The program runs both machines of f5kit and checks the steps and the 1s.
"""

from f5kit import BB3, BB3S, spacetime, tm_run, tm_span

from mhb.figlib import FULL, figure

RS = tm_run(BB3S, "A", "")
RSIG = tm_run(BB3, "A", "")
assert len(RS) - 1 == 21 and sum(v == "1" for v in RS[-1][1].values()) == 5 - 1
assert len(RSIG) - 1 == 14 and sum(v == "1" for v in RSIG[-1][1].values()) == 6
assert (16 ** 6) == 16_777_216

ALT = ("Two space-time diagrams with filled cells for 1. Left, 22 rows (steps 0 to 21) of the machine that runs "
       "longest: the block of 1s grows and shrinks as the head sweeps left and right, and it halts with four 1s. "
       "Right, 15 rows (steps 0 to 14) of the machine that leaves six 1s in a row.")


def table_text(delta):
    sym = lambda x: r"\sqcup" if x == "_" else x
    rows = sorted(delta.items(), key=lambda kv: (kv[0][0], kv[0][1] != "_"))
    return [rf"{q},\ {sym(a)} \mapsto {sym(b)},\ {'L' if d < 0 else 'R'},\ {p}" for (q, a), (b, d, p) in rows]


@figure("f5-turm-busy-beaver", size=(FULL, 3.2), alt=ALT)
def beaver(c):
    cw, rh = 0.22, 0.13
    lo, hi = tm_span(RS)
    c.label((0.3, 0.18), r"\text{longest run: } S(3) = 21", pos="right", size="small", color="accent")
    spacetime(c, RS, 0.3, 0.0, cw, rh, lo, hi, fill_ones=True)
    for i, line in enumerate(table_text(BB3S)):
        c.label((1.9, -0.1 - 0.2 * i), line, pos="right", size="scriptsize")
    lo2, hi2 = tm_span(RSIG)
    c.label((3.3, 0.18), r"\text{most 1s: } \Sigma(3) = 6", pos="right", size="small", color="accent")
    spacetime(c, RSIG, 3.3, 0.0, cw, rh, lo2, hi2, fill_ones=True)
    for i, line in enumerate(table_text(BB3)):
        c.label((5.15, -0.1 - 0.2 * i), line, pos="right", size="scriptsize")
