"""F8, Chapter 12, fig:stbl-circle. The five conditions on a stable formula and the tools of the proof.

The program checks that the five arrows form one closed way through all five conditions.
"""

from mhb.figlib import FULL, figure, tint

BOX = {1: ((1.5, 0), r"$\varphi$ is stable"), 2: ((6.0, 0), r"$|S_\varphi(A)| \leq |A|$"),
       3: ((10.5, 0), r"no infinite $\varphi$-tree"), 4: ((8.4, -2.3), r"$R_\varphi(x = x)$ is finite"),
       5: ((3.6, -2.3), r"$\varphi$-types have definitions")}
ARROW = [(1, 2, "sets, Ramsey"), (2, 3, "branches"), (3, 4, "compactness"), (4, 5, "least rank"), (5, 1, "a cut")]
NEXT = {a: b for a, b, _ in ARROW}
seen, k = [], 1
while k not in seen:
    seen.append(k)
    k = NEXT[k]
assert k == 1 and sorted(seen) == [1, 2, 3, 4, 5]

ALT = ("Five boxes: phi is stable; the number of phi-types over A is at most the size of A; no infinite phi-tree; the "
       "rank of phi is finite; phi-types have definitions. Arrows lead round from each box to the next one and back to "
       "the first, with the labels sets and Ramsey, branches, compactness, least rank, a cut.")


@figure("f8-stbl-circle", size=(FULL, 1.75), alt=ALT)
def circle(c):
    hw = {1: 1.1, 2: 1.35, 3: 1.5, 4: 1.55, 5: 1.85}
    hh = 0.42
    for k, ((x, y), words) in BOX.items():
        c.rounded_rect(x - hw[k], y - hh, x + hw[k], y + hh, 0.14, fill=tint("accent", 0.88), color="accent", width=0.8)
        c.text((x, y), words, size="footnotesize")
        c.label((x - hw[k] + 0.12, y + hh + 0.22), "%d" % k, pos="center", size="footnotesize", color="accent")
    for a, b, word in ARROW:
        (xa, ya), (xb, yb) = BOX[a][0], BOX[b][0]
        if ya == yb:
            d = 1 if xb > xa else -1
            p, q = (xa + d * (hw[a] + 0.08), ya), (xb - d * (hw[b] + 0.08), yb)
            m = ((p[0] + q[0]) / 2, ya + 0.27)
        elif a == 3:
            p, q = (10.4, -hh - 0.08), (9.0, -2.3 + hh + 0.08)
            m = (10.85, -1.15)
        else:
            p, q = (3.0, -2.3 + hh + 0.08), (1.6, -hh - 0.08)
            m = (1.7, -1.3)
        c.arrow(p, q, color="ink", width=0.9)
        c.text(m, word, size="scriptsize", color="ink")
