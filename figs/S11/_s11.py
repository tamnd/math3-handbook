"""Helpers for the figures of S11 Expressions and Equations.

Each helper gives a piece of TikZ code in the colours of the book (ink, muted, accent). The figure programs of the
volume add the pieces together in their function tikz(). All sizes are in centimetres. The helpers compute every
position from the numbers of the mathematics, so that a picture always agrees with its equation.

Shapes carry the meaning, so that a figure reads in grey: an unknown is a box with its letter, a unit is a small
square, a negative tile is white with a dashed edge and a minus sign.
"""

from __future__ import annotations

import math
from fractions import Fraction

# fixed line weights in points: curves and graphs, arrows, construction lines (thin grey)
CURVE, VECTOR, CONSTR = 1.2, 0.8, 0.4

# ---------------------------------------------------------------------------------------------------- numbers


def num(v) -> str:
    """A number as TeX: integers as they are, a Fraction as \\frac, a float with at most 2 decimals."""
    if isinstance(v, Fraction):
        if v.denominator == 1:
            return num(v.numerator)
        s = "-" if v < 0 else ""
        return f"{s}\\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return num(int(round(v)))
        return f"{v:.2f}".rstrip("0").rstrip(".")
    return str(v)


def lin(a, b, x: str = "x") -> str:
    """The linear expression a x + b as TeX: 3x + 5, x - 2, -x, 7."""
    a, b = Fraction(a), Fraction(b)
    parts = ""
    if a != 0:
        if a == 1:
            parts = x
        elif a == -1:
            parts = "-" + x
        else:
            parts = num(a) + x
    if b != 0:
        if parts:
            parts += (" + " if b > 0 else " - ") + num(abs(b))
        else:
            parts = num(b)
    return parts or "0"


# ---------------------------------------------------------------------------------------------------- items

XW, XH = 0.62, 0.62      # an unknown on a balance: a box
UW = 0.3                 # a unit weight on a balance: a small square


