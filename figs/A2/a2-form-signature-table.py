"""A2, Chapter 10, fig:form-signature-table. The ten classes of real quadratic forms in three variables.

A class is fixed by its signature (n_+, n_-) with n_+ + n_- <= 3, so there are (3 + 1)(3 + 2)/2 = 10 classes.
Each is a dot at (n_+, n_-), with a form of the class as its label. The dots of one rank n_+ + n_- lie on one
diagonal line. The four classes of rank 3 are coloured. The method: the program lists the pairs, checks the count
10 = (n + 1)(n + 2)/2 for n = 3, and builds each label as the sum of n_+ squares minus n_- squares.
"""

from mhb.figlib import HALF, figure, style

N = 3
PAIRS = [(a, b) for a in range(N + 1) for b in range(N + 1) if a + b <= N]
assert len(PAIRS) == (N + 1) * (N + 2) // 2 == 10
VARS = "xyz"


def form(a, b):
    if a + b == 0:
        return "0"
    s = " + ".join(f"{VARS[i]}^2" for i in range(a))
    for i in range(a, a + b):
        s = (s + " - " if s else "-") + f"{VARS[i]}^2"
    return s


assert form(2, 1) == "x^2 + y^2 - z^2" and form(0, 2) == "-x^2 - y^2"

ALT = ("A triangle of ten dots in a grid, with n plus on the horizontal axis and n minus on the vertical axis, "
       "both from 0 to 3. Grey diagonal lines join the dots of equal rank. The four dots on the outer diagonal, of "
       "rank 3, are coloured. Each dot has a label such as x squared plus y squared minus z squared.")

POS = {(0, 3): "right"}


@figure("a2-form-signature-table", size=(HALF + 1.4, 2.9), alt=ALT)
def table(c):
    c.axes(0, 3.4, 0, 3.4, xlabel="n_+", ylabel="n_-", xticks=range(1, 4), yticks=range(1, 4))
    for r in range(1, N + 1):
        c.segment((r, 0), (0, r), color="muted", width=style.CONSTR, dash="dashed")
    for a, b in PAIRS:
        top = a + b == N
        c.point((a, b), r=2.4 if top else 1.8, color="accent" if top else "ink")
        c.label((a, b), form(a, b), pos=POS.get((a, b), "above right"), size="scriptsize",
                color="accent" if top else "ink")
