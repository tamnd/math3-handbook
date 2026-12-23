"""T5, Chapter 9, fig:lwit-frobenius. V, F and FV = VF = p on the components, for a ring with pA = 0."""

from mhb.figlib import FULL, figure, tint

N = 4
X = [(i, 0) for i in range(N)]  # the component x_i^(p^e) is the pair (i, e)


def shift(x):
    return [None] + x[:-1]


def frobenius(x):
    return [q and (q[0], q[1] + 1) for q in x]


assert shift(frobenius(X)) == frobenius(shift(X)) == [None, (0, 1), (1, 1), (2, 1)]
PANELS = [("V", shift(X)), ("F", frobenius(X)), ("FV = VF = p", shift(frobenius(X)))]


def tex(q):
    return "0" if q is None else f"x_{q[0]}" + ("^p" if q[1] else "")


ALT = ("Three panels, each with the row x_0, x_1, x_2, x_3 above and arrows to a second row. "
       + " ".join(f"For {name} the second row is {', '.join(map(tex, row))}." for name, row in PANELS))


@figure("t5-lwit-frobenius", size=(FULL, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.8, 15.4, -2.75, 1.55)
    for k, (name, row) in enumerate(PANELS):
        x0 = 5.6 * k
        c.label((x0 + 1.5, 1.2), name, pos="center", size="footnotesize")
        for j in range(N):
            for y, q in ((0, X[j]), (-2.2, row[j])):
                c.rounded_rect(x0 + j - 0.42, y - 0.42, x0 + j + 0.42, y + 0.42, 0.1, color="accent" if y else "ink",
                               width=0.8, fill=tint("accent", 0.8) if y and q else None)
                c.label((x0 + j, y), tex(q), pos="center", size="scriptsize", color="ink" if q else "muted")
            if row[j]:
                c.arrow((x0 + row[j][0], -0.5), (x0 + j, -1.7), color="accent", width=0.9)
