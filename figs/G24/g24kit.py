"""Helpers for the figures of G24 Olympiad Geometry: points computed from the data of a figure, and the marks.

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from g24kit import ...

A point is a numpy array of shape (2,). A circle is a pair (centre, radius). A line is given by two of its points.
Each function computes its points; no point of a figure is placed by eye. The names follow the volume: a, b, c are
the sides opposite A, B, C, and O, G, H, I, N are the circumcentre, the centroid, the orthocentre, the incentre and
the centre of the nine-point circle.

    triangle_from_sides(a, b, c)        A, B, C with B at the origin, C on the positive x-axis, A above
    circumcircle(A, B, C)               (O, R);  incircle(A, B, C) (I, r);  excircle(A, B, C) (I_a, r_a)
    centroid, orthocentre, nine_point_centre, foot, touch_points, feet_of_altitudes
    line_meet(P, Q, R, S)               the point of the lines PQ and RS
    line_circle(P, Q, circle)           the points of the line PQ on the circle
    second_point(P, Q, circle)          for P on the circle: the other point of the line PQ (P for a tangent)
    circles_meet(c1, c2)                the points of two circles
    tangent_points(P, circle)           the points of contact of the tangents from P
    inverse(P, centre, k)               the inverse of P in the circle with this centre and radius k
    reflect(P, X, Y)                    the mirror image of P in the line XY
    dangle(A, B, C), dline(P, Q, R, S)  directed angles in degrees, in [0, 180)
    power(P, circle), radical_axis(c1, c2), radical_centre(c1, c2, c3)     powers and lines of equal power
    angle_mark, equal_angles, equal_lengths, right_mark, turn_arrow     marks on a Canvas of mhb.figlib

Run `python3 g24kit.py` for the self-test: it checks the incidences to 1e-9 on random figures and on the triangle with
the sides 13, 14 and 15.
"""

from __future__ import annotations

import math

import numpy as np

TOL = 1e-9


# ------------------------------------------------------------------------------------------------ points and lines
def pt(x: float, y: float) -> np.ndarray:
    return np.array([float(x), float(y)])


def dist(P, Q) -> float:
    return float(np.linalg.norm(np.asarray(P, float) - np.asarray(Q, float)))


def orient(A, B, C) -> float:
    """det(B - A, C - A): positive when A, B, C run counterclockwise, zero when they are collinear."""
    return float((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]))


def angle(A, B, C) -> float:
    """The ordinary angle ABC in degrees, from 0 to 180."""
    u, v = np.asarray(A, float) - B, np.asarray(C, float) - B
    c = float(u @ v) / (np.linalg.norm(u) * np.linalg.norm(v))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def incl(P, Q) -> float:
    """The angle of inclination of the line PQ in degrees, in [0, 180)."""
    return math.degrees(math.atan2(Q[1] - P[1], Q[0] - P[0])) % 180.0


def dline(P, Q, R, S) -> float:
    """The directed angle from the line PQ to the line RS in degrees, in [0, 180)."""
    return (incl(R, S) - incl(P, Q)) % 180.0


def dangle(A, B, C) -> float:
    """The directed angle ABC, from the line BA to the line BC, in degrees, in [0, 180)."""
    return dline(B, A, B, C)


def same_mod180(x: float, y: float, tol: float = TOL) -> bool:
    """x and y (degrees) differ by a multiple of 180."""
    d = (x - y) % 180.0
    return min(d, 180.0 - d) < tol


def midpoint(P, Q) -> np.ndarray:
    return (np.asarray(P, float) + np.asarray(Q, float)) / 2


def line_meet(P, Q, R, S) -> np.ndarray:
    """The common point of the lines PQ and RS. Raises ValueError for parallel lines."""
    P, Q, R, S = (np.asarray(X, float) for X in (P, Q, R, S))
    u, v = Q - P, S - R
    d = u[0] * v[1] - u[1] * v[0]
    if abs(d) < 1e-14:
        raise ValueError("the lines are parallel")
    w = R - P
    return P + (w[0] * v[1] - w[1] * v[0]) / d * u


def foot(P, X, Y) -> np.ndarray:
    """The foot of the perpendicular from P to the line XY."""
    P, X, Y = (np.asarray(Z, float) for Z in (P, X, Y))
    d = Y - X
    return X + float((P - X) @ d) / float(d @ d) * d


def reflect(P, X, Y) -> np.ndarray:
    """The mirror image of P in the line XY."""
    return 2 * foot(P, X, Y) - np.asarray(P, float)


