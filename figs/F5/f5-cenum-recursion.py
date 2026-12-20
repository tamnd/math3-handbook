"""F5, Chapter 8, fig:cenum-recursion. The three programs of the proof of thm:cenum-recursion.

P_d(x) runs P_x on x and then the program that it outputs; P_v outputs f(d(x)); and e = d(v) runs P_v on v and then
P_f(e). The figure has no numbers. The program checks the proof in a small model in which programs are Python
functions and d is the building of a closure, as FixedPoint of examples/F5/ce does: for the transformer of the
factorial, the fixed point e has e(5) = f(e)(5) = 120.
"""

from f5kit import box

from mhb.figlib import FULL, figure


def d(x):
    return lambda y: x(x)(y)


def fixed_point(f):
    v = lambda x: f(d(x))  # noqa: E731
    return d(v)


def fact(p):
    return lambda n: 1 if n == 0 else n * p(n - 1)


E = fixed_point(fact)
assert E(5) == fact(E)(5) == 120

ALT = ("Three rows of boxes. Row 1, P_d(x) on y: a box run P_x on x, an arrow marked z, a box run P_z on y. Row 2, "
       "P_v on x: a box output f(d(x)). Row 3, the fixed point e = d(v) on y: a box run P_v on v, an arrow marked "
       "f(e), a box run P_f(e) on y. A note: so phi_e = phi_f(e).")


def row(c, y, name, boxes, arrows):
    c.label((0.0, y), name, pos="right", size="scriptsize")
    for (x0, x1, text, acc) in boxes:
        box(c, x0, y - 0.25, x1, y + 0.25, text, accent=acc, size="scriptsize", math=True)
    for (x0, x1, lab) in arrows:
        c.arrow((x0, y), (x1, y), width=0.5)
        if lab:
            c.label(((x0 + x1) / 2, y), lab, pos="above", size="scriptsize")


@figure("f5-cenum-recursion", size=(FULL, 1.7), alt=ALT)
def recursion(c):
    c.view(-0.1, 11.2, -2.6, 0.4)
    row(c, 0.0, r"P_{d(x)} \text{ on } y", [(2.6, 4.7, r"\text{run } P_x \text{ on } x", False),
                                            (5.6, 7.7, r"\text{run } P_z \text{ on } y", False)],
        [(2.2, 2.6, ""), (4.7, 5.6, "z")])
    row(c, -1.1, r"P_v \text{ on } x", [(2.6, 4.7, r"\text{output } f(d(x))", False)], [(2.2, 2.6, "")])
    row(c, -2.2, r"e = d(v) \text{ on } y", [(2.6, 4.7, r"\text{run } P_v \text{ on } v", True),
                                            (5.6, 7.7, r"\text{run } P_{f(e)} \text{ on } y", True)],
        [(2.2, 2.6, ""), (4.7, 5.6, "f(e)")])
    c.label((8.0, -2.2), r"\text{so } \varphi_e = \varphi_{f(e)}", pos="right", size="scriptsize", color="accent")
