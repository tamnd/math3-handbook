---
title: "Link: solvable groups"
---

This section is for the readers of A3 Groups. The later chapters do not depend on it.

## Why five points {#sec:ckts-link-five-points link=A3}

Barrington's construction works with permutations of five points. Would four points do? The proof needs a set $X$ of permutations without $e$ in which each element $\sigma$ is a commutator of two elements of $X$. The 5-cycles are such a set.

::: proposition prop:ckts-solvable (No such set in a solvable group) {lean="none: a short argument with the derived series; Mathlib has IsSolvable"}
Let $G$ be a solvable group (@def:solv-solvable). There is no nonempty set $X \subseteq G \setminus \{e\}$ such that each $\sigma \in X$ has the form $p \, q \, p^{-1} q^{-1}$ with $p, q \in X$.
:::

::: proof
Let $G = G^{(0)} \supseteq G^{(1)} \supseteq \cdots$ be the derived series (@def:solv-derived-series). Let $X$ be a set in which each element is a commutator of two elements of $X$. We show $X \subseteq G^{(i)}$ by induction on $i$. This is clear for $i = 0$. If $X \subseteq G^{(i)}$, then each $\sigma \in X$ is a commutator of two elements of $G^{(i)}$, so it is in $G^{(i+1)}$. Since $G$ is solvable, $G^{(m)} = \{e\}$ for some $m$ (@prop:solv-derived-criterion). So $X \subseteq \{e\}$, and $X$ is empty if it does not contain $e$.
:::

All permutation groups on at most four points are solvable (@thm:solv-sn), so the construction needs five points. In the other direction, $S_5$ is not solvable. Its derived series stops at $A_5$, a simple group (@thm:alt-a5-simple) in which every element is a product of commutators. A3 multiplies permutations from right to left. This exchanges $p \, q \, p^{-1} q^{-1}$ with the commutator of $q^{-1}$ and $p^{-1}$, and it changes nothing in the argument.

The conjugation has a small trap. In $S_5$ all $24$ 5-cycles are conjugate (@thm:alt-conjugacy). In $A_5$ they split into two classes of $12$ (@ex:alt-classes-a5). So the $\theta$ of @lem:ckts-commutator cannot always be chosen in $A_5$. The lists still have all their permutations in $A_5$.

So the proof cannot work with four states. This is a statement about the proof only: a branching program of width $4$ may also use functions that are not permutations.

::: check chk:ckts-link-solvable
1. Which is the last nontrivial group in the derived series of $S_4$? Why does no commutator help there?
2. Let $X$ be the set of all 3-cycles in $A_5$. Is each 3-cycle a commutator of two 3-cycles?
:::
