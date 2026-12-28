"""C9, Chapter 5, fig:rsac-bleichenbacher. The width of the set M_i of Bleichenbacher's attack against the queries.

The table below is the output of ExampleBleichenbacher in examples/C9/rsa/bleichenbacher_test.go: one run on a toy
key of 256 bits with a fixed seed. Each row is (queries so far, log2 of the number of integers in M_i), for i = 0, 1,
2, 3, then every tenth i, and the last i = 222. The test of the package checks the numbers against a new run.
"""

from mhb.figlib import figure, style

ROWS = [
    (0, 240.0), (61048, 224.7), (198890, 222.0), (198942, 219.9), (199367, 212.1), (199629, 202.0),
    (199843, 191.7), (200047, 181.6), (200208, 171.1), (200505, 162.0), (200723, 150.9), (200937, 141.0),
    (201386, 130.4), (201539, 121.4), (201778, 110.9), (202139, 101.4), (202377, 92.1), (202632, 81.6),
    (202938, 72.1), (203386, 62.1), (203597, 51.2), (203972, 41.3), (204618, 31.4), (204889, 21.1),
    (205178, 12.0), (205447, 2.0), (205503, 0.0),
]
assert all(a[0] < b[0] and a[1] > b[1] for a, b in zip(ROWS, ROWS[1:]))
assert ROWS[0] == (0, 240.0) and ROWS[-1] == (205503, 0.0)
S1, S2 = ROWS[1][0], ROWS[2][0]
assert (S1, S2) == (61048, 198890)

ALT = ("Two panels of the width of the set of possible numbers, in bits, against the number of queries. Left: the "
       "whole run. The width is 240 bits up to 61048 queries, then 224.7 bits up to 198890 queries, then 222 bits, "
       "and it falls to 0 in an almost vertical line at about 200000 to 205503 queries. Right: the last part, from "
       "198890 to 205503 queries. The dots fall almost on a straight line from 222 bits to 0 bits.")


@figure("c9-rsac-bleichenbacher", size=(5.3, 2.3), panels=2, aspect="auto", alt=ALT)
def bleichenbacher(a, b):
    # queries in thousands
    a.axes(0, 215, 0, 260, xlabel=r"\text{queries}/10^3", ylabel=r"\text{bits}", xticks=(0, 50, 100, 150, 200),
           yticks=(0, 60, 120, 180, 240), origin=(0, 0), zero="", over=0.3)
    # M_i changes only when a new factor is found: a step function
    for (q0, w0), (q1, w1) in zip(ROWS, ROWS[1:]):
        a.segment((q0 / 1000, w0), (q1 / 1000, w0), color="series1", width=style.CTRL)
        a.segment((q1 / 1000, w0), (q1 / 1000, w1), color="series1", width=style.CTRL)
    for (q, w), name, pos in ((ROWS[1], "s_1", "above right"), (ROWS[2], "s_2", "above left")):
        a.point((q / 1000, w), color="series1", r=1.8)
        a.label((q / 1000, w), f"${name}$", pos=pos, size="scriptsize", gap=4)
    a.caption = "the whole run"
    b.axes(198.5, 206, 0, 260, xlabel=r"\text{queries}/10^3", ylabel=r"\text{bits}", xticks=(199, 201, 203, 205),
           yticks=(0, 60, 120, 180, 240), origin=(198.5, 0), zero="", over=0.3)
    tail = ROWS[2:]
    for (q0, w0), (q1, w1) in zip(tail, tail[1:]):
        b.segment((q0 / 1000, w0), (q1 / 1000, w1), color="series1", width=style.CTRL)
    for q, w in tail:
        b.point((q / 1000, w), color="series1", r=1.4)
    b.label((198.89, 222.0), "$s_2$", pos="above right", size="scriptsize", gap=4)
    b.caption = "the last queries"
