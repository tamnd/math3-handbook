---
title: Summary
---

- Each complex $1$-form on a Riemann surface is the sum of a form of type $(1, 0)$, locally $f \, dz$, and one of type $(0, 1)$, locally $f \, d\bar{z}$. The exterior derivative splits as $d = \partial + \bar{\partial}$, and a smooth function is holomorphic exactly when $\bar{\partial} f = 0$ (@def:sdf-type, @def:sdf-dolbeault, @prop:sdf-holomorphic-dbar).
- A holomorphic or meromorphic differential is locally $f \, dz$ with $f$ holomorphic or meromorphic. Its order at a point does not depend on the chart, and the quotient of two meromorphic differentials is a meromorphic function (@def:sdf-holomorphic-differential, @def:sdf-meromorphic-differential, @def:sdf-order, @prop:sdf-quotient).
- $dz$ has a double pole at $\infty$ on $\mathbb{P}^1$ and no zero or pole on a torus. On $\mathbb{P}^1$ the only holomorphic differential is $0$ (@prop:sdf-sphere-dz, @prop:sdf-torus-dz).
- On $y^2 = h(x)$ of genus $g \geq 1$ the $x^j \, dx/y$ with $0 \leq j \leq g - 1$ are holomorphic and independent. On a smooth plane curve of degree $d \geq 3$ the forms $P \, dx/f_y$ with $\deg P \leq d - 3$ are, a space of dimension $(d - 1)(d - 2)/2$ (@prop:sdf-hyperelliptic-differentials, @thm:sdf-plane-curve-differentials).
- On a compact surface of genus $g$ with a nonconstant meromorphic function, each nonzero meromorphic differential has degree $2g - 2$ (@thm:sdf-degree).
- A form of type $(1, 0)$ is closed exactly when it is holomorphic. The period of a closed form depends only on the homology class, and the form is $dF$ on $X$ exactly when all periods are $0$ (@thm:sdf-closed, @thm:sdf-period-map, @def:sdf-period).
- The periods of $dz$ on $\mathbb{C}/\Lambda$ are $\Lambda$. A real period of $dx/y$ on a cubic with three real roots is $2 \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})$ (@ex:sdf-torus-periods, @eq:sdf-agm-period, @alg:sdf-agm, @alg:sdf-loop-integral).
- The residue of a differential does not depend on the chart, and on a compact surface the residues add up to $0$. So no elliptic function has one simple pole and no other (@def:sdf-residue, @prop:sdf-residue-chart, @thm:sdf-residue-theorem, @prop:sdf-elliptic-residue).
- The star operator turns covectors by a right angle and depends only on the complex structure. The inner product $\int \omega \wedge \star \bar{\eta}$ is defined on smooth $1$-forms with compact support. For a nonzero holomorphic $\omega$ on a compact surface, $i \int \omega \wedge \bar{\omega} > 0$. The two types are orthogonal (@def:sdf-star, @prop:sdf-star-conformal, @def:sdf-inner-product, @thm:sdf-positivity, @prop:sdf-orthogonal).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\omega^{1,0}$, $\omega^{0,1}$ | the parts of a $1$-form $\omega$ of type $(1, 0)$ and $(0, 1)$ | @sec:sdf-forms |
| $\partial$, $\bar{\partial}$ | the two parts of the exterior derivative; $\bar{\partial}$ is the Dolbeault operator | @sec:sdf-forms |
| $\Omega(X)$ | the vector space of the holomorphic differentials on $X$ | @sec:sdf-holomorphic |
| $\operatorname{ord}_p \omega$ | the order of a meromorphic differential $\omega$ at $p$ | @sec:sdf-holomorphic |
| $\deg \omega$ | the sum of the orders of $\omega$ on a compact surface | @sec:sdf-degree |
| $\operatorname{per}_\omega$ | the period map $H_1(X, \mathbb{Z}) \to \mathbb{C}$ of a closed form $\omega$ | @sec:sdf-integration |
| $\operatorname{Res}_p \omega$ | the residue of $\omega$ at $p$ | @sec:sdf-residues |
| $\star \omega$ | the star operator on $1$-forms, $\star (P \, dx + Q \, dy) = - Q \, dx + P \, dy$ | @sec:sdf-star |
| $\langle \omega, \eta \rangle$ | the inner product $\int_X \omega \wedge \star \bar{\eta}$ of $1$-forms with compact support | @sec:sdf-star |
