---
title: Summary
---

- Over a complete discrete valuation ring, lifts of generators of $M/\pi M$ generate each separated module $M$ (@lem:lcdv-generators). So the products $w_i\Pi^j$ are a basis of a larger ring (@prop:lcdv-larger-ring), and a local field of characteristic $0$ is a finite extension of $\mathbb{Q}_p$ of degree $e_Kf$ (@prop:lcdv-over-qp).
- For a perfect residue field of characteristic $p$ there is exactly one multiplicative choice of representatives, $[a] = \lim x_n^{p^n}$ (@thm:lcdv-teichmuller). For a finite field these are $0$ and the $q - 1$ roots of unity of order prime to $p$ (@cor:lcdv-teichmuller-finite).
- If $K$ and $k$ have the same characteristic and $k$ is perfect, then $K \cong k((t))$ (@thm:lcdv-equal-characteristic). In characteristic $p$ the coefficient field is unique.
- We have $U_K/U_K^{(1)} \cong k^\times$, and $U_K^{(n)}/U_K^{(n + 1)} \cong k$ for $n \geq 1$ (@prop:lcdv-filtration).
- The $p$-th power maps the level $n$ to $\min(pn, n + e_K)$, except at the critical level $\frac{e_K}{p - 1}$ (@lem:lcdv-p-power). Only there can roots of unity of order $p$ occur (@cor:lcdv-p-roots).
- In mixed characteristic $\log$ is a homomorphism on $U_K^{(1)}$. Its kernel is the group of roots of unity of $p$-power order, and for $n > \frac{e_K}{p - 1}$ it is an isomorphism $U_K^{(n)} \to \mathfrak{m}_K^n$ with the inverse $\exp$ (@thm:lcdv-log-exp).
- In characteristic $0$ we have $U_K^{(1)} \cong \mu_{p^r} \times \mathbb{Z}_p^d$ with $d = [K : \mathbb{Q}_p]$ (@thm:lcdv-units-zero). In characteristic $p$ it is a product of countably many copies of $\mathbb{Z}_p$ (@thm:lcdv-units-p).
- The $m$-th powers have the index $m\lvert \mu_m(K) \rvert/\lvert m \rvert_K$ in $K^\times$ if the characteristic does not divide $m$ (@thm:lcdv-power-index). There are $4$ square classes for odd $q$, and $2^{d + 2}$ for an extension of $\mathbb{Q}_2$ of degree $d$.
- A local field is a finite extension of $\mathbb{Q}_p$ or a field $\mathbb{F}_q((t))$ (@thm:lcdv-classification).
- The series of $\log$ with $T$ terms needs $\log_pT$ extra digits, rounded down (@alg:lcdv-log).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e_K$ | the absolute ramification index of K, the valuation of p | @sec:lcdv-opening |
| $[a]$ | the Teichmüller representative of an element a of the residue field | @sec:lcdv-teichmuller |
| $U_K^{(n)}$ | the n-th higher unit group, the units that are 1 modulo the n-th power of a uniformizer | @sec:lcdv-filtration |
| $\log u$ | the p-adic logarithm of a principal unit u | @sec:lcdv-logarithm |
| $\exp x$ | the p-adic exponential, the sum of x^n/n! for x of large valuation | @sec:lcdv-logarithm |
| $u^a$ | the power of a principal unit u with an exponent a in Z_p | @sec:lcdv-units |
| $\mu_m(K)$ | the group of the elements x of K with x^m = 1 | @sec:lcdv-powers |
