"""F9, Chapter 12, fig:fpax-cohen-map. The lemmas of Cohen's theorem with Boolean values, and their sections."""

from mhb.figlib import FULL, figure, tint

NODES = {
    "delta": ("Δ-system lemma", "6.2", (0, 5.2)),
    "ccc": ("Fn has the ccc", "6.2", (0, 3.9)),
    "alg": ("the algebra has the ccc", "12.6", (0, 2.6)),
    "card": ("cardinals keep the value 1", "12.6", (0, 1.3)),
    "reals": ("many different reals", "6.1, 12.6", (5.2, 2.6)),
    "axioms": ("the axioms have the value 1", "12.5", (5.2, 5.2)),
    "sound": ("soundness", "12.5", (5.2, 3.9)),
    "ch": ("CH has the value 0", "12.6", (2.6, 0)),
    "end": ("ZFC does not prove CH", "12.6", (7.8, 0)),
}
EDGES = [("delta", "ccc"), ("ccc", "alg"), ("alg", "card"), ("card", "ch"), ("reals", "ch"), ("sound", "end"),
         ("axioms", "sound"), ("ch", "end")]
LEVEL = {}


def level(n):
    """The longest path that ends in n. It ends only if the graph has no cycle."""
    if n not in LEVEL:
        LEVEL[n] = max((level(a) + 1 for a, b in EDGES if b == n), default=0)
    return LEVEL[n]


assert max(NODES, key=level) == "end" and level("end") == 5

ALT = ("A graph of nine boxes with section numbers. On the left a column of arrows goes down: Δ-system lemma, 6.2, then "
       "Fn has the ccc, 6.2, then the algebra has the ccc, 12.6, then cardinals keep the value 1, 12.6, and then CH has "
       "the value 0, 12.6. The box many different reals, 6.1 and 12.6, also has an arrow to CH has the value 0. On the "
       "right the axioms have the value 1, 12.5, has an arrow to soundness, 12.5. Soundness and CH has the value 0 have "
       "arrows to the last box, ZFC does not prove CH, 12.6.")


@figure("f9-fpax-cohen-map", size=(FULL * 0.95, 3.0), alt=ALT)
def cohen(c):
    w, h = 2.05, 0.4

    def rim(p, q):
        """The point where the segment from p to q leaves the box around p."""
        dx, dy = q[0] - p[0], q[1] - p[1]
        t = min(w / abs(dx) if dx else 9, h / abs(dy) if dy else 9)
        return p[0] + t * dx, p[1] + t * dy

    for a, b in EDGES:
        p, q = NODES[a][2], NODES[b][2]
        if (a, b) == ("sound", "end"):
            c.polyline([(p[0] + w, p[1]), (q[0] + 0.6, p[1])], color="ink", width=0.9)
            c.arrow((q[0] + 0.6, p[1]), (q[0] + 0.6, q[1] + h), color="ink", width=0.9)
            continue
        c.arrow(rim(p, q), rim(q, p), color="ink", width=0.9)
    for name, (words, section, (x, y)) in NODES.items():
        c.polygon([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], color="ink", width=0.9,
                  fill=tint("accent", 0.86) if name in ("ccc", "ch", "end") else "white")
        c.text((x, y + 0.14), words, size="scriptsize")
        c.text((x, y - 0.2), section, size="tiny", color="accent")
