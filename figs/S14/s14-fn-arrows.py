"""S14, Chapter 1, fig:fn-arrows. Arrow diagrams. (a) The rule "square the number": each input has one arrow,
and two inputs may share an output. (b) "A number whose square is the input": the input 4 has two arrows, to 2 and
to -2, so this is not a rule with one output."""

from mhb.figlib import FULL, figure, tint

YS = [1.8, 1.2, 0.6, 0.0]


def column(c, x, items, w=0.7):
    c.rounded_rect(x - w / 2, -0.35, x + w / 2, 2.15, 0.3, color="ink", width=0.6, fill=tint("accent", 0.9))
    pts = {}
    for y, v in zip(YS, items):
        if v is not None:
            c.label((x, y), str(v), pos="center", size="small")
            pts[v] = (x, y)
    return pts


@figure("s14-fn-arrows", size=(FULL * 0.9, 2.4), alt="Two arrow diagrams. (a) Inputs -2, -1, 1, 2 on the left and outputs 1 and 4 on the right. Arrows: -2 to 4, -1 to 1, 1 to 1, 2 to 4. (b) Inputs 1 and 4 on the left and outputs -2, -1, 1, 2 on the right. Arrows: 1 to 1 and to -1, 4 to 2 and to -2.")
def arrows(c):
    ins = column(c, 0, [-2, -1, 1, 2])
    outs = column(c, 2.2, [None, 1, 4, None])
    for v in (-2, -1, 1, 2):
        a, b = ins[v], outs[v * v]
        c.path([(a[0] + 0.25, a[1]), (b[0] - 0.25, b[1])], color="accent", width=0.8, arrow="->")
    c.text((1.1, -0.6), "(a) square the input", pos="below", size="footnotesize")
    ins = column(c, 4.4, [None, 1, 4, None])
    outs = column(c, 6.6, [-2, -1, 1, 2])
    for v in (-2, -1, 1, 2):
        a, b = ins[v * v], outs[v]
        c.path([(a[0] + 0.25, a[1]), (b[0] - 0.25, b[1])], color="accent", width=0.8, arrow="->",
               dash="dashed" if v < 0 else "solid")
    c.text((5.5, -0.6), "(b) a number with this square", pos="below", size="footnotesize")
