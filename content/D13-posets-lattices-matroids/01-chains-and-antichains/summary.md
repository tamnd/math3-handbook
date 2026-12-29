---
title: Summary
---

- The width $w(P)$ is the size of a largest antichain, and the height $h(P)$ is the size of a longest chain. Both count elements, not steps (@def:dlw-width).
- A chain meets an antichain in at most one element. So each chain cover has at least $w(P)$ members, and each antichain cover has at least $h(P)$ members (@prop:dlw-easy). Each cover gives a partition with no more members (@prop:dlw-partition).
- Mirsky's theorem: the levels $L_k = \{x : h(x) = k\}$ are $h(P)$ antichains that partition $P$ (@thm:dlw-mirsky). So $\lvert P \rvert \le w(P) \, h(P)$, and a poset with $rs + 1$ elements has a chain with $r + 1$ elements or an antichain with $s + 1$ elements (@cor:dlw-chain-or-antichain).
- Dilworth's theorem: some chain partition has exactly $w(P)$ members (@thm:dlw-dilworth). Galvin's induction removes a maximal element and has two cases. Neither a rule by numbers nor the greedy choice of a longest chain gives a least cover (@sec:dlw-dilworth, @exr:dlw-six).
- A sequence of different numbers is a poset of points. Its chains are the increasing subsequences and its antichains the decreasing ones, which proves the theorem of Erdős and Szekeres again. Among $rs + 1$ intervals, $r + 1$ are disjoint or $s + 1$ share a point (@prop:dlw-intervals).
- A matching with $m$ edges in the split graph $S(P)$ gives a chain cover with $\lvert P \rvert - m$ chains, and back (@prop:dlw-split). With Kőnig's theorem this proves Dilworth's theorem again and gives an algorithm that returns a cover and an antichain of the same size (@alg:dlw-chain-cover). Kőnig's theorem is the case of height $2$ (@prop:dlw-konig).
- For two maximum antichains $A$ and $B$, the sets $\operatorname{Max}(A \cup B)$ and $\operatorname{Min}(A \cup B)$ are maximum antichains, the join and the meet in the lattice $\mathfrak{A}(P)$ (@thm:dlw-maximum-antichains). Each automorphism fixes the greatest maximum antichain, and for $B_n$ this gives Sperner's theorem (@cor:dlw-sperner).
- Comparability graphs and their complements are perfect (@prop:dlw-perfect). A union of $k$ antichains has at most $\sum_i \min(k, \lvert C_i \rvert)$ elements for each chain partition (@prop:dlw-greene-kleitman-easy), and the theorem of Greene and Kleitman says that this bound is reached.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $w(P)$ | the width of $P$, the number of elements of a largest antichain | @sec:dlw-width |
| $h(P)$ | the height of $P$, the number of elements of a longest chain | @sec:dlw-width |
| $x \lessdot y$ | $y$ covers $x$: $x < y$, and no $z$ has $x < z < y$ | @sec:dlw-width |
| $h(x)$ | the height of an element, the number of elements of a longest chain with the greatest element $x$ | @sec:dlw-mirsky |
| $L_k$ | the level $k$, the set of the elements $x$ with $h(x) = k$ | @sec:dlw-mirsky |
| $S(P)$ | the split graph of $P$, with the vertices $x^-$ and $x^+$ and the edges $x^- y^+$ for $x < y$ | @sec:dlw-matchings |
| $\operatorname{Max}(S)$ | the set of the maximal elements of a subset $S$ | @sec:dlw-maximum |
| $\operatorname{Min}(S)$ | the set of the minimal elements of a subset $S$ | @sec:dlw-maximum |
| $A \preceq B$ | each element of the antichain $A$ is below or equal to some element of the antichain $B$ | @sec:dlw-maximum |
| $\mathfrak{A}(P)$ | the lattice of the maximum antichains of $P$, ordered by $\preceq$ | @sec:dlw-maximum |
| $G(P)$ | the comparability graph of $P$ | @sec:dlw-families |
| $d_k(P)$ | the largest number of elements of a union of $k$ antichains of $P$ | @sec:dlw-families |
