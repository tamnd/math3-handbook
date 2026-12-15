"""F4, Chapter 4, fig:cls-bundled. A linear map unbundled (f and hf) and bundled (one value of V →ₗ[ℝ] W).

The three fields of the bundled box are read from the #print LinearMap output in Section 4.2, which was copied
from server3 (Lean and Mathlib v4.36.0). The program checks that the field names in the figure are those of the
printed structure, in order.
"""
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

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "04-structures-and-classes", "02-cls-subtypes.md")
with open(SEC, encoding="utf-8") as f:
    text = f.read()
block = text[text.index("structure LinearMap"):]
block = block[block.index("fields:\n") + 8:block.index("constructor:")]
FIELDS = [re.match(r"\s+\w+\.([\w']+) :", ln).group(1) for ln in block.splitlines()]
assert FIELDS == ["toFun", "map_add'", "map_smul'"], FIELDS
SHOW = {"toFun": "V → W", "map_add'": "f (x + y) = f x + f y", "map_smul'": "f (c • x) = c • f x"}

ALT = ("Left, unbundled: two separate boxes, f : V → W and hf : IsLinearMap ℝ f, joined by a dashed line. Right, "
       "bundled: one box for f : V →ₗ[ℝ] W with three fields, toFun : V → W, map_add' and map_smul', the last two "
       "with the rules for sums and scalar multiples. An arrow from the bundled box marked ⇑f leads to a function "
       "V → W.")


@figure("f4-cls-bundled", size=(FULL, 1.75), alt=ALT)
def bundled(c):
    c.text((0.95, 1.62), "unbundled", size="scriptsize", color="muted")
    box(c, 0.95, 1.2, 1.3, "f : V → W", size="scriptsize")
    box(c, 0.95, 0.55, 1.75, "hf : IsLinearMap ℝ f", size="scriptsize")
    c.segment((0.95, 1.06), (0.95, 0.69), color="muted", width=0.5, dash="dashed")
    c.text((1.0, 0.875), "about f", pos="right", size="tiny", color="muted")
    c.segment((2.05, 0.1), (2.05, 1.7), color="muted", width=0.4)
    x0, x1 = 2.3, 4.25
    c.text(((x0 + x1) / 2, 1.62), "bundled", size="scriptsize", color="muted")
    top, row = 1.45, 0.24
    bot = top - 0.3 - row * len(FIELDS) - 0.05
    c.rounded_rect(x0, bot, x1, top, 0.05, color="accent", width=0.6, fill=tint("accent", 0.9))
    c.text(((x0 + x1) / 2, top - 0.15), tt("f : V →ₗ[ℝ] W"), size="scriptsize")
    c.segment((x0, top - 0.3), (x1, top - 0.3), color="accent", width=0.4)
    for i, fld in enumerate(FIELDS):
        y = top - 0.42 - row * i
        c.text((x0 + 0.1, y), tt(fld), pos="right", size="tiny")
        c.text((x1 - 0.08, y), tt(SHOW[fld]), pos="left", size="tiny", color="muted")
    ym = (top + bot) / 2
    c.arrow((x1 + 0.05, ym), (4.75, ym), width=0.6)
    c.text(((x1 + 4.75) / 2, ym + 0.15), tt("⇑f"), size="tiny")
    c.text((4.82, ym), tt("V → W"), pos="right", size="scriptsize")
