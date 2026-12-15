"""F2, Chapter 7, fig:henk-witness-chain. The chain of languages L_0, L_1, L_2 for L = {P}. Three sentences of L_0
of the form (exists x) phi get the witnesses c_1, c_2, c_3 in L_1. Two sentences of L_1 that mention c_1 or c_2 get
the witnesses c_4 and c_5 in L_2.

The program checks, for each sentence, that the stage of its witness is one more than the largest index of a
constant in it (0 for a sentence of L_0).
"""

from mhb.figlib import FULL, figure

STAGE = {"c_1": 1, "c_2": 1, "c_3": 1, "c_4": 2, "c_5": 2}
ROWS = [
    (r"\exists x \, P(x)", [], "c_1"),
    (r"\exists x \, \neg P(x)", [], "c_2"),
    (r"\exists x \, (x = x)", [], "c_3"),
    (r"\exists x \, (x = c_1)", ["c_1"], "c_4"),
    (r"\exists x \, (P(x) \wedge x \neq c_2)", ["c_2"], "c_5"),
]
for s, consts, w in ROWS:
    assert all(k in s for k in consts)
    assert STAGE[w] == 1 + max((STAGE[k] for k in consts), default=0)

ALT = ("Three vertical bands, headed L 0 equal to L, L 1 and L 2. In the band of L 0 are three sentences: there is x "
       "with P of x, there is x with not P of x, there is x with x equal to x. An arrow from each leads to its witness "
       "in the band of L 1: c 1, c 2 and c 3. Lower in the band of L 1 are two sentences that use the new constants: "
       "there is x with x equal to c 1, and there is x with P of x and x not equal to c 2. Arrows lead from them to "
       "their witnesses c 4 and c 5 in the band of L 2. At the bottom: L plus is the union of all the L n.")

H_IN = 1.75


@figure("f2-henk-witness-chain", size=(FULL, H_IN), alt=ALT)
def witness_chain(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    bands = [(0.05, 4.1), (4.3, 9.6), (9.8, W - 0.05)]
    heads = [r"\mathcal{L}_0 = \mathcal{L} = \{P\}", r"\mathcal{L}_1", r"\mathcal{L}_2"]
    top, bot = H - 0.05, 0.6
    for (x0, x1), h in zip(bands, heads):
        c.rounded_rect(x0, bot, x1, top, 0.15, color="muted", width=0.5)
        c.label(((x0 + x1) / 2, top - 0.3), h, pos="center", size="small", color="muted")
    dy = 0.5
    ys = [top - 0.85 - k * dy for k in range(5)]
    for k, (s, consts, w) in enumerate(ROWS):
        y = ys[k]
        if k < 3:
            xs, xw = 2.05, 5.0
        else:
            xs, xw = 7.15, 10.7
        c.label((xs, y), s, pos="center", size="small")
        right = xs + (1.25 if k < 3 else 2.05)
        c.arrow((right, y), (xw - 0.35, y), color="accent")
        c.label((xw, y), w, pos="center", size="small", color="accent")
    c.label((W / 2, 0.25), r"\mathcal{L}^{+} = \mathcal{L}_0 \cup \mathcal{L}_1 \cup \mathcal{L}_2 \cup \cdots",
            pos="center", size="small")
