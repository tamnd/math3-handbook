"""Helpers for the figures of S22, Chapter 7 (the least-squares line).

The invented scores of 40 pupils in two tests, and the residual sum of squares of a line.
"""
from s22_crr_draw import corr, mean_sd

# Invented: the scores of 40 pupils in a first and a second test.
TEST1 = [74, 52, 72, 51, 57, 55, 69, 65, 54, 54, 71, 51, 60, 58, 42, 44, 53, 71, 43, 78,
         62, 57, 80, 61, 51, 65, 71, 67, 45, 62, 54, 73, 58, 54, 69, 59, 69, 50, 49, 59]
TEST2 = [62, 62, 80, 48, 56, 59, 64, 47, 50, 59, 73, 43, 58, 68, 41, 60, 77, 65, 59, 73,
         52, 55, 80, 72, 67, 62, 65, 68, 39, 52, 61, 64, 63, 57, 69, 49, 61, 49, 53, 56]

# Invented: the hours of study and the scores of five pupils (S22, Chapter 6, ex:crr-study).
HOURS = [1, 2, 3, 4, 5]
SCORES = [50, 55, 65, 60, 70]


def rss(xs, ys, a, b):
    """The residual sum of squares of the line y = a + b x."""
    return sum((y - a - b * x) ** 2 for x, y in zip(xs, ys))


def group_means(xs, ys, keep):
    """The means of x and of y over the pairs whose x passes the test keep."""
    g = [(x, y) for x, y in zip(xs, ys) if keep(x)]
    return sum(x for x, _ in g) / len(g), sum(y for _, y in g) / len(g), len(g)


__all__ = ["TEST1", "TEST2", "HOURS", "SCORES", "rss", "group_means", "corr", "mean_sd"]
