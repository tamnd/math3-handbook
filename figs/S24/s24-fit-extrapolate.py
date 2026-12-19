"""S24, Chapter 11, fig:fit-extrapolate (05-fit-residuals.md).

The danger of extrapolation. The exponential model P = 3.929 * 1.346^n (n decades after 1790), fitted to the censuses
1790 to 1860, against the censuses up to 1950. The model is good up to 1860 (filled dots) and fails more and more
after it (hollow dots): for 1950 it gives about 456 million people, while the census counted 151 million.
"""
from mhb.figlib import WIDE, figure

POP = {1790: 3.929, 1800: 5.308, 1810: 7.240, 1820: 9.638, 1830: 12.866, 1840: 17.069, 1850: 23.192, 1860: 31.443,
       1870: 38.558, 1880: 50.189, 1890: 62.980, 1900: 76.212, 1910: 92.228, 1920: 106.022, 1930: 123.203,
       1940: 132.165, 1950: 151.326}
B = (31.443 / 3.929) ** (1 / 7)


def model(y):
    return 3.929 * B ** ((y - 1790) / 10)


assert abs(B - 1.346) < 0.001 and abs(model(1950) - 457) < 3 and abs(model(1900) - 103) < 1

ALT = ("Axes with the years from 1790 to 1950 across and the population from 0 to 300 million up. A curve of the "
       "exponential model rises slowly and then steeply, leaving the top of the frame near 1936. The census dots follow "
       "it up to 1860 and then fall further and further below it, reaching 151 million in 1950.")


@figure("s24-fit-extrapolate", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def extrapolate(c):
    years = [1790, 1830, 1870, 1910, 1950]
    c.axes(1780, 1958, 0, 320, xlabel="", ylabel="P", xticks=years, xticklabels=[str(y) for y in years],
           yticks=[100, 200, 300], over=6, origin=(1780, 0), zero="")
    c.segment((1860, 0), (1860, 300), color="muted", dash="dashed")
    c.curve([(y, model(y)) for y in range(1790, 1936)], width=0.9)
    for y, p in POP.items():
        c.point((y, p), color="ink", r=1.8, hollow=y > 1860)
    c.label((1921, 235), "model", pos="left", size="footnotesize", color="accent", math=False)
    c.label((1950, 151.3), "census", pos="above", gap=6, size="footnotesize", math=False)
