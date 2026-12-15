"""F4, Chapter 2, fig:typ-nat-tree. The term 3 : ℕ as a chain of constructors.

The program builds the term from the number: n succ nodes over a zero node, and checks that counting the succ
nodes gives the number back.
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

N = 3


def term(n):
    return ["succ"] * n + ["zero"]


NODES = term(N)
assert NODES.count("succ") == N and NODES[-1] == "zero"

ALT = ("A vertical chain of four nodes. From the top: succ, succ, succ and zero, each joined to the one below. Beside "
       "the chain, the term Nat.succ (Nat.succ (Nat.succ Nat.zero)) and the numeral 3 that stands for it. Beside "
       "each node, the number that the subtree from that node stands for: 3, 2, 1 and 0.")


@figure("f4-typ-nat-tree", size=(FULL, 1.7), alt=ALT)
def nat_tree(c):
    x = 1.6
    for i, name in enumerate(NODES):
        y = 1.5 - 0.42 * i
        last = name == "zero"
        c.rounded_rect(x - 0.3, y - 0.12, x + 0.3, y + 0.12, 0.05, color="accent" if last else "ink", width=0.6,
                       fill=tint("accent", 0.88) if last else tint("muted", 0.92))
        c.text((x, y), tt(name), size="footnotesize")
        c.text((x + 0.4, y), f"${N - i}$", pos="right", size="scriptsize", color="muted")
        if i:
            c.segment((x, y + 0.3), (x, y + 0.12), width=0.6)
    c.text((2.6, 1.15), tt("3 = Nat.succ (Nat.succ (Nat.succ Nat.zero))"), pos="right", size="scriptsize")
    c.text((2.6, 0.9), "the number of each subtree on its right", pos="right", size="scriptsize", color="muted")
