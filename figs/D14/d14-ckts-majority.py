"""D14, Chapter 6, fig:ckts-majority. A circuit with four gates for the majority of three bits.

The gates are data. The program checks all eight inputs.
"""

from itertools import product

from mhb.figlib import WIDE, figure, tint

TYPE = {"+": lambda u, v: u ^ v, "&": lambda u, v: u & v}
SIGN = {"+": r"\oplus", "&": r"\wedge"}
AT = {"a": (0.0, 2.0), "b": (0.0, 1.0), "c": (0.0, 0.0)}
GATES = [("d", "+", "a", "b", (1.6, 1.6)), ("e", "+", "b", "c", (1.6, 0.4)), ("f", "&", "d", "e", (3.2, 1.0)),
         ("m", "+", "f", "b", (4.8, 0.4))]
for bits in product((0, 1), repeat=3):
    value = dict(zip("abc", bits))
    for name, kind, u, v, _ in GATES:
        value[name] = TYPE[kind](value[u], value[v])
    assert value["m"] == (sum(bits) >= 2)

ALT = ("A circuit drawn from left to right. At the left are the inputs a, b, c, one below the other. Arrows lead from "
       "a and b to a gate with a plus in a circle, named d, and from b and c to a second such gate, named e. Arrows "
       "from d and e lead to a colored gate with the sign for and. An arrow from this gate, and a long bent line "
       "from b that crosses the arrow from c and runs below the other gates, lead to a last gate with a plus in a "
       "circle. An arrow from it leads to the text maj(a, b, c).")


@figure("d14-ckts-majority", size=(WIDE, 2.3), alt=ALT)
def majority(c):
    r = 0.25
    at = AT | {g[0]: g[4] for g in GATES}

    def wire(p, q, start=r):
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        e = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        c.arrow((p[0] + start * e[0], p[1] + start * e[1]), (q[0] - r * e[0], q[1] - r * e[1]), width=0.8)

    for name, _, u, v, p in GATES:
        for w in (u, v):
            if (w, name) != ("b", "m"):
                wire(at[w], p, 0.18 if w in AT else r)
    low = -0.55
    c.segment((0.13, 0.87), (0.55, low), width=0.8)
    c.segment((0.55, low), (at["m"][0], low), width=0.8)
    wire((at["m"][0], low), at["m"], 0.0)
    for n, p in AT.items():
        c.label(p, n, pos="center")
    for name, kind, _, _, (x, y) in GATES:
        c.rounded_rect(x - r, y - r, x + r, y + r, 0.08, fill=tint("accent", 0.7) if kind == "&" else "white")
        c.label((x, y), SIGN[kind], pos="center")
    c.label((1.6, 1.6 + r), "d", pos="above", size="footnotesize")
    c.label((1.6, 0.4 - r), "e", pos="below", size="footnotesize")
    c.arrow((4.8 + r, 0.4), (5.6, 0.4), width=0.8)
    c.label((5.6, 0.4), r"\operatorname{maj}(a, b, c)", pos="right")
    c.view(-0.4, 7.2, -0.75, 2.3)
