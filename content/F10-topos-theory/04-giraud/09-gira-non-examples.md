---
title: Six categories that are not toposes
---

Giraud's conditions give a quick test. To show that a category is not a Grothendieck topos, it is enough to find one condition that fails. This section does this for six categories of the earlier volumes.

::: proposition prop:gira-non-examples (Six non-examples) {lean="none: this chapter has no Lean ties"}
None of the following categories is a Grothendieck topos.

1. $\mathsf{Ab}$: sums are not stable, so (G2) fails.
2. $\mathsf{Top}$: (G3) fails, and so does the first half of (G4).
3. $\mathsf{CHaus}$, the compact Hausdorff spaces: (G2) fails for a countable sum.
4. $\mathsf{FinSet}$: (G2) fails, since a countable sum of points does not exist.
5. $\mathsf{Pos}$, the posets and monotone maps: the first half of (G4) fails.
6. $\mathsf{Cat}$, the small categories: the first half of (G4) fails.
:::

::: proof
By @thm:gira-giraud, it is enough to show that one of the conditions fails in each category.

1. This is @ex:gira-ab-sum: the diagonal $\mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}$ pulls back the two summands to $0$ and $0$, and $0 \oplus 0 \ne \mathbb{Z}$.

2. @ex:gira-rationals gives an equivalence relation that is not effective. For (G4), let $D$ be a set with two points and the discrete topology, and $I$ the same set with the indiscrete topology. The identity map $e \colon D \to I$ is continuous and onto, so it is an epi. It is one to one, so its kernel pair is $1_D, 1_D$, with the coequalizer $1_D$. If $e$ were effective, it would be isomorphic to $1_D$ under $D$, and so a homeomorphism. It is not one.

3. Suppose that (G2) holds, and let $K$ be a sum of countably many copies of the point $1$, with the injections $\iota_n \colon 1 \to K$. A map $1 \to K$ is a point $p$ of $K$. Limits in $\mathsf{CHaus}$ are formed as in $\mathsf{Top}$ (@prop:aft-compact-complete), so the pullback of $\iota_n$ along $p$ is a point if $p = \iota_n$ and empty if not. By stability, the point $1$ is the sum of these pullbacks. So $p = \iota_n$ for some $n$, and the points of $K$ are the $\iota_n$, which are distinct by disjointness. Now let $A \subseteq \mathbb{N}$, and let $f \colon K \to \{0, 1\}$ be the map with $f \iota_n = 1$ exactly for $n \in A$, where $\{0, 1\}$ is discrete. The map exists by the property of the sum. So each set $\{ \iota_n : n \in A \}$ is open, and $K$ is an infinite discrete space. It is not compact, a contradiction.

4. Suppose that $K$ is a sum of countably many points in $\mathsf{FinSet}$. The maps $K \to \{0, 1\}$ correspond to the functions $\mathbb{N} \to \{0, 1\}$, and these are infinite in number. But $K$ is finite, so it has finitely many maps to $\{0, 1\}$.

5. Let $A = \{a, b\}$ with no order between $a$ and $b$, and let $C$ be the same set with $a < b$. The identity map $e \colon A \to C$ is monotone and onto, so it is an epi. It is one to one, so as in part 2 it is not effective, since it is not an isomorphism of posets.

6. Let $[1]$ be the category with two objects and one arrow $0 \to 1$ besides the identities. Let $I$ be the category with two objects and an isomorphism between them, and let $e \colon [1] \to I$ send the arrow to the isomorphism. A functor out of $I$ is fixed by the image of this isomorphism, since its inverse must go to the inverse. So $e$ is an epi. It is one to one on objects and on arrows, so its kernel pair is $1, 1$. As in part 2, $e$ is not effective, since $[1]$ is not isomorphic to $I$.
:::

The proof finds one failure in each case, and other conditions can fail as well. The point $1$ generates $\mathsf{Top}$, $\mathsf{CHaus}$, $\mathsf{FinSet}$ and $\mathsf{Pos}$, so (G5) holds there. Sums in $\mathsf{Top}$, $\mathsf{Pos}$ and $\mathsf{Cat}$ are disjoint unions, and they are disjoint and stable.

## Finite sums

Parts 3 and 4 fail only for infinite sums. With finite sums in (G2), and without (G5), the conditions define a class of categories that contains $\mathsf{FinSet}$ and $\mathsf{CHaus}$.

::: definition def:gira-pretopos (Pretopos) {lean="none: this chapter has no Lean ties"}
A **pretopos** is a category with finite limits and with disjoint and stable finite sums that has two more properties. Each internal equivalence relation is effective, and each epi is effective and stable under pullback.
:::

$\mathsf{FinSet}$ is a pretopos. Finite limits and finite sums of finite sets are finite, and the quotient of a finite set by an equivalence relation is finite. $\mathsf{CHaus}$ is a pretopos too (@exr:gira-chaus-pretopos). Each Grothendieck topos is a pretopos, and so is each elementary topos of Chapter 5.

## Degenerate toposes

Two kinds of category pass the test only in a trivial way. In a category with a zero object, stable sums force each object to be a zero object [@giraud1964, Remarque 9.26]. In a preorder, the two injections $1 \to 1 \sqcup 1$ are equal, so disjointness makes $1$ initial. In both cases each object is initial, and the topos is equivalent to the category with one object and one arrow. This is the topos of sheaves on the empty category. @exr:gira-zero-object and @exr:gira-preorder ask for the proofs. So no poset with more than one element is a Grothendieck topos, and $\mathsf{Ab}$ fails also for this reason.

The category $\mathsf{Open}(X)$ of a space is a preorder whose sums are unions, and they are stable by the frame law. They are not disjoint. The two injections $U \to U \cup U$ are both the identity, and for $U \neq \varnothing$ their pullback is $U$, not $\varnothing$. A topos keeps the sum $U \sqcup U$ and the union $U \cup U$ apart.

::: check chk:gira-non-examples
1. Which condition fails for the category of finite groups, and why?
2. In part 5 of the proof, what is the kernel pair of $e$, as a subset of $A \times A$?
3. Is the category of nonempty sets a Grothendieck topos? Which condition fails?
:::
