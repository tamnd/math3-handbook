"""C5, Chapter 9, fig:spc-cheeger. Left: the conductances of the sets of the first j vertices in the sweep of the
eigenvector of lambda_2(L_sym) on the karate club, oriented so that the best set comes first, with the Cheeger
bounds. Right: 100 simulated connected graphs on 10 vertices, each pair an edge with probability 0.4 and weight
uniform on [0.1, 1] (seed 20261909): phi(G) and the conductance of the best sweep set against lambda_2, between
lambda / 2 and sqrt(2 lambda). The program checks the best set of 18 members with conductance 10/76 = 0.1316, the
bounds 0.0661 and 0.5143, the 62 graphs where the sweep finds phi(G), the largest ratio 1.5055 of the sweep to
phi(G), and the least ratio 1.1385 of phi(G) to lambda_2 / 2."""

import math

import numpy as np

from _spc import Rng, from_edges, karate, lsym, min_conductance, random_graph, smallest, sweep
from mhb.figlib import FULL, figure

E, HI = karate()
W = from_edges(34, E)
EV, U = smallest(lsym(W))
L2 = EV[1]
ORDER, PHI = sweep(W, U[:, 1])
if np.argmin(PHI) + 1 != 18:                      # turn the sweep round so that the 18 members come first
    ORDER, PHI = sweep(W, -U[:, 1])
B = int(np.argmin(PHI))
assert B + 1 == 18 and math.isclose(PHI[B], 10 / 76) and round(PHI[B], 4) == 0.1316
assert set(ORDER[:18]) == set(np.nonzero(~HI)[0]) | {8}       # the officer's club and member 9
assert [round(L2 / 2, 4), round(math.sqrt(2 * L2), 4)] == [0.0661, 0.5143]

rng = Rng(20261909)
PTS = []
for _ in range(100):
    g = random_graph(rng, 10, 0.4)
    ev, u = smallest(lsym(g))
    phi_g = min_conductance(g)
    _, ph = sweep(g, u[:, 1])
    assert ev[1] / 2 <= phi_g + 1e-12 and phi_g <= ph.min() + 1e-12 and ph.min() <= math.sqrt(2 * ev[1]) + 1e-12
    PTS.append((ev[1], phi_g, ph.min()))
PTS = np.array(PTS)
assert sum(p[2] <= p[1] + 1e-12 for p in PTS) == 62
assert round(max(PTS[:, 2] / PTS[:, 1]), 4) == 1.5055
assert round(min(PTS[:, 1] / (PTS[:, 0] / 2)), 4) == 1.1385
XMAX = 1.05 * PTS[:, 0].max()
assert 0.6 < XMAX < 0.8 and PTS[:, 0].min() > 0.05 and math.sqrt(2 * XMAX) > 1
assert all(p - l / 2 < math.sqrt(2 * l) - p for l, g, s in PTS for p in (g, s))   # nearer the lower curve

ALT = ("Two panels. Left: a broken line of 33 conductances against j, high at both ends and low in the middle, "
       "with its least value 0.13 at j = 18 marked by a ring, between two dashed horizontal lines at 0.07 and 0.51. "
       "Right: 100 pairs of marks against lambda_2, filled dots for the conductance of the graph and rings for the "
       "best sweep set, often on top of each other. All marks lie between the lower curve lambda / 2 and the "
       "upper curve, the square root of 2 lambda, and nearer the lower one.")


@figure("c5-spc-cheeger", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def cheeger(a, b):
    a.axes(0, 34, 0, 1.05, xlabel="j", ylabel=r"\varphi", xticks=[1, 10, 18, 25, 33], yticks=[0.5, 1],
           over=0.08)
    for v in (L2 / 2, math.sqrt(2 * L2)):
        a.segment((0, v), (34, v), color="muted", width=0.5, dash="dashed")
    # the labels sit where the broken line is far from the dashed lines: high at j = 4, low at j = 16
    assert PHI[3] > 0.5 and PHI[15] < 0.25
    a.label((4, L2 / 2), r"\lambda_2 / 2", pos="above", size="scriptsize")
    a.label((16, math.sqrt(2 * L2)), r"\sqrt{2 \lambda_2}", pos="above", size="scriptsize")
    a.path([(j + 1, p) for j, p in enumerate(PHI)], color="series1", width=0.8)
    a.point((18, PHI[B]), color="ink", hollow=True, r=3.2)
    for j, p in enumerate(PHI):
        a.point((j + 1, p), color="series1", r=1.1)
    a.caption = "the sweep on the karate club"
    ymax = math.sqrt(2 * XMAX)
    b.axes(0, XMAX, 0, ymax, xlabel=r"\lambda_2", ylabel=r"\varphi", xticks=[0.2, 0.4, 0.6], yticks=[0.5, 1],
           over=0.05)
    xs = np.linspace(0, XMAX, 60)
    b.path([(x, x / 2) for x in xs], color="muted", width=0.6, dash="dashed")
    b.path([(x, math.sqrt(2 * x)) for x in xs], color="muted", width=0.6, dash="dashed")
    for l2, pg, ps in PTS:
        b.point((l2, ps), color="series2", hollow=True, r=1.9)
        b.point((l2, pg), color="series1", r=1.0)
    b.caption = "100 random graphs"
