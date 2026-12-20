"""F7, Chapter 13, fig:tstr-canonicity. A closed term of type Nat that computes a numeral, and one that stops.

TRACES copies the output of `tstr -canon` (alg:tstr-canonical in examples/F7/tstr, Example_canonical and
Example_stuck), one line per round of weak head normal form: the steps of the round and the head that the round
ends at. The figure draws a box for each round with the head it reaches, and the number of the round above it. The
program reads the rounds from the trace, checks that the first term ends at Nat.zero after four Nat.succ, so at the
numeral 4, and that the second stops after one Nat.succ at the axiom choice.
"""

from mhb.figlib import FULL, figure, tint

TRACES = {
    "double 2": """\
1  δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β  ⇒  Nat.succ ·
2  ι Nat.rec, β, β  ⇒  Nat.succ ·
3  ι Nat.rec  ⇒  Nat.succ ·
4  no step  ⇒  Nat.succ ·
5  no step  ⇒  Nat.zero
numeral 4""",
    "Nat.add (choice Nat p) 1": """\
1  δ Nat.add, β, β, ι Nat.rec, β, β  ⇒  Nat.succ ·
2  ι Nat.rec  ⇒  choice Nat (Nonempty.intro Nat 0)
stuck after 1 succ: choice blocks the reduction""",
}


def rounds(trace):
    out = []
    for line in trace.splitlines():
        if "⇒" in line:
            head = line.split("⇒")[1].strip()
            out.append("Nat.succ" if head == "Nat.succ ·" else "choice Nat p" if head.startswith("choice") else head)
    return out


R1, R2 = (rounds(t) for t in TRACES.values())
assert R1 == ["Nat.succ"] * 4 + ["Nat.zero"] and TRACES["double 2"].endswith("numeral 4")
assert R2 == ["Nat.succ", "choice Nat p"] and "choice blocks" in TRACES["Nat.add (choice Nat p) 1"]

H = 2.0
BW, STEP = 0.74, 0.9
X0 = 0.05
ALT = ("Two rows of boxes. Top, the term double 2: five rounds of weak head normal form reach Nat.succ four times and "
       "then Nat.zero, so the term is the numeral 4. Bottom, the term Nat.add (choice Nat p) 1: the first round reaches "
       "Nat.succ, and the second ends at choice Nat p, which no rule reduces; the run stops after one Nat.succ.")


def row(c, term, heads, y, end, endcol):
    c.text((0.05, y + 0.42), term, pos="right", size="scriptsize", color="ink")
    for k, h in enumerate(heads):
        x = X0 + k * STEP
        stuck = h.startswith("choice")
        col = "series2" if stuck else "series1"
        c.rounded_rect(x, y - 0.15, x + BW, y + 0.15, 0.05, color=col, width=0.5,
                       fill=tint(col, 0.88) if stuck or h == "Nat.zero" else "white")
        c.text((x + BW / 2, y), h, size="scriptsize", color=col)
        c.text((x + BW / 2, y + 0.24), str(k + 1), size="scriptsize", color="muted")
        if k:
            c.arrow((x - STEP + BW + 0.03, y), (x - 0.03, y), color="muted", width=0.5)
    xe = X0 + (len(heads) - 1) * STEP + BW + 0.1
    c.text((xe, y), end, pos="right", size="scriptsize", color=endcol)


@figure("f7-tstr-canonicity", size=(FULL, H), alt=ALT)
def canonicity(c):
    c.view(0, FULL, 0, H)
    row(c, "double 2", R1, 1.3, "numeral 4", "series1")
    row(c, "Nat.add (choice Nat p) 1", R2, 0.3, "stuck: no rule for choice", "series2")