def xbox(cx: float, cy: float, letter: str = "x", crossed: bool = False, w: float = XW, h: float = XH) -> str:
    """A box that holds an unknown number, with its letter. The centre of its base is (cx, cy)."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy, cy + h
    style = "draw=muted, dashed, fill=white" if crossed else "draw=ink, fill=accent!25"
    out = f"\\filldraw[{style}, line width=0.5pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
    out += f"\\node[{'muted' if crossed else 'ink'}] at ({cx:.3f},{cy + h / 2:.3f}) {{${letter}$}};\n"
    if crossed:
        out += cross(cx, cy + h / 2, min(w, h) * 0.42)
    return out


def unit(cx: float, cy: float, crossed: bool = False, s: float = UW) -> str:
    """A unit weight: a small square. The centre of its base is (cx, cy)."""
    style = "draw=muted, dashed, fill=white" if crossed else "draw=ink, fill=muted!45"
    out = f"\\filldraw[{style}, line width=0.4pt] ({cx - s / 2:.3f},{cy:.3f}) rectangle ({cx + s / 2:.3f},{cy + s:.3f});\n"
    if crossed:
        out += cross(cx, cy + s / 2, s * 0.42)
    return out


def cross(cx: float, cy: float, r: float) -> str:
    return (f"\\draw[ink, line width=0.8pt] ({cx - r:.3f},{cy - r:.3f}) -- ({cx + r:.3f},{cy + r:.3f}) "
            f"({cx - r:.3f},{cy + r:.3f}) -- ({cx + r:.3f},{cy - r:.3f});\n")


def pile(cx: float, base: float, items: list[str], width: float, letter: str = "x") -> str:
    """Items on a flat floor at height `base`, centred at cx, in rows no wider than `width`. An item is "x", "1",
    "x/" (a crossed unknown) or "1/" (a crossed unit). The unknowns sit in the lower rows, the units above them."""
    xs = [it for it in items if it.startswith("x")]
    us = [it for it in items if it.startswith("1")]
    out, y = "", base
    gap = 0.08
    for group, w, h in ((xs, XW, XH), (us, UW, UW)):
        if not group:
            continue
        per = max(1, int((width + gap) // (w + gap)))
        for r in range(0, len(group), per):
            row = group[r:r + per]
            total = len(row) * w + (len(row) - 1) * gap
            x = cx - total / 2 + w / 2
            for it in row:
                out += xbox(x, y, letter, it.endswith("/")) if w == XW else unit(x, y, it.endswith("/"))
                x += w + gap
            y += h + gap
    return out


def items(a: int, b: int, cross_x: int = 0, cross_u: int = 0) -> list[str]:
    """The items of a pan that holds a x + b: a unknowns and b units, of which the first ones are crossed out."""
    return ["x/" if i < cross_x else "x" for i in range(a)] + ["1/" if i < cross_u else "1" for i in range(b)]


# ---------------------------------------------------------------------------------------------------- the balance


def balance(left: list[str], right: list[str], tilt: float = 0.0, letter: str = "x", label_left: str = "",
            label_right: str = "", half: float = 2.2, pan: float = 2.6, ox: float = 0.0) -> str:
    """A balance scale with a flat pan on a post at each end of its beam, and the items standing on the pans.
    `tilt` > 0 lowers the left pan (degrees). The labels are TeX math printed under the pans. `ox` moves the
    whole scale to the right."""
    H = 1.5                       # the height of the pivot
    post = 0.45                   # from the end of the beam up to a pan
    t = math.radians(tilt)
    lx, ly = ox - half * math.cos(t), H + half * math.sin(-t)
    rx, ry = ox + half * math.cos(t), H + half * math.sin(t)
    out = f"% balance\n\\fill[muted!30] ({ox - 1.0:.3f},-0.12) rectangle ({ox + 1.0:.3f},0);\n"
    out += f"\\filldraw[draw=ink, fill=muted!15, line width=0.6pt] ({ox - 0.5:.3f},0) -- ({ox:.3f},{H:.3f}) -- ({ox + 0.5:.3f},0) -- cycle;\n"
    out += f"\\draw[ink, line width=1.8pt] ({lx:.3f},{ly:.3f}) -- ({rx:.3f},{ry:.3f});\n"
    out += f"\\fill[ink] ({ox:.3f},{H:.3f}) circle (0.08);\n"
    for (ex, ey, its, lab) in ((lx, ly, left, label_left), (rx, ry, right, label_right)):
        fy = ey + post
        out += f"\\draw[ink, line width=1.2pt] ({ex:.3f},{ey:.3f}) -- ({ex:.3f},{fy:.3f});\n"
        out += f"\\filldraw[draw=ink, fill=muted!20, line width=0.6pt] ({ex - pan / 2:.3f},{fy:.3f}) rectangle ({ex + pan / 2:.3f},{fy + 0.1:.3f});\n"
        out += pile(ex, fy + 0.1, its, pan - 0.2, letter)
        if lab:
            out += f"\\node[ink, below] at ({ex:.3f},-0.05) {{${lab}$}};\n"
    return out


def balance_eq(a: int, b: int, c: int, d: int, letter: str = "x", value=None, show: bool = True,
               cross_left=(0, 0), cross_right=(0, 0), ox: float = 0.0, half: float = 2.2, pan: float = 2.6) -> str:
    """The balance of the equation a x + b = c x + d. When `value` is given, the beam tilts toward the heavier side
    for that value of x; without it the scale is level, as an equation says. `show` prints the two sides under the
    pans."""
    tilt = 0.0
    if value is not None:
        diff = (a - c) * value + (b - d)
        tilt = max(-8.0, min(8.0, 2.0 * diff)) if diff else 0.0
    return balance(items(a, b, *cross_left), items(c, d, *cross_right), tilt, letter,
                   lin(a, b, letter) if show else "", lin(c, d, letter) if show else "", half, pan, ox)


# ---------------------------------------------------------------------------------------------------- bar models


def bar(x: float, y: float, segs: list[tuple], h: float = 0.6, scale: float = 0.25) -> tuple[str, float]:
    """One bar of a bar model. Each segment is (value, label, style): value fixes the length (times `scale`), label
    is TeX math or "", style is "x" (an unknown, accent tint), "n" (a known part, grey), "e" (empty, dashed) or
    "w" (white). Gives the TikZ code and the x where the bar ends."""
    fills = {"x": "accent!22", "n": "muted!25", "e": "white", "w": "white"}
    out = ""
    for value, label, style in segs:
        w = float(value) * scale
        dash = ", dashed" if style == "e" else ""
        out += f"\\filldraw[draw=ink, fill={fills[style]}, line width=0.5pt{dash}] ({x:.3f},{y:.3f}) rectangle ({x + w:.3f},{y + h:.3f});\n"
        if label:
            out += f"\\node[ink] at ({x + w / 2:.3f},{y + h / 2:.3f}) {{${label}$}};\n"
        x += w
    return out, x


def span(x0: float, x1: float, y: float, label: str, above: bool = True) -> str:
    """A dimension line from x0 to x1 at height y with a label: the total of a part of a bar."""
    tick = 0.12
    pos = "above" if above else "below"
    return (f"\\draw[ink, line width=0.5pt] ({x0:.3f},{y - tick:.3f}) -- ({x0:.3f},{y + tick:.3f}) "
            f"({x1:.3f},{y - tick:.3f}) -- ({x1:.3f},{y + tick:.3f});\n"
            f"\\draw[ink, line width=0.5pt, {{Stealth[length=4pt]}}-{{Stealth[length=4pt]}}] ({x0:.3f},{y:.3f}) -- ({x1:.3f},{y:.3f});\n"
            f"\\node[ink, {pos}=1pt, fill=white, inner sep=1pt] at ({(x0 + x1) / 2:.3f},{y:.3f}) {{${label}$}};\n")


def text(x: float, y: float, s: str, anchor: str = "center", color: str = "ink", size: str = "") -> str:
    """A label: words, with TeX math inside $...$."""
    sz = f", font={size}" if size else ""
    return f"\\node[{color}, anchor={anchor}{sz}] at ({x:.3f},{y:.3f}) {{{s}}};\n"


# ---------------------------------------------------------------------------------------------------- algebra tiles

TU = 0.42        # the side of a unit tile
TX = 1.45        # the long side of an x tile: not a whole number of units, because x is any number


def tile(x: float, y: float, kind: str, letter: str = "x", vertical: bool = True) -> tuple[str, float, float]:
    """One algebra tile with its lower left corner at (x, y). kind is "x", "-x", "1", "-1", "xx" or "-xx" (the
    square x^2). Gives the code, the width and the height."""
    neg = kind.startswith("-")
    k = kind.lstrip("-")
    if k == "x":
        w, h = (TU, TX) if vertical else (TX, TU)
        fill, lab = "accent!30", letter
    elif k == "xx":
        w = h = TX
        fill, lab = "accent!55", letter + "^2"
    else:
        w = h = TU
        fill, lab = "muted!45", ""
    style = "draw=ink, dashed, fill=white" if neg else f"draw=ink, fill={fill}"
    out = f"\\filldraw[{style}, line width=0.5pt] ({x:.3f},{y:.3f}) rectangle ({x + w:.3f},{y + h:.3f});\n"
    if k != "1":
        s = ("-" if neg else "") + lab
        if neg and k == "x" and w < h:
            s = "\\scriptstyle " + s      # a narrow tile: keep -x inside the dashed border
        out += f"\\node[ink, font=\\small] at ({x + w / 2:.3f},{y + h / 2:.3f}) {{${s}$}};\n"
    elif neg:
        out += f"\\node[ink, font=\\small] at ({x + w / 2:.3f},{y + h / 2:.3f}) {{$-$}};\n"
    return out, w, h


def tiles(x: float, y: float, kinds: list[str], letter: str = "x", gap: float = 0.1, per_row: int = 0,
          vertical: bool = True) -> tuple[str, float, float]:
    """A row of tiles, lower left at (x, y). The unit tiles stack in columns of up to 3 when per_row is 0, so a
    long row stays short. Gives the code, the width and the height used."""
    out, cx, top = "", x, 0.0
    units = [k for k in kinds if k.lstrip("-") == "1"]
    others = [k for k in kinds if k.lstrip("-") != "1"]
    for k in others:
        c, w, h = tile(cx, y, k, letter, vertical)
        out += c
        cx += w + gap
        top = max(top, h)
    col = per_row or 3
    for i in range(0, len(units), col):
        for j, k in enumerate(units[i:i + col]):
            c, w, h = tile(cx, y + j * (TU + gap), k, letter)
            out += c
            top = max(top, (j + 1) * (TU + gap) - gap)
        cx += TU + gap
    return out, cx - x - gap, top


def loop(x0: float, y0: float, x1: float, y1: float, label: str = "") -> str:
    """A rounded frame round a group of tiles, with an optional label above it."""
    out = f"\\draw[accent, line width=0.8pt, rounded corners=6pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
    if label:
        out += f"\\node[ink, above] at ({(x0 + x1) / 2:.3f},{y1:.3f}) {{{label}}};\n"
    return out


# ---------------------------------------------------------------------------------------------------- area models


def area(x: float, y: float, cols: list[tuple], rows: list[tuple], cells: list[list[str]] | None = None,
         fills: list[list[str]] | None = None) -> str:
    """A rectangle cut into cells. cols and rows are lists of (length in cm, TeX label of the side). The labels of
    the columns go above, those of the rows to the left. cells[i][j] is the TeX label of the cell in row i (from
    the top) and column j; fills gives its fill colour."""
    out = ""
    W = sum(c[0] for c in cols)
    Ht = sum(r[0] for r in rows)
    top = y + Ht
    cy = top
    for i, (rh, rl) in enumerate(rows):
        cx = x
        for j, (cw, cl) in enumerate(cols):
            fill = fills[i][j] if fills else "accent!12"
            out += f"\\filldraw[draw=ink, fill={fill}, line width=0.6pt] ({cx:.3f},{cy - rh:.3f}) rectangle ({cx + cw:.3f},{cy:.3f});\n"
            if cells and cells[i][j]:
                out += f"\\node[ink] at ({cx + cw / 2:.3f},{cy - rh / 2:.3f}) {{${cells[i][j]}$}};\n"
            cx += cw
        out += f"\\node[ink, left] at ({x - 0.05:.3f},{cy - rh / 2:.3f}) {{${rl}$}};\n"
        cy -= rh
    cx = x
    for cw, cl in cols:
        out += f"\\node[ink, above] at ({cx + cw / 2:.3f},{top + 0.02:.3f}) {{${cl}$}};\n"
        cx += cw
    return out


# ---------------------------------------------------------------------------------------------------- number lines


def numberline(lo: float, hi: float, y: float = 0.0, unit_cm: float = 0.6, step: float = 1, label_every: float = 1,
               x0: float = 0.0, arrows: bool = True) -> str:
    """A number line from lo to hi with ticks at each step and labels at each multiple of label_every. The point
    with the number v sits at x0 + (v - lo) * unit_cm."""
    X = lambda v: x0 + (v - lo) * unit_cm
    ext = 0.35
    tip = "-{Stealth[length=5pt]}" if arrows else ""
    out = f"\\draw[ink, line width=0.6pt, {'{Stealth[length=5pt]}' if arrows else ''}{tip}] ({X(lo) - ext:.3f},{y:.3f}) -- ({X(hi) + ext:.3f},{y:.3f});\n"
    v = lo
    k = 0
    while v <= hi + 1e-9:
        out += f"\\draw[ink, line width=0.5pt] ({X(v):.3f},{y - 0.09:.3f}) -- ({X(v):.3f},{y + 0.09:.3f});\n"
        if abs(v / label_every - round(v / label_every)) < 1e-9:
            out += f"\\node[ink, below, font=\\small] at ({X(v):.3f},{y - 0.1:.3f}) {{${num(v if v != int(v) else int(v))}$}};\n"
        k += 1
        v = lo + k * step
    return out


def nl_x(v: float, lo: float, unit_cm: float = 0.6, x0: float = 0.0) -> float:
    return x0 + (v - lo) * unit_cm


def dot(x: float, y: float, closed: bool, r: float = 0.09) -> str:
    """A closed dot (the end belongs to the set) or an open dot (it does not)."""
    fill = "ink" if closed else "white"
    return f"\\filldraw[draw=ink, fill={fill}, line width=0.8pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def ray(lo: float, hi: float, start: float, closed: bool, right: bool = True, y: float = 0.0,
        unit_cm: float = 0.6, x0: float = 0.0) -> str:
    """The solution set of x > start (right) or x < start (left) on a number line from lo to hi, drawn as a thick
    line in the accent colour that runs off the end of the line, with an open or a closed dot at start."""
    X = lambda v: x0 + (v - lo) * unit_cm
    end = X(hi) + 0.35 if right else X(lo) - 0.35
    out = f"\\draw[accent, line width=2.2pt, -{{Stealth[length=7pt]}}] ({X(start):.3f},{y:.3f}) -- ({end:.3f},{y:.3f});\n"
    return out + dot(X(start), y, closed)


def segment(lo: float, hi: float, a: float, b: float, closed_a: bool, closed_b: bool, y: float = 0.0,
            unit_cm: float = 0.6, x0: float = 0.0) -> str:
    """The numbers between a and b on a number line from lo to hi."""
    X = lambda v: x0 + (v - lo) * unit_cm
    out = f"\\draw[accent, line width=2.2pt] ({X(a):.3f},{y:.3f}) -- ({X(b):.3f},{y:.3f});\n"
    return out + dot(X(a), y, closed_a) + dot(X(b), y, closed_b)


# ---------------------------------------------------------------------------------------------------- tables


def table(x: float, y: float, rows: list[list[str]], colw: list[float] | float = 1.0, rowh: float = 0.55,
          shade: set[tuple[int, int]] | None = None, head_col: bool = True, mark: set[tuple[int, int]] | None = None) -> str:
    """A table of values drawn with thin rules. rows[i][j] is TeX math (without $) or words in braces. The first
    column holds the names of the rows when head_col is True. Cells in `shade` get a tint; cells in `mark` get a
    frame in the accent colour. (x, y) is the upper left corner."""
    n = max(len(r) for r in rows)
    ws = colw if isinstance(colw, list) else [colw] * n
    out = ""
    yy = y
    for i, r in enumerate(rows):
        xx = x
        for j in range(n):
            w = ws[j]
            cell = r[j] if j < len(r) else ""
            fill = "muted!12" if (head_col and j == 0) else "white"
            if shade and (i, j) in shade:
                fill = "accent!18"
            out += f"\\filldraw[draw=muted, fill={fill}, line width=0.4pt] ({xx:.3f},{yy - rowh:.3f}) rectangle ({xx + w:.3f},{yy:.3f});\n"
            if cell != "":
                body = cell[1:-1] if cell.startswith("{") and cell.endswith("}") else f"${cell}$"
                out += f"\\node[ink, font=\\small] at ({xx + w / 2:.3f},{yy - rowh / 2:.3f}) {{{body}}};\n"
            if mark and (i, j) in mark:
                out += f"\\draw[accent, line width=1.2pt] ({xx + 0.03:.3f},{yy - rowh + 0.03:.3f}) rectangle ({xx + w - 0.03:.3f},{yy - 0.03:.3f});\n"
            xx += w
        yy -= rowh
    return out


def value_table(exprs: list[tuple[str, object]], xs: list, letter: str = "x", colw: float = 0.85, first: float = 1.9,
                shade_equal: bool = False, mark_equal: bool = False, x: float = 0.0, y: float = 0.0) -> tuple[str, list]:
    """A table of values: the first row is the letter and the values in xs, then one row for each (TeX, function)
    in exprs, computed here. With shade_equal, the columns where all rows agree get a tint; with mark_equal they get
    a frame. Gives the code and the computed rows of values."""
    vals = [[f(v) for v in xs] for _, f in exprs]
    rows = [[letter] + [num(v) for v in xs]] + [[t] + [num(v) for v in r] for (t, _), r in zip(exprs, vals)]
    eq_cols = {j + 1 for j in range(len(xs)) if len({Fraction(r[j]) if not isinstance(r[j], float) else r[j] for r in vals}) == 1}
    shade = {(i, j) for i in range(1, len(rows)) for j in eq_cols} if shade_equal else None
    mark = {(i, j) for i in range(1, len(rows)) for j in eq_cols} if mark_equal else None
    return table(x, y, rows, [first] + [colw] * len(xs), shade=shade, mark=mark), vals


# ---------------------------------------------------------------------------------------------------- machines


def machine_box(cx: float, cy: float, op: str, w: float = 1.35, h: float = 0.95, back: bool = False) -> str:
    """One machine centred at (cx, cy): a body with a funnel that takes the number in on the left, a chute that
    lets it out on the right, a dial on top and two feet. The operation is printed on the body. A machine of the
    back row (it undoes a step) is white and dashed, and takes its number in on the right."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    body = "draw=ink, dashed, fill=white" if back else "draw=ink, fill=accent!14"
    out = f"\\filldraw[{body}, line width={VECTOR}pt, rounded corners=3pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
    fin, fout = (x1, x0) if back else (x0, x1)
    s = 1 if back else -1                      # the funnel opens to the side the number comes from
    out += (f"\\filldraw[draw=ink, fill=muted!25, line width=0.6pt] ({fin:.3f},{cy - 0.13:.3f}) -- ({fin + s * 0.22:.3f},{cy - 0.26:.3f}) "
            f"-- ({fin + s * 0.22:.3f},{cy + 0.26:.3f}) -- ({fin:.3f},{cy + 0.13:.3f}) -- cycle;\n")
    out += (f"\\filldraw[draw=ink, fill=muted!25, line width=0.6pt] ({fout:.3f},{cy - 0.1:.3f}) rectangle "
            f"({fout - s * 0.16:.3f},{cy + 0.1:.3f});\n")
    out += f"\\filldraw[draw=ink, fill=white, line width=0.5pt] ({cx:.3f},{y1 + 0.13:.3f}) circle (0.11);\n"
    out += f"\\draw[ink, line width=0.5pt] ({cx:.3f},{y1:.3f}) -- ({cx:.3f},{y1 + 0.02:.3f}) ({cx:.3f},{y1 + 0.13:.3f}) -- ({cx + 0.07:.3f},{y1 + 0.19:.3f});\n"
    for fx in (x0 + 0.22, x1 - 0.22):
        out += f"\\fill[ink] ({fx - 0.09:.3f},{y0 - 0.12:.3f}) rectangle ({fx + 0.09:.3f},{y0:.3f});\n"
    out += f"\\node[ink, font=\\large] at ({cx:.3f},{cy:.3f}) {{${op}$}};\n"
    return out


