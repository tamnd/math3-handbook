"""F4, Chapter 5, fig:mlib-opening. The top folders of Mathlib as a treemap, by number of files at the pin.

The data are in data/mlib-folders.csv, written by TestMathlib of examples/F4/mathlibstats on server3 from the Mathlib
checkout of math3-lean (tag v4.36.0, commit fc4f59e5): for each folder under Mathlib/, the number of .lean files and
of lines. The 18 folders with at least 87 files get one rectangle each, and the 15 smaller folders share one. The
program lays the rectangles out by the squarified method of Bruls, Huizing and van Wijk, so that each area is in
proportion to the number of files, and it checks the total of 8712 files.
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
    with open(Path(__file__).parent / "data" / "mlib-folders.csv", newline="", encoding="utf-8") as f:
        return [(r["folder"], int(r["files"]), int(r["lines"])) for r in csv.DictReader(f)]


ROWS = load()
assert len(ROWS) == 33 and sum(r[1] for r in ROWS) == 8712
BIG = [r for r in ROWS if r[1] >= 87]
SMALL = [r for r in ROWS if r[1] < 87]
assert len(BIG) == 18 and len(SMALL) == 15
ITEMS = [(n, k) for n, k, _ in BIG] + [(f"{len(SMALL)} other folders", sum(r[1] for r in SMALL))]
ITEMS.sort(key=lambda t: -t[1])

W, H = 5.3, 2.8


def worst(row, side):
    s = sum(row)
    return max(max(side * side * a / (s * s), s * s / (side * side * a)) for a in row)


def squarify(items, x, y, w, h):
    """Rectangles (name, x, y, w, h) with areas in proportion to the values of items, sorted largest first."""
    total = sum(v for _, v in items)
    areas = [(n, v * w * h / total) for n, v in items]
    out = []
    while areas:
        side = min(w, h)
        row = [areas[0]]
        k = 1
        while k < len(areas) and worst([a for _, a in row + [areas[k]]], side) <= worst([a for _, a in row], side):
            row.append(areas[k])
            k += 1
        s = sum(a for _, a in row)
        if w >= h:
            cw = s / h
            yy = y
            for n, a in row:
                out.append((n, x, yy, cw, a / cw))
                yy += a / cw
            x, w = x + cw, w - cw
        else:
            ch = s / w
            xx = x
            for n, a in row:
                out.append((n, xx, y + h - ch, a / ch, ch))
                xx += a / ch
            h -= ch
        areas = areas[k:]
    return out


CW = {"footnotesize": 0.066, "scriptsize": 0.058, "tiny": 0.044}
DY = {"footnotesize": 0.15, "scriptsize": 0.12, "tiny": 0.09}


def split(n):
    """The name cut before its last capital, or whole when it has no capital after the first letter."""
    ks = [i for i, ch in enumerate(n) if ch.isupper() and i > 0]
    return [n[:ks[-1]], n[ks[-1]:]] if ks else [n]


def fit(n, w, h):
    """The lines and the size of the label of a rectangle of width w and height h: the largest size that fits,
    on one line if it can, else on two lines."""
    for z in CW:
        for lines in ([n], split(n)) if "other" not in n else ([n],):
            if max(map(len, lines)) * CW[z] < w - 0.06 and (len(lines) + 1) * DY[z] < h - 0.04:
                return lines, z
    return split(n), "tiny"


RECTS = squarify(ITEMS, 0.0, 0.0, W, H)
assert abs(sum(r[3] * r[4] for r in RECTS) - W * H) < 1e-6
COUNT = dict(ITEMS)

ALT = ("A rectangle cut into 19 smaller rectangles, one for each large top folder of Mathlib, with areas in "
       "proportion to the number of files. Algebra (1400 files) and CategoryTheory (1140) are the largest, then "
       "Analysis, RingTheory, Topology and Data. LinearAlgebra (391 files) is coloured. The 15 smallest folders "
       "share one rectangle of 440 files.")


@figure("f4-mlib-opening", size=(FULL, 2.8), alt=ALT)
def opening(c):
    for n, x, y, w, h in RECTS:
        acc = n == "LinearAlgebra"
        c.rounded_rect(x + 0.015, y + 0.015, x + w - 0.015, y + h - 0.015, 0.03, color="accent" if acc else "muted",
                       width=0.5, fill=tint("accent", 0.8) if acc else tint("muted", 0.9))
        lines, size = fit(n, w, h)
        dy = DY[size]
        for i, t in enumerate(lines + [str(COUNT[n])]):
            yy = y + h / 2 + dy * (len(lines) / 2 - i)
            c.text((x + w / 2, yy), t if t.isdigit() or "other" in t else tt(t), size=size,
                   color="muted" if t.isdigit() else "ink")
