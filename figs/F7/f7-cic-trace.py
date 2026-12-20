"""F7, Chapter 9, fig:cic-trace. The trace of the kernel on n + 0 = n, drawn as a derivation tree.

TRACE is what `cic -check 'λ(n : Nat). Eq.refl Nat n' -type 'Π(n : Nat). Eq Nat (Nat.add n 0) n'` prints, one
judgement to a line, indented by depth. The program reads the depths, rebuilds the tree, names each rule by the shape
of its term, and checks that the rules are const twice, app twice, λ and conv, as prop:cic-nat-add says.
"""

from f7cic import ktex
from f7indt import width

from mhb.figlib import FULL, figure

TRACE = """      Eq.refl : Π(α : Type). Π(x : α). Eq α x x
      Nat : Type
    Eq.refl Nat : Π(x : Nat). Eq Nat x x
  Eq.refl Nat n : Eq Nat n n
λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat n n
Π(n : Nat). Eq Nat n n ≡ Π(n : Nat). Eq Nat (Nat.add n 0) n by δ Nat.add, β, β, ι Nat.rec
⊢ λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat (Nat.add n 0) n""".split("\n")


def rule(line):
    s = line.strip().lstrip("⊢ ")
    if " ≡ " in s:
        return "conv-test"
    if line.startswith("⊢"):
        return "conv"
    term = s.split(" : ")[0]
    if term.startswith("λ"):
        return "λ"
    return "app" if " " in term else "const"


RULES = [rule(t) for t in TRACE]
assert RULES == ["const", "const", "app", "app", "λ", "conv-test", "conv"]
DEPTH = [(len(t) - len(t.lstrip(" "))) // 2 for t in TRACE[:5]]
assert DEPTH == [3, 3, 2, 1, 0]
STEPS = TRACE[5].split(" by ")[1]
assert STEPS == "δ Nat.add, β, β, ι Nat.rec"

H = 2.05
NAMES = {"const": r"\mathrm{const}", "app": r"\mathrm{app}", "λ": r"\lambda", "conv": r"\mathrm{conv}"}
ALT = ("A derivation tree, read from the top down. At the top, two constants: Eq.refl, with the type Pi alpha, Pi x, "
       "Eq alpha x x, and Nat, of type Type. A bar labelled app gives Eq.refl Nat, a second bar labelled app gives "
       "Eq.refl Nat n of type Eq Nat n n, and a bar labelled lambda gives the lambda-term of type Pi n, Eq Nat n n. "
       "The last bar, labelled conv, gives the same term the type Pi n, Eq Nat of Nat.add n 0 and n, with the "
       "steps delta Nat.add, beta, beta and iota Nat.rec written beside it.")


def judg(line):
    """A judgement of TRACE in LaTeX, with a wider space round its main colon, and a small space between the f and
    the l of refl, whose ink touches in this font."""
    s = line.strip().lstrip("⊢ ")
    depth = [s[:i].count("(") - s[:i].count(")") for i in range(len(s))]
    k = next(i for i in range(len(s)) if s.startswith(" : ", i) and depth[i] == 0)
    term, ty = s[:k], s[k + 3:]
    return (ktex(term) + r"\;:\;" + ktex(ty)).replace("refl", r"ref\kern0.05em l")


@figure("f7-cic-trace", size=(FULL, H), alt=ALT)
def trace(c):
    c.view(0, FULL, 0, H)
    mid, dy, size = 2.5, 0.34, "footnotesize"
    yt = H - 0.15
    wl, wr = (width(judg(t), size) for t in TRACE[:2])
    xs = mid - (wl + 0.1 + wr) / 2
    c.label((xs, yt), judg(TRACE[0]), pos="right", gap=0, size=size)
    c.label((xs + wl + 0.1, yt), judg(TRACE[1]), pos="right", gap=0, size=size)
    rows = [(TRACE[2], "app", wl + 0.1 + wr), (TRACE[3], "app", 1.8), (TRACE[4], "λ", 2.8), (TRACE[6], "conv", 4.4)]
    y = yt
    for line, name, w in rows:
        yb = y - dy / 2
        c.segment((mid - w / 2, yb), (mid + w / 2, yb), color="ink", width=0.5)
        c.label((mid + w / 2 + 0.05, yb), NAMES[name], pos="right", gap=0, size=size, color="series2")
        y -= dy
        c.label((mid, y), judg(line), pos="center", gap=0, size=size)
    c.label((mid - 0.55, y - 0.27), ktex(STEPS), pos="right", gap=0, size=size, color="series1")
    c.text((mid - 0.62, y - 0.27), "conversion by", pos="left", size="scriptsize", color="muted")
