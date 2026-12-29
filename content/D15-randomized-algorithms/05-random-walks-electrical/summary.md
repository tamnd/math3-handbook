---
title: Summary
---

- The walk on a connected graph has the stationary law $\pi(v) = d(v)/2m$ (@prop:rwg-stationary), and $C(u, v) \le 2m$ for an edge $uv$ (@prop:rwg-edge-commute).
- The mean cover time is at most $2m(n - 1)$ (@prop:rwg-cover-upper). It is $(n - 1)^2$ from an end of the path with $n$ vertices, and $(n - 1)H_{n-1}$ on $K_n$.
- The current flow has the least energy among unit flows (@prop:rwg-thomson), so edges and lower resistances never raise $R(u, v)$ (@cor:rwg-rayleigh).
- The commute time is $C(u, v) = 2mR(u, v)$ (@thm:rwg-commute-time), and $G_v(u, u) = d(u)R(u, v)$ (@prop:rwg-green). The cover time lies between $mR_{\max}$ and $2mR_{\max}H_{n-1}$ (@thm:rwg-matthews).
- The lollipop graphs reach the largest hitting times, near $4n^3/27$.
- The walk for 2-SAT stops in at most $n^2$ moves in the mean (@prop:rwg-two-sat). Schöning's algorithm finds a solution of a $k$-CNF formula in time $(2(k - 1)/k)^n$ times a polynomial (@thm:rwg-schoening).
- The edges of first entry of a covering walk form a uniform spanning tree (@thm:rwg-aldous-broder). Wilson's algorithm also gives one, in the mean commute time between the root and a vertex drawn from $\pi$ (@thm:rwg-wilson).
- An edge $uv$ lies in a uniform spanning tree with probability $R(u, v)$ (@cor:rwg-edge-resistance).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d(v)$ | the degree of $v$, its number of neighbours | @sec:rwg-walks |
| $n$ | the number of vertices | @sec:rwg-walks |
| $m$ | the number of edges | @sec:rwg-walks |
| $\pi$ | the stationary law $\pi(v) = d(v)/2m$ | @sec:rwg-walks |
| $\tau_v$ | the first time at $v$, counted from the time $0$ | @sec:rwg-walks |
| $\tau_v^+$ | the first time at $v$, counted from the time $1$ | @sec:rwg-walks |
| $H(u, v)$ | the hitting time $\mathbb{E}_u\tau_v$ | @sec:rwg-walks |
| $C(u, v)$ | the commute time $H(u, v) + H(v, u)$ | @sec:rwg-walks |
| $t_{\mathrm{cov}}(u)$ | the cover time from $u$ | @sec:rwg-cover |
| $t_{\mathrm{cov}}(G)$ | the largest cover time over the starts $u$ | @sec:rwg-cover |
| $H_k$ | the harmonic number $1 + \frac{1}{2} + \dots + \frac{1}{k}$ | @sec:rwg-cover |
| $L$ | the Laplacian, $(L\varphi)(x) = \sum_y c(x, y)(\varphi(x) - \varphi(y))$ | @sec:rwg-electrical |
| $r(e)$ | the resistance of the edge $e$ | @sec:rwg-electrical |
| $c(e)$ | the conductance $1/r(e)$ of the edge $e$ | @sec:rwg-electrical |
| $\varphi$ | the voltage | @sec:rwg-electrical |
| $\vec{e}$ | the edge $e$ with an orientation | @sec:rwg-electrical |
| $\theta$ | a flow, a function on the oriented edges | @sec:rwg-electrical |
| $\operatorname{div}\theta(x)$ | the divergence of $\theta$ at $x$ | @sec:rwg-electrical |
| $i$ | the current flow | @sec:rwg-electrical |
| $\mathcal{E}(\theta)$ | the energy of a flow $\theta$ | @sec:rwg-electrical |
| $R(u, v)$ | the effective resistance between $u$ and $v$ | @sec:rwg-electrical |
| $G_v(u, u)$ | the mean number of visits to $u$ before $\tau_v$ | @sec:rwg-commute |
| $R_{\max}$ | the largest effective resistance between two vertices | @sec:rwg-commute |
| $h_{\max}$ | the largest hitting time between two vertices | @sec:rwg-commute |
| $\operatorname{Lol}(k, l)$ | the lollipop graph with a clique of $k$ vertices and a path of $l$ edges | @sec:rwg-commute |
| $\tau(G)$ | the number of spanning trees of $G$ | @sec:rwg-aldous-broder |
| $\operatorname{LE}(\gamma)$ | the loop-erasure of a walk $\gamma$ | @sec:rwg-wilson |
| $\mu_2$ | the second smallest eigenvalue of $L$ | @sec:rwg-known |
| $h(G)$ | the edge expansion of $G$ | @sec:rwg-known |
