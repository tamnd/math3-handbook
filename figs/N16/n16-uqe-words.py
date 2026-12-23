"""N16, Chapter 5, fig:uqe-words. Words of length 3 that start among the first 2^n symbols of the Thue-Morse sequence.

The program asserts the counts for n = 4, that 000 and 111 never occur, and that the counts of the other six words
differ by at most 1 for each n from 3 to 12.
"""

from mhb.figlib import FULL, figure, tint

T = "".join(str(bin(n).count("1") % 2) for n in range(2 ** 12 + 2))
WORDS = [format(i, "03b") for i in range(8)]


def counts(n):
    c = dict.fromkeys(WORDS, 0)
    for i in range(2 ** n):
        c[T[i:i + 3]] += 1
    return c


FOUR = counts(4)
assert list(FOUR.values()) == [0, 2, 3, 3, 2, 3, 3, 0]
LOW, HIGH = [], []
for n in range(3, 13):
    c = counts(n)
    six = [c[w] for w in WORDS[1:7]]
    assert c["000"] == c["111"] == 0 and sum(six) == 2 ** n and max(six) - min(six) <= 1
    LOW.append((n, min(six) / 2 ** n))
    HIGH.append((n, max(six) / 2 ** n))

ALT = ("Left: a bar chart for the eight words of length 3. The words 000 and 111 have no bar, 001 and 100 have the "
       "height 2, and the others have the height 3. Right: the smallest and the largest share for n from 3 to 12. The "
       "two curves close in on the dashed level one sixth.")


@figure("n16-uqe-words", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def words(left, right):
    left.axes(-0.6, 7.6, 0, 3.4, xlabel="", ylabel="", xticks=[], xticklabels=[], yticks=[1, 2, 3],
              yticklabels=["1", "2", "3"], origin=(-0.6, 0), zero="", over=0.0)
    for i, (w, h) in enumerate(FOUR.items()):
        if h:
            left.polygon([(i - 0.32, 0), (i + 0.32, 0), (i + 0.32, h), (i - 0.32, h)], fill=tint("accent", 0.65),
                         color="accent", width=0.5)
        left.label((i, 0), w, pos="below", size="scriptsize")
    right.axes(3, 12.3, 0.1, 0.262, xlabel="n", ylabel="", xticks=[3, 4, 6, 8, 10, 12],
               xticklabels=["3", "4", "6", "8", "10", "12"], yticks=[0.125, 1 / 6, 0.25],
               yticklabels=[r"\tfrac18", r"\tfrac16", r"\tfrac14"], origin=(3, 0.1), zero="", over=0.0)
    right.segment((3, 1 / 6), (12.3, 1 / 6), color="muted", width=0.8, dash="dashed")
    for run, color in ((LOW, "ink"), (HIGH, "accent")):
        right.polyline(run, color=color, width=0.9)
        for q in run:
            right.point(q, color=color, r=1.3)
