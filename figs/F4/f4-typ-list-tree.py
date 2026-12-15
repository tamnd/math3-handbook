"""F4, Chapter 2, fig:typ-list-tree. The list [1, 2, 3] as a tree of constructors.

Each cons node has the head on its left and the tail below on its right; the last tail is nil. The program builds the
tree from the Python list and reads the list back from it.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ"}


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
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"

LIST = [1, 2, 3]


def build(xs):
    tree = ("nil",)
    for a in reversed(xs):
        tree = ("cons", a, tree)
    return tree


def read(t):
    return [] if t[0] == "nil" else [t[1]] + read(t[2])


TREE = build(LIST)
assert read(TREE) == LIST

ALT = ("A tree going down to the right. The top node cons has two children: the head 1 and a second cons node. That "
       "node has the head 2 and a third cons node, which has the head 3 and the node nil. Beside the tree: "
       "[1, 2, 3] = 1 :: 2 :: 3 :: [] = List.cons 1 (List.cons 2 (List.cons 3 List.nil)).")


@figure("f4-typ-list-tree", size=(FULL, 1.8), alt=ALT)
def list_tree(c):
    t, i = TREE, 0
    while True:
        x, y = 0.5 + 0.7 * i, 1.6 - 0.45 * i
        name = t[0]
        nil = name == "nil"
        c.rounded_rect(x - 0.25, y - 0.12, x + 0.25, y + 0.12, 0.05, color="accent" if nil else "ink", width=0.6,
                       fill=tint("accent", 0.88) if nil else tint("muted", 0.92))
        c.text((x, y), tt(name), size="footnotesize")
        if nil:
            break
        c.segment((x - 0.1, y - 0.12), (x - 0.3, y - 0.33), width=0.6)
        c.text((x - 0.33, y - 0.43), tt(str(t[1])), size="footnotesize")
        c.segment((x + 0.1, y - 0.12), (x + 0.45, y - 0.33), width=0.6)
        t, i = t[2], i + 1
    c.text((2.8, 1.45), tt("[1, 2, 3]"), pos="right", size="scriptsize")
    c.text((2.8, 1.2), tt("= 1 :: 2 :: 3 :: []"), pos="right", size="scriptsize")
    c.text((2.8, 0.95), tt("= List.cons 1 (List.cons 2"), pos="right", size="scriptsize")
    c.text((2.8, 0.75), tt("    (List.cons 3 List.nil))"), pos="right", size="scriptsize")
