---
title: ind and Ind
---

This section defines the small inductive dimension by boundaries of neighbourhoods of points and the large one by boundaries of neighbourhoods of closed sets. In dimension $0$ both agree with $\dim$.

## Boundaries and partitions

Regular and normal spaces are $T_1$ in this book (@def:sax-regular, @def:sax-normal). For an open set $U$ of a space $X$, the boundary of $U$ is $\partial U = \overline{U} \setminus U$. It is a closed set. For a subspace $M$ and a set $U$ open in $M$, we write $\partial_M U$ for the boundary of $U$ in $M$.

::: definition def:indd-partition (Partition between two sets) {lean="none: Mathlib has no partition between two sets; not yet tied"}
Let $A$ and $B$ be disjoint sets of a space $X$. A **partition between** $A$ and $B$ is a set $L \subseteq X$ such that $X \setminus L = U \cup W$ with $U$ and $W$ open and disjoint, $A \subseteq U$ and $B \subseteq W$.
:::

A partition $L$ is closed, since $X \setminus L$ is open. The empty set is a partition between $A$ and $B$ exactly when there is a set that is open and closed, contains $A$ and misses $B$. Boundaries and partitions are close relatives (@fig:indd-partition).

::: lemma lem:indd-boundary (Boundaries and partitions) {lean="none: Mathlib has frontier and IsClopen; partitions are not yet tied"}
Let $A$ and $B$ be disjoint sets of a space $X$.

1. If $U$ is open, $A \subseteq U$ and $\overline{U} \cap B = \varnothing$, then $\partial U$ is a partition between $A$ and $B$.
2. If $L$ is a partition between $A$ and $B$ with $X \setminus L = U \cup W$ as in @def:indd-partition, then $\partial U \subseteq L$.
:::

::: proof
1. We have $X \setminus \partial U = U \cup (X \setminus \overline{U})$. These two sets are open and disjoint, $A \subseteq U$ and $B \subseteq X \setminus \overline{U}$.

2. The set $X \setminus W$ is closed and contains $U$, so $\overline{U} \subseteq X \setminus W$. So $\partial U = \overline{U} \setminus U$ misses both $U$ and $W$, and lies in $L$.
:::

::: figure fig:indd-partition {fig=g27-indd-partition width=0.8}
A partition $L$ between closed sets $A$ and $B$ in a square. The complement of $L$ is the union of the disjoint open sets $U \supseteq A$ and $W \supseteq B$. The boundary of $U$ is the part of $L$ that touches $U$.
:::

## The two inductive dimensions

A subspace of a regular space is regular, and a closed subspace of a normal space is normal. This lets the next two definitions recurse.

::: definition def:indd-ind (Small inductive dimension) {lean="none: Mathlib has HasSmallInductiveDimensionLE and smallInductiveDimension; the tie waits for Math3/G27/Ch05Inductive.lean"}
Let $X$ be a regular space. We define $\operatorname{ind} X \le n$ for the integers $n \ge -1$ by recursion.

1. $\operatorname{ind} X \le -1$ when $X = \varnothing$.
2. For $n \ge 0$, $\operatorname{ind} X \le n$ when for each point $x \in X$ and each open $V \ni x$ there is an open $U$ with $x \in U \subseteq V$ and $\operatorname{ind} \partial U \le n - 1$.

Then $\operatorname{ind} X = n$ when $\operatorname{ind} X \le n$ and not $\operatorname{ind} X \le n - 1$, and $\operatorname{ind} X = \infty$ when $\operatorname{ind} X \le n$ for no $n$. The number $\operatorname{ind} X$ is the **small inductive dimension** of $X$.
:::

::: definition def:indd-ind-large (Large inductive dimension) {lean="none: (new) Mathlib has no large inductive dimension; the TODO of Mathlib.Topology.InductiveDimension.Classes names it"}
Let $X$ be a normal space. We define $\operatorname{Ind} X \le n$ for the integers $n \ge -1$ by recursion.

