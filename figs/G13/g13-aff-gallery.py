"""G13, Chapter 2, fig:aff-gallery. Eight spectra. A filled dot is a closed point and a hollow dot is a generic point that
is not closed. A bar at a point stands for nilpotent functions.

The program finds the primes of Z/12 and the nilpotent elements of its two factors.
"""

from mhb.figlib import FULL, figure, tint

PRIMES12 = [p for p in range(2, 12) if 12 % p == 0 and all(p % d for d in range(2, p))]
assert PRIMES12 == [2, 3]
assert [a for a in range(4) if any(a ** n % 4 == 0 for n in range(1, 3))] == [0, 2]   # Z/4 has a nilpotent
assert [a for a in range(3) if any(a ** n % 3 == 0 for n in range(1, 3))] == [0]      # Z/3 has none

NAMES = ["k", r"k[\varepsilon]", "R", r"\mathbb{Z}", r"\mathbb{Z}[i]", r"\mathbb{Z}/12", r"k[x] \times k",
         r"k[x, y]_{(x, y)}"]

ALT = ("Eight small pictures. The field k is one dot. The ring k[epsilon] is one dot with a bar. A discrete valuation ring R "
       "is a filled dot joined to a hollow dot. Z is a line with dots for 2, 3, 5 and 7 and a hollow dot at its end. Z[i] "
       "is a line with one dot over 2, one over 3, two over 5 and one over 7, and a hollow dot. Z/12 is a dot with a bar "
       "and a dot without. The product k[x] x k is a line with a hollow dot, and one more dot. The plane localized at "
       "the origin is one filled dot, joined to three hollow dots for curves through the origin, which are joined to "
       "one hollow dot at the top.")


def bar(c, x, y):
    c.segment((x - 0.3, y), (x + 0.3, y), color=tint("accent", 0.35), width=5.0)


def line(c, x0, x1, y):
    c.segment((x0, y), (x1, y), color=tint("accent", 0.35), width=1.5)


@figure("g13-aff-gallery", size=(FULL, 2.7), panels=8, cols=4, alt=ALT)
def gallery(*cs):
    closed = dict(color="ink", r=2.0)
    generic = dict(color="accent", hollow=True, r=2.8)
    for c, name in zip(cs, NAMES):
        c.polygon([(-1.5, -1.1), (1.5, -1.1), (1.5, 1.1), (-1.5, 1.1)], color="muted", width=0.4)
        c.label((0, -1.1), name, pos="below", size="footnotesize", gap=4)
    field, dual, dvr, z, zi, z12, prod, loc = cs
    field.point((0, 0), **closed)
    bar(dual, 0, 0)
    dual.point((0, 0), **closed)
    line(dvr, -0.6, 0.6, 0)
    dvr.point((-0.6, 0), **closed)
    dvr.point((0.6, 0), **generic)
    line(z, -1.25, 1.1, 0)
    line(zi, -1.25, 1.1, 0)
    for i, p in enumerate((2, 3, 5, 7)):
        x = -1.05 + 0.5 * i
        z.point((x, 0), **closed)
        z.label((x, 0), str(p), pos="below", size="scriptsize", gap=5)
        zeros = [r for r in range(p) if (r * r + 1) % p == 0]
        assert len(zeros) == {2: 1, 3: 0, 5: 2, 7: 0}[p]
        for y in (0.22, -0.22) if len(zeros) == 2 else (0,):
            zi.point((x, y), **closed)
        zi.label((x, -0.2), str(p), pos="below", size="scriptsize", gap=5)
    z.point((1.1, 0), **generic)
    zi.point((1.1, 0), **generic)
    bar(z12, -0.6, 0)
    for x, p in ((-0.6, 2), (0.6, 3)):
        z12.point((x, 0), **closed)
        z12.label((x, 0), f"({p})", pos="below", size="scriptsize", gap=6)
    line(prod, -1.2, 1.0, 0.35)
    for x in (-0.9, -0.4, 0.1):
        prod.point((x, 0.35), **closed)
    prod.point((1.0, 0.35), **generic)
    prod.point((0, -0.5), **closed)
    for x in (-0.8, 0, 0.8):
        loc.segment((0, -0.7), (x, 0), color=tint("accent", 0.35), width=1.0)
        loc.segment((x, 0), (0, 0.7), color=tint("accent", 0.35), width=1.0)
        loc.point((x, 0), **generic)
    loc.point((0, 0.7), **generic)
    loc.point((0, -0.7), **closed)
