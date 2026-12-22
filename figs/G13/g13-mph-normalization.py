"""G13, Chapter 5, fig:mph-normalization. The normalizations of the cusp, of the node and of Spec Z[sqrt 5].

The program finds the residue fields over 2, 3, 5 and 7 from the factors of x^2 - 5 and of x^2 - x - 1 modulo p.
"""

from mhb.figlib import FULL, figure, tint

TOP, S = 2.35, 1.35


def size(p, b, c0):
    """The size of the residue field of the only prime ideal over p, for the ring Z[x]/(x^2 + bx + c0)."""
    roots = [r for r in range(p) if (r * r + b * r + c0) % p == 0]
    assert len(roots) <= 1
    return p if roots else p * p


PRIMES = (2, 3, 5, 7)
UPPER = {p: size(p, -1, -1) for p in PRIMES}
LOWER = {p: size(p, 0, -5) for p in PRIMES}
assert UPPER == {2: 4, 3: 9, 5: 5, 7: 49} and LOWER == {2: 2, 3: 9, 5: 5, 7: 49}
cusp = lambda t: (t * t, t**3)
node = lambda t: (t * t - 1, t**3 - t)
assert node(1) == node(-1) == (0, 0)

ALT = ("Three pictures, each with an arrow from a line above to a curve below. Left, the cusp, with one marked point above the "
       "singular point. Middle, the node, with two marked points above the singular point. Right, two horizontal lines with points "
       "over 2, 3, 5 and 7 and their residue fields. The upper fields have 4, 9, 5 and 49 elements, and the lower fields 2, 9, 5 "
       "and 49. The lower point over 2 has a disc around it.")


@figure("g13-mph-normalization", size=(FULL, 2.6), panels=3, alt=ALT)
def normalization(a, b, d):
    n = 60
    for c, curve, m, marks in ((a, cusp, 1.12, (0,)), (b, node, 1.42, (1, -1))):
        c.path([(-1.7, -1.75), (1.7, TOP + 0.3)], color=None)
        shift = -0.65 if curve is cusp else 0.0
        c.curve([(-1.5, TOP), (1.5, TOP)], width=1.2)
        c.curve([(curve(m * k / n)[0] + shift, curve(m * k / n)[1]) for k in range(-n, n + 1)], width=1.2)
        c.arrow((0, TOP - 0.45), (0, 1.5), width=0.8)
        for t in marks:
            c.point((t, TOP), color="ink", r=2.2)
            c.label((t, TOP), f"t = {t}", pos="above", size="footnotesize", gap=5)
        c.point((shift, 0), color="ink", r=2.2)
        c.label((0, -1.75), "y^2 = x^3" if curve is cusp else "y^2 = x^2(x + 1)", pos="center", size="footnotesize")
    d.path([(-1.7, -1.75), (1.7, TOP + 0.3)], color=None)
    d.curve([(-1.6, TOP), (1.6, TOP)], width=1.2)
    d.curve([(-1.6, 0), (1.6, 0)], width=1.2)
    d.arrow((0, TOP - 0.45), (0, 0.55), width=0.8)
    for i, p in enumerate(PRIMES):
        x = -1.2 + 0.8 * i
        if UPPER[p] != LOWER[p]:
            d.circle((x, 0), 0.2, color="accent", width=0.6, fill=tint("accent", 0.7))
        for y, field, side in ((TOP, UPPER, "above"), (0, LOWER, "below")):
            d.point((x, y), color="ink", r=2.2)
            d.label((x, y), rf"\mathbb{{F}}_{{{field[p]}}}", pos=side, size="footnotesize", gap=5 if y else 8)
    d.label((0, -1.75), r"\operatorname{Spec}\mathbb{Z}[\sqrt{5}]", pos="center", size="footnotesize")
