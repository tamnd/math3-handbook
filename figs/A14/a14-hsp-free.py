"""A14, Chapter 7, fig:hsp-free. The universal property of thm:hsp-free-universal: f: X -> A extends to k on T(X),
and k = g nu with nu: T(X) -> F_K(X). Checked for K = {Z/2} in the language (+) and X = {x, y}: the terms of depth
at most 2 fall into 4 classes of theta_K(X), and for A = Z/2 x Z/2, f(x) = (1, 0), f(y) = (0, 1), terms in one class
have one value under k, so k factors through nu."""

from itertools import product

from mhb.figlib import figure

X = ["x", "y"]
TERMS = list(X)
for _ in range(2):
    TERMS = TERMS + [("+", s, t) for s in TERMS for t in TERMS]


def ev(t, env, add):
    if isinstance(t, str):
        return env[t]
    return add(ev(t[1], env, add), ev(t[2], env, add))


def op_k(t):
    """The term operation of t on Z/2, as its table over the 4 assignments."""
    return tuple(ev(t, dict(zip(X, v)), lambda a, b: (a + b) % 2) for v in product(range(2), repeat=2))


def add_a(a, b):
    return ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)


CLASSES = {}
for t in TERMS:
    CLASSES.setdefault(op_k(t), []).append(t)
assert len(CLASSES) == 4
f = {"x": (1, 0), "y": (0, 1)}
for ts in CLASSES.values():
    assert len({ev(t, f, add_a) for t in ts}) == 1

ALT = ("A diagram of maps. Across the top: X, an arrow to the term algebra T(X), and an arrow nu to the free algebra "
       "F_K(X). Below T(X) is an algebra A. An arrow f goes from X down to A, an arrow k goes from T(X) down to A, and "
       "a dashed arrow g goes from F_K(X) down to A.")


@figure("a14-hsp-free", size=(3.3, 1.6), alt=ALT)
def free(c):
    c.label((0, 1.2), "X", pos="center")
    c.label((1.4, 1.2), "T(X)", pos="center")
    c.label((3.0, 1.2), r"F_{\mathcal{K}}(X)", pos="center")
    c.label((1.4, 0), "A", pos="center")
    c.arrow((0.2, 1.2), (1.05, 1.2))
    c.arrow((1.75, 1.2), (2.55, 1.2), label=r"\nu", pos="above", at=0.5)
    c.arrow((0.15, 1.05), (1.25, 0.12), label="f", pos="below left", at=0.5)
    c.arrow((1.4, 0.98), (1.4, 0.2), label="k", pos="right", at=0.5)
    c.arrow((2.85, 1.0), (1.6, 0.12), color="accent", dash="dashed", label="g", pos="below right", at=0.5)
