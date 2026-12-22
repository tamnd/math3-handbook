---
title: Summary
---

- If $a_1 + \dots + a_m = cm + O(m^b)$ with $0 \leq b < 1$, then $\sum a_mm^{-s}$ has at $s = 1$ a simple pole with residue $c$, or no pole when $c = 0$ (@thm:dzet-tauberian-easy).
- A bounded set $D \subset \mathbb{R}^n$ with a Lipschitz boundary has $\frac{v(D)}{\operatorname{covol}(\Lambda)}t^n + O(t^{n-1})$ points of $\Lambda$ in $tD$ (@thm:dzet-lattice-count).
- A cone $F$ holds $w_K$ elements of each orbit of the units, and its part of norm at most $1$ has the volume $2^{r_1}\pi^{r_2}R_K$ (@lem:dzet-cone).
- Each ideal class has $\kappa_KX + O(X^{1-1/n})$ ideals of norm at most $X$ (@thm:dzet-ideal-count).
- $\zeta_K(s)$ has at $s = 1$ the residue $\dfrac{2^{r_1}(2\pi)^{r_2}h_KR_K}{w_K\sqrt{\lvert d_K\rvert}}$ (@thm:dzet-class-number-formula).
- The zeta function of $\mathbb{Q}(\zeta_m)$ is the product of the $L(s, \chi^*)$ over the characters modulo $m$ (@thm:dzet-factorization). So $L(1, \chi) \neq 0$ for $\chi \neq 1$ (@cor:dzet-nonvanishing), and each class prime to $m$ contains infinitely many primes (@thm:dzet-dirichlet).
- For $d < -4$ we have $h = -\frac{1}{\lvert d\rvert}\sum a\chi_d(a)$ over $0 < a < \lvert d\rvert$. For $d > 0$ a sum of logarithms of sines gives $h\log\varepsilon$ (@thm:dzet-finite-formula). The Gauss sum of $\chi_d$ is $\sqrt d$ (@thm:dzet-gauss-sum).
- In a Galois extension of $\mathbb{Q}$ of degree $n$ the primes that split completely have the Dirichlet density $\frac1n$ (@thm:dzet-split-density), and they determine the field (@cor:dzet-bauer).
- Stated without proof: $\zeta_K$ continues to $\mathbb{C} \setminus \{1\}$ with a functional equation (@thm:dzet-functional-equation).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{N}(x)$ | the norm of a point of $\mathbb{R}^{r_1} \times \mathbb{C}^{r_2}$ | @sec:dzet-ideals |
| $F$, $F_1$ | the cone for the units, and its part with $\mathcal{N}(x) \leq 1$ | @sec:dzet-ideals |
| $I_K(X)$, $I_C(X)$ | the number of ideals of norm at most $X$, in $K$ and in the class $C$ | @sec:dzet-ideals |
| $\kappa_K$ | the residue of $\zeta_K$ divided by $h_K$ | @sec:dzet-ideals |
| $\zeta_K(s)$ | the Dedekind zeta function of $K$ | @sec:dzet-formula |
| $\chi^*$ | the primitive character behind $\chi$ | @sec:dzet-l-functions |
| $L(s, \chi)$ | the Dirichlet L-function of $\chi$ | @sec:dzet-l-functions |
| $G_d(k)$ | the Gauss sum of $\chi_d$ | @sec:dzet-quadratic |
| $\Lambda_K(s)$ | $\zeta_K(s)$ with its factors for the embeddings | @sec:dzet-functional-equation |
