"""N5, Chapter 12, fig:gz-gamma-modulus.

Level curves |Gamma(z)| = c for c = 1/2, 1, 2 and 4 on the rectangle -4.5 <= Re z <= 3.5, |Im z| <= 2, with the
poles at 0, -1, -2, -3 and -4. Near each pole the large levels close up into small loops, and the curve |Gamma| = 1
passes through 1 and 2. The modulus decays as |Im z| grows, since |Gamma(x + iy)| <= |Gamma(x)| for x > 0.

The method: the program computes Gamma by the Lanczos series with the reflection formula on a 161 by 82 grid, draws
the level curves of log |Gamma| by marching squares, and checks |Gamma(1)| = |Gamma(2)| = 1, the bound for x > 0 at
grid points, and the residues (-1)^n/n! at the poles 0, ..., -4.
"""

import cmath
import math

from mhb.figlib import FULL, figure

P = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059,
     12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7]


def cgamma(z):
    if z.real < 0.5:
        return math.pi / (cmath.sin(math.pi * z) * cgamma(1 - z))
    z -= 1
    x = P[0] + sum(P[i] / (z + i) for i in range(1, 9))
    t = z + 7.5
    return math.sqrt(2 * math.pi) * t ** (z + 0.5) * cmath.exp(-t) * x


X0, X1, Y0, Y1, NX, NY = -4.5, 3.5, -2.0, 2.0, 160, 81
XS = [X0 + (X1 - X0) * i / NX for i in range(NX + 1)]
YS = [Y0 + (Y1 - Y0) * j / NY for j in range(NY + 1)]
G = [[math.log(abs(cgamma(complex(x, y)))) for x in XS] for y in YS]
assert abs(abs(cgamma(1 + 0j)) - 1) < 1e-13 and abs(abs(cgamma(2 + 0j)) - 1) < 1e-13
for x in (0.3, 1.0, 2.5):
    for y in (0.5, 1.0, 2.0):
        assert abs(cgamma(complex(x, y))) < math.gamma(x)
for n in range(5):
    h = 1e-7
    r = h * cgamma(complex(-n + h, 0))
    assert abs(r - (-1) ** n / math.factorial(n)) < 1e-5


def level(c):
    segs = []
    for j in range(NY):
        for i in range(NX):
            corners = [(XS[i], YS[j], G[j][i]), (XS[i + 1], YS[j], G[j][i + 1]),
                       (XS[i + 1], YS[j + 1], G[j + 1][i + 1]), (XS[i], YS[j + 1], G[j + 1][i])]
            cuts = []
            for (xa, ya, ga), (xb, yb, gb) in zip(corners, corners[1:] + corners[:1]):
                if (ga - c) * (gb - c) < 0:
                    s = (c - ga) / (gb - ga)
                    cuts.append((xa + s * (xb - xa), ya + s * (yb - ya)))
            if len(cuts) == 2:
                segs.append((cuts[0], cuts[1]))
            elif len(cuts) == 4:
                segs += [(cuts[0], cuts[1]), (cuts[2], cuts[3])]
    return chains(segs)


def chains(segs):
    key = lambda p: (round(p[0], 9), round(p[1], 9))
    ends = {}
    for k, (p, q) in enumerate(segs):
        ends.setdefault(key(p), []).append(k)
        ends.setdefault(key(q), []).append(k)
    used, out = set(), []
    for k in range(len(segs)):
        if k in used:
            continue
        used.add(k)
        line = list(segs[k])
        for side in (1, 0):
            while True:
                tip = line[-1] if side else line[0]
                nxt = [m for m in ends.get(key(tip), []) if m not in used]
                if not nxt:
                    break
                m = nxt[0]
                used.add(m)
                p, q = segs[m]
                other = q if key(p) == key(tip) else p
                if side:
                    line.append(other)
                else:
                    line.insert(0, other)
        out.append(line)
    return out


LEVELS = {c: level(math.log(c)) for c in (0.5, 1.0, 2.0, 4.0)}

ALT = ("A rectangle of the complex plane from -4.5 to 3.5 across and -2 to 2 up, with dots at 0, -1, -2, -3 and -4. "
       "Around each dot there are small closed curves. On the right, curves bend around the positive axis; the "
       "curve for the level 1 passes through 1 and 2.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-gz-gamma-modulus", size=(FULL * 0.7, 1.65), aspect="equal", alt=ALT)
def modulus(c):
    c.view(X0 - 0.3, X1 + 0.5, Y0 - 0.3, Y1 + 0.3)
    halo_axes(c, X0, X1, Y0, Y1, xlabel="", ylabel="", xticks=[-4, -3, -2, -1, 1, 2, 3], yticks=[-1, 1], zero="")
    for lev, lines in LEVELS.items():
        for line in lines:
            if len(line) > 2:
                c.curve(line, color="accent" if lev == 1.0 else "muted", width=1.0 if lev == 1.0 else 0.6)
    for n in range(5):
        c.point((-n, 0), hollow=True)
    c.point((1, 0))
    c.point((2, 0))
