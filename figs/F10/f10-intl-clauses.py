"""F10, Chapter 6, fig:intl-clauses. The eight clauses of the Kripke-Joyal theorem in a table.

Each row has the connectives of one part of the theorem, the condition at a stage U, and a small picture of one of
three kinds: "here" (the condition is checked at U), "cover" (later stages V_1, V_2 or an epi V -> U carry a witness)
and "later" (all later stages V with their arrows to U). The program draws the table from the list of the eight
clauses and checks that the parts are 1 to 8, that each row has exactly one picture, and that the cover rows are the
rows of "or" and "there is" and the later rows are those of "implies", "not" and "for all".
"""

from mhb.figlib import FULL, figure, tint

CLAUSES = [
    (1, "\\top , \\; \\bot", "always; $U \\cong 0$", "here"),
    (2, "= , \\; \\in", "$[\\![ \\sigma ]\\!] a = [\\![ \\tau ]\\!] a$; a pair in $\\in_B$", "here"),
    (3, "\\wedge", "both hold at $U$", "here"),
    (4, "\\vee", "$V_1$, $V_2$ cover $U$; $\\phi$ on $V_1$, $\\psi$ on $V_2$", "cover"),
    (5, "\\Rightarrow", "each later $V$ with $\\phi$ has $\\psi$", "later"),
    (6, "\\neg", "each later $V$ with $\\phi$ is $0$", "later"),
    (7, "\\exists", "an epi $V \\twoheadrightarrow U$ and a witness $b$ on $V$", "cover"),
    (8, "\\forall", "each later $V$ and each $b$ on $V$", "later"),
]
assert [p for p, *_ in CLAUSES] == list(range(1, 9))
assert {k for *_, k in CLAUSES} == {"here", "cover", "later"}
assert [p for p, _, _, k in CLAUSES if k == "cover"] == [4, 7]
assert [p for p, _, _, k in CLAUSES if k == "later"] == [5, 6, 8]

ALT = ("A table with eight rows, one for each part of the Kripke-Joyal theorem. The columns are the part, the "
       "connectives, the condition at a stage U and a small picture. Rows 1 to 3 (top and bottom, equality and "
       "membership, and) show one box U. Rows 4 and 7 (or, there is) show a box U below two shaded boxes V1 and "
       "V2 with arrows down to U. Rows 5, 6 and 8 (implies, not, for all) show a box U with three later boxes V above it "
       "and arrows down to U.")

ROW = 1.0


def box(c, x, y, name, w=0.5, h=0.32, color="ink", fill=None):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, color=color, width=0.6,
                   fill=fill)
    c.label((x, y), name, pos="center", size="scriptsize")


def picture(c, kind, x, y):
    """One small picture in the row at height y; returns the number of pictures drawn (1)."""
    u = (x, y - 0.28)
    if kind == "here":
        box(c, x, y, "U", fill=tint("accent", 0.85))
    elif kind == "cover":
        box(c, *u, "U")
        for dx, n in ((-0.4, "V_1"), (0.4, "V_2")):
            box(c, x + dx, y + 0.24, n, w=0.62, h=0.38, fill=tint("accent", 0.85))
            c.arrow((x + dx * 0.9, y + 0.07), (x + dx * 0.35, u[1] + 0.17), width=0.5)
    else:
        box(c, *u, "U")
        for dx in (-0.6, 0.0, 0.6):
            box(c, x + dx, y + 0.24, "V", w=0.36, color="muted")
            c.arrow((x + dx * 0.9, y + 0.07), (x + dx * 0.35, u[1] + 0.17), width=0.5, color="muted")
    return 1


@figure("f10-intl-clauses", size=(FULL * 0.95, 3.5), alt=ALT)
def clauses(c):
    n = len(CLAUSES)
    c.view(-0.3, 9.4, -0.6, ROW * n + 0.7)
    heads = ((0.15, "part"), (1.55, "connectives"), (4.6, "condition at $U$"), (8.2, "picture"))
    for x, t in heads:
        c.text((x, ROW * n + 0.3), t, size="footnotesize")
    c.segment((-0.2, ROW * n), (9.3, ROW * n), color="muted", width=0.6)
    drawn = 0
    for i, (part, conn, cond, kind) in enumerate(CLAUSES):
        y = ROW * (n - i) - ROW / 2
        c.label((0.15, y), str(part), pos="center", size="footnotesize")
        c.label((1.55, y), conn, pos="center", size="footnotesize")
        c.text((4.6, y), cond, size="footnotesize")
        drawn += picture(c, kind, 8.2, y)
        c.segment((-0.2, y - ROW / 2), (9.3, y - ROW / 2), color="light", width=0.4)
    assert drawn == n
