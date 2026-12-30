"""D15, Chapter 6, fig:skch-stream. The stream abacadbaeabcadabacae of Section 6.1: above, its 20 letters in the
order in which they arrive, with the places of a shaded; below, the count of each letter after the last item.

The program counts the letters and checks f = (9, 4, 3, 2, 2), F_0 = 5, F_1 = 20 and F_2 = 114.
"""

from mhb.figlib import figure, style, tint

STREAM = "abacadbaeabcadabacae"
LETTERS = "abcde"
F = [STREAM.count(x) for x in LETTERS]
assert len(STREAM) == 20 and F == [9, 4, 3, 2, 2]
assert sum(1 for v in F if v) == 5 and sum(F) == 20 and sum(v * v for v in F) == 114
H = 0.36  # height of one unit of count

ALT = ("Above, a row of 20 boxes, each with one letter of the stream a b a c a d b a e a b c a d a b a c a e; the "
       "nine boxes of the letter a are shaded. Below, a bar chart with one bar for each of the letters a to e. "
       "The bars have the heights 9, 4, 3, 2 and 2, each with its number on top, and the bar of a is shaded "
       "like its boxes.")


@figure("d15-skch-stream", size=(4.5, 2.1), aspect="equal", alt=ALT)
def draw(c):
    y0 = 4.6
    for j, ch in enumerate(STREAM):
        box = [(j, y0), (j + 1, y0), (j + 1, y0 + 1), (j, y0 + 1)]
        c.polygon(box, fill=tint("series1", 0.7) if ch == "a" else None, color="ink", width=style.AXIS)
        c.label((j + 0.5, y0 + 0.5), r"\mathtt{" + ch + "}", pos="center", size="footnotesize")
    for j in (0, 4, 9, 14, 19):
        c.label((j + 0.5, y0 + 1), str(j + 1), pos="above", size="scriptsize", gap=1.2)
    c.segment((0, 0), (20, 0), color="ink", width=style.AXIS)
    for i, (ch, v) in enumerate(zip(LETTERS, F)):
        x = 1.5 + 4 * i
        bar = [(x, 0), (x + 1.6, 0), (x + 1.6, v * H), (x, v * H)]
        c.region(bar, color="series1" if ch == "a" else "muted", k=0.55 if ch == "a" else 0.75)
        c.polygon(bar, color="ink", width=style.CTRL)
        c.label((x + 0.8, v * H), str(v), pos="above", size="footnotesize", gap=1.5)
        c.label((x + 0.8, 0), r"\mathtt{" + ch + "}", pos="below", size="footnotesize", gap=2)
