"""F5, Chapter 8, fig:cenum-quine. A Go quine: the template with its hole, and the output.

The program reads examples/F5/ce/quine.go, takes the template s from its string literal, and fills the hole %q with
s in quotes as Go's fmt.Sprintf does for ASCII text (strconv.Quote: backslash, quote, newline and tab escaped). It
checks that the result is the file, byte for byte, as the test TestQuine does in Go, and that s has one hole.
"""

import json
import os

from mhb.figlib import FULL, figure

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "..", "..", "examples", "F5", "ce", "quine.go"), encoding="utf-8").read()
LIT = next(line for line in SRC.splitlines() if line.startswith("\ts := "))[len("\ts := "):]
S = json.loads(LIT)


def quote(t):
    return '"' + t.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t") + '"'


assert quote(S) == LIT and S.count("%q") == 1 and "%" not in S.replace("%q", "")
OUT = S.replace("%q", quote(S))
assert OUT == SRC
TEMPLATE = S.split("\n")[:-1]
LINES = OUT.split("\n")[:-1]
assert len(TEMPLATE) == len(LINES) == 8
CUT = [0, 34, 70, len(LIT)]

ALT = ("Two panels of Go code. Left, marked the template s: package ce, import fmt, func Quine() string, then s := %q "
       "with the hole %q highlighted, then return fmt.Sprintf(s, s). Right, marked the output of Quine(): the same "
       "eight lines, except that the hole holds the template in quotes, with its line breaks, tabs and quotes "
       "escaped as backslash n, backslash t and backslash quote, broken over three lines. A note says the output "
       "equals quine.go byte for byte.")


def tt(t):
    t = t.replace("\t", "    ")
    out = []
    for ch in t:
        out.append({"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "%": r"\%", " ": r"\ ", "#": r"\#",
                    "_": r"\_", "&": r"\&", "$": r"\$", "^": r"\^{}", "~": r"\~{}"}.get(ch, ch))
    return r"\texttt{" + "".join(out) + "}"


H = 0.3


@figure("f5-cenum-quine", size=(FULL, 2.1), alt=ALT)
def quine(c):
    c.view(-0.1, 14.6, -3.35, 0.45)
    c.text((0.0, 0.3), r"the template $s$", pos="right", size="scriptsize", color="muted")
    c.text((5.0, 0.3), r"the output of \texttt{Quine()}", pos="right", size="scriptsize", color="muted")
    y = 0.0
    for line in TEMPLATE:
        if "%q" in line:
            head = line[:line.index("%q")]
            c.text((0.0, y), tt(head) + r"\textcolor{accent}{" + tt("%q") + "}", pos="right", size="tiny")
        elif line:
            c.text((0.0, y), tt(line), pos="right", size="tiny")
        y -= H
    y = 0.0
    for line in LINES:
        if line.startswith("\ts := "):
            c.text((5.0, y), tt("\ts := "), pos="right", size="tiny")
            for k in range(3):
                c.text((6.3, y), tt(LIT[CUT[k]:CUT[k + 1]]), pos="right", size="tiny", color="accent")
                y -= H
            continue
        if line:
            c.text((5.0, y), tt(line), pos="right", size="tiny")
        y -= H
    c.arrow((3.9, -1.5), (4.8, -1.5), color="accent", width=0.5)
    c.text((4.35, -1.5), r"\texttt{Sprintf(s, s)}", pos="above", size="tiny", color="accent")
    c.text((11.0, -3.2), r"$=$ \texttt{quine.go}, byte for byte", pos="right", size="scriptsize", color="muted")
