"""F9, Chapter 8, fig:east-calculator. The decisions for the power aleph_alpha^aleph_beta, and one computation."""

from mhb.figlib import FULL, figure, tint

OMEGA = 1000                                        # stands for omega; omega + n is OMEGA + n


def cof(a):                                         # the index of cf(aleph_a), for a <= omega + n
    return 0 if a == OMEGA else a


def path(a, b, plan):
    """The boxes that the computation of aleph_a^aleph_b visits, and the index of the answer. Here b is a natural
    number, and the values of the plan are natural numbers."""
    p = max([b + 1] + [v for k, v in plan.items() if k <= b])
    boxes = ["regular", "table", "compare"]
    if a <= p:
        return boxes + ["pi"], p
    if b < cof(a):
        return boxes + ["cofinality", "alpha"], a
    return boxes + ["cofinality", "next"], a + 1


PATH, ANSWER = path(OMEGA, 1, {0: 3, 1: 5})
assert PATH == ["regular", "table", "compare", "cofinality", "next"] and ANSWER == OMEGA + 1

# name: (x, y, half width, words, is it a question)
R = 1.12
NODES = {
    "regular": (1.2, 0, 1.15, r"$\aleph_\beta$ regular?", True),
    "singular": (5.9, 0, 1.45, r"$\operatorname{cf}(\aleph_\sigma) > \aleph_\beta$?", True),
    "table": (1.2, -R, 1.15, r"$\pi$ from the table", False),
    "same": (4.6, -R, 0.8, r"$\pi = \sigma$", False),
    "up": (7.2, -R, 0.95, r"$\pi = \sigma + 1$", False),
    "compare": (3.4, -2 * R, 0.95, r"$\alpha \le \pi$?", True),
    "pi": (1.2, -3 * R, 0.95, r"answer $\pi$", False),
    "cofinality": (5.2, -3 * R, 1.45, r"$\aleph_\beta < \operatorname{cf}(\aleph_\alpha)$?", True),
    "alpha": (3.4, -4 * R, 0.95, r"answer $\alpha$", False),
    "next": (7.0, -4 * R, 1.25, r"answer $\alpha + 1$", False),
}
ARROWS = [("regular", "table", "yes", "left"), ("regular", "singular", "no", "above"), ("singular", "same", "yes", "left"),
          ("singular", "up", "no", "right"), ("table", "compare", None, None), ("same", "compare", None, None),
          ("up", "compare", None, None), ("compare", "pi", "yes", "above left"), ("compare", "cofinality", "no", "above right"),
          ("cofinality", "alpha", "yes", "above left"), ("cofinality", "next", "no", "above right")]
NOTES = {"regular": (r"\beta = 1", "above"), "table": (r"\pi = 5", "below"), "compare": (r"\omega > 5", "left"),
         "cofinality": (r"\aleph_1 \ge \aleph_0", "right"), "next": (r"\omega + 1", "below")}
assert set(NOTES) == set(PATH)
H = 0.27

ALT = ("A tree of decisions with four questions. First: is aleph_beta regular? If yes, pi comes from the table. If no, the "
       "question is whether the cofinality of aleph_sigma is greater than aleph_beta. Yes gives pi = sigma, no gives "
       "pi = sigma + 1. All three ways lead to the question whether alpha is at most pi. Yes gives the answer pi. No leads "
       "to the question whether aleph_beta is less than the cofinality of aleph_alpha. Yes gives the answer alpha, no "
       "gives alpha + 1. A marked path has the notes beta = 1, pi = 5, omega greater than 5, aleph_1 at least aleph_0, and "
       "it ends at omega + 1.")


def leave(a, b):                                    # where the segment from the centre of a to that of b leaves a
    (x, y, w, *_), (u, v, *_) = NODES[a], NODES[b]
    dx, dy = u - x, v - y
    t = min(w / abs(dx) if dx else 9, H / abs(dy) if dy else 9)
    return x + t * dx, y + t * dy


@figure("f9-east-calculator", size=(FULL * 0.95, 3.2), alt=ALT)
def calculator(c):
    marked = set(zip(PATH, PATH[1:]))
    for a, b, word, side in ARROWS:
        p, q = leave(a, b), leave(b, a)
        on = (a, b) in marked
        c.arrow(p, q, color="accent" if on else "muted", width=1.4 if on else 0.8)
        if word:
            c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), word, pos=side, size="scriptsize", gap=3)
    for name, (x, y, w, words, question) in NODES.items():
        on = name in PATH
        c.rounded_rect(x - w, y - H, x + w, y + H, H if question else 0.03, color="accent" if on else "ink",
                       width=1.1 if on else 0.7, fill=tint("accent", 0.85) if on else None)
        c.text((x, y), words, size="footnotesize")
    for name, (note, side) in NOTES.items():
        x, y, w, *_ = NODES[name]
        p = {"above": (x, y + H), "below": (x, y - H), "left": (x - w, y), "right": (x + w, y)}[side]
        c.label(p, note, pos=side, size="footnotesize", gap=4, color="accent")
