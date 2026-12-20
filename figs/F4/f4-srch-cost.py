"""F4, Chapter 6, fig:srch-cost. The time to check a file with one exact? against the size of its imports.

Measured on server3 on 2026-12-15 (Lean and Mathlib v4.36.0, the shared server under a load of about 20). For each
import, two files were checked twice each with lake env lean, one after the other: a file with the import only, and
a file with the import and the goal (a b c : ℕ) (h : a ≤ b) : a + c ≤ b + c closed by exact?. The table below gives
the faster of the two runs, in seconds of wall time. The number of modules is the size of the import closure, read
from env.header.moduleData of a file that imports Mathlib.

  import                                                 modules  import only  with exact?
  Mathlib.Order.Basic                                       1509        6.09        11.08
  Mathlib.Data.Nat.Prime.Defs                               2209       12.50        20.30
  Mathlib.Basic.Real.Basic                                  2470       13.66        26.69
  Mathlib.LinearAlgebra.FiniteDimensional.Lemmas            3347       14.76        36.20
  Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic     3652       14.81        49.32
  Mathlib                                                  11125       24.61        97.99
"""

from mhb.figlib import FULL, figure, style

DATA = [("Order.Basic", 1509, 6.09, 11.08), ("Nat.Prime.Defs", 2209, 12.50, 20.30),
        ("Real.Basic", 2470, 13.66, 26.69), ("FiniteDimensional", 3347, 14.76, 36.20),
        ("Trigonometric", 3652, 14.81, 49.32), ("Mathlib", 11125, 24.61, 97.99)]
assert all(s > b for _, _, b, s in DATA)

ALT = ("A plot with the number of imported modules, from 0 to 12 thousand, across and the time in seconds, from 0 to "
       "100, up. Hollow dots give the time of a file with the import only: 6 seconds at 1.5 thousand modules, rising "
       "to 25 seconds at 11.1 thousand. Filled dots give the time of the same file with one exact?: 11 seconds at 1.5 "
       "thousand modules, 49 seconds at 3.7 thousand, and 98 seconds for all of Mathlib. The gap between the two "
       "rows grows with the imports.")


@figure("f4-srch-cost", size=(FULL * 0.85, 2.2), aspect="auto", alt=ALT)
def cost(c):
    c.axes(0, 12, 0, 100, xlabel="", ylabel="", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 25, 50, 75, 100],
           grid=True, zero="", over=0.3)
    c.text((12.3, -12), "imported modules (thousands)", pos="left", size="footnotesize")
    c.text((0.1, 108), "seconds", pos="right", size="footnotesize")
    pts_b = [(m / 1000, b) for _, m, b, _ in DATA]
    pts_s = [(m / 1000, s) for _, m, _, s in DATA]
    c.polyline(pts_b, color="muted", width=style.CTRL)
    c.polyline(pts_s, color="accent", width=style.CTRL)
    for p in pts_b:
        c.point(p, color="ink", hollow=True, r=1.8)
    for p in pts_s:
        c.point(p, color="accent", r=1.8)
    c.text((11.1, 97.99), r"\texttt{Mathlib}", pos="above left", size="footnotesize")
    c.text((3.75, 49.32), "with " + r"\texttt{exact?}", pos="above left", size="footnotesize", color="accent")
    c.text((6.0, 17), "import only", pos="above", size="footnotesize", color="muted")
