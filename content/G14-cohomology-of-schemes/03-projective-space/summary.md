---
title: Summary
---

- The Čech complex of $\mathcal{O}(m)$ is a sum of complexes $C_{N(a)}^\bullet$ over the monomials $x^a$. Only $N(a) = \varnothing$ and $N(a) = \{0, \dots, n\}$ give cohomology (@thm:cpsp-cohomology).
- So $H^0(\mathbb{P}^n_A, \mathcal{O}(m))$ has the monomials of degree $m$ as a basis, $H^n$ has the monomials with all exponents negative, and all other groups are $0$. This holds over every ring $A$ and commutes with base change.
- The Euler characteristic of $\mathcal{O}(m)$ is $\binom{m+n}{n}$ as a polynomial in $m$ (@cor:cpsp-numbers).
- The product $H^0(\mathcal{O}(m)) \times H^n(\mathcal{O}(-m-n-1)) \to A\eta$ is perfect (@thm:cpsp-pairing). With $\omega$ in place of $\mathcal{O}(-n-1)$ there is a trace map that does not depend on coordinates (@prop:cpsp-trace).
- For a complete intersection $X$ of dimension $D \geq 1$ only $H^0$ and $H^D$ of $\mathcal{O}_X(m)$ can be nonzero, and all forms on $X$ come from $\mathbb{P}^n$ (@thm:cpsp-intersection). So $X$ is connected (@cor:cpsp-connected).
- Bott's formula: $h^q(\Omega^p(m))$ is nonzero only for $q = 0$ and $m > p$, for $q = p$ and $m = 0$, and for $q = n$ and $m < p - n$ (@thm:cpsp-bott).
- Each vector bundle on $\mathbb{P}^1_k$ is a sum of line bundles, unique up to order (@thm:cpsp-splitting). Row and column operations on the transition matrix find the splitting type (@cor:cpsp-matrix).
- On $\mathbb{P}^n_k$ a bundle is a sum of line bundles exactly if the groups $H^i(\mathcal{E}(m))$ with $0 < i < n$ are all $0$ (@thm:cpsp-horrocks).
- For $\pi : \mathbb{P}(\mathcal{E}) \to Y$ we have $\pi_\ast\mathcal{O}(m) = \operatorname{Sym}^m\mathcal{E}$, and the only other direct image of $\mathcal{O}(m)$ is $R^{r-1}\pi_\ast\mathcal{O}(m)$ (@thm:cpsp-projective-bundle).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h^i(\mathcal{F})$ | the dimension of $H^i(X, \mathcal{F})$ over the field $k$ | @sec:cpsp-opening |
| $N(a)$ | the set of the places $j$ with $a_j < 0$ | @sec:cpsp-cohomology |
| $C_N^\bullet$ | the part of the Čech complex for the monomials with $N(a) = N$ | @sec:cpsp-cohomology |
| $\chi(\mathcal{O}(m))$ | the Euler characteristic $\sum_i (-1)^ih^i(\mathcal{O}(m))$ | @sec:cpsp-cohomology |
| $\eta$ | the class of $\frac{1}{x_0 \cdots x_n}$ in $H^n(\mathcal{O}(-n-1))$ | @sec:cpsp-pairing |
| $\sigma$ | the form $\sum_i (-1)^ix_i\,dx_0 \wedge \dots \wedge \widehat{dx_i} \wedge \dots \wedge dx_n$ | @sec:cpsp-pairing |
| $t$ | the trace map $H^n(P, \omega) \to A$, and $x_1/x_0$ in Section 3.6 | @sec:cpsp-pairing |
| $\Omega^p$ | the sheaf $\Lambda^p\Omega_{P/A}$ of the differential forms of degree $p$ | @sec:cpsp-pairing |
| $\mathcal{K}_p$ | the sheaf $\Lambda^pV \otimes \mathcal{O}(-p)$ of the Koszul complex | @sec:cpsp-bott |
| $\operatorname{Sym}^m\mathcal{E}$ | the symmetric power of a locally free sheaf | @sec:cpsp-projective-bundles |
