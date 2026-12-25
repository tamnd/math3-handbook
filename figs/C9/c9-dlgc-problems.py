"""C9, Chapter 6, fig:dlgc-problems. The three problems and the reductions between them.

A diagram. Each box names what a problem gives and what it asks. An arrow from one problem to the next says that a
solver of the first gives a solver of the second. The program checks both arrows in the running group of order
1019 modulo 2039 with a = 123 and b = 456: the logarithm 123 of 572 gives the shared value 348, and the test
compares 348 with the third element.
"""

from mhb.figlib import figure, style, tint

P, Q, G = 2039, 1019, 4
A, B = 123, 456
X, Y = pow(G, A, P), pow(G, B, P)
assert (X, Y) == (572, 1777)
assert pow(G, Q, P) == 1 and G != 1
assert pow(Y, A, P) == pow(X, B, P) == 348

ALT = ("Three boxes in a row. The first box, discrete logarithm, gives g to the a and asks for a. The second, "
       "computational Diffie-Hellman, gives g to the a and g to the b and asks for g to the ab. The third, decisional "
       "Diffie-Hellman, gives three elements and asks whether the third is g to the ab. An arrow from the first box "
       "to the second is labelled compute Y to the a, and an arrow from the second to the third is labelled compare "
       "with Z. A note under the third box says that it is easy in the full group modulo p.")

BOXES = [
    ("discrete logarithm", r"g^a", r"a"),
    ("computational DH", r"g^a,\ g^b", r"g^{ab}"),
    ("decisional DH", r"g^a,\ g^b,\ Z", r"Z = g^{ab}\,?"),
]


@figure("c9-dlgc-problems", size=(5.3, 1.75), aspect="auto", alt=ALT)
def problems(c):
    c.view(0, 15.2, -1.25, 4.0)
    w, gap = 3.6, 2.2
    for i, (name, given, asks) in enumerate(BOXES):
        x0 = i * (w + gap)
        fill = tint("accent", 0.88) if i == 2 else None
        c.rounded_rect(x0, 0.0, x0 + w, 3.6, 0.3, color="accent" if i == 2 else "ink", fill=fill)
        c.text((x0 + w / 2, 2.95), name, size="footnotesize")
        c.label((x0 + w / 2, 1.85), r"\text{given } " + given, pos="center", size="footnotesize")
        c.label((x0 + w / 2, 0.8), r"\text{find } " + asks if i < 2 else asks, pos="center", size="footnotesize")
        if i < 2:
            c.arrow((x0 + w + 0.15, 1.8), (x0 + w + gap - 0.15, 1.8))
    c.label((w + gap / 2, 1.8), r"Y^a", pos="above", size="footnotesize")
    c.label((2 * w + 1.5 * gap, 1.8), r"Z' = Z", pos="above", size="footnotesize")
    c.text((2 * (w + gap) + w / 2, -0.75), r"easy in $(\mathbb{Z}/p\mathbb{Z})^\times$", size="footnotesize",
           color="accent")
