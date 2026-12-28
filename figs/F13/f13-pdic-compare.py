"""F13, Chapter 11, fig:pdic-compare. The three cases of the comparison of two values, with an example for each.
"""

from mhb.figlib import FULL, figure

Z = ()   # a code is a tuple of terms (index, argument), as in the package examples/F13/veblen


def cmp(x, y):
    for s, t in zip(x, y):
        if c := cmp_term(s, t):
            return c
    return (len(x) > len(y)) - (len(x) < len(y))


def cmp_term(s, t):
    c = cmp(s[0], t[0])
    return cmp(s[1], t[1]) if c == 0 else cmp(s[1], (t,)) if c < 0 else cmp((s,), t[1])


def phi(a, b):
    return b if len(b) == 1 and cmp(b[0][0], a) > 0 else ((a, b),)


def add(x, y):
    return tuple(t for t in x if cmp_term(t, y[0]) >= 0) + y if y else x


ONE = phi(Z, Z)
TWO = add(ONE, ONE)
W = phi(Z, ONE)


FIVE = add(add(TWO, TWO), ONE)
E1, V0 = phi(ONE, ONE), phi(TWO, Z)
CASES = [  # the condition, the question that is left, an example (a, b, g, d) with its names
    (r"\alpha < \gamma", r"\beta \ \text{with}\ \varphi_{\gamma}(\delta)", (ONE, FIVE, TWO, Z), (r"\varphi_1(5)", r"\varphi_2(0)"), ("5", r"\varphi_2(0)")),
    (r"\alpha = \gamma", r"\beta \ \text{with}\ \delta", (ONE, FIVE, ONE, TWO), (r"\varphi_1(5)", r"\varphi_1(2)"), ("5", "2")),
    (r"\alpha > \gamma", r"\varphi_{\alpha}(\beta) \ \text{with}\ \delta", (ONE, ONE, Z, add(E1, ONE)), (r"\varphi_1(1)", r"\varphi_0(\varepsilon_1 + 1)"), (r"\varepsilon_1", r"\varepsilon_1 + 1")),
]
SIGN = {-1: "<", 0: "=", 1: ">"}


def left_over(a, b, g, d):
    k = cmp(a, g)
    return (b, d) if k == 0 else (b, phi(g, d)) if k < 0 else (phi(a, b), d)


RESULT = []
for _, _, (a, b, g, d), _, _ in CASES:
    RESULT.append(SIGN[cmp(phi(a, b), phi(g, d))])
    assert RESULT[-1] == SIGN[cmp(*left_over(a, b, g, d))]
assert RESULT == ["<", ">", "<"] and [cmp(e[0], e[2]) for _, _, e, _, _ in CASES] == [-1, 0, 1]

HI = 2.15
ALT = ("At the top a box asks for the comparison of two values of the Veblen functions, the first with index alpha and argument beta, the second with index gamma and argument delta. Three arrows lead down to three boxes. "
       "Left, alpha smaller than gamma: compare beta with the second value. Middle, equal indices: compare beta with delta. Right, alpha larger than gamma: compare the first value with delta. "
       "Below each box is an example. Left: index 1 at 5 is smaller than index 2 at 0, since 5 is smaller. Middle: index 1 at 5 is larger than index 1 at 2, since 5 is larger than 2. "
       "Right: index 1 at 1 is smaller than index 0 at epsilon one plus 1, since epsilon one is smaller than epsilon one plus 1.")


@figure("f13-pdic-compare", size=(FULL, HI), alt=ALT)
def compare(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    xs = [w * (2 * i + 1) / 6 for i in range(3)]
    y0, y1, bw, bh = h - 0.5, h - 3.1, 3.7, 0.8
    c.rounded_rect(xs[1] - 2.6, y0 - 0.42, xs[1] + 2.6, y0 + 0.42, 0.12, color="ink", width=0.7)
    c.text((xs[1], y0), r"compare $\varphi_{\alpha}(\beta)$ with $\varphi_{\gamma}(\delta)$", size="small")
    for i, (x, (cond, ask, _, big, small)) in enumerate(zip(xs, CASES)):
        c.arrow((xs[1] + (i - 1) * 1.7, y0 - 0.5), (x, y1 + bh / 2 + 0.08), color="accent", width=1.0)
        mid = (xs[1] + (i - 1) * 1.7 + x) / 2
        c.label((mid + (-0.3, 0.1, 0.3)[i], (y0 - 0.5 + y1 + bh / 2) / 2 + (0.15, 0, 0.15)[i]), cond, pos=("left", "right", "right")[i], size="small")
        c.rounded_rect(x - bw / 2, y1 - bh / 2, x + bw / 2, y1 + bh / 2, 0.12, color="accent", width=0.9)
        c.text((x, y1), rf"compare ${ask}$", size="small")
        c.label((x, y1 - 1.05), f"{big[0]} {RESULT[i]} {big[1]}", pos="center", size="small")
        c.text((x, y1 - 1.75), rf"since ${small[0]} {RESULT[i]} {small[1]}$", size="footnotesize", color="muted")
