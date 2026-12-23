"""S8, Chapter 2, fig:grw-opening and fig:grw-stays.

fig:grw-opening: Lan's crosses of tiles, steps 1, 2 and 3 (5, 9 and 13 tiles), and a dashed place for step 10.
fig:grw-stays: the same crosses with the middle tile dark (the part that stays) and the arms light (the part that
grows), each with its count 1 + 4 x n.

Method: cross() of the kit draws one middle tile and four arms of n tiles and gives back the count; the code checks
it against 1 + 4 n.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_grw import GROW, STAY, check, cross

S = 0.27


def rule(n):
    return 1 + 4 * n


ALT_GRW_OPENING = ("Three crosses of square tiles, labelled step 1, step 2 and step 3. Each has a middle tile and "
                   "four arms, 1, 2 and 3 tiles long. On the right, a dashed empty box with a question mark is "
                   "labelled step 10.")


@figure("s8-grw-opening", size=(FULL, 2.2), alt=ALT_GRW_OPENING)
def opening(c):
    kid(c)
    x = 0.0
    for n in (1, 2, 3):
        x += (n + 0.5) * S
        got = cross(c, n, at=(x, 0), s=S)
        check(f"tiles of step {n}", got, rule(n))
        c.text((x, -(3.5 + 0.2) * S), f"step {n}", pos="below", size="normalsize")
        x += (n + 0.5) * S + 0.55
    # a dashed place for step 10
    x += 0.2
    c.rounded_rect(x, -0.95, x + 2.0, 0.95, 0.12, color="muted", width=0.6, dash="dashed")
    c.label((x + 1.0, 0.1), "?", pos="center", math=False, size="Huge")
    c.text((x + 1.0, -(3.5 + 0.2) * S), "step 10", pos="below", size="normalsize")


ALT_GRW_STAYS = ("The three crosses of steps 1, 2 and 3, each with a dark middle tile and light arms. Under them: 1 "
                 "+ 4 times 1 = 5, 1 + 4 times 2 = 9 and 1 + 4 times 3 = 13. A key on the right says dark: stays, "
                 "light: grows.")


@figure("s8-grw-stays", size=(FULL, 2.3), alt=ALT_GRW_STAYS)
def stays(c):
    kid(c)
    x = 0.0
    for n in (1, 2, 3):
        x += (n + 0.5) * S
        got = cross(c, n, at=(x, 0), s=S, mid=STAY, arm=GROW)
        check(f"tiles of step {n}", got, rule(n))
        c.label((x, -(3.5 + 0.2) * S), rf"1 + 4 \times {n} = {rule(n)}", pos="below", size="normalsize")
        x += (n + 0.5) * S + 0.75
    c.text((x + 0.2, 0.45), "dark: stays", pos="right", size="normalsize")
    c.text((x + 0.2, -0.15), "light: grows", pos="right", size="normalsize")
