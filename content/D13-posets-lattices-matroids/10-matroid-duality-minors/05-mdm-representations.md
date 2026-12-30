---
title: Matroids from vectors
---

Chapter 8 built a matroid $M[A]$ from the columns of a matrix $A$ (@prop:mtd-vectors). This section brings $A$ to a standard form. Then it shows that duals and minors of such matroids come from vectors too, and it finds the first matroids that do not come from vectors over a given field.

::: definition def:mdm-representable (Representable matroid) {lean="none: Mathlib has no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $\mathbb{K}$ be a field and let $E$ be a finite set. A matrix over $\mathbb{K}$ with columns indexed by $E$ has one column $a_e$ for each $e \in E$. Two columns may be equal, and a column may be zero. A matroid $M$ on $E$ is a **representable matroid** over $\mathbb{K}$ if $M = M[A]$ for such a matrix $A$. The matrix $A$ is then a *representation* of $M$.
:::

So the columns form a family, and a set $X \subseteq E$ is independent when the columns $a_e$ for $e \in X$ are linearly independent as a family. In particular a zero column is a loop, and two equal nonzero columns are parallel. A matroid isomorphic to a representable matroid is representable, after we rename the columns. The facts of A1 that we use here hold over each field, with the same proofs.

Three changes of $A$ keep $M[A]$. First, $M[PA] = M[A]$ for each invertible matrix $P$, since $\sum_e x_e a_e = 0$ exactly when $\sum_e x_e P a_e = 0$. By @prop:row-operation-product this covers each row operation. Second, we may multiply a column by a nonzero number. Third, we may delete a zero row. A matrix with no rows is allowed: its columns are the zero vector of $\mathbb{K}^0$, so it represents $U_{0,n}$.

## The standard form

::: proposition prop:mdm-standard-form (Standard form) {lean="none: Mathlib has no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M = M[A]$ have rank $r$, and let $B$ be a base of $M$. Then $M = M[A']$ for a matrix $A'$ with $r$ rows in which the columns of $B$ are the $r$ unit vectors. List the columns of $B$ first. Then $A' = (I_r \mid D)$. For $e \notin B$, the column of $e$ in $D$ has a nonzero entry in the row of $b \in B$ exactly when $b \in C(e, B)$.
:::

::: proof
Let $A$ have $m$ rows. The columns of $B$ are linearly independent. By @thm:basis-exists we extend them to a basis of $\mathbb{K}^m$, and we let $Q$ be the invertible matrix with this basis as its columns, the columns of $B$ first (@thm:invertible-matrix). Then $Q^{-1}$ sends the column of the $i$th element of $B$ to the $i$th unit vector. Each column $a_e$ is a combination of the columns of $B$, since $B$ is a base and $r(B \cup \{e\}) = r(B)$. So $Q^{-1} a_e$ has zeros in the rows $r + 1, \dots, m$. Delete these rows of $Q^{-1} A$. By the three changes above, the result $A'$ has $M[A'] = M$. For $e \notin B$ let $d_e$ be its column in $D$. Then $a'_e - \sum_{b \in B} d_{b,e} a'_b = 0$ is a linear relation. The columns of $B$ are independent, so each relation among the columns of $B \cup \{e\}$ is a multiple of this one. So the elements with nonzero coefficients form a circuit. By @prop:mtd-fundamental this circuit is $C(e, B)$.
:::

If $r = 0$, then $A'$ has no rows. If $r = \lvert E \rvert$, then $A' = I_r$ and $D$ has no columns.

## Duals and minors

::: proposition prop:mdm-representable-dual (Duals and minors of representable matroids) {lean="none: Mathlib has no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $\mathbb{K}$ be a field, and let $A$ be a matrix over $\mathbb{K}$ with $r$ rows, columns indexed by $E$, and rank $r$.

1. Let $A^{*}$ be a matrix with columns indexed by $E$ whose rows form a basis of the null space of $A$. Then $M[A^{*}] = M[A]^{*}$.
2. If $A = (I_r \mid D)$, with the columns of a base $B$ first, then $A^{*} = (-D^{\mathsf{T}} \mid I_{\lvert E \rvert - r})$ has this property, with the same labels of columns.
3. Each minor of $M[A]$ is representable over $\mathbb{K}$. So the duals and the minors of matroids representable over $\mathbb{K}$ are representable over $\mathbb{K}$.
:::

::: proof
Part 1. Let $n = \lvert E \rvert$, and let $A^{*}$ have $s$ rows. Each row of $A$ is orthogonal to each row of $A^{*}$, in the sense that $\sum_e a_{ie} a^{*}_{je} = 0$. So the row space of $A$ lies in the null space of $A^{*}$. The null space of $A$ has dimension $n - r$ by @thm:rank-nullity, so $s = n - r$, and the rows of $A^{*}$ are independent. By @thm:rank-nullity again, the null space of $A^{*}$ has dimension $n - s = r$. This is the dimension of the row space of $A$, so the two spaces are equal.

Let $T \subseteq E$ and $S = E \setminus T$. The columns of $A^{*}$ in $T$ are dependent exactly when $A^{*} y = 0$ for a nonzero $y \in \mathbb{K}^E$ with $y_e = 0$ for $e \in S$. By the first step, $y^{\mathsf{T}} = z^{\mathsf{T}} A$ for a vector $z \in \mathbb{K}^r$, and $y \neq 0$ exactly when $z \neq 0$, since the rows of $A$ are independent. So $T$ is dependent in $M[A^{*}]$ exactly when $z^{\mathsf{T}} A_S = 0$ for some $z \neq 0$, where $A_S$ has the columns of $S$. This holds exactly when $A_S$ has rank less than $r$, that is, when $S$ contains no base of $M[A]$. By part 2 of @thm:mdm-dual, this holds exactly when $T$ is dependent in $M[A]^{*}$.

Part 2. The rows of $A^{*}$ are independent, because of the block $I_{n-r}$. The product $A (A^{*})^{\mathsf{T}} = -D + D = 0$, so they lie in the null space of $A$. It has dimension $n - r$ by @thm:rank-nullity, so they form a basis of it.

Part 3. Deleting $T$ deletes the columns of $T$. For the contraction, let $W$ be the span of the columns of $T$ in $V = \mathbb{K}^r$. Extend a basis of $W$ to a basis of $V$. By @prop:map-from-basis there is a linear map $\pi : V \to \mathbb{K}^{k}$, with $k = r - \dim W$, that sends the basis of $W$ to $0$ and the other basis vectors to the unit vectors. Its kernel is $W$. For $X \subseteq E \setminus T$ let $U_X$ be the span of the columns of $X \cup T$. The kernel of $\pi$ on $U_X$ is $W$, so by @thm:rank-nullity-maps
$$ r(X \cup T) - r(T) = \dim U_X - \dim W = \dim \pi(U_X) . $$
The space $\pi(U_X)$ is the span of the vectors $\pi(a_e)$ for $e \in X$. So the columns $\pi(a_e)$, $e \in E \setminus T$, represent $M[A] / T$. Minors are then representable by part 3 of @prop:mdm-minors. For duals, first bring $A$ to the standard form, which has rank $r$.
:::

For $r = 0$ the matrix $A$ has no rows, its null space is $\mathbb{K}^E$, and $A^{*} = I_n$: the dual of $U_{0,n}$ is $U_{n,n}$. For $r = n$, the null space is $0$, and $A^{*}$ has no rows. @fig:mdm-standard shows the shapes of $A$ and $A^{*}$ in part 2.

::: example ex:mdm-f3-dual (A matrix over $\mathbb{F}_3$ and its dual)
Over $\mathbb{F}_3$, take the columns $1, \dots, 5$ and the matrices
$$ A = \begin{pmatrix} 1 & 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 1 & 2 \\ 0 & 0 & 1 & 0 & 1 \end{pmatrix} , \qquad A^{*} = \begin{pmatrix} 2 & 2 & 0 & 1 & 0 \\ 2 & 1 & 2 & 0 & 1 \end{pmatrix} . $$ {#eq:mdm-f3}
Here $D$ has the columns $(1, 1, 0)$ and $(1, 2, 1)$, and $-D^{\mathsf{T}}$ has the rows $(-1, -1, 0) = (2, 2, 0)$ and $(-1, -2, -1) = (2, 1, 2)$. The set $\{1, 2, 4\}$ is dependent in $M[A]$, since column 4 is the sum of columns 1 and 2. It is the only dependent set of three columns, so $M[A]$ has $\binom{5}{3} - 1 = 9$ bases. The complement $\{3, 5\}$ is the only pair of parallel columns of $A^{*}$, as part 2 of @thm:mdm-dual predicts.
:::

::: figure fig:mdm-standard {fig=d13-mdm-standard width=0.7}
The shapes of the two matrices. Left: $A = (I_r \mid D)$ with $r$ rows; the columns of the base $B$ come first. Right: $A^{*} = (-D^{\mathsf{T}} \mid I_{n-r})$ with $n - r$ rows and the same order of columns. The columns of $E \setminus B$ carry the unit vectors of $A^{*}$, so $E \setminus B$ is a base of the dual.
:::

## Lines over a finite field

Which matroids are not representable over a given field? The uniform matroids of rank 2 give the first answer.

::: proposition prop:mdm-line (Uniform matroids of rank 2) {lean="none: Mathlib has no uniform matroids and no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $\mathbb{K}$ be a finite field with $q$ elements, and let $k \ge 2$. Then $U_{2,k}$ is representable over $\mathbb{K}$ exactly when $k \le q + 1$.
:::

::: proof
Suppose that $U_{2,k} = M[A]$. By @prop:mdm-standard-form we may take $A$ with two rows. No column is zero, since $U_{2,k}$ has no loop, and no two columns are parallel, since each pair is independent. So the $k$ columns span $k$ different lines through $0$ in $\mathbb{K}^2$. Each nonzero vector lies on exactly one such line, and each line holds $q - 1$ nonzero vectors. There are $q^2 - 1$ nonzero vectors, so there are $(q^2 - 1)/(q - 1) = q + 1$ lines. Hence $k \le q + 1$.

Conversely, the $q + 1$ vectors $(0, 1)$ and $(1, x)$ for $x \in \mathbb{K}$ lie on different lines, so each two of them are independent. Any $k \le q + 1$ of them form a matrix that represents $U_{2,k}$.
:::

For $q = 2$ the bound is $3$, so $U_{2,4}$ is not representable over $\mathbb{F}_2$. For $q = 3$ the bound is $4$, so $U_{2,5}$ is not representable over $\mathbb{F}_3$. By part 3 of @prop:mdm-representable-dual, a matroid with a minor isomorphic to $U_{2,4}$ is not representable over $\mathbb{F}_2$. @sec:mdm-binary shows that this is the only obstacle over $\mathbb{F}_2$.

::: check chk:mdm-representations

1. Which matroid does the matrix $(1 \;\; 2 \;\; 0)$ over $\mathbb{F}_3$ represent? Write its standard form for the base $\{1\}$.
2. Use part 2 of @prop:mdm-representable-dual to write a representation of the dual of the matroid in item 1. Which element is a coloop of the dual?
3. How many elements can a matroid have that is isomorphic to $U_{2,k}$ and representable over $\mathbb{F}_5$?
:::