def rotate(P, centre, deg: float) -> np.ndarray:
    """P turned about the centre through deg degrees, counterclockwise."""
    a = math.radians(deg)
    v = np.asarray(P, float) - centre
    return np.asarray(centre, float) + np.array([v[0] * math.cos(a) - v[1] * math.sin(a),
                                                  v[0] * math.sin(a) + v[1] * math.cos(a)])


# ------------------------------------------------------------------------------------------------ circles
def on_circle(circle, deg: float) -> np.ndarray:
    """The point of the circle at the polar angle deg about its centre."""
    O, r = circle
    return pt(O[0] + r * math.cos(math.radians(deg)), O[1] + r * math.sin(math.radians(deg)))


def circle_through(A, B, C):
    """The circle (centre, radius) through three points that are not collinear."""
    if abs(orient(A, B, C)) < 1e-14:
        raise ValueError("the points are collinear")
    M1, M2 = midpoint(A, B), midpoint(B, C)
    O = line_meet(M1, M1 + perp(B - A), M2, M2 + perp(C - B))
    return O, dist(O, A)


def perp(v) -> np.ndarray:
    """The vector v turned a quarter turn counterclockwise."""
    return np.array([-v[1], v[0]], float)


def line_circle(P, Q, circle) -> list[np.ndarray]:
    """The points of the line PQ on the circle, nearer to P first: two, one (a tangent) or none."""
    O, r = circle
    P = np.asarray(P, float)
    u = np.asarray(Q, float) - P
    u = u / np.linalg.norm(u)
    b = float((P - O) @ u)
    c = float((P - O) @ (P - O)) - r * r
    disc = b * b - c
    if disc < -1e-12:
        return []
    if abs(disc) <= 1e-12:
        return [P - b * u]
    s = math.sqrt(disc)
    return sorted([P + (-b - s) * u, P + (-b + s) * u], key=lambda X: dist(X, P))


def second_point(P, Q, circle) -> np.ndarray:
    """For a point P of the circle, the second point of the line PQ on it; P itself when the line is a tangent."""
    O, r = circle
    P = np.asarray(P, float)
    u = np.asarray(Q, float) - P
    t = -2 * float((P - O) @ u) / float(u @ u)
    return P + t * u


def circles_meet(c1, c2) -> list[np.ndarray]:
    """The common points of two circles with different centres: two, one or none."""
    (O1, r1), (O2, r2) = c1, c2
    d = dist(O1, O2)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h2 = r1 * r1 - a * a
    u = (np.asarray(O2, float) - O1) / d
    M = np.asarray(O1, float) + a * u
    if h2 < -1e-12:
        return []
    if abs(h2) <= 1e-12:
        return [M]
    h = math.sqrt(h2)
    return [M + h * perp(u), M - h * perp(u)]


def tangent_points(P, circle) -> list[np.ndarray]:
    """The points of contact of the two tangents from a point P outside the circle."""
    O, r = circle
    d = dist(P, O)
    if d <= r:
        raise ValueError("the point is not outside the circle")
    return circles_meet(circle, (midpoint(P, O), d / 2))


def inverse(P, centre, k: float) -> np.ndarray:
    """The inverse of P (not the centre) in the circle with this centre and the radius k."""
    v = np.asarray(P, float) - centre
    return np.asarray(centre, float) + k * k / float(v @ v) * v


def tangent_dir(circle, P) -> np.ndarray:
    """A unit vector along the tangent to the circle at its point P."""
    O, _ = circle
    v = perp(np.asarray(P, float) - O)
    return v / np.linalg.norm(v)


# ------------------------------------------------------------------------------------------------ triangles
def triangle_from_sides(a: float, b: float, c: float):
    """A, B, C with |BC| = a, |CA| = b, |AB| = c: B at the origin, C on the positive x-axis, A above it."""
    if not (a < b + c and b < c + a and c < a + b):
        raise ValueError("the sides do not make a triangle")
    x = (a * a + c * c - b * b) / (2 * a)
    return pt(x, math.sqrt(c * c - x * x)), pt(0, 0), pt(a, 0)


def sides(A, B, C):
    """(a, b, c) = (|BC|, |CA|, |AB|)."""
    return dist(B, C), dist(C, A), dist(A, B)


def circumcircle(A, B, C):
    return circle_through(A, B, C)


def centroid(A, B, C) -> np.ndarray:
    return (np.asarray(A, float) + B + C) / 3


def orthocentre(A, B, C) -> np.ndarray:
    return line_meet(A, foot(A, B, C), B, foot(B, C, A))


