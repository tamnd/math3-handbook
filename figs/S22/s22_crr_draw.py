"""Helpers for the figures of S22, Chapter 6 (correlation) and Chapter 7 (the least-squares line).

The mean and the standard deviation (divisor n), the correlation coefficient r as the mean of the products of the
z-scores, the least-squares line, and the invented and published data sets that the two chapters share.
"""
import math

# Invented: the highest temperature (degrees Celsius) and the cold drinks sold by a shop on 12 days.
TEMPS = [22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 35]
DRINKS = [95, 110, 104, 130, 120, 141, 135, 160, 150, 172, 165, 190]

# Anscombe (1973), "Graphs in statistical analysis", The American Statistician 27, 17-21: four data sets.
ANS_X = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
ANSCOMBE = [
    (ANS_X, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    (ANS_X, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    (ANS_X, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
]


def mean_sd(xs):
    m = sum(xs) / len(xs)
    return m, math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))


def corr(xs, ys):
    """r: the mean of the products of the z-scores."""
    mx, sx = mean_sd(xs)
    my, sy = mean_sd(ys)
    return sum((x - mx) / sx * (y - my) / sy for x, y in zip(xs, ys)) / len(xs)


def lsq(xs, ys):
    """The slope b = r sy / sx and the intercept a = ybar - b xbar of the least-squares line."""
    mx, sx = mean_sd(xs)
    my, sy = mean_sd(ys)
    b = corr(xs, ys) * sy / sx
    return b, my - b * mx


def scatter(c, xs, ys, sy=1.0, y0=0.0, color="ink", r=1.8):
    """The points (x, (y - y0) * sy): a scatter plot with its y-axis scaled so that the axes keep a fair length."""
    for x, y in zip(xs, ys):
        c.point((x, (y - y0) * sy), color=color, r=r)
