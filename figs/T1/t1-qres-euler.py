"""T1, Chapter 3, fig:qres-euler. Euler's criterion modulo 11.

For each a = 1, ..., 10 a stem shows a^5 mod 11 as +1 or -1 (the class 10). The stems go up exactly for the residues
1, 3, 4, 5, 9, the squares modulo 11. The program computes the powers and the squares and checks this.
"""

from mhb.figlib import figure

P = 11
POW = {a: pow(a, (P - 1) // 2, P) for a in range(1, P)}
SQ = sorted({x * x % P for x in range(1, P)})
assert SQ == [1, 3, 4, 5, 9] and set(POW.values()) == {1, 10}
assert all((POW[a] == 1) == (a in SQ) for a in POW)

ALT = ("A stem plot over a from 1 to 10. The stem at a goes up to plus 1 when a to the fifth is 1 modulo 11 and down to "
       "minus 1 when it is 10. The stems at 1, 3, 4, 5 and 9 go up; these are the squares modulo 11. The stems at 2, 6, "
       "7, 8 and 10 go down.")


@figure("t1-qres-euler", size=(4.2, 1.5), alt=ALT)
def stems(c):
    s = 0.36
    c.segment((0.2, 0), (10.6 * s + 0.2, 0), color="ink", width=0.5)
    for a, r in POW.items():
        x = a * s
        y = 0.45 if r == 1 else -0.45
        col = "series1" if r == 1 else "series2"
        c.segment((x, 0), (x, y), color=col, width=1.0)
        c.point((x, y), color=col, r=1.8)
        c.label((x, -0.08 if r == 1 else 0.08), str(a), pos="below" if r == 1 else "above", size="scriptsize")
    c.label((0.1, 0.45), r"+1", pos="left", size="scriptsize", color="series1")
    c.label((0.1, -0.45), r"-1", pos="left", size="scriptsize", color="series2")
    c.text((10.8 * s + 0.2, 0), r"$a^5 \bmod 11$", pos="right", size="footnotesize")