def machine(x: float, y: float, steps: list[str], start: str, end: str, back: list[str] | None = None,
            bstart: str = "", bend: str = "", w: float = 1.35, gap: float = 1.0) -> str:
    """A row of machines: start, then a machine for each step (TeX), then end, joined by belts with arrows from
    left to right. With `back`, a second row under it runs from right to left with the machines that undo the
    steps (bend is printed at the left end of that row, bstart at its right end)."""
    out = ""
    arrow = f"ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}"
    cx = x
    out += f"\\node[ink, anchor=east, font=\\large] at ({cx:.3f},{y:.3f}) {{${start}$}};\n"
    for s in steps:
        out += f"\\draw[{arrow}] ({cx + 0.05:.3f},{y:.3f}) -- ({cx + gap - 0.25:.3f},{y:.3f});\n"
        cx += gap
        out += machine_box(cx + w / 2, y, s, w)
        cx += w
    out += f"\\draw[{arrow}] ({cx + 0.2:.3f},{y:.3f}) -- ({cx + gap:.3f},{y:.3f});\n"
    out += f"\\node[ink, anchor=west, font=\\large] at ({cx + gap + 0.02:.3f},{y:.3f}) {{${end}$}};\n"
    if back:
        yb = y - 1.75
        larrow = f"ink, line width={VECTOR}pt, {{Stealth[length=5pt]}}-"
        cx = x
        out += f"\\node[ink, anchor=east, font=\\large] at ({cx:.3f},{yb:.3f}) {{${bend}$}};\n"
        for s in reversed(back):
            out += f"\\draw[{larrow}] ({cx + 0.05:.3f},{yb:.3f}) -- ({cx + gap - 0.2:.3f},{yb:.3f});\n"
            cx += gap
            out += machine_box(cx + w / 2, yb, s, w, back=True)
            cx += w
        out += f"\\draw[{larrow}] ({cx + 0.25:.3f},{yb:.3f}) -- ({cx + gap:.3f},{yb:.3f});\n"
        out += f"\\node[ink, anchor=west, font=\\large] at ({cx + gap + 0.02:.3f},{yb:.3f}) {{${bstart}$}};\n"
    return out


