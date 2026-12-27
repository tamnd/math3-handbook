"""D14, Chapter 8, fig:bqpc-uncompute. Compute, copy the outputs, and compute backwards.

The program runs the circuit on words for the exclusive or of two bits, with Toffoli gates and all inputs and targets.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

# qubits: 0, 1 input; 2 target y; 3 work; 4, 5 constants 1. The first part writes a + b modulo 2 on the work qubit.
FIRST = [(0, 4, 3), (1, 4, 3)]
COPY = [(3, 4, 2)]
CIRCUIT = FIRST + COPY + FIRST[::-1]


def run(bits, gates):
    bits = list(bits)
    for i, j, k in gates:
        bits[k] ^= bits[i] & bits[j]
    return tuple(bits)


for a, b, y in product((0, 1), repeat=3):
    assert run((a, b, y, 0, 1, 1), FIRST)[3] == a ^ b
    assert run((a, b, y, 0, 1, 1), CIRCUIT) == (a, b, y ^ a ^ b, 0, 1, 1)

ALT = ("Four horizontal lines from left to right with the labels x, 0 to the s, 11 and y at the left. A shaded box with the word compute lies on the first three lines. "
       "Right of it the second line has the label w. In the middle a vertical line joins a black dot on the second line, a black dot on the third line, and a circle with a plus on the "
       "last line; it has the word copy. Then a second shaded box with the words compute backwards lies on the first three lines. "
       "At the right the labels are x, 0 to the s, 11, and y plus C of x modulo 2.")


@figure("d14-bqpc-uncompute", size=(FULL, 1.75), alt=ALT)
def draw(c):
    lines = {"x": 2.7, "w": 1.8, "e": 0.9, "y": 0.0}
    names = {"x": ("x", "x"), "w": ("0^s", "0^s"), "e": ("11", "11"), "y": ("y", r"y \oplus C(x)")}
    for k, y in lines.items():
        c.segment((0.0, y), (10.0, y), width=0.8)
        c.label((-0.1, y), names[k][0], pos="left", size="small")
        c.label((10.1, y), names[k][1], pos="right", size="small")
    for x0, x1, words in ((1.0, 3.6, ("compute",)), (6.4, 9.0, ("compute", "backwards"))):
        c.rounded_rect(x0, 0.5, x1, 3.1, 0.12, fill=tint("accent", 0.8), color="accent", width=0.9)
        for i, w in enumerate(words):
            c.text(((x0 + x1) / 2, 1.8 + 0.22 * (len(words) - 1) - 0.44 * i), w, size="small")
    c.label((4.25, 1.86), "w", pos="above", size="small")
    c.segment((5.0, lines["w"]), (5.0, -0.2), width=0.8)
    for k in ("w", "e"):
        c.point((5.0, lines[k]), r=2.4)
    c.circle((5.0, 0.0), 0.2, width=0.8)
    c.text((5.12, 0.45), "copy", pos="right", size="footnotesize")
    c.view(-0.8, 11.9, -0.45, 3.3)
