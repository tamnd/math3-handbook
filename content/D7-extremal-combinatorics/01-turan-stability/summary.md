---
title: Summary
---

- A graph with $n$ vertices and $\lfloor n^2/4 \rfloor + 1$ edges has at least $\lfloor n/2 \rfloor$ triangles (@thm:tstb-rademacher). The Turán graph with one more edge has exactly this number.
- If $k_s(G) > 0$ and $s \ge 2$, then $\frac{k_{s+1}}{k_s} \ge \frac{1}{s^2 - 1} \left( \frac{s^2 k_s}{k_{s-1}} - n \right)$ (@thm:tstb-moon-moser). So a graph with $\varepsilon \frac{n^2}{2}$ edges more than the bound of Turán has at least $c\, n^{r+1}$ copies of $K_{r+1}$, where $c > 0$ depends only on $r$ and $\varepsilon$ (@cor:tstb-many-cliques).
- For a graph $G$ with no $K_{r+1}$ there is a complete multipartite graph $H$ with at most $r$ parts on the same vertices with $d_H(v) \ge d_G(v)$ for each $v$ (@thm:tstb-degree-majorization). Each part consists of a vertex of largest degree in the rest and its non-neighbors in the rest. Turán's theorem follows, with its case of equality.
- A graph with no $K_{r+1}$ and $t_r(n) - t$ edges becomes $r$-partite after the deletion of at most $t$ edges (@thm:tstb-furedi).
- For each $\varepsilon > 0$, a graph with no $K_{r+1}$ and at least $t_r(n) - \delta n^2$ edges has edit distance at most $\varepsilon n^2$ from $T_r(n)$, with $\delta = \min \left( \frac{\varepsilon}{6}, \frac{\varepsilon^2}{2r} \right)$ (@thm:tstb-stability).
- A triangle-free graph that is not bipartite has at most $\lfloor \frac{(n-1)^2}{4} \rfloor + 1$ edges (@prop:tstb-nonbipartite). For all $r$ the bound is $t_r(n) - \lfloor \frac{n}{r} \rfloor + 1$ for $n \ge 2r + 1$, by a theorem of Brouwer that we only stated.
- A graph with $n$ vertices and $m$ edges that needs at least $D$ deletions to become bipartite has at least $\frac{n}{6} \left( m + D - \frac{n^2}{4} \right)$ triangles (@lem:tstb-far).
- A graph with no $K_{r+1}$ and $\delta(G) > \frac{3r - 4}{3r - 1}\, n$, for $r \ge 2$, is $r$-partite (@thm:tstb-aes). The join of the blow-up of the pentagon and independent sets shows that the number is the best one (@ex:tstb-join).
- A triangle-free graph becomes bipartite after at most $\min \left( \frac{m}{2}, m - \frac{4m^2}{n^2} \right) \le \frac{n^2}{16}$ deletions (@thm:tstb-efps). Erdős conjectured the bound $\frac{n^2}{25}$, and this is open.
- The parts are found by a short algorithm (@alg:tstb-partition). The exact number of deletions is a maximum cut problem, which a program solves for small graphs.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e(G)$ | the number of edges of the graph $G$; $e(V_i)$ counts the edges inside the set $V_i$ | @sec:tstb-furedi |
| $k_s(G)$ | the number of complete subgraphs on $s$ vertices | @sec:tstb-supersaturation |
| $N(v)$ | the neighborhood of the vertex $v$ | @sec:tstb-supersaturation |
| $T_r(n)$ | the Turán graph with $r$ parts on $n$ vertices | @sec:tstb-supersaturation |
| $t_r(n)$ | the number of edges of the Turán graph $T_r(n)$ | @sec:tstb-majorization |
| $t(v)$ | the number of triangles that contain the vertex $v$ | @sec:tstb-stability |
| $\delta(G)$ | the smallest degree of the graph $G$ | @sec:tstb-minimum-degree |
