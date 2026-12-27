---
title: Summary
---

- Numbers at the vertices with $y_u + y_v \le c_{uv}$ are a lower bound for each perfect matching. In a bipartite graph the best such bound is exact (@thm:wmat-egervary).
- The Hungarian method keeps prices and a matching of tight pairs, and finds a cheapest assignment in $O(n^3)$ steps (@alg:wmat-hungarian).
- With a table of bases and bridges the blossom algorithm finds a largest matching in $O(n^3)$ steps (@prop:wmat-cardinality-time).
- In other graphs odd sets of vertices need a variable too. A perfect matching must cross each odd cut (@def:wmat-dual, @prop:wmat-weak-duality).
- The algorithm of Edmonds grows trees, shrinks and expands blossoms, and changes circles and moats (@alg:wmat-weighted-blossom).
- It ends with a cheapest perfect matching and a dual solution of the same value, or with a proof that there is no perfect matching (@thm:wmat-edmonds-weighted). For integer costs the dual solution has multiples of $\frac12$ (@prop:wmat-half-integral).
- If the algorithm stops earlier, it gives a matching of the largest weight (@cor:wmat-max-weight). Such a matching gives a cheapest edge cover (@prop:wmat-edge-cover).
- A cheapest $T$-join comes from a cheapest perfect matching on $T$ with the distances as costs (@thm:wmat-t-join).
- The postman uses the edges of a cheapest $T$-join twice, where $T$ has the vertices of odd degree (@thm:wmat-postman).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $y_v$ | the dual variable of the vertex $v$, the radius of a circle | @sec:wmat-opening |
| $u_i$, $v_j$ | the prices of person $i$ and of job $j$ | @sec:wmat-hungarian |
| $\varepsilon$ | the change of the dual solution in one round | @sec:wmat-hungarian |
| $\delta(S)$ | the set of the edges with exactly one end in $S$ | @sec:wmat-dual |
| $\mathcal{O}$ | the family of the sets with an odd number of at least three vertices | @sec:wmat-dual |
| $y_S$ | the dual variable of the odd set $S$, the width of a moat | @sec:wmat-dual |
| $V(B)$ | the set of the vertices in the blossom $B$ | @sec:wmat-blossom |
| $p(v)$ | the sum of $y_v$ and of all $y_S$ with $v \in S$ | @sec:wmat-correct |
| $Y_v$, $z_S$ | the dual variables for the largest weight | @sec:wmat-variants |
| $X \mathbin{\triangle} Y$ | the set of the elements in exactly one of $X$ and $Y$ | @sec:wmat-t-join |
