"""F4, Chapter 4, fig:cls-opening. A part of the algebraic hierarchy of Mathlib, with the axioms of A1 beside Module.

The edges are the parents printed by #print on server3 (Lean and Mathlib v4.36.0), with the classes between them
left out: AddMonoid between Add and AddCommMonoid, NonUnitalNonAssocSemiring and others below Semiring, and so on.
The program checks that the graph has no cycle, that each class other than the four at the top has a parent,
and that the eight lemma names on the right are those of the Lean proof of prop:cls-module-is-vector-space, in
the order of the axioms of def:vector-space, by reading that proof from the text.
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

NODES = {"Add": (0.3, 2.85), "Zero": (0.85, 2.85), "Mul": (1.95, 2.85), "One": (2.5, 2.85),
         "AddCommMonoid": (0.8, 2.25), "Monoid": (2.25, 2.25),
         "AddCommGroup": (0.55, 1.65), "Semiring": (1.85, 1.65),
         "Ring": (1.2, 1.05), "Module R M": (2.8, 1.05),
         "CommRing": (1.2, 0.5), "Field": (1.2, -0.05)}
NODES["Module R M"] = (2.85, 1.05)
EXTENDS = [("Add", "AddCommMonoid"), ("Zero", "AddCommMonoid"), ("Mul", "Monoid"), ("One", "Monoid"),
           ("AddCommMonoid", "AddCommGroup"), ("AddCommMonoid", "Semiring"), ("Monoid", "Semiring"),
           ("AddCommGroup", "Ring"), ("Semiring", "Ring"), ("Ring", "CommRing"), ("CommRing", "Field")]
NEEDS = [("Semiring", "Module R M"), ("AddCommMonoid", "Module R M")]
EDGES = EXTENDS + NEEDS
assert all(a in NODES and b in NODES for a, b in EDGES)
roots = {n for n in NODES if all(b != n for _, b in EDGES)}
assert roots == {"Add", "Zero", "Mul", "One"}
order, seen = [], set()
while len(order) < len(NODES):
    ready = [n for n in NODES if n not in seen and all(a in seen for a, b in EDGES if b == n)]
    assert ready, "cycle"
    order += ready
    seen |= set(ready)
assert all(NODES[a][1] > NODES[b][1] for a, b in EDGES)

AXIOMS = [("u + v = v + u", "add_comm"), ("(u + v) + w = u + (v + w)", "add_assoc"),
          ("v + 0 = v", "add_zero"), ("v + (-v) = 0", "add_neg_cancel"), ("1v = v", "one_smul"),
          ("(cd)v = c(dv)", "mul_smul"), ("c(u + v) = cu + cv", "smul_add"), ("(c + d)v = cv + dv", "add_smul")]
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "04-structures-and-classes", "05-cls-hierarchy.md")
with open(SEC, encoding="utf-8") as f:
    text = f.read()
proof = text[text.index("variable {K V : Type} [Field K]"):]
proof = proof[:proof.index("\nend")]
used = re.findall(r":= (\w+) ", proof)
assert used == [lem for _, lem in AXIOMS], used

ALT = ("Left: a graph of twelve classes of Mathlib. At the top Add, Zero, Mul and One. Add and Zero lead to "
       "AddCommMonoid, Mul and One to Monoid. AddCommMonoid leads to AddCommGroup and, with Monoid, to Semiring. "
       "AddCommGroup and Semiring lead to Ring, Ring to CommRing, and CommRing to Field. Dashed arrows lead from "
       "Semiring and AddCommMonoid to Module R M. Right: a table of the eight axioms of a vector space from A1, "
       "each with a Mathlib lemma: add_comm, add_assoc, add_zero, add_neg_cancel, one_smul, mul_smul, smul_add, "
       "add_smul.")


def width(name):
    return 0.12 + 0.052 * len(name)


@figure("f4-cls-opening", size=(FULL, 3.1), alt=ALT)
def opening(c):
    h = 0.26
    for a, b in EXTENDS:
        (x0, y0), (x1, y1) = NODES[a], NODES[b]
        c.arrow((x0, y0 - h / 2 - 0.02), (x1, y1 + h / 2 + 0.03), width=0.5)
    (sx, sy), (ax, ay), (mx, my) = NODES["Semiring"], NODES["AddCommMonoid"], NODES["Module R M"]
    top = my + h / 2 + 0.03
    c.arrow((sx + 0.1, sy - h / 2 - 0.02), (mx - 0.15, top), width=0.5, color="muted", dash="dashed")
    c.path([(ax + 0.42, ay - 0.03), (ax + 0.55, 2.02), (mx, 2.02), (mx + 0.15, top)], width=0.5,
           color="muted", dash="dashed", arrow="->")
    c.text((mx - 0.32, 1.38), tt("R"), size="tiny", color="muted")
    c.text((mx + 0.2, 1.58), tt("M"), size="tiny", color="muted")
    for n, (x, y) in NODES.items():
        box(c, x, y, width(n), n, h=h, accent=(n == "Module R M"), size="scriptsize")
    x0, x1 = 3.6, 5.3
    c.text(((x0 + x1) / 2, 2.85), "the axioms of A1", size="scriptsize", color="muted")
    for i, (ax, lem) in enumerate(AXIOMS):
        y = 2.55 - 0.33 * i
        c.text((x0, y), f"{i + 1}.", pos="right", size="tiny", color="muted")
        c.text((x0 + 0.13, y), "$" + ax.replace("cd", "c d").replace("(-v)", "(-v)") + "$", pos="right", size="tiny")
        c.text((x1, y), tt(lem), pos="left", size="tiny", color="accent")
    c.segment((x0 - 0.08, 2.72), (x0 - 0.08, -0.12), color="muted", width=0.4)
    c.arrow((mx + 0.36, my), (x0 - 0.14, my), width=0.6, color="accent")
