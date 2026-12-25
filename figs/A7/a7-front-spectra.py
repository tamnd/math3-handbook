"""A7, front matter, fig:a7-spectra. The spectra of the rings of numbers of the book, drawn as Mumford drew them.

Top row, left: Spec Z, a line of closed points (p), one for each prime, and the generic point (0), which lies on the
whole line and is drawn as the tinted line itself. Top row, middle: Spec Z/12, the two points (2) and (3) of Spec Z;
the point (2) has a ring around it, since the local ring of Z/12 there is Z/4, which has the nilpotent 2. Top row,
right: Spec Z[i] over Spec Z, with the fibres over 2, 3 and 5. Bottom row, left: Spec Z[x], with the fibre over each
prime p drawn as a vertical line, the generic fibre over (0) dashed, and the line V(x) across them. Bottom row, right:
the three local rings Z_(p), Z_p and k[[x]], each with one closed point and one generic point.

The program checks that the points drawn are the primes: the closed points of Spec Z are primes, the points of
Spec Z/12 are the primes that divide 12 and the ringed one is the prime whose square divides 12. Over p, the points of
Spec Z[i] are the roots of x^2 + 1 modulo p, and a double root gets a ring. The line V(x) meets the fibre over p in
one point, since F_p[x]/(x) is the field F_p.
"""

from mhb.figlib import FULL, figure, tint


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def roots(p):
    """The roots of x^2 + 1 modulo p, each with its multiplicity."""
    rs = [r for r in range(p) if (r * r + 1) % p == 0]
    return [(r, 1 + ((2 * r) % p == 0)) for r in rs]


Z_PRIMES = [2, 3, 5, 7, 11]
assert all(is_prime(p) for p in Z_PRIMES)
Z12 = [p for p in Z_PRIMES if 12 % p == 0]
FAT12 = [p for p in Z12 if 12 % (p * p) == 0]
assert Z12 == [2, 3] and FAT12 == [2]
FIBRE = {p: roots(p) for p in (2, 3, 5)}
assert FIBRE == {2: [(1, 2)], 3: [], 5: [(2, 1), (3, 1)]}
# Over 3 there is no root, so the fibre is the one point (3) with residue field F_9. Over 5 the roots 2 and 3 give the
# primes (5, i - 2) = (2 - i) and (5, i - 3) = (2 + i), since 2 - i and 2 + i have norm 5, and i = 2 modulo 2 - i
# and i = -2 = 3 modulo 2 + i.
assert (2 * 2 + 1) % 5 == 0 and (3 * 3 + 1) % 5 == 0
ZX = [2, 3, 5, 7]
assert all(is_prime(p) for p in ZX)   # F_p[x]/(x) = F_p is a field, so V(x) meets each fibre in a closed point

ALT = ("Five pictures of spectra. Top left: a tinted horizontal line with five dots marked 2, 3, 5, 7 and 11, and "
       "the label (0) at its right end, for Spec Z. Top middle: the same line, faint, with dots only at 2 and 3, and "
       "a ring around the dot at 2, for Spec Z/12. Top right: two horizontal lines, Spec Z below and Spec Z[i] "
       "above, with dashed fibres over 2, 3 and 5. Over 2 there is one ringed point (1 + i), over 3 one point (3), "
       "and over 5 two points, (2 - i) and (2 + i). Bottom left: Spec Z[x], with vertical lines over 2, 3, 5 and 7, "
       "a dashed vertical line over (0), and a horizontal line V(x) with a dot where it meets each of the four solid "
       "lines. Bottom right: three short tinted segments, each with a dot at its left end, for Z_(p), Z_p and "
       "k[[x]]; the dots are (p), (p) and (x), and the right ends are marked (0).")

COL = "series1"


def spec_z_line(c, x0, x1, y, primes, xs, faint=False):
    """A line of Spec Z from x0 to x1 at height y, with the closed points of the given primes at xs."""
    c.segment((x0, y), (x1, y), color=tint(COL, 0.75 if faint else 0.45), width=2.4)
    for p, x in zip(primes, xs):
        c.label((x, y - 0.12), str(p), pos="below", size="footnotesize")


