"""P7, Chapter 3, fig:unbi-hcr. The bound of Hammersley, Chapman and Robbins as a function of the distance of the two
parameters, for n = 10: (a) uniform laws on (0, theta) at theta = 1; (b) exp(-lambda) for Poisson counts at 3.6. The
program checks the largest values and the variances of the best unbiased estimators.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def uniform(u):
    return u * u / ((1 - u) ** -10 - 1)


def poisson(h):
    return 1e4 * math.exp(-7.2) * math.expm1(h) ** 2 / math.expm1(10 * h * h / 3.6)


US = np.linspace(0.0005, 0.6, 1200)
HS = np.linspace(0.0005, 1.3, 1301)
TOP_U = max(US, key=uniform)
TOP_H = max(HS, key=poisson)
VAR_U, VAR_H = 1 / 120, 1e4 * math.exp(-7.2) * math.expm1(0.36)
START = 1e4 * math.exp(-7.2) * 0.36
assert abs(TOP_U - 0.131) < 6e-4 and abs(uniform(TOP_U) - 0.00559) < 5e-6 and abs(VAR_U - 0.00833) < 5e-6
assert abs(TOP_H - 0.36) < 6e-4 and abs(poisson(0.36) - VAR_H) < 1e-9 and abs(VAR_H - 3.24) < 5e-3
assert abs(START - 2.69) < 5e-3 and abs(poisson(1e-6) - START) < 1e-3

ALT = ("(a) A curve over the distance u from 0 to 0.6 that rises quickly from 0 to 0.00559 at u = 0.131 and then falls "
       "slowly to almost 0. A dashed horizontal line at 0.00833 is above it. (b) A curve over the distance from 0 to 1.3 "
       "that starts at 2.69, touches a dashed horizontal line at 3.24 at the distance 0.36, and then falls to 0.5.")
assert abs(poisson(1.3) - 0.5) < 0.05


@figure("p7-unbi-hcr", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def hcr(a, b):
    a.axes(0, 0.66, 0, 0.0095, xlabel="u", ylabel="", xticks=[0.2, 0.4], yticks=[0.004, 0.008], over=0.0004)
    a.segment((0, VAR_U), (0.64, VAR_U), color="ink", width=0.9, dash="dashed")
    a.curve([(0.0, 0.0), *((float(u), uniform(float(u))) for u in US[::8])])
    a.point((float(TOP_U), uniform(float(TOP_U))), color="accent", r=2.2)
    a.label((0.16, 0.0057), "0.00559", pos="right", color="accent", size="footnotesize")
    a.caption = "uniform laws"
    b.axes(0, 1.3, 0, 3.9, xlabel="\\lambda - \\lambda'", ylabel="", xticks=[0.36, 1], yticks=[1, 2, 3], over=0.12)
    b.segment((0, VAR_H), (1.3, VAR_H), color="ink", width=0.9, dash="dashed")
    b.curve([(0.0, START), *((float(h), poisson(float(h))) for h in HS[8::10])])
    b.point((0.36, VAR_H), color="accent", r=2.2)
    b.point((0, START), color="accent", hollow=True, r=2.2)
    b.label((0.05, START), "2.69", pos="below right", color="accent", size="footnotesize")
    b.caption = "Poisson counts"
