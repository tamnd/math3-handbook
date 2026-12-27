---
title: Summary
---

- A fractional cut is a dual solution of the flow program. Some cut at a height $\theta$ is not more expensive (@thm:fcut-lp-duality).
- A flow is a sum of at most $m$ paths and cycles, with integral amounts if it is integral (@thm:fcut-decomposition).
- Push and relabel keeps a preflow and heights, and finds a largest flow in $O(n^2 m)$ steps (@thm:fcut-push-relabel).
- A flow is cheapest if and only if $D_f$ has no negative cycle, and if and only if there are prices with the right signs of the reduced costs (@thm:fcut-optimality).
- Successive shortest paths give a cheapest flow for each value on the way (@thm:fcut-successive). The assignment problem needs $n$ shortest paths.
- Canceling cycles with the smallest mean needs $O(n m^2 \log n)$ rounds for all real data (@thm:fcut-mean-cycle).
- Cuts can be uncrossed (@lem:fcut-cut-submodular). So a tree with $n - 1$ edges shows a smallest cut between each two vertices, and $n - 1$ flows find it (@thm:fcut-gomory-hu).
- Orders of largest adjacency find a global minimum cut without a flow (@thm:fcut-stoer-wagner).
- Random contraction returns a fixed global minimum cut with a probability of at least $\frac{2}{n(n-1)}$. So there are at most $\frac{n(n-1)}{2}$ of them (@thm:fcut-karger).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $u(a)$ | the capacity of the arc or edge $a$ | @sec:fcut-program |
| $\operatorname{ex}_f(v)$ | the excess of $v$, what $f$ brings in minus what it takes out | @sec:fcut-program |
| $D_f$ | the residual network of the flow $f$ | @sec:fcut-program |
| $\bar a$ | the reverse arc of the arc $a$ in the residual network | @sec:fcut-program |
| $U_\theta$ | the set of the vertices below the height $\theta$ | @sec:fcut-program |
| $h(v)$ | the height of the vertex $v$ | @sec:fcut-push-relabel |
| $b(v)$ | the supply of the vertex $v$ | @sec:fcut-costs |
| $c(f)$ | the cost of a flow $f$, the sum of the costs $c(a) f(a)$ | @sec:fcut-costs |
| $\gamma(k)$ | the smallest cost of a flow of value $k$ | @sec:fcut-successive |
| $\varepsilon(f)$ | the smallest $\varepsilon$ with reduced costs of at least $-\varepsilon$ in $D_f$ | @sec:fcut-mean-cycle |
| $\lambda(x, y)$ | the capacity of a smallest cut between $x$ and $y$ | @sec:fcut-gomory-hu |
| $\lambda(G)$ | the capacity of a global minimum cut of $G$ | @sec:fcut-global |
