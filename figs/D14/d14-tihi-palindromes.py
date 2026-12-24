"""D14, Chapter 1, fig:tihi-palindromes. The head paths of two machines that check the palindrome 0110110110.

The tables are those of the machines Pal and Pal2 of F5 (prop:turm-palindromes and sec:turm-variants). The program runs
both machines, compares the numbers of steps with the closed forms (n + 1)(n + 2) / 2 + 1 and 3n + 4, and draws the
position of each head after each step.
"""

from mhb.figlib import FULL, figure

WORD = "0110110110"
N = len(WORD)
assert N == 10 and WORD == WORD[::-1]

PAL = {}
for row in ("q0 0 _ R r0;q0 1 _ R r1;q0 _ 1 L f;r0 0 0 R r0;r0 1 1 R r0;r0 _ _ L t0;r1 0 0 R r1;r1 1 1 R r1;"
            "r1 _ _ L t1;t0 0 _ L b;t0 1 _ L x;t0 _ 1 L f;t1 1 _ L b;t1 0 _ L x;t1 _ 1 L f;b 0 0 L b;b 1 1 L b;"
            "b _ _ R q0;x 0 _ L x;x 1 _ L x;x _ 0 L f;f _ _ R h").split(";"):
    q, r, w, m, p = row.split()
    PAL[q, r] = (w, m, p)

PAL2 = {}


def add(q, r, w, m, p):
    PAL2[q, r] = (w, m, p)


for x in "01":
    add("copy", x + "_", x + x, "RR", "copy")
    for y in "01_":
        add("rewind", x + y, x + y, "LS", "rewind")
        add("cmp", x + y, "_" + y, "RL" if x == y else "RS", "cmp" if x == y else "rej")
        add("rej", x + y, "_" + y, "RS", "rej")
add("copy", "__", "__", "LL", "rewind")
for y in "01_":
    add("rewind", "_" + y, "_" + y, "RS", "cmp")
    add("cmp", "_" + y, "1" + y, "LS", "fin")
    add("rej", "_" + y, "0" + y, "LS", "fin")
    add("fin", "_" + y, "_" + y, "RS", "h")
STEP = {"L": -1, "S": 0, "R": 1}


def run(table, start, tapes):
    """The positions of the heads after 0, 1, 2, ... steps, and the first tape at the end."""
    cells = [dict(enumerate(t)) for t in tapes]
    heads, state, paths = [0] * len(tapes), start, [[0] for _ in tapes]
    while state != "h":
        read = "".join(c.get(h, "_") for c, h in zip(cells, heads))
        write, move, state = table[state, read]
        for i, c in enumerate(cells):
            c[heads[i]] = write[i]
            heads[i] += STEP[move[i]]
            paths[i].append(heads[i])
    return paths, "".join(cells[0][i] for i in sorted(cells[0])).strip("_")


ONE, out1 = run(PAL, "q0", [WORD])
TWO, out2 = run(PAL2, "copy", [WORD, ""])
STEPS1, STEPS2 = len(ONE[0]) - 1, len(TWO[0]) - 1
assert out1 == "1" and out2 == "1"   # both machines accept
assert STEPS1 == (N + 1) * (N + 2) // 2 + 1 == 67
assert STEPS2 == 3 * N + 4 == 34

ALT = ("Two graphs of the position of a head against the number of steps. Left, one solid zigzag line for the machine "
       "with one tape: it goes from cell 0 to cell 10, back to the left, to the right again, and so on, and each "
       "swing is shorter than the one before. It ends after 67 steps. Right, the machine with two tapes, on the same "
       "time scale. Both heads go up together to cell 10. The solid line of the first head goes back to cell -1 and "
       "up again to cell 10, and the dashed line of the second head waits and then goes down, so that the two lines cross. "
       "They end after 34 steps.")


@figure("d14-tihi-palindromes", size=(FULL, 2.2), panels=2, aspect="auto", ratios=(1.85, 1.0), alt=ALT)
def palindromes(a, b):
    for c, paths, last, ticks in ((a, ONE, STEPS1, [0, 20, 40, 67]), (b, TWO, STEPS2, [0, 20, 34])):
        c.axes(0, last, -2, 11, xlabel="", ylabel="", xticks=ticks, yticks=[0, 5, 10], origin=(0, -2), zero="",
               over=1.2)
        for path, color, dash in list(zip(paths, ("accent", "ink"), ("solid", "dashed")))[::-1]:
            c.path(list(enumerate(path)), color=color, width=1.0, dash=dash)
        c.text((last / 2, -5.2), "steps", size="footnotesize")
    a.text((0, 12.6), "head on cell", pos="above", size="footnotesize")
    b.text((0, 12.6), "heads on cells", pos="above", size="footnotesize")   # so both panels have one height
    a.text((STEPS1 / 2 + 6, 11.6), "one tape", pos="above", size="footnotesize")
    b.text((STEPS2 / 2 + 3, 11.6), "two tapes", pos="above", size="footnotesize")
