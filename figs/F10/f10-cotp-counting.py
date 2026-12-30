"""F10, Chapter 9, fig:cotp-counting. The counting proof of the bound 2^n, for n = 2 on three places.

The four conditions {0: 1, 1: 1}, {0: 1, 1: 0}, {0: 0, 2: 1} and {0: 0, 2: 0} have two places each and are pairwise
incompatible. The union of their domains is E = {0, 1, 2}, with m = 3. The eight functions from E to {0, 1} are drawn
as columns of three cells; the cells that the condition fixes are drawn in full, and the free cell is grey. Under
each pair of columns a bracket names the one condition that both extend. The program checks that the four conditions form an antichain, that each has 2^(m - n) = 2 extensions, that no function extends two of
them, and that 4 * 2 = 2^3, so that the bound 2^n = 4 is reached.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _cotp import compatible, extends

CONDS = [{0: 1, 1: 1}, {0: 1, 1: 0}, {0: 0, 2: 1}, {0: 0, 2: 0}]
NAMES = ["p_1", "p_2", "p_3", "p_4"]
E = sorted(set().union(*CONDS))
M, N = len(E), 2
TOTAL = [dict(zip(E, v)) for v in product((0, 1), repeat=M)]

assert all(len(p) == N for p in CONDS)
assert all(not compatible(p, q) for i, p in enumerate(CONDS) for q in CONDS[i + 1:])
OWNER = []
for t in TOTAL:
    owners = [k for k, p in enumerate(CONDS) if extends(t, p)]
    assert len(owners) <= 1
    OWNER.append(owners[0] if owners else None)
for k in range(len(CONDS)):
    assert OWNER.count(k) == 2 ** (M - N)
assert len(CONDS) * 2 ** (M - N) == 2 ** M and None not in OWNER
# Sort the columns by owner, so that each bracket covers two neighbours.
ORDER = sorted(range(len(TOTAL)), key=lambda j: (OWNER[j], j))
assert [OWNER[j] for j in ORDER] == [0, 0, 1, 1, 2, 2, 3, 3]

W = 0.42
GAP = 0.25


def tex(p):
    return "\\{" + ",".join(f"{k}{{\\mapsto}}{v}" for k, v in sorted(p.items())) + "\\}"


ALT = ("Eight columns of three cells each, the eight functions from the places 0, 1, 2 to 0 and 1, with their "
       "values written in the cells. The columns come in four pairs. A bracket under each pair names the condition "
       "that both columns extend: 0 to 1 and 1 to 1; 0 to 1 and 1 to 0; 0 to 0 and 2 to 1; 0 to 0 and 2 to 0. In each "
       "column the two cells that the condition fixes are drawn in full, dark for 1 and white for 0, and the free "
       "cell is grey.")


@figure("f10-cotp-counting", size=(FULL * 0.85, 1.8), aspect="auto", alt=ALT)
def counting(c):
    c.view(-0.6, 8 * W + 3 * GAP + 0.3, -1.25, 3 * W + 0.35)
    xs = []
    for pos, j in enumerate(ORDER):
        x = pos * W + (pos // 2) * GAP
        xs.append(x)
        t, k = TOTAL[j], OWNER[j]
        for r, i in enumerate(E):
            y = (M - 1 - r) * W
            box = [(x, y), (x + W, y), (x + W, y + W), (x, y + W)]
            if i in CONDS[k]:
                c.polygon(box, fill="accent" if t[i] == 1 else "white", color="ink", width=0.6)
                c.label((x + W / 2, y + W / 2), str(t[i]), pos="center", size="tiny",
                        color="white" if t[i] == 1 else "ink")
            else:
                c.polygon(box, fill="light", color="muted", width=0.4)
                c.label((x + W / 2, y + W / 2), str(t[i]), pos="center", size="tiny", color="muted")
    for r, i in enumerate(E):
        c.label((-0.1, (M - 1 - r) * W + W / 2), str(i), pos="left", size="tiny", color="muted")
    for k in range(len(CONDS)):
        x0, x1 = xs[2 * k], xs[2 * k + 1] + W
        c.brace((x1, -0.08), (x0, -0.08), color="muted")
        c.label(((x0 + x1) / 2, -0.35), NAMES[k], pos="below", size="scriptsize")
        c.label(((x0 + x1) / 2, -0.72), tex(CONDS[k]), pos="below", size="tiny", color="muted")
