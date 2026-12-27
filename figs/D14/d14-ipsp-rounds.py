"""D14, Chapter 10, fig:ipsp-rounds. The messages of a conversation with two rounds."""

from mhb.figlib import figure, tint

MESSAGES = [("q_1", True), ("a_1", False), ("q_2", True), ("a_2", False)]
assert [m[0] for m in MESSAGES if m[1]] == ["q_1", "q_2"]

ALT = ("Two vertical lines with a box on top of each, verifier on the left and prover on the right. Between them are four horizontal arrows from top to bottom: "
       "q 1 to the right, a 1 to the left, q 2 to the right and a 2 to the left. The arrows to the right are coloured. "
       "At the left of the verifier stand the words coins r near the top, and the words accept or reject at the end of the line.")

L, X, TOP = 0.0, 5.2, 3.3


@figure("d14-ipsp-rounds", size=(4.4, 1.95), alt=ALT)
def draw(c):
    for x, name in ((L, "verifier"), (X, "prover")):
        c.segment((x, TOP), (x, -0.45), width=0.9, color="muted")
        c.rounded_rect(x - 0.95, TOP, x + 0.95, TOP + 0.6, 0.12, width=0.8, fill=tint("accent", 0.8) if x == L else "white")
        c.text((x, TOP + 0.3), name, size="small")
    for i, (name, right) in enumerate(MESSAGES):
        y = 2.65 - 0.8 * i
        p, q = ((L + 0.06, y), (X - 0.06, y)) if right else ((X - 0.06, y), (L + 0.06, y))
        c.arrow(p, q, width=1.1, color="accent" if right else "ink")
        c.label(((L + X) / 2, y), name, pos="above", size="small")
    c.text((L - 0.2, 2.75), "coins $r$", pos="left", size="small")
    c.text((L - 0.2, -0.3), "accept or reject", pos="left", size="small")
    c.view(-3.2, 6.4, -0.7, 4.05)
