"""F7, Chapter 12, fig:lkern-export. The lines of the export of the definition twice beside the expression they build.

LINES are the lines 30 to 36 of the export of Tiny.lean that leanexport of Lean 4.36.0 wrote (the file
examples/F7/lkern/testdata/tiny.ndjson): six lines of the table of expressions, numbered 9 to 14 by their field
"ie", and the line def. NAMES gives the names 12 and 13 of the table of names, f and x. The program reads the lines as
JSON, builds the graph of expressions from them, checks that each line refers only to earlier numbers, that the
expression 9, bvar 1, is shared by the two applications, and that the def line names the type 8, the value 14 and the
height 1. It then draws the lines on the left, the long def line in two rows, and the graph on the right, each
node with its number.
"""

import json

from mhb.figlib import FULL, figure

LINES = [
    '{"bvar":1,"ie":9}',
    '{"bvar":0,"ie":10}',
    '{"app":{"arg":10,"fn":9},"ie":11}',
    '{"app":{"arg":11,"fn":9},"ie":12}',
    '{"ie":13,"lam":{"binderInfo":"default","body":12,"name":13,"type":1}}',
    '{"ie":14,"lam":{"binderInfo":"default","body":13,"name":12,"type":7}}',
    '{"def":{"all":[11],"hints":{"regular":1},"levelParams":[],"name":11,"safety":"safe","type":8,"value":14}}',
]
NAMES = {12: "f", 13: "x", 11: "twice"}

EXPR, EDGES = {}, []
for ln in LINES[:-1]:
    d = json.loads(ln)
    i = d.pop("ie")
    (kind, v), = d.items()
    if kind == "bvar":
        EXPR[i] = f"bvar {v}"
    elif kind == "app":
        assert v["fn"] < i and v["arg"] < i
        EXPR[i] = "app"
        EDGES += [(i, v["fn"], "fn"), (i, v["arg"], "arg")]
    else:
        assert v["body"] < i
        EXPR[i] = f"lam {NAMES[v['name']]}"
        EDGES.append((i, v["body"], "body"))
DEF = json.loads(LINES[-1])["def"]
assert (NAMES[DEF["name"]], DEF["type"], DEF["value"], DEF["hints"]) == ("twice", 8, 14, {"regular": 1})
assert sorted(EXPR) == list(range(9, 15))
assert [(a, b) for a, b, _ in EDGES if b == 9] == [(11, 9), (12, 9)]   # bvar 1 is shared

H = 2.2
TT = 0.0435  # inches per character of tiny typewriter type
POS = {14: (4.35, 1.95), 13: (4.35, 1.55), 12: (4.35, 1.15), 11: (4.85, 0.75), 9: (3.85, 0.4), 10: (4.95, 0.35)}
ALT = ("On the left, six lines of the export in JSON, numbered 9 to 14: bvar 1, bvar 0, an application of 9 to 10, an "
       "application of 9 to 11, a lambda named x with body 12, and a lambda named f with body 13. Below them, the line "
       "def, which names twice with type 8, value 14 and the height 1. On the right, the same expressions as a graph: "
       "14 lam f above 13 lam x above 12 app, whose function is 9 bvar 1 and whose argument is 11 app, which applies "
       "the same node 9 to 10 bvar 0.")


def tt(s):
    return r"\texttt{" + s.replace("{", r"\{").replace("}", r"\}").replace("_", r"\_") + "}"


def box(s):
    """The size in cm of a line in tiny typewriter type, whose width the canvas cannot guess from the TeX."""
    return (2.54 * TT * len(s), 0.2)


@figure("f7-lkern-export", size=(FULL, H), alt=ALT)
def export(c):
    c.view(0, FULL, 0, H)
    for k, ln in enumerate(LINES[:-1]):
        c.text((0.05, 1.95 - k * 0.29), tt(ln), pos="right", size="tiny", color="ink", box=box(ln))
    cut = LINES[-1].index('"name"')      # the def line is long: it is drawn in two rows, cut before "name"
    for k, part in enumerate((LINES[-1][:cut], "  " + LINES[-1][cut:])):
        c.text((0.05, 0.24 - k * 0.17), tt(part), pos="right", size="tiny", color="series2", box=box(part))
    for a, b, lab in EDGES:
        (x0, y0), (x1, y1) = POS[a], POS[b]
        c.arrow((x0, y0 - 0.1), (x1, y1 + 0.1), color="muted", width=0.45)
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), lab, pos="above left" if x1 <= x0 else "above right", size="tiny",
               color="muted")
    for i, (x, y) in POS.items():
        c.text((x, y), f"{i}: {EXPR[i]}", size="scriptsize", color="series1" if EXPR[i].startswith("bvar") else "ink")
