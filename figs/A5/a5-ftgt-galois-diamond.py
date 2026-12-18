"""A5, Chapter 6, fig:ftgt-galois-diamond. Four equivalent conditions for a finite extension L/K to be Galois.

(a) L is the splitting field over K of a separable polynomial; (b) L/K is normal and separable; (c) |Aut(L/K)| =
[L:K]; (d) the fixed field of Aut(L/K) is K. The proof in the text runs (a) => (c) => (d) => (b) => (a). The program
checks that the four arrows form one cycle through all four conditions.
"""

from mhb.figlib import figure

EDGES = [("a", "c"), ("c", "d"), ("d", "b"), ("b", "a")]
nxt = dict(EDGES)
seen, v = [], "a"
while v not in seen:
    seen.append(v)
    v = nxt[v]
assert sorted(seen) == ["a", "b", "c", "d"] and v == "a"

ALT = ("Four boxes at the corners of a diamond. Top: (a) L is the splitting field of a separable polynomial over K. "
       "Right: (c) the automorphism group has order [L:K]. Bottom: (d) the fixed field of Aut(L/K) is K. Left: (b) "
       "L/K is normal and separable. Arrows run from (a) to (c), from (c) to (d), from (d) to (b) and from (b) "
       "back to (a), so all four conditions are equivalent.")

POS = {"a": (0, 1.0), "c": (1.55, 0), "d": (0, -1.0), "b": (-1.55, 0)}
TEXT = {"a": r"(a) splitting field of a separable $f \in K[x]$",
        "c": r"(c) $|\mathrm{Aut}(L/K)| = [L:K]$",
        "d": r"(d) $L^{\mathrm{Aut}(L/K)} = K$",
        "b": r"(b) $L/K$ normal and separable"}
W = {"a": 1.75, "c": 1.05, "d": 0.95, "b": 1.25}


@figure("a5-ftgt-galois-diamond", size=(5.3, 2.2), alt=ALT)
def diamond(c):
    for k, (x, y) in POS.items():
        w = W[k]
        c.rounded_rect(x - w, y - 0.2, x + w, y + 0.2, 0.08, color="muted", width=0.5)
        c.text((x, y), TEXT[k], size="footnotesize")
    for p, q in EDGES:
        (x0, y0), (x1, y1) = POS[p], POS[q]
        sx = 1 if x1 > x0 else -1
        sy = 1 if y1 > y0 else -1
        a = (x0 + sx * 0.5 if p in "ad" else x0, y0 + sy * 0.22 if p in "ad" else y0 + sy * 0.22)
        b = (x1 - sx * 0.25 if q in "cb" else x1 - sx * 0.5, y1 if q in "cb" else y1 - sy * 0.22)
        if q in "cb":
            b = (x1, y1 - sy * 0.22)
        if p in "cb":
            a = (x0, y0 + sy * 0.22)
        c.arrow(a, b, color="accent", width=0.7)
