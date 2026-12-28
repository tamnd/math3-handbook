"""G14, Chapter 9, fig:hpol-genus. Degree and arithmetic genus of integral curves for d <= 7."""

from mhb.figlib import figure

TOP = 7


def plane(d):
    return (d - 1) * (d - 2) // 2


def castelnuovo(d):
    e = d // 2
    return (e - 1) ** 2 if d % 2 == 0 else e * (e - 1)


# Curves of type (a, b) on a smooth quadric have the degree a + b and the arithmetic genus (a - 1)(b - 1).
TYPES = {(a, b): (a + b, (a - 1) * (b - 1)) for a in range(1, 5) for b in range(a, 7) if 3 <= a + b <= TOP}
for d in range(3, TOP + 1):
    assert castelnuovo(d) == max(g for e, g in TYPES.values() if e == d) <= plane(d)
    m = (d - 1) // 2                  # the general form of the bound for P^3
    assert castelnuovo(d) == m * (m - 1) + m * (d - 1 - 2 * m)
assert [plane(d) for d in range(1, 8)] == [0, 0, 1, 3, 6, 10, 15]
assert [castelnuovo(d) for d in range(3, 8)] == [0, 1, 2, 4, 6]
MARKED = [(1, 2), (1, 3), (2, 2), (2, 3), (3, 3), (3, 4)]

ALT = ("Axes with the degree d from 1 to 7 and p_a from 0 to 15. An upper curve goes through 0, 0, 1, 3, 6, 10, 15 and a "
       "lower curve from d = 3 on through 0, 1, 2, 4, 6. Dots fill the integer points from 0 up to the lower curve, and "
       "the space between the curves is empty. Six dots have the names (1, 2), (1, 3), (2, 2), (2, 3), (3, 3), (3, 4).")


@figure("g14-hpol-genus", size=(5.2, 3.1), aspect="auto", alt=ALT)
def genus(c):
    c.axes(0, 7.4, 0, 16, xlabel="d", ylabel="p_a", xticks=list(range(1, 8)), yticks=[5, 10, 15], over=0.3)
    c.polyline([(d, plane(d)) for d in range(1, TOP + 1)], color="series1", width=1.4)
    c.region([(d, castelnuovo(d)) for d in range(3, TOP + 1)] + [(TOP, 0)], color="series2", k=0.88)
    c.polyline([(d, castelnuovo(d)) for d in range(3, TOP + 1)], color="series2", width=1.4)
    for d in range(1, TOP + 1):
        c.point((d, plane(d)), color="series1", r=2.8)
        for g in range(castelnuovo(d) + 1 if d > 2 else 0):
            c.point((d, g), color="series2", r=2.2)
    c.label((5.9, plane(6)), r"\frac{(d-1)(d-2)}{2}", pos="left", color="series1", size="small", gap=6)
    for t in MARKED:
        d, g = TYPES[t]
        c.label((d, g), f"({t[0]}, {t[1]})", pos="below" if g == 0 else "above", size="footnotesize", color="series2",
                gap=5 if g else 18)
