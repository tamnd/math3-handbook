"""D14, Chapter 2, fig:npcr-left-set. The 32 assignments of the formula of the pruning example."""

from mhb.figlib import FULL, figure

M = 5
CLAUSES = [(1, 2), (1, 3), (1, 4, 5), (-1, -3), (-4, -5)]


def satisfies(a):
    x = [int(b) for b in format(a, f"0{M}b")]
    return all(any(x[abs(v) - 1] == (v > 0) for v in cl) for cl in CLAUSES)


SAT = [a for a in range(2**M) if satisfies(a)]
assert [format(a, "05b") for a in SAT] == ["01101", "01110", "10000", "10001", "10010", "11000", "11001", "11010"]
FIRST = SAT[0]
LEFT = [a for a in range(2**M) if any(b <= a for b in SAT)]
assert LEFT == list(range(FIRST, 2**M)) and FIRST == 13

ALT = ("A row of 32 dots, numbered from 0 to 31. The dots 0 to 12 are empty, and the dots 13 to 31 are filled. A dashed "
       "vertical line stands in front of dot 13, which has the label a star. Eight dots have a ring around them: 13, "
       "14, 16, 17, 18, 24, 25 and 26. On the left of the line stands the word no, and on the right the word yes.")


@figure("d14-npcr-left-set", size=(FULL, 1.1), aspect="auto", alt=ALT)
def left_set(c):
    for a in range(2**M):
        if a in SAT:
            c.point((a, 0), color="ink", hollow=True, r=4.2)
        c.point((a, 0), color="accent" if a in LEFT else "muted", hollow=a not in LEFT, r=2.0)
        if a in (0, 8, 16, 24, 31):
            c.label((a, -0.75), str(a), pos="center", size="footnotesize")
    c.segment((FIRST - 0.5, -1.0), (FIRST - 0.5, 1.5), color="ink", width=0.7, dash="dashed")
    c.label((FIRST, -0.75), "a^*", pos="center")
    c.text((FIRST - 1.0, 1.1), "no", pos="left", size="footnotesize")
    c.text((FIRST, 1.1), "yes", pos="right", size="footnotesize")
