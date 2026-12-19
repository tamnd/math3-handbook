"""A5, Chapter 1, fig:fext-evaluation. The evaluation map f -> f(alpha) from K[x] to L.

The kernel (m) is shaded inside K[x]; the image K(alpha) is shaded inside L. Two polynomials in the same class
f + (m) go to the same element f(alpha), and the multiples of m go to 0. The program checks this for alpha = cube root
of 2, m = x^3 - 2 and f = 1 + x: f and f + x m have the same value, and m and x m vanish.
"""

from mhb.figlib import FULL, figure, tint

A = 2 ** (1 / 3)


def ev(coeffs):
    return sum(c * A ** i for i, c in enumerate(coeffs))


M = [-2, 0, 0, 1]
XM = [0, -2, 0, 0, 1]
F = [1, 1]
FXM = [1, -1, 0, 0, 1]          # 1 + x + x m
assert abs(ev(M)) < 1e-12 and abs(ev(XM)) < 1e-12 and abs(ev(F) - ev(FXM)) < 1e-12

ALT = ("Two ovals. The left oval is K of x, with a shaded oval inside it marked m, holding the dots m and x m. Two "
       "more dots, f and f plus x m, lie outside the shaded part. The right oval is L, with a shaded oval inside "
       "marked K of alpha, holding the dots 0 and f of alpha. Arrows go from m and x m to 0, and from f and f plus x m "
       "to f of alpha.")


BEND = {"m": 0.05, "xm": -0.15, "f": 0.15, "g": 0.0}


def oval(c, cx, cy, rx, ry, **kw):
    import math
    pts = [(cx + rx * math.cos(t / 40 * math.pi), cy + ry * math.sin(t / 40 * math.pi)) for t in range(80)]
    c.path(pts, closed=True, **kw)


@figure("a5-fext-evaluation", size=(FULL, 2.2), alt=ALT)
def evaluation(c):
    oval(c, 0, 0, 1.8, 1.3, color="ink", width=0.7)
    oval(c, -0.5, -0.45, 0.85, 0.55, color="accent", width=0.6, fill=tint("accent", 0.85))
    oval(c, 5.2, 0, 1.6, 1.3, color="ink", width=0.7)
    oval(c, 5.0, -0.1, 1.05, 0.85, color="accent", width=0.6, fill=tint("accent", 0.85))
    c.label((-1.05, 0.62), "K[x]", pos="center")
    c.label((-0.5, -0.85), "(m)", pos="center", color="accent", size="footnotesize")
    c.label((6.15, 0.78), "L", pos="center")
    c.label((5.0, -0.7), r"K(\alpha)", pos="center", color="accent", size="footnotesize")
    src = {"m": (-0.9, -0.15), "xm": (-0.2, -0.55), "f": (0.2, 0.75), "g": (0.95, 0.25)}
    names = {"m": "m", "xm": "xm", "f": "f", "g": "f+xm"}
    dst = {"0": (4.55, -0.25), "fa": (5.35, 0.35)}
    for k, p in src.items():
        c.point(p, names[k], pos="below" if k in ("g", "m") else "above", r=1.8, size="footnotesize")
    c.point(dst["0"], "0", pos="below", r=1.8, size="footnotesize")
    c.point(dst["fa"], r"f(\alpha)", pos="above", r=1.8, size="footnotesize")
    for k, d in (("m", "0"), ("xm", "0"), ("f", "fa"), ("g", "fa")):
        (x0, y0), (x1, y1) = src[k], dst[d]
        c.path([(x0 + 0.12, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + BEND[k]), (x1 - 0.12, y1)], smooth=True,
               color="muted", width=0.5, arrow="->")
    c.label((2.6, 1.0), r"\operatorname{ev}_\alpha", pos="center", size="footnotesize")
