---
title: Summary
---

- A realizer of a finite poset $P$ is a family of linear extensions whose intersection is the order of $P$. The dimension $\dim P$ is the least size of a realizer (@def:odm-dimension). It is $1$ exactly for chains, and a subposet never has a larger dimension.
- $\dim P$ is also the least $t$ such that $P$ embeds into a product of $t$ chains (@prop:odm-embedding).
- The standard example $S_n$ has $2n$ elements, height $2$ and dimension $n$ (@prop:odm-standard). So $\dim B_n = n$ (@cor:odm-cube), and $\dim (P \times Q) \le \dim P + \dim Q$ (@prop:odm-product).
- A set of incomparable pairs is reversible by one linear extension exactly when it contains no alternating cycle (@lem:odm-alternating). The dimension is the least number of parts in a split of the critical pairs into parts without alternating cycles (@prop:odm-coloring).
- Each chain can be pushed up by one linear extension (@lem:odm-chain-up). With Dilworth's theorem this gives $\dim P \le w(P)$ (@prop:odm-width).
- Removing one element lowers the dimension by at most $1$ (@lem:odm-remove). For an antichain $A$, $\dim P \le \max(2, \lvert P \setminus A \rvert)$ (@lem:odm-antichain).
- Hiraguchi's theorem: a poset with $n \ge 4$ elements has dimension at most $\lfloor n/2 \rfloor$, and $S_k$ shows that the bound is exact (@thm:odm-hiraguchi).
- A poset has dimension at most $2$ exactly when it has a conjugate order, that is, when the complement of its comparability graph is a comparability graph (@thm:odm-two). These posets are the point posets of permutations.
- A poset is an interval order exactly when it has no subposet isomorphic to $2 + 2$ (@thm:odm-fishburn). Interval orders can have large dimension (@exr:odm-interval-four).
- Planar graphs are the graphs whose incidence posets have dimension at most $3$, and the test $\dim P \le 3$ is NP-complete; this chapter states both without proof (@sec:odm-interval).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x \parallel y$ | $x$ and $y$ are different and incomparable | @sec:odm-opening |
| $x <_L y$ | $x$ comes before $y$ in the linear extension $L$ | @sec:odm-realizers |
| $\dim P$ | the dimension of the poset $P$ | @sec:odm-realizers |
| $P \times Q$ | the product of two posets, ordered in each coordinate | @sec:odm-realizers |
| $2 + 1$ | a chain with two elements and one more element apart | @sec:odm-realizers |
| $S_n$ | the standard example with $2n$ elements | @sec:odm-standard |
| $B_n$ | the subsets of $\{1, \dots, n\}$, ordered by inclusion | @sec:odm-standard |
| $C_m$ | the chain with $m$ elements | @sec:odm-standard |
| $w(P)$ | the width, the largest size of an antichain | @sec:odm-width |
| $P - x$ | the poset $P$ without the element $x$ | @sec:odm-hiraguchi |
| $\lfloor t \rfloor$ | the largest integer at most $t$ | @sec:odm-hiraguchi |
| $D_z$, $U_z$ | the elements of the antichain strictly below or strictly above $z$ | @sec:odm-hiraguchi |
| $r_i(x)$ | the place of $x$ in the list $L_i$ | @sec:odm-two |
| $\pi$ | the sequence of the places in $L_2$, read in the order of $L_1$ | @sec:odm-two |
| $Q^*$ | the reverse of the order $Q$ | @sec:odm-two |
| $G(P)$ | the comparability graph of $P$ | @sec:odm-two |
| $[\ell(x), r(x)]$ | the interval of $x$ in an interval representation | @sec:odm-interval |
| $2 + 2$ | two chains with two elements each, with no relation between them | @sec:odm-interval |
| $D(x)$ | the set of the elements strictly below $x$ | @sec:odm-interval |
| $P^*$ | the dual of $P$, with each relation reversed | @exr:odm-dual |
| $I_n$ | the interval order of the integer intervals $[i, j]$ with $1 \le i < j \le n$ | @exr:odm-interval-four |
| $x \vee y$ | the least upper bound of $x$ and $y$ in a lattice | @exr:odm-planar-lattice |
