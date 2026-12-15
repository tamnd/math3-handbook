---
title: Summary
---

- The extremal number $\operatorname{ex}(n, H)$ is the largest number of edges of an $H$-free graph on $n$ vertices.
- Mantel: $\operatorname{ex}(n, K_3) = \lfloor n^2/4 \rfloor$, and $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$ is the only extremal graph. A graph with $m$ edges has at least $m(4m - n^2)/(3n)$ triangles.
- The Turán graph $T_r(n)$ is complete $r$-partite with almost equal parts, and $t_r(n) \le (1 - \frac{1}{r}) \frac{n^2}{2}$. Turán: $\operatorname{ex}(n, K_{r+1}) = t_r(n)$, and $T_r(n)$ is the only extremal graph. Proofs: induction on a $K_r$, and Zykov symmetrization, which copies a vertex onto a vertex of larger degree.
- Caro-Wei: $\alpha(G) \ge \sum_v 1/(\deg v + 1)$, by a random order. In the complement it gives Turán's bound. Motzkin-Straus: the maximum of $\sum_{uv \in E} x_u x_v$ on the simplex is $\frac{1}{2}(1 - 1/\omega)$.
- Stability: a graph with no triangle and $\delta > 2n/5$ is bipartite. The blow-up of $C_5$ shows that $2/5$ is sharp.
- Kővári-Sós-Turán: $\operatorname{ex}(n, K_{s,t}) = O(n^{2 - 1/s})$, by a double count of stars. The polarity graph $\operatorname{ER}_p$ has no $C_4$, so $\operatorname{ex}(n, C_4) = (\frac{1}{2} + o(1)) n^{3/2}$.
- Erdős-Stone: $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ edges force $K_{r+1}(t)$. So $\operatorname{ex}(n, H) = (1 - \frac{1}{\chi(H) - 1} + o(1)) \frac{n^2}{2}$, and the Turán density is $\pi(H) = 1 - \frac{1}{\chi(H) - 1}$. For bipartite $H$ the order of $\operatorname{ex}(n, H)$ is often open.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{ex}(n, H)$ | the extremal number of $H$ | @sec:tur-mantel |
| $T_r(n)$ | the Turán graph | @sec:tur-turan |
| $t_r(n)$ | the number of edges of $T_r(n)$ | @sec:tur-turan |
| $\operatorname{ER}_p$ | the polarity graph over $\mathbb{F}_p$ | @sec:tur-bipartite |
| $\pi(H)$ | the Turán density of $H$ | @sec:tur-erdos-stone |
