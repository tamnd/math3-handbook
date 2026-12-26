"""D14, Chapter 3, fig:spcx-configurations. The configurations of the machine R of the two blocks on the input 0011.

R writes # for the first 0 and | for each other 0. At each 1 its work head goes one cell to the left. It accepts if the
input ends when this head is on #. The program runs R on the start configuration and on five others.
"""

from mhb.figlib import FULL, figure, tint

BLANK = " "


def step(x, conf):
    """The next configuration (state, input head, work tape, work head), or None after the end."""
    q, i, tape, h = conf
    a = x[i - 1] if 1 <= i <= len(x) else BLANK
    cell = tape[h] if h < len(tape) else BLANK
    if q in ("acc", "rej"):
        return None
    if q == "0" and a == "0":
        return "1", i + 1, "#", 1
    if q == "1" and a == "0":
        return "1", i + 1, tape[:h] + "|" + tape[h + 1:], h + 1
    if q in "12" and a == "1" and cell != "#":
        return "2", i + 1, tape, h - 1
    if a == BLANK and (q == "0" or q == "2" and cell == "#"):
        return "acc", i, tape, h
    return "rej", i, tape, h


def run(x, conf=("0", 1, "", 0)):
    out = [conf]
    while (new := step(x, out[-1])) is not None:
        out.append(new)
    return out


for a in range(7):
    for b in range(7):
        way = run("0" * a + "1" * b)
        assert (way[-1][0] == "acc") == (a == b)
        if a == b:
            assert max(c[3] for c in way) + 1 == a + 1   # it visits a + 1 cells
assert run("0101")[-1][0] == run("0010")[-1][0] == run("0110")[-1][0] == "rej"

X = "0011"
REACHED = run(X)
assert len(REACHED) == 6 and REACHED[-1] == ("acc", 5, "#|", 0)
OTHER = run(X, ("2", 3, "#||", 2))   # a run that starts in the middle, with a third sign on the tape
MERGE = ("1", 2, "#|", 1)
assert step(X, MERGE) == REACHED[2] and OTHER[-1][0] == "acc" and len(OTHER) == 4
assert not set(REACHED) & {MERGE, *OTHER}

ALT = ("Six white boxes in a row, joined by arrows from left to right, and five gray boxes in a second row below. Each box "
       "has a state and a number, and under them three cells with a frame around one cell. The white boxes are: state 0 "
       "and 1 with an empty tape; state 1 and 2 with the sign #; state 1 and 3 with # and a stroke; state 2 and 4; state "
       "2 and 5; and the accepting state and 5. One gray box has an arrow to the third white box. The other four gray "
       "boxes form a row of their own.")


@figure("d14-spcx-configurations", size=(FULL, 1.75), alt=ALT)
def configurations(c):
    dx, wide, high = 2.75, 1.0, 0.82

    def box(conf, x, y, gray):
        q, i, tape, h = conf
        c.rounded_rect(x - wide, y - high, x + wide, y + high, 0.12, width=0.6,
                       fill=tint("ink", 0.82) if gray else "white")
        name = r"q_{\mathrm{acc}}" if q == "acc" else f"q_{q}"
        c.label((x, y + 0.42), f"{name},\\ {i}", pos="center", size="footnotesize")
        s = 0.52
        for j in range(3):
            x0, y0 = x + (j - 1.5) * s, y - 0.6
            c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], width=0.4, fill="white")
            if j < len(tape) and tape[j] != BLANK:
                c.label((x0 + s / 2, y0 + s / 2), {"#": r"\#", "|": r"\vert"}[tape[j]], pos="center", size="scriptsize")
        x0, y0 = x + (h - 1.5) * s, y - 0.6
        c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], width=1.6, color="accent")

    low = -2.45
    for k, conf in enumerate(REACHED):
        box(conf, k * dx, 0, False)
        if k:
            c.arrow(((k - 1) * dx + wide + 0.05, 0), (k * dx - wide - 0.05, 0), color="accent", width=1.1)
    box(MERGE, dx, low, True)
    c.arrow((dx + 0.6, low + high + 0.05), (2 * dx - 0.6, -high - 0.05), width=0.7)
    for k, conf in enumerate(OTHER):
        box(conf, (k + 2) * dx, low, True)
        if k:
            c.arrow(((k + 1) * dx + wide + 0.05, low), ((k + 2) * dx - wide - 0.05, low), width=0.7)
