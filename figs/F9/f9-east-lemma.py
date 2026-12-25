"""F9, Chapter 8, fig:east-lemma. The two ways from M to the extension by a product, and what each factor keeps."""

from mhb.figlib import FULL, figure

MODELS = {"M": (0, 0), "M[H]": (4.2, 1.35), "M[G]": (4.2, -1.35), "M[G][H]": (8.4, 0)}
STEPS = [("M", "M[H]", r"\mathbb{Q}", "above"), ("M[H]", "M[G][H]", r"\mathbb{P}", "above"),
         ("M", "M[G]", r"\mathbb{P}", "below"), ("M[G]", "M[G][H]", r"\mathbb{Q}", "below")]
# What is true of the poset of the step in the model where the step begins.
FACTS = [(1.35, 1.2, r"$\lambda^+$-closed", "left"), (7.05, 1.2, r"still $\lambda^+$-cc", "right"),
         (1.35, -1.2, r"$\lambda^+$-cc", "left"), (7.05, -1.05, "perhaps not closed,", "right"),
         (7.05, -1.42, r"no new function on $\lambda$", "right")]
W, H = {"M": 0.36, "M[H]": 0.62, "M[G]": 0.62, "M[G][H]": 0.9}, 0.3
assert len(FACTS) == len(STEPS) + 1 and all(MODELS[a][0] < MODELS[b][0] for a, b, _, _ in STEPS)

ALT = ("Four boxes in the form of a rhombus, M on the left, M[H] at the top, M[G] at the bottom and M[G][H] on the right. "
       "Four arrows go from left to right. From M to M[H] the poset is Q, with the words lambda-plus-closed. From M[H] to "
       "M[G][H] it is P, with the words still lambda-plus-cc. From M to M[G] it is P, with the words lambda-plus-cc. "
       "From M[G] to M[G][H] it is Q, with the words perhaps not closed, no new function on lambda.")


def leave(a, b):                                    # where the segment from the centre of a to that of b leaves a
    (x, y), (u, v) = MODELS[a], MODELS[b]
    t = min(W[a] / abs(u - x), H / abs(v - y))
    return x + t * (u - x), y + t * (v - y)


@figure("f9-east-lemma", size=(FULL * 0.9, 1.75), alt=ALT)
def lemma(c):
    for name, (x, y) in MODELS.items():
        c.polygon([(x - W[name], y - H), (x + W[name], y - H), (x + W[name], y + H), (x - W[name], y + H)], width=0.8)
        c.label((x, y), name, pos="center", size="footnotesize")
    for a, b, poset, side in STEPS:
        p, q = leave(a, b), leave(b, a)
        c.arrow(p, q, color="accent" if poset == r"\mathbb{Q}" else "ink", width=1.0)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), poset, pos="below" if side == "above" else "above",
                size="footnotesize", gap=5, color="accent" if poset == r"\mathbb{Q}" else "ink")
    for x, y, words, side in FACTS:
        c.text((x, y), words, pos=side, size="footnotesize", gap=2)
