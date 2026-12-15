"""F4, Chapter 8, fig:sfq-opening. One set drawn three ways: the even numbers below 8 inside the type ℕ.

Left: a region. The numbers 0 to 7 are points of the type, and the set s = {x | Even x} is the region around 0, 2, 4
and 6. Middle: a predicate. The set is the function s : ℕ → Prop, and each number goes to the statement Even x,
which is true for 0, 2, 4, 6 and false for 1, 3, 5, 7. Right: a subtype. The elements of the type ↥s are pairs
⟨x, h⟩ of a number and a proof h that x is in s.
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


ALT = ("Three panels. Left, a region: the numbers 0 to 7 as dots in a box labelled the type N, with a shaded region "
       "around 0, 2, 4 and 6 labelled s. Middle, a predicate: the numbers 0 to 7 in a column, each with an arrow to "
       "true or false; the even ones go to true. Right, a subtype: four pairs, angle 0 comma h0 angle and so on, in a "
       "box labelled up arrow s, the type of the elements of s.")


@figure("f4-sfq-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    # left: region
    c.rounded_rect(0.0, 0.0, 1.7, 2.0, 0.08, color="ink", width=0.6, fill=tint("muted", 0.95))
    c.text((0.85, 2.18), "a region", size="footnotesize")
    c.text((0.12, 1.85), tt("ℕ"), pos="right", size="scriptsize", color="muted")
    pts = {0: (0.45, 1.45), 2: (0.95, 1.5), 4: (0.4, 0.95), 6: (0.9, 0.9),
           1: (1.4, 1.6), 3: (1.4, 1.0), 5: (0.5, 0.35), 7: (1.25, 0.35)}
    c.rounded_rect(0.2, 0.62, 1.17, 1.75, 0.2, color="accent", width=0.8, fill=tint("accent", 0.85))
    for n, p in pts.items():
        c.point(p, r=1.5, color="accent" if n % 2 == 0 else "ink")
        c.text((p[0] + 0.1, p[1]), str(n), pos="right", size="scriptsize")
    c.text((0.3, 0.72), "$s$", pos="right", size="footnotesize", color="accent")
    # middle: predicate
    x0 = 2.25
    c.text((x0 + 0.75, 2.18), "a predicate", size="footnotesize")
    c.text((x0 + 0.75, 1.92), tt("s : ℕ → Prop"), size="scriptsize")
    for n in range(8):
        y = 1.68 - 0.225 * n
        ev = n % 2 == 0
        c.text((x0 + 0.1, y), str(n), pos="right", size="scriptsize")
        c.arrow((x0 + 0.35, y), (x0 + 0.85, y), color="accent" if ev else "muted", width=0.5)
        c.text((x0 + 0.9, y), tt("True") if ev else tt("False"), pos="right", size="scriptsize",
               color="accent" if ev else "muted")
    # right: subtype
    x1 = 4.05
    c.text((x1 + 0.6, 2.18), "a subtype", size="footnotesize")
    c.rounded_rect(x1 - 0.05, 0.25, x1 + 1.25, 1.85, 0.08, color="accent", width=0.6, fill=tint("accent", 0.9))
    c.text((x1 + 0.6, 1.65), tt("↥s"), size="scriptsize", color="accent")
    for k, n in enumerate([0, 2, 4, 6]):
        c.text((x1 + 0.6, 1.32 - 0.28 * k), tt("⟨%d, h%d⟩" % (n, n)), size="scriptsize")
    c.text((x1 + 0.6, 0.05), "a number and a proof", size="tiny", color="muted")
