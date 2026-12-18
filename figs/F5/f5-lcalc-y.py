"""F5, Chapter 5, fig:lcalc-y. Curry's Y and Turing's Θ unfold in different ways.

Left: Y g reduces to W W and then to g (W W), with W = λx. g (x x), and g (Y g) reduces to g (W W) in one step: the
two sides meet in a third term, and neither reduces to the other. Right: Θ g = A A g, with A = λx f. f (x x f),
reduces to g (Θ g) in 2 steps. The program reduces the terms by normal order (f5kit, after examples/F5/lambda) and
checks each step, as TestFixedPoint of the Go package does.
"""

from f5kit import l_app, l_equal, l_free, l_parse, l_std, l_step

from mhb.figlib import FULL, figure

G = l_free("g")
Y, TH = l_std("Y"), l_std("Theta")
W = l_parse("λx. g (x x)")
s1 = l_step(l_app(Y, G))[0]
assert l_equal(s1, l_app(W, W))
s2 = l_step(s1)[0]
assert l_equal(s2, l_app(G, l_app(W, W)))
assert l_equal(l_step(l_app(G, l_app(Y, G)))[0], s2)
t1 = l_step(l_app(TH, G))[0]
t2 = l_step(t1)[0]
assert not l_equal(t1, l_app(G, l_app(TH, G))) and l_equal(t2, l_app(G, l_app(TH, G)))

ALT = ("Left: the term Y g at the top left and g (Y g) at the top right. From Y g an arrow goes down to W W and another "
       "from W W to g (W W) at the bottom; from g (Y g) one arrow goes down to g (W W). Right: Theta g, an arrow to "
       "(lambda f. f (A A f)) g, and an arrow to g (Theta g).")


@figure("f5-lcalc-y", size=(FULL, 1.9), alt=ALT)
def fixed(c):
    c.view(-0.4, 10.2, -2.55, 0.35)
    N = {"Yg": (0.4, 0.0, r"\mathsf{Y}\, g"), "gYg": (3.6, 0.0, r"g\, (\mathsf{Y}\, g)"),
         "WW": (0.4, -1.1, r"W\, W"), "gWW": (2.0, -2.2, r"g\, (W\, W)")}
    for _, (x, y, t) in N.items():
        c.label((x, y), t, pos="center", size="footnotesize")
    c.arrow((0.4, -0.2), (0.4, -0.9), color="accent", width=0.7)
    c.arrow((0.6, -1.3), (1.75, -2.0), color="accent", width=0.7)
    c.arrow((3.4, -0.2), (2.25, -2.0), color="accent", width=0.7)
    c.label((2.0, -0.55), r"W = \lambda x.\, g\, (x\, x)", pos="center", size="scriptsize", color="muted")
    c.path([(5.3, 0.3), (5.3, -2.5)], color="light", width=0.4)
    M = [(6.0, 0.0, r"\Theta\, g = A\, A\, g"), (6.0, -1.1, r"(\lambda f.\, f\, (A\, A\, f))\, g"),
         (6.0, -2.2, r"g\, (A\, A\, g) = g\, (\Theta\, g)")]
    for x, y, t in M:
        c.label((x, y), t, pos="right", size="footnotesize")
    c.arrow((6.4, -0.2), (6.4, -0.9), color="accent", width=0.7)
    c.arrow((6.4, -1.3), (6.4, -2.0), color="accent", width=0.7)
    c.label((8.6, -0.55), r"A = \lambda x\, f.\, f\, (x\, x\, f)", pos="center", size="scriptsize", color="muted")
