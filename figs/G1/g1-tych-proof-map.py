"""G1, Chapter 9, fig:tych-proof-map. The steps of the proof of Tychonoff's theorem.

Six boxes in two rows, read from left to right and then the second row from left to right: an ultrafilter U on X,
its images p_i(U) are ultrafilters, each image converges since X_i is compact, a limit x_i is chosen in each factor,
U converges to x = (x_i), and X is compact. The two boxes that use the axiom of choice are in the accent colour, with
the principle written under them: the choice of the limits (a choice function) and the test for compactness (the
ultrafilter lemma). The program checks that there are six steps and that exactly two of them are marked.
"""

from mhb.figlib import FULL, figure

STEPS = [
    (r"\mathcal{U} \text{ on } X", None),
    (r"p_i(\mathcal{U}) \text{ ultrafilters}", None),
    (r"p_i(\mathcal{U}) \text{ converge}", None),
    (r"\text{choose a limit } x_i", "choice of the limits"),
    (r"\mathcal{U} \to x = (x_i)", None),
    (r"X \text{ compact}", "ultrafilter lemma"),
]
assert len(STEPS) == 6
assert sum(1 for _, why in STEPS if why) == 2
ALT = ("Six rounded boxes in two rows of three, joined by arrows. First row: U on X, then p i of U ultrafilters, then "
       "p i of U converge. An arrow leads to the second row: choose a limit x i, then U tends to x, then X compact. "
       "The boxes choose a limit and X compact are coloured, with the notes choice of the limits and ultrafilter "
       "lemma under them.")
W, H = 2.3, 0.6


def place(k):
    row, col = divmod(k, 3)
    return (col * 3.0, 1.6 - 1.6 * row)


@figure("g1-tych-proof-map", size=(FULL * 0.95, 1.9), alt=ALT)
def proof_map(c):
    c.view(-1.3, 7.4, -0.75, 2.0)
    for k, (tex, why) in enumerate(STEPS):
        x, y = place(k)
        col = "accent" if why else "ink"
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, r=0.15, color=col, width=1.1 if why else 0.7)
        c.label((x, y), tex, pos="center", size="footnotesize", color=col)
        if why:
            c.text((x, y - H / 2), why, pos="below", size="scriptsize")
    for k in (0, 1, 3, 4):
        (x, y), (x2, _) = place(k), place(k + 1)
        c.arrow((x + W / 2 + 0.05, y), (x2 - W / 2 - 0.05, y), color="muted")
    (x, y), (x2, y2) = place(2), place(3)
    c.path([(x, y - H / 2), (x, y - 0.8), (x2, y - 0.8), (x2, y2 + H / 2)], color="muted", width=0.6, arrow="->")
