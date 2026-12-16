"""F4, Chapter 9, fig:fla-quotient-proof. The proof of the rank-nullity theorem with a quotient, as a schematic.

Left: V drawn as a square, cut into cosets v + ker T, the parallel lines (planes in general) parallel to the kernel.
Middle: the quotient V / ker T, with one point for each coset. Right: the image of T, a line, with one point for each
point of the quotient. The quotient map sends each coset to its point, and LinearMap.quotKerEquivRange T sends the
points of the quotient one to one onto the image. The method: for T3 of Section 9.3 the cosets are the planes
x + y = s, and T sends the plane x + y = s to s (1, 2); the program checks this for sample points of each plane.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "β": r"\beta", "≤": r"\le",
       "≠": r"\ne", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-", "¹": r"1}", "≃": r"\simeq", "↥": r"\uparrow", "≈": r"\approx",
       "⟦": r"[\![", "⟧": r"]\!]", "∑": r"\sum", "⟨": r"\langle", "⟩": r"\rangle", "×": r"\times",
       "₁": r"_1", "₂": r"_2", "ₗ": r"_{\ell}"}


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

A = np.array([[1, 1, 0], [2, 2, 0]])
S = [-1, 0, 1, 2]                       # the cosets x + y = s
rng = np.random.default_rng(1)
for s in S:
    for _ in range(3):
        x, z = rng.normal(size=2)
        assert np.allclose(A @ np.array([x, s - x, z]), s * np.array([1, 2]))
YS = [0.5, 1.0, 1.5, 2.0]               # the heights of the cosets on the page
X0, X1 = 0.15, 1.55                     # the square V
XQ, XI = 2.9, 4.4                       # the quotient and the image

ALT = ("Left: a square V crossed by four parallel slanted lines, the cosets; the one through the origin is ker T, in "
       "colour. Middle: a vertical line V / ker T with four points, one for each coset, and arrows from the cosets to "
       "them. Right: a vertical line, the image of T, with four points and arrows from the quotient points to them, "
       "labelled quotKerEquivRange. The point of ker T goes to 0.")


@figure("f4-fla-quotient-proof", size=(FULL, 2.4), alt=ALT)
def quotient_proof(c):
    c.rounded_rect(X0, 0.2, X1, 2.3, 0.05, color="ink", width=0.6, fill=tint("muted", 0.95))
    c.text(((X0 + X1) / 2, 2.45), "$V$", size="small")
    for k, (s, y) in enumerate(zip(S, YS)):
        kern = s == 0
        col = "accent" if kern else "ink"
        c.segment((X0 + 0.1, y - 0.2), (X1 - 0.1, y + 0.2), color=col, width=1.0 if kern else 0.6)
        c.point((XQ, y), r=1.6, color=col)
        c.point((XI, y), r=1.6, color=col)
        c.arrow((X1 + 0.05, y), (XQ - 0.08, y), color="muted", width=0.5)
        c.arrow((XQ + 0.08, y), (XI - 0.08, y), color="accent", width=0.6, dash="dashed")
    c.text((X1 - 0.1, YS[1] + 0.32), r"$\ker T$", pos="left", size="scriptsize", color="accent")
    c.text((X1 - 0.1, YS[2] + 0.32), r"$\mathbf{v} + \ker T$", pos="left", size="scriptsize")
    c.segment((XQ, 0.3), (XQ, 2.2), color="ink", width=0.6)
    c.segment((XI, 0.3), (XI, 2.2), color="ink", width=0.6)
    c.text((XQ, 2.45), r"$V \mathbin{/} \ker T$", size="small")
    c.text((XI, 2.45), tt("range T"), size="scriptsize")
    c.text((XI + 0.1, YS[1]), r"$\mathbf{0}$", pos="right", size="scriptsize", color="accent")
    c.text(((X1 + XQ) / 2, 0.1), tt("Submodule.mkQ"), size="tiny", color="muted")
    c.text(((XQ + XI) / 2, 0.1), tt("quotKerEquivRange T"), size="tiny", color="accent")
