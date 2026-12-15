"""F4, Chapter 5, fig:mlib-import-depth. The number of files of Mathlib at each depth of the import graph.

The depth of a file is 0 when it imports no file of Mathlib, and else 1 more than the largest depth of the files of
Mathlib that it imports. The counts are in data/mlib-depth.csv, written by TestMathlib of examples/F4/mathlibstats
on server3 from the checkout of the pin (tag v4.36.0, commit fc4f59e5); the program checks the total of 8712 files,
the mean depth of 77.7 and the largest depth of 178. The peak at depth 7 is made of the files that import only
Mathlib.Init (depth 6), most of them tactics; a scratch script on server3 counted 109 of the 193 in Mathlib/Tactic.
The file Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean of Section 5.3 has depth 85.
"""

import csv
from pathlib import Path

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ",
       "⊢": r"\vdash", "·": r"\cdot", "≤": r"\le", "≠": r"\ne", "∑": r"\Sigma", "←": r"\leftarrow", "▸": r"\triangleright",
       "₁": r"_1", "₂": r"_2", "₃": r"_3", "ℂ": r"\mathbb{C}", "↑": r"\uparrow", "ₗ": r"_\ell",
       "⇑": r"\Uparrow", "•": r"\bullet", "∣": r"\mid", "⊆": r"\subseteq", "₀": r"_0"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s:
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "|":
            out.append(r"\textbar{}")
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\~{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"


def box(c, x, y, w, s, h=0.26, accent=False, size="footnotesize"):
    """A rounded box of width w and height h centred at (x, y) with Lean text s."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    c.text((x, y), tt(s), size=size)


def load():
    with open(Path(__file__).parent / "data" / "mlib-depth.csv", newline="", encoding="utf-8") as f:
        return [(int(r["depth"]), int(r["files"])) for r in csv.DictReader(f)]


HIST = load()
N = sum(k for _, k in HIST)
MEAN = sum(d * k for d, k in HIST) / N
assert N == 8712 and HIST[-1][0] == 178 and HIST[-1][1] > 0 and round(MEAN, 1) == 77.7
assert [d for d, _ in HIST] == list(range(179))
PEAK = max(HIST, key=lambda t: t[1])
assert PEAK == (7, 193)
LEMMAS = 85

ALT = ("A histogram with the depth from 0 to 180 across and the number of files up. A spike of 193 files sits at "
       "depth 7. After a low stretch the bars rise to a broad hill between depths 50 and 100, with about 100 to "
       "140 files at each depth, then fall, with a second small hill near depth 160, and end at depth 178. A "
       "dashed line marks the mean depth 77.7, and the bar at depth 85 is coloured.")


@figure("f4-mlib-import-depth", size=(FULL, 2.3), aspect="auto", alt=ALT)
def depth(c):
    c.axes(0, 182, 0, 200, xlabel=r"\text{depth}", ylabel="", xticks=[0, 20, 40, 60, 80, 100, 120, 140, 160, 180],
           yticks=[0, 50, 100, 150, 200], grid=True, zero="", over=4)
    c.text((0, 218), "files", pos="right", size="footnotesize")
    for d, k in HIST:
        if k:
            acc = d == LEMMAS
            c.polygon([(d - 0.45, 0), (d + 0.45, 0), (d + 0.45, k), (d - 0.45, k)],
                      fill=tint("accent", 0.35) if acc else tint("muted", 0.55),
                      color="accent" if acc else "muted", width=0.2)
    c.segment((MEAN, 0), (MEAN, 185), color="ink", width=0.6, dash="dashed")
    c.text((MEAN - 1, 192), f"mean {MEAN:.1f}", pos="left", size="scriptsize")
    c.text((PEAK[0] + 2, 168), f"{PEAK[1]} files import only " + tt("Mathlib.Init"), pos="right",
           size="scriptsize")
    k85 = dict(HIST)[LEMMAS]
    c.text((LEMMAS + 2, k85 + 14), tt("FiniteDimensional.Lemmas") + f", depth {LEMMAS}", pos="right", size="scriptsize",
           color="accent")
    c.text((178, dict(HIST)[178] + 12), "178", pos="center", size="scriptsize")
