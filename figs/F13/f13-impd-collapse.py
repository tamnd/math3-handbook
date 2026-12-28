"""F13, Chapter 12, fig:impd-collapse. The sets C(0), C(1) and C(Omega + 1) on the line of the ordinals.
"""

from mhb.figlib import FULL, figure

# The places on the line, not to scale: the two epsilon numbers, kappa = phi_2(0), the next epsilon number, Omega, Omega * 2.
MARK = [(1.9, "0"), (3.0, r"\varepsilon_0"), (3.9, r"\varepsilon_1"), (5.2, r"\varphi_2(0)"), (6.35, r"\varepsilon_{\varphi_2(0)+1}"), (8.3, r"\Omega"), (11.1, r"\Omega \cdot 2")]
X = {t: x for x, t in MARK}
ROWS = [("0", r"\varepsilon_0"), ("1", r"\varepsilon_1"), (r"\Omega + 1", r"\varepsilon_{\varphi_2(0)+1}")]
assert [x for x, _ in MARK] == sorted(x for x, _ in MARK)

HI = 1.8
ALT = ("Three horizontal gray lines, one below the other, for the sets C of 0, C of 1 and C of Omega plus 1, all with the same scale. Marks above the lines are, from left to right: 0, epsilon zero, epsilon one, the first value of the function with index 2, "
       "the next epsilon number after it, Omega and Omega times 2. On each line a thick colored bar begins at 0 and ends at a white point. On the first line it ends at epsilon zero, on the second at epsilon one, and on the third at the epsilon number after the first value of the function with index 2. "
       "From there to Omega the line is empty, and the word gap stands there. At Omega a new and shorter bar begins with a full point, and one more at Omega times 2, which goes to dots at the right end.")


@figure("f13-impd-collapse", size=(FULL, HI), alt=ALT)
def collapse(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    ys = [h - 1.3, h - 2.55, h - 3.8]
    shrink = 0.5   # the bars above Omega are drawn shorter than the first ones, in the same order
    for x, t in MARK:
        c.segment((x, h - 0.72), (x, ys[-1] - 0.3), color="light", width=0.6)
        c.label((x, h - 0.4), t + r"\vphantom{()}", pos="center", size="small", color="accent" if t in dict((b, a) for a, b in ROWS) else "ink")
    for (a, end), y in zip(ROWS, ys):
        c.label((0.05, y), rf"C({a})", pos="right", size="small", gap=0)
        c.segment((X["0"], y), (w - 0.5, y), color="muted", width=0.4)
        size = X[end] - X["0"]
        c.segment((X["0"], y), (X[end], y), color="accent", width=3)
        c.point((X["0"], y), color="accent", r=2.2)
        c.point((X[end], y), color="accent", hollow=True, r=2.4)
        c.text(((X[ROWS[-1][1]] + X[r"\Omega"]) / 2, y + 0.24), "gap", size="footnotesize", color="muted")
        for t in (r"\Omega", r"\Omega \cdot 2"):
            stop = min(X[t] + shrink * size, w - 0.65)
            c.segment((X[t], y), (stop, y), color="accent", width=3)
            c.point((X[t], y), color="accent", r=2.2)
            if stop < w - 0.65:
                c.point((stop, y), color="accent", hollow=True, r=2.4)
        c.label((w - 0.25, y), r"\cdots", pos="center", size="small", color="muted")
