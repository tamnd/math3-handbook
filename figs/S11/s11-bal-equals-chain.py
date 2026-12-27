"""S11, Chapter 5, fig:bal-equals-chain. (a) The chain 3 + 4 = 7 + 2 = 9 and (b) the same work in two lines. Under
each expression is its value, computed here with eval of the integer sums; under each sign "=" is "true" when the
two values next to it agree and "false" when they do not. The program checks that only the first sign of (a) is
false."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

ONE = ["3 + 4", "7 + 2", "9"]
TWO = [["3 + 4", "7"], ["7 + 2", "9"]]
STEP = 1.8


def chain(x0, parts):
    out, verdicts = "", []
    vals = [eval(p) for p in parts]
    for k, (tex, v) in enumerate(zip(parts, vals)):
        x = x0 + k * STEP
        out += f"\\node[ink, anchor=base] at ({x:.2f},0) {{${tex}$}};\n"
        out += f"\\draw[muted, line width={CONSTR}pt, -{{Stealth[length=3pt]}}] ({x:.2f},-0.12) -- ({x:.2f},-0.42);\n"
        out += f"\\node[muted, anchor=base, font=\\small] at ({x:.2f},-0.75) {{${v}$}};\n"
        if k < len(parts) - 1:
            ok = vals[k] == vals[k + 1]
            verdicts.append(ok)
            ex = x + STEP / 2
            out += f"\\node[ink, anchor=base] at ({ex:.2f},0) {{$=$}};\n"
            style = "ink" if ok else "accent"
            out += f"\\node[{style}, anchor=base, font=\\small\\itshape] at ({ex:.2f},-0.75) {{{'true' if ok else 'false'}}};\n"
    return out, verdicts


ALT = ("Left, (a), one line: 3 plus 4, equals, 7 plus 2, equals, 9. Under it stand the values 7, 9 and 9; under "
       "the first equals sign is the word false, under the second the word true. Right, (b), two lines: 3 plus 4 "
       "equals 7, and 7 plus 2 equals 9, with the word true under each equals sign.")


@figure("s11-bal-equals-chain", alt=ALT)
def tikz(_canvas) -> str:
    a, va = chain(0, ONE)
    assert va == [False, True]
    b1, vb1 = chain(0, TWO[0])
    b2, vb2 = chain(0, TWO[1])
    assert vb1 == vb2 == [True]
    wa = 2 * STEP
    wb = 3 * STEP + 1.0
    items = [(f"\\begin{{scope}}[shift={{(0.4,0.9)}}]\n{a}\\end{{scope}}\n", wa + 0.8, "one line"),
             (f"\\begin{{scope}}[shift={{(0.4,0.9)}}]\n{b1}\\end{{scope}}\n"
              f"\\begin{{scope}}[shift={{({0.4 + STEP + 1.4:.2f},0.9)}}]\n{b2}\\end{{scope}}\n", wb, "two lines")]
    return panels(items, gap=1.0, ycap=-0.25)
