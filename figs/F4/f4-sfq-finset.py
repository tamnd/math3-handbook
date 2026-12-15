"""F4, Chapter 8, fig:sfq-finset. A Finset as a list without repeats, up to order, and its sum as a fold.

Top: the lists [3, 1, 4], [1, 4, 3] and [4, 3, 1] are different lists, but they are permutations of each other, so
they give one multiset; the list has no repeats, so the multiset is a Finset, written {3, 1, 4}. The list [3, 1, 3]
has a repeat and gives no Finset. Bottom: Finset.sum adds the elements one by one, starting from 0:
0 + 3 = 3, 3 + 1 = 4, 4 + 4 = 8. The order does not change the result, since addition is commutative and associative.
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


LISTS = [[3, 1, 4], [1, 4, 3], [4, 3, 1]]
assert all(sorted(l) == [1, 3, 4] for l in LISTS)
STEPS = [0]
for x in LISTS[0]:
    STEPS.append(STEPS[-1] + x)
assert STEPS == [0, 3, 4, 8]

ALT = ("Top: three lists, 3 1 4, 1 4 3 and 4 3 1, with arrows to one box, the Finset of 3, 1 and 4, labelled same "
       "elements, no repeats. A fourth list, 3 1 3, is crossed out: it has a repeat. Bottom: the sum as a chain of "
       "boxes 0, 3, 4, 8, with arrows labelled plus 3, plus 1, plus 4.")


@figure("f4-sfq-finset", size=(FULL, 2.4), alt=ALT)
def finset(c):
    for k, l in enumerate(LISTS):
        y = 2.15 - 0.32 * k
        c.text((0.7, y), tt(str(l).replace(",", ",")), size="scriptsize")
        c.arrow((1.35, y), (2.35, 1.83), color="muted", width=0.5)
    c.text((0.7, 1.15), tt("[3, 1, 3]"), size="scriptsize", color="muted")
    c.segment((0.25, 1.15), (1.15, 1.15), color="muted", width=0.6)
    c.text((1.3, 1.15), "a repeat: no Finset", pos="right", size="tiny", color="muted")
    box(c, 2.95, 1.83, 1.1, 0.4, accent=True)
    c.text((2.95, 1.83), tt("{3, 1, 4}"), size="scriptsize")
    c.text((3.6, 1.95), "one Finset: the same elements,", pos="right", size="tiny", color="muted")
    c.text((3.6, 1.75), "no repeats, the order forgotten", pos="right", size="tiny", color="muted")
    c.text((0.2, 0.65), tt("∑ x ∈ {3, 1, 4}, x"), pos="right", size="scriptsize")
    for k, v in enumerate(STEPS):
        x = 2.0 + 0.95 * k
        box(c, x, 0.3, 0.42, 0.32, accent=(k == len(STEPS) - 1))
        c.text((x, 0.3), str(v), size="scriptsize")
        if k > 0:
            c.arrow((x - 0.74, 0.3), (x - 0.22, 0.3), color="ink", width=0.5)
            c.text((x - 0.48, 0.5), r"$+\,%d$" % LISTS[0][k - 1], size="tiny", color="accent")
