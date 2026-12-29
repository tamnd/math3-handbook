---
title: Closed under a rule
---

Many families of sets in algebra and in topology have the same shape. Each family is a collection of subsets that are closed under a rule, and the collection is ordered by inclusion. This section looks at four such families and asks one question about all of them. It has no proofs. The rest of the chapter gives the tools to answer the question.

@fig:ltc-opening, at the start of the chapter, shows the four families. A line goes up from a set $A$ to a set $B$ when $A \subset B$ and no member of the family lies strictly between them.

The first family is the set of the subgroups of $S_3$, the group of the permutations of $\{1, 2, 3\}$ (@def:cos-subgroup-lattice). It has six members: the trivial group $\{e\}$, the three subgroups $\langle (1\,2) \rangle$, $\langle (1\,3) \rangle$, $\langle (2\,3) \rangle$ of order $2$, the subgroup $\langle (1\,2\,3) \rangle$ of order $3$, and $S_3$. The rule is: a product of two members of the set and the inverse of a member are again in the set.

The second family is the set of the subspaces of $\mathbb{R}^2$: the zero space, the lines through $0$, and the plane. The rule is: a sum of two vectors of the set and a multiple of a vector of the set are again in the set.

The third family is the set of the closed sets of a topological space. Take $X = \{1, 2, 3\}$, and let the open sets be $\varnothing$, $\{1\}$, $\{2\}$, $\{1, 2\}$ and $X$. The closed sets are their complements: $X$, $\{2, 3\}$, $\{1, 3\}$, $\{3\}$ and $\varnothing$.

The fourth family is the set of the equivalence relations on a set (@def:equivalence-relation). On $\{1, 2, 3\}$ there are five: the equality relation, the three relations that join one pair of points, and the relation that joins all points. The rule is: the relation is reflexive, symmetric and transitive. On a set with four points there are fifteen equivalence relations, and @sec:ltc-two-definitions draws them.

In each family, two members $A$ and $B$ have a least member that contains both. It is the least upper bound of $\{A, B\}$ in the order of inclusion (@def:least-upper-bound). In three of the four families, this least member is often not the union $A \cup B$.

- In $S_3$, the union of $\langle (1\,2) \rangle$ and $\langle (1\,3) \rangle$ has the three elements $e$, $(1\,2)$ and $(1\,3)$. It is not a subgroup, since the product $(1\,2)(1\,3)$ is a $3$-cycle that is not in the union. The least subgroup that contains both is $S_3$.
- In $\mathbb{R}^2$, the union of two different lines is not a subspace. The least subspace that contains both is the plane.
- For equivalence relations on $\{1, 2, 3\}$, the union of the relation that joins $1$ and $2$ and the relation that joins $2$ and $3$ is not transitive. It relates $1$ to $2$ and $2$ to $3$, but not $1$ to $3$. The least equivalence relation that contains both joins all three points.

For closed sets the union of two closed sets is closed. But the union of infinitely many closed sets need not be closed: in $\mathbb{R}$ the closed intervals $[1/n, 1]$ for $n \ge 1$ have the union $(0, 1]$. The least closed set that contains all of them is $[0, 1]$.

In each family, two members $A$ and $B$ also have a greatest member inside both, and here it is the intersection $A \cap B$. An intersection of subgroups is a subgroup, an intersection of subspaces is a subspace, and the same holds for closed sets and for equivalence relations. This is true for the intersection of any number of members, not only of two.

Now the question. Let $F$ be one of these families, and let $f$ be a map of $F$ to itself that keeps inclusion: $A \subseteq B$ gives $f(A) \subseteq f(B)$. Must $f$ have a fixed point, a member $A$ with $f(A) = A$?

Here is one test. In $S_3$, let $f(H) = (1\,2) H (1\,2)$, the conjugate of $H$ by $(1\,2)$. A conjugate of a subgroup is a subgroup, and conjugation keeps inclusion. The map $f$ fixes $\{e\}$, $\langle (1\,2) \rangle$, $\langle (1\,2\,3) \rangle$ and $S_3$, and it exchanges $\langle (1\,3) \rangle$ and $\langle (2\,3) \rangle$. So $f$ has four fixed points.

A family with no largest member can have a map without a fixed point. The integers $\mathbb{Z}$ with their usual order have the map $n \mapsto n + 1$. It keeps the order, and it fixes no integer. In $\mathbb{Z}$ also each two elements have a least upper bound, their maximum. So the answer must use more than the bounds of pairs.

@sec:ltc-two-definitions defines lattices in two ways and shows that the two ways agree. @sec:ltc-maps-ideals studies the maps between lattices and the ideals of a lattice. @sec:ltc-complete defines complete lattices, in which each subset has a least upper bound, and @sec:ltc-knaster-tarski proves that each order-preserving map of a complete lattice has a fixed point. @sec:ltc-closure-operators shows that families closed under a rule are the same thing as closure operators. @sec:ltc-algebraic finds the lattices that come from rules with finitely many inputs, and @sec:ltc-polarities builds lattices from a relation between two sets.

::: check chk:ltc-opening

1. Find the least subspace of $\mathbb{R}^2$ that contains the line through $(1, 0)$ and the line through $(0, 1)$. Find the greatest subspace that lies inside both lines.
2. In the topology on $\{1, 2, 3\}$ of this section, find the least closed set that contains $1$, and the least closed set that contains $1$ and $2$.
3. Let $f(H) = (1\,2\,3) H (1\,2\,3)^{-1}$ on the subgroups of $S_3$. Find the fixed points of $f$.
:::
