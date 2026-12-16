"""F3, Chapter 8, fig:cof-gch-table. The powers κ^λ under GCH, for κ and λ among ℵ_0, ℵ_1, ℵ_2, ℵ_ω and ℵ_{ω+1}.

The program applies prop:cof-gch-powers: κ^λ = κ when λ < cf κ, κ^λ = κ^+ when cf κ ≤ λ < κ, and κ^λ = λ^+ when
κ ≤ λ. The only cell where cf κ < κ matters is κ = ℵ_ω, λ = ℵ_0, ℵ_1, ℵ_2: there κ^λ = ℵ_{ω+1}.
"""

from mhb.figlib import FULL, figure, tint

ORDER = ["0", "1", "2", "w", "w+1"]
CF = {"0": "0", "1": "1", "2": "2", "w": "0", "w+1": "w+1"}
SUCC = {"0": "1", "1": "2", "2": "3", "w": "w+1", "w+1": "w+2"}
TEX = {"0": "0", "1": "1", "2": "2", "3": "3", "w": r"\omega", "w+1": r"\omega+1", "w+2": r"\omega+2"}


def lt(a, b):
    return ORDER.index(a) < ORDER.index(b)


def power(k, l):
    if lt(l, CF[k]):
        return k
    if lt(l, k):
        return SUCC[k]
    return SUCC[l]


TABLE = {(k, l): power(k, l) for k in ORDER for l in ORDER}
assert TABLE[("w", "0")] == "w+1" and TABLE[("1", "0")] == "1" and TABLE[("0", "0")] == "1"
assert TABLE[("w+1", "w")] == "w+1" and TABLE[("2", "w")] == "w+1"

ALT = ("A five by five table. Rows are kappa, columns are lambda, both aleph 0, aleph 1, aleph 2, aleph omega, aleph "
       "omega plus 1. Each cell is the index of kappa to the lambda under GCH. Below the diagonal the cell is kappa "
       "itself, except in the row aleph omega, where it is aleph omega plus 1; these cells are shaded. On and above "
       "the diagonal the cell is the successor of lambda.")


@figure("f3-cof-gch-table", size=(FULL * 0.7, 2.6), alt=ALT)
def gch_table(c):
    w, h = 0.95, 0.4
    c.label((-0.5, 0.35), r"\kappa \backslash \lambda", pos="center", size="scriptsize")
    for j, l in enumerate(ORDER):
        c.label((w * j + w / 2, 0.35), rf"\aleph_{{{TEX[l]}}}", pos="center", size="scriptsize")
    for i, k in enumerate(ORDER):
        y = -h * i
        c.label((-0.5, y), rf"\aleph_{{{TEX[k]}}}", pos="center", size="scriptsize")
        for j, l in enumerate(ORDER):
            v = TABLE[(k, l)]
            if k == "w" and lt(l, k):
                c.rounded_rect(w * j + 0.05, y - h / 2 + 0.03, w * (j + 1) - 0.05, y + h / 2 - 0.03, 0.05,
                               color="accent", width=0.4, fill=tint("accent", 0.85))
            c.label((w * j + w / 2, y), rf"\aleph_{{{TEX[v]}}}", pos="center", size="scriptsize")
    c.polyline([(0, 0.2), (5 * w, 0.2)], color="muted", width=0.5)
    c.polyline([(-0.05, 0.55), (-0.05, -h * 4.5)], color="muted", width=0.5)
