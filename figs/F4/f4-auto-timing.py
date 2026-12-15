"""F4, Chapter 7, fig:auto-timing. The time of four tactics on goals of growing size n.

Measured on server3 on 2026-12-15 with Lean and Mathlib v4.36.0, on the shared server under a load of about 20. Each
goal was elaborated three times in one file, timed with IO.monoMsNow around elabCommand; the table gives the least of
the three, in milliseconds.

  ring:      (a + b + c)^n = (c + b + a)^n over R
  linarith:  x0 < x1, ..., x(n-1) < xn  |-  x0 < xn over R
  omega:     the same chain over Z       |-  x0 + n <= xn
  grind:     the same goal as linarith
"""

import math

from mhb.figlib import FULL, figure, style

N = [2, 4, 6, 8, 10, 12, 14, 16]
DATA = {"ring": [143, 157, 414, 722, 1289, 2763, 5494, 10145],
        "linarith": [93, 99, 60, 115, 100, 133, 157, 133],
        "omega": [10, 14, 20, 22, 59, 32, 34, 90],
        "grind": [173, 206, 184, 174, 135, 220, 193, 224]}
assert 65 < DATA["ring"][-1] / DATA["ring"][0] < 75
assert all(max(v) < 250 for k, v in DATA.items() if k != "ring")
LABEL_Y = {"ring": 4.0, "grind": 2.4, "linarith": 2.16, "omega": 1.9}
COLORS = {"ring": "accent", "linarith": "ink", "omega": "muted", "grind": "ink"}

ALT = ("A plot with n from 2 to 16 across and the time in milliseconds on a logarithmic scale from 10 to 10000 up. The "
       "line of ring rises steadily from about 140 ms at n = 2 to about 10000 ms at n = 16. The lines of grind and "
       "linarith stay between 60 and 230 ms, and the line of omega stays between 10 and 90 ms.")


@figure("f4-auto-timing", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def timing(c):
    c.axes(0, 17, 1, 4.2, xlabel="", ylabel="", xticks=N, yticks=[1, 2, 3, 4],
           yticklabels=["10", "100", "1000", "10000"], grid=True, origin=(0, 1), over=0.5)
    c.text((17.3, 0.62), r"$n$", pos="left", size="footnotesize")
    c.text((0.3, 4.55), "milliseconds", pos="right", size="footnotesize")
    for name, ms in DATA.items():
        pts = [(n, math.log10(t)) for n, t in zip(N, ms)]
        col = COLORS[name]
        c.polyline(pts, color=col, width=style.CTRL, dash="dashed" if name == "grind" else "solid")
        for p in pts:
            c.point(p, color=col, r=1.5, hollow=(name == "grind"))
        c.text((16.4, LABEL_Y[name]), r"\texttt{" + name + "}", pos="right", size="footnotesize", color=col)
