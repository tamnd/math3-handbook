"""A2, Chapter 1, fig:fld-zorn-chain. A chain of independent sets and its union.

The sets S_1 = {1}, S_2 = {1, x}, S_3 = {1, x, x^2}, ... of F[x] form a chain: each contains the one before. Their union
is {1, x, x^2, ...}. A finite subset of the union, here {1, x^2, x^3}, lies in one member of the chain (S_4), which is
independent, so the finite subset is independent too. This is the step of the proof of thm:fld-basis-exists that
gives an upper bound. The program checks the chain property and that the marked finite set lies in S_4.
"""

from mhb.figlib import FULL, figure, style, tint

S = [set(range(k)) for k in range(1, 6)]
assert all(S[i] <= S[i + 1] for i in range(len(S) - 1))
FIN = {0, 2, 3}
first = next(i for i, s in enumerate(S) if FIN <= s)
assert first == 3
NAMES = ["1", "x", "x^2", "x^3", "x^4"]

ALT = ("Five nested rounded boxes, S_1 inside S_2 inside S_3 inside S_4 inside S_5, and a larger box around them "
       "marked as the union. S_1 holds 1, and each next box adds one power of x. Three of the elements, 1, x^2 and "
       "x^3, are circled; they all lie in S_4.")


@figure("a2-fld-zorn-chain", size=(FULL, 1.7), alt=ALT)
def zorn_chain(c):
    dx, h0 = 1.4, 0.55
    c.rounded_rect(-0.5, -1.5, len(S) * dx + 1.9, 1.5, 0.25, color="accent", width=style.CURVE,
                   fill=tint("accent", 0.93))
    for i in reversed(range(len(S))):
        x1 = (i + 1) * dx - 0.1
        h = h0 + 0.17 * i
        c.rounded_rect(-0.25, -h, x1, h, 0.18, color="ink", width=0.6, fill="white")
        c.label((x1 - 0.12, h - 0.02), f"S_{i + 1}", pos="below left", size="footnotesize")
    for k, name in enumerate(NAMES):
        p = (k * dx + 0.45, -0.1)
        c.label(p, name, pos="center")
        if k in FIN:
            c.circle(p, 0.32, color="accent", width=style.VECTOR)
    c.label((len(S) * dx + 0.4, -0.1), r"\cdots", pos="center")
    c.text((len(S) * dx + 1.35, 1.1), "union", pos="center", color="accent", size="footnotesize")
