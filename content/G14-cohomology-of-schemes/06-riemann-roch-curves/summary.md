---
title: Summary
---

- The degree of a vector bundle of rank $r$ is $\deg\mathcal{E} = \chi(\mathcal{E}) - r\chi(\mathcal{O}_C)$. It is additive, and $\deg\mathcal{O}_C(D) = \dim_k\Gamma(D, \mathcal{O}_D)$ (@thm:rrcv-degree). A finite morphism multiplies it by its own degree (@prop:rrcv-pullback). A line bundle is ample exactly if its degree on each component is positive (@prop:rrcv-ample).
- On every projective curve $h^0(\mathcal{E}) - \dim_k\operatorname{Hom}(\mathcal{E}, \omega^\circ) = \deg\mathcal{E} + r(1 - p_a)$. If $\omega^\circ$ is invertible, its degree is $2p_a - 2$ (@thm:rrcv-riemann-roch). For a smooth curve of genus $g$ this is $h^0(D) - h^0(K - D) = \deg D + 1 - g$.
- On a smooth curve of genus $g$ a line bundle of degree at least $2g$ is globally generated, and from the degree $2g + 1$ on it is very ample (@thm:rrcv-embedding).
- A smooth curve of genus $0$ is a conic. It is $\mathbb{P}^1$ if it has a rational point (@prop:rrcv-genus-zero). A curve of genus $1$ with a rational point is a smooth plane cubic, and its points form the group $\operatorname{Pic}^0(E)$ (@prop:rrcv-genus-one).
- A singular point adds $\delta_P$ to the arithmetic genus (@prop:rrcv-singular-genus). A node adds $k^\times$ to the Picard group, and a cusp adds $k$ (@thm:rrcv-singular-picard). At a node the sections of $\omega^\circ$ have simple poles with opposite residues (@prop:rrcv-nodal-dualizing).
- For a finite separable morphism of degree $n$ between smooth geometrically connected curves over a perfect field we have $2g_C - 2 = n(2g_D - 2) + \sum_P d_P\deg P$ (@thm:rrcv-hurwitz). Here $d_P = e_P - 1$ if the ramification is tame, and $d_P \geq e_P$ if it is wild (@prop:rrcv-different). If $m$ is prime to the characteristic $p$, the curve $y^p - y = x^m$ has the genus $(p-1)(m-1)/2$ (@ex:rrcv-artin-schreier).
- A special divisor has $h^0(D) - 1 \leq \frac{1}{2}\deg D$. Equality holds only for $0$, for $K$ and for the multiples of the hyperelliptic pencil (@thm:rrcv-clifford).
- For $g \geq 2$ the sections of $\Omega_C$ embed $C$ in $\mathbb{P}^{g-1}$ exactly if $C$ is not hyperelliptic (@thm:rrcv-canonical). For $g = 3$ and $g = 4$ the canonical curves are the smooth complete intersections of the types $(4)$ and $(2, 3)$ (@prop:rrcv-low-genus).
- Each vector bundle on a regular curve has a filtration by line bundles (@prop:rrcv-filtration). On a curve of genus $1$ there is a bundle $\mathcal{F}_2$ of rank $2$ and degree $0$ that is not a sum of line bundles (@prop:rrcv-elliptic-extension).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\deg\mathcal{E}$ | the degree of a locally free sheaf on a curve | @sec:rrcv-degree |
| $e_P$ | the ramification index of a morphism at $P$ | @sec:rrcv-degree |
| $K$ | a canonical divisor | @sec:rrcv-riemann-roch |
| $h^i(D)$ | the dimension of $H^i(C, \mathcal{O}_C(D))$ | @sec:rrcv-riemann-roch |
| $D \sim E$ | linear equivalence, $\mathcal{O}_C(D) \cong \mathcal{O}_C(E)$ | @sec:rrcv-riemann-roch |
| $\operatorname{Pic}^0(E)$ | the group of the classes of degree $0$ on a curve of genus $1$ | @sec:rrcv-embedding |
| $\widetilde{C}$ | the normalization of a reduced curve $C$ | @sec:rrcv-singular |
| $\delta_P$ | the dimension of $\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P}$ | @sec:rrcv-singular |
| $d_P$ | the exponent of the different at $P$ | @sec:rrcv-hurwitz |
| $R$ | the ramification divisor $\sum_P d_PP$ | @sec:rrcv-hurwitz |
| $\varphi_K$ | the morphism to $\mathbb{P}^{g-1}$ given by the sections of $\Omega_C$ | @sec:rrcv-canonical |
| $\mathcal{F}_2$ | the nonsplit extension of $\mathcal{O}_E$ by $\mathcal{O}_E$ | @sec:rrcv-bundles |
