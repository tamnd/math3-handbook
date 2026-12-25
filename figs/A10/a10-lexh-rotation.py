"""A10, Chapter 2, fig:lexh-rotation. A cone triangle and its three turns, each one step to the right.

One turn sends (u, v, w) to (v, w, -u[1]). The program applies it three times to (f, iota, pi).
"""

from mhb.figlib import FULL, figure


def turn(t):
    objects, maps = t
    (x, n), (s, name, m) = objects[1], maps[0]
    return objects[1:] + [(x, n + 1)], maps[1:] + [(-s, name, m + 1)]


start = ([("A", 0), ("B", 0), (r"\operatorname{cone}(f)", 0), ("A", 1)],
         [(1, "f", 0), (1, r"\iota", 0), (1, r"\pi", 0)])
rows = [start]
for _ in range(3):
    rows.append(turn(rows[-1]))
# in each row the last object is the shift of the first one
assert all(o[3] == (o[0][0], o[0][1] + 1) for o, _ in rows)
assert rows[3][0] == [("A", 1), ("B", 1), (r"\operatorname{cone}(f)", 1), ("A", 2)]
assert rows[3][1] == [(-1, "f", 1), (-1, r"\iota", 1), (-1, r"\pi", 1)]

ALT = ("Four rows, each one step further to the right. The first row is A, B, cone(f), A[1] with the morphisms f, iota "
       "and pi. The second row begins with B and ends with B[1], and its last morphism is minus f[1]. The third row "
       "ends with cone(f)[1] after minus iota[1]. The fourth row is A[1], B[1], cone(f)[1], A[2], and all its "
       "morphisms have a minus sign. The last arrow of the rows two, three and four is colored.")
X = [0.0, 0.72, 1.62, 2.52, 3.3, 4.25, 5.2]
HALFW = {"A": 0.13, "B": 0.13, r"\operatorname{cone}(f)": 0.32}


def tex(x, n):
    return x + (f"[{n}]" if n else "")


@figure("a10-lexh-rotation", size=(FULL, 2.9), alt=ALT)
def rotation(c):
    for k, (objects, maps) in enumerate(rows):
        y = -0.72 * k
        for j, (x, n) in enumerate(objects):
            c.label((X[k + j], y), tex(x, n), pos="center", size="footnotesize")
        for j, (s, name, m) in enumerate(maps):
            half = lambda o: HALFW[o[0]] + (0.1 if o[1] else 0)
            p, q = X[k + j] + half(objects[j]) + 0.03, X[k + j + 1] - half(objects[j + 1]) - 0.03
            new = k > 0 and j == 2
            c.arrow((p, y), (q, y), color="accent" if new else "ink", width=1.0 if new else 0.7)
            c.label(((p + q) / 2, y + 0.17), ("-" if s < 0 else "") + tex(name, m), pos="center",
                    color="accent" if new else "ink", size="scriptsize")
