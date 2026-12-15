"""F4, Chapter 8, fig:sfq-quotient-lift. The triangle of a quotient: α, the quotient type and β, with the lift.

Left: the type α cut into three classes of a setoid (three shaded blobs, with two or three elements each). The map
Quotient.mk sends each element to its class, a single point of the type Quotient s. The map f : α → β is constant on
each class: it sends the elements of one class to one value. Then Quotient.lift f h sends each class to that value,
and Quotient.lift f h (Quotient.mk s a) = f a holds by computation. The proof h says that f is constant on classes.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "β": r"\beta", "≤": r"\le",
       "≠": r"\ne", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-", "¹": r"1}", "≃": r"\simeq", "↥": r"\uparrow", "≈": r"\approx",
       "⟦": r"[\![", "⟧": r"]\!]", "∑": r"\sum", "⟨": r"\langle", "⟩": r"\rangle", "×": r"\times",
       "₁": r"_1", "₂": r"_2"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s:
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out).replace("$$", "") + "}"


def box(c, x, y, w, h, accent=False, fill=None):
    """A rounded box of width w and height h centred at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=fill if fill else (tint("accent", 0.88) if accent else tint("muted", 0.92)))


CLASSES = [[(0.35, 1.95), (0.7, 2.1), (0.55, 1.75)], [(0.4, 1.2), (0.75, 1.3)], [(0.35, 0.55), (0.7, 0.45), (0.55, 0.75)]]
QY = [1.95, 1.25, 0.55]
VALS = ["u", "v", "w"]

ALT = ("Left: a box alpha with three shaded blobs, the classes, holding three, two and three dots. Arrows labelled "
       "Quotient.mk go from the blobs to three dots in a box labelled Quotient s at the top right. Arrows labelled f go "
       "from the blobs down to three values u, v, w in a box beta at the bottom right. A dashed arrow in colour "
       "labelled Quotient.lift f h goes from each class to its value. Below: the equation lift f h of mk a equals f a, "
       "and h: a is related to b implies f a equals f b.")


@figure("f4-sfq-quotient-lift", size=(FULL, 2.5), alt=ALT)
def quotient_lift(c):
    c.rounded_rect(0.05, 0.2, 1.05, 2.4, 0.08, color="ink", width=0.6, fill=tint("muted", 0.95))
    c.text((0.55, 2.55), tt("α"), size="scriptsize")
    for cl in CLASSES:
        xs = [p[0] for p in cl]
        ys = [p[1] for p in cl]
        c.rounded_rect(min(xs) - 0.12, min(ys) - 0.12, max(xs) + 0.12, max(ys) + 0.12, 0.12, color="accent",
                       width=0.5, fill=tint("accent", 0.85))
        for p in cl:
            c.point(p, r=1.3)
    xq, xb = 2.9, 4.5
    c.rounded_rect(xq - 0.3, 0.2, xq + 0.3, 2.4, 0.08, color="ink", width=0.6, fill=tint("muted", 0.95))
    c.text((xq, 2.55), tt("Quotient s"), size="scriptsize")
    c.rounded_rect(xb - 0.3, 0.2, xb + 0.3, 2.4, 0.08, color="ink", width=0.6, fill=tint("muted", 0.95))
    c.text((xb, 2.55), tt("β"), size="scriptsize")
    for k, cl in enumerate(CLASSES):
        cx = max(p[0] for p in cl) + 0.14
        cy = sum(p[1] for p in cl) / len(cl)
        c.point((xq, QY[k]), r=1.6, color="accent")
        c.arrow((cx, cy), (xq - 0.08, QY[k]), color="muted", width=0.5)
        c.point((xb, QY[k]), r=1.4)
        c.text((xb + 0.1, QY[k]), "$%s$" % VALS[k], pos="right", size="scriptsize")
        c.arrow((xq + 0.08, QY[k]), (xb - 0.08, QY[k]), color="accent", width=0.6, dash="dashed")
    c.text((1.95, 2.25), tt("Quotient.mk s"), size="tiny", color="muted")
    c.text((3.7, 2.25), tt("lift f h"), size="tiny", color="accent")
    c.text((2.5, -0.05), tt("Quotient.lift f h (Quotient.mk s a) = f a"), size="tiny")
    c.text((2.5, -0.25), tt("h : ∀ a b, a ≈ b → f a = f b"), size="tiny", color="muted")
