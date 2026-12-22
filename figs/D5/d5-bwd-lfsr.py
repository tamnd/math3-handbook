"""D5, Chapter 8, fig:bwd-lfsr. The shortest register for the sequence 100010011010111 of x^4 + x + 1.

The program runs all registers of length at most 4 and checks that only 1 + x^3 + x^4 generates the 15 terms.
"""

from itertools import product

from mhb.figlib import FULL, figure

S = [1, 0, 0, 0]
while len(S) < 15:
    S.append(S[-3] ^ S[-4])
assert "".join(map(str, S)) == "100010011010111"
good = [c for n in range(5) for c in product((0, 1), repeat=n)
        if all((S[j] + sum(a * S[j - 1 - i] for i, a in enumerate(c))) % 2 == 0 for j in range(n, 15))]
assert good == [(0, 0, 1, 1)]

ALT = ("Four boxes in a row with s j minus 1, s j minus 2, s j minus 3 and s j minus 4, joined by arrows to the right. "
       "Wires from the last two boxes meet in a plus sign below, and the sum s j goes back into the first box. On the "
       "right the output 100010011010111, with the first four terms shaded.")


@figure("d5-bwd-lfsr", size=(FULL, 1.75), alt=ALT)
def draw(c):
    w, h = 1.0, 0.7
    xs = [0.0, 1.5, 3.0, 4.5]
    for i, x in enumerate(xs):
        c.rounded_rect(x, 0, x + w, h, 0.07, color="ink", width=0.8)
        c.label((x + w / 2, h / 2), f"s_{{j-{i + 1}}}", pos="center", size="footnotesize", gap=0)
    for i in range(3):
        c.arrow((xs[i] + w, h / 2), (xs[i + 1], h / 2), width=0.7)
    ax, yb = xs[2] + w / 2, -0.75
    c.circle((ax, yb), 0.17, color="ink", width=0.7)
    c.label((ax, yb), "+", pos="center", size="footnotesize", gap=0)
    c.path([(ax, 0), (ax, yb + 0.17)], color="accent", width=0.8, arrow="->")
    c.path([(xs[3] + w / 2, 0), (xs[3] + w / 2, yb), (ax + 0.17, yb)], color="accent", width=0.8, arrow="->")
    c.path([(ax - 0.17, yb), (-0.5, yb), (-0.5, h / 2), (0, h / 2)], color="accent", width=0.8, arrow="->")
    c.label((1.2, yb), "s_j", pos="above", size="footnotesize", color="accent")
    x0, d = 6.3, 0.36
    c.region([(x0, 0), (x0 + 4 * d, 0), (x0 + 4 * d, h), (x0, h)], color="accent")
    for i, b in enumerate(S):
        c.label((x0 + (i + 0.5) * d, h / 2), str(b), pos="center", size="footnotesize", gap=0)
    c.text((x0 + 2 * d, -0.35), "initial state", pos="center", size="scriptsize", color="muted")
