---
title: Subspaces and dimension
---

Three axioms on points and lines must now give planes, solids and all the rest. In a vector space the dimension is the number of vectors in a basis. We have no vectors, but we can still say when a set of points generates everything and when no point of it can be left out. The rules are the same as in linear algebra, with one lemma in place of all computations.

In the whole section $\mathcal{P}$ is a synthetic projective space.

::: definition def:vebl-subspace (Subspace, hyperplane) {lean="none: Mathlib has Projectivization.Subspace for the space of a vector space; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
A **subspace of a synthetic projective space** $\mathcal{P}$ is a set $U$ of points such that for any two different points $A, B$ of $U$ the whole line $AB$ is contained in $U$. A hyperplane is a subspace $H \ne \mathcal{P}$ such that no subspace lies strictly between $H$ and $\mathcal{P}$.
:::

The empty set, a point, a line and $\mathcal{P}$ are subspaces. An intersection of subspaces is a subspace. So for each set $S$ of points there is a smallest subspace that contains $S$. We write $\langle S \rangle$ for it, $\langle U, P \rangle$ for $\langle U \cup \{P\} \rangle$, and $\langle U, W \rangle$ for $\langle U \cup W \rangle$. A subspace with its lines satisfies V1, V2 and V3, so it is itself a synthetic projective space.

## Adding one point

::: lemma lem:vebl-join (Joins are unions of lines) {lean="none: this library has not stated it yet"}
Let $U$ and $W$ be nonempty subspaces of $\mathcal{P}$, and let $P$ be a point that is not in $U$.

1. $\langle U, P \rangle$ is the union of the lines $PX$ with $X \in U$.
2. If $Q \in \langle U, P \rangle$ is not in $U$, then $P \in \langle U, Q \rangle$, and $\langle U, Q \rangle = \langle U, P \rangle$.
3. Each point of $\langle U, W \rangle$ that is not in $U$ and not in $W$ is on a line $XY$ with $X \in U$ and $Y \in W$.
:::

::: proof
*Part 1.* Let $M$ be the union of the lines $PX$. Each subspace with $U$ and $P$ contains $M$. So we must show that $M$ is a subspace. Let $A \ne B$ be points of $M$, and let $G$ be on $AB$. We may assume that $G$ is not $A$ and not $B$. Let $A$ be on $PX$ and $B$ on $PY$ with $X, Y \in U$. If $A$ or $B$ is $P$, or if $X = Y$, then $AB$ is one of the lines $PX$, $PY$, so $G \in M$. If $AB$ is the line $XY$, then $G \in U$, and $U$ is contained in $M$.

There remains the case that $A, B \ne P$, $X \ne Y$ and $AB \ne XY$, as in @fig:vebl-join. The point $P$ is not on $XY$, since $XY$ is contained in $U$. So $P, X, Y$ are not on one line, and $PX \ne PY$. By @lem:vebl-triangle for the triangle $PXY$ the line $AB$ meets $XY$ in a point $Z$, and $Z \in U$. At least one of $A \ne X$ and $B \ne Y$ holds. By symmetry let $A \ne X$. Then $A$ is not on $XY$. If $Z = X$, then $AB$ contains $A$ and $X$, so it is the line $PX$, and $B$ is on $PX$ and on $PY$. Then $B = P$, which is excluded. So $A, X, Z$ are not on one line. The point $P$ is on the side $AX$, and $G$ is on the side $AZ$, and both are different from $A$. By @lem:vebl-triangle the line $PG$ meets $XZ = XY$ in a point $X'$ of $U$. So $G$ is on the line $PX'$, and $G \in M$.

*Part 2.* By part 1 the point $Q$ is on a line $PX$ with $X \in U$, and $Q \ne X$. So $P$ is on the line $QX$, which is contained in $\langle U, Q \rangle$. So each of the two subspaces contains the other.

*Part 3.* Let $M$ be the union of $U$, $W$ and the lines $XY$ with $X \in U$, $Y \in W$ and $X \ne Y$. For $S \subseteq W$ consider $\langle U \cup S \rangle$. The union of these subspaces over all finite sets $S$ is a subspace, because two points of it are in one of them. So it is $\langle U, W \rangle$. We show by induction on the number of points of $S$ that $\langle U \cup S \rangle \subseteq M$. For $S = \emptyset$ this is clear from the definition of $M$.

Let $S = S' \cup \{Y_1\}$, let $U' = \langle U \cup S' \rangle \subseteq M$, and let $G \in \langle U', Y_1 \rangle$. If $Y_1 \in U'$ or $G = Y_1$, then $G \in M$. Otherwise $G$ is on a line $Y_1 Z$ with $Z \in U'$ by part 1. If $Z \in U$ or $Z \in W$, then $G \in M$. Otherwise $Z$ is on a line $X Y$ with $X \in U$ and $Y \in W$. If $Y = Y_1$, then $G$ is on the line $X Y_1$. Let $Y \ne Y_1$, and let $m$ be the line $Y Y_1$, which is contained in $W$. The point $G$ is in $\langle m, X \rangle$. If $X \in m$, then $G \in W$. If not, then by part 1 the point $G$ is on a line $X Y'$ with $Y' \in m$. So $G \in M$.
:::

::: figure fig:vebl-join {fig=g25-vebl-join width=0.72}
A point $G$ of a line $AB$, where $A$ is on $PX$ and $B$ is on $PY$. The Veblen-Young axiom is used twice. First $AB$ meets $XY$ in $Z$. Then the line $PG$ meets $XY$ in $X'$. So $G$ is on a line from $P$ to a point of $U$.
:::

## Bases

A set $I$ of points is independent if no point $P$ of $I$ is in $\langle I \setminus \{P\} \rangle$. A basis of a subspace $U$ is an independent set $I$ with $\langle I \rangle = U$. We use one more fact, as in part 3 of the lemma: a point of $\langle S \rangle$ is already in $\langle S_0 \rangle$ for a finite subset $S_0$ of $S$.

::: theorem thm:vebl-basis (Bases of a subspace) {lean="none: this library has not stated it yet"}
Let $U$ be a subspace of $\mathcal{P}$.

1. Each independent set of points of $U$ is contained in a basis of $U$.
2. If $U$ has a basis with $n$ points, then each independent set in $U$ has at most $n$ points, and each basis of $U$ has exactly $n$.
:::

::: proof
*A point outside.* Let $I$ be independent and let $P$ be a point that is not in $\langle I \rangle$. Then $I \cup \{P\}$ is independent. Suppose that it is not. The point $P$ is not in $\langle I \rangle$, so some $Q \in I$ is in $\langle J, P \rangle$ with $J = I \setminus \{Q\}$. Since $I$ is independent, $Q$ is not in $\langle J \rangle$. If $J$ is empty, then $Q = P$, which is false. Otherwise part 2 of @lem:vebl-join gives $P \in \langle J, Q \rangle = \langle I \rangle$. This is a contradiction.

*Part 1.* Let $I$ be an independent set in $U$. Consider the independent sets of points of $U$ that contain $I$, ordered by inclusion. The union of a chain of them is independent. Otherwise a point $P$ of the union is in the subspace of finitely many other points of it, and all these points are in one member of the chain. By Zorn's lemma (@thm:fld-zorn) there is a maximal set $B$. If $\langle B \rangle \ne U$, then we can add a point of $U$ that is not in $\langle B \rangle$, against the maximality. So $B$ is a basis.

*Part 2.* Let $B$ be a basis with $n$ points, and let $P_1, \dots, P_k$ be different points of an independent set in $U$. We show for $j = 0, 1, \dots, k$ that $j \le n$ and that $P_1, \dots, P_j$ together with some $n - j$ points of $B$ generate $U$. This is true for $j = 0$. Let it be true for $j < k$, with the points $B_1, \dots, B_{n - j}$ of $B$. The point $P_{j + 1}$ is not in $\langle P_1, \dots, P_j \rangle$, but it is in $U$. So $n - j \ge 1$, and there is a first index $i$ with $P_{j + 1} \in \langle P_1, \dots, P_j, B_1, \dots, B_i \rangle$. Since $i$ is the first one, $P_{j + 1}$ is not in $\langle P_1, \dots, P_j, B_1, \dots, B_{i - 1} \rangle$, and so $B_i$ is not in it either. By part 2 of @lem:vebl-join the point $B_i$ is in $\langle P_1, \dots, P_j, B_1, \dots, B_{i - 1}, P_{j + 1} \rangle$. So we can leave out $B_i$ when we add $P_{j + 1}$. This is the statement for $j + 1$.

So $k \le n$. Let $B'$ be another basis. It has at most $n$ points, and with the roles exchanged $B$ has at most as many points as $B'$. So $B'$ has $n$ points.
:::

In the step with the index $i$ the set before $B_i$ can be empty. This happens for $j = 0$ and $i = 1$. Then $P_1 = B_1$, and the claim holds as well.

So we can define the dimension. It is one less than the number of points in a basis. We write $\dim U = n - 1$ if $U$ has a basis with $n$ points, and $\dim U = \infty$ if it has no finite basis. The empty set has the dimension $-1$, a point has $0$, and a line has $1$. A subspace of dimension $2$ is called a plane of $\mathcal{P}$. By the theorem, a subspace $U \subseteq W$ of finite dimension has $\dim U \le \dim W$, and equality holds only for $U = W$. If $P$ is not in $U$, then $\dim \langle U, P \rangle = \dim U + 1$.

::: proposition prop:vebl-linear-dimension (Subspaces of the space of a vector space) {lean="none: Mathlib has the bijection as Projectivization.Subspace and submodules; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
Let $V$ be a right vector space over a division ring. If $V'$ is a linear subspace of $V$, then its points form a subspace of $\mathbf{P}(V)$, and each subspace of $\mathbf{P}(V)$ comes from exactly one $V'$. If $\dim V' = n$ is finite, then the subspace has the dimension $n - 1$.
:::

::: proof
The line through two points of $V'$ is contained in $V'$. So the points of $V'$ form a subspace. Conversely, let $U$ be a subspace of $\mathbf{P}(V)$, and let $V'$ be the set of the vectors $v$ with $v = 0$ or $[v] \in U$. It contains all multiples of its elements. If $[u]$ and $[v]$ are different points of $U$, then $[u + v]$ is on their line, so $u + v \in V'$. If they are equal, then $u + v$ is a multiple of $u$. So $V'$ is a linear subspace. This gives a bijection between the subspaces of $\mathbf{P}(V)$ and the linear subspaces of $V$, and it keeps inclusion. So the smallest subspace that contains some points $[v_i]$ belongs to the smallest linear subspace that contains the vectors $v_i$. In other words, the points $[v_i]$ generate $U$ if and only if the vectors $v_i$ span $V'$. So bases correspond to bases, with the same number of elements.
:::

So the letter $n$ in $\mathbf{P}^n(D)$ is the dimension in the sense of this section.

## Joins and meets

::: theorem thm:vebl-dimension-formula (Dimensions of a join and a meet) {lean="none: this library has not stated it yet"}
Let $U$ and $W$ be subspaces of $\mathcal{P}$ of finite dimension. Then
$$ \dim U + \dim W = \dim \langle U, W \rangle + \dim (U \cap W) . $$ {#eq:vebl-dimension}
:::

::: proof
If one of them is empty, both sides are the same. Let $U$ and $W$ be nonempty. Take a basis $C$ of $U \cap W$. By @thm:vebl-basis there are finite sets $A$ and $B$ such that $C \cup A$ is a basis of $U$ and $C \cup B$ is a basis of $W$, where $A$ and $B$ have no point in $C$. The set $C \cup A \cup B$ generates $\langle U, W \rangle$. We show that it is independent and that $A$ and $B$ have no common point. Then the left side of @eq:vebl-dimension is $(|C| + |A| - 1) + (|C| + |B| - 1)$, and the right side is $(|C| + |A| + |B| - 1) + (|C| - 1)$. These are equal.

Let $B = \{B_1, \dots, B_r\}$, and add these points to $C \cup A$ one after another. By the first step in the proof of @thm:vebl-basis it is enough to show that $B_j$ is not in $\langle U, W' \rangle$, where $W' = \langle C, B_1, \dots, B_{j - 1} \rangle$. Suppose that it is. The set $C \cup B$ is independent, so $B_j$ is not in $W'$. Also $B_j$ is not in $U$, since otherwise it is in $U \cap W = \langle C \rangle \subseteq W'$. If $W'$ is empty, then $\langle U, W' \rangle = U$, and we have a contradiction. Otherwise part 3 of @lem:vebl-join gives $X \in U$ and $Y \in W'$ such that $B_j$ is on $XY$. The points $B_j$ and $Y$ are different points of $W$, so the line $B_j Y$ is in $W$, and $X \in W$. So $X \in U \cap W = \langle C \rangle \subseteq W'$. Then the line $XY$ is contained in $W'$, and so is $B_j$. This is a contradiction.
:::

::: example ex:vebl-two-planes (Two planes with one common point)
In a space of dimension $3$ two different planes meet in a line, since $2 + 2 = 3 + 1$. In dimension $4$ they can meet in one point only, since $2 + 2 = 4 + 0$. Take in $\mathbf{P}^4(\mathbb{F}_2)$ the planes on the points $e_1, e_2, e_3$ and $e_3, e_4, e_5$. A vector in both has only its third digit different from $0$. So the common point is $e_3$. The program goes through all pairs of subspaces of $\mathbf{P}^4(\mathbb{F}_2)$. This space has $31$ points, $155$ lines, $155$ planes and $31$ subspaces of dimension $3$, and @eq:vebl-dimension holds for each pair.
:::

Two consequences are used all the time. Two different lines in a plane meet, since $1 + 1 = 2 + 0$. So by @prop:vebl-plane each plane of $\mathcal{P}$ is a projective plane in the sense of Chapter 1. And three points that are not on one line are in exactly one plane.

::: proposition prop:vebl-hyperplane (Hyperplanes) {lean="none: this library has not stated it yet"}
Let $H$ be a hyperplane of $\mathcal{P}$.

1. Each line has a point in $H$. If it is not contained in $H$, it has exactly one.
2. If $E$ is a plane that is not contained in $H$, then $E \cap H$ is a line.
3. If $\mathcal{P}$ has finite dimension $d$, then the hyperplanes are the subspaces of dimension $d - 1$.
:::

::: proof
*Part 1.* Let $m$ be a line that is not contained in $H$, and let $P$ be a point of $m$ that is not in $H$. Then $\langle H, P \rangle = \mathcal{P}$. The hyperplane $H$ is not empty, since $\mathcal{P}$ has two points and $\{P\}$ is a subspace strictly between $\emptyset$ and $\mathcal{P}$. Let $Q \ne P$ be another point of $m$. By @lem:vebl-join it is on a line $PX$ with $X \in H$. This line is $m$. With two points in $H$ the line would be in $H$.

*Part 2.* The set $E \cap H$ is a subspace of $E$ and not all of $E$. So its dimension is at most $1$. If it is a point or empty, then some line of the plane $E$ does not meet it, against part 1. So it is a line.

*Part 3.* Let $U \ne \mathcal{P}$ be a subspace, and let $P$ be a point that is not in $U$. Then $\dim \langle U, P \rangle = \dim U + 1$. If $\dim U = d - 1$, then $\langle U, P \rangle = \mathcal{P}$ for each such $P$, so $U$ is a hyperplane. If $U$ is a hyperplane, then $\langle U, P \rangle = \mathcal{P}$, so $\dim U = d - 1$.
:::

::: check chk:vebl-dimension
1. Can two planes of $\mathbf{P}^5(\mathbb{R})$ have no common point? Give an example or a reason.
2. Let $U$ be a line and $W$ a plane in a space of dimension $4$. Which dimensions can $U \cap W$ and $\langle U, W \rangle$ have?
3. In part 1 of @lem:vebl-join, where is it used that $P$ is not in $U$?
:::
