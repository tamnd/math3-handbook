---
title: Summary
---

- A positive semidefinite matrix is a table of inner products, and its rank is the number of dimensions that the vectors need (@prop:sdpr-gram). So a semidefinite program is a program over vectors.
- Replace the signs of a cut by unit vectors. The value of the program is an upper bound for each cut, and each feasible solution of the dual is an upper bound too (@prop:sdpr-cut-duality).
- A random plane separates two unit vectors with the probability angle divided by $\pi$ (@lem:sdpr-angle).
- For weights $w \ge 0$ the random plane gives in the mean at least $\alpha_{\mathrm{GW}} > 0.878$ times the value of the program (@thm:sdpr-goemans-williamson). For negative weights this fails.
- The constant comes from the angle of 133.56 degrees (@prop:sdpr-constant). It is best possible for this program.
- The largest eigenvalue of the Laplacian gives the bound $\frac{n\lambda}{4}$, which is the value of the program if symmetries move each vertex to each other vertex (@prop:sdpr-eigenvalue-bound). The cycles have exact values (@prop:sdpr-cycle).
- An answer with a small error can be repaired and costs little (@prop:sdpr-accuracy). Some optimal solution has a rank below $\sqrt{2n}$ (@thm:sdpr-low-rank).
- For any positive semidefinite matrix the ratio is $\frac2\pi$ (@thm:sdpr-nesterov). With a vector for "true" the constant $\alpha_{\mathrm{GW}}$ also holds for clauses with at most two literals (@thm:sdpr-max-2sat).
- Several random planes color a graph that has a coloring with three colors, with $O(\Delta^{0.631} \log n)$ colors (@thm:sdpr-coloring).
- Row steps on short vectors give a solution, and an exact test of the dual numbers gives a bound that does not depend on rounding errors (@alg:sdpr-low-rank).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $w_{ij}$, $W$ | the weight of the edge $ij$, and the sum of all weights | @sec:sdpr-opening |
| $\delta(U)$, $\operatorname{opt}$ | the cut of the set $U$, and the largest weight of a cut | @sec:sdpr-opening |
| $v_i$, $v_i \cdot v_j$ | the unit vector of the vertex $i$, and an inner product | @sec:sdpr-opening |
| $\operatorname{sdp}(G, w)$ | the value of the vector program for the largest cut | @sec:sdpr-vectors |
| $L$, $d_i$ | the weighted Laplacian, and the weighted degree | @sec:sdpr-vectors |
| $\operatorname{Diag}(y)$ | the matrix with $y$ on the diagonal and zeros outside | @sec:sdpr-vectors |
| $s_i$ | the weighted sum of the vectors of the neighbors of $i$ | @sec:sdpr-vectors |
| $g$ | a vector with independent standard normal entries | @sec:sdpr-rounding |
| $\theta_{ij}$ | the angle between $v_i$ and $v_j$ | @sec:sdpr-rounding |
| $\alpha_{\mathrm{GW}}$, $\theta^*$ | the constant $0.87856\ldots$, and the angle where it is reached | @sec:sdpr-bound |
| $r$ | the rank of a solution, the number of coordinates of the vectors | @sec:sdpr-solve |
| $v_0$ | the vector for "true" | @sec:sdpr-two-sat |
| $\Delta$ | the largest degree of a graph | @sec:sdpr-coloring |
