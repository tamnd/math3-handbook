---
title: Summary
---

- The Nash map moves each mixed strategy toward the pure strategies that do better, in proportion to the gain (@def:nfix-nash-map). It is continuous, and its fixed points are exactly the Nash equilibria (@thm:nfix-nash). Its iteration need not converge, as matching pennies shows (@sec:nfix-opening).
- A Sperner labeling of the grid $V_k$ in a simplex has an odd number of fully labeled Kuhn cells (@thm:nfix-sperner). The proof counts doors: a fully labeled cell has one door, any other cell none or two, and the doors on the boundary are the fully labeled cells of a face (@lem:nfix-kuhn-cells, @lem:nfix-doors).
- A continuous map of a nonempty compact convex set of $\mathbb{R}^d$ into itself has a fixed point (@thm:nfix-brouwer). For the simplex, label by a coordinate that does not grow and let the cells shrink. For a general set, use a large simplex and the projection.
- Every finite game has a Nash equilibrium, and a symmetric game has a symmetric one (@thm:nfix-nash, @prop:nfix-symmetric).
- For correspondences into a compact set, a closed graph is the same as upper hemicontinuity (@prop:nfix-closed-graph). If the choice set moves in an upper and lower hemicontinuous way, the best choices form an upper hemicontinuous correspondence and the best value is continuous (@prop:nfix-maximum).
- A correspondence of a nonempty compact convex set into itself with nonempty convex values and a closed graph has a fixed point (@thm:nfix-kakutani). It gives pure equilibria of concave games, such as Cournot competition with capacities (@thm:nfix-concave-games, @ex:nfix-cournot-capacity).
- The door walk with one added layer starts at a known cell and ends at a fully labeled cell. It gives a $\delta$-approximate fixed point after at most $n! (k + 1)^n$ evaluations (@alg:nfix-door-walk, @prop:nfix-door-walk). In a discrete query model the worst case needs of the order of $m^{d - 1}$ queries on a grid of side $m$ in dimension $d$ (@prop:nfix-hpv).
- Hex cannot end in a draw, and this fact implies Brouwer's theorem for the square (@prop:nfix-gale-hex).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Sigma$ | the set of mixed profiles of a finite game | @sec:nfix-opening |
| $g_{i t}$ | the gain of player $i$ from the pure strategy $t$ | @sec:nfix-opening |
| $\varphi$ | the Nash map of a finite game | @sec:nfix-opening |
| $V_k$ | the grid of fineness $k$ in a simplex | @sec:nfix-sperner |
| $Y_k$ | the region of the partial sums of the points of $V_k$ | @sec:nfix-sperner |
| $\lambda$ | a Sperner labeling of $V_k$ | @sec:nfix-sperner |
| $F \colon X \rightrightarrows Y$ | a correspondence from $X$ to $Y$ | @sec:nfix-correspondences |
| $\operatorname{Gr} F$ | the graph of a correspondence | @sec:nfix-correspondences |
| $B_i$ | the best-response correspondence of player $i$ | @sec:nfix-correspondences |
