"""F13, Chapter 9, fig:barm-witness. Three rules of a derivation, the programs that they give, and the time.
"""

from mhb.figlib import FULL, figure, tint

ROWS = [
    ("a witness", r"\dfrac{\Gamma, \; B(t)}{\Gamma, \; \exists v \, B(v)}", ("the time", "for the term $t$")),
    ("a cut", r"\dfrac{\Gamma, \; \exists v \, B(v) \qquad \Gamma, \; \forall v \, \neg B(v)}{\Gamma}", ("the time for $f$", "plus the time for $g$")),
    ("induction", r"\dfrac{\Gamma, \; \neg A(\lfloor y / 2 \rfloor), \; A(y)}{\Gamma, \; \neg A(0), \; A(t)}",
     (r"$|t|$ times the time", r"for one step")),
]
assert len(ROWS) == 3

HI = 3.0
ALT = ("A table with three rows and the columns rule, functions and time. Row one: the rule that gets there is v with B of v from B of t. An arrow leaves a box with "
       "the term t. Its time is the time for the term t. Row two: the cut. An arrow goes from a box f into a box g, and an arrow leaves g. Its time is the time for f "
       "plus the time for g. Row three: the induction from the half of y to y. An arrow goes into a box with the letter g and a second box after it "
       "with the words cut at s, and an arrow leaves the second box. A thick arrow leads from the end below both boxes back to the start, with the words "
       "one round for each digit of t. Its time is the length of t times the time for one step.")


@figure("f13-barm-witness", size=(FULL, HI), alt=ALT)
def witness(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    rx, mx, tx = 0.05, 7.75, W - 1.55
    for x, words, pos in ((rx, "rule", "right"), (mx, "functions", "center"), (tx, "time", "center")):
        c.text((x, H - 0.18), words, pos=pos, size="footnotesize", color="muted", gap=0)
    ys = [H - 1.7, H - 3.8, H - 5.9]
    for (name, rule, time), y in zip(ROWS, ys):
        c.text((rx, y + 0.72), name, pos="right", size="footnotesize", gap=0)
        c.label((rx, y - 0.1), rule, pos="right", size="small", gap=0, box=(4.9 if name == "a cut" else 3.4, 1.0))
        for j, words in enumerate(time):
            c.text((tx, y + 0.1 - 0.42 * j), words, size="footnotesize")

    def box(x, y, tex, w=0.45, math=True):
        c.rounded_rect(x - w, y - 0.3, x + w, y + 0.3, 0.08, width=0.7, color="ink", fill=tint("accent", 0.88))
        c.label((x, y), tex, pos="center", size="small", math=math)

    y = ys[0] - 0.1
    box(mx, y, "t")
    c.arrow((mx + 0.5, y), (mx + 1.6, y), color="accent", width=1.1)
    y = ys[1] - 0.1
    box(mx - 0.9, y, "f")
    box(mx + 0.9, y, "g")
    c.arrow((mx - 0.4, y), (mx + 0.4, y), color="accent", width=1.1)
    c.arrow((mx + 1.4, y), (mx + 2.0, y), color="accent", width=1.1)
    y = ys[2] + 0.1
    box(mx - 0.8, y, "g")
    box(mx + 0.75, y, "cut at $s$", w=0.75, math=False)
    c.arrow((mx - 2.1, y), (mx - 1.3, y), color="accent", width=1.1)
    c.arrow((mx - 0.3, y), (mx - 0.05, y), color="accent", width=1.1)
    c.arrow((mx + 1.55, y), (mx + 2.4, y), color="accent", width=1.1)
    lo = y - 0.75
    c.path([(mx + 1.9, y), (mx + 1.9, lo), (mx - 1.7, lo), (mx - 1.7, y - 0.05)], color="accent", width=1.1, arrow="->")
    c.text((mx + 0.1, lo - 0.27), "one round for each digit of $t$", size="footnotesize", color="accent")
