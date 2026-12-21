"""T4, Chapter 12, fig:bsdm-proof-map.

The proof of Fermat's last theorem for p >= 5 as a chain of five boxes. A solution of a^p + b^p = c^p gives the
Frey curve, semistable with discriminant 16 (abc)^(2p) (Proposition bsdm-frey-discriminant). Wiles and
Taylor-Wiles make it modular, with a newform of level N = prod_{q | abc} q (Theorem bsdm-modularity). Ribet,
after Serre, lowers the level to 2 (Theorem bsdm-ribet). The space S_2(Gamma_0(2)) is 0, a contradiction.

The method: a diagram, with no data. The script checks that the chain has five boxes and four arrows, in the
order of the proof of Theorem bsdm-flt, and that the boxes do not overlap.
"""

import math

from mhb.figlib import FULL, figure

W, H = 3.8, 1.7
BOXES = [
    ((0.0, 0.0), ["a solution of", r"$a^p + b^p = c^p$", r"with $p \ge 5$"]),
    ((6.2, 0.0), [r"the Frey curve $E_{A, B}$", "semistable,", r"$\Delta = 16(abc)^{2p}$"]),
    ((12.4, 0.0), ["a newform of level", r"$N = \prod_{q \mid abc} q$"]),
    ((12.4, -3.6), ["a nonzero form", r"in $S_2(\Gamma_0(2))$"]),
    ((6.2, -3.6), [r"$S_2(\Gamma_0(2)) = 0$:", "a contradiction"]),
]
ARROWS = [
    (((W, H / 2), (6.2, H / 2)), ["Frey"], "above"),
    (((6.2 + W, H / 2), (12.4, H / 2)), ["Wiles,", "Taylor-Wiles"], "above"),
    (((12.4 + W / 2, 0.0), (12.4 + W / 2, -3.6 + H)), ["Ribet, after Serre"], "left"),
    (((12.4, -3.6 + H / 2), (6.2 + W, -3.6 + H / 2)), ["contradicts"], "above"),
]
assert len(BOXES) == 5 and len(ARROWS) == 4
for i, ((x0, y0), _) in enumerate(BOXES):
    for (x1, y1), _ in BOXES[i + 1:]:
        assert x0 + W <= x1 or x1 + W <= x0 or y0 + H <= y1 or y1 + H <= y0

ALT = ("Five rounded boxes joined by arrows in a snake: top row left to right, then down, then left. The boxes "
       "read: a solution of a^p + b^p = c^p with p at least 5; the Frey curve, semistable, with discriminant "
       "16(abc)^(2p); a newform of level N, the product of the primes dividing abc; a nonzero form in "
       "S_2(Gamma_0(2)); and, shaded, S_2(Gamma_0(2)) = 0, a contradiction. The arrows are labelled Frey; Wiles, "
       "Taylor-Wiles; Ribet, after Serre; and contradicts.")


def rounded(x0, y0, x1, y1, r, n=7):
    """The outline of a rectangle with round corners, as rounded_rect draws it."""
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(n):
            t = math.radians(a0 + 90 * k / (n - 1))
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts


@figure("t4-bsdm-proof-map", size=(FULL, 2.4), aspect="equal", alt=ALT)
def proof_map(c):
    c.view(-0.3, 16.5, -4.3, 2.6)
    for i, ((x0, y0), lines) in enumerate(BOXES):
        if i == len(BOXES) - 1:
            c.region(rounded(x0, y0, x0 + W, y0 + H, 0.25), color="accent", k=0.8)
        c.rounded_rect(x0, y0, x0 + W, y0 + H, 0.25, color="muted", width=0.6)
        n = len(lines)
        for k, words in enumerate(lines):
            y = y0 + H / 2 + 0.5 * ((n - 1) / 2 - k)
            c.text((x0 + W / 2, y), words, pos="center", size="footnotesize")
    for (p, q), lines, where in ARROWS:
        c.arrow(p, q, color="ink")
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        if where == "above":
            for k, words in enumerate(reversed(lines)):
                c.text((mx, my + 0.35 + 0.5 * k), words, pos="above", size="scriptsize", color="muted")
        else:
            c.text((mx - 0.25, my), lines[0], pos="left", size="scriptsize", color="muted")
