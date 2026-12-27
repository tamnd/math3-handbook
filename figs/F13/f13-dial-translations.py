"""F13, Chapter 7, fig:dial-translations. The theories of the chapter and the ways between them.
"""

from mhb.figlib import FULL, figure, tint

HI = 2.2
ALT = ("Five boxes. On the left stands PA, in the middle HA. An arrow from PA to HA has the words: negative translation, "
       "A to A with the index N. An arrow that begins and ends at HA has the words: Friedman translation, A to A with the index C. "
       "Three arrows lead from HA to three boxes on the right. The first box has the words: a program, Section 7.3, Kleene. The second "
       "box has the words: terms of System T, Section 7.5, modified. The third box has the words: terms and challenges, "
       "Sections 7.6 and 7.7, Gödel.")


@figure("f13-dial-translations", size=(FULL, HI), alt=ALT)
def translations(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    mid = H / 2

    def box(x, y, w, h, **kw):
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, width=0.7, **kw)

    pa, ha = (0.95, mid), (5.75, mid)
    for p, tex in ((pa, r"\mathsf{PA}"), (ha, r"\mathsf{HA}")):
        box(*p, 1.5, 0.9, fill=tint("accent", 0.85), color="accent")
        c.label(p, tex, pos="center")
    c.arrow((pa[0] + 0.85, mid), (ha[0] - 0.85, mid), width=0.9)
    c.text(((pa[0] + ha[0]) / 2, mid + 0.32), "negative translation", size="footnotesize")
    c.label(((pa[0] + ha[0]) / 2, mid - 0.35), r"A \mapsto A^N", pos="center", size="footnotesize", color="muted")
    top = mid + 1.35
    c.polyline([(ha[0] - 0.4, mid + 0.55), (ha[0] - 0.4, top), (ha[0] + 0.4, top), (ha[0] + 0.4, mid + 0.55)], width=0.9, arrow="->")
    c.text((ha[0], top + 0.65), "Friedman translation", size="footnotesize")
    c.label((ha[0], top + 0.25), r"A \mapsto A^C", pos="center", size="footnotesize", color="muted")
    x, w = 11.0, 4.2
    for y, big, small in ((mid + 1.7, "a program", "Kleene, Section 7.3"), (mid, "terms of System T", "modified, Section 7.5"),
                          (mid - 1.7, "terms and challenges", "Gödel, Sections 7.6 and 7.7")):
        box(x, y, w, 1.2, fill="white", color="ink")
        c.text((x, y + 0.23), big, size="small")
        c.text((x, y - 0.27), small, size="footnotesize", color="muted")
        c.arrow((ha[0] + 0.85, mid + (0.25 if y > mid else -0.25 if y < mid else 0)), (x - w / 2 - 0.1, y), width=0.9)
