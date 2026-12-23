---
title: Summary
---

- If the residue extension of $L/K$ is separable, then $\mathcal{O}_L = \mathcal{O}_K[x]$ for one element $x$ (@thm:lrmg-monogenic). So one element measures all automorphisms.
- $G_i$ consists of the automorphisms that are trivial on $\mathcal{O}_L/\Pi^{i + 1}$. $G/G_0$ is the group of the residue extension, and $H_i = H \cap G_i$ for a subgroup $H$ (@prop:lrmg-lower).
- $G_0/G_1$ is isomorphic to a subgroup of $\ell^\times$, and $G_i/G_{i + 1}$ to a subgroup of $\ell$ for $i \geq 1$ (@thm:lrmg-quotients). So $G_1$ is the only Sylow $p$-subgroup of $G_0$, and each finite Galois group over a local field is solvable (@cor:lrmg-solvable).
- The image of $G_u$ in a quotient $G/H$ has the number $\varphi_{L/M}(u)$ (@thm:lrmg-herbrand). The Herbrand functions compose in towers (@prop:lrmg-tower).
- In the upper numbering the groups pass to quotients without a change of the number (@thm:lrmg-upper), also for infinite extensions (@cor:lrmg-infinite). For abelian groups the upper breaks are whole numbers. This is the theorem of Hasse and Arf, stated without proof (@thm:lrmg-hasse-arf).
- For $\mathbb{Q}_p(\zeta_{p^n})$ the group $G^v$ for $v \geq 0$ consists of the $a \equiv 1 \pmod{p^m}$, where $m$ is the least whole number $\geq v$ (@prop:lrmg-cyclotomic).
- For a cyclic extension of prime degree $r$ of local fields the norm group has the index $r$ (@thm:lrmg-norm-index). The norm is bijective on each level of the units except at the break (@lem:lrmg-norm-filtration).
- The Newton polygon of $g(\Pi x + \Pi)$ for an Eisenstein polynomial $g(x)$ shows all breaks (@prop:lrmg-ramification-polygon, @alg:lrmg-breaks).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $i_G(\sigma)$ | the smallest valuation of $\sigma(y) - y$ for $y \in \mathcal{O}_L$ | @sec:lrmg-lower |
| $G_u$ | the ramification group in the lower numbering | @sec:lrmg-lower |
| $\theta_i$ | the map $\sigma \mapsto \frac{\sigma(\Pi)}\Pi$ on $G_i/G_{i + 1}$ | @sec:lrmg-quotients |
| $\varphi_{L/K}$ | the Herbrand function | @sec:lrmg-herbrand |
| $\psi_{L/K}$ | the inverse of the Herbrand function | @sec:lrmg-herbrand |
| $G^v$ | the ramification group in the upper numbering | @sec:lrmg-upper |
| $N_m$ | the norm on the level $m$ of the units | @sec:lrmg-norm-index |

## The main examples

| Extension | orders of $G_0, G_1, \dots$ | lower breaks | upper breaks |
| --- | --- | --- | --- |
| the field $\mathbb{Q}_2(\sqrt3)$ over $\mathbb{Q}_2$ | $2, 2, 1$ | $1$ | $1$ |
| the field $\mathbb{Q}_2(\sqrt2)$ over $\mathbb{Q}_2$ | $2, 2, 2, 1$ | $2$ | $2$ |
| the field $\mathbb{Q}_2(\zeta_8)$ over $\mathbb{Q}_2$ | $4, 4, 2, 2, 1$ | $1, 3$ | $1, 2$ |
| the field $\mathbb{Q}_3(\zeta_9)$ over $\mathbb{Q}_3$ | $6, 3, 3, 1$ | $0, 2$ | $0, 1$ |
| the field $\mathbb{Q}_3(\sqrt[3]2, \zeta_3)$ over $\mathbb{Q}_3$ | $6, 3, 1$ | $0, 1$ | $0, \frac12$ |
| the field $\mathbb{Q}_3(\sqrt[3]3, \zeta_3)$ over $\mathbb{Q}_3$ | $6, 3, 3, 3, 1$ | $0, 3$ | $0, \frac32$ |
