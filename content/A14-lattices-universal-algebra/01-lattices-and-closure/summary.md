---
title: Summary
---

- A lattice is a nonempty partially ordered set in which each two elements have a join $a \vee b$ and a meet $a \wedge b$ (@def:ltc-lattice). Equivalently, it is a set with two operations that satisfy the commutative, associative and absorption laws (@thm:ltc-two-definitions).
- In a family of closed sets, the meet of two members is their intersection. The join is the least member that contains their union.
- A bijection between lattices is an isomorphism exactly when it and its inverse preserve order (@prop:ltc-order-iso). Ideals are down-sets closed under joins (@def:ltc-ideal).
- A complete lattice has a join and a meet for each subset, and all joins give all meets (@prop:ltc-all-joins). Power sets and $[0, 1]$ are complete, and $\mathbb{Q} \cap [0, 1]$ is not.
- Knaster-Tarski theorem: an order-preserving map $f$ of a complete lattice has the least fixed point $\bigwedge \{x : f(x) \le x\}$. Its fixed points form a complete lattice (@thm:ltc-knaster-tarski). The theorem of Schröder and Bernstein follows (@prop:ltc-schroder-bernstein).
- Closure operators and closure systems correspond one to one. The closed sets form a complete lattice with $\bigvee \mathcal{S} = C(\bigcup \mathcal{S})$ (@thm:ltc-closure-correspondence).
- An algebraic lattice is a complete lattice in which each element is a join of compact elements (@def:ltc-compact). These are the lattices of closed sets of algebraic closure operators (@thm:ltc-algebraic-lattice).
- A relation between two sets gives a polarity. Its composites are closure operators, and the two lattices of closed sets are dual to each other (@thm:ltc-polarity).
- The cuts of a partially ordered set $P$ form its Dedekind-MacNeille completion, a complete lattice that contains $P$ (@prop:ltc-macneille). For $\mathbb{Q}$ it is the extended real line.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \vee b$ | the join of a and b | @sec:ltc-two-definitions |
| $a \wedge b$ | the meet of a and b | @sec:ltc-two-definitions |
| $\mathord{\downarrow} a$ | the set of the $x$ with $x \le a$ | @sec:ltc-two-definitions |
| $\mathord{\uparrow} a$ | the set of the $x$ with $a \le x$ | @sec:ltc-two-definitions |
| $\mathcal{I}(L)$ | the lattice of the ideals of L | @sec:ltc-maps-ideals |
| $\bigvee S$ | the join of a subset S of a complete lattice | @sec:ltc-complete |
| $\bigwedge S$ | the meet of a subset S of a complete lattice | @sec:ltc-complete |
| $\mathcal{P}(X)$ | the set of the subsets of X | @sec:ltc-complete |
| $\overline{\mathbb{R}}$ | the extended real line | @sec:ltc-complete |
| $\operatorname{Sub}(G)$ | the lattice of the subgroups of a group G | @sec:ltc-complete |
| $\operatorname{Fix} f$ | the set of the fixed points of a map f | @sec:ltc-knaster-tarski |
| $K(L)$ | the set of the compact elements of a complete lattice L | @sec:ltc-algebraic |
| $A^{\to}$ | the set of the y related to each element of a set A, for a relation R | @sec:ltc-polarities |
| $B^{\gets}$ | the set of the x related to each element of a set B, for a relation R | @sec:ltc-polarities |
| $\operatorname{DM}(P)$ | the Dedekind-MacNeille completion of P | @sec:ltc-polarities |
