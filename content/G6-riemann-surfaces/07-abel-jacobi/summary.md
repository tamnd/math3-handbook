---
title: Summary
---

- The intersection number of two classes in $H_1(X, \mathbb{Z})$ is the cup product of their Poincaré duals. A canonical homology basis has $a_i \cdot b_j = \delta_{ij}$ and $a_i \cdot a_j = b_i \cdot b_j = 0$. Each compact surface has one, and on $y^2 = h(x)$ it comes from cycles over segments between roots of $h$ (@prop:ajac-intersection, @def:ajac-canonical-basis, @lem:ajac-crossing, @prop:ajac-hyperelliptic-basis).
- For closed forms $\int_X \theta \wedge \eta = \sum_i (A_i(\theta) B_i(\eta) - B_i(\theta) A_i(\eta))$. For a holomorphic $\omega \neq 0$ the number $\operatorname{Im} \sum_i \overline{A_i(\omega)} B_i(\omega)$ is positive (@thm:ajac-bilinear).
- The holomorphic differentials have a normalized basis with $\int_{a_k} \omega_j = \delta_{kj}$. The period matrix $Z_{kj} = \int_{b_k} \omega_j$ is symmetric with a positive definite imaginary part (@prop:ajac-normalized, @def:ajac-period-matrix, @prop:ajac-symmetric, @prop:ajac-positive, @alg:ajac-periods).
- The period vectors form a lattice $\Lambda$ in $\mathbb{C}^g$. The Jacobian is the complex torus $\mathbb{C}^g/\Lambda$, and the Abel-Jacobi map integrates the differentials from a base point (@thm:ajac-lattice, @def:ajac-jacobian, @def:ajac-abel-jacobi, @prop:ajac-torus-period).
- Abel's theorem: a divisor $D$ of degree $0$ is the divisor of a function if and only if $A(D) = 0$. For $g \geq 1$ the Abel-Jacobi map embeds $X$ in its Jacobian (@prop:ajac-trace, @lem:ajac-weak-solution, @thm:ajac-abel, @thm:ajac-embedding).
- The symmetric power $\operatorname{Sym}^d X$ is a compact complex manifold. Jacobi inversion: for $g \geq 1$ each point of the Jacobian is $A(p_1) + \dots + A(p_g)$. So the divisor classes of degree $0$ form the Jacobian (@def:ajac-symmetric-power, @prop:ajac-symmetric-power, @thm:ajac-inversion, @prop:ajac-classes).
- Each compact Riemann surface of genus $1$ is biholomorphic to a torus $\mathbb{C}/\Lambda$ (@thm:ajac-genus-one).
- The Riemann theta function converges since $\operatorname{Im} Z$ is positive definite. It is periodic under $\mathbb{Z}^g$ and gets a factor without zeros under $Z\mathbb{Z}^g$. In genus $1$ it has one simple zero modulo the lattice (@def:ajac-theta, @prop:ajac-theta-converges, @prop:ajac-theta-periodicity, @prop:ajac-theta-zero, @alg:ajac-theta).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \cdot b$ | the intersection number of two classes in $H_1(X, \mathbb{Z})$ | @sec:ajac-homology-basis |
| $A_i(\theta)$ | the integral of a closed form $\theta$ over the cycle $a_i$ | @sec:ajac-bilinear |
| $B_i(\theta)$ | the integral of a closed form $\theta$ over the cycle $b_i$ | @sec:ajac-bilinear |
| $Z$ | the period matrix, with $Z_{kj} = \int_{b_k} \omega_j$ | @sec:ajac-bilinear |
| $\Pi(c)$ | the vector of the integrals of $\omega_1, \dots, \omega_g$ over $c$ | @sec:ajac-jacobian |
| $\Lambda$ | the lattice of the vectors $\Pi(c)$ in $\mathbb{C}^g$ | @sec:ajac-jacobian |
| $\operatorname{Jac} X$ | the Jacobian $\mathbb{C}^g/\Lambda$ of $X$ | @sec:ajac-jacobian |
| $A(p)$, $A(D)$ | the Abel-Jacobi map, and its extension to divisors | @sec:ajac-jacobian |
| $\operatorname{Sym}^d X$ | the symmetric power of order $d$, the effective divisors of degree $d$ | @sec:ajac-inversion |
| $\theta(z, Z)$ | the Riemann theta function | @sec:ajac-theta |
