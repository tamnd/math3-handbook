"""D14, Chapter 5, fig:bppr-classes. The randomized classes between P and PSPACE.

Each line is an inclusion with a proof in the chapter, in its exercises or in Chapters 3 and 4.
"""

from mhb.figlib import WIDE, figure, tint

AT = {"P": (0, 0), "ZPP": (0, 1), "RP": (-1.5, 2), "coRP": (1.5, 2), "NP": (-3.4, 3), "BPP": (0, 3), "coNP": (3.4, 3),
      "S2": (-1.9, 4.25), "PP": (1.9, 4.25), "PSPACE": (0, 5.3)}
LINES = [("P", "ZPP"), ("ZPP", "RP"), ("ZPP", "coRP"), ("RP", "BPP"), ("coRP", "BPP"), ("RP", "NP"), ("coRP", "coNP"),
         ("BPP", "S2"), ("BPP", "PP"), ("NP", "S2"), ("coNP", "S2"), ("NP", "PP"), ("coNP", "PP"), ("S2", "PSPACE"),
         ("PP", "PSPACE")]
COINS = {"ZPP", "RP", "coRP", "BPP", "PP"}
assert all(AT[a][1] < AT[b][1] for a, b in LINES)
MIRROR = {"RP": "coRP", "coRP": "RP", "NP": "coNP", "coNP": "NP"}    # the complements
assert {(MIRROR.get(a, a), MIRROR.get(b, b)) for a, b in LINES} == set(LINES)

ALT = ("Ten boxes joined by lines. At the bottom P, above it ZPP. ZPP is joined to RP and coRP, and both of these to "
       "BPP. RP is also joined to NP, and coRP to coNP. Each of NP, BPP and coNP is joined to two boxes above, the "
       "intersection of Sigma 2 and Pi 2 at the left and PP at the right. Both are joined to PSPACE at the top. ZPP, "
       "RP, coRP, BPP and PP are shaded.")


@figure("d14-bppr-classes", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def classes(c):
    for a, b in LINES:
        c.segment(AT[a], AT[b], width=0.7)
    for name, (x, y) in AT.items():
        w = 0.95 if name == "S2" else 0.68
        c.rounded_rect(x - w, y - 0.27, x + w, y + 0.27, 0.12, width=0.7,
                       fill=tint("accent", 0.6) if name in COINS else "white")
        words = r"\Sigma_2^p \cap \Pi_2^p" if name == "S2" else rf"\mathrm{{{name}}}"
        c.label((x, y), words, pos="center", size="footnotesize")
