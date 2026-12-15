"""F4, Chapter 4, fig:cls-extends. Monoid' extends Semigroup' and Unital', which share the field mul.

The fields are those of the structures of Section 4.1, and the field list of Monoid' is copied from its #print
on server3. The program computes the fields of Monoid' as the parents' fields in order with repeats removed,
and checks this against the printed list, and that mul is the only shared field.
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

SEMI = ["mul", "mul_assoc"]
UNIT = ["mul", "one", "one_mul", "mul_one"]
PRINTED = ["F4.Semigroup'.mul", "F4.Semigroup'.mul_assoc", "F4.Unital'.one", "F4.Unital'.one_mul",
           "F4.Unital'.mul_one"]
merged = []
for f in SEMI + UNIT:
    if f not in merged:
        merged.append(f)
assert merged == [p.split(".")[-1] for p in PRINTED]
assert set(SEMI) & set(UNIT) == {"mul"}
TYPES = {"mul": "α → α → α", "mul_assoc": "proof", "one": "α", "one_mul": "proof", "mul_one": "proof"}

ALT = ("Three boxes. Top left, Semigroup' with the fields mul and mul_assoc. Top right, Unital' with mul, one, "
       "one_mul and mul_one. Below, Monoid' with mul, mul_assoc, one, one_mul and mul_one. The field mul is "
       "marked in all three boxes. A solid arrow from Monoid' to Semigroup' is labelled toSemigroup', a "
       "projection; a dashed arrow to Unital' is labelled toUnital', a function that builds the value.")


def sbox(c, x, ytop, w, name, fields):
    row = 0.17
    h = 0.27 + row * len(fields) + 0.06
    c.rounded_rect(x - w / 2, ytop - h, x + w / 2, ytop, 0.05, color="ink", width=0.6, fill=tint("muted", 0.94))
    c.text((x, ytop - 0.13), tt(name), size="scriptsize")
    c.segment((x - w / 2, ytop - 0.25), (x + w / 2, ytop - 0.25), color="ink", width=0.4)
    for i, f in enumerate(fields):
        y = ytop - 0.36 - row * i
        if f == "mul":
            c.rounded_rect(x - w / 2 + 0.05, y - 0.075, x + w / 2 - 0.05, y + 0.075, 0.03, color="accent",
                           width=0.4, fill=tint("accent", 0.86))
        t = TYPES[f]
        c.text((x - w / 2 + 0.1, y), tt(f), pos="right", size="tiny")
        c.text((x + w / 2 - 0.1, y), tt(t) if t != "proof" else "proof", pos="left", size="tiny", color="muted")
    return ytop - h


@figure("f4-cls-extends", size=(4.8, 2.6), alt=ALT)
def extends(c):
    w = 1.5
    sb = sbox(c, 0.9, 2.55, w, "Semigroup' α", SEMI)
    ub = sbox(c, 3.9, 2.55, w, "Unital' α", UNIT)
    mt = 1.2
    sbox(c, 2.4, mt, w, "Monoid' α", merged)
    c.arrow((1.75, mt + 0.02), (0.9, sb - 0.04), width=0.6)
    c.arrow((3.05, mt + 0.02), (3.9, ub - 0.04), width=0.6, dash="dashed")
    c.text((1.22, 1.42), tt("toSemigroup'"), pos="left", size="tiny")
    c.text((1.22, 1.28), "projection", pos="left", size="tiny", color="muted")
    c.text((3.62, 1.3), tt("toUnital'"), pos="right", size="tiny")
    c.text((3.62, 1.16), "built from the fields", pos="right", size="tiny", color="muted")
