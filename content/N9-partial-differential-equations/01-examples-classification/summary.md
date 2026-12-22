---
title: Summary
---

- The solution of a partial differential equation has free functions where an ordinary equation has free constants. The order, and the classes linear, semilinear and quasilinear, are read from the terms of the highest order (@def:pcl-order-linear).
- A balance law is the equation $u_t + \operatorname{div} \mathbf{F} = f$ (@prop:pcl-balance). With a law for the flux it gives the transport, heat, wave and Laplace equations.
- In two variables the sign of $b^2 - ac$ gives the type, which does not depend on the coordinates (@def:pcl-types, @prop:pcl-invariant). Near a point of constant type there are canonical forms: $v_{\xi\eta}$, $v_{\eta\eta}$ or $v_{\xi\xi} + v_{\eta\eta}$ plus lower terms (@thm:pcl-canonical).
- In $n$ variables the type comes from the signs of the eigenvalues of the principal symbol (@def:pcl-symbol, @def:pcl-types-n, @prop:pcl-sylvester).
- On a surface that is not characteristic the Cauchy data and the equation give all second derivatives. On a characteristic surface they do not (@def:pcl-characteristic-surface, @prop:pcl-cauchy-data).
- A problem is well posed if it has a solution, only one, and the solution depends continuously on the data (@def:pcl-well-posed). The Cauchy problem for the Laplace equation is not well posed (@prop:pcl-hadamard).
- A linear system $u_t = Lu$ of order $1$ in $x$ with holomorphic coefficients and data has the solution $\sum t^k L^k u_0/k!$ for $|t| < \delta/(eC)$, and no other holomorphic solution (@thm:pcl-kovalevskaya). Second-order equations that can be solved for $u_{tt}$ have this form (@cor:pcl-second-order).
- For the heat equation, $t = 0$ is characteristic, and the data $1/(1 + x^2)$ give a series that diverges for each $t \ne 0$ (@prop:pcl-heat-diverges).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D^\alpha u$ | the partial derivative of u with the multi-index alpha | @sec:pcl-opening |
| $\nu$ | the outward unit normal of a boundary, or the unit normal of a surface | @sec:pcl-models |
| $Q$ | the quadratic form a p^2 + 2b pq + c q^2 of the terms of order 2 | @sec:pcl-two-variables |
| $\sigma(x, \xi)$ | the principal symbol of a linear operator | @sec:pcl-principal-symbol |
| $n_+$, $n_-$, $n_0$ | the numbers of positive, negative and zero eigenvalues of the symbol | @sec:pcl-principal-symbol |
| $P_r$ | the polydisc of radius r about 0 | @sec:pcl-kovalevskaya |
| $\lVert v \rVert_r$ | the largest size of the components of v on P_r | @sec:pcl-kovalevskaya |
