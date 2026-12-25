"""A7, Chapter 4, fig:pdec-dictionary. The dictionary between algebra and geometry for I = (x^2, xy).

The decomposition I = (x) meet (x^2, y) has the radicals (x) and (x, y). The isolated prime is the minimal one,
(x), whose zero set is the line x = 0, an irreducible component of V(I). The embedded prime (x, y) contains (x),
and its zero set is the origin, a point on that line. The program finds the radicals, sorts them into isolated and
embedded, and checks that the zero set of the embedded prime lies inside that of the isolated one.
"""

from mhb.figlib import WIDE, figure, tint

COMPS = {"(x)": {"x"}, "(x^2, y)": {"x", "y"}}           # component: the variables of its radical
RADS = list(COMPS.values())
ISO = [r for r in RADS if not any(s < r for s in RADS)]
EMB = [r for r in RADS if any(s < r for s in RADS)]
assert ISO == [{"x"}] and EMB == [{"x", "y"}]
GRID = [(a / 2, b / 2) for a in range(-4, 5) for b in range(-4, 5)]
zeros = lambda vs: {p for p in GRID if all(p["xy".index(v)] == 0 for v in vs)}
assert zeros({"x", "y"}) == {(0, 0)} < zeros({"x"})

ROWS = [("\\text{primary component } \\mathfrak{q}_i", "a piece of $V(I)$ with extra structure"),
        ("\\text{associated prime } \\mathfrak{p}_i", "the generic point of that piece"),
        ("\\text{isolated prime } (x)", "an irreducible component: the line $x = 0$"),
        ("\\text{embedded prime } (x, y)", "an embedded point: the origin")]

ALT = ("A table of four rows with arrows from left to right, beside a small picture. Primary component q_i goes to a "
       "piece of V(I) with extra structure. Associated prime p_i goes to the generic point of that piece. Isolated "
       "prime (x) goes to the line x = 0. Embedded prime (x, y) goes to the origin. The picture shows the vertical "
       "line x = 0 drawn thick, with a ring around the origin.")

COL = "accent"
DY = 0.42


@figure("a7-pdec-dictionary", size=(WIDE, 1.9), alt=ALT)
def dictionary(c):
    for k, (alg, geo) in enumerate(ROWS):
        y = -k * DY
        c.label((0, y), alg, pos="left", size="footnotesize")
        c.arrow((0.1, y), (0.55, y), color=tint(COL, 0.4), width=0.6)
        c.text((0.65, y), geo, pos="right", size="footnotesize")
    x0, y0 = 4.3, -1.5 * DY
    c.curve([(x0, y0 - 0.65), (x0, y0 + 0.65)], color=COL)
    c.circle((x0, y0), 0.1, color="ink", width=0.7)
    c.point((x0, y0), color="ink")
    c.label((x0, y0 + 0.65), "x = 0", pos="above", size="scriptsize")
