"""F7, Chapter 9, fig:cic-conversion. The four kinds of conversion on Nat.succ ≡ λ(x : Nat). Nat.add x 1.

STEPS is what `cic -conv 'Nat.succ' -with 'λ(x : Nat). Nat.add x 1'` prints, and ROWS the terms after each group of
steps, written with M = λ(_ : Nat). Nat and S = λ(k ih : Nat). Nat.succ ih as in eq:cic-add. The program checks that
the step names of ROWS, read in order, give STEPS, and computes the ι-steps on 1 = Nat.succ 0 with a small model of
Nat.rec.
"""

from f7cic import ktex

from mhb.figlib import FULL, figure

STEPS = "η, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec".split(", ")
ROWS = [
    ("η", "Nat.succ ≡ λ(x : Nat). Nat.succ x"),
    ("δ Nat.add", "Nat.add x 1 → (λ(n m : Nat). Nat.rec M n S m) x 1"),
    ("β, β", "→ Nat.rec M x S 1"),
    ("ι Nat.rec", "→ S 0 (Nat.rec M x S 0)"),
    ("β, β", "→ Nat.succ (Nat.rec M x S 0)"),
    ("ι Nat.rec", "→ Nat.succ x"),
]
assert ", ".join(r[0] for r in ROWS).split(", ") == STEPS


def rec(z, s, n):
    """Nat.rec with the motive M on the numeral n, and the number of ι-steps it takes."""
    if n == 0:
        return z, 1
    v, k = rec(z, s, n - 1)
    return s(n - 1, v), k + 1


VALUE, IOTA = rec("x", lambda k, ih: f"Nat.succ {ih}", 1)
assert VALUE == "Nat.succ x" and IOTA == STEPS.count("ι Nat.rec") == 2
KIND = {"η": "series2", "δ": "series1", "β": "ink", "ι": "series2"}

H = 0.3 + 0.27 * (len(ROWS) + 1)
ALT = ("Six rows, each with the name of the steps on the left and a term on the right. The eta-equation makes "
       "Nat.succ equal to lambda x, Nat.succ x. Under the lambda, Nat.add x 1 unfolds by a delta-step, two beta-steps "
       "give Nat.rec M x S 1, an iota-step gives S 0 applied to Nat.rec M x S 0, two beta-steps give Nat.succ of "
       "Nat.rec M x S 0, and a last iota-step gives Nat.succ x. Below, M is lambda of a number, Nat, and S is "
       "lambda k and ih, Nat.succ ih.")


@figure("f7-cic-conversion", size=(FULL, H), alt=ALT)
def conversion(c):
    c.view(0, FULL, 0, H)
    dy, x0, x1 = 0.27, 0.1, 1.15
    for i, (step, term) in enumerate(ROWS):
        y = H - 0.18 - i * dy
        col = KIND[step[0]]
        c.label((x0, y), ktex(step), pos="right", gap=0, size="footnotesize", color=col)
        c.label((x1, y), ktex(term), pos="right", gap=0, size="footnotesize", color="ink")
    y = H - 0.18 - len(ROWS) * dy - 0.05
    c.label((x1, y), ktex("M = λ(_ : Nat). Nat") + r",\quad " + ktex("S = λ(k ih : Nat). Nat.succ ih"),
            pos="right", gap=0, size="footnotesize", color="muted")
