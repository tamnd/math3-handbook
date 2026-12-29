---
title: Summary
---

- The flats of the cycle matroid of $K_4$ and the set partitions of $\{1, 2, 3, 4\}$ form two isomorphic orders. The map sends a set of edges to the partition into its components (@sec:glt-opening).
- The flats of a matroid $M$, ordered by inclusion, form the lattice of flats $L(M)$ (@def:glt-lattice-of-flats). A geometric lattice is a finite lattice that is semimodular and atomistic (@def:glt-geometric).
- Each lattice of flats is geometric, and each geometric lattice $L$ is the lattice of flats of the simple matroid $M_L$ on its atoms. So simple matroids and geometric lattices correspond one to one (@thm:glt-correspondence). Both laws of a geometric lattice are necessary (@pit:glt-two-laws).
- The Boolean lattice, the bond lattice $L_G$ of a multigraph, the partition lattice $\Pi_n$, the subspace lattice $L_n(p)$ and the affine subspaces of $\mathbb{F}_p^n$ are lattices of flats (@def:glt-bond-lattice, @prop:glt-examples). Each interval of a geometric lattice is geometric (@prop:glt-intervals).
- The Whitney numbers $W_k$ count the elements of rank $k$, and the numbers $w_k$ add the values $\mu(\hat{0}, x)$ over rank $k$. The characteristic polynomial is $\chi(L, t) = \sum_k w_k t^{r-k}$ (@def:glt-characteristic).
- The characteristic polynomial of a matroid is a signed sum over all subsets (@prop:glt-subsets). For a graph, $P(G, t) = t^{c} \chi(M(G), t)$, so the chromatic polynomial is a polynomial of the lattice of flats (@prop:glt-chromatic). The rule of deletion and contraction carries over to $\chi$ (@eq:glt-deletion-contraction).
- Fix a total order on $E$. A broken circuit is a circuit without its least element. The coefficients of $\chi(M, t)$ count the NBC sets, with alternating signs (@def:glt-broken-circuit, @thm:glt-broken-circuits). So the signs of the $w_k$ alternate, no $w_k$ is $0$, and $(-1)^{r(F)} \mu(F)$ counts the NBC sets with closure $F$ (@cor:glt-nbc-mobius).
- A modular element $x$ satisfies the rank equality with every element (@def:glt-modular-flat). Then $\chi([\hat{0}, x], t)$ divides $\chi(L, t)$ (@thm:glt-modular-factor). If $x$ is modular in $L$, then each modular element of $[\hat{0}, x]$ is modular in $L$ (@lem:glt-transitive).
- A supersolvable lattice has a maximal chain of modular elements, and its characteristic polynomial has the positive integer roots $e_1, \dots, e_r$ (@def:glt-supersolvable, @cor:glt-supersolvable). A chordal graph gives a supersolvable lattice, and its chromatic polynomial is $\prod (t - d_i)$ (@prop:glt-chordal).
- A geometric lattice has a permutation $\tau$ with $x \vee \tau(x) = \hat{1}$ for each $x$ (@lem:glt-permutation). It sends the low ranks into the high ranks, so $W_1 + \dots + W_k \le W_{r-k} + \dots + W_{r-1}$ (@thm:glt-levels). A simple matroid of rank 3 has at least as many lines as points (@cor:glt-lines).
- The numbers $\lvert w_k \rvert$ are log-concave (@thm:glt-log-concave), and $W_k \le W_{r-k}$ for $k \le r/2$ (@thm:glt-top-heavy). Both theorems were proved in 2015 or later, and this chapter states them without proof.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\pi(F)$ | the partition of the vertex set into the components of the graph with the edge set $F$ | @sec:glt-opening |
| $E(\sigma)$ | the set of the edges whose two ends lie in one block of the partition $\sigma$ | @sec:glt-opening |
| $L(M)$ | the lattice of flats of a matroid $M$, ordered by inclusion | @sec:glt-flats |
| $\operatorname{At}(L)$ | the set of the atoms of a finite lattice $L$ | @sec:glt-flats |
| $\operatorname{At}_x$ | the set of the atoms $a$ of $L$ with $a \le x$ | @sec:glt-flats |
| $M_L$ | the simple matroid on the atoms of a geometric lattice $L$, with the rank $\rho(\bigvee S)$ of a set $S$ | @sec:glt-flats |
| $L_G$ | the bond lattice of a multigraph $G$: the partitions of the vertex set into connected blocks | @sec:glt-examples |
| $L_n(p)$ | the lattice of the subspaces of $\mathbb{F}_p^n$ | @sec:glt-examples |
| $A_n(p)$ | the matroid on the points of $\mathbb{F}_p^n$ whose flats are the affine subspaces and $\emptyset$ | @sec:glt-examples |
| $\mu(x)$ | the value $\mu(\hat{0}, x)$ of the Möbius function of a finite lattice | @sec:glt-characteristic |
| $W_k$ | the Whitney number of the second kind: the number of elements of rank $k$ | @sec:glt-characteristic |
| $w_k$ | the Whitney number of the first kind: the sum of $\mu(x)$ over the elements $x$ of rank $k$ | @sec:glt-characteristic |
| $\chi(L, t)$ | the characteristic polynomial $\sum_{x} \mu(x) \, t^{r - \rho(x)}$ of a geometric lattice $L$ | @sec:glt-characteristic |
| $\chi(M, t)$ | the characteristic polynomial of a matroid: $\chi(L(M), t)$, or $0$ if $M$ has a loop | @sec:glt-characteristic |
| $N_k$ | the number of NBC sets with $k$ elements | @sec:glt-broken-circuits |
| $A_{>e}$ | the set of the elements of $A$ that come after $e$ in the order of $E$ | @sec:glt-broken-circuits |
| $D(A)$ | the set of the elements $e$ with $e \in \operatorname{cl}(A_{>e})$ | @sec:glt-broken-circuits |
| $e_i$ | the number of atoms below $x_i$ and not below $x_{i-1}$ in a modular chain | @sec:glt-modular-flats |
| $d_i$ | the number of neighbours of $v_i$ among $v_{i+1}, \dots, v_n$ in a perfect elimination order | @sec:glt-modular-flats |
| $\tau$ | a permutation of a geometric lattice with $x \vee \tau(x) = \hat{1}$ for each $x$ | @sec:glt-levels |
| $Z$ | the matrix with $Z_{xy} = 1$ if $x \vee y = \hat{1}$ and $Z_{xy} = 0$ otherwise | @sec:glt-levels |
