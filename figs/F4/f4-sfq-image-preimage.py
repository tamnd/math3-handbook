"""F4, Chapter 8, fig:sfq-image-preimage. The image of a set and the preimage of a set under one map.

The map f goes from α = {1, 2, 3, 4, 5} to β = {a, b, c, d} with f 1 = a, f 2 = a, f 3 = b, f 4 = c, f 5 = c, so d is
not a value. Left: s = {1, 3} has the image f '' s = {a, b}. Right: t = {a, d} has the preimage f ⁻¹' t = {1, 2};
the element d of t has no element over it, so f '' (f ⁻¹' t) = {a} is smaller than t.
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


F = {1: "a", 2: "a", 3: "b", 4: "c", 5: "c"}
S = {1, 3}
T = {"a", "d"}
IMG = {F[x] for x in S}
PRE_T = {x for x in F if F[x] in T}
assert IMG == {"a", "b"} and PRE_T == {1, 2}

ALT = ("Two panels, each with a column alpha of five dots 1 to 5 on the left and a column beta of four dots a to d on "
       "the right, joined by the arrows of f: 1 and 2 to a, 3 to b, 4 and 5 to c. Left panel: the set s of 1 and 3 is "
       "shaded on the left, and its image a and b is shaded on the right. Right panel: the set t of a and d is shaded "
       "on the right, and its preimage 1 and 2 is shaded on the left; nothing maps to d.")

YA = {n: 1.75 - 0.35 * (n - 1) for n in F}
YB = {"a": 1.6, "b": 1.15, "c": 0.7, "d": 0.25}


def panel(c, x0, left, right, title, lname, rname, lacc, racc):
    xa, xb = x0 + 0.3, x0 + 1.7
    c.text((x0 + 1.0, 2.2), title, size="footnotesize")
    c.text((xa, 2.0), tt("α"), size="scriptsize", color="muted")
    c.text((xb, 2.0), tt("β"), size="scriptsize", color="muted")
    for n in sorted(left):
        c.rounded_rect(xa - 0.14, YA[n] - 0.13, xa + 0.14, YA[n] + 0.13, 0.12, color=None, fill=tint("accent", 0.8))
    for b in sorted(right):
        c.rounded_rect(xb - 0.14, YB[b] - 0.13, xb + 0.14, YB[b] + 0.13, 0.12, color=None, fill=tint("accent", 0.8))
    for n, b in F.items():
        hot = (n in left and b in right)
        c.arrow((xa + 0.12, YA[n]), (xb - 0.12, YB[b]), color="accent" if hot else "muted", width=0.5)
    for n in F:
        c.point((xa, YA[n]), r=1.4)
        c.text((xa - 0.12, YA[n]), str(n), pos="left", size="scriptsize")
    for b in YB:
        c.point((xb, YB[b]), r=1.4)
        c.text((xb + 0.12, YB[b]), b, pos="right", size="scriptsize")
    c.text((xa, -0.1), lname, size="scriptsize", color="accent" if lacc else "ink")
    c.text((xb, -0.1), rname, size="scriptsize", color="accent" if racc else "ink")


@figure("f4-sfq-image-preimage", size=(FULL, 2.3), alt=ALT)
def image_preimage(c):
    panel(c, 0.0, S, IMG, "image", tt("s = {1, 3}"), tt("f '' s"), False, True)
    panel(c, 2.9, PRE_T, T, "preimage", tt("f ⁻¹' t"), tt("t = {a, d}"), True, False)
