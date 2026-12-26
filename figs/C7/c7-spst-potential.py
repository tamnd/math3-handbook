"""C7, Chapter 3, fig:spst-potential. Three routes from A to G in the plane of length and potential.

The potential of a town is 15 minus its distance to G. A route is drawn through the points (length so far, potential).
The program checks that the potential is feasible, and that the horizontal distance of the end from the diagonal is the
sum of the reduced lengths of the route."""

from mhb.figlib import WIDE, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
PI = {"A": 0, "B": 3, "C": 6, "D": 11, "E": 7, "F": 9, "G": 15, "H": 3}
assert all(abs(PI[r[0]] - PI[r[1]]) <= km for r, km in ROAD.items())
km = lambda u, v: ROAD.get(u + v) or ROAD[v + u]
ROUTES = {"ACDG": (15, 0), "ABEDG": (17, 2), "ABCDG": (19, 4)}
POINTS = {}
for route, (length, loss) in ROUTES.items():
    pts, x, reduced = [(0, 0)], 0, 0
    for u, v in zip(route, route[1:]):
        x += km(u, v)
        reduced += km(u, v) + PI[u] - PI[v]
        pts.append((x, PI[v]))
    assert (x, reduced) == (length, loss) and pts[-1] == (15 + loss, 15)
    POINTS[route] = pts

ALT = ("A coordinate system with the length from 0 to 20 to the right and the potential from 0 to 15 upward. Three "
       "broken lines start at A = (0, 0). The solid line of the route ACDG goes on the diagonal through C = (6, 6) and D "
       "= (11, 11) to G = (15, 15). The dashed line of ABEDG goes through B = (5, 3), E = (9, 7) and D = (13, 11) to G = "
       "(17, 15). The dotted line of ABCDG goes through B = (5, 3), C = (10, 6) and D = (15, 11) to G = (19, 15).")


@figure("c7-spst-potential", size=(WIDE, 3.1), alt=ALT)
def potential(c):
    c.axes(0, 20, 0, 15, xlabel=r"\text{length}", ylabel=r"\pi", xticks=[5, 10, 15, 20], yticks=[5, 10, 15], grid=True)
    for route, dash, width in (("ACDG", "solid", 1.6), ("ABEDG", "dashed", 1.2), ("ABCDG", "dotted", 1.4)):
        pts = POINTS[route]
        c.polyline(pts, color="accent", width=width, dash=dash)
        for v, p in zip(route, pts):
            if v == "A" or (v == "B" and route == "ABCDG"):
                continue
            c.point(p, v, pos="above left" if route == "ACDG" else "below right", r=1.8, size="footnotesize")
    c.point((0, 0), r=1.8)
    c.label((0, 0), "A", pos="below left", size="footnotesize")
