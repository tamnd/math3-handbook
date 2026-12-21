"""T4, Chapter 12, fig:bsdm-l-graph.

The values L(E, s) for real s from 0.7 to 1.5, in steps of 0.05, for 11a3, 37a, 389a and 5077a, of ranks 0, 1,
2 and 3. Each graph has a zero of order equal to the rank at s = 1.

The method: the values come from the function Value of examples/T4/lseries, which evaluates the integral for
Lambda(E, s) of Section 12.2 with the computed a_n, the conductor and the root number, rounded to five places.
The script checks the values at s = 1 against Section 12.3 (L(E, 1) = 0.25384 for 11a3, and 0 for the others), the
sign pattern of each graph near 1 (no sign change for even rank, a change for odd rank), and that the graph of
rank 3 is flatter at 1 than that of rank 1.
"""

from mhb.figlib import FULL, figure

S = [round(0.70 + 0.05 * i, 2) for i in range(17)]
V = {
    0: [0.16331, 0.17798, 0.19286, 0.20792, 0.22312, 0.23844, 0.25384, 0.26930, 0.28479, 0.30028, 0.31576,
        0.33119, 0.34656, 0.36184, 0.37702, 0.39208, 0.40700],
    1: [-0.07124, -0.06266, -0.05262, -0.04123, -0.02860, -0.01482, 0.00000, 0.01575, 0.03233, 0.04965, 0.06760,
        0.08610, 0.10506, 0.12441, 0.14405, 0.16393, 0.18397],
    2: [0.07696, 0.05287, 0.03333, 0.01840, 0.00800, 0.00195, 0.00000, 0.00184, 0.00715, 0.01557, 0.02675,
        0.04035, 0.05604, 0.07351, 0.09246, 0.11263, 0.13377],
    3: [-0.07966, -0.04240, -0.01991, -0.00769, -0.00208, -0.00024, 0.00000, 0.00020, 0.00144, 0.00442, 0.00956,
        0.01702, 0.02684, 0.03891, 0.05307, 0.06911, 0.08678],
}
NAMES = {0: "11a3", 1: "37a", 2: "389a", 3: "5077a"}
assert len(S) == 17 and S[6] == 1.0 and S[-1] == 1.5
assert all(len(v) == 17 for v in V.values())
assert abs(V[0][6] - 0.25384) < 1e-5 and all(V[r][6] == 0 for r in (1, 2, 3))
for r in (1, 3):
    assert all(v < 0 for v in V[r][:6]) and all(v > 0 for v in V[r][7:])
assert all(v > 0 for v in V[2][:6] + V[2][7:]) and all(v > 0 for v in V[0])
assert V[3][7] < V[1][7] / 50 and V[2][7] < V[1][7] / 5

ALT = ("Four curves against s from 0.7 to 1.5, with a grey line at L = 0 and a vertical dotted line at s = "
       "1. The curve of rank 0 rises from 0.16 to 0.41 and passes 0.25 at s = 1. The curve of rank 1 crosses"
       " the axis at s = 1 with a clear slope. The curve of rank 2 comes down, touches the axis at s = 1 and"
       " goes up again. The curve of rank 3 crosses the axis at s = 1 and is flat there.")


def dense(ys, m=8):
    """Samples the cubic through the four nearest values on each step, m points a step."""
    out = []
    for i in range(len(S) - 1):
        j = min(max(i - 1, 0), len(S) - 4)
        xs = S[j:j + 4]
        for k in range(m):
            x = S[i] + (S[i + 1] - S[i]) * k / m
            y = 0.0
            for a in range(4):
                t = ys[j + a]
                for b in range(4):
                    if b != a:
                        t *= (x - xs[b]) / (xs[a] - xs[b])
                y += t
            out.append((x, y))
    out.append((S[-1], ys[-1]))
    return out


for r in V:
    assert all(abs(y - v) < 1e-9 for (x, y), v in zip(dense(V[r])[::8], V[r]))


@figure("t4-bsdm-l-graph", size=(FULL, 2.9), aspect="auto", alt=ALT)
def l_graph(c):
    c.view(0.6, 1.78, -0.16, 0.47)
    c.axes(0.65, 1.55, -0.1, 0.42, xlabel="s", ylabel="L(E, s)", xticks=(0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5),
           yticks=(0, 0.1, 0.2, 0.3, 0.4), origin=(0.65, -0.1), zero="", over=0.04)
    c.path([(0.65, 0), (1.55, 0)], color="muted", width=0.4)
    c.path([(1.0, -0.1), (1.0, 0.42)], color="muted", width=0.4, dash="dotted")
    for r in range(4):
        col = f"series{r + 1}"
        pts = list(zip(S, V[r]))
        c.path(dense(V[r]), color=col, width=1.0)
        c.text(pts[-1], f"{NAMES[r]}, rank {r}", pos="right", color=col, size="footnotesize")
