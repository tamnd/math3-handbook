"""F11, Chapter 1, fig:mltt-integers. The integers from -4 to 4 by their three constructors, with the successor.

An integer is ("zero",), ("pos", n) or ("neg", n). The program defines succ and pred by the cases of the chapter, reads
each term as a number (pos n is n + 1, neg n is -(n + 1)), and checks on all terms from -4 to 4 that succ adds 1,
that pred takes 1 away, that both composites give back the term, and that exactly two arcs of succ change the
constructor: neg 0 to zero and zero to pos 0. The points stand at their numbers on a line.
"""

from mhb.figlib import FULL, figure

H = 1.2


def succ(z):
    if z[0] == "zero":
        return ("pos", 0)
    if z[0] == "pos":
        return ("pos", z[1] + 1)
    return ("zero",) if z[1] == 0 else ("neg", z[1] - 1)


def pred(z):
    if z[0] == "zero":
        return ("neg", 0)
    if z[0] == "neg":
        return ("neg", z[1] + 1)
    return ("zero",) if z[1] == 0 else ("pos", z[1] - 1)


def value(z):
    if z[0] == "zero":
        return 0
    return z[1] + 1 if z[0] == "pos" else -(z[1] + 1)


TERMS = [("neg", n) for n in (3, 2, 1, 0)] + [("zero",)] + [("pos", n) for n in range(4)]
assert [value(z) for z in TERMS] == list(range(-4, 5))
assert all(value(succ(z)) == value(z) + 1 and value(pred(z)) == value(z) - 1 for z in TERMS)
assert all(succ(pred(z)) == z and pred(succ(z)) == z for z in TERMS)
CHANGE = [z for z in TERMS[:-1] if succ(z)[0] != z[0]]
assert CHANGE == [("neg", 0), ("zero",)]
DX, X0, Y = 0.56, 0.3, 0.42           # the step, the point of -4, the height of the line
COLOR = {"neg": "series3", "zero": "ink", "pos": "series1"}


def name(z):
    return r"\mathrm{zero}" if z[0] == "zero" else rf"\mathrm{{{z[0]}}}({z[1]})"


def x(z):
    return X0 + DX * (value(z) + 4)


assert x(TERMS[-1]) + 0.35 < FULL
ALT = ("A number line with nine points, at minus 4 to 4. Below them are their constructor names: neg 3, neg 2, neg 1, "
       "neg 0, zero, pos 0, pos 1, pos 2, pos 3. Above the line, arcs lead from each point to the next point on the "
       "right; these are the successor. The arcs from neg 0 to zero and from zero to pos 0 are drawn in a second "
       "color, since they change the constructor.")


@figure("f11-mltt-integers", size=(FULL, H), alt=ALT)
def integers_figure(c):
    c.view(0, FULL, 0, H)
    c.segment((X0 - 0.2, Y), (x(TERMS[-1]) + 0.2, Y), color="muted", width=0.6)
    for z in TERMS:
        c.point((x(z), Y), color=COLOR[z[0]])
        c.label((x(z), Y - 0.08), name(z), pos="below", color=COLOR[z[0]], size="scriptsize")
        c.label((x(z), Y + 0.06), str(value(z)), pos="above", color="muted", size="scriptsize")
    for z in TERMS[:-1]:
        a, b = x(z), x(succ(z))
        pts = [(a + 0.06 + (b - a - 0.12) * t / 20, Y + 0.32 + 0.22 * (1 - (2 * t / 20 - 1) ** 2)) for t in range(21)]
        change = z in CHANGE
        c.path(pts, color="series2" if change else "muted", width=0.8 if change else 0.6, arrow="->")
    c.text((x(TERMS[4]), H - 0.08), r"$\mathrm{succ}$", size="footnotesize", color="series2")
