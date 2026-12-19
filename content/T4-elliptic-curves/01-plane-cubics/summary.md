---
title: Summary
---

- A line through two rational points of a cubic $y^2 = x^3 + ax^2 + bx + c$ meets it in a third rational point, since the three roots of the restricted cubic add up to $m^2 - a$. The tangent at $(3, 5)$ on $y^2 = x^3 - 2$ gives $(129/100, 383/1000)$ (@prop:cubc-fermat-tangent).
- The projective plane $\mathbb{P}^2(K)$ is the set of lines through the origin of $K^3$, with points $[x : y : z]$ (@def:cubc-projective-plane). The chart $z \neq 0$ is the affine plane, and $Z = 0$ is the line at infinity. Two distinct lines meet in one point. $\mathbb{P}^2(\mathbb{F}_2)$ has seven points and seven lines (@prop:cubc-fp-plane).
- A projective plane curve is given by a homogeneous polynomial (@def:cubc-projective-curve). The Weierstrass cubic $Y^2Z = X^3 + aXZ^2 + bZ^3$ has one point at infinity, $O = [0 : 1 : 0]$ (@ex:cubc-weierstrass-infinity). Over $\mathbb{F}_p$ the points are found by trying the $p^2 + p + 1$ points of the plane (@alg:cubc-proj).
- The intersection multiplicity of a line and a curve at a point is the exponent of a linear factor of the restriction (@def:cubc-multiplicity). A line not in a curve of degree $d$ meets it in at most $d$ points, and in exactly $d$ over an algebraically closed field (@thm:cubc-line-cubic).
- At a point with $\nabla F \neq 0$ the tangent line is $\nabla F(R) \cdot X = 0$ (@lem:cubc-taylor). A flex is a point where the tangent meets three times (@def:cubc-flex); $O$ is a flex of every Weierstrass cubic (@ex:cubc-o-flex).
- A conic $v^{\mathsf T}Sv = 0$ with $S$ invertible meets a curve of degree $d$ in $2d$ points (@prop:cubc-bezout-conic). Bézout's theorem gives $de$ points for curves of degrees $d$ and $e$ (@rem:cubc-bezout).
- A singular point is a point where all partial derivatives vanish (@def:cubc-singular); in the chart the test is $f = f_x = f_y = 0$ (@thm:cubc-singular-test). A singular point of a cubic is a node or a cusp, unless the cubic is three lines (@def:cubc-node-cusp). The node $y^2 = x^3 + x^2$ and the cusp $y^2 = x^3$ are parametrized by $(t^2 - 1, t^3 - t)$ and $(t^2, t^3)$ (@prop:cubc-node-cusp).
- For $2 \neq 0$, the cubic $y^2 = f(x)$ is nonsingular exactly when $\Delta(f) \neq 0$, and $\Delta(x^3 + ax + b) = -4a^3 - 27b^2$ (@prop:cubc-weierstrass-smooth). The running curves have $\Delta = -108$, $-27$, $4$ and $37/16$. In characteristic 2 the form $y^2 = f(x)$ is always singular (@pit:cubc-char-two).
- A nonsingular cubic contains no line (@lem:cubc-no-line). The chord-and-tangent rule takes $P * Q$, the third point of the line through $P$ and $Q$, and $P + Q = O * (P * Q)$ (@def:cubc-chord-tangent). If $P$ and $Q$ have coordinates in $K$, so do $P * Q$ and $P + Q$ (@thm:cubc-rational-third).
- On $y^2 = x^3 + ax + b$: $\lambda = (y_2 - y_1)/(x_2 - x_1)$ or $(3x_1^2 + a)/(2y_1)$, $x_3 = \lambda^2 - x_1 - x_2$, $y_3 = y_1 + \lambda(x_3 - x_1)$, and $P + Q = (x_3, -y_3)$. The point $O$ is a zero, and $-(x, y) = (x, -y)$ (@sec:cubc-chord-tangent). @alg:cubc-third computes the third point without a slope.
- The rational points of $y^2 = x^3 - x$ are $O$, $(0, 0)$ and $(\pm 1, 0)$, by Fermat's descent (@prop:cubc-e3-points). So the curve has no rational parametrization (@thm:cubc-not-rational), and its function field is not purely transcendental (@cor:cubc-function-field).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{P}^2(K)$ | the projective plane over the field K | @sec:cubc-projective |
| $\mathbb{P}^1(K)$ | the projective line over the field K | @sec:cubc-projective |
| $[x : y : z]$ | the point of the projective plane spanned by $(x, y, z)$ | @sec:cubc-projective |
| $C(L)$ | the points of the curve C with coordinates in the field L | @sec:cubc-projective |
| $O$ | the point $[0 : 1 : 0]$ at infinity of a Weierstrass cubic | @sec:cubc-projective |
| $I_R(C, L)$ | the intersection multiplicity of the curve C and the line L at R | @sec:cubc-intersection |
| $\nabla F$ | the gradient $(F_X, F_Y, F_Z)$ of a homogeneous polynomial | @sec:cubc-intersection |
| $P * Q$ | the third point of the line through P and Q on a cubic | @sec:cubc-chord-tangent |
| $P + Q$ | the sum $O * (P * Q)$ of two points of a Weierstrass cubic | @sec:cubc-chord-tangent |
