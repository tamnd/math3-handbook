"""F9, Chapter 5, fig:fnam-evaluation. The name rho evaluated for the filters G_a and G_b."""

from mhb.figlib import FULL, figure, tint

EMPTY = frozenset()
SIGMA = frozenset({(EMPTY, "a")})
NU = frozenset({(EMPTY, "1")})
RHO = frozenset({(SIGMA, "1"), (EMPTY, "a"), (NU, "b")})
NUMBER = {frozenset(): "0", frozenset({frozenset()}): "1", frozenset({frozenset(), frozenset({frozenset()})}): "2"}
PLACE = {"rho": (0, 2.6), "sigma": (-1.7, 1.3), "nu": (1.7, 1.3), "e": (0, 0), "es": (-1.7, 0), "en": (1.7, 0)}
NAME = {"rho": RHO, "sigma": SIGMA, "nu": NU, "e": EMPTY, "es": EMPTY, "en": EMPTY}
TEX = {"rho": r"\rho", "sigma": r"\sigma", "nu": r"\nu"}
EDGES = [("rho", "sigma", "1"), ("rho", "e", "a"), ("rho", "nu", "b"), ("sigma", "es", "a"), ("nu", "en", "1")]
assert all((NAME[y], p) in NAME[x] for x, y, p in EDGES)


def value(name, g):
    return frozenset(value(n, g) for n, p in name if p in g)


def number(node, g):
    return NUMBER[value(NAME[node], g)]


GA, GB = {"1", "a"}, {"1", "b"}
assert [number(n, GA) for n in ("rho", "sigma", "nu")] == ["2", "1", "1"]
assert [number(n, GB) for n in ("rho", "sigma", "nu")] == ["2", "0", "1"]

ALT = ("Two copies of the tree of the name rho, with a value at each node. Left, for the filter G_a: the edge b from rho "
       "to nu is cut. The value of sigma is 1, the empty name on the edge a has the value 0, and rho has the value 2. "
       "Right, for the filter G_b: the two edges with a are cut. The value of sigma is 0, the value of nu is 1, and rho "
       "has the value 2.")


@figure("f9-fnam-evaluation", size=(FULL * 0.95, 2.1), panels=2, alt=ALT)
def evaluation(a, b):
    for c, g, name in ((a, GA, "G_a"), (b, GB, "G_b")):
        for x, y, p in EDGES:
            (x0, y0), (x1, y1) = PLACE[x], PLACE[y]
            on = p in g
            c.segment((x0, y0), (x1, y1), color="accent" if on else "light", width=1.1 if on else 0.8,
                      dash="solid" if on else "dashed")
            t = 0.35 if y == "e" else 0.5
            m = (x0 + t * (x1 - x0), y0 + t * (y1 - y0))
            side = {"sigma": "above left", "nu": "above right", "es": "left"}.get(y, "right")
            c.label(m, r"\mathbb{1}" if p == "1" else p, pos=side, size="footnotesize",
                    color="accent" if on else "muted", gap=4)
        for n, (x, y) in PLACE.items():
            c.circle((x, y), 0.25, color="ink", width=0.8, fill=tint("accent", 0.85))
            c.label((x, y), number(n, g), pos="center", size="footnotesize")
            if n in TEX:
                c.label((x, y), TEX[n], pos="left" if n == "sigma" else "right", size="footnotesize", color="muted", gap=11)
        c.caption = f"the filter ${name}$"
