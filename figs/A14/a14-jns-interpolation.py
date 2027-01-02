"""A14, Chapter 9, fig:jns-interpolation. The three points a1 = (1, 0, 0), a2 = (0, 1, 1), a3 = (0, 1, 0), the values
of f = x v (y ^ z), of the terms z, x and x v y, and of the majority vote m(z, x, x v y). Checked: each term agrees
with f at the two points claimed in ex:jns-interpolation, and the vote equals f at all three points."""

from mhb.figlib import figure

PTS = [(1, 0, 0), (0, 1, 1), (0, 1, 0)]


def f(x, y, z):
    return x | (y & z)


TERMS = [("z", lambda x, y, z: z), ("x", lambda x, y, z: x), (r"x \vee y", lambda x, y, z: x | y)]
AGREE = {"z": {1, 2}, "x": {0, 2}, r"x \vee y": {0, 1}}
for name, t in TERMS:
    assert {k for k, p in enumerate(PTS) if t(*p) == f(*p)} >= AGREE[name]
VOTE = [sorted(t(*p) for _, t in TERMS)[1] for p in PTS]
assert VOTE == [f(*p) for p in PTS] == [1, 1, 0]

ALT = ("A table with three rows, for the points a1, a2 and a3, and five columns: the values of the terms z, x and "
       "x v y, the majority vote m, and f. In each term column the two values that agree with f are in color and "
       "the third is grey. The vote column equals the f column: 1, 1, 0.")


@figure("a14-jns-interpolation", size=(4.4, 1.3), alt=ALT)
def interpolation(c):
    heads = [n for n, _ in TERMS] + [r"m(z, x, x \vee y)", "f"]
    xs = [1.2, 2.2, 3.2, 4.7, 6.0]
    for x, h in zip(xs, heads):
        c.label((x, 0.6), h, pos="center", size="scriptsize")
    c.segment((0.5, 0.35), (6.4, 0.35), color="muted", width=0.5)
    c.segment((3.85, 0.85), (3.85, -1.45), color="muted", width=0.5)
    for k, p in enumerate(PTS):
        y = -0.6 * k
        c.label((0, y), rf"a^{k + 1} = ({p[0]}, {p[1]}, {p[2]})", pos="center", size="scriptsize")
        for x, (name, t) in zip(xs, TERMS):
            ok = k in AGREE[name]
            c.label((x, y), str(t(*p)), pos="center", color="series1" if ok else "muted", size="scriptsize")
        c.label((xs[3], y), str(VOTE[k]), pos="center", color="series2", size="scriptsize")
        c.label((xs[4], y), str(f(*p)), pos="center", size="scriptsize")
