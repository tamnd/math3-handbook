"""D15, Chapter 8, fig:alll-fix. The calls of Moser's procedure Fix in the run of ex:alll-fix-run on the ring.

The program runs Solve and Fix on the ring formula with b = 2 and with the start values 1000000110000100 and the
drawn bits 111, 110, 100, 110 of the generator rand.NewPCG(2026, 50) of Go (the test TestNumbersRing checks these
bits). It checks the calls C1, C2, C5, C5, the record 110100000110100000 and the final values 1111000111000100,
and it takes the tree of the calls and the bits on its edges from the run.
"""

from mhb.figlib import FULL, figure, style


def var(i):
    return (i - 1) % 16 + 1


CLAUSES = [[-var(2 * i - 1), var(2 * i), var(2 * i + 1)] for i in range(1, 9)]
NBR = [sorted(j for j in range(8) if {abs(a) for a in CLAUSES[i]} & {abs(a) for a in CLAUSES[j]})
       for i in range(8)]
B = 2
BITS = [int(ch) for ch in "1000000110000100" + "111110100110"]


def false(c, x):
    return all(x[abs(lit)] == (1 if lit < 0 else 0) for lit in c)


class Run:
    def __init__(self):
        self.pos = 0
        self.x = {}
        self.record = ""
        self.calls = []      # (clause, parent call or None)
        self.top = []        # the bit of Solve at each turn
        self.edges = {}      # call -> the bits written for it inside its parent

    def bit(self):
        b = BITS[self.pos]
        self.pos += 1
        return b

    def solve(self):
        for v in range(1, 17):
            self.x[v] = self.bit()
        for i in range(8):
            call = false(CLAUSES[i], self.x)
            self.record += "1" if call else "0"
            self.top.append(int(call))
            if call:
                self.fix(i, None)

    def fix(self, c, parent):
        me = len(self.calls)
        self.calls.append((c, parent))
        for lit in CLAUSES[c]:
            self.x[abs(lit)] = self.bit()
        while True:
            j = next((j for j, d in enumerate(NBR[c]) if false(CLAUSES[d], self.x)), None)
            if j is None:
                self.record += "0"
                return
            w = "1" + format(j, "0%db" % B)
            self.record += w
            self.edges[len(self.calls)] = w
            self.fix(NBR[c][j], me)


RUN = Run()
RUN.solve()
assert NBR[0] == [0, 1, 7] and NBR[1] == [0, 1, 2] and NBR[4] == [3, 4, 5]
assert [c for c, _ in RUN.calls] == [0, 1, 4, 4]
assert [p for _, p in RUN.calls] == [None, 0, None, 2]
assert RUN.record == "110100000110100000" and RUN.pos == len(BITS)
assert "".join(str(RUN.x[v]) for v in range(1, 17)) == "1111000111000100"
assert RUN.top == [1, 0, 0, 0, 1, 0, 0, 0] and RUN.edges == {1: "101", 3: "101"}

ALT = ("A row of eight clause names C1 to C8, each with the bit that Solve writes at its turn above it: 1 above C1 "
       "and C5, and 0 above the others. Below C1 hangs a chain of two calls, call 1 on C1 and below it call 2 on "
       "C2, joined by an edge with the bits 101. Below C5 hangs call 3 on C5 and below it call 4 on C5, also with "
       "the bits 101 on the edge. Each call has a small grey 0 below its label, the bit that it writes when it returns.")

DX, DY = 0.62, 0.75


@figure("d15-alll-fix", size=(0.8 * FULL, 2.1), aspect="equal", alt=ALT)
def draw(c):
    for i in range(8):
        p = (i * DX, 0.0)
        c.point(p, r=2.0)
        c.label(p, "C_{%d}" % (i + 1), pos="below left" if RUN.top[i] else "below", size="footnotesize", gap=3.0)
        c.label(p, str(RUN.top[i]), pos="above", size="footnotesize", color="series2", gap=4.0)
    depth = {}
    for n, (cl, parent) in enumerate(RUN.calls):
        if parent is None:
            x = cl * DX
            depth[n] = 1
            top = (x, 0.0)
        else:
            x = RUN.calls[parent][0] * DX
            depth[n] = depth[parent] + 1
            top = (x, -DY * depth[parent])
        p = (x, -DY * depth[n])
        c.segment(top, p, color="series1", width=style.CURVE)
        if parent is not None:
            c.label(((top[0] + p[0]) / 2, (top[1] + p[1]) / 2), r"\mathtt{%s}" % RUN.edges[n], pos="left",
                    size="footnotesize", color="series2", gap=3.0)
        c.point(p, r=2.4)
        c.label(p, r"%d\colon C_{%d}" % (n + 1, cl + 1), pos="right", size="footnotesize", gap=4.0)
        c.label(p, "0", pos="below right", size="footnotesize", color="muted", gap=3.0)
