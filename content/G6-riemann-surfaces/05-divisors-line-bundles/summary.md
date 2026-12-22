---
title: Summary
---

- A divisor is a finite sum of points with integer coefficients, and its degree is the sum of the coefficients. The divisor of a nonzero function on a compact surface has degree $0$, and it determines the function up to a constant factor (@def:divl-divisor, @def:divl-degree, @def:divl-principal, @thm:divl-principal-degree).
- Two divisors are linearly equivalent if they differ by the divisor of a function. The canonical divisors form one class, of degree $2g - 2$ (@def:divl-linear-equivalence, @def:divl-canonical).
- On $\mathbb{P}^1$ a divisor is principal exactly when its degree is $0$. On $\mathbb{C}/\Lambda$ its points must also add up to $0$, and $\operatorname{Cl}^0(\mathbb{C}/\Lambda)$ is isomorphic to $\mathbb{C}/\Lambda$ (@prop:divl-sphere-classes, @prop:divl-torus-classes).
- $L(D)$ is the space of the functions $f$ with $\operatorname{div} f + D \geq 0$. Its dimension $l(D)$ depends only on the class of $D$, is $0$ for $\deg D < 0$ and at most $\deg D + 1$ for $\deg D \geq 0$ (@def:divl-space, @thm:divl-dimension-bound).
- For $\deg D = d > 0$, $l(D)$ is $d + 1$ on the sphere and $d$ on a torus. On $y^2 = h(x)$ with $\deg h = 2g + 1$ the $x^i y^j$ with $j \leq 1$ and $2i + (2g + 1) j \leq n$ form a basis of $L(n \infty)$ (@prop:divl-sphere-spaces, @prop:divl-torus-spaces, @prop:divl-hyperelliptic-basis, @alg:divl-basis, @alg:divl-divisor).
- The line bundle $O(D)$ has the transition functions $f_i/f_j$ of local equations. Its holomorphic sections are $L(D)$, and $O(D) \cong O(E)$ exactly when $D \sim E$ (@def:divl-line-bundle, @def:divl-bundle-of-divisor, @thm:divl-bundle-divisor).
- Every holomorphic line bundle on a compact surface has a nonzero meromorphic section, so it is some $O(D)$. This is stated without proof (@thm:divl-meromorphic-section).
- The sections of $K_X$ are the differentials. On $\mathbb{P}^1$ the tautological bundle is $O(-1)$ and the canonical bundle is $O(-2)$ (@prop:divl-canonical-bundle, @ex:divl-tautological, @ex:divl-canonical-sphere).
- The degree of a line bundle with a nonzero meromorphic section is $\frac{i}{2 \pi} \int_X \bar{\partial} \partial \log h$ for each hermitian metric $h$. The Fubini-Study metric gives $\deg O(1) = 1$ (@def:divl-bundle-degree, @thm:divl-degree-curvature, @prop:divl-fubini-study).
- A basis of $L(D)$ with $l(D) = n + 1 \geq 1$ gives a holomorphic map $\varphi_D$ to $\mathbb{P}^n$. If $|D|$ is base point free, hyperplanes pull back to the divisors in $|D|$. On a torus $|3 [0]|$ gives an embedding as a smooth cubic (@def:divl-linear-system, @thm:divl-linear-system-map, @prop:divl-torus-cubic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Div}(X)$ | the group of the divisors on $X$ | @sec:divl-divisors |
| $\deg(D)$ | the degree of the divisor $D$, also written $\deg D$; $\deg L$ is the degree of a line bundle $L$ | @sec:divl-divisors |
| $D \ge E$ | the divisor $D - E$ has no negative coefficient | @sec:divl-divisors |
| $\operatorname{div} f$ | the divisor of a function, a differential or a section of a line bundle | @sec:divl-divisors |
| $D \sim E$ | $D$ and $E$ are linearly equivalent | @sec:divl-divisors |
| $\operatorname{Cl}(X)$ | the divisor class group; $\operatorname{Cl}^0(X)$ is the part of degree $0$ | @sec:divl-divisors |
| $K$ | a canonical divisor | @sec:divl-divisors |
| $S(D)$ | the sum of the points of a divisor on $\mathbb{C}/\Lambda$ | @sec:divl-divisors |
| $L(D)$, $l(D)$ | the space of the functions $f$ with $\operatorname{div} f + D \geq 0$, and its dimension | @sec:divl-spaces |
| $O(D)$ | the line bundle of $D$; on $\mathbb{P}^1$, $O(n) = O(n \infty)$ | @sec:divl-bundles |
| $K_X$ | the canonical bundle of $X$ | @sec:divl-bundles |
| $\Theta$ | the curvature $\bar{\partial} \partial \log h_i$ of a hermitian metric | @sec:divl-degree |
| $\lvert D \rvert$ | the complete linear system of $D$ | @sec:divl-linear-systems |
| $\varphi_D$ | the map to projective space given by a basis of $L(D)$ | @sec:divl-linear-systems |
