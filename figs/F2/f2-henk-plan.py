"""F2, Chapter 7, fig:henk-plan. The four steps of the proof of the completeness theorem: add witnesses, extend to a
maximal consistent Henkin theory, build the term model, prove the truth lemma.
"""

from mhb.figlib import FULL, figure

NODES = [
    (r"T", r"\text{in } \mathcal{L}"),
    (r"T \cup W", r"\text{in } \mathcal{L}^{+}"),
    (r"T^{*}", r"\text{maximal, Henkin}"),
    (r"\mathfrak{A} = \mathfrak{A}_{T^{*}}", r"\text{term model}"),
    (r"\mathfrak{A} \models T^{*}", r"\text{so } \mathfrak{A} \models T"),
]
STEPS = ["1. witnesses", "2. Lindenbaum", "3. terms", "4. truth lemma"]

ALT = ("Five boxes in a row joined by four arrows. The boxes are: T in L; T together with W in L plus; T star, maximal "
       "and Henkin; A, the term model of T star; A is a model of T star, so A is a model of T. Under the arrows are "
       "the steps: 1, witnesses; 2, Lindenbaum; 3, terms; 4, truth lemma.")

H_IN = 1.05


@figure("f2-henk-plan", size=(FULL, H_IN), alt=ALT)
def plan(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    bw, gap = 2.22, 0.5
    x0 = (W - 5 * bw - 4 * gap) / 2
    y0, y1 = 0.75, H - 0.05
    for k, (t, s) in enumerate(NODES):
        x = x0 + k * (bw + gap)
        col = "accent" if k == 4 else "muted"
        c.rounded_rect(x, y0, x + bw, y1, 0.15, color=col, width=0.5)
        c.label((x + bw / 2, y1 - 0.4), t, pos="center", size="small")
        c.label((x + bw / 2, y0 + 0.32), s, pos="center", size="footnotesize", color="muted")
        if k < 4:
            xa = x + bw + 0.05
            c.arrow((xa, (y0 + y1) / 2), (xa + gap - 0.1, (y0 + y1) / 2), color="ink")
            c.text((xa + (gap - 0.1) / 2, 0.25), STEPS[k], size="footnotesize", color="accent")
