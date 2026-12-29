---
title: Summary
---

- A complex is a family of finite sets that contains $\varnothing$ and is closed under subsets. Its reduced Euler characteristic $\tilde{\chi}$ is the sum of $(-1)^{\dim F}$ over all faces (@def:ocx-euler). The complex $\{\varnothing\}$ has $\tilde{\chi} = -1$, a point has $0$, and a simplex has $0$.
- A cone has $\tilde{\chi} = 0$ (@prop:ocx-cone), a join has $\tilde{\chi}(\Delta * \Gamma) = -\tilde{\chi}(\Delta) \tilde{\chi}(\Gamma)$ (@prop:ocx-join), and gluing gives $\tilde{\chi}(\Delta \cup \Gamma) + \tilde{\chi}(\Delta \cap \Gamma) = \tilde{\chi}(\Delta) + \tilde{\chi}(\Gamma)$ (@prop:ocx-gluing).
- The order complex $\Delta(P)$ has the chains of $P$ as faces (@def:ocx-order-complex). Hall's theorem: $\mu(s, t) = \tilde{\chi}(\Delta(s, t))$ for $s < t$ (@thm:ocx-hall). An element of $(s, t)$ that is comparable to all others gives $\mu(s, t) = 0$ (@cor:ocx-cone-point).
- The face poset $\mathcal{F}(\Delta)$ has the nonempty faces (@def:ocx-face-poset). Its order complex, the barycentric subdivision, has the same $\tilde{\chi}$ (@prop:ocx-subdivision). The product theorem of D2 reads $\tilde{\chi}(\Delta(\overline{P \times Q})) = \tilde{\chi}(\Delta(\overline{P})) \, \tilde{\chi}(\Delta(\overline{Q}))$ (@eq:ocx-product).
- An element with exactly one upper cover or exactly one lower cover can be removed without a change of $\tilde{\chi}$ (@prop:ocx-irreducible). A dismantlable poset (@def:ocx-dismantlable) has $\tilde{\chi} = 0$ (@cor:ocx-dismantlable-euler), and it has the fixed point property (@thm:ocx-rival).
- In a shelling, each new facet meets the earlier ones in facets of its boundary (@def:ocx-shellable). The new faces form an interval $[R_j, F_j]$ (@lem:ocx-new-faces), and $\tilde{\chi} = (-1)^d$ times the number of closing facets (@prop:ocx-shelling-euler). So $(-1)^d \tilde{\chi} \ge 0$ (@cor:ocx-shelling-sign).
- In an EL-labelling, each interval has one strictly increasing maximal chain, and its word comes strictly first (@def:ocx-el-labelling). Then the lexicographic order of the maximal chains is a shelling, the closing facets are the falling chains (@def:ocx-falling-chain), and $\mu(\hat{0}, \hat{1}) = (-1)^n$ times their number (@thm:ocx-labelling).
- A finite semimodular lattice has the EL-labelling $\lambda(x, y) = \min\{a : x \vee j_a = y\}$ for a list of its join-irreducibles that respects the order (@thm:ocx-lattices). For a distributive lattice the label is the new join-irreducible, and $\mu(\hat{0}, \hat{1}) \ne 0$ only for a Boolean lattice (@cor:ocx-distributive). In $\Pi_4$ there are $6$ falling chains (@ex:ocx-pi4).
- For $S \subseteq [n-1]$, $\beta(S) = (-1)^{|S| - 1} \mu_{P_S}(\hat{0}, \hat{1})$, and with an EL-labelling $\beta(S)$ counts the maximal chains with descent set $S$ (@prop:ocx-rank-selection). Shellings also describe the homology of the complexes, which this chapter states only in words.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c_i$ | the number of chains of length $i$ from $s$ to $t$ | @sec:ocx-opening |
| $\hat{0}$, $\hat{1}$ | the least and the greatest element of a bounded poset | @sec:ocx-opening |
| $[n]$ | the set $\{1, \dots, n\}$ | @sec:ocx-opening |
| $\overline{P}$ | the proper part of a bounded poset, without $\hat{0}$ and $\hat{1}$ | @sec:ocx-opening |
| $(s, t)$ | the open interval $\{x : s < x < t\}$ | @sec:ocx-opening |
| $\Delta$, $\Gamma$ | a complex, a family of finite sets closed under subsets | @sec:ocx-complexes |
| $f_i$ | the number of faces of dimension $i$ of a complex | @sec:ocx-complexes |
| $\dim F$ | the dimension $\lvert F \rvert - 1$ of a face | @sec:ocx-complexes |
| $\{\varnothing\}$ | the complex whose only face is the empty set | @sec:ocx-complexes |
| $2^F$ | the simplex, all subsets of a finite set $F$ | @sec:ocx-complexes |
| $\langle F_1, \dots, F_m \rangle$ | the complex with the facets $F_1, \dots, F_m$ | @sec:ocx-complexes |
| $\tilde{\chi}(\Delta)$ | the reduced Euler characteristic | @sec:ocx-complexes |
| $a * \Delta$ | the cone with apex $a$ over $\Delta$ | @sec:ocx-complexes |
| $\Delta * \Gamma$ | the join of two complexes on disjoint sets | @sec:ocx-complexes |
| $\Delta(P)$ | the order complex of a poset $P$ | @sec:ocx-hall |
| $\Delta(s, t)$ | the order complex of the open interval $(s, t)$ | @sec:ocx-hall |
| $\mathcal{F}(\Delta)$ | the face poset of $\Delta$, its nonempty faces ordered by inclusion | @sec:ocx-faces |
| $R_j$ | the restriction of the facet $F_j$ in a shelling | @sec:ocx-shellable |
| $\lambda(x, y)$ | the label of a cover $x \lessdot y$ | @sec:ocx-labels |
| $\lambda(c)$ | the word of a maximal chain $c$ | @sec:ocx-labels |
| $j_1, \dots, j_m$ | the join-irreducible elements in the order of a linear extension | @sec:ocx-lattices |
| $j_*$ | the one element that a join-irreducible $j$ covers | @sec:ocx-lattices |
| $P_S$ | the rank-selected poset, with the ranks in $S$ and $\hat{0}$, $\hat{1}$ | @sec:ocx-ranks |
| $\alpha(S)$ | the number of maximal chains of the rank-selected poset $P_S$ | @sec:ocx-ranks |
| $\beta(S)$ | the alternating sum of the numbers $\alpha(T)$ over the subsets $T$ of $S$ | @sec:ocx-ranks |
| $\operatorname{Des}(c)$ | the set of weak descents of the word of $c$ | @sec:ocx-ranks |
| $C_a$ | the chain $0 < 1 < \dots < a$ | @exr:ocx-chains |
| $\partial_n$ | the boundary of the simplex $2^{[n]}$ | @exr:ocx-boundary |
| $\operatorname{Fix}(f)$ | the set of fixed points of a map $f$ | @exr:ocx-closure |
