"""N6, Chapter 9, fig:radn-decomposition. A distribution function and its three parts.

F(x) = 0.4 x^2 + 0.35 c(x) + 0.15 [x >= 0.5] + 0.1 [x >= 0.8] on [0, 1], with c the Cantor function. The panels
show F, the absolutely continuous part 0.4 x^2 (density 0.8 x), the singular continuous part 0.35 c and the
atomic part with the masses 0.15 at 0.5 and 0.1 at 0.8.

The program checks F(1) = 1, the jumps of F at 0.5 and 0.8, and the three parts of [0, 1/2]: 0.1, 0.175 and 0.15.
"""

from mhb.figlib import FULL, figure


def cantor(x, digits=40):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    c, b = 0.0, 0.5
    for _ in range(digits):
        x *= 3
        d = int(x)
        x -= d
        if d == 1:
            return c + b
        c += b * (d == 2)
        b /= 2
    return c


def ac(x):
    return 0.4 * x * x


def sc(x):
    return 0.35 * cantor(x)


def atoms(x):
    return 0.15 * (x >= 0.5) + 0.1 * (x >= 0.8)


def F(x):
    return ac(x) + sc(x) + atoms(x)


eps = 1e-9
assert abs(F(1) - 1) < 1e-12
assert abs(F(0.5) - F(0.5 - eps) - 0.15) < 1e-6 and abs(F(0.8) - F(0.8 - eps) - 0.1) < 1e-6
assert abs(ac(0.5) - 0.1) < 1e-12 and abs(sc(0.5) - 0.175) < 1e-12 and atoms(0.5) == 0.15

ALT = ("Four small graphs on [0, 1]. First: an increasing function with two jumps, at 0.5 and 0.8, and flat-looking "
       "stretches. Second: the smooth parabola 0.4 x squared. Third: a Cantor staircase that rises to 0.35. "
       "Fourth: a step function with steps of 0.15 at 0.5 and 0.1 at 0.8.")

XS = [i / 1458 for i in range(1459)]


def pieces(fn):
    """The graph of fn split at the jumps 0.5 and 0.8."""
    out = []
    for lo, hi in ((0, 0.5), (0.5, 0.8), (0.8, 1)):
        pts = [(x, fn(x)) for x in XS if lo <= x < hi] + [(hi, fn(hi - eps))]
        out.append(pts)
    return out


@figure("n6-radn-decomposition", size=(FULL, 1.7), panels=4, share=False, aspect="auto", alt=ALT)
def decomposition(a, b, c, d):
    tops = (1.0, 0.4, 0.35, 0.25)
    names = (r"$F$", r"$\nu_{ac}$: $0.4 x^2$", r"$\nu_{sc}$: $0.35 c$", r"$\nu_d$: jumps")
    for k, (cv, fn) in enumerate(zip((a, b, c, d), (F, ac, sc, atoms))):
        cv.axes(0, 1.08, 0, 1.1, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
        for pts in pieces(fn):
            cv.curve(pts, color="accent", width=1.1)
        if fn in (F, atoms):
            for j in (0.5, 0.8):
                cv.point((j, fn(j - eps)), hollow=True, r=1.3, color="accent")
                cv.point((j, fn(j)), r=1.3, color="accent")
        cv.caption = names[k]
        assert abs(fn(1) - tops[k]) < 1e-12
