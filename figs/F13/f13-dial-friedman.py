"""F13, Chapter 7, fig:dial-friedman. The proof of ex:dial-divisor with falsity and with the claim C in its place, and the run
for n = 60.
"""

from mhb.figlib import FULL, figure, tint


def step(d):
    """The largest e with 2 <= e < d that divides d, or 0 if there is none."""
    return max((e for e in range(2, d) if d % e == 0), default=0)


RUN = [60]
while step(RUN[-1]):
    RUN.append(step(RUN[-1]))
assert RUN == [60, 30, 15, 5]

LEFT = ["Suppose: no $d$ satisfies $P$.", "No $d$ with $2 \\leq d \\leq k$ divides $n$,", "by induction on $k$.",
        "But $n$ divides $n$:"]
RIGHT = ["Theorem: if $P(d)$, then $C$.", "Each $d$ with $2 \\leq d \\leq k$ that divides $n$",
         "gives $C$, by induction on $k$.", "And $n$ divides $n$:"]

HI = 2.1
ALT = ("Two columns. The left column has the title: before. Its lines are: suppose that no d satisfies P; no d "
       "from 2 to k divides n, by induction on k; but n divides n; and at the end a shaded box with the sign for "
       "falsity. The right column has the title: after. Its lines are: theorem, if P of d then C; each d from 2 "
       "to k that divides n gives C, by induction on k; and n divides n; and at the end a shaded box with C. "
       "Below stand the words: the program for 60; and the chain 60, 30, 15, 5 with arrows, and below the 5 the "
       "label P(5).")


@figure("f13-dial-friedman", size=(FULL, HI), alt=ALT)
def friedman(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    for x, title, lines, end in ((0.2, "before", LEFT, r"\bot"), (W / 2 + 0.6, "after", RIGHT, "C")):
        c.text((x, H - 0.25), title, pos="right", size="small", color="accent", gap=0)
        ys = [H - 0.95, H - 1.65, H - 2.1, H - 2.8]
        for y, s in zip(ys, lines):
            c.text((x, y), s, pos="right", size="small", gap=0)
        c.rounded_rect(x + 3.6, ys[-1] - 0.27, x + 4.4, ys[-1] + 0.27, 0.1, fill=tint("accent", 0.75), color="accent", width=0.6)
        c.label((x + 4.0, ys[-1]), end, pos="center", size="small")
    c.segment((W / 2 + 0.1, H - 3.3), (W / 2 + 0.1, H), color="light", width=0.6)
    x, y = W / 2 + 0.6, 0.75
    c.text((W / 2 + 0.2, y), "The program for 60:", pos="left", size="small", gap=0)
    for i, n in enumerate(RUN):
        p = x + 0.35 + 1.2 * i
        last = i == len(RUN) - 1
        c.label((p, y), str(n), pos="center", color="accent" if last else "ink")
        if not last:
            c.arrow((p + 0.32, y), (p + 0.9, y), width=0.8)
    c.label((x + 0.35 + 3.6, y - 0.5), r"P(5)", pos="center", size="footnotesize", color="accent")
