"""F13, Chapter 10, fig:soar-opening. The sums of the eight-program example, stage by stage.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

HALTS = {0: (3, 1), 2: (2, 0), 3: (7, 0), 5: (5, 4)}   # program: (steps, output); the programs 1, 4, 6, 7 never halt
STAGES = range(9)
SUM = [sum((Fraction(1, 2 ** (e + 1)) for e, (t, _) in HALTS.items() if e <= s and t <= s), Fraction(0)) for s in STAGES]
F = Fraction
assert SUM == [0, 0, F(1, 8), F(5, 8), F(5, 8), F(41, 64), F(41, 64), F(45, 64), F(45, 64)]
JUMPS = {s: SUM[s] - SUM[s - 1] for s in STAGES if s and SUM[s] != SUM[s - 1]}
assert JUMPS == {2: F(1, 8), 3: F(1, 2), 5: F(1, 64), 7: F(1, 16)}
WHO = {s: next(e for e, (t, _) in HALTS.items() if t == s) for s in JUMPS}
assert WHO == {2: 2, 3: 0, 5: 5, 7: 3} and all(JUMPS[s] == F(1, 2 ** (e + 1)) for s, e in WHO.items())
LIMIT = SUM[-1]

HI = 2.9
ALT = ("A graph with the stages 0 to 8 on the horizontal axis and the sum on the vertical axis. The line is flat and jumps up four times. It is at zero until "
       "stage 2, where it rises by one eighth because program 2 halts. At stage 3 it rises by one half because of program 0. "
       "At stage 5 it rises by one sixty-fourth, a very small step, because of program 5. At stage 7 it rises by one sixteenth because of program 3. From there on it "
       "lies on a dashed line at forty-five sixty-fourths, the limit.")


def frac(q):
    return "0" if q == 0 else rf"\tfrac{{{q.numerator}}}{{{q.denominator}}}"


@figure("f13-soar-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, y0, dx, dy = 1.0, 0.95, 1.22, 7.2

    def at(s, q):
        return x0 + dx * s, y0 + dy * float(q)

    end = len(SUM)
    c.segment(at(0, 0), at(end, 0), color="muted", width=0.5)
    c.segment(at(0, 0), (x0, y0 + dy * 0.78), color="muted", width=0.5)
    for s in STAGES:
        x, y = at(s, 0)
        c.segment((x, y), (x, y - 0.08), color="muted", width=0.5)
        c.label((x, y - 0.3), str(s), pos="center", size="footnotesize")
    c.text((x0 + dx * end / 2, 0.15), "stage", size="footnotesize", color="muted")
    for q in (F(0), F(1, 8), F(5, 8)):
        x, y = at(0, q)
        c.segment((x - 0.08, y), (x, y), color="muted", width=0.5)
        c.label((x - 0.35, y), frac(q), pos="center", size="small")
    c.segment(at(0, LIMIT), at(end, LIMIT), color="muted", width=0.7, dash="dashed")
    c.label((at(end, 0)[0] + 0.35, at(0, LIMIT)[1]), frac(LIMIT), pos="center", size="small")
    for s in STAGES:
        c.segment(at(s, SUM[s]), at(s + 1, SUM[s]), color="accent", width=1.6)
        if s in JUMPS:
            c.segment(at(s, SUM[s - 1]), at(s, SUM[s]), color="accent", width=0.8)
    put = {2: (at(2, 0)[0] - 0.15, at(2, F(1, 16))[1], "left"), 3: (at(3, 0)[0] + 0.15, at(3, F(3, 8))[1], "right"),
           5: (at(5, 0)[0] + 0.0, at(5, F(5, 8))[1] - 0.75, "center"), 7: (at(7, 0)[0] + 0.0, at(7, F(5, 8))[1] - 0.75, "center")}
    for s, (x, y, pos) in put.items():
        c.label((x, y + 0.17), "+" + frac(JUMPS[s]), pos=pos, size="small", gap=0)
        c.text((x, y - 0.27), f"program {WHO[s]}", pos=pos, size="footnotesize", color="muted", gap=0)
    for s in (5, 7):
        c.arrow((at(s, 0)[0], put[s][1] + 0.42), (at(s, 0)[0], at(s, SUM[s - 1])[1] - 0.06), color="muted", width=0.6)
