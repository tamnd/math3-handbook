---
title: Summary
---

- In a forcing poset, $p \le q$ says that $p$ is stronger. Two conditions are compatible if they have a common extension, and an antichain consists of pairwise incompatible conditions (@def:fpos-poset).
- A set is dense if each condition has an extension in it, and predense if each condition is compatible with one of its members (@def:fpos-dense). Each dense set contains a maximal antichain (@lem:fpos-maximal-antichain).
- Some filter meets each set of a countable list of dense sets (@lem:fpos-rasiowa-sikorski). So a countable transitive model $M$ has generic filters, and they are not in $M$ if the poset is atomless (@prop:fpos-not-in-model).
- A generic filter on $\operatorname{Fn}(I, J)$ is the same as a function from $I$ to $J$ (@prop:fpos-generic-function). It can be a new real, a map from $\omega$ onto $\lambda$, or a list of different reals.
- To be generic, it is enough to meet the open dense sets, or the maximal antichains, of $M$ (@prop:fpos-equivalent). A generic filter meets each set in $M$ that is dense below a member (@prop:fpos-dense-below).
- Dense sets of $\operatorname{Fn}(\omega, 2)$ are dense open sets of $2^\omega$ (@thm:fpos-baire), and the isomorphism of two countable dense orders comes from a filter (@thm:fpos-back-and-forth).
- Each poset has a dense embedding into the nonzero elements of a complete Boolean algebra, and this algebra is unique (@thm:fpos-completion).
- A dense embedding carries generic filters in both directions (@lem:fpos-dense-embedding). All countable atomless posets do the same work (@thm:fpos-countable-atomless).
- $\operatorname{Fn}(I, J, \kappa)$ is weakly homogeneous (@prop:fpos-cohen-homogeneous). So special conditions do not matter for statements that mention none.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{P}$ | a forcing poset with the order $\le$ and the largest element $\mathbb{1}$ | @sec:fpos-posets |
| $p \perp q$ | $p$ and $q$ are incompatible | @sec:fpos-posets |
| $\operatorname{Fn}(I, J, \kappa)$ | the functions with fewer than $\kappa$ elements from a part of $I$ to $J$ | @sec:fpos-posets |
| $\operatorname{Fn}(I, J)$ | the finite functions from a part of $I$ to $J$ | @sec:fpos-posets |
| $\mathord{\downarrow} D$ | the conditions below some element of $D$ | @sec:fpos-posets |
| $N_p$ | the set of the $x \in 2^\omega$ with $p \subseteq x$ | @sec:fpos-baire |
| $B^+$ | the nonzero elements of the Boolean algebra $B$ | @sec:fpos-completion |
| $\neg U$ | the largest open set without a common point with $U$ | @sec:fpos-completion |
| $\operatorname{RO}(X)$ | the algebra of the regular open sets of $X$ | @sec:fpos-completion |
