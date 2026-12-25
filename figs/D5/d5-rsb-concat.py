"""D5, Chapter 7, fig:rsb-concat. A codeword of RS_8[7, 3] with each letter encoded by the [7, 3, 4] simplex code.

The program evaluates (x - 1)(x - alpha^3) at the powers of alpha with alpha^3 = alpha + 1 and encodes the bits of each
letter with the matrix whose columns are 1, ..., 7. It checks the weights 5 and 20.
"""

from mhb.figlib import FULL, figure

EXP = [1]
for _ in range(6):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b1011 if a & 8 else a)
LOG = {a: e for e, a in enumerate(EXP)}


def mul(a, b):
    return EXP[(LOG[a] + LOG[b]) % 7] if a and b else 0


OUTER = [mul(x ^ 1, x ^ EXP[3]) for x in EXP]
INNER = [[bin(a & j).count("1") % 2 for j in range(1, 8)] for a in OUTER]
assert sum(a != 0 for a in OUTER) == 5
assert sorted(map(sum, INNER)) == [0, 0, 4, 4, 4, 4, 4]


def name(a):
    return "0" if a == 0 else "1" if a == 1 else rf"\alpha^{LOG[a]}" if a != 2 else r"\alpha"


ALT = ("A row of 7 letters over F 8: " + ", ".join("0" if a == 0 else f"alpha^{LOG[a]}" for a in OUTER) + ". Below each "
       "letter stands a column of 7 bits: " + "; ".join("".join(map(str, w)) for w in INNER) + ". Cells with 1 are shaded.")


@figure("d5-rsb-concat", size=(FULL, 3.0), alt=ALT)
def draw(c):
    w, h, gap = 1.5, 0.5, 0.35
    c.text((-0.25, -0.35), "outer code", pos="left", size="footnotesize")
    c.text((-0.25, -1.6 - 3.5 * h), "inner code", pos="left", size="footnotesize")
    for i, (a, bits) in enumerate(zip(OUTER, INNER)):
        x = i * (w + gap)
        p = [(x, 0), (x + w, 0), (x + w, -0.7), (x, -0.7)]
        c.polygon(p, color="ink", width=0.8)
        c.label((x + w / 2, -0.35), name(a), pos="center", size="footnotesize", gap=0)
        c.arrow((x + w / 2, -0.85), (x + w / 2, -1.45), color="ink", width=0.8)
        for j, b in enumerate(bits):
            y = -1.6 - j * h
            q = [(x, y), (x + w, y), (x + w, y - h), (x, y - h)]
            if b:
                c.region(q, color="accent")
            c.polygon(q, color="muted", width=0.5)
            c.label((x + w / 2, y - h / 2), str(b), pos="center", size="scriptsize", gap=0)