1. $\operatorname{Ind} X \le -1$ when $X = \varnothing$.
2. For $n \ge 0$, $\operatorname{Ind} X \le n$ when for each closed $A \subseteq X$ and each open $V \supseteq A$ there is an open $U$ with $A \subseteq U \subseteq V$ and $\operatorname{Ind} \partial U \le n - 1$.

The values $\operatorname{Ind} X = n$ and $\operatorname{Ind} X = \infty$ are defined as for $\operatorname{ind}$. The number $\operatorname{Ind} X$ is the **large inductive dimension** of $X$.
:::

In both definitions $\partial U$ is a subspace of the right kind: a subspace of a regular space, and a closed subspace of a normal space. Both dimensions take values in $\{ -1, 0, 1, \dots, \infty \}$. They are $-1$ exactly for the empty space. A homeomorphism carries open sets to open sets and boundaries to boundaries, so induction on $n$ shows that homeomorphic spaces have the same $\operatorname{ind}$ and the same $\operatorname{Ind}$. Mathlib defines $\operatorname{ind} X \le n$ by a base of open sets with small boundaries, which is the same condition. Urysohn and Menger worked with $\operatorname{ind}$, and Čech defined $\operatorname{Ind}$ for normal spaces.

The small inductive dimension can only fall on a subspace. Mathlib states this as `smallInductiveDimension_subtype_le`.

::: lemma lem:indd-subspace (Subspaces) {lean="none: Mathlib has smallInductiveDimension_subtype_le; the tie waits for Math3/G27/Ch05Inductive.lean"}
Let $X$ be a regular space and $M \subseteq X$. Then $\operatorname{ind} M \le \operatorname{ind} X$.
:::

::: proof
We prove by induction on $n \ge -1$ that $\operatorname{ind} X \le n$ implies $\operatorname{ind} M \le n$ for each regular $X$ and each $M \subseteq X$. For $n = -1$, $X$ is empty, and so is $M$.

Let $n \ge 0$, and assume the claim for $n - 1$. Let $x \in M$, and let $V'$ be open in $M$ with $x \in V'$. Write $V' = V \cap M$ with $V$ open in $X$. There is an open $U$ of $X$ with $x \in U \subseteq V$ and $\operatorname{ind} \partial U \le n - 1$. The set $U \cap M$ is open in $M$, and $x \in U \cap M \subseteq V'$. Its closure in $M$ is $\overline{U \cap M} \cap M \subseteq \overline{U} \cap M$, so
$$ \partial_M (U \cap M) \subseteq (\overline{U} \cap M) \setminus U = \partial U \cap M . $$
So $\partial_M (U \cap M)$ is a subspace of $\partial U$, and the induction hypothesis gives $\operatorname{ind} \partial_M (U \cap M) \le n - 1$. So $\operatorname{ind} M \le n$.
:::

For the large inductive dimension a closed subspace has $\operatorname{Ind} F \le \operatorname{Ind} X$ (@exr:indd-ind-closed). The two dimensions compare in one direction for all normal spaces.

::: proposition prop:indd-ind-le-ind (ind is at most Ind) {lean="none: (new) Mathlib has no large inductive dimension; the tie waits for Math3/G27/Ch05Inductive.lean"}
Let $X$ be a normal space. Then $\operatorname{ind} X \le \operatorname{Ind} X$.
:::

::: proof
A normal space is regular, so $\operatorname{ind} X$ is defined. We prove by induction on $n \ge -1$ that $\operatorname{Ind} X \le n$ implies $\operatorname{ind} X \le n$ for each normal space $X$. If $\operatorname{Ind} X = \infty$ there is nothing to prove. For $n = -1$, $X$ is empty.

Let $n \ge 0$, and assume the claim for $n - 1$. Let $x \in X$, and let $V$ be open with $x \in V$. The set $A = \{ x \}$ is closed, since $X$ is $T_1$. So there is an open $U$ with $x \in U \subseteq V$ and $\operatorname{Ind} \partial U \le n - 1$. The set $\partial U$ is closed in $X$, so it is a normal space, and the induction hypothesis gives $\operatorname{ind} \partial U \le n - 1$. So $\operatorname{ind} X \le n$.
:::

