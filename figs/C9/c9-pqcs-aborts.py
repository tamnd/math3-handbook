"""C9, Chapter 11, fig:pqcs-aborts. The law of the answer z = y + c s in one dimension, before and after the check
|z| <= gamma - beta, for two keys.

The numbers are those of ex:pqcs-aborts-one: the nonce y is uniform on {-8, ..., 8}, so gamma = 8, the challenge is
c = 1, the keys are s = 2 and s = -1, and beta = 2. Before the check the two laws are uniform on two shifted sets.
After it both are uniform on {-6, ..., 6}. The program computes the laws with exact fractions and asserts that the
two laws after the check are equal, and the acceptance probability 13/17.
"""

from fractions import Fraction

from mhb.figlib import figure, style, tint

GAMMA, BETA, C = 8, 2, 1
KEYS = (2, -1)
EDGE = GAMMA - BETA


def before(s):
    return {y + C * s: Fraction(1, 2 * GAMMA + 1) for y in range(-GAMMA, GAMMA + 1)}


def after(s):
    kept = {z: p for z, p in before(s).items() if abs(z) <= EDGE}
    total = sum(kept.values())
    return total, {z: p / total for z, p in kept.items()}


for s in KEYS:
    assert abs(C * s) <= BETA
    total, law = after(s)
    assert total == Fraction(13, 17)
    assert law == {z: Fraction(1, 13) for z in range(-EDGE, EDGE + 1)}
assert after(KEYS[0])[1] == after(KEYS[1])[1]
assert before(KEYS[0]) != before(KEYS[1])

ZMIN, ZMAX = -GAMMA - BETA + 1, GAMMA + BETA  # -9 .. 10 covers both keys
W = 0.24  # width of one value
H = 18.0  # height per unit of probability
PANEL = (ZMAX - ZMIN + 1) * W
GAP = 1.3
ROWH = 2.3

ALT = ("Four small bar charts in two rows and two columns. The rows are the keys s = 2 and s = -1, the columns are "
       "the law of the answer before and after the check. Before the check, the answer for s = 2 is uniform on -6 to "
       "10 and for s = -1 on -9 to 7, each value with probability 1/17; a shaded band marks the values from -6 to 6 "
       "that pass the check, and the bars outside it are light. After the check, both answers are uniform on -6 to 6, "
       "each value with probability 1/13, and the two charts are the same.")


def xz(panel, z):
    return panel * (PANEL + GAP) + (z - ZMIN) * W


@figure("c9-pqcs-aborts", size=(5.3, 2.8), aspect="auto", alt=ALT)
def aborts(c):
    c.view(-1.5, 2 * PANEL + GAP + 0.1, -0.5, 2 * ROWH - 0.05)
    c.text((xz(0, (ZMIN + ZMAX) / 2) + W / 2, 2 * ROWH - 0.25), "before the check", size="footnotesize")
    c.text((xz(1, (ZMIN + ZMAX) / 2) + W / 2, 2 * ROWH - 0.25), "after the check", size="footnotesize")
    for row, s in enumerate(KEYS):
        y0 = (1 - row) * ROWH
        c.label((-0.2, y0 + 0.6), f"s = {s}", pos="left", size="footnotesize")
        for panel, law in ((0, before(s)), (1, after(s)[1])):
            if panel == 0:
                a, b = xz(0, -EDGE), xz(0, EDGE) + W
                c.polygon([(a, y0), (b, y0), (b, y0 + 1.45), (a, y0 + 1.45)], fill=tint("accent", 0.9),
                          color=tint("accent", 0.9), width=style.CTRL / 2)
            for z, p in law.items():
                x = xz(panel, z)
                h = float(p) * H
                keep = abs(z) <= EDGE
                c.polygon([(x + 0.02, y0), (x + W - 0.02, y0), (x + W - 0.02, y0 + h), (x + 0.02, y0 + h)],
                          fill="accent" if keep else tint("accent", 0.65), color="accent", width=style.CTRL / 2)
            c.segment((xz(panel, ZMIN), y0), (xz(panel, ZMAX) + W, y0), width=style.CTRL)
            for z in (ZMIN, -EDGE, 0, EDGE, ZMAX):
                x = xz(panel, z) + W / 2
                c.segment((x, y0), (x, y0 - 0.08), width=style.CTRL)
                c.label((x, y0 - 0.08), str(z), pos="below", size="scriptsize", gap=1.0)
            top = max(law.values())
            c.label((xz(panel, 0) + W / 2, y0 + float(top) * H), str(top), pos="above", size="scriptsize", gap=1.0)
