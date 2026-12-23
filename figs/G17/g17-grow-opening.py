"""G17, Chapter 3, fig:grow-opening.

The sizes b(n) of the balls in Z^2, H(Z), the lamplighter group L_2, the group of Grigorchuk and the free group F_2,
on two logarithmic scales. The program computes the balls of H(Z), of L_2 and of the group of Grigorchuk. The dashed
lines b = 0.6 n^2 and b = 0.2 n^4 show the slopes 2 and 4.
"""

import math

from mhb.figlib import FULL, figure


def balls(one, generators, times, n):
    """The numbers b(0), ..., b(n) of the group with the product `times`."""
    seen, sphere, out = {one}, [one], [1]
    for _ in range(n):
        new = []
        for g in sphere:
            for s in generators:
                h = times(g, s)
                if h not in seen:
                    seen.add(h)
                    new.append(h)
        sphere = new
        out.append(out[-1] + len(new))
    return out


def heisenberg(g, h):
    return g[0] + h[0], g[1] + h[1], g[2] + h[2] + g[0] * h[1]


def lamplighter(g, h):
    return g[0] ^ (h[0] << g[1]), g[1] + h[1]   # the lamps are the bits of g[0], and the lamp 0 is the bit SHIFT


SHIFT = 20   # the walker stays at positions from -SHIFT to SHIFT
LEVEL = 8    # the group of Grigorchuk acts on the words with LEVEL letters; this is enough for n <= 16


def tree_map(kind):
    """The permutation of the words with LEVEL letters for a, b, c or d, as bytes. The first letter is the top bit."""
    size = 1 << LEVEL
    if kind == "a":
        return bytes(w ^ (size >> 1) for w in range(size))
    quiet = {"b": 2, "c": 1, "d": 0}[kind]   # the number of ones, modulo 3, after which the map does nothing
    out = []
    for w in range(size):
        k = 0
        while k < LEVEL and w >> (LEVEL - 1 - k) & 1:
            k += 1
        flip = k + 1 < LEVEL and k % 3 != quiet   # the word is 1^k 0 u, and the first letter of u changes
        out.append(w ^ (1 << (LEVEL - 2 - k)) if flip else w)
    return bytes(out)


B = {
    "Z2": [2 * n * n + 2 * n + 1 for n in range(33)],
    "H": balls((0, 0, 0), [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)], heisenberg, 22),
    "L": balls((0, SHIFT), [(1, 0), (0, 1), (0, -1)], lamplighter, 18),
    "G": balls(bytes(range(1 << LEVEL)), [tree_map(k) for k in "abcd"], lambda g, s: g.translate(s), 16),
    "F": [2 * 3 ** n - 1 for n in range(12)],
}
assert B["H"][:10] == [1, 5, 17, 53, 135, 299, 593, 1069, 1793, 2845]
assert B["L"][:10] == [1, 4, 10, 22, 44, 84, 155, 278, 490, 850]
SPHERES = [1, 4, 6, 12, 17, 28, 40, 68, 95, 156, 216, 356, 488, 772, 1054, 1660, 2240]
assert B["G"] == [sum(SPHERES[:n + 1]) for n in range(17)]

TOP = 5.35
STYLE = [("F", "series5", "F_2", "left"), ("L", "series3", "L_2", "above"), ("H", "series2", r"H(\mathbb{Z})", "above"),
         ("G", "series4", r"\mathfrak{G}", "right"), ("Z2", "series1", r"\mathbb{Z}^2", "right")]
ALT = ("Five rows of dots over the radius n from 1 to 32, with logarithmic scales. The dots of Z2 follow a dashed line "
       "of slope 2, and those of the Heisenberg group a dashed line of slope 4. The dots of the free group, the "
       "lamplighter group and the group of Grigorchuk bend upwards, those of the free group most.")


@figure("g17-grow-opening", size=(FULL, 3.1), aspect="free", alt=ALT)
def opening(a):
    x1 = math.log10(32)
    a.view(-0.02, x1 + 0.14, -0.05, TOP + 0.35)
    a.axes(0, x1 + 0.02, 0, TOP, xlabel="n", ylabel="b(n)", grid=True, over=0.06, zero="",
           xticks=[math.log10(n) for n in (1, 2, 4, 8, 16, 32)], xticklabels=["1", "2", "4", "8", "16", "32"],
           yticks=[0, 1, 2, 3, 4, 5], yticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"])
    for c, d, n0, n1 in ((0.6, 2, 2, 32), (0.2, 4, 7, 27)):
        p, q = ((math.log10(n), math.log10(c * n ** d)) for n in (n0, n1))
        a.path([p, q], color="muted", width=0.9, dash="dashed")
        at = (math.log10(22), math.log10(c * 22 ** d))
        a.text(at, f"slope {d}", pos="below right", size="footnotesize", color="muted", gap=4)
    for key, color, name, pos in STYLE:
        pts = [(math.log10(n), math.log10(b)) for n, b in enumerate(B[key]) if n >= 1 and math.log10(b) <= TOP]
        a.scatter(pts, color=color, r=1.7)
        a.label(pts[-1], name, pos=pos, color=color, gap=5)
