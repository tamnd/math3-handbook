"""F4, Chapter 5, fig:mlib-growth. Lines of Lean in mathlib3 and in Mathlib 4, from 2017 to the pin.

The data are in data/mlib-growth.csv. They were counted on server3 from blobless clones of the two repositories,
leanprover-community/mathlib (the Lean 3 library, archived) and leanprover-community/mathlib4. For each date the
program took the last commit before it on the first-parent history of the master branch and counted the .lean files
of the library and their lines with `git ls-tree -r` and `git grep -c ''`: the folder src/ of mathlib3 from
2019-07 on, the top folders of mathlib3 before that (without test/, scripts/ and docs/), and the folder Mathlib/ of
Mathlib 4. The last row is the pin of math3-lean (tag v4.36.0, commit fc4f59e5 of 2026-11-16), counted by
TestMathlib of examples/F4/mathlibstats. The band marks the port, from its start as a coordinated effort in the
autumn of 2022 to its end on 2023-07-16.
"""

import csv
import datetime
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


def year(s):
    d = datetime.date.fromisoformat(s)
    return d.year + (d.timetuple().tm_yday - 1) / 365.25


def load():
    with open(Path(__file__).parent / "data" / "mlib-growth.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = {}
    for r in rows:
        out.setdefault(r["library"], []).append((year(r["date"]), int(r["files"]), int(r["lines"]) / 1e6))
    return out


DATA = load()
M3, M4 = DATA["mathlib3"], DATA["Mathlib 4"]
assert M4[-1][1:] == (8712, 2.368060) and M3[0][0] < 2018
assert all(a[2] < b[2] for a, b in zip(M3, M3[1:], strict=False))
assert all(a[2] < b[2] for a, b in zip(M4, M4[1:], strict=False))
PORT = (year("2022-10-01"), year("2023-07-16"))

ALT = ("A plot of lines of code against the year, from 2017 to 2027. The mathlib3 curve starts near zero in 2017 and "
       "rises to about 1.08 million lines in July 2023, where it stops. The Mathlib 4 curve starts at 0.16 million "
       "in January 2023, jumps to 1.23 million by July 2023 during the port, shaded, and rises to 2.37 million "
       "lines at the pin in November 2026.")


@figure("f4-mlib-growth", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def growth(c):
    c.axes(2017, 2027, 0, 2.5, xlabel=r"\text{year}", ylabel="", xticks=list(range(2017, 2028, 2)),
           xticklabels=[str(y) for y in range(2017, 2028, 2)], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
           yticklabels=["0", "0.5", "1", "1.5", "2", "2.5"], grid=True, origin=(2017, 0), zero="", over=0.15)
    c.text((2017, 2.75), "million lines", pos="right", size="footnotesize")
    c.polygon([(PORT[0], 0), (PORT[1], 0), (PORT[1], 2.5), (PORT[0], 2.5)], fill=tint("muted", 0.85), color="white",
              width=0.1)
    c.text(((PORT[0] + PORT[1]) / 2, 2.4), "port", size="scriptsize", color="muted")
    c.polyline([(y, v) for y, _, v in M3], color="ink", width=1.0)
    c.polyline([(y, v) for y, _, v in M4], color="accent", width=1.2)
    for y, _, v in M3:
        c.point((y, v), color="ink", r=1.3)
    for y, _, v in M4:
        c.point((y, v), color="accent", r=1.3)
    c.text((M3[-1][0] - 0.1, M3[-1][2] + 0.25), "mathlib3", pos="left", size="scriptsize")
    c.text((2024.6, 1.8), "Mathlib 4", pos="left", size="scriptsize", color="accent")
    c.text((M4[-1][0], M4[-1][2]), f"{M4[-1][1]} files", pos="below right", size="scriptsize", color="accent")
