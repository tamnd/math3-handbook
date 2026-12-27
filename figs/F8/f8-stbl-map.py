"""F8, Chapter 12, fig:stbl-map. The map of the complete theories by two properties, with examples.

A table with two columns (independence property: no, yes) and two rows (strict order property: no, yes). The dictionary
PLACE has the properties of each example as the text gives them.
"""

from mhb.figlib import FULL, figure, tint

# name: (independence property, strict order property, omega-stable)
PLACE = {
    r"infinite sets": (0, 0, 1),
    r"vector spaces": (0, 0, 1),
    r"$\mathrm{ACF}_p$": (0, 0, 1),
    r"$(\mathbb{Z}, +)$": (0, 0, 0),
    r"separably closed fields": (0, 0, 0),
    r"random graph": (1, 0, 0),
    r"pseudofinite fields": (1, 0, 0),
    r"$(\mathbb{Q}, <)$": (0, 1, 0),
    r"$(\mathbb{R}, +, \cdot, <)$": (0, 1, 0),
    r"$(\mathbb{N}, +, \cdot)$": (1, 1, 0),
    r"field $\mathbb{Q}$": (1, 1, 0),
}
assert all(not (w and (i or s)) for i, s, w in PLACE.values())

ALT = ("A table with two columns and two rows. Upper left the stable theories, with the omega-stable ones in an inner "
       "box: infinite sets, vector spaces, algebraically closed fields. Outside the box the integers with addition and "
       "separably closed fields. Upper right the random graph and pseudofinite fields. Lower left the dense order and "
       "the ordered field of the real numbers. Lower right arithmetic and the field of the rational numbers.")

W, H = 6.2, (2.75, 1.45)


@figure("f8-stbl-map", size=(FULL * 0.95, 2.35), alt=ALT)
def the_map(c):
    ytop = {0: H[1] + H[0], 1: H[1]}
    for i in (0, 1):
        for s in (0, 1):
            x0, y1 = i * W, ytop[s]
            fill = tint("accent", 0.85) if (i, s) == (0, 0) else tint("ink", 0.97)
            c.polygon([(x0, y1 - H[s]), (x0 + W, y1 - H[s]), (x0 + W, y1), (x0, y1)], fill=fill, color="ink", width=0.7)
    c.text((W / 2, ytop[0] + 0.3), "no independence property", size="footnotesize")
    c.text((1.5 * W, ytop[0] + 0.3), "independence property", size="footnotesize")
    c.text((-0.2, H[1] + H[0] / 2 + 0.18), "no strict", size="footnotesize", pos="left")
    c.text((-0.2, H[1] + H[0] / 2 - 0.18), "order property", size="footnotesize", pos="left")
    c.text((-0.2, H[1] / 2 + 0.18), "strict", size="footnotesize", pos="left")
    c.text((-0.2, H[1] / 2 - 0.18), "order property", size="footnotesize", pos="left")
    top = ytop[0]
    c.text((0.25, top - 0.32), "stable", size="footnotesize", pos="right", color="accent")
    c.polygon([(0.3, top - 2.5), (2.75, top - 2.5), (2.75, top - 0.62), (0.3, top - 0.62)], fill=tint("accent", 0.65),
              color="accent", width=0.6)
    c.text((1.52, top - 0.86), "ω-stable", size="footnotesize", color="accent")
    slots = {(0, 0, 1): (1.52, top - 1.28, 0.42), (0, 0, 0): (4.5, top - 1.28, 0.5), (1, 0, 0): (1.5 * W, top - 1.1, 0.5),
             (0, 1, 0): (W / 2, H[1] - 0.48, 0.5), (1, 1, 0): (1.5 * W, H[1] - 0.48, 0.5)}
    count = dict.fromkeys(slots, 0)
    for name, key in PLACE.items():
        x, y, step = slots[key]
        c.text((x, y - step * count[key]), name, size="footnotesize")
        count[key] += 1
