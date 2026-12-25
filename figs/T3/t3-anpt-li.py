from math import log

from _anpt import li
from mhb.figlib import FULL, figure


def terms(x, n):
    """The sum of the first n terms (k-1)! x/log(x)^k."""
    u = log(x)
    t = s = x / u
    for k in range(1, n):
        t *= k / u
        s += t
    return s


for n, v in [(1, 72382.414), (2, 77621.627), (3, 78380.081)]:
    assert abs(terms(1e6, n) - v) < 1e-3
Q = {n: [(k / 20, terms(10 ** (k / 20), n) / li(10 ** (k / 20))) for k in range(40, 241)] for n in (1, 2, 3)}
assert all(a[1] < b[1] < d[1] < 1 for a, b, d in zip(Q[1], Q[2], Q[3]))      # three terms are the best of the three
assert abs(Q[1][-1][1] - 0.9623) < 1e-4 and Q[3][-1][1] > 0.999
ALT = ("Three curves against x on a logarithmic axis from one hundred to ten to the twelfth: the sum of one, two and "
       "three terms, divided by li of x. All approach the height 1 at the right. The curve of one term rises from 0.75 to 0.96, "
       "and the dashed one of two terms from 0.91 to 0.997. The dotted one of three terms first falls a little and then rises, "
       "and it is the nearest to 1.")


@figure("t3-anpt-li", size=(FULL * 0.85, 2.2), aspect="auto", alt=ALT)
def expansion(c):
    def up(pts):
        return [(x, 20 * (y - 0.7)) for x, y in pts]

    c.axes(2, 12, 0, 6.6, xlabel="x", ylabel="", xticks=range(2, 13, 2), origin=(2, 0), over=0.25, zero="",
           xticklabels=[f"10^{{{k}}}" for k in range(2, 13, 2)], yticks=[2, 4, 6], yticklabels=["0.8", "0.9", "1"])
    c.segment((2, 6), (12, 6), color="muted", width=0.6)
    c.curve(up(Q[1]), width=1.0)
    c.curve(up(Q[2]), color="ink", dash="dashed", width=0.8)
    c.curve(up(Q[3]), color="ink", dash="dotted", width=1.0)
    c.text((5.3, 4.3), "one term", pos="below right", size="footnotesize")
    c.text((3.7, 5.1), "two", pos="below right", size="footnotesize")
    c.text((2.6, 6.0), "three", pos="above right", size="footnotesize")
