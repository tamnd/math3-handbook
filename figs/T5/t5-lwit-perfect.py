"""T5, Chapter 9, fig:lwit-perfect. A homomorphism of perfect rings and its only lift to the Witt vectors."""

from mhb.figlib import FULL, figure

P = {"W(A)": (0, 2), "W(A')": (6, 2), "A": (0, 0), "A'": (6, 0)}
assert P["W(A)"][0] == P["A"][0] and P["W(A')"][0] == P["A'"][0]

ALT = ("A square. Above, W(A) with a dashed arrow H = W(h) to W(A'). Below, A with an arrow h to A'. The vertical "
       "arrows W(A) to A and W(A') to A' are the reductions modulo p.")


@figure("t5-lwit-perfect", size=(0.8 * FULL, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.9, 8.9, -0.55, 2.8)
    for name, q in P.items():
        c.label(q, name, pos="center", size="small")
    c.arrow((0.9, 2), (5.0, 2), color="accent", width=1.2, dash="dashed")
    c.label((2.95, 2.08), "H = W(h)", pos="above", size="footnotesize", color="accent")
    c.arrow((0.5, 0), (5.5, 0), color="ink", width=1.0)
    c.label((2.95, 0.08), "h", pos="above", size="footnotesize")
    for x, side in ((0, "left"), (6, "right")):
        c.arrow((x, 1.65), (x, 0.35), color="ink", width=1.0)
        c.label((x - 0.15 if side == "left" else x + 0.15, 1.0), r"\text{mod }p", pos=side, size="scriptsize", color="muted")
