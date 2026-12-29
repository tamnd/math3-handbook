---
title: Summary
---

- A lattice is a nonempty partially ordered set in which each two elements have a join $a \vee b$ and a meet $a \wedge b$ (@def:ltc-lattice). Equivalently, it is a set with two operations that satisfy the commutative, associative and absorption laws, with $a \le b$ exactly when $a \wedge b = a$ (@thm:ltc-two-definitions). Idempotence follows from absorption.
- In the families of closed sets of @sec:ltc-opening, the meet of two members is their intersection, and the join is the least member that contains their union. The join is in general larger than the union.
- A bijection between lattices is a lattice isomorphism exactly when it and its inverse preserve order (@prop:ltc-order-iso). Ideals are down-sets closed under joins, and filters are the dual notion (@def:ltc-ideal).
- A complete lattice has a join and a meet for each subset. All joins give all meets (@prop:ltc-all-joins). Power sets, subgroup lattices, lattices of closed sets and $[0, 1]$ are complete, and $\mathbb{Q} \cap [0, 1]$ is not.
- Knaster-Tarski theorem: an order-preserving map $f$ of a complete lattice has the least fixed point $\bigwedge \{x : f(x) \le x\}$, and its fixed points form a complete lattice, which need not be a sublattice (@thm:ltc-knaster-tarski). The theorem of Schröder and Bernstein follows (@prop:ltc-schroder-bernstein).
- Closure operators and closure systems on a set correspond one to one, and the closed sets form a complete lattice with $\bigvee \mathcal{S} = C(\bigcup \mathcal{S})$ (@thm:ltc-closure-correspondence). There are $1$, $2$, $7$ and $61$ closure systems on sets with $0$, $1$, $2$ and $3$ elements.
- A compact element lies below a finite part of each set whose join is above it, and an algebraic lattice is a complete lattice in which each element is a join of compact elements (@def:ltc-compact). The algebraic lattices are exactly the lattices of closed sets of algebraic closure operators (@thm:ltc-algebraic-lattice).
- A relation between two sets gives a polarity, two maps that reverse inclusion, whose composites are closure operators with dually isomorphic lattices of closed sets (@thm:ltc-polarity).
- The cuts $A = A^{ul}$ of a partially ordered set $P$ form its Dedekind-MacNeille completion, a complete lattice that contains $P$ and keeps its joins and meets (@prop:ltc-macneille). For $\mathbb{Q}$ it is the extended real line.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \vee b$ | the join of two elements a and b of a lattice | @sec:ltc-two-definitions |
| $a \wedge b$ | the meet of two elements a and b of a lattice | @sec:ltc-two-definitions |
| $\mathord{\downarrow} a$ | the down-set of an element a, the set of the $x$ with $x \le a$ | @sec:ltc-two-definitions |
| $\mathord{\uparrow} a$ | the up-set of an element a, the set of the $x$ with $a \le x$ | @sec:ltc-two-definitions |
| $\mathcal{I}(L)$ | the lattice of the ideals of a lattice L, ordered by inclusion | @sec:ltc-maps-ideals |
| $\bigvee S$ | the join of a subset S of a complete lattice | @sec:ltc-complete |
| $\bigwedge S$ | the meet of a subset S of a complete lattice | @sec:ltc-complete |
| $\mathcal{P}(X)$ | the power set of a set, the set of its subsets | @sec:ltc-complete |
| $\overline{\mathbb{R}}$ | the extended real line, the reals with the two points minus infinity and infinity | @sec:ltc-complete |
| $\operatorname{Sub}(G)$ | the lattice of the subgroups of a group G | @sec:ltc-complete |
| $\operatorname{Fix} f$ | the set of the fixed points of a map f | @sec:ltc-knaster-tarski |
| $K(L)$ | the set of the compact elements of a complete lattice L | @sec:ltc-algebraic |
| $A^{\to}$ | the set of the y related to each element of a set A, for a relation R | @sec:ltc-polarities |
| $B^{\gets}$ | the set of the x related to each element of a set B, for a relation R | @sec:ltc-polarities |
| $\operatorname{DM}(P)$ | the Dedekind-MacNeille completion of a partially ordered set P, the set of its cuts | @sec:ltc-polarities |
