"""F5, Chapter 11, fig:tdeg-degrees. The Turing degrees, the jump, and two incomparable degrees below 0'.

0, 0' and 0'' lie on a vertical line, and the jump moves each one up. The diamond from 0 to 0' holds the degrees
at or below 0', among them every c.e. degree, and a dashed diamond holds the degrees between 0' and 0''. Inside it a and b, the degrees of thm:tdeg-kleene-post, have their join
above both. The figure has no numbers; the program runs kleene_post, the mirror of KleenePost, and checks the
final strings 111010 and 111100 of fig:tdeg-finite-extension.
"""

from f5tdeg import OPPONENTS, kleene_post

from mhb.figlib import FULL, figure, tint

(SIGMA, TAU), _ = kleene_post(OPPONENTS)
assert SIGMA == [1, 1, 1, 0, 1, 0] and TAU == [1, 1, 1, 1, 0, 0]

ALT = ("A vertical chain 0, 0', 0'' with an arrow labelled jump from each to the next. A shaded diamond spans from "
       "0 to 0' and is labelled degrees at or below 0'. Inside it are a on the left and b on the "
       "right, joined to 0 below and to a join b above, which lies below 0'. A dashed diamond from 0' to 0'' "
       "holds the degrees between 0' and 0''.")

PTS = {"0": (0.0, 0.0), "a": (-0.8, 0.9), "b": (0.8, 0.9), "ab": (0.0, 1.6), "j1": (0.0, 2.4), "j2": (0.0, 4.0)}


@figure("f5-tdeg-degrees", size=(FULL * 0.62, 2.3), alt=ALT)
def degrees(c):
    c.view(-3.6, 3.6, -0.5, 4.4)
    c.polygon([(0, 0), (-1.5, 1.2), (0, 2.4), (1.5, 1.2)], fill=tint("accent", 0.88), color="accent", width=0.5)
    c.polygon([(0, 2.4), (-1.0, 3.2), (0, 4.0), (1.0, 3.2)], color="muted", width=0.4, dash="dashed")
    for p, q in (("0", "a"), ("0", "b"), ("a", "ab"), ("b", "ab"), ("ab", "j1")):
        c.segment(PTS[p], PTS[q], color="muted", width=0.5)
    for k, p in PTS.items():
        c.point(p, color="accent" if k in ("a", "b", "ab") else "ink", r=2.0)
    c.label(PTS["0"], r"\mathbf{0}", pos="below")
    c.label(PTS["a"], r"\mathbf{a}", pos="left", halo=True)
    c.label(PTS["b"], r"\mathbf{b}", pos="right", halo=True)
    c.label(PTS["ab"], r"\mathbf{a} \vee \mathbf{b}", pos="right", size="footnotesize")
    c.label(PTS["j1"], r"\mathbf{0}'", pos="left")
    c.label(PTS["j2"], r"\mathbf{0}''", pos="above")
    c.arrow((2.2, 0.1), (2.2, 2.3), color="ink", width=0.5)
    c.arrow((2.2, 2.5), (2.2, 3.9), color="ink", width=0.5)
    c.label((2.3, 1.2), r"\text{jump}", pos="right", size="scriptsize")
    c.label((2.3, 3.2), r"\text{jump}", pos="right", size="scriptsize")
    c.label((-1.6, 1.2), r"\text{degrees} \le \mathbf{0}'", pos="left", size="scriptsize", color="accent")
