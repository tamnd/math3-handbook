---
title: Summary
---

- On an input of length $n$ a machine that visits at most $s \geq 1$ work cells has at most $(n + 2) \, 2^{cs}$ configurations (@lem:spcx-configurations).
- Let $S$ be space-constructible. If $S(n) \geq n + 1$, then $\mathrm{NTIME}(S) \subseteq \mathrm{SPACE}(S)$. If $S(n) \geq \log n$, then $\mathrm{NSPACE}(S)$ is contained in the union of the classes $\mathrm{DTIME}(2^{cS})$ (@thm:spcx-space-time).
- If $g(n) \geq \log n$ is space-constructible and $1 \leq f(n) = o(g(n))$, then $\mathrm{SPACE}(f) \subsetneq \mathrm{SPACE}(g)$ (@thm:spcx-hierarchy). So $\mathrm{L} \subsetneq \mathrm{PSPACE}$ (@cor:spcx-l-pspace).
- $\le_{\ell}$ is transitive (@prop:spcx-log-composition), and $\mathrm{PATH}$ is NL-complete (@thm:spcx-path-nl-complete).
- If $S(n) \geq \log n$ is space-constructible, then $\mathrm{NSPACE}(S) \subseteq \mathrm{SPACE}(S^2)$ (@thm:spcx-savitch) and $\mathrm{NSPACE}(S) = \mathrm{coNSPACE}(S)$ (@thm:spcx-immerman-szelepcsenyi). So $\mathrm{NPSPACE} = \mathrm{PSPACE}$ and $\mathrm{NL} = \mathrm{coNL}$.
- $\mathrm{TQBF}$ and generalized geography are PSPACE-complete under $\le_p$ (@thm:spcx-tqbf, @thm:spcx-geography).
- Let $p$ be prime and let $P$ be a polynomial over $\mathbb{F}_p$ with $\deg P < p - 1$. Then the sum of $P(\lambda \tau + v)$ over $\lambda = 1, \dots, p - 1$ is $-P(v)$ (@lem:spcx-dirty-sum). For $m \geq 1$ there are at least $m / \log(2m)$ primes up to $2m$ (@lem:spcx-primes).
- Take a tree of height at most $h$, with at most $d \geq 2$ children at each vertex and values of $b$ bits. If its data are computed in space $\sigma$, then the value of its root is computed in space $O(db + h \log(db) + \sigma)$ (@thm:spcx-cook-mertz).
- If $T(n) \geq n$ and if $\operatorname{bin}(T(n))$ is computed in space $O(\sqrt{T \log T})$, then $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(\sqrt{T \log T})$ (@thm:spcx-williams). So some set in $\mathrm{SPACE}(n)$ is in $\mathrm{DTIME}(n^{2 - \varepsilon})$ for no $\varepsilon > 0$ (@cor:spcx-williams-lower).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{SPACE}(S)$, $\mathrm{NSPACE}(S)$ | the sets decided in space $O(S(n))$, without and with guesses | @sec:spcx-classes |
| $\mathrm{L}$, $\mathrm{NL}$ | $\mathrm{SPACE}(\log n)$ and $\mathrm{NSPACE}(\log n)$ | @sec:spcx-classes |
| $\mathrm{PSPACE}$, $\mathrm{NPSPACE}$ | the sets decided in polynomial space, without and with guesses | @sec:spcx-classes |
| $A \le_{\ell} B$ | $A$ reduces to $B$ in logarithmic space | @sec:spcx-log-space |
| $\mathrm{PATH}$ | the path problem in a directed graph | @sec:spcx-log-space |
| $\mathrm{coNSPACE}(S)$, $\mathrm{coNL}$ | the complements of the sets in $\mathrm{NSPACE}(S)$ and in $\mathrm{NL}$ | @sec:spcx-counting |
| $R_i$, $r_i$ | the vertices that at most $i$ edges reach from $s$, and their number | @sec:spcx-counting |
| $\mathrm{TQBF}$ | the true quantified Boolean formulas | @sec:spcx-tqbf |
| $v_u$, $f_u$ | the value and the function of a vertex $u$ of a tree | @sec:spcx-tree |
| $q_j(i)$, $g_j(i)$ | the block of the head $j$ at the start of the interval $i$, and its move in this interval | @sec:spcx-williams |
