"""F13, Chapter 8, fig:frag-sequence. The powers of two up to 32 as remainders of one number, and what the formula checks.
"""

from mhb.figlib import FULL, figure, tint

C, D = 7175183, 6
DIV = [1 + (i + 1) * D for i in range(6)]
VAL = [C % m for m in DIV]
assert DIV == [7, 13, 19, 25, 31, 37] and VAL == [1, 2, 4, 8, 16, 32]

HI = 2.3
ALT = ("At the top a box with the two numbers c, which is 7175183, and d, which is 6. Six thin arrows lead down "
       "to six boxes in a row, for the places 0 to 5. Beside the arrows stand the divisors 7, 13, 19, 25, 31 and "
       "37. The boxes hold the remainders 1, 2, 4, 8, 16 and 32. Below the row an arc with an arrow leads from "
       "each box to the next one, with the words: times 2. An arrow from the left points at the first box with "
       "the word start, and one from the last box points to the right with the word result. The word place "
       "stands before the numbers of the places. The words at the bottom say that the formula checks the start "
       "and each arc, and that it reads the result.")


@figure("f13-frag-sequence", size=(FULL, HI), alt=ALT)
def sequence(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    m, dx, y = W / 2, 1.75, 1.75
    xs = [m + (i - 2.5) * dx for i in range(6)]
    c.rounded_rect(m - 2.4, H - 0.75, m + 2.4, H - 0.05, 0.1, width=0.7, color="ink", fill="white")
    c.label((m, H - 0.4), rf"c = {C}, \quad d = {D}", pos="center", size="small")
    for i, (x, n, v) in enumerate(zip(xs, DIV, VAL)):
        p, q = (m + (i - 2.5) * 0.75, H - 0.8), (x, y + 0.42)
        c.arrow(p, q, width=0.5, color="muted")
        t = 0.62
        c.label((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), str(n), pos="center", size="footnotesize", color="muted", halo=True)
        c.rounded_rect(x - 0.5, y - 0.35, x + 0.5, y + 0.35, 0.08, width=0.8, color="ink", fill=tint("accent", 0.85))
        c.label((x, y), str(v), pos="center", size="small")
        c.label((x, y - 0.6), str(i), pos="center", size="footnotesize", color="muted")
    for a, b in zip(xs, xs[1:]):
        r = [(a + 0.25 + (b - a - 0.5) * k / 20, y - 0.45 - 1.6 * (k / 20) * (1 - k / 20)) for k in range(21)]
        c.path(r, color="accent", width=0.9, arrow="->")
        c.label(((a + b) / 2, y - 1.1), r"\cdot \, 2", pos="center", size="footnotesize", color="accent")
    c.arrow((xs[0] - 1.35, y), (xs[0] - 0.58, y), width=1.2, color="accent")
    c.arrow((xs[-1] + 0.58, y), (xs[-1] + 1.35, y), width=1.2, color="accent")
    c.text((xs[0] - 1.05, y + 0.3), "start", size="footnotesize", color="accent")
    c.text((xs[-1] + 1.05, y + 0.3), "result", size="footnotesize", color="accent")
    c.text((xs[0] - 1.05, y - 0.6), "place", size="footnotesize", color="muted")
    c.text((m, 0.12), "the formula checks the start and each arc, and it reads the result", size="footnotesize", color="muted")
