"""F13, Chapter 1, fig:hilp-pra. The three layers of primitive recursive arithmetic: function signs, their defining
equations, and one induction rule. The program evaluates the equations of the three functions on small numbers and
compares the values with sums, products and powers.
"""

from mhb.figlib import figure, tint


def rec(g, h):
    """f(x, 0) = g(x), f(x, S(y)) = h(x, f(x, y))."""
    def f(x, y):
        return g(x) if y == 0 else h(x, f(x, y - 1))
    return f


add = rec(lambda x: x, lambda x, v: v + 1)
mul = rec(lambda x: 0, lambda x, v: add(v, x))
power = rec(lambda x: 1, lambda x, v: mul(v, x))
for a in range(5):
    for b in range(5):
        assert (add(a, b), mul(a, b), power(a, b)) == (a + b, a * b, a ** b)

WI, HI = 5.05, 2.35
ALT = ("Three layers, one above the other. The lowest layer has four boxes: S, the next number; sum; product; power. "
       "Arrows lead from S to sum, from sum to product and from product to power, since each function is defined from "
       "the one before it. The middle layer has two equations over each of the last three boxes: x + 0 = x and x + S(y) "
       "= S(x + y); x times 0 = 0 and x times S(y) = x times y + x; x to the power 0 = S(0) and x to the power S(y) = "
       "x to the power y times x. The top layer has the induction rule: from A(0) and A(x) implies A(S(x)) infer A(x), "
       "for A without quantifiers.")


@figure("f13-hilp-pra", size=(WI, HI), alt=ALT)
def pra(c):
    W, H = (WI - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    lay = [(0.03, 1.6), (1.8, 3.75), (3.95, H - 0.03)]
    for i, (a, b) in enumerate(lay):
        c.rounded_rect(0.03, a, W - 0.03, b, 0.15, color="accent" if i == 2 else "muted", width=0.6,
                       fill=tint("accent", 0.88) if i == 2 else "white")
    for (a, b), s in zip(lay, ("function signs", "equations", "induction")):
        c.text((0.2, b - 0.27), s, pos="right", size="footnotesize", color="accent" if s == "induction" else "muted",
               gap=0)
    xs = [1.1, 4.2, 7.6, 11.0]
    names = ["$S$", "sum", "product", "power"]
    for x, s in zip(xs, names):
        c.rounded_rect(x - 0.75, 0.25, x + 0.75, 0.95, 0.1, color="ink", width=0.6, fill="white")
        c.text((x, 0.6), s, pos="center", size="small")
    for x, z in zip(xs, xs[1:]):
        c.arrow((x + 0.8, 0.6), (z - 0.8, 0.6), width=0.7)
    eqs = [(r"x + 0 = x", r"x + S(y) = S(x + y)"), (r"x \cdot 0 = 0", r"x \cdot S(y) = x \cdot y + x"),
           (r"x^{0} = S(0)", r"x^{S(y)} = x^{y} \cdot x")]
    for x, (e, f) in zip(xs[1:], eqs):
        c.label((x, 2.85), e, pos="center", size="small")
        c.label((x, 2.3), f, pos="center", size="small")
    y = (lay[2][0] + lay[2][1]) / 2
    x = 6.0
    c.label((x, y + 0.3), r"A(0) \qquad A(x) \to A(S(x))", pos="center", size="small")
    c.segment((x - 2.1, y), (x + 2.1, y), width=0.5)
    c.label((x, y - 0.3), r"A(x)", pos="center", size="small")
    c.text((x + 2.3, y), "$A$ without quantifiers", pos="right", size="footnotesize")
