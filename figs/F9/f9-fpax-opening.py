"""F9, Chapter 12, fig:fpax-opening. Three layers: type theory, models, proofs in ZFC."""

from mhb.figlib import FULL, figure, tint

LAYERS = [
    ("type theory", "types, terms, a checker", 0.0),
    ("models", "trees with an equality, trees with Boolean values", 1.75),
    ("proofs in ZFC", "formulas, axioms and derivations as data", 3.5),
]
W, H = 5.0, 1.0
assert all(b[2] - a[2] > H for a, b in zip(LAYERS, LAYERS[1:]))

ALT = ("Three wide boxes, one above the other. The lowest box has the words type theory, and below them types, terms, "
       "a checker. The middle box has the words models, and below them trees with an equality, trees with Boolean "
       "values. The top box has the words proofs in ZFC, and below them formulas, axioms and derivations as data. An "
       "arrow goes from the lowest box to the middle box with the words is built in. An arrow goes from the top box "
       "down to the middle box with the word soundness. On the right a long arrow goes from the lowest box to the top "
       "box, also with the words is built in.")


@figure("f9-fpax-opening", size=(FULL * 0.85, 2.6), alt=ALT)
def layers(c):
    for name, words, y in LAYERS:
        c.polygon([(-W, y), (W, y), (W, y + H), (-W, y + H)], color="ink", width=1.0,
                  fill=tint("accent", 0.86) if name == "models" else "white")
        c.text((0, y + 0.68), name, size="footnotesize")
        c.text((0, y + 0.3), words, size="scriptsize")
    low, mid, top = (y for _, _, y in LAYERS)
    c.arrow((-2.6, low + H), (-2.6, mid), color="ink", width=1.0)
    c.text((-2.6, (low + H + mid) / 2), "is built in", pos="right", size="scriptsize", gap=5)
    c.arrow((-2.6, top), (-2.6, mid + H), color="accent", width=1.3)
    c.text((-2.6, (mid + H + top) / 2), "soundness", pos="right", size="scriptsize", gap=5, color="accent")
    c.polyline([(W, low + H / 2), (W + 0.7, low + H / 2), (W + 0.7, top + H / 2)], color="ink", width=1.0)
    c.arrow((W + 0.7, top + H / 2), (W, top + H / 2), color="ink", width=1.0)
    c.text((W + 0.7, mid + H / 2), "is built in", pos="right", size="scriptsize", gap=4)
