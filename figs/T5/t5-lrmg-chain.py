"""T5, Chapter 7, fig:lrmg-chain. The chain of the ramification groups with its quotients and its fixed fields.

A schematic figure.
"""

from mhb.figlib import FULL, figure, tint

GROUPS = ["G", "G_0", "G_1", "G_2", "1"]
FIELDS = ["K", "L^{G_0}", "L^{G_1}", "L^{G_2}", "L"]
QUOTIENTS = [r"\mathrm{Gal}(\ell/k)", r"\subseteq \ell^\times", r"\subseteq \ell"]
WORDS = ["unramified", "tame", "wild"]
assert len(GROUPS) == len(FIELDS) and len(QUOTIENTS) == len(WORDS)

ALT = ("A row of boxes of decreasing height with the groups G, G_0, G_1, G_2 and, after dots, the group 1. Each group "
       "contains the next one. The first gap has the quotient Gal(l/k), the second a subgroup of the multiplicative "
       "group of l, the third a subgroup of the additive group l. Under the boxes are the fixed fields K, L^G_0, "
       "L^G_1, L^G_2 and L, with the words unramified, tame and wild between the first four.")


@figure("t5-lrmg-chain", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.9, 13.1, -2.75, 1.85)
    xs = [0.0, 3.0, 6.0, 9.0, 12.2]
    for i, x in enumerate(xs):
        h = 1.0 - 0.14 * i
        c.rounded_rect(x - 0.75, -h, x + 0.75, h, 0.12, color="accent", width=0.9, fill=tint("accent", 0.62 + 0.08 * i))
        c.label((x, 0), GROUPS[i], pos="center", size="small", gap=0)
        c.label((x, -1.95), FIELDS[i], pos="center", size="small", gap=0)
        if i < 3:
            c.label((x + 1.5, 0), r"\supseteq", pos="center", size="small", gap=0)
            c.brace((x + 0.15, 1.12), (x + 2.85, 1.12), label=QUOTIENTS[i], size="footnotesize")
            c.segment((x + 0.75, -1.95), (x + 2.25, -1.95), color="muted", width=0.8)
            c.text((x + 1.5, -2.4), WORDS[i], pos="center", size="scriptsize", color="muted", gap=0)
    c.label((10.6, 0), r"\supseteq \cdots \supseteq", pos="center", size="small", gap=0)
    c.segment((9.75, -1.95), (11.6, -1.95), color="muted", width=0.8, dash="dashed")
