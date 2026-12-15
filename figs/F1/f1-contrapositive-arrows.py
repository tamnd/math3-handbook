"""F1, Chapter 3, fig:pf-contrapositive. "If n squared is even, then n is even" and its contrapositive.

Two rows of the integers 0 to 9. In the top row the integers n with n squared even are marked, and each of them is
even. The contrapositive reads the same picture from outside: each odd n lies outside the marked set, so n squared
is odd. The program checks both statements on the integers 0 to 9.
"""

from mhb.figlib import FULL, figure, tint

NS = range(10)
assert all(n % 2 == 0 for n in NS if (n * n) % 2 == 0)
assert all((n * n) % 2 == 1 for n in NS if n % 2 == 1)

ALT = ("Two rows of the numbers 0 to 9 with n squared written below each. (a) The numbers whose square is even are "
       "framed, and the frames are exactly the even numbers, labelled n squared even implies n even. (b) The odd "
       "numbers are framed, and their squares 1, 9, 25, 49, 81 are odd, labelled n odd implies n squared odd.")

DX = 0.5


def row(c, pick):
    for n in NS:
        x = n * DX
        on = pick(n)
        c.rounded_rect(x - 0.2, -0.75, x + 0.2, 0.2, 0.06, color="accent" if on else "muted",
                       width=0.9 if on else 0.4, fill=tint("accent", 0.88) if on else "white")
        c.label((x, 0), str(n), pos="center", size="footnotesize")
        c.label((x, -0.45), str(n * n), pos="center", size="scriptsize", color="ink" if on else "muted")
    c.text((-0.3, 0), "$n$", pos="left", size="footnotesize")
    c.text((-0.3, -0.45), "$n^2$", pos="left", size="footnotesize")


@figure("f1-contrapositive-arrows", size=(FULL, 1.25), panels=2, alt=ALT)
def contra(a, b):
    row(a, lambda n: (n * n) % 2 == 0)
    a.caption = r"$n^2$ even $\Rightarrow$ $n$ even"
    row(b, lambda n: n % 2 == 1)
    b.caption = r"$n$ odd $\Rightarrow$ $n^2$ odd"
