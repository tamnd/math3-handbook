"""F2, Chapter 11, fig:inc-tarski. The liar cycle of Tarski's theorem: the fixed point lambda of not True(y). Truth of
lambda leads to its number outside Tr, to the falsity of lambda, to its number in Tr, and back to its truth.

The program checks that the four states form a cycle, each the negation of the one two steps on.
"""

from mhb.figlib import FULL, figure

STATES = [r"\mathfrak{N} \models \lambda", r"\ulcorner \lambda \urcorner \notin \mathrm{Tr}",
          r"\mathfrak{N} \mathrel{\not\models} \lambda", r"\ulcorner \lambda \urcorner \in \mathrm{Tr}"]
assert STATES[2] == STATES[0].replace(r"\models", r"\mathrel{\not\models}")
assert STATES[1] == STATES[3].replace(r"\in", r"\notin")
POS = [(3.0, 2.45), (10.2, 2.45), (10.2, 0.55), (3.0, 0.55)]
VIA = [r"\text{fixed point}", r"\text{definition of } \mathrm{Tr}", r"\text{fixed point}",
       r"\text{definition of } \mathrm{Tr}"]

ALT = ("Four boxes in a square joined by arrows in a cycle. Top left: N satisfies lambda. Arrow labelled fixed "
       "point to top right: the number of lambda is not in Tr. Arrow labelled definition of Tr down to bottom "
       "right: N does not satisfy lambda. Arrow labelled fixed point to bottom left: the number of lambda is in "
       "Tr. Arrow labelled definition of Tr up to top left. Above, the fixed point: lambda is equivalent to not "
       "True of the numeral of the number of lambda.")

H_IN = 1.45
BW, BH = 3.2, 0.7


@figure("f2-inc-tarski", size=(FULL, H_IN), alt=ALT)
def tarski(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    c.label((W / 2, 3.15), r"\mathsf{Q} \vdash \lambda \leftrightarrow \neg \mathrm{True}(\overline{\ulcorner \lambda "
            r"\urcorner})", pos="center", size="footnotesize", color="accent")
    for (x, y), t in zip(POS, STATES):
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.15, color="muted", width=0.6)
        c.label((x, y), t, pos="center", size="footnotesize")
    (x0, ya), (x1, _), _, (_, yb) = POS
    c.arrow((x0 + BW / 2, ya), (x1 - BW / 2, ya), color="ink", width=0.6)
    c.label((W / 2, ya), VIA[0], pos="above", size="scriptsize", color="muted")
    c.arrow((x1, ya - BH / 2), (x1, yb + BH / 2), color="ink", width=0.6)
    c.label((x1 + 0.1, (ya + yb) / 2), VIA[1], pos="right", size="scriptsize", color="muted")
    c.arrow((x1 - BW / 2, yb), (x0 + BW / 2, yb), color="ink", width=0.6)
    c.label((W / 2, yb), VIA[2], pos="above", size="scriptsize", color="muted")
    c.arrow((x0, yb + BH / 2), (x0, ya - BH / 2), color="ink", width=0.6)
    c.label((x0 - 0.1, (ya + yb) / 2), VIA[3], pos="left", size="scriptsize", color="muted")
