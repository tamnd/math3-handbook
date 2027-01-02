---
title: Summary
---

- $R[x; \sigma, \delta]$ has the basis $1, x, x^2, \dots$ over $R$, with coefficients on the left and $x r = \sigma(r) x + \delta(r)$. Here $\sigma$ is an endomorphism and $\delta$ a $\sigma$-derivation (@def:skpl-skew-polynomial-ring). The ring exists for all such $\sigma$, $\delta$ and has a universal property (@prop:skpl-existence).
- If $R$ is a domain and $\sigma$ is one to one, degrees add and the ring is a domain (@prop:skpl-domain). Over a division ring, left division always works and right division needs $\sigma$ onto (@prop:skpl-division).
- If $\sigma$ is an automorphism and $R$ is left (right) Noetherian, so is $R[x; \sigma, \delta]$ (@thm:skpl-hilbert). For $\sigma(y) = y^2$ this fails (@ex:skpl-not-onto).
- The quantum plane has $y x = q x y$ and the basis $x^i y^j$. Its center is $k$, or $k[x^l, y^l]$ if $q$ has order $l$ (@prop:skpl-centre). The quantum torus is simple exactly when $q$ is not a root of unity (@thm:skpl-torus-simple).
- If $y x = q x y$, then $(x + y)^n = \sum_i \binom{n}{i}_{q} x^i y^{n-i}$, and $(x + y)^l = x^l + y^l$ for $q$ of order $l \geq 2$ (@prop:skpl-binomial).
- If $R$ is a $\delta$-simple $\mathbb{Q}$-algebra and $\delta$ is not inner, then $R[x; \delta]$ is simple (@thm:skpl-derivation-simple). This gives $A_n$ again (@ex:skpl-weyl-simple).
- In the quantum Weyl algebra, $y x - q x y = 1$. For $q \neq 0, 1$ the element $1 + (q - 1) x y$ is normal and the ring is not simple (@prop:skpl-quantum-weyl).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R[x; \sigma, \delta]$ | the skew polynomial ring | @sec:skpl-construction |
| $L_n$ | the leading coefficients of degree $n$ of an ideal, with $0$ | @sec:skpl-hilbert |
| $k_q[x, y]$ | the quantum plane | @sec:skpl-quantum-plane |
| $k_q[x^{\pm 1}, y^{\pm 1}]$ | the quantum torus | @sec:skpl-quantum-plane |
| $\binom{n}{i}_{q}$ | the Gaussian binomial | @sec:skpl-binomial |
| $[m]_q$, $[m]_q!$ | the $q$-integer and its factorial | @sec:skpl-binomial |
| $A_1^q(k)$ | the quantum Weyl algebra | @sec:skpl-quantum-weyl |
