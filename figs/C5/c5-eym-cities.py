"""C5, Chapter 3, fig:eym-cities. Classical scaling of the 20 cities from their squared great-circle distances on a
sphere of radius 6371 km. Left: the configuration in the plane from the two largest eigenvalues of B = -J D J / 2,
with the names. Right: the 190 distances of the plane against the great-circle distances, with the line of
equality. The program checks that B has 10 positive and 9 negative eigenvalues, that the top two hold 75.07 percent
of the positive ones and the top three 95.42 percent, that London and Lagos, 5020 km apart, land 668 km apart, that
Sydney and Auckland, 2156 km apart, land 3575 km apart, and that the chord distances in R^3 give back the points to
1e-9 km."""

import numpy as np

from _eym import EARTH_RADIUS, cities, classical_mds, great_circle
from mhb.figlib import FULL, figure

NAMES, LL = cities()
DG, U = great_circle(LL)
LAM, Y = classical_mds(DG ** 2, 2)
assert (LAM > 1e-9 * LAM[0]).sum() == 10 and (LAM < -1e-9 * LAM[0]).sum() == 9
assert round(LAM[:2].sum() / LAM[LAM > 0].sum(), 4) == 0.7507
assert round(LAM[:3].sum() / LAM[LAM > 0].sum(), 4) == 0.9542
DE = np.sqrt(((Y[:, None] - Y[None]) ** 2).sum(-1))
IU = np.triu_indices(20, 1)


def pair(a, b):
    i, j = NAMES.index(a), NAMES.index(b)
    return round(DG[i, j]), round(DE[i, j])


assert pair("London", "Lagos") == (5020, 668) and pair("Sydney", "Auckland") == (2156, 3575)
DC = EARTH_RADIUS * np.sqrt(((U[:, None] - U[None]) ** 2).sum(-1))
LC, YC = classical_mds(DC ** 2, 3)
assert np.abs(np.sqrt(((YC[:, None] - YC[None]) ** 2).sum(-1)) - DC).max() < 1e-9
# Flip the axes so that Europe is at the top and the Americas on the left, as on a map.
Y = Y * np.sign([Y[NAMES.index("Tokyo"), 0], Y[NAMES.index("London"), 1]])
SHOW = {"London": "left", "Paris": "above left", "Moscow": "below", "Istanbul": "above", "Cairo": "right",
        "Lagos": "below", "Nairobi": "right", "Johannesburg": "below", "Mumbai": "right", "Beijing": "above",
        "Tokyo": "below", "Singapore": "above", "Jakarta": "below", "Sydney": "right", "Auckland": "below",
        "Los Angeles": "right", "New York City": "above", "Mexico City": "below", "Lima": "left",
        "Sao Paulo": "right"}

ALT = ("Left: twenty labelled dots, a flat map of the cities. Europe, Africa and Moscow crowd at the top, with London "
       "close to Lagos. Asia runs down the right side to Sydney and Auckland at the bottom right. The Americas lie on "
       "the left, from New York down to Lima and Sao Paulo. Right: 190 dots of distance in the plane against distance "
       "on the sphere, from 0 to 19000 km. Many lie near the diagonal line, but some fall far below it.")


@figure("c5-eym-cities", size=(FULL, 2.9), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def cities_map(a, b):
    for y, name in zip(Y, NAMES):
        a.point(tuple(y), color="accent", r=1.3)
        a.text(tuple(y), name, pos=SHOW[name], size="scriptsize")
    a.caption = "the plane of the top two eigenvectors"
    b.axes(0, 20000, 0, 20000, xlabel=r"\text{sphere}", ylabel=r"\text{plane}", xticks=[5000, 10000, 15000],
           yticks=[5000, 10000, 15000], over=600)
    b.path([(0, 0), (19500, 19500)], color="muted", dash="dashed")
    for i, j in zip(*IU):
        b.point((DG[i, j], DE[i, j]), color="accent", r=0.9)
    b.caption = "distances in km"
