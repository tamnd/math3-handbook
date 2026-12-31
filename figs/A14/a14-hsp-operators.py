"""A14, Chapter 7, fig:hsp-operators. The rules of prop:hsp-operator-rules as arrows: the chain K, P(K), SP(K),
HSP(K) = V(K), and the three rules SH <= HS, PS <= SP, PH <= HP. Checked: each word of length at most 6 in H, S and
P rewrites, by the three rules and OO = O, to a word whose letters keep the order H, S, P, so it lies below HSP."""

from itertools import product

from mhb.figlib import figure

RULES = [("SH", "HS"), ("PS", "SP"), ("PH", "HP"), ("HH", "H"), ("SS", "S"), ("PP", "P")]


def normal(w):
    while True:
        for a, b in RULES:
            if a in w:
                w = w.replace(a, b, 1)
                break
        else:
            return w


def below_hsp(w):
    it = iter("HSP")
    return all(ch in it for ch in w)        # w is a subsequence of HSP


for n in range(1, 7):
    for w in product("HSP", repeat=n):
        assert below_hsp(normal("".join(w))), w

ALT = ("Two rows of arrows. Top row: K, an arrow to P of K, an arrow to S P of K, an arrow to H S P of K, which equals "
       "V of K. Bottom row: three separate arrows, from S H of K to H S of K, from P S of K to S P of K, and from P H "
       "of K to H P of K. Each arrow is an inclusion.")


@figure("a14-hsp-operators", size=(5.3, 1.3), alt=ALT)
def operators(c):
    top = [r"\mathcal{K}", r"\mathsf{P}(\mathcal{K})", r"\mathsf{SP}(\mathcal{K})",
           r"\mathsf{HSP}(\mathcal{K}) = \mathsf{V}(\mathcal{K})"]
    xs = [0.0, 1.3, 2.7, 4.4]
    for x, t in zip(xs, top):
        c.label((x, 1.0), t, pos="center")
    for (x0, x1), (w0, w1) in zip(zip(xs, xs[1:]), [(0.15, 0.42), (0.42, 0.45), (0.45, 0.85)]):
        c.arrow((x0 + w0, 1.0), (x1 - w1, 1.0))
    rules = [(r"\mathsf{SH}(\mathcal{K})", r"\mathsf{HS}(\mathcal{K})"),
             (r"\mathsf{PS}(\mathcal{K})", r"\mathsf{SP}(\mathcal{K})"),
             (r"\mathsf{PH}(\mathcal{K})", r"\mathsf{HP}(\mathcal{K})")]
    for k, (a, b) in enumerate(rules):
        x = 2.0 * k
        c.label((x, 0.0), a, pos="center", color="accent")
        c.label((x + 0.85, 0.0), b, pos="center", color="accent")
        c.arrow((x + 0.27, 0.0), (x + 0.58, 0.0), color="accent")
