---
title: Summary
---

- A curve in the plane is a piecewise smooth map $z(t)$, with the length $\int |z'(t)| \, dt$ (@eq:cint-length).
- The contour integral $\int_\gamma f(z) \, dz = \int f(z(t)) z'(t) \, dt$ (@def:cint-contour-integral) is a pair of line integrals of N2.
- Over a circle, $\oint (z - c)^n \, dz$ is $2\pi i$ for $n = -1$ and $0$ for all other integers $n$ (@prop:cint-circle-powers).
- The length estimate $|\int_\gamma f| \le M L(\gamma)$ (@thm:cint-estimate) lets uniform limits and series pass under the integral (@prop:cint-uniform-limit), and the coefficients of a power series are integrals over circles (@eq:cint-coefficients).
- The trapezoid rule on a circle (@alg:cint-trapezoid) has an error that falls geometrically with the number of points (@eq:cint-trapezoid-error).
- A primitive gives $\int_\gamma f = F(\text{end}) - F(\text{start})$ (@thm:cint-primitive-integral). A continuous function on a region has a primitive if and only if its integrals along closed curves vanish (@thm:cint-primitive-exists).
- Goursat's theorem (@thm:cint-goursat): the integral of a holomorphic function along the boundary of a triangle is $0$. One point where $f$ is only continuous is allowed.
- Cauchy's theorem on a star-shaped region (@thm:cint-cauchy-disc): a holomorphic function has a primitive, and its integral along each closed curve is $0$.
- The index $n(\gamma, a) = \frac{1}{2\pi i} \oint \frac{dz}{z - a}$ (@def:cint-index) is the winding number of N2. It is an integer, constant on the components of $\mathbb{C} \setminus \gamma^*$ and $0$ on the unbounded one (@thm:cint-index-integer).
- Homotopic closed curves give the same integral of a holomorphic function (@thm:cint-homotopy).
- On a simply connected region (@def:cint-simply-connected) every holomorphic function has a primitive (@thm:cint-simply-connected), and every holomorphic function with no zeros has a logarithm and roots (@cor:cint-log-simply-connected). Star-shaped regions are simply connected, and an annulus is not.
- The general form (@thm:cint-general): the integral of a holomorphic function along a cycle is $0$ when the cycle has the index $0$ about each point outside the region. On an annulus, the integrals along two circles about the centre agree (@eq:cint-annulus).
