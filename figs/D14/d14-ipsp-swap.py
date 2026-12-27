"""D14, Chapter 10, fig:ipsp-swap. One exchange in a game with the order AMAM."""

from mhb.figlib import FULL, figure, tint

OLD = [("A", "r_1"), ("M", "y"), ("A", "r_2"), ("M", "z")]
NEW = [OLD[0], ("A", r"r_2^1, \dots, r_2^l"), OLD[1], ("M", r"z^1, \dots, z^l")]
assert "".join(k for k, _ in OLD) == "AMAM" and "".join(k for k, _ in NEW) == "AAMM"

ALT = ("Two rows with four boxes each, read from left to right. The boxes of Arthur are shaded and the boxes of Merlin are white. "
       "Upper row: Arthur r 1, Merlin y, Arthur r 2, Merlin z. Lower row: Arthur r 1, Arthur r 2 with the upper indices 1 to l, Merlin y, Merlin z with the upper indices 1 to l. "
       "Arrows go from each upper box down to its place in the lower row, and the arrows of y and r 2 cross. "
       "Under the lower row a brace joins the first two boxes with the words one message of Arthur, and a brace joins the last two with the words one message of Merlin.")

STEP, W, H = 3.0, 1.2, 0.33
TO = [0, 2, 1, 3]
assert all(NEW[TO[i]][0] == OLD[i][0] for i in range(4))


@figure("d14-ipsp-swap", size=(FULL, 1.9), alt=ALT)
def draw(c):
    for i, j in enumerate(TO):
        c.arrow((STEP * i, 2.0 - H - 0.04), (STEP * j, H + 0.06), width=1.2 if i != j else 0.8, color="accent" if i != j else "muted")
    for y, row in ((2.0, OLD), (0.0, NEW)):
        for i, (who, word) in enumerate(row):
            x = STEP * i
            c.rounded_rect(x - W, y - H, x + W, y + H, 0.1, width=0.8, fill=tint("accent", 0.75) if who == "A" else "white")
            c.label((x, y), rf"\mathrm{{{who}}}: \; {word}", pos="center", size="small")
    for x, who in ((0.0, "Arthur"), (2 * STEP, "Merlin")):
        c.brace((x + STEP + W, -H - 0.1), (x - W, -H - 0.1))
        c.text((x + STEP / 2, -H - 0.36), f"one message of {who}", pos="below", size="footnotesize")
    c.view(-1.5, 10.5, -1.15, 2.5)
