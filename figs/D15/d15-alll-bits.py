"""D15, Chapter 8, fig:alll-bits. Bits read and the bound on the code for the formula of ex:alll-k10.

The formula has n = 1200 variables, m = 1024 clauses of k = 10 literals, and b = 7. When call t has drawn its
values the run has read N = n + kt bits, and step 3 of the proof of thm:alll-entropy-compression bounds the code by
n + m + (t - 1)(k - 1) = 2215 + 9t bits. The program checks these forms and that t = 1015 is the point where they
are equal, so that the code is shorter for t > 1015.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

n, m, k = 1200, 1024, 10


def read(t):
    return n + k * t


def code(t):
    return n + m + (t - 1) * (k - 1)


assert all(code(t) == 2215 + 9 * t and read(t) == 1200 + 10 * t for t in range(0, 5000))
CROSS = Fraction(n + m - (k - 1) - n, 1)
assert CROSS == 1015 and read(1015) == code(1015) == 11350
assert all(code(t) < read(t) for t in range(1016, 5000)) and all(code(t) > read(t) for t in range(0, 1015))

ALT = ("A plot against t from 0 to 4000, with the vertical axis in thousands of bits from 0 to 42. A solid line "
       "rises from 1.2 at t = 0 to 41.2 at t = 4000. A dashed line starts higher, at 2.2, and rises more slowly, to "
       "38.2. They meet at t = 1015, at the height 11.35, marked by a dot and a dotted vertical line. Right of this "
       "point the dashed line is below the solid one.")

T1 = 4000


@figure("d15-alll-bits", size=(0.8 * FULL, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, T1 + 150, 0, 43, xlabel="t", ylabel="", xticks=[1015, 2000, 3000, 4000], yticks=[10, 20, 30, 40],
           over=0.06, zero="0")
    c.segment((0, read(0) / 1000), (T1, read(T1) / 1000), color="series1", width=style.CURVE)
    c.segment((0, code(0) / 1000), (T1, code(T1) / 1000), color="series2", width=style.CURVE, dash="dashed")
    c.segment((1015, 0), (1015, read(1015) / 1000), color="muted", width=style.CTRL, dash="dotted")
    c.point((1015, read(1015) / 1000), r=2.0)
    c.label((T1, read(T1) / 1000), "1200 + 10t", pos="above left", size="footnotesize", color="series1", gap=4.0)
    c.label((3600, code(3600) / 1000), "2215 + 9t", pos="below right", size="footnotesize", color="series2", gap=4.0)
