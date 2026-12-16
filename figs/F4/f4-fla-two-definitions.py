"""F4, Chapter 9, fig:fla-two-definitions. The own structure LinMap and the structure of Mathlib, side by side.

Left: LinMap K V W with its fields toFun, map_add and map_smul. Right: V →ₗ[K] W of Mathlib, whose fields toFun and
map_add' come from the parent AddHom and map_smul' from the parent MulActionHom. The arrows toLinearMap and
ofLinearMap move the three fields across; together they form the Equiv equivLinearMap. The method: the program lists
the field names of both sides and checks that they pair up one to one.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "β": r"\beta", "≤": r"\le",
       "≠": r"\ne", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-", "¹": r"1}", "≃": r"\simeq", "↥": r"\uparrow", "≈": r"\approx",
       "⟦": r"[\![", "⟧": r"]\!]", "∑": r"\sum", "⟨": r"\langle", "⟩": r"\rangle", "×": r"\times",
       "₁": r"_1", "₂": r"_2", "ₗ": r"_{\ell}", "•": r"\bullet"}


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

OWN = ["toFun : V → W", "map_add : ∀ u v, ...", "map_smul : ∀ c v, ..."]
LIB = ["toFun : V → W", "map_add' : ∀ x y, ...", "map_smul' : ∀ m x, ..."]
PARENT = ["AddHom", "AddHom", "MulActionHom"]
assert len(OWN) == len(LIB) == len(PARENT)
assert [s.split(" ")[0].rstrip("'") for s in OWN] == [s.split(" ")[0].rstrip("'") for s in LIB]
FY = [1.45, 1.1, 0.75]
XL, XR = 1.05, 4.0

ALT = ("Two boxes. Left: LinMap K V W, with the fields toFun, map_add and map_smul. Right: V to W linear over K of "
       "Mathlib, with the fields toFun and map_add' marked as coming from AddHom, and map_smul' from MulActionHom. An "
       "arrow toLinearMap goes from left to right, and an arrow ofLinearMap back. Below: equivLinearMap, the Equiv "
       "between the two types.")


@figure("f4-fla-two-definitions", size=(FULL, 2.2), alt=ALT)
def two_definitions(c):
    box(c, XL, 1.15, 2.0, 1.45)
    box(c, XR, 1.15, 2.3, 1.45, accent=True)
    c.text((XL, 1.75), tt("LinMap K V W"), size="small")
    c.text((XR, 1.75), tt("V →ₗ[K] W"), size="small")
    for k in range(3):
        c.text((XL - 0.9, FY[k]), tt(OWN[k]), pos="right", size="scriptsize")
        c.text((XR - 1.05, FY[k]), tt(LIB[k]), pos="right", size="scriptsize")
        c.text((XR + 1.1, FY[k] - 0.14), PARENT[k], pos="left", size="tiny", color="muted")
    c.arrow((XL + 1.05, 1.3), (XR - 1.2, 1.3), color="accent", width=0.8)
    c.text(((XL + XR) / 2 - 0.05, 1.42), tt("toLinearMap"), size="tiny", color="accent")
    c.arrow((XR - 1.2, 0.95), (XL + 1.05, 0.95), color="ink", width=0.8)
    c.text(((XL + XR) / 2 - 0.05, 0.83), tt("ofLinearMap"), size="tiny")
    c.text(((XL + XR) / 2, 0.2), tt("equivLinearMap : LinMap K V W ≃ (V →ₗ[K] W)"), size="scriptsize")
    c.segment((XL, 0.42), (XL, 0.33), color="muted", width=0.5)
    c.segment((XR, 0.42), (XR, 0.33), color="muted", width=0.5)