def nine_point_centre(A, B, C) -> np.ndarray:
    return midpoint(circumcircle(A, B, C)[0], orthocentre(A, B, C))


def feet_of_altitudes(A, B, C):
    """The feet of the altitudes from A, B, C."""
    return foot(A, B, C), foot(B, C, A), foot(C, A, B)


def incircle(A, B, C):
    """(I, r)."""
    a, b, c = sides(A, B, C)
    I = (a * np.asarray(A, float) + b * np.asarray(B, float) + c * np.asarray(C, float)) / (a + b + c)
    return I, abs(orient(A, B, C)) / (a + b + c)


def excircle(A, B, C):
    """The excircle opposite A, as (I_a, r_a). Call excircle(B, C, A) for the one opposite B."""
    a, b, c = sides(A, B, C)
    J = (-a * np.asarray(A, float) + b * np.asarray(B, float) + c * np.asarray(C, float)) / (-a + b + c)
    return J, abs(orient(A, B, C)) / (-a + b + c)


def touch_points(centre, A, B, C):
    """The feet of the perpendiculars from the centre of a tangent circle to the lines BC, CA, AB."""
    return foot(centre, B, C), foot(centre, C, A), foot(centre, A, B)


# ------------------------------------------------------------------------------------------------ marks
def angle_mark(cv, V, P, Q, n: int = 1, r: float = 9.0, color="ink", label=None, step: float = 2.2):
    """n arcs (r in points) in the ordinary angle PVQ, which is less than 180 degrees."""
    a, b = (P, Q) if orient(V, P, Q) > 0 else (Q, P)
    for k in range(n):
        cv.angle(V, a, b, r=r + k * step, color=color, label=label if k == n - 1 else None)


def equal_angles(cv, triples, n: int = 1, r: float = 9.0, color="ink"):
    """The same mark of n arcs in each angle (V, P, Q) of the list."""
    for V, P, Q in triples:
        angle_mark(cv, V, P, Q, n=n, r=r, color=color)


def equal_lengths(cv, pairs, n: int = 1, color="ink"):
    """The same mark of n strokes on each segment (P, Q) of the list."""
    for P, Q in pairs:
        cv.equal_marks(P, Q, n, color=color)


def right_mark(cv, V, P, Q, color="ink"):
    """The square mark of the right angle PVQ; asserts that it is a right angle."""
    assert abs(float((np.asarray(P, float) - V) @ (np.asarray(Q, float) - V))) < 1e-9 * (1 + dist(P, V) * dist(Q, V))
    cv.right_angle(V, P, Q, color=color)


def turn_arrow(cv, V, P, Q, r: float, color="accent", label=None, pos="auto", width=0.9):
    """An arrow on the circle of radius r (units of the canvas) about V, counterclockwise from the direction of the
    line VP to the direction of the line VQ, by the directed angle in [0, 180). Gives back the end point of the arc."""
    a0 = math.degrees(math.atan2(P[1] - V[1], P[0] - V[0]))
    t = dline(V, P, V, Q)
    pts = [V + r * np.array([math.cos(math.radians(a0 + s)), math.sin(math.radians(a0 + s))])
           for s in np.linspace(0.0, t, 40)]
    cv.path(pts, color=color, width=width, arrow="->")
    if label:
        mid = math.radians(a0 + t / 2)
        cv.label(V + r * np.array([math.cos(mid), math.sin(mid)]), label, pos=pos, color=color)
    return pts[-1]


# ------------------------------------------------------------------------------------------------ self-test
def power(P, circle) -> float:
    """The power |OP|^2 - r^2 of the point P with respect to the circle (O, r)."""
    O, r = circle
    v = np.asarray(P, float) - O
    return float(v @ v - r * r)


def radical_axis(c1, c2):
    """Two points K, K' of the radical axis of two circles with different centres; K is on the line of centres."""
    (O1, r1), (O2, r2) = c1, c2
    d = dist(O1, O2)
    u = (np.asarray(O2, float) - O1) / d
    K = np.asarray(O1, float) + (d * d + r1 * r1 - r2 * r2) / (2 * d) * u
    return K, K + perp(u)


def radical_centre(c1, c2, c3) -> np.ndarray:
    """The point with equal powers for three circles whose centres are not collinear."""
    rows, rhs = [], []
    for (Oi, ri) in (c2, c3):
        O1, r1 = c1
        rows.append(2 * (np.asarray(Oi, float) - O1))
        rhs.append(float(Oi @ Oi - ri * ri - O1 @ O1 + r1 * r1))
    return np.linalg.solve(np.array(rows), np.array(rhs))