def machine_width(n_steps: int, w: float = 1.35, gap: float = 1.0) -> float:
    """The length of a row of machines from the start to the tip of the last arrow (without the end label)."""
    return n_steps * (w + gap) + gap


# ---------------------------------------------------------------------------------------------------- panels


def panels(items: list[tuple], gap: float = 0.9, ycap: float = -0.55, start: str = "a") -> str:
    """A process as a row of panels (a), (b), (c). Each item is (tikz code drawn with its lower left near (0, 0),
    width, caption): the panels are put side by side with `gap` between them, and the short caption goes under each
    panel at height ycap as "(a) caption". Captions are a few words or math, never a sentence."""
    out, x = "", 0.0
    for k, (code, w, cap) in enumerate(items):
        out += f"\\begin{{scope}}[shift={{({x:.3f},0)}}]\n{code}\\end{{scope}}\n"
        lab = f"({chr(ord(start) + k)})" + (f" {cap}" if cap else "")
        out += f"\\node[ink, anchor=north] at ({x + w / 2:.3f},{ycap:.3f}) {{{lab}}};\n"
        x += w + gap
    return out


# ---------------------------------------------------------------------------------------------------- graphs


def axes(x0: float, x1: float, y0: float, y1: float, sx: float = 0.5, sy: float = 0.5, xstep: float = 1,
         ystep: float = 1, xlabel_every: float = 1, ylabel_every: float = 1, grid: bool = True, letter: str = "x",
         yletter: str = "y") -> str:
    """Axes for a graph: x from x0 to x1, y from y0 to y1, with sx and sy cm for each unit. The origin of the
    picture is at the point (0, 0) of the graph."""
    out = ""
    if grid:
        v = math.ceil(x0 / xstep) * xstep
        while v <= x1 + 1e-9:
            out += f"\\draw[muted!35, line width=0.3pt] ({v * sx:.3f},{y0 * sy:.3f}) -- ({v * sx:.3f},{y1 * sy:.3f});\n"
            v += xstep
        v = math.ceil(y0 / ystep) * ystep
        while v <= y1 + 1e-9:
            out += f"\\draw[muted!35, line width=0.3pt] ({x0 * sx:.3f},{v * sy:.3f}) -- ({x1 * sx:.3f},{v * sy:.3f});\n"
            v += ystep
    out += f"\\draw[ink, line width=0.6pt, -{{Stealth[length=5pt]}}] ({x0 * sx:.3f},0) -- ({(x1 + 0.4 / sx * 0.6) * sx:.3f},0) node[right] {{${letter}$}};\n"
    out += f"\\draw[ink, line width=0.6pt, -{{Stealth[length=5pt]}}] (0,{y0 * sy:.3f}) -- (0,{(y1 + 0.4 / sy * 0.6) * sy:.3f}) node[above] {{${yletter}$}};\n"
    v = math.ceil(x0 / xlabel_every) * xlabel_every
    while v <= x1 + 1e-9:
        if abs(v) > 1e-9:
            out += f"\\node[ink, below, font=\\scriptsize] at ({v * sx:.3f},0) {{${num(int(v) if v == int(v) else v)}$}};\n"
        v += xlabel_every
    v = math.ceil(y0 / ylabel_every) * ylabel_every
    while v <= y1 + 1e-9:
        if abs(v) > 1e-9:
            out += f"\\node[ink, left, font=\\scriptsize] at (0,{v * sy:.3f}) {{${num(int(v) if v == int(v) else v)}$}};\n"
        v += ylabel_every
    out += f"\\node[ink, below left, font=\\scriptsize] at (0,0) {{$0$}};\n"
    return out


def line(a: float, b: float, x0: float, x1: float, y0: float, y1: float, sx: float = 0.5, sy: float = 0.5,
         style: str = "accent", label: str = "", at: float | None = None, pos: str = "above left") -> str:
    """The graph of y = a x + b, cut to the box [x0, x1] by [y0, y1]."""
    pts = []
    for xx in (x0, x1):
        pts.append((xx, a * xx + b))
    if a != 0:
        for yy in (y0, y1):
            xx = (yy - b) / a
            pts.append((xx, yy))
    pts = [(p, q) for p, q in pts if x0 - 1e-9 <= p <= x1 + 1e-9 and y0 - 1e-9 <= q <= y1 + 1e-9]
    pts.sort()
    (p0, q0), (p1, q1) = pts[0], pts[-1]
    out = f"\\draw[{style}, line width={CURVE}pt] ({p0 * sx:.3f},{q0 * sy:.3f}) -- ({p1 * sx:.3f},{q1 * sy:.3f});\n"
    if label:
        lx = at if at is not None else p1
        out += f"\\node[ink, {pos}, font=\\small, fill=white, inner sep=1pt] at ({lx * sx:.3f},{(a * lx + b) * sy:.3f}) {{${label}$}};\n"
    return out
