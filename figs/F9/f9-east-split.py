"""F9, Chapter 8, fig:east-split. The Easton product cut at a regular cardinal lambda."""

from mhb.figlib import FULL, figure, tint

LOWER, UPPER, STEP, W = 5, 7, 0.62, 0.4             # the last lower column is lambda itself
X = [i * STEP for i in range(LOWER)] + [LOWER * STEP + 0.55 + i * STEP for i in range(UPPER)]
CUT = (X[LOWER - 1] + W + X[LOWER]) / 2
HEIGHT = [0.8 + 0.12 * i for i in range(LOWER + UPPER)]
assert X[LOWER - 1] + W < CUT < X[LOWER]

ALT = ("Twelve columns whose heights increase from left to right, for regular cardinals. A dashed vertical line cuts "
       "them after the fifth column, which has the name lambda. The five columns on the left are shaded. The brace "
       "under them has the name P_E with the exponent at most lambda, and the words: coordinates kappa at most "
       "lambda, lambda-plus-cc. The brace under the seven columns on the right has the name P_E with the exponent "
       "greater than lambda, and the words: coordinates kappa greater than lambda, lambda-plus-closed. An arrow goes "
       "from the shaded columns up to the words: all subsets of lambda.")


@figure("f9-east-split", size=(FULL * 0.92, 2.5), alt=ALT)
def split(c):
    for i, (x, h) in enumerate(zip(X, HEIGHT)):
        c.polygon([(x, 0), (x + W, 0), (x + W, h), (x, h)], color="accent" if i < LOWER else "muted", width=0.7,
                  fill=tint("accent", 0.75) if i < LOWER else None)
    c.label((X[LOWER - 1] + W / 2, 0), r"\lambda", pos="below", size="footnotesize", gap=3)
    c.segment((CUT, -0.35), (CUT, 2.75), color="ink", width=0.8, dash="dashed")
    y = -0.45
    c.brace((X[LOWER - 1] + W, y), (0, y), "")
    c.brace((X[-1] + W, y), (X[LOWER], y), "")
    left, right = (X[LOWER - 1] + W) / 2, (X[LOWER] + X[-1] + W) / 2
    for x, name, first, second in [
            (left, r"\mathbb{P}_E^{\le \lambda}", r"coordinates $\kappa \le \lambda$", r"$\lambda^+$-cc"),
            (right, r"\mathbb{P}_E^{> \lambda}", r"coordinates $\kappa > \lambda$", r"$\lambda^+$-closed")]:
        c.label((x, y - 0.42), name, pos="center", size="footnotesize")
        c.text((x, y - 0.84), first, size="footnotesize")
        c.text((x, y - 1.22), second, size="footnotesize")
    c.arrow((left, HEIGHT[LOWER // 2] + 0.12), (left, 2.1), color="accent", width=1.0)
    c.text((left, 2.35), r"all subsets of $\lambda$", size="footnotesize")