def selftest(seed: int = 24, trials: int = 300) -> int:
    """Check the incidences to 1e-9 on random triangles and circles, and the triangle 13, 14, 15. Returns the number
    of checks."""
    rng = np.random.default_rng(seed)
    n = 0

    def ok(cond, what):
        nonlocal n
        n += 1
        if not cond:
            raise AssertionError(what)

    # the triangle 13, 14, 15: s = 21, K = 84, r = 4, R = 65/8, r_a = K/(s - a)
    A, B, C = triangle_from_sides(14, 15, 13)
    ok(np.allclose(A, (5, 12), atol=TOL), "A of 13, 14, 15")
    ok(abs(abs(orient(A, B, C)) / 2 - 84) < TOL, "K = 84")
    ok(abs(incircle(A, B, C)[1] - 4) < TOL, "r = 4")
    ok(abs(circumcircle(A, B, C)[1] - 65 / 8) < TOL, "R = 65/8")
    ok(np.allclose(circumcircle(A, B, C)[0], (7, 33 / 8), atol=TOL), "O = (7, 33/8)")
    ok(abs(excircle(A, B, C)[1] - 84 / 7) < TOL, "r_a = 12")
    for _ in range(trials):
        A, B, C = (rng.uniform(-3, 3, 2) for _ in range(3))
        if abs(orient(A, B, C)) < 0.5:
            continue
        O, R = circumcircle(A, B, C)
        ok(all(abs(dist(O, X) - R) < TOL for X in (A, B, C)), "circumcircle")
        I, r = incircle(A, B, C)
        for X, Y in ((B, C), (C, A), (A, B)):
            ok(abs(dist(I, foot(I, X, Y)) - r) < TOL, "incircle touches")
        J, ra = excircle(A, B, C)
        for F in touch_points(J, A, B, C):
            ok(abs(dist(J, F) - ra) < TOL, "excircle touches")
        ok(abs(dangle(B, A, I) - dangle(I, A, C)) < TOL or same_mod180(dangle(B, A, I), dangle(I, A, C)), "bisector")
        H = orthocentre(A, B, C)
        ok(abs(float((H - A) @ (C - B))) < TOL and abs(float((H - C) @ (B - A))) < TOL, "orthocentre")
        G = centroid(A, B, C)
        ok(abs(orient(O, G, H)) < 1e-8, "Euler line")
        Nc = nine_point_centre(A, B, C)
        for X in feet_of_altitudes(A, B, C) + (midpoint(A, B), midpoint(B, C), midpoint(C, A)):
            ok(abs(dist(Nc, X) - R / 2) < 1e-8, "nine-point circle")
        P = rng.uniform(-3, 3, 2)
        for X in line_circle(P, P + rng.uniform(-1, 1, 2), (O, R)):
            ok(abs(dist(O, X) - R) < TOL, "line and circle")
        S = second_point(A, P, (O, R))
        ok(abs(dist(O, S) - R) < TOL and abs(orient(A, P, S)) < 1e-8, "second point")
        T = second_point(A, A + tangent_dir((O, R), A), (O, R))
        ok(dist(T, A) < TOL, "a tangent gives back the point")
        c2 = (rng.uniform(-2, 2, 2), rng.uniform(0.5, 3))
        for X in circles_meet((O, R), c2):
            ok(abs(dist(O, X) - R) < TOL and abs(dist(c2[0], X) - c2[1]) < TOL, "two circles")
        if dist(P, O) > R + 0.1:
            for X in tangent_points(P, (O, R)):
                ok(abs(dist(O, X) - R) < TOL and abs(float((X - O) @ (X - P))) < 1e-8, "tangent from P")
        k = rng.uniform(0.5, 2)
        Pi = inverse(P, O, k)
        ok(abs(dist(O, P) * dist(O, Pi) - k * k) < 1e-8 and abs(orient(O, P, Pi)) < 1e-8, "inverse")
        Pr = reflect(P, A, B)
        ok(abs(dist(Pr, A) - dist(P, A)) < TOL and abs(dist(Pr, B) - dist(P, B)) < TOL, "reflection")
        ok(same_mod180(dangle(A, B, C) + dangle(B, C, A) + dangle(C, A, B), 0.0), "directed angle sum")
        ok(same_mod180(dangle(A, B, C), angle(A, B, C) if orient(A, B, C) < 0 else -angle(A, B, C)), "sign of an angle")
    return n


if __name__ == "__main__":
    print("g24kit: self-test passed,", selftest(), "checks")
