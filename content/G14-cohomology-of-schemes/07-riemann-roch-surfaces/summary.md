---
title: Summary
---

- On a smooth projective surface $X$ the number $\mathcal{L} \cdot \mathcal{M} = \chi(\mathcal{O}_X) - \chi(\mathcal{L}^{-1}) - \chi(\mathcal{M}^{-1}) + \chi(\mathcal{L}^{-1} \otimes \mathcal{M}^{-1})$ is symmetric and bilinear on $\operatorname{Pic} X$. For a curve $C$ it is $C \cdot \mathcal{M} = \deg\mathcal{M}|_C$ (@thm:rrsf-pairing). For two curves without a common component it is a sum of local numbers (@prop:rrsf-local).
- The theorem of Riemann and Roch is $\chi(D) = \frac{1}{2}D \cdot (D - K) + \chi(\mathcal{O}_X)$ (@thm:rrsf-riemann-roch). The adjunction formula is $2p_a(C) - 2 = C \cdot (C + K)$ (@cor:rrsf-adjunction). If $D^2 > 0$ and $D \cdot H > 0$, then a multiple of $D$ is effective (@cor:rrsf-effective).
- A regular local ring of dimension $2$ is factorial (@thm:rrsf-factorial). So each Weil divisor on a smooth surface has local equations (@cor:rrsf-divisors).
- The blow-up of a point adds a curve $E \cong \mathbb{P}^1$ with $E^2 = -1$. The Picard group gets one summand $\mathbb{Z}$, and $K_{\widetilde{X}} \sim \pi^\ast K_X + E$ (@thm:rrsf-blow-up). A curve of multiplicity $m$ loses $\frac{m(m - 1)}{2}$ in $p_a$ (@cor:rrsf-multiplicity). After finitely many blow-ups the strict transform is smooth (@cor:rrsf-resolution).
- On the plane blown up in six points there are $27$ classes with $D^2 = -1$ and $K \cdot D = -1$ (@prop:rrsf-six-points).
- If $H$ is ample and $D \cdot H = 0$, then $D^2 \leq 0$, with equality only for $D \equiv 0$ (@thm:rrsf-hodge-index). So $D^2H^2 \leq (D \cdot H)^2$ (@cor:rrsf-hodge-inequality).
- $D$ is ample if and only if $D^2 > 0$ and $D \cdot C > 0$ for all curves $C$ (@thm:rrsf-nakai-moishezon). The second condition does not imply the first (@ex:rrsf-mumford).
- A divisor $D$ on $C \times C'$ with the products $a$ and $b$ with the fibres of the two projections has $D^2 \leq 2ab$ (@prop:rrsf-castelnuovo-severi). This gives $|N - (q + 1)| \leq 2g\sqrt{q}$ for a curve of genus $g$ over $\mathbb{F}_q$ (@thm:rrsf-weil-bound).
- A blow-up keeps $\chi(\mathcal{O}_X)$, $q$ and $p_g$, and it lowers $K^2$ by $1$ (@prop:rrsf-birational). A geometrically ruled surface over a curve of genus $g$ has $q = g$, $p_g = 0$ and $K^2 = 8(1 - g)$ (@prop:rrsf-ruled). Noether's formula is $12\chi(\mathcal{O}_X) = K^2 + e(X)$ (@thm:rrsf-noether, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C \cdot D$ | the intersection number of two divisors or invertible sheaves | @sec:rrsf-intersection |
| $K$ | a canonical divisor of the surface | @sec:rrsf-riemann-roch |
| $h^i(D)$ | the dimension of $H^i(X, \mathcal{O}_X(D))$ | @sec:rrsf-riemann-roch |
| $p_g$ | the geometric genus $h^0(X, \omega_X)$ | @sec:rrsf-riemann-roch |
| $q$ | the irregularity $h^1(X, \mathcal{O}_X)$, and in @sec:rrsf-weil the number of elements of a finite field | @sec:rrsf-riemann-roch |
| $D \equiv E$ | numerical equivalence, $D \cdot C = E \cdot C$ for all curves $C$ | @sec:rrsf-index |
| $\operatorname{Num} X$ | the group of divisors up to numerical equivalence | @sec:rrsf-index |
| $\operatorname{NS}(X)$ | the Néron-Severi group | @sec:rrsf-index |
| $\Gamma_f$ | the graph of a morphism of curves, a curve on their product | @sec:rrsf-weil |
| $e(X)$ | the alternating sum $2\chi(\mathcal{O}_X) - \chi(\Omega_X)$ of the numbers $h^j(X, \Omega_X^i)$ | @sec:rrsf-invariants |
