"""F13, Chapter 1, fig:hilp-speedup. The codes of two proofs of one sentence on a scale of towers of twos. The program
computes the first towers and checks that the map x to 2^x moves each mark to the next one.
"""

from mhb.figlib import FULL, figure, tint

T = [1]
for _ in range(4):
    T.append(2 ** T[-1])
assert T == [1, 2, 4, 16, 65536]

HI = 1.45
ALT = ("A horizontal line with marks at equal distances: 2 sub 0, 2 sub 1, 2 sub 2, 2 sub 3, 2 sub 4, with the values 1, "
       "2, 4, 16 and 65536 under them, then dots, then the mark 2 sub p. A dot near the left end, after 2 sub 4, is "
       "the code p of the proof in PA with the axiom Con of PA. A tinted band covers the line from the left end to "
       "the mark 2 sub p: here is no code of a proof in PA. An arrow points to the right of this mark, where the "
       "shortest proof in PA is.")


@figure("f13-hilp-speedup", size=(FULL, HI), alt=ALT)
def speedup(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y, d, x0 = 1.35, 1.2, 0.4
    xp = x0 + 7.6 * d
    c.region([(0.05, y - 0.13), (xp, y - 0.13), (xp, y + 0.13), (0.05, y + 0.13)], color="accent", k=0.75)
    for a, b in ((0.05, x0 + 5.5 * d), (x0 + 6.1 * d, W - 0.05)):
        c.segment((a, y), (b, y), width=0.8)
    c.label((x0 + 5.8 * d, y), r"\cdots", pos="center", size="small")
    for i, v in enumerate(T):
        c.tick((x0 + i * d, y), (0, 1), length=7)
        c.label((x0 + i * d, y - 0.12), f"2_{{{i}}}", pos="below", size="small")
        c.label((x0 + i * d, y - 0.55), str(v), pos="below", size="scriptsize", color="muted")
    c.tick((xp, y), (0, 1), length=9, color="accent", width=1.2)
    c.label((xp, y - 0.12), "2_p", pos="below", size="small", color="accent")
    p = x0 + 4.45 * d
    c.point((p, y), color="ink", r=2.2)
    c.label((p, y - 0.12), "p", pos="below", size="small")
    c.arrow((p, y + 1.0), (p, y + 0.12), width=0.7)
    c.text((p, y + 1.05), "proof in $\\mathsf{PA}$ with $\\mathrm{Con}_{\\mathsf{PA}}$", pos="above",
           size="footnotesize")
    c.text((2.6, y + 0.16), "no proof in $\\mathsf{PA}$", pos="above", size="footnotesize", color="accent")
    c.arrow((xp + 0.15, y + 0.55), (W - 0.4, y + 0.55), width=0.7)
    c.text((xp + 1.75, y + 0.6), "shortest proof in $\\mathsf{PA}$", pos="above", size="footnotesize")
