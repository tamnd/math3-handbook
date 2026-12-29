---
title: Rank
---

The rank of a matrix is the largest number of independent columns. This section gives each subset of a matroid a rank in the same way. The rank function obeys three laws, and these three laws define matroids as fully as the laws of independent sets do.

## Restriction and rank

Let $M = (E, \mathcal{I})$ be a matroid and let $X \subseteq E$. The independent sets of $M$ that lie in $X$ obey (I1), (I2) and (I3) again, since the three laws speak only of independent sets and their elements. So they form a matroid $M | X$ on $X$, the *restriction* of $M$ to $X$. Its bases are the maximal independent subsets of $X$. By @prop:mtd-bases they all have the same size, and each independent subset of $X$ lies in one of them.

::: definition def:mtd-rank (Rank function) {lean="none: Mathlib has `Matroid.eRk` with values in the extended natural numbers; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $M = (E, \mathcal{I})$ be a matroid. The rank function of $M$ is the map $r$ on the subsets of $E$ given by
$$ r(A) = \max \, \{ \lvert I \rvert : I \in \mathcal{I}, \ I \subseteq A \} . $$
We write $r_M$ when more than one matroid is in play. A *base of* $A$ is an independent set $I \subseteq A$ with $\lvert I \rvert = r(A)$, that is, a base of $M | A$. The number $r(E)$ is the rank $r(M)$ of $M$.
:::

The rank function has its home, as a concept, in C7, Chapter 8, where it is used for optimization. A set $A$ is independent exactly when $r(A) = \lvert A \rvert$. So the rank function determines the matroid.

For the vector matroid $M[\varphi]$ of @prop:mtd-vectors, $r(A)$ is the dimension of the span of the vectors $\varphi(e)$ with $e \in A$. For a matrix this is the rank of the columns in $A$, as in A1 (@def:rank). For the cycle matroid $M(G)$ of a graph with $n$ vertices,
$$ r(A) = n - c(A) , $$ {#eq:mtd-graph-rank}
where $c(A)$ is the number of components of the graph $(V, A)$ with all vertices of $G$ and the edges in $A$. Indeed, a maximal forest in $A$ is a spanning tree in each component of $(V, A)$, and it has $n - c(A)$ edges by @prop:tree-forest-edges.

## The three laws

::: theorem thm:mtd-rank (The laws of rank) {lean="none: Mathlib has `Matroid.eRk` and its law `Matroid.eRk_inter_add_eRk_union_le`; the converse is planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $E$ be a finite set.

1. The rank function $r$ of a matroid on $E$ has these three laws, for all $A, B \subseteq E$:
   - (R1) $0 \le r(A) \le \lvert A \rvert$;
   - (R2) if $A \subseteq B$, then $r(A) \le r(B)$;
   - (R3) $r(A \cup B) + r(A \cap B) \le r(A) + r(B)$.
2. Conversely, let $r$ be a map from the subsets of $E$ to the integers with (R1), (R2) and (R3). Then $\mathcal{I} = \{ A \subseteq E : r(A) = \lvert A \rvert \}$ is the family of independent sets of a matroid on $E$, and the rank function of this matroid is $r$.
:::

Law (R3) is called *submodularity*. Before the proof, here is a step that we use often. For each $A \subseteq E$ and $e \in E$,
$$ r(A) \le r(A \cup \{e\}) \le r(A) + 1 . $$ {#eq:mtd-unit}
For the rank function of a matroid this holds since a base of $A \cup \{e\}$ minus $e$ is an independent subset of $A$. For a map with (R1) to (R3) it follows from (R2) and, for $e \notin A$, from (R3) applied to $A$ and $\{e\}$: $r(A \cup \{e\}) + r(\emptyset) \le r(A) + r(\{e\}) \le r(A) + 1$, with $r(\emptyset) = 0$ by (R1).

::: proof
The plan is this. Part 1 counts a base of $A \cup B$ that is grown from a base of $A \cap B$. Part 2 first shows that elements which do not raise the rank one at a time do not raise it together. Then the three laws of independent sets follow quickly.

Part 1. Law (R1) holds since $\emptyset$ is an independent subset of $A$ and each independent subset of $A$ has at most $\lvert A \rvert$ elements. Law (R2) holds since an independent subset of $A$ is an independent subset of $B$. For (R3), let $I$ be a base of $A \cap B$. It is an independent subset of $A \cup B$, so it lies in a base $J$ of $A \cup B$. The set $J \cap A$ is an independent subset of $A$, so $\lvert J \cap A \rvert \le r(A)$, and in the same way $\lvert J \cap B \rvert \le r(B)$. The set $J \cap A \cap B$ is independent, lies in $A \cap B$ and contains $I$. Since $I$ is a maximal independent subset of $A \cap B$, we get $J \cap A \cap B = I$. Now count:
$$ r(A) + r(B) \ge \lvert J \cap A \rvert + \lvert J \cap B \rvert = \lvert J \cap (A \cup B) \rvert + \lvert J \cap A \cap B \rvert = \lvert J \rvert + \lvert I \rvert . $$
Since $\lvert J \rvert = r(A \cup B)$ and $\lvert I \rvert = r(A \cap B)$, this is (R3).

Part 2. First a lemma. *Let $A \subseteq E$, and let $X \subseteq E$ be a set with $r(A \cup \{x\}) = r(A)$ for each $x \in X$. Then $r(A \cup X) = r(A)$.* We use induction on $\lvert X \rvert$. For $X = \emptyset$ there is nothing to prove. Otherwise write $X = X' \cup \{x\}$ with $x \notin X'$. By induction $r(A \cup X') = r(A)$. Apply (R3) to the sets $A \cup X'$ and $A \cup \{x\}$. Their union is $A \cup X$, and their intersection contains $A$, so its rank is at least $r(A)$ by (R2). So
$$ r(A \cup X) + r(A) \le r(A \cup X') + r(A \cup \{x\}) = 2\, r(A) , $$
and $r(A \cup X) \le r(A)$. With (R2) we get equality.

Now the laws of independent sets. (I1): $r(\emptyset) = 0$ by (R1), so $\emptyset \in \mathcal{I}$. (I2): let $J \in \mathcal{I}$ and $I \subseteq J$. By (R3) for $I$ and $J \setminus I$, and by (R1),
$$ \lvert J \rvert = r(J) \le r(I) + r(J \setminus I) - r(\emptyset) \le r(I) + \lvert J \setminus I \rvert , $$
so $r(I) \ge \lvert J \rvert - \lvert J \setminus I \rvert = \lvert I \rvert$. With (R1), $r(I) = \lvert I \rvert$ and $I \in \mathcal{I}$. (I3): let $I, J \in \mathcal{I}$ with $\lvert I \rvert < \lvert J \rvert$. Suppose that $I \cup \{e\} \notin \mathcal{I}$ for each $e \in J \setminus I$. By @eq:mtd-unit the rank $r(I \cup \{e\})$ is $\lvert I \rvert$ or $\lvert I \rvert + 1$, and the second value would put $I \cup \{e\}$ in $\mathcal{I}$. So $r(I \cup \{e\}) = r(I)$ for each $e \in J \setminus I$, and also for $e \in I$. The lemma with $X = J$ and (R2) give
$$ \lvert J \rvert = r(J) \le r(I \cup J) = r(I) = \lvert I \rvert , $$
which is false. So some $e \in J \setminus I$ has $I \cup \{e\} \in \mathcal{I}$.

Last, the rank function. Let $A \subseteq E$ and let $I$ be a maximal member of $\mathcal{I}$ inside $A$. It has $\lvert I \rvert$ elements, the rank of $A$ in the new matroid. For each $e \in A \setminus I$ the set $I \cup \{e\}$ is not in $\mathcal{I}$, so $r(I \cup \{e\}) = r(I)$ as in the proof of (I3). The lemma with $X = A \setminus I$ gives $r(A) = r(I) = \lvert I \rvert$.
:::

## Examples and a warning

For subspaces $U$ and $W$ of a vector space, $\dim(U + W) + \dim(U \cap W) = \dim U + \dim W$. The rank of sets of vectors only obeys the inequality (R3), since the span of $A \cap B$ can be smaller than the intersection of the spans of $A$ and $B$. In the matroid of @sec:mtd-opening take $A = \{a, b\}$ and $B = \{d, e\}$. The spans meet in the line through $c = (1, 1, 0)$, but $A \cap B = \emptyset$:
$$ r(A \cup B) + r(A \cap B) = 3 + 0 < 4 = r(A) + r(B) . $$
For $A = \{a, b, c\}$ and $B = \{c, d, e\}$ there is equality: $3 + 1 = 2 + 2$.

::: example ex:mtd-rank-fails (The rank of a family that is not a matroid)
For any family $\mathcal{F}$ that obeys (I1) and (I2) we can define $r(A)$ as the largest size of a member of $\mathcal{F}$ inside $A$. Laws (R1) and (R2) hold. For the matchings @eq:mtd-bad-list of the path $y\,x\,z$, take $A = \{x, y\}$ and $B = \{x, z\}$. Then $r(A) = r(B) = 1$, $r(A \cap B) = r(\{x\}) = 1$, and $r(A \cup B) = r(\{x, y, z\}) = 2$. So $2 + 1 > 1 + 1$, and (R3) fails, as it must by @thm:mtd-rank.
:::

::: pitfall pit:mtd-rank-words (Rank of a set and rank of the matroid)
The word rank has three uses here: the rank $r(A)$ of a set, the rank $r(M) = r(E)$ of the matroid, and the rank of a matrix in A1. For a matrix $A$, the rank of the matrix is $r(M[A])$, the rank of the whole matroid of its columns. A set of rank $k$ need not have $k$ elements: in $M(K_4)$ a triangle has three edges and rank 2.
:::

::: check chk:mtd-rank

1. In the cycle matroid of $K_4$, find the rank of a triangle, of a path with three edges, and of a perfect matching, with @eq:mtd-graph-rank.
2. Show that $r(A \cup \{e, f\}) = r(A)$ when $r(A \cup \{e\}) = r(A \cup \{f\}) = r(A)$, from (R2) and (R3) only.
3. Let $r(A) = \min(\lvert A \rvert, 2)$ on a set $E$ with four elements. Check (R3) for $A = \{1, 2\}$ and $B = \{3, 4\}$, and list the independent sets.
:::
