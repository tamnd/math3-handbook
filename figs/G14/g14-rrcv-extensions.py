"""G14, Chapter 6, fig:rrcv-extensions. The line of extension classes of O_E by O_E for a curve E of genus 1.

An extension with the class a has the connecting map H^0(O_E) = k -> H^1(O_E) = k, 1 -> a. So h^0 of the bundle is
2 for a = 0 and 1 for a != 0.
"""

from mhb.figlib import FULL, figure

H0 = {a: 1 + (1 if a == 0 else 0) for a in (-2, -1, 0, 1, 2)}
assert H0[0] == 2 and all(H0[a] == 1 for a in H0 if a)
NAMES = {-2: r"-2\xi", -1: r"-\xi", 0: "0", 1: r"\xi", 2: r"2\xi"}
W = 2.1

ALT = ("A horizontal line with five marked points, the classes minus 2 xi, minus xi, 0, xi and 2 xi. Above the point 0 is "
       "the direct sum of two copies of O_E, and above each other point is the same bundle F_2.")


@figure("g14-rrcv-extensions", size=(FULL, 1.45), alt=ALT)
def extensions(c):
    c.arrow((-2.75 * W, 0), (2.75 * W, 0), color="muted", width=1.0, both=True)
    for a, name in NAMES.items():
        col = "series1" if a else "series2"
        c.point((a * W, 0), color=col, r=3.0)
        c.label((a * W, -0.15), name, pos="below", size="small")
        c.label((a * W, 0.75), r"\mathcal{F}_2" if a else r"\mathcal{O}_E \oplus \mathcal{O}_E", pos="above", size="small",
                color=col)
        c.segment((a * W, 0.18), (a * W, 0.72), color=col, width=0.7, dash="dotted")
    c.label((2.75 * W, -0.15), r"\operatorname{Ext}^1(\mathcal{O}_E, \mathcal{O}_E)", pos="below", size="small", color="muted")
