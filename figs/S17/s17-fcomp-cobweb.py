"""S17, Chapter 5, fig:fcomp-cobweb (05-fcomp-iterate.md).

f(x) = x/2 + 1 with y = x dotted; cobwebs from 6 (6, 4, 3, 2.5, ...) and from -2 (-2, 0, 1, 1.5, ...) to (2, 2).
"""
from mhb.figlib import WIDE, figure

f = lambda x: x / 2 + 1


def orbit(x, n):
    out = [x]
    for _ in range(n):
        out.append(f(out[-1]))
    return out


assert orbit(6, 3) == [6, 4, 3, 2.5] and orbit(-2, 3) == [-2, 0, 1, 1.5] and f(2) == 2


def web(x0, n):
    pts = [(x0, x0)]
    x = x0
    for _ in range(n):
        y = f(x)
        pts += [(x, y), (y, y)]
        x = y
    return pts


@figure("s17-fcomp-cobweb", size=(WIDE, 2.8), aspect="equal", alt="A rising line y = x/2 + 1 and a dotted diagonal line y = x cross at (2, 2). A staircase path starts at (6, 6) and steps down toward (2, 2). Another staircase path starts at (-2, -2) and steps up toward (2, 2).")
def cobweb(a):
    a.axes(-3, 7, -3, 7, xticks=[-2, 2, 4, 6], yticks=[-2, 2, 4, 6], xticklabels=["", "2", "4", "6"], zero="")
    a.label((-2, 0), "-2", pos="below right", size="footnotesize", gap=2.6)
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    a.segment((-2.8, -2.8), (6.8, 6.8), color="muted", dash="dotted")
    a.function(f, -2.8, 6.8, color="ink")
    a.polyline(web(6, 5), color="accent", width=0.9)
    a.polyline(web(-2, 5), color="accent", width=0.9)
    a.point((6, 6), color="accent")
    a.point((-2, -2), color="accent")
    a.point((2, 2), "(2, 2)", pos="below right", size="footnotesize")
    a.label((4.6, f(4.6)), "y = f(x)", pos="below right", size="footnotesize")
    a.label((6.6, 6.6), "y = x", pos="left", color="muted", size="footnotesize")
