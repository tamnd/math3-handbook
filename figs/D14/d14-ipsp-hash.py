"""D14, Chapter 10, fig:ipsp-hash. The two sets of ex:ipsp-four-words under three random equations.

The program computes for each word the three bits a.y + b. A word solves all equations if they are 000.
"""

from mhb.figlib import FULL, figure, tint

EQUATIONS = [((0, 1, 1), 1), ((1, 0, 1), 0), ((1, 1, 0), 1)]
LARGE = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)]
SMALL = LARGE[:2]


def cell(y):
    return tuple((sum(a * b for a, b in zip(e, y)) + b0) % 2 for e, b0 in EQUATIONS)


CELL = {y: cell(y) for y in LARGE}
assert [y for y in LARGE if cell(y) == (0, 0, 0)] == [(0, 1, 0)]
assert ["".join(map(str, CELL[y])) for y in LARGE] == ["101", "011", "000", "110"]

ALT = ("Two panels. Each has words in a row at the top and a row of eight cells with the names 000 to 111 below. An arrow goes from each word to a cell. "
       "The cell 000 has a heavy coloured frame. Left panel, with the title four words: 000 goes to 101, 001 to 011, 010 to 000, and 100 to 110. "
       "The arrow from 010 to the heavy cell is coloured. Right panel, with the title two words: 000 goes to 101 and 001 to 011, and the heavy cell gets no arrow.")

W = 0.8


def name(bits):
    return rf"\mathtt{{{''.join(map(str, bits))}}}"


@figure("d14-ipsp-hash", size=(FULL, 1.6), alt=ALT)
def draw(c):
    for x0, title, words in ((0.0, "four words", LARGE), (7.4, "two words", SMALL)):
        for k in range(8):
            bits = tuple(int(b) for b in f"{k:03b}")
            hit = k == 0
            x = x0 + W * k
            c.polygon([(x, 0), (x + W, 0), (x + W, 0.6), (x, 0.6)], width=0.6, color="muted")
            c.label((x + W / 2, 0.3), name(bits), pos="center", size="footnotesize")
            if hit:
                c.polygon([(x, 0), (x + W, 0), (x + W, 0.6), (x, 0.6)], width=2.0, color="accent", fill=tint("accent", 0.85))
                c.label((x + W / 2, 0.3), name(bits), pos="center", size="footnotesize")
        for i, y in enumerate(words):
            x = x0 + 4 * W + 1.4 * (i - (len(words) - 1) / 2)
            k = int("".join(map(str, CELL[y])), 2)
            c.label((x, 2.4), name(y), pos="center", size="small")
            c.arrow((x, 2.17), (x0 + W * k + W / 2, 0.66), width=1.6 if k == 0 else 0.9, color="accent" if k == 0 else "ink")
        c.text((x0 + 4 * W, 3.0), title, size="small")
    c.view(-0.2, 14.0, -0.15, 3.3)
