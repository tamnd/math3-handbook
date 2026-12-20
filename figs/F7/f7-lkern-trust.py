"""F7, Chapter 12, fig:lkern-trust. The layers of trust in a proof checked by Lean, from the hardware to the statement.

LAYERS lists the layers from the bottom up, as Section 12.7 names them; a layer is either one box across the figure
or two boxes, the column of the kernel of Lean on the left and the column of the independent checkers on the right.
CHECKERS holds the four external kernels of the toolchain of Lean 4.36.0 with the language each is written in, as
the reference manual and Section 12.6 give them. The program checks that the kernel and the three axioms form the only
shaded layer, that the compilers of the right column are those of the languages of the checkers, and that the
checkers are all four.
"""

from mhb.figlib import FULL, figure, tint

CHECKERS = {"con-leche": "Lean", "con-ron": "Rust", "nanoda": "Rust", "lean4lean": "Lean"}
# (left or whole, right or None, shaded)
LAYERS = [
    ("hardware: processor and memory", None, False),
    ("operating system", None, False),
    ("C++ compiler, GMP", "Rust and Lean compilers", False),
    ("kernel of Lean and the three axioms", ", ".join(CHECKERS), True),
    ("the type theory of Lean", None, False),
    ("the statement and its proof", None, False),
]
LANGS = sorted(set(CHECKERS.values()))
assert LANGS == ["Lean", "Rust"] and all(x in LAYERS[2][1] for x in LANGS)
assert [k for k, (_, _, sh) in enumerate(LAYERS) if sh] == [3]
assert len(CHECKERS) == 4

H = 2.55
ROW, BH = 0.4, 0.3
X0, X1, XM = 0.05, FULL - 0.05, 2.6
ALT = ("Six layers stacked from the bottom up: the hardware, the operating system, then two columns: on the left the C++ "
       "compiler and GMP, then the kernel of Lean and the three axioms, shaded; on the right the Rust and Lean "
       "compilers, then the independent checkers con-leche, con-ron, nanoda and lean4lean. Above both columns is the "
       "type theory of Lean, and at the top the statement and its proof.")


def box(c, x0, x1, y, s, shaded=False, color="ink"):
    c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.05, color="series1" if shaded else color, width=0.5,
                   fill=tint("series1", 0.82) if shaded else "white")
    c.text(((x0 + x1) / 2, y), s, size="scriptsize", color="series1" if shaded else color)


@figure("f7-lkern-trust", size=(FULL, H), alt=ALT)
def trust(c):
    c.view(0, FULL, 0, H)
    for k, (left, right, shaded) in enumerate(LAYERS):
        y = 0.2 + k * ROW
        if right is None:
            box(c, X0, X1, y, left)
        else:
            box(c, X0, XM - 0.05, y, left, shaded)
            box(c, XM + 0.05, X1, y, right, color="series2" if k == 3 else "ink")
