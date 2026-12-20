"""C5, Chapter 3, fig:eym-opening. The 1797 digits on their first two principal scores, one colour and mark for each
digit (squares for 0 to 4, triangles for 5 to 9), with the digit written in large black type at the mean of its
scores. The program checks the label counts, the shares 14.89 and 13.62 percent of the first two components and
their sum 28.51 percent, and the means of the scores of the zeros, (2.0, -21.1), and of the fours, (22.3, 0.6). It
also checks the shares 61.77, 89.26 and 90.48 percent of the digits that lie nearest to the mean of their own class
on the first 2, 13 and 64 scores."""

import numpy as np

from _eym import digits, pca
from mhb.figlib import WIDE, figure

X, LAB = digits()
M, LAM, V, Z, _ = pca(X)
SHARE = 100 * LAM / LAM.sum()
MEANS = np.array([Z[LAB == d, :2].mean(0) for d in range(10)])
assert np.bincount(LAB).tolist() == [178, 182, 177, 183, 181, 182, 181, 179, 174, 180]
assert np.allclose(SHARE[:2], [14.89, 13.62], atol=0.005) and abs(SHARE[:2].sum() - 28.51) < 0.005
assert np.allclose(MEANS[0], [2.0, -21.1], atol=0.05) and np.allclose(MEANS[4], [22.3, 0.6], atol=0.05)


def nearest_mean(k):
    """The share of the digits whose nearest class mean on the first k scores is the mean of their own class."""
    C = np.array([Z[LAB == d, :k].mean(0) for d in range(10)])
    return float((np.argmin(((Z[:, None, :k] - C[None]) ** 2).sum(-1), 1) == LAB).mean())


# The text quotes the nearest mean rule on 2 and 13 scores and on all 64 pixels.
assert [round(100 * nearest_mean(k), 2) for k in (2, 13, 64)] == [61.77, 89.26, 90.48]
assert Z[:, 0].min() > -32 and Z[:, 0].max() < 32 and Z[:, 1].min() > -31 and Z[:, 1].max() < 28

ALT = ("A scatter plot of 1797 small squares and triangles in five colours, the first score across from -30 to 30 "
       "and the second score up from -30 to 28. Each digit forms a cloud marked by its numeral in large black type. "
       "The zeros sit at the bottom, the sixes at the lower right and the fours at the right. The ones and sevens "
       "sit at the top, the twos and threes at the left and the nines at the lower left. The fives and eights lie in "
       "the middle and overlap other digits.")


@figure("c5-eym-opening", size=(WIDE, 3.2), alt=ALT)
def opening(c):
    c.axes(-32, 33, -31, 29, xlabel=r"z_1", ylabel=r"z_2", xticks=[-30, -20, -10, 10, 20, 30],
           yticks=[-30, -20, -10, 10, 20], over=1.5)
    colours = ["series1", "series2", "series3", "series4", "series5"]
    h = 0.32
    for (x, y), d in zip(Z[:, :2], LAB):
        if d < 5:   # a small square
            pts = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
        else:       # a small triangle
            pts = [(x - 1.3 * h, y - h), (x + 1.3 * h, y - h), (x, y + 1.4 * h)]
        c.polygon(pts, fill=colours[d % 5], color=None)
    for d, p in enumerate(MEANS):
        c.label(p, rf"\mathbf{{{d}}}", pos="center", color="ink", size="Large", halo=True)
