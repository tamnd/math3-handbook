"""F10, Chapter 11, fig:eftp-reduction. Two reductions with the rules of k and s.

The rules are k x y -> x and s x y z -> x z (y z). The program reduces s k k a, which ends at a, and
s (k f) (s k k) x, which ends at f x, in normal order with `_eftp.trace`. It checks the final terms, the rule of each
step and the number of steps, and it prints the terms that the figure shows.
"""

from mhb.figlib import FULL, figure

from _eftp import ap, tex, trace

LEFT = trace(ap("s", "k", "k", "a"))
RIGHT = trace(ap("s", ap("k", "f"), ap("s", "k", "k"), "x"))
assert LEFT[-1][0] == "a" and [r for _, r in LEFT[1:]] == ["s", "k"]
assert RIGHT[-1][0] == ("f", "x") and [r for _, r in RIGHT[1:]] == ["s", "k", "s", "k"]

ALT = ("Two columns of terms joined by downward arrows, each arrow marked with the rule it uses. Left: s k k a "
       "becomes k a (k a) by the rule of s, then a by the rule of k. Right: s (k f) (s k k) x becomes k f x (s k k x) "
       "by the rule of s, then f (s k k x) by the rule of k, then f (k x (k x)) by the rule of s, then f x by the "
       "rule of k. At the top the two rules: k x y reduces to x, and s x y z reduces to x z (y z).")


def column(c, steps, x):
    top = 4.0
    for i, (t, rule) in enumerate(steps):
        y = top - i * 1.0
        c.label((x, y), tex(t), pos="center", size="footnotesize")
        if i:
            c.arrow((x, y + 0.78), (x, y + 0.22), color="muted", width=0.5)
            c.label((x + 0.15, y + 0.5), "\\mathsf{" + rule + "}", pos="right", size="scriptsize", color="accent")


@figure("f10-eftp-reduction", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def reduction(c):
    c.view(0.0, 10.0, -0.4, 5.6)
    c.label((5.0, 5.2), "\\mathsf{k}\\,x\\,y \\to x \\qquad \\mathsf{s}\\,x\\,y\\,z \\to x\\,z\\,(y\\,z)",
            pos="center", size="footnotesize")
    column(c, LEFT, 2.2)
    column(c, RIGHT, 7.0)