Section 5.6 proves equality for separable metric spaces. Section 5.8 tells of normal spaces, and even metric spaces, with $\operatorname{ind} X < \operatorname{Ind} X$.

## First examples

::: example ex:indd-point-interval (A point, the interval and the circle)
A space with one point has $\operatorname{ind} = 0$: it is not empty, and $U = X$ has $\partial U = \varnothing$.

A finite $T_1$ space $X$ is discrete, since each finite set is closed, and so each set is closed and open. Each open $U$ has $\partial U = \varnothing$. So $\operatorname{ind} X = 0$ when $X \ne \varnothing$.

For the interval $I = [0, 1]$, let $x \in I$ and $V \ni x$ be open. Choose $\varepsilon > 0$ with $(x - \varepsilon, x + \varepsilon) \cap I \subseteq V$, and put $U = (x - \varepsilon/2, x + \varepsilon/2) \cap I$. Its boundary in $I$ has at most two points, so its $\operatorname{ind}$ is at most $0$. So $\operatorname{ind} I \le 1$. Suppose that $\operatorname{ind} I \le 0$. Then $0$ has a neighbourhood $U \subseteq [0, \frac12)$ with $\partial U = \varnothing$, so $U$ is open, closed, not empty, and not $I$. This is false, since $I$ is connected. So $\operatorname{ind} I = 1$.

The circle $S^1$ has $\operatorname{ind} S^1 = 1$ by the same argument with small open arcs, whose boundaries have two points. The circle is connected, so $\operatorname{ind} S^1 \ne 0$.
:::

## Zero-dimensional spaces

A regular space $X$ has $\operatorname{ind} X \le 0$ exactly when each point has arbitrarily small neighbourhoods with empty boundary, that is, open and closed. We call a set that is open and closed **clopen** here. So $\operatorname{ind} X \le 0$ exactly when the clopen sets of $X$ form a base of the topology. A nonempty space with this property is called zero-dimensional. A $T_1$ space with a base of clopen sets is regular: if $x \notin F$ with $F$ closed, a clopen $U$ with $x \in U \subseteq X \setminus F$ and its complement separate $x$ and $F$.

The next lemma lets us replace a base by a countable one.

::: lemma lem:indd-countable-base (Countable bases inside a base) {lean="none: Mathlib has TopologicalSpace.IsTopologicalBasis and SecondCountableTopology; this lemma is not yet tied"}
Let $X$ be a second countable space and $\mathcal{B}$ a base of $X$. Then $\mathcal{B}$ contains a countable base of $X$.
:::

::: proof
Let $\{ C_1, C_2, \dots \}$ be a countable base. For each pair $(i, j)$ such that some $B \in \mathcal{B}$ has $C_i \subseteq B \subseteq C_j$, choose one such $B_{ij}$. The family of the $B_{ij}$ is countable. Let $x \in V$ with $V$ open. Choose $j$ with $x \in C_j \subseteq V$, then $B \in \mathcal{B}$ with $x \in B \subseteq C_j$, then $i$ with $x \in C_i \subseteq B$. So $B_{ij}$ is defined, and $x \in C_i \subseteq B_{ij} \subseteq C_j \subseteq V$.
:::

In dimension $0$ the three dimensions $\operatorname{ind}$, $\operatorname{Ind}$ and $\dim$ (@def:covd-dim) agree on the spaces where they are defined.

::: proposition prop:indd-zero (Dimension zero) {lean="none: Mathlib has zeroDimensionalSpace_iff_isTopologicalBasis_isClopen for part 1; parts 2 and 3 need Ind and dim, which are (new)"}
1. A second countable space $X$ with $\operatorname{ind} X \le 0$ has a countable base of clopen sets.
2. A normal space $X$ has $\operatorname{Ind} X \le 0$ exactly when $\dim X \le 0$.
3. A Lindelöf regular space $X$ with $\operatorname{ind} X \le 0$ is normal and has $\operatorname{Ind} X \le 0$.