@figure("a7-front-spectra", size=(FULL, 2.5), alt=ALT)
def spectra(c):
    # Spec Z
    xs = [0.4, 1.1, 1.8, 2.5, 3.2]
    spec_z_line(c, 0.0, 4.0, 4.6, Z_PRIMES, xs)
    c.points([(x, 4.6) for x in xs], color=COL)
    c.label((4.0, 4.6), "(0)", pos="above", size="footnotesize")
    c.label((2.0, 3.6), r"\operatorname{Spec} \mathbb{Z}", pos="center", size="footnotesize")

    # Spec Z/12, inside Spec Z
    xs12 = [5.2, 5.9, 6.6, 7.3, 8.0]
    spec_z_line(c, 4.8, 8.8, 4.6, Z_PRIMES, xs12, faint=True)
    for p, x in zip(Z_PRIMES, xs12):
        if p in Z12:
            c.point((x, 4.6), color=COL)
        if p in FAT12:
            c.circle((x, 4.6), 0.17, color=COL, width=0.6)
    c.label((6.8, 3.6), r"\operatorname{Spec} \mathbb{Z}/12", pos="center", size="footnotesize")

    # Spec Z[i] over Spec Z
    base, top = 4.0, 5.3
    px = {2: 9.9, 3: 11.0, 5: 12.7}
    c.segment((9.6, base), (13.5, base), color=tint(COL, 0.45), width=2.4)
    c.segment((9.6, top), (13.5, top), color=tint(COL, 0.45), width=2.4)
    for p, x in px.items():
        c.point((x, base), color=COL)
        c.label((x, base), str(p), pos="below", size="footnotesize")
        if len(FIBRE[p]) < 2:   # a fibre of one point; the two points over 5 get their own lines below
            c.segment((x, base + 0.15), (x, top - 0.15), color="muted", width=0.5, dash="dashed")
    c.point((px[2], top), color=COL)
    c.circle((px[2], top), 0.17, color=COL, width=0.6)
    c.label((px[2], top + 0.12), "(1 + i)", pos="above", size="footnotesize")
    c.point((px[3], top), color=COL)
    c.label((px[3], top + 0.12), "(3)", pos="above", size="footnotesize")
    for (r, _), dx, pos, name in zip(FIBRE[5], (-0.45, 0.45), (120, 60), ("(2 - i)", "(2 + i)")):
        c.point((px[5] + dx, top), color=COL)
        c.label((px[5] + dx, top + 0.12), name, pos=pos, size="footnotesize")
        c.segment((px[5], base + 0.15), (px[5] + dx, top - 0.15), color="muted", width=0.5, dash="dashed")
    c.label((11.3, 3.25), r"\operatorname{Spec} \mathbb{Z}[i] \to \operatorname{Spec} \mathbb{Z}", pos="center",
            size="footnotesize")

    # Spec Z[x]
    gx, vx = 0.5, {2: 1.5, 3: 2.5, 5: 3.5, 7: 4.5}
    y0, y1, yx = 0.7, 2.7, 1.5
    c.segment((gx, y0), (gx, y1), color=tint(COL, 0.45), width=1.2, dash="dashed")
    c.label((gx, y0), "(0)", pos="below", size="footnotesize")
    for p, x in vx.items():
        c.segment((x, y0), (x, y1), color=tint(COL, 0.45), width=1.2)
        c.label((x, y0), str(p), pos="below", size="footnotesize")
    c.segment((0.1, yx), (5.1, yx), color=COL, width=0.8)
    c.label((5.1, yx), "V(x)", pos="right", size="footnotesize")
    c.points([(x, yx) for x in vx.values()], color=COL)
    c.label((2.6, -0.3), r"\operatorname{Spec} \mathbb{Z}[x]", pos="center", size="footnotesize")

    # the three local rings of dimension 1
    for y, closed, ring in ((2.5, "(p)", r"\mathbb{Z}_{(p)}"), (1.6, "(p)", r"\mathbb{Z}_p"),
                            (0.7, "(x)", r"k[[x]]")):
        c.segment((9.0, y), (10.6, y), color=tint(COL, 0.45), width=2.4)
        c.point((9.0, y), color=COL)
        c.label((9.0, y), closed, pos="left", size="footnotesize")
        c.label((10.6, y), "(0)", pos="right", size="footnotesize")
        c.label((12.6, y), r"\operatorname{Spec} " + ring, pos="center", size="footnotesize")
