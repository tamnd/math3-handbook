"""F7, Chapter 11, fig:idty-bool. The two equivalences of Bool and the two loops that univalence gives them.

The program lists the four maps from {false, true} to itself, keeps those with a left and a right inverse, as in
BiInvertible of examples/F7/idty, and draws the arrows of the two that remain: the identity and the negation. On the
right each equivalence becomes a loop at Bool, ua(id), which is refl, and ua(not).
"""

from f7idty import bijective, loop, maps, mid_arrow
from mhb.figlib import FULL, figure

H = 1.45
EQUIVS = [f for f in maps(2, 2) if bijective(f, 2, 2)]
assert len(maps(2, 2)) == 4 and EQUIVS == [(0, 1), (1, 0)]
WORDS = (r"\mathrm{false}", r"\mathrm{true}")
STYLE = {(0, 1): ("series1", r"\mathrm{id}"), (1, 0): ("series2", r"\mathrm{not}")}
LOOPS = {(0, 1): r"\mathrm{ua}(\mathrm{id}) = \mathrm{ref\mkern1mu l}", (1, 0): r"\mathrm{ua}(\mathrm{not})"}
ALT = ("On the left two pairs of copies of false and true. In the first pair the identity sends false to false and "
       "true to true by straight arrows; in the second pair the negation sends false to true and true to false by "
       "crossing arrows. On the right a point Bool with two loops: ua of id, which is refl, and ua of not.")


@figure("f7-idty-bool", size=(FULL, H), alt=ALT)
def bool_figure(c):
    c.view(0, FULL, 0, H)
    ys = (1.0, 0.4)
    for k, f in enumerate(EQUIVS):
        xl = 0.55 + 1.45 * k
        xr = xl + 0.65
        col, name = STYLE[f]
        for i in range(2):
            c.point((xl, ys[i]), WORDS[i] if k == 0 else None, pos="left", size="footnotesize")
            c.point((xr, ys[i]))
        for i in range(2):
            c.arrow((xl + 0.07, ys[i]), (xr - 0.07, ys[f[i]]), color=col, width=0.7)
        c.label(((xl + xr) / 2, 1.2), name, pos="center", color=col, size="footnotesize")
    o = (4.15, 0.75)
    for cx, f, pos in ((3.8, (0, 1), "left"), (4.5, (1, 0), "right")):
        col = STYLE[f][0]
        pts = loop((cx, o[1]), 0.35, o)
        c.curve(pts, color=col, width=0.9)
        mid_arrow(c, pts, color=col, at=0.5)
        c.label(pts[len(pts) // 2], LOOPS[f], pos=pos, color=col, size="footnotesize")
    c.point(o, r=2.2)
    c.label((o[0], 0.2), r"\mathrm{Bool}", pos="center")
