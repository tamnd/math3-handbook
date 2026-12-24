---
title: Summary
---

- A line through two rational points of a cubic meets it in a third; the tangent at $(3, 5)$ on $y^2 = x^3 - 2$ gives $(129/100, 383/1000)$ (@prop:cubc-fermat-tangent).
- The projective plane $\mathbb{P}^2(K)$ is the set of lines through the origin of $K^3$ (@def:cubc-projective-plane); $\mathbb{P}^2(\mathbb{F}_2)$ has seven points and seven lines (@prop:cubc-fp-plane). A curve is given by a homogeneous polynomial (@def:cubc-projective-curve); a Weierstrass cubic has one point $O$ at infinity (@ex:cubc-weierstrass-infinity).
- A line not in a curve of degree $d$ meets it in at most $d$ points counted with multiplicity (@def:cubc-multiplicity), exactly $d$ over an algebraically closed field (@thm:cubc-line-cubic). The tangent at a nonsingular point $R$ is $F_X(R)X + F_Y(R)Y + F_Z(R)Z = 0$ (@lem:cubc-taylor), a flex is a point where it meets three times (@def:cubc-flex), and $O$ is one (@ex:cubc-o-flex). A conic meets a curve of degree $d$ in $2d$ points (@prop:cubc-bezout-conic), the case $e = 2$ of Bézout (@rem:cubc-bezout).
- A singular point is a point where the gradient vanishes (@def:cubc-singular), tested in the chart by $f = f_x = f_y = 0$ (@thm:cubc-singular-test). If the cubic is not three concurrent lines, it is a node or a cusp (@def:cubc-node-cusp), and both are parametrized (@prop:cubc-node-cusp). For $2 \neq 0$, $y^2 = f(x)$ is nonsingular exactly when $\Delta(f) \neq 0$ (@prop:cubc-weierstrass-smooth), but not in characteristic 2 (@pit:cubc-char-two).
- A nonsingular cubic contains no line (@lem:cubc-no-line). The rule gives $P * Q$ and $P + Q = O * (P * Q)$ (@def:cubc-chord-tangent), rational when $P$ and $Q$ are (@thm:cubc-rational-third), with the formulas of @sec:cubc-chord-tangent and @alg:cubc-third.
- The rational points of $y^2 = x^3 - x$ are $O$, $(0, 0)$ and $(\pm 1, 0)$ (@prop:cubc-e3-points). So it has no rational parametrization (@thm:cubc-not-rational), and its function field is not purely transcendental (@cor:cubc-function-field).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{P}^2(K)$ | the projective plane over the field $K$ | @sec:cubc-projective |
| $\mathbb{P}^1(K)$ | the projective line over the field $K$ | @sec:cubc-projective |
| $[x : y : z]$ | the point of the projective plane spanned by $(x, y, z)$ | @sec:cubc-projective |
| $C(L)$ | the points of the curve $C$ with coordinates in the field $L$ | @sec:cubc-projective |
| $O$ | the point $[0 : 1 : 0]$ at infinity of a Weierstrass cubic | @sec:cubc-projective |
| $I_R(C, L)$ | the intersection multiplicity of the curve $C$ and the line $L$ at $R$ | @sec:cubc-intersection |
| $\nabla F$ | the gradient $(F_X, F_Y, F_Z)$ of a homogeneous polynomial | @sec:cubc-intersection |
| $P * Q$ | the third point of the line through $P$ and $Q$ on a cubic | @sec:cubc-chord-tangent |
| $P + Q$ | the sum $O * (P * Q)$ of two points of a Weierstrass cubic | @sec:cubc-chord-tangent |