So a separable metric space has $\operatorname{ind} X = \operatorname{Ind} X = \dim X$ when one of the three numbers is at most $0$.
:::

::: proof
1. The clopen sets form a base, and @lem:indd-countable-base gives a countable base inside it.

2. Let $\operatorname{Ind} X \le 0$. We prove by induction on $k \ge 1$: each normal space $Y$ with $\operatorname{Ind} Y \le 0$ has, for each cover by $k$ open sets $U_1, \dots, U_k$, a finite refinement by disjoint open sets. For $k = 1$ take $\{ Y \}$. Let $k \ge 2$. The set $A = Y \setminus (U_2 \cup \dots \cup U_k)$ is closed and lies in $U_1$. So there is an open $W_1$ with $A \subseteq W_1 \subseteq U_1$ and $\partial W_1 = \varnothing$; so $W_1$ is clopen. The space $Y' = Y \setminus W_1$ is clopen in $Y$, so it is normal. It has $\operatorname{Ind} Y' \le 0$: a closed $A' \subseteq Y'$ inside an open $V' \subseteq Y'$ is closed in $Y$ inside a set open in $Y$, and a clopen set of $Y$ between them is clopen in $Y'$. The sets $U_i \cap Y'$ for $2 \le i \le k$ cover $Y'$, since $Y' \cap A = \varnothing$. The induction hypothesis gives disjoint open sets of $Y'$ that cover $Y'$ and refine them. They are open in $Y$, and with $W_1$ they form the refinement. This refinement has order at most $0$ (@def:covd-order), so $\dim X \le 0$.

   Let $\dim X \le 0$, and let $A \subseteq V$ with $A$ closed and $V$ open. The cover $\{ V, X \setminus A \}$ has a finite refinement $\{ W_1, \dots, W_m \}$ by disjoint open sets. Let $U$ be the union of the $W_j$ that meet $A$. Such a $W_j$ does not lie in $X \setminus A$, so $W_j \subseteq V$. So $A \subseteq U \subseteq V$. The complement of $U$ is the union of the other $W_j$, so it is open, and $U$ is clopen with $\partial U = \varnothing$. So $\operatorname{Ind} X \le 0$.

3. A Lindelöf regular space is normal (@thm:sax-lindelof-normal). Let $A \subseteq V$ with $A$ closed and $V$ open. For each $x \in X$ choose a clopen $U_x \ni x$ with $U_x \subseteq V$ if $x \in A$, and $U_x \subseteq X \setminus A$ if $x \notin A$. Countably many of them, $U_1, U_2, \dots$, cover $X$. Put $W_i = U_i \setminus (U_1 \cup \dots \cup U_{i-1})$. These sets are clopen, disjoint, and cover $X$. Let $U$ be the union of the $W_i$ that meet $A$. Such a $W_i$ lies in a $U_i$ that meets $A$, so $U_i \subseteq V$. So $A \subseteq U \subseteq V$. Both $U$ and its complement are unions of sets $W_i$, so $U$ is clopen. So $\operatorname{Ind} X \le 0$.

A separable metric space is second countable and Lindelöf (@thm:sax-second-countable), and normal. Parts 2 and 3 with @prop:indd-ind-le-ind give: $\operatorname{ind} X \le 0$, $\operatorname{Ind} X \le 0$ and $\dim X \le 0$ are equivalent. All three numbers are $-1$ exactly for the empty space, so they agree when one of them is at most $0$.
:::

::: check chk:indd-definitions
1. Show that $\operatorname{ind} \mathbb{Q} = 0$ with intervals whose ends are irrational.
2. Show that a regular space $X$ has $\operatorname{ind} X \le 0$ exactly when, for each $x \in X$, the clopen sets that contain $x$ form a neighbourhood base at $x$.
3. In the definition of $\operatorname{Ind}$, why do we need that a closed subspace of a normal space is normal?
:::
