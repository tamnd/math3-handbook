"""F4, Chapter 4, fig:cls-structure-box. F4.Frac and Rat drawn as boxes of fields, data above the line and proofs below.

The fields and their defaults are copied from #print F4.Frac and #print Rat on server3 (Lean and Mathlib
v4.36.0). The program sorts each field into data or proof by its type, and checks on many fractions that the
conditions of Rat pick exactly one pair for each rational number: the pair in lowest terms with a positive
denominator.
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

from fractions import Fraction
from math import gcd

FRAC = ("F4.Frac", [("num", "ℤ", None), ("den", "ℕ", None), ("den_pos", "0 < den", None)])
RAT = ("Rat", [("num", "ℤ", None), ("den", "ℕ", "1"), ("den_nz", "den ≠ 0", "by decide"),
               ("reduced", "num.natAbs.Coprime den", "by decide")])


def is_proof(ty):
    return any(s in ty for s in ("<", "≠", "Coprime"))


for name, fields in (FRAC, RAT):
    kinds = [is_proof(t) for _, t, _ in fields]
    assert kinds == sorted(kinds), name
assert [f for f, t, _ in RAT[1] if is_proof(t)] == ["den_nz", "reduced"]


def rat_ok(num, den):
    return den != 0 and gcd(abs(num), den) == 1


for q in {Fraction(a, b) for a in range(-12, 13) for b in range(1, 13)}:
    pairs = [(a, b) for a in range(-12, 13) for b in range(0, 13) if b and Fraction(a, b) == q and rat_ok(a, b)]
    assert pairs == [(q.numerator, q.denominator)]

ALT = ("Two boxes. The box F4.Frac has the data fields num : ℤ and den : ℕ above a line, and the proof field "
       "den_pos : 0 < den below it. The box Rat has num : ℤ and den : ℕ with default 1 above the line, and the "
       "proofs den_nz : den ≠ 0 and reduced : num.natAbs.Coprime den below it, each with default by decide.")


def structure(c, x, ytop, w, name, fields):
    row = 0.2
    data = [f for f in fields if not is_proof(f[1])]
    proofs = [f for f in fields if is_proof(f[1])]
    h = 0.3 + row * len(fields) + 0.12
    c.rounded_rect(x, ytop - h, x + w, ytop, 0.05, color="ink", width=0.6, fill=tint("muted", 0.94))
    c.rounded_rect(x, ytop - 0.28, x + w, ytop, 0.05, color="accent", width=0.6, fill=tint("accent", 0.86))
    c.text((x + w / 2, ytop - 0.14), tt(name), size="scriptsize")
    ys = []
    y = ytop - 0.28 - 0.14
    for i, (f, t, d) in enumerate(data + proofs):
        if i == len(data):
            c.segment((x + 0.05, y + row / 2 - 0.02), (x + w - 0.05, y + row / 2 - 0.02), color="ink", width=0.5)
            y -= 0.06
        ys.append(y)
        c.text((x + 0.1, y), tt(f + " : " + t), pos="right", size="tiny")
        if d:
            c.text((x + w - 0.08, y), tt(":= " + d), pos="left", size="tiny", color="muted")
        y -= row
    if x < 1:
        nd = len(data)
        c.text((x - 0.08, sum(ys[:nd]) / nd), "data", pos="left", size="tiny", color="muted")
        c.text((x - 0.08, sum(ys[nd:]) / len(proofs)), "proofs", pos="left", size="tiny", color="muted")


@figure("f4-cls-structure-box", size=(4.9, 1.6), alt=ALT)
def structure_box(c):
    structure(c, 0.45, 1.5, 1.3, *FRAC)
    structure(c, 2.15, 1.5, 2.7, *RAT)
