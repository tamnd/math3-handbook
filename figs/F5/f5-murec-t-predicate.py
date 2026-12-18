"""F5, Chapter 4, fig:murec-t-predicate. The run of Add on 1, 0 and its code, checked by Kleene's predicate.

The run of the program Add of Chapter 1 on the input 1, 0 has six configurations, from (1; 0, 1, 0, 0) to the halting
(7; 1, 0, 0, 0). The program computes their codes (eq:murec-config-code), the code s of the run, a number of 210
digits, and checks T(e, (1, 0), s) as alg:murec-t-predicate does: the first code against init, each arrow against
step, and that only the last configuration halts. It checks that T fails at s + d for 0 < |d| <= 3, and that
U(s) = 1.
"""

from f5kit import ADD, halted, seq_code, seq_decode, show, start, step, trace

from mhb.figlib import FULL, figure, tint

TR = trace(ADD, 1, 0)
CODES = [seq_code(l, *regs) for l, regs in TR]
assert len(TR) == 6 and TR[-1] == (7, (1, 0, 0, 0))
assert CODES == [7502, 2413, 3318, 3159, 3399, 3648]
S = seq_code(*CODES)
assert len(str(S)) == 210


def code(c):
    return seq_code(c[0], *c[1])


def conf_of(z):
    e = seq_decode(z)
    return (e[0], tuple(e[1:]))


def t_pred(prog, x, s):
    """T(e, x, s) as alg:murec-t-predicate reads it: the first code is init, each next code is step of the one
    before, and only the last configuration halts."""
    zs = seq_decode(s)
    if not zs or zs[0] != code(start(prog, *x)):
        return False
    for i, z in enumerate(zs):
        c = conf_of(z)
        if halted(prog, c):
            return i == len(zs) - 1
        if i + 1 == len(zs) or zs[i + 1] != code(step(prog, c)):
            return False
    return False


assert t_pred(ADD, (1, 0), S)
assert not any(t_pred(ADD, (1, 0), S + d) for d in (-3, -2, -1, 1, 2, 3))
assert conf_of(seq_decode(S)[-1])[1][0] == 1        # U(s) = 1
DID = [show(ADD[l - 1]) for l, _ in TR[:-1]]
assert DID == ["dec(1, 4)", "inc(0)", "dec(3, 1)", "dec(1, 4)", "dec(2, 7)"]

ALT = ("Six boxes in a row, the configurations of the run of Add on 1, 0: (1; 0, 1, 0, 0) with code 7502, (2; 0, 0, "
       "0, 0) with code 2413, (3; 1, 0, 0, 0) with code 3318, (1; 1, 0, 0, 0) with code 3159, (4; 1, 0, 0, 0) with "
       "code 3399, and the halting (7; 1, 0, 0, 0) with code 3648. Each arrow is labelled by the instruction carried "
       "out. Below, the code s of the run, the code of the six numbers, has 210 digits, and U(s) = 1.")


@figure("f5-murec-t-predicate", size=(FULL, 1.9), alt=ALT)
def tpred(c):
    c.view(-0.1, 6.6, -1.3, 0.75)
    w, gap = 0.9, 0.22
    for i, ((l, regs), z) in enumerate(zip(TR, CODES)):
        x = i * (w + gap)
        last = i == len(TR) - 1
        c.rounded_rect(x, 0.0, x + w, 0.42, 0.06, color="accent" if last else "ink", width=0.5,
                       fill=tint("accent", 0.88) if last else "white")
        c.label((x + w / 2, 0.21), rf"({l};\, {', '.join(map(str, regs))})", pos="center", size="scriptsize")
        c.label((x + w / 2, -0.02), f"{z}", pos="below", size="footnotesize", color="accent")
        if i < len(TR) - 1:
            c.arrow((x + w + 0.01, 0.21), (x + w + gap - 0.01, 0.21), width=0.5)
            c.label((x + w + gap / 2, 0.42), rf"\mathrm{{{DID[i].split('(')[0]}}}({DID[i].split('(')[1]}",
                    pos="above", size="tiny", color="muted")
    c.label((0.0, -0.75), rf"s = \operatorname{{code}}({', '.join(map(str, CODES))}) = "
            rf"{str(S)[:12]}\ldots{str(S)[-6:]}\quad (210 \text{{ digits}})", pos="right", size="footnotesize")
    c.label((0.0, -1.1), r"T_2(e, (1, 0), s) \text{ holds, and } U(s) = 1", pos="right", size="footnotesize",
            color="accent")
