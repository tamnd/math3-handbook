---
title: Binary matroids
---

The field $\mathbb{F}_2$ has the two elements $0$ and $1$, with $1 + 1 = 0$. A **binary matroid** is a matroid that is representable over $\mathbb{F}_2$. Over $\mathbb{F}_2$ the only nonzero coefficient is $1$, so a linear relation among columns says that a set of columns has sum $0$. This makes binary matroids easy to describe. The main theorem of this section gives four descriptions, one of them by an excluded minor.

## Fundamental cocircuits

Let $M$ be a matroid on $E$ with a base $B$. For $e \notin B$ we have the fundamental circuit $C(e, B)$ of @prop:mtd-fundamental. Dually, $E \setminus B$ is a base of $M^{*}$ by part 2 of @thm:mdm-dual. So each $b \in B$ has a fundamental circuit in $M^{*}$ with respect to $E \setminus B$. We write $C^{*}(b, B)$ for it and call it the *fundamental cocircuit* of $b$. It is a cocircuit of $M$, and $C^{*}(b, B) \cap B = \{b\}$.

::: lemma lem:mdm-fundamental-pair (Fundamental circuits and cocircuits) {lean="none: Mathlib has `Matroid.fundCircuit` and `Matroid.fundCocircuit` but not this statement at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $B$ be a base of $M$, let $b \in B$ and let $e \notin B$. Then $e \in C^{*}(b, B)$ exactly when $b \in C(e, B)$.
:::

::: proof
Apply @prop:mtd-fundamental to $M^{*}$ and its base $E \setminus B$. Then $e \in C^{*}(b, B)$ exactly when $((E \setminus B) \cup \{b\}) \setminus \{e\}$ is a base of $M^{*}$. By part 2 of @thm:mdm-dual, this holds exactly when the complement $(B \setminus \{b\}) \cup \{e\}$ is a base of $M$. By @prop:mtd-fundamental for $M$, this holds exactly when $b \in C(e, B)$.
:::

For a base $B$ of $M$, let $N_B$ be the matrix over $\mathbb{F}_2$ with rows indexed by $B$ and columns indexed by $E$, built as follows. The column of $b \in B$ is the unit vector of row $b$. For $e \notin B$, the entry in row $b$ is $1$ exactly when $b \in C(e, B)$. By @lem:mdm-fundamental-pair, row $b$ of $N_B$ has the entry $1$ exactly in the columns of $C^{*}(b, B)$.

If $M$ is binary, then $M = M[N_B]$. Indeed, @prop:mdm-standard-form gives a representation $(I_r \mid D)$ over $\mathbb{F}_2$ in which the column of $e \notin B$ has a nonzero entry exactly in the rows of $C(e, B) \setminus \{e\}$. The only nonzero entry in $\mathbb{F}_2$ is $1$, so this matrix is $N_B$.

## Four descriptions

::: theorem thm:mdm-binary (Binary matroids) {lean="none: Mathlib has no representable matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on a finite set $E$. These four conditions are equivalent.

1. $M$ is binary.
2. For each circuit $C$ and each cocircuit $D$ of $M$, the number $\lvert C \cap D \rvert$ is even.
3. $M = M[N_B]$ for each base $B$ of $M$.
4. $M$ has no minor isomorphic to $U_{2,4}$.
:::

::: proof
We prove 1 $\Rightarrow$ 3 $\Rightarrow$ 1, then 1 $\Rightarrow$ 2 $\Rightarrow$ 3, and last 1 $\Rightarrow$ 4 $\Rightarrow$ 3.

1 $\Rightarrow$ 3 is the remark before the theorem. 3 $\Rightarrow$ 1: $N_B$ is a matrix over $\mathbb{F}_2$.

1 $\Rightarrow$ 2. Let $M = M[A]$ over $\mathbb{F}_2$, with $A$ of rank $r$ and $r$ rows (@prop:mdm-standard-form). Let $D$ be a cocircuit. By @prop:mdm-cocircuits, $H = E \setminus D$ is a hyperplane, so the columns of $H$ span a subspace $W$ of dimension $r - 1$. Extend a basis of $W$ by one vector to a basis of $\mathbb{F}_2^r$ (@thm:basis-exists). By @prop:map-from-basis there is a linear map $f : \mathbb{F}_2^r \to \mathbb{F}_2$ that is $0$ on the basis of $W$ and $1$ on the new vector. Its kernel is $W$. For $e \in D$ we have $e \notin \operatorname{cl}(H)$, so $a_e \notin W$ and $f(a_e) = 1$. For $e \in H$, $f(a_e) = 0$. Now let $C$ be a circuit. Its columns are minimally dependent, so each has coefficient $1$ in the relation, and $\sum_{e \in C} a_e = 0$. Apply $f$: the number of $e \in C \cap D$ is $0$ in $\mathbb{F}_2$, that is, even.

2 $\Rightarrow$ 3. Let $B$ be a base, and let $n_e$ be the column of $e$ in $N_B$. First we show that each cocircuit $D$ is the symmetric difference $D'$ of the sets $C^{*}(b, B)$ for $b \in D \cap B$. Since $C^{*}(b, B) \cap B = \{b\}$, the sets $D'$ and $D$ have the same elements in $B$. For $e \notin B$, the circuit $C(e, B)$ lies in $B \cup \{e\}$ and meets $D$ in an even number of elements. So $e \in D$ exactly when $\lvert C(e, B) \cap D \cap B \rvert$ is odd. By @lem:mdm-fundamental-pair, this number counts the $b \in D \cap B$ with $e \in C^{*}(b, B)$. So $e \in D$ exactly when $e \in D'$.

Let $C$ be a circuit of $M$. Row $b$ of $\sum_{e \in C} n_e$ is $\lvert C \cap C^{*}(b, B) \rvert$ modulo 2, and this is $0$ by condition 2. So $C$ is dependent in $M[N_B]$, and so is each set that is dependent in $M$. Now let $X$ be independent in $M$. Suppose that $\sum_{e \in Y} n_e = 0$ for a nonempty $Y \subseteq X$. Extend $Y$ to a base $B'$ and take $y \in Y$. The cocircuit $D = C^{*}(y, B')$ meets $Y$ only in $y$. By the first step, the sum of the entries of $n_e$ in the rows $b \in D \cap B$ is $1$ exactly when $e \in D$. So the sum of these rows of the relation gives $\lvert D \cap Y \rvert = 1$ in $\mathbb{F}_2$ on the left and $0$ on the right. So $X$ is independent in $M[N_B]$.

1 $\Rightarrow$ 4. By part 3 of @prop:mdm-representable-dual, each minor of a binary matroid is binary. By @prop:mdm-line, $U_{2,4}$ is not binary, and neither is a matroid isomorphic to it.

4 $\Rightarrow$ 3. Suppose that 4 holds and 3 fails. Call a minor $K$ of $M$ bad if $K \neq M[N_B]$ for some base $B$ of $K$. Take a bad minor $K$ with the fewest elements, and fix such a base $B$. Put $K' = M[N_B]$, a binary matroid on the same set $E$, and let $k = \lvert B \rvert$. By part 3 of @prop:mdm-minors, each minor of $K$ is a minor of $M$.

(a) In $K'$ the column of $e \notin B$ is the sum of the columns of $C(e, B) \setminus \{e\}$. So $B$ is a base of $K'$, and $e$ has the same fundamental circuit in $K$ and in $K'$ (@prop:mtd-fundamental). Hence a set $(B \setminus \{f\}) \cup \{e\}$ is a base of $K$ exactly when it is a base of $K'$.

(b) Let $g \in B$. By @prop:mtd-fundamental, $f \in C(e, B) \setminus \{g\}$ exactly when $((B \setminus \{g\}) \cup \{e\}) \setminus \{f\}$ is a base of $K / g$. So $N_{B \setminus \{g\}}$ for $K / g$ is $N_B$ without the row and the column of $g$. By the proof of @prop:mdm-representable-dual, this matrix represents $K' / g$. By the choice of $K$, $K / g = K' / g$. The bases of $K / g$ are the sets $Z \setminus \{g\}$ for the bases $Z$ of $K$ that contain $g$. So a set that meets $B$ is a base of $K$ exactly when it is a base of $K'$.

(c) Let $e \notin B$. In the same way $K \setminus e = K' \setminus e$, so a set that misses an element of $E \setminus B$ is a base of $K$ exactly when it is a base of $K'$.

The two matroids have the same rank $k$ and are different, so some set $Y$ is a base of exactly one of them. By (b) and (c), $Y = E \setminus B$. So $\lvert Y \rvert = k$. If $k \le 1$, then (a) covers $Y$. So $k \ge 2$. No $y \in Y$ is a loop: by (a), a loop of $K$ is a loop of $K'$, and then $Y$ is a base of neither.

(d) Suppose that $k \ge 3$. Take $y \in Y$ and $b \in C(y, B) \setminus \{y\}$. By (a), $(B \setminus \{b\}) \cup \{y\}$ is a base of both. The bases of $K / y \setminus b$ are the sets $Z \setminus \{y\}$ for the bases $Z$ of $K$ with $y \in Z$ and $b \notin Z$, and the same holds for $K'$. So $B \setminus \{b\}$ is a base of both minors. For $x \in Y \setminus \{y\}$ and $f \in B \setminus \{b\}$, the set $(B \setminus \{b, f\}) \cup \{x, y\}$ meets $B$, since $k \ge 3$. By (b) and @prop:mtd-fundamental, the two minors have the same fundamental circuits with respect to $B \setminus \{b\}$, so the same matrix $N_0$. By the choice of $K$, $K / y \setminus b = M[N_0]$. The minor $K' / y \setminus b$ is binary, so it equals $M[N_0]$ by 1 $\Rightarrow$ 3. But $Y \setminus \{y\}$ is a base of exactly one of the two minors. This is a contradiction.

(e) So $k = 2$, with $B = \{b_1, b_2\}$ and $Y = \{y_1, y_2\}$. Suppose that some $C(y_i, B)$ has two elements, say $\{b, y_i\}$. Then $y_i \in \operatorname{cl}(\{b\})$ and $b \in \operatorname{cl}(\{y_i\})$ in both matroids. So $Y$ and $(Y \setminus \{y_i\}) \cup \{b\}$ have the same closure and the same rank in each. The second set meets $B$, so by (b) $Y$ is a base of $K$ exactly when it is a base of $K'$. This is false, so $C(y_1, B) = \{b_1, b_2, y_1\}$ and $C(y_2, B) = \{b_1, b_2, y_2\}$. Then $y_1$ and $y_2$ have the same column $(1, 1)$ in $N_B$, so $Y$ is not a base of $K'$. Hence $Y$ is a base of $K$. By (a), the sets $\{b_1, b_2\}$ and $\{b_i, y_j\}$ are bases of $K$. So each pair is a base, and $K \cong U_{2,4}$. This contradicts 4.
:::

Condition 2 gives a quick test for graphs.

::: example ex:mdm-graphs-binary (Cycle matroids are binary)
Let $G$ be a graph. A cycle $C$ and a bond $D$ of $G$ meet in an even number of edges. Indeed, removing $D$ splits one component of $G$ into two parts with vertex sets $S$ and $S'$, and by minimality each edge of $D$ joins $S$ to $S'$. A walk around $C$ crosses from $S$ to $S'$ and back, so it uses an even number of edges of $D$. The circuits of $M(G)$ are the cycles, and the cocircuits are the bonds (@prop:mdm-bonds). By @thm:mdm-binary, $M(G)$ is binary. The matrix of the next paragraph, read over $\mathbb{F}_2$ where $-1 = 1$, is a representation: the vertex-edge incidence matrix with a zero column for each loop.
:::

## Regular matroids and excluded minors

::: definition def:mdm-regular (Regular matroid) {lean="none: Mathlib has no representable matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
A **regular matroid** is a matroid that is representable over every field.
:::

Each cycle matroid is regular. By @prop:mtd-graphs, over every field $M(G)$ is the matroid of the vectors @eq:mtd-edge-vector. The column of an edge has $1$ in the row of its head and $-1$ in the row of its tail, and a loop has the zero column. By part 3 of @prop:mdm-representable-dual, each cographic matroid is regular too.

::: definition def:mdm-excluded-minor (Excluded minor) {lean="none: Mathlib has `Matroid.IsMinor` but no excluded minors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $\mathcal{C}$ be a class of matroids that contains each minor of each of its members and each matroid isomorphic to a member. An **excluded minor** for $\mathcal{C}$ is a matroid that is not in $\mathcal{C}$ while each of its minors other than itself is in $\mathcal{C}$.
:::

A matroid lies in $\mathcal{C}$ exactly when it has no minor isomorphic to an excluded minor for $\mathcal{C}$. Indeed, if $M \notin \mathcal{C}$, then a smallest minor of $M$ outside $\mathcal{C}$ is an excluded minor. By @thm:mdm-binary, the matroids isomorphic to $U_{2,4}$ are the excluded minors for the binary matroids. @sec:mdm-frontier states the excluded minors of some other classes.

::: check chk:mdm-binary

1. Write $N_B$ for $M(K_4)$ and the base $B = \{12, 13, 14\}$, with the edge names of @ex:mdm-k4-minors.
2. Check condition 2 of @thm:mdm-binary for $U_{2,3}$.
3. Is $U_{3,5}$ binary? Find a minor isomorphic to $U_{2,4}$, or show that none exists.
:::
