"""F7, Chapter 9, fig:cic-kernel. The flow of data in the kernel of examples/F7/cic.

FLOW holds the three kinds of input that `cic` reads, the stages each one passes, and where its result goes. The
stages are the functions of the package: the parser of examples/F7/indt, the five conditions of def:cic-inductive,
the check of a definition with its height, and alg:cic-kernel, which calls alg:cic-whnf and alg:cic-defeq. The program
checks that the five conditions are listed and that the stages joined to the environment by a dashed arrow, which
read it, are stages of the judgement.
"""

from mhb.figlib import FULL, figure

CONDITIONS = ["type of T", "types of constructors", "uniform parameters", "strictly positive", "levels"]
assert len(CONDITIONS) == 5
FLOW = [
    ("declaration", ["parse (indt)", "conditions 1 to 5"], "add T, T.c, T.rec"),
    ("definition", ["check d : A", "height"], "add c := d"),
    ("judgement", ["infer", "whnf, conv"], "yes or no, trace"),
]
READS = {"infer", "whnf, conv"}
assert READS <= {s for _, st, _ in FLOW for s in st}

H = 1.75
COLS = [0.55, 1.75, 2.95, 4.35]
BW, BH = 1.0, 0.3
ALT = ("A diagram of the kernel in three rows. A declaration is parsed by the parser of the package indt, passes the "
       "five conditions, and adds the type, its constructors and its recursor to the environment. A definition is "
       "checked against its type, gets a height, and is added to the environment. A judgement goes to the function "
       "that infers types, which calls weak head normalization and the test of conversion, and the answer is yes or "
       "no with a trace. Dashed arrows from the environment, drawn as a bar at the bottom, show that inference, weak head "
       "normalization and the test of conversion read it.")


@figure("f7-cic-kernel", size=(FULL, H), alt=ALT)
def kernel(c):
    c.view(0, FULL, 0, H)
    ye = 0.18
    c.rounded_rect(COLS[1] - BW / 2, ye - 0.12, COLS[2] + BW / 2, ye + 0.12, 0.05, color="series2", width=0.6)
    c.text(((COLS[1] + COLS[2]) / 2, ye), "environment E", size="scriptsize", color="series2")
    for i, (kind, stages, out) in enumerate(FLOW):
        y = H - 0.25 - i * 0.45
        c.text((COLS[0], y), kind, size="scriptsize", color="ink")
        for j, st in enumerate(stages):
            x = COLS[j + 1]
            c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.05, color="ink", width=0.5)
            c.text((x, y), st, size="scriptsize", color="ink")
            c.arrow((COLS[j] + (0.42 if j == 0 else BW / 2), y), (x - BW / 2, y), width=0.5, color="ink")
            if st in READS:
                c.arrow((x, ye + 0.12), (x, y - BH / 2), color="muted", width=0.4, dash="dashed")
        c.arrow((COLS[2] + BW / 2, y), (COLS[3] - 0.55, y), width=0.5, color="series1")
        c.text((COLS[3] - 0.5, y), out, pos="right", size="scriptsize", color="series1")
