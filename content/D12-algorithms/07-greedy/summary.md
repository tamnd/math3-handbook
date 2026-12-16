---
title: Summary
---

- A greedy algorithm makes one choice at a time by a local rule and never undoes it. Its proof shows that the first choice is safe and that the rest is a smaller problem of the same kind.
- The earliest finish time finds a largest set of disjoint intervals in $O(n \log n)$ steps (@alg:grd-interval-scheduling). The proof shows that the greedy set stays ahead: its $r$-th interval finishes first (@thm:grd-interval-scheduling).
- Intervals sorted by start and a heap of rooms need exactly as many rooms as the depth (@alg:grd-interval-partitioning, @prop:grd-interval-partitioning).
- An exchange argument turns an optimal solution into the greedy one by swaps that do not make it worse. Earliest deadline first minimizes the maximum lateness (@def:grd-lateness, @alg:grd-edf, @thm:grd-lateness), and Smith's rule by $p_j / w_j$ minimizes $\sum_j w_j C_j$ (@prop:grd-smith).
- A prefix code is a binary tree, and its lengths satisfy the Kraft inequality $\sum_i 2^{-\ell_i} \le 1$, which also suffices (@def:grd-prefix-code, @prop:grd-kraft). Huffman's algorithm merges the two lightest trees with a heap in $O(n \log n)$ steps (@alg:grd-huffman). Two rarest letters are siblings in some optimal tree (@lem:grd-siblings), so the code is optimal (@thm:grd-huffman), and $H \le L < H + 1$.
- A minimum spanning tree has the cut property and the cycle property (@prop:grd-cycle-property), and it is unique when the weights are distinct (@prop:grd-mst-unique). Borůvka's algorithm adds the lightest outgoing edge of every component at once, and it needs at most $\log_2 n$ phases and $O(m \log n)$ steps (@alg:grd-boruvka, @thm:grd-boruvka).
- A matroid is an independence system with the exchange axiom (@def:grd-matroid). Forests form the graphic matroid (@def:grd-graphic-matroid, @prop:grd-graphic-is-matroid), and all bases have the same size, the rank (@def:grd-matroid-base). Greedy finds an independent set of largest weight for every weight exactly when the system is a matroid (@alg:grd-matroid-greedy, @thm:grd-rado-edmonds).
- Greedy fails for the coins $1, 3, 4$, for the 0-1 knapsack and for set cover, where it is within the factor $H_n$. It is optimal for the fractional knapsack (@prop:grd-fractional-knapsack).
- In Lean, `Matroid`, `Matroid.Indep` and `Matroid.IsBase` give the axioms, and `IndepMatroid.ofFinset` builds the uniform matroid from its independent sets.
