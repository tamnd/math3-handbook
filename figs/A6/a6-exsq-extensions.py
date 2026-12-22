"""A6, Chapter 2, fig:exsq-extensions. The three classes of extensions of Z/3 by Z/3.

Left: Z/3 + Z/3 with f(x) = (x, 0) and g(a, b) = b, the split extension. Middle and right: Z/9 with f(x) = 3x and
g(x) = x mod 3, and g(x) = 2x mod 3. Each middle module is a column of dots grouped by the value of g. The program
checks that all three sequences are exact, that the middle and right ones do not split (no element of order 3 lies
over 1), and that they are not equivalent: an isomorphism u of Z/9 with u(3x) = 3x is multiplication by 1, 4 or 7,
and none of these turns the first g into the second.
"""

from mhb.figlib import figure

P = 3
SPLIT = [(a, b) for b in range(P) for a in range(P)]
Z9 = list(range(P * P))


def ext(k):
    return {"mid": sorted(Z9, key=lambda x: ((k * x) % P, x)), "f": lambda x: (P * x) % 9, "g": lambda m: (k * m) % P}


SPL = {"mid": SPLIT, "f": lambda x: (x, 0), "g": lambda m: m[1]}
E1, E2 = ext(1), ext(2)
for e in (SPL, E1, E2):
    img = {e["f"](x) for x in range(P)}
    assert len(img) == P and {e["g"](m) for m in e["mid"]} == set(range(P))
    assert img == {m for m in e["mid"] if e["g"](m) == 0}
for e in (E1, E2):
    assert all((P * m) % 9 != 0 for m in Z9 if e["g"](m) == 1)            # no splitting
units = [u for u in Z9 if u % 3 and (u * P) % 9 == P]                       # u(3) = 3
assert units == [1, 4, 7]
assert all(any(E2["g"]((u * m) % 9) != E1["g"](m) for m in Z9) for u in units)

ALT = ("Three panels, each with three columns of dots joined by thin arrows: a column 0, 1, 2 for Z/3, a middle "
       "column of nine dots, and a column 0, 1, 2 for Z/3. Left: the middle is Z/3 plus Z/3, its dots grouped by the "
       "second coordinate. Middle: the middle is Z/9, grouped as 0, 3, 6, then 1, 4, 7, then 2, 5, 8, by x mod 3. "
       "Right: Z/9 grouped as 0, 3, 6, then 2, 5, 8, then 1, 4, 7, by 2x mod 3. In each panel the dots 0, 1, 2 of "
       "the left column have arrows to the first group.")

XS = (0.0, 1.1, 2.2)
YE = {0: 1.6, 1: 0.6, 2: -0.4}


def name(m):
    return f"({m[0]},{m[1]})" if isinstance(m, tuple) else str(m)


def draw(c, e, title):
    ys = {}
    for i, m in enumerate(e["mid"]):
        grp = e["g"](m)
        ys[m] = YE[grp] + 0.3 - 0.3 * (i % 3)
    for x in range(P):
        c.point((XS[0], YE[x]), str(x), pos="left", r=1.8, size="scriptsize")
        c.point((XS[2], YE[x]), str(x), pos="right", r=1.8, size="scriptsize")
        q = (XS[1], ys[e["f"](x)])
        c.arrow((XS[0] + 0.08, YE[x]), (q[0] - 0.1, q[1]), color="muted", width=0.4)
    for m in e["mid"]:
        grp = e["g"](m)
        c.point((XS[1], ys[m]), r=1.8, color="accent" if grp == 1 else "ink")
        c.label((XS[1], ys[m]), name(m), pos="above right", size="tiny", gap=1.6, halo=True)
        c.arrow((XS[1] + 0.1, ys[m]), (XS[2] - 0.1, YE[grp]), color="muted", width=0.3)
    c.label((XS[1], -1.05), title, pos="center", size="footnotesize")


@figure("a6-exsq-extensions", size=(5.3, 2.5), panels=3, alt=ALT)
def extensions(a, b, c):
    draw(a, SPL, r"\mathbb{Z}/3 \oplus \mathbb{Z}/3")
    draw(b, E1, r"\mathbb{Z}/9,\ g(1) = 1")
    draw(c, E2, r"\mathbb{Z}/9,\ g(1) = 2")
