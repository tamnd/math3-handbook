"""F1, Chapter 1, fig:stmt-lean-anatomy. The parts of the line theorem swap_parts (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩.

Each part sits in a box, with its role under it: keyword, name, hypotheses, statement, proof. The colon and := stand
between the boxes. The statement is in the accent. The program joins the parts and checks that they give the line of
Section 1.6, so the picture and the text agree.
"""

from mhb.figlib import FULL, figure, tint

LINE = "theorem swap_parts (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩"
PARTS = [("theorem", "keyword", True), ("swap_parts", "name", True), ("(p q : Prop) (h : p ∧ q)", "hypotheses", True),
         (":", "", False), ("q ∧ p", "statement", True), (":=", "", False), ("⟨h.2, h.1⟩", "proof", True)]
assert " ".join(p for p, _, _ in PARTS) == LINE
CH = 0.105        # the width of one character of the typewriter font at 9 pt, in inches

ALT = ("The Lean line theorem swap_parts (p q : Prop) (h : p and q) : q and p := pair of h.2 and h.1, cut into boxes. "
       "Under the boxes the words keyword, name, hypotheses, statement and proof.")


def tt(s):
    s = s.replace("_", r"\_").replace("∧", r"$\wedge$").replace("⟨", r"$\langle$").replace("⟩", r"$\rangle$")
    return r"\texttt{" + s + "}"


@figure("f1-lean-anatomy", size=(FULL, 0.95), alt=ALT)
def anatomy(c):
    x = 0.0
    for text, role, boxed in PARTS:
        w = CH * len(text) + 0.12
        if boxed:
            stmt = role == "statement"
            c.rounded_rect(x, 0, x + w, 0.32, 0.06, color="accent" if stmt else "muted", width=1.0 if stmt else 0.5,
                           fill=tint("accent", 0.85) if stmt else "white")
            c.text((x + w / 2, -0.12), role, pos="below", size="footnotesize",
                   color="accent" if stmt else "ink")
        c.text((x + w / 2, 0.16), tt(text), pos="center")
        x += w + 0.1
