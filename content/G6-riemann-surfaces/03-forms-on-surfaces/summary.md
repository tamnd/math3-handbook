---
title: Summary
---

- Each complex $1$-form on a Riemann surface is the sum of a form of type $(1, 0)$, locally $f \, dz$, and one of type $(0, 1)$, locally $f \, d\bar{z}$. A smooth function is holomorphic exactly when $\bar{\partial} f = 0$ (@def:sdf-type, @def:sdf-dolbeault, @prop:sdf-holomorphic-dbar).
- A holomorphic or meromorphic differential is locally $f \, dz$ with $f$ holomorphic or meromorphic. Its order at a point does not depend on the chart (@def:sdf-holomorphic-differential, @def:sdf-meromorphic-differential, @def:sdf-order).
- On $y^2 = h(x)$ of genus $g \geq 1$ the $x^j \, dx/y$ with $0 \leq j \leq g - 1$ are holomorphic and independent. On a smooth plane curve of degree $d \geq 3$ the forms $P \, dx/f_y$ with $\deg P \leq d - 3$ are, a space of dimension $(d - 1)(d - 2)/2$ (@prop:sdf-hyperelliptic-differentials, @thm:sdf-plane-curve-differentials).
- On a compact surface of genus $g$ with a nonconstant meromorphic function, each nonzero meromorphic differential has degree $2g - 2$ (@thm:sdf-degree).
- A form of type $(1, 0)$ is closed exactly when it is holomorphic. The period of a closed form depends only on the homology class, and the form is $dF$ on $X$ exactly when all periods are $0$ (@thm:sdf-closed, @thm:sdf-period-map, @def:sdf-period).
- The periods of $dz$ on $\mathbb{C}/\Lambda$ are $\Lambda$. A real period of $dx/y$ on a cubic with three real roots is $2 \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})$ (@ex:sdf-torus-periods, @eq:sdf-agm-period, @alg:sdf-agm, @alg:sdf-loop-integral).
- The residue of a differential does not depend on the chart, and on a compact surface the residues add up to $0$ (@def:sdf-residue, @prop:sdf-residue-chart, @thm:sdf-residue-theorem).
- The star operator turns covectors by a right angle and depends only on the complex structure. The inner product $\int \omega \wedge \star \bar{\eta}$ is defined on smooth $1$-forms with compact support. The two types are orthogonal, and $i \int \omega \wedge \bar{\omega} > 0$ for a nonzero holomorphic $\omega$ on a compact surface (@def:sdf-star, @prop:sdf-star-conformal, @def:sdf-inner-product, @thm:sdf-positivity, @prop:sdf-orthogonal).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\omega^{1,0}$ | the part of a $1$-form $\omega$ of type $(1, 0)$; the part of type $(0, 1)$ is $\omega^{0,1}$ | @sec:sdf-forms |
| $\partial \omega$ | for a function $f$, $\partial f$ is the part of type $(1, 0)$ of $df$; for a $1$-form, $\partial \omega = d(\omega^{0,1})$ | @sec:sdf-forms |
| $\bar{\partial} \omega$ | the Dolbeault operator: for a function $f$, $\bar{\partial} f$ is the part of type $(0, 1)$ of $df$; for a $1$-form, $\bar{\partial} \omega = d(\omega^{1,0})$ | @sec:sdf-forms |
| $\Omega(X)$ | the vector space of the holomorphic differentials on $X$ | @sec:sdf-holomorphic |
| $\operatorname{ord}_p \omega$ | the order of a meromorphic differential $\omega$ at $p$ | @sec:sdf-holomorphic |
| $\deg(\omega)$ | the sum of the orders of $\omega$ | @sec:sdf-degree |
| $\operatorname{per}_\omega$ | the period map $H_1(X, \mathbb{Z}) \to \mathbb{C}$ of a closed form $\omega$ | @sec:sdf-integration |
| $\operatorname{Res}_p \omega$ | the residue of $\omega$ at $p$ | @sec:sdf-residues |
| $\star \omega$ | the star operator on $1$-forms, $\star (P \, dx + Q \, dy) = - Q \, dx + P \, dy$ | @sec:sdf-star |
| $\langle \omega, \eta \rangle$ | the inner product $\int_X \omega \wedge \star \bar{\eta}$ of $1$-forms with compact support | @sec:sdf-star |
