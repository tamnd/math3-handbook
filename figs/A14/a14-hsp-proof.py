"""A14, Chapter 7, fig:hsp-proof. The maps in the proof of thm:hsp-birkhoff (1): nu: T(Y) -> F_K(Y), which lies in
a product of members of K, and k = g nu onto A. Checked for K = {Z/2} in the language (+), A = Z/2 and Y = {y0, y1}
with f(y_a) = a: the terms of depth at most 2 have 4 images in the product of the 4 copies of Z/2 indexed by the maps
Y -> Z/2, k is onto A, and terms with one image have one value under k."""

from itertools import product

from mhb.figlib import figure

Y = ["y0", "y1"]
TERMS = list(Y)
for _ in range(2):
    TERMS = TERMS + [("+", s, t) for s in TERMS for t in TERMS]
MAPS = [dict(zip(Y, v)) for v in product(range(2), repeat=2)]


def ev(t, env):
    if isinstance(t, str):
        return env[t]
    return (ev(t[1], env) + ev(t[2], env)) % 2


f = {"y0": 0, "y1": 1}
IMAGE = {}
for t in TERMS:
    IMAGE.setdefault(tuple(ev(t, h) for h in MAPS), set()).add(ev(t, f))
assert len(IMAGE) == 4                                    # F_K(Y) has 4 elements in the product
assert all(len(v) == 1 for v in IMAGE.values())           # k factors through nu
assert set().union(*IMAGE.values()) == {0, 1}             # k is onto A

ALT = ("A diagram of maps. Across the top: the term algebra T(Y), an arrow nu to the free algebra F_K(Y), and the "
       "free algebra is a subset of a product of algebras A_p of K, marked as a member of P(K). Below F_K(Y) is the algebra A. An "
       "arrow k goes from T(Y) down to A, and an arrow g, marked onto, goes from F_K(Y) down to A.")


@figure("a14-hsp-proof", size=(4.4, 1.6), alt=ALT)
def proof(c):
    c.label((0, 1.2), "T(Y)", pos="center")
    c.label((1.7, 1.2), r"F_{\mathcal{K}}(Y)", pos="center")
    c.label((2.55, 1.2), r"\subseteq", pos="center")
    c.label((3.4, 1.2), r"\prod_{p} A_p", pos="center")
    c.label((3.4, 0.75), r"\in \mathsf{P}(\mathcal{K})", pos="center", size="scriptsize", color="accent")
    c.label((1.7, 0), "A", pos="center")
    c.arrow((0.35, 1.2), (1.2, 1.2), label=r"\nu", pos="above", at=0.5)
    c.arrow((0.2, 1.02), (1.5, 0.1), label="k", pos="below left", at=0.5)
    c.arrow((1.7, 0.98), (1.7, 0.2), color="accent", label="g", pos="right", at=0.6)
    c.text((1.78, 0.3), "onto", pos="right", size="scriptsize", color="accent")
