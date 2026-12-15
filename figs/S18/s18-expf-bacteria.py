"""S18, Chapter 4, fig:expf-bacteria (01-expf-definition.md).

Q(t) = 500 * 2^t for -1 <= t <= 4, heights in thousands. Dots at t = 0..4 (500, 1000, 2000, 4000, 8000); the
points t = 1.5 (about 1414) and t = -0.5 (about 354) with dotted guides.
"""
import math

from mhb.figlib import FULL, figure


def q(t):
    return 500 * 2 ** t / 1000


assert [round(q(t) * 1000) for t in range(5)] == [500, 1000, 2000, 4000, 8000]
assert round(q(1.5) * 1000) == 1414 and round(q(-0.5) * 1000) == 354
assert abs(q(1.5) - 0.5 * 2 * math.sqrt(2)) < 1e-12


@figure("s18-expf-bacteria", size=(FULL, 2.2), aspect="auto", alt="The curve Q of t = 500 times 2 to the t for t from -1 to 4 hours, with the counts in thousands. Dots at the whole hours show 500, 1000, 2000, 4000 and 8000. A marked point at t = 1.5 has the height about 1414, and one at t = -0.5 the height about 354.")
def bacteria(c):
    c.axes(-1.1, 4.3, 0, 8.6, xlabel="t", ylabel="Q", xticks=[-1, 1, 2, 3, 4], yticks=[1, 2, 4, 6, 8],
           yticklabels=["1000", "2000", "4000", "6000", "8000"])
    c.function(q, -1.1, 4.05, n=301, color="accent")
    for t in range(5):
        c.point((t, q(t)), color="ink")
    for t, pos in ((1.5, "above left"), (-0.5, "above")):
        c.segment((t, 0), (t, q(t)), color="muted", dash="dotted")
        c.point((t, q(t)), color="accent", hollow=True)
    c.label((1.5, q(1.5)), r"Q(1.5) \approx 1414", pos="above left", color="accent")
    c.label((-0.5, q(-0.5)), r"\approx 354", pos="above", color="accent")
    c.label((3.0, 5.6), r"Q(t) = 500 \cdot 2^t", pos="left", color="accent")
