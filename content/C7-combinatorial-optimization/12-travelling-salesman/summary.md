---
title: Summary
---

- Without the triangle inequality no polynomial algorithm has a ratio, not even $2^n$, if P $\neq$ NP (@prop:trsp-no-ratio). With it, shortcuts never make a closed walk longer (@lem:trsp-shortcut).
- A doubled cheapest spanning tree gives the ratio 2 (@thm:trsp-double-tree). A cheapest perfect matching on the vertices of odd degree instead of the second copy gives $\frac32$ (@thm:trsp-christofides).
- The subtour relaxation asks for the degree 2 at each vertex and at least 2 edges in each cut (@def:trsp-subtour-lp). A smallest cut finds a violated inequality (@prop:trsp-separation).
- *The milestone:* the tour of the algorithm costs at most $\frac32 - \frac1n$ times the value of the relaxation (@thm:trsp-milestone). The proof puts $\frac{n-1}{n} x$ into the spanning tree polytope and $\frac12 x$ into the $T$-join polyhedron.
- One-trees with the best prices on the vertices give the same bound as the relaxation (@thm:trsp-held-karp). An ascent finds such prices with spanning trees only (@alg:trsp-ascent).
- Two triangles with three long paths have quotients $\operatorname{opt} / \operatorname{sub}$ that tend to $\frac43$ (@prop:trsp-gap-example). It is open if this is the worst case. A strip shows that the ratio $\frac32$ of the algorithm is best possible (@prop:trsp-tight).
- A path with two given ends has the ratio $\frac53$ by the same method (@thm:trsp-path). For costs with a direction, cycle covers give $\lfloor \log_2 n \rfloor$ (@thm:trsp-asymmetric).
- Below $\frac32$ a random tree gives the ratio $\frac32 - \varepsilon$ with $\varepsilon > 10^{-36}$, which we state with its source (Section 12.9).
- Branch and cut finds the best tour (@alg:trsp-branch-and-cut). Prices and widths in each last node are a proof that a small program can check (@prop:trsp-certificate).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c(uv)$ | the cost of the pair $uv$ of vertices, with the triangle inequality | @sec:trsp-first |
| $\operatorname{opt}$ | the optimal value of an instance, the smallest cost of a tour | @sec:trsp-first |
| $T$, $M$ | a cheapest spanning tree, and a cheapest perfect matching on its vertices of odd degree | @sec:trsp-christofides |
| $S$ | the set of the vertices with an odd degree in $T$ | @sec:trsp-christofides |
| $x(\delta(U))$ | the sum of the coordinates $x_e$ of a vector $x$ over the elements $e$ of the cut $\delta(U)$ | @sec:trsp-subtour |
| $\operatorname{sub}$ | the value of the subtour relaxation | @sec:trsp-subtour |
| $p_v$ | the price of the vertex $v$ | @sec:trsp-subtour |
| $y_U$ | the dual variable of the cut $\delta(U)$, the width of a moat | @sec:trsp-subtour |
| $L(p)$ | the bound of a cheapest one-tree for the prices $p$ | @sec:trsp-held-karp |
| $G_k$ | two triangles that are joined by three paths with $k$ edges each | @sec:trsp-gap |
| $W$ | the set of the vertices with a wrong parity for a path | @sec:trsp-variants |
| $r_e$ | the cost of $e$ minus its prices and widths | @sec:trsp-computing |
