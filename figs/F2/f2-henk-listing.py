"""F2, Chapter 7, fig:henk-listing. The program that lists the valid sentences: strings in a fixed order go to the
checker of Chapter 6; a string that writes a derivation with no open assumptions has its conclusion printed, and each
other string is rejected. On the right: a valid sentence is printed after finitely many steps; for a sentence that is
not valid, no answer ever comes.
"""

from mhb.figlib import FULL, figure

ALT = ("A flow diagram. On the left, a column of strings s 0, s 1, s 2 and dots, labelled all strings in order. An "
       "arrow leads to a box labelled checker of Chapter 6, with the question: a derivation with no open assumptions? "
       "An arrow labelled yes, in colour, leads to a box: print its conclusion. An arrow labelled no leads down to: "
       "reject, go to the next string. On the right, two notes: sigma valid, printed at some step; sigma not valid, "
       "never printed.")

H_IN = 1.4


@figure("f2-henk-listing", size=(FULL, H_IN), alt=ALT)
def listing(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    ym = H - 1.2
    for k, s in enumerate([r"s_0", r"s_1", r"s_2"]):
        c.label((0.6, H - 0.45 - 0.5 * k), s, pos="center", size="small")
    c.label((0.6, H - 0.45 - 1.4), r"\vdots", pos="center", size="small", color="muted")
    c.text((0.6, 0.2), "strings in order", size="footnotesize", color="muted")
    c.rounded_rect(1.9, ym - 0.6, 6.7, ym + 0.6, 0.15, color="muted", width=0.5)
    c.text((4.3, ym + 0.25), "checker of Chapter 6", size="footnotesize")
    c.text((4.3, ym - 0.25), "derivation, no open assumptions?", size="footnotesize", color="muted")
    c.arrow((1.0, ym), (1.8, ym), color="ink")
    c.rounded_rect(7.6, ym - 0.35, 10.3, ym + 0.35, 0.15, color="accent", width=0.5)
    c.text((8.95, ym), "print its conclusion", size="footnotesize", color="accent")
    c.arrow((6.8, ym), (7.5, ym), color="accent", label=r"\text{yes}", pos="above", at=0.5)
    c.arrow((4.3, ym - 0.7), (4.3, 0.45), color="muted", label=r"\text{no}", pos="right", at=0.5)
    c.text((4.3, 0.2), "reject; next string", size="footnotesize", color="muted")
    c.label((11.75, ym + 0.55), r"\sigma \text{ valid}", pos="center", size="small")
    c.text((11.75, ym + 0.1), "printed at some step", size="footnotesize", color="accent")
    c.label((11.75, ym - 0.6), r"\sigma \text{ not valid}", pos="center", size="small")
    c.text((11.75, ym - 1.05), "never printed", size="footnotesize", color="muted")
