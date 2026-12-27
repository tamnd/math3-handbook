---
title: Summary
---

- A positive semidefinite matrix is a table of inner products, and its rank is the number of dimensions (@prop:sdpr-gram).
- Replace the signs of a cut by unit vectors. The value of the program is an upper bound for each cut, and so is the value of each feasible solution of the dual (@prop:sdpr-cut-duality).
- A random plane separates two unit vectors with the probability angle divided by $\pi$ (@lem:sdpr-angle).
- For weights $w \ge 0$ the random plane gives in the mean at least $\alpha_{\mathrm{GW}} > 0.878$ times the value of the program (@thm:sdpr-goemans-williamson). For negative weights this fails.
- The constant comes from the angle of 133.56 degrees (@prop:sdpr-constant). No proof with this program can do better.
- The largest eigenvalue of the Laplacian gives the bound $\frac{n\lambda}{4}$, which is exact if symmetries move each vertex to each other vertex (@prop:sdpr-eigenvalue-bound), as in cycles (@prop:sdpr-cycle).
- An answer with a small error can be repaired, and the repair costs little (@prop:sdpr-accuracy). Some optimal solution has a rank below $\sqrt{2n}$ (@thm:sdpr-low-rank).
- For any positive semidefinite matrix the ratio is $\frac2\pi$ (@thm:sdpr-nesterov). With a vector for "true" the constant $\alpha_{\mathrm{GW}}$ also holds for clauses with at most two literals (@thm:sdpr-max-2sat).
- If a graph has a coloring with three colors, random planes find one with $O(\Delta^{0.631} \log n)$ colors (@thm:sdpr-coloring).
- Row steps give vectors, and an exact test of the dual numbers gives a bound that rounding errors cannot spoil (@alg:sdpr-low-rank).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $w_{ij}$, $W$ | the weight of the edge $ij$, and the sum of all weights | @sec:sdpr-opening |
| $\delta(U)$, $\operatorname{opt}$ | the set of the edges with exactly one end in $U$, and the optimal value, here the largest weight of a cut | @sec:sdpr-opening |
| $v_i$, $v_i \cdot v_j$ | the unit vector of the vertex $i$, and an inner product | @sec:sdpr-opening |
| $\operatorname{sdp}(G, w)$ | the value of the vector program | @sec:sdpr-vectors |
| $L$, $d_i$ | the weighted Laplacian, and the weighted degree | @sec:sdpr-vectors |
| $s_i$ | the weighted sum of the vectors of the neighbors of $i$ | @sec:sdpr-vectors |
| $g$ | a vector with independent standard normal entries | @sec:sdpr-rounding |
| $\theta_{ij}$ | the angle between $v_i$ and $v_j$ | @sec:sdpr-rounding |
| $\alpha_{\mathrm{GW}}$, $\theta^*$ | the constant $0.87856\ldots$, and the angle where it is reached | @sec:sdpr-bound |
