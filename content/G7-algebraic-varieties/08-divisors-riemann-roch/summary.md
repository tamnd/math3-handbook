---
title: Summary
---

- At each point of a smooth projective curve a nonzero function has an order (@def:cdiv-order). Every rational map from such a curve to a projective variety is a morphism (@prop:cdiv-extend).
- Every finitely generated field of transcendence degree $1$ over $k$ is the field of functions of one smooth projective curve, up to isomorphism (@thm:cdiv-model). The points of the curve are the discrete valuation rings of the field that contain $k$ and have the whole field as field of fractions (@prop:cdiv-points).
- A nonconstant morphism of degree $n$ has $n$ points in every fibre, counted with the ramification indices (@thm:cdiv-degree). So the divisor of a function has degree $0$ (@cor:cdiv-degree-zero).
- The space $L(D)$ has dimension at most $\deg D + 1$ if $\deg D \ge 0$ (@prop:cdiv-bound), and dimension $0$ if $\deg D < 0$.
- The defect $\deg D + 1 - l(D)$ is bounded, and its largest value is the genus $g$. For $\deg D$ large the defect is equal to $g$ (@thm:cdiv-riemann).
- The index of speciality $i(D) = g - (\deg D + 1 - l(D))$ is the number of independent conditions on polar parts (@prop:cdiv-index). The linear forms on repartitions that are $0$ on functions have dimension $1$ over $k(C)$ (@prop:cdiv-dual). Their divisors form the canonical class.
- The Riemann-Roch theorem: $l(D) - l(K - D) = \deg D + 1 - g$ (@thm:cdiv-riemann-roch). So $l(K) = g$ and $\deg K = 2g - 2$, and $l(D) = \deg D + 1 - g$ if $\deg D \ge 2g - 1$ (@cor:cdiv-canonical-degree).
- If $\deg D \ge 2g + 1$, then $\varphi_D$ is an isomorphism onto a smooth curve in a projective space (@prop:cdiv-large-degree). Curves of genus $0$ are isomorphic to $\mathbb{P}^1$, and curves of genus $1$ to smooth plane cubics (@prop:cdiv-low-genus).
- In characteristic $0$ the residues of a differential have the sum $0$ (@prop:cdiv-residues), and the divisors of the nonzero differentials are the canonical divisors (@prop:cdiv-canonical). Both are true in every characteristic, by the method of @exr:cdiv-tate.
- A smooth plane curve of degree $d$ has genus $(d - 1)(d - 2)/2$ (@thm:cdiv-plane-genus).
- In characteristic $0$ a morphism $C \to C'$ of degree $n$ gives $2g(C) - 2 = n(2g(C') - 2) + \sum_p(e_p - 1)$ (@thm:cdiv-hurwitz).
- Over $\mathbb{C}$ the genus is the number of handles of the Riemann surface, and the classes and spaces $L(D)$ are the same as in G6 (@prop:cdiv-link).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{ord}_p f$ | the order of $f$ at the point $p$ | @sec:cdiv-curves |
| $\operatorname{div} f$ | the divisor of the function $f$ | @sec:cdiv-degree |
| $n_p(D)$, $\deg D$ | the coefficient of $p$ in $D$, and the sum of the coefficients | @sec:cdiv-degree |
| $e_p$, $\deg\varphi$ | the ramification index at $p$, and the degree of the morphism $\varphi$ | @sec:cdiv-degree |
| $D \sim E$ | $D - E$ is the divisor of a function | @sec:cdiv-degree |
| $\operatorname{Cl}(C)$, $\operatorname{Cl}^0(C)$ | the group of the classes of divisors, and of the classes of degree $0$ | @sec:cdiv-degree |
| $L(D)$, $l(D)$ | the functions $f$ with $\operatorname{div} f + D \ge 0$ together with $0$, and the dimension of this space | @sec:cdiv-spaces |
| $\lvert D\rvert$, $\varphi_D$ | the linear system of $D$, and the map that a basis of $L(D)$ gives | @sec:cdiv-spaces |
| $s(D)$ | the defect $\deg D + 1 - l(D)$ | @sec:cdiv-riemann |
| $g$ | the genus | @sec:cdiv-riemann |
| $\mathcal{R}$, $\mathcal{R}(D)$ | the repartitions, and those whose poles $D$ allows | @sec:cdiv-repartitions |
| $i(D)$ | the index of speciality | @sec:cdiv-repartitions |
| $\Omega(D)$, $\Omega$ | the linear forms on repartitions that are $0$ on $k(C)$ and on $\mathcal{R}(D)$, and the union of these spaces | @sec:cdiv-repartitions |
| $K$ | a canonical divisor | @sec:cdiv-repartitions |
| $\operatorname{res}_p\omega$ | the residue of $\omega$ at $p$ | @sec:cdiv-differentials |
