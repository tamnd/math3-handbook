"""F5, Chapter 7, fig:rice-thue. The derivation of [H] from [A] in the semi-Thue system of the busy beaver BB2.

The program builds T_M with f5rice.thue_from_tm, in the order of the Go function ThueFromTM, checks that it has 14
rules, and applies them with f5rice.derive, which also checks that at most one rule applies at each word. The
derivation has 12 steps; the 6 made by rows of the machine (rules 2 and 3 of the text) are drawn in the accent
colour, the others, which add a blank or erase the tape, in grey.
"""

from f5rice import BB2, BB2_STATES, derive, thue_from_tm

from mhb.figlib import FULL, figure

SYS = thue_from_tm(BB2, BB2_STATES, "H")
assert len(SYS) == 14
D = derive(SYS, "[A]")
assert len(D) == 13 and D[-1][0] == "[H]"


def machine(rule):
    u, _ = rule
    return not u.endswith("]") and "H" not in u


assert sum(1 for _, r in D[1:] if machine(r)) == 6

ALT = ("Two columns of words joined by downward arrows, each arrow labelled by its rule. Left: [A], by A] to A "
       "blank], [A blank], by A blank to 1 B, [1 B], by B] to B blank], [1 B blank], by 1 B blank to A 1 1, [A 1 1], "
       "by [A 1 to [B blank 1, [B blank 1 1], by [B blank to [A blank 1, [A blank 1 1 1]. Right: by A blank to 1 B, "
       "[1 B 1 1 1], by B 1 to 1 H, [1 1 H 1 1], by H 1 to H twice, [1 1 H 1] and [1 1 H], by 1 H] to H] twice, "
       "[1 H] and [H]. The six rules that come from rows of the machine are coloured.")


def tex(w):
    return "".join({"_": r"{\sqcup}", "[": r"[\,", "]": r"\,]"}.get(ch, ch) for ch in w)


RH = 0.36


@figure("f5-rice-thue", size=(FULL, 2.6), alt=ALT)
def thue(c):
    c.view(0.6, 6.0, -RH * 6 - 0.3, 0.25)
    for k, (w, r) in enumerate(D):
        col, row = (0, k) if k < 7 else (1, k - 7)
        x, y = 2.0 + 3.3 * col, -RH * row
        c.label((x, y), tex(w), pos="right", size="footnotesize", gap=0)
        if r is None:
            continue
        if row == 0:        # the arrow from the bottom of the first column
            c.label((x - 0.35, y), r"\Rightarrow", pos="center", size="footnotesize",
                    color="accent" if machine(r) else "muted")
            c.label((x - 0.6, y), tex(r[0]) + r" \to " + tex(r[1]), pos="left", size="scriptsize",
                    color="accent" if machine(r) else "muted")
            continue
        c.arrow((x + 0.2, y + RH - 0.1), (x + 0.2, y + 0.1), width=0.5, color="accent" if machine(r) else "muted")
        c.label((x + 0.05, y + RH / 2), tex(r[0]) + r" \to " + tex(r[1]), pos="left", size="scriptsize",
                color="accent" if machine(r) else "muted")
