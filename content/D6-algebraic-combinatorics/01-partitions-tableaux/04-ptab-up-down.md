---
title: Up and down
---

In Young's lattice one can go up by a cell or down by a cell. The two moves almost commute, and this section draws three counts from their difference. The method is due to Stanley [@stanley1988].

## Two operators

Let $\mathbb{Z}\mathbb{Y}$ be the free abelian group on the set of all partitions. Its elements are the finite formal sums $\sum_\lambda a_\lambda \lambda$ with integers $a_\lambda$. The partition $\emptyset$ is a basis element and not the number $0$. Define two linear maps on $\mathbb{Z}\mathbb{Y}$ by

$$
U\lambda = \sum_{\nu \text{ covers } \lambda} \nu , \qquad D\lambda = \sum_{\lambda \text{ covers } \mu} \mu .
$$ {#eq:ptab-up-down}

So $U\lambda$ adds a cell in all possible ways, and $D\lambda$ removes a cell in all possible ways. We have $U\emptyset = (1)$ and $D\emptyset = 0$. The maps count chains. The element $U^n\emptyset$ is a sum over the chains with $n$ steps from $\emptyset$. For $\lambda \vdash n$, the element $D^n\lambda$ is a sum over the chains from $\lambda$ down to $\emptyset$. Hence

$$
U^n \emptyset = \sum_{\lambda \vdash n} f^\lambda \lambda , \qquad D^n \lambda = f^\lambda \emptyset \quad (\lambda \vdash n) .
$$ {#eq:ptab-powers}

::: example ex:ptab-du-example (The two orders on one shape) {lean="none: a worked example"}
Take $\lambda = (2, 1)$. Then

$$ \begin{aligned} DU(2, 1) &= D\big((3, 1) + (2, 2) + (2, 1, 1)\big) \\ &= \big((3) + (2, 1)\big) + (2, 1) + \big((2, 1) + (1^3)\big) , \\ UD(2, 1) &= U\big((2) + (1^2)\big) = \big((3) + (2, 1)\big) + \big((2, 1) + (1^3)\big) . \end{aligned} $$

The first sum contains $(2, 1)$ three times and the second twice. The partitions $(3)$ and $(1^3)$ occur once in each. The difference is $(2, 1)$ itself.
:::

::: proposition prop:ptab-commutation (Up and down) {lean="none: Mathlib has no operators on formal sums of Young diagrams"}
On $\mathbb{Z}\mathbb{Y}$ we have $DU - UD = 1$, where $1$ is the identity map.
:::

::: proof
Let $\lambda$ and $\kappa$ be partitions of the same size $n$. The coefficient of $\kappa$ in $DU\lambda$ is the number of partitions that cover both $\lambda$ and $\kappa$. The coefficient of $\kappa$ in $UD\lambda$ is the number of partitions that both cover.

First let $\kappa \neq \lambda$. A partition of size $n + 1$ that contains both must be $\lambda \cup \kappa$. So the first number is 1 if $\lvert \lambda \cup \kappa \rvert = n + 1$, and 0 otherwise. In the same way the second number is 1 if $\lvert \lambda \cap \kappa \rvert = n - 1$, and 0 otherwise. Since $\lvert \lambda \cup \kappa \rvert + \lvert \lambda \cap \kappa \rvert = 2n$, the two conditions are the same.

Now let $\kappa = \lambda$. We must show that $\lambda$ has one addable cell more than it has corners. Let $k$ be the number of different values among the nonzero parts of $\lambda$. The corners are the ends of the last rows of each value, so there are $k$ of them. An addable cell lies at the end of the first row of each value, which gives $k$ cells, or in the first empty row, which gives one more.
:::

The relation is the one of the derivative $\partial$ and the multiplication by $x$ on polynomials: $\partial x - x \partial = 1$. The dictionary works for powers as well.

::: corollary cor:ptab-sum-squares (The sum of the squares) {lean="none: Mathlib has no count of standard tableaux"}
For all $n \geq 1$ we have $DU^n = U^n D + n U^{n-1}$. For all $n \geq 0$

$$ \sum_{\lambda \vdash n} (f^\lambda)^2 = n! . $$
:::

::: proof
The first formula holds for $n = 1$ by @prop:ptab-commutation. If it holds for $n$, then

$$ DU^{n+1} = (U^n D + n U^{n-1}) U = U^n (UD + 1) + n U^n = U^{n+1} D + (n + 1) U^n . $$

Since $D\emptyset = 0$, it gives $DU^n\emptyset = n U^{n-1}\emptyset$. We apply $D$ again and again and get $D^n U^n \emptyset = n!\, \emptyset$. On the other hand, by @eq:ptab-powers

$$ D^n U^n \emptyset = \sum_{\lambda \vdash n} f^\lambda D^n \lambda = \sum_{\lambda \vdash n} (f^\lambda)^2\, \emptyset . $$

Compare the coefficients of $\emptyset$.
:::

A8 has the same sum as the sum of the squares of the degrees of the irreducible characters of $S_n$ (@prop:ytab-sum-squares). Here it comes from the shape of the lattice only. Both sides count something: $n!$ counts permutations, and the left side counts pairs of standard tableaux of one shape. So there must be bijections between the two sets. Chapter 6 constructs the best known one.

## Walks that come back

A walk of length $m$ from $\emptyset$ to $\emptyset$ is a sequence of $m + 1$ partitions that starts and ends with $\emptyset$, in which each two neighbors differ by one cell. The steps may go up and down in any order.

::: proposition prop:ptab-closed-walks (Closed walks) {lean="none: Mathlib has no graph on Young diagrams"}
For $n \geq 0$ the number of walks of length $2n$ from $\emptyset$ to $\emptyset$ in Young's lattice is $1 \cdot 3 \cdot 5 \cdots (2n - 1)$. There are no such walks of odd length.
:::

::: proof
The number $w_m$ of walks of length $m$ is the coefficient of $\emptyset$ in $(U + D)^m \emptyset$. The map $D$ commutes with itself, so $D(U + D) - (U + D)D = DU - UD = 1$. As in the proof of @cor:ptab-sum-squares, induction gives

$$ D(U + D)^m = (U + D)^m D + m (U + D)^{m-1} \qquad (m \geq 1) . $$

A partition $\nu$ contributes to the coefficient of $\emptyset$ in $U\nu$ nothing. So the coefficient of $\emptyset$ in $(U + D)^{m+1}\emptyset$ is the one in $D(U + D)^m \emptyset$. By the formula and $D\emptyset = 0$ this is $m\, w_{m-1}$. Hence $w_{m+1} = m\, w_{m-1}$ for $m \geq 1$, with $w_0 = 1$ and $w_1 = 0$. This gives $w_{2n} = (2n - 1)(2n - 3) \cdots 3 \cdot 1$ and $w_{2n+1} = 0$.
:::

For $n = 2$ the three walks of length 4 go up to $(1)$ and come back twice, or go through $(2)$, or go through $(1^2)$. The number $1 \cdot 3 \cdots (2n - 1)$ also counts the ways to split $2n$ people into $n$ pairs.

## Involutions

The third count uses the sum of all partitions. This sum is infinite, so we enlarge the group. Let $\widehat{\mathbb{Z}\mathbb{Y}}$ be the group of all formal sums $\sum_\lambda a_\lambda \lambda$ with integers $a_\lambda$, finite or not. The formulas @eq:ptab-up-down define $U$ and $D$ on it, because each coefficient of the result is a finite sum. Indeed, a partition covers only finitely many partitions, and only finitely many partitions cover it. The relation $DU - UD = 1$ still holds, since it can be checked at one coefficient at a time.

::: theorem thm:ptab-involutions (Tableaux and involutions) {lean="none: Mathlib has no count of standard tableaux"}
For $n \geq 0$ let $t_n$ be the number of $w \in S_n$ with $w^2 = 1$. Then

$$ \sum_{\lambda \vdash n} f^\lambda = t_n . $$

Both sides satisfy $t_{n+1} = t_n + n\, t_{n-1}$ for $n \geq 1$, with $t_0 = t_1 = 1$.
:::

::: proof
For the permutations, look at the number $n + 1$. If $w$ fixes it, the rest of $w$ is one of $t_n$ permutations. If not, $w$ exchanges $n + 1$ with one of $n$ numbers, and the rest is one of $t_{n-1}$ permutations. This gives the recursion, and $t_0 = t_1 = 1$.

For the tableaux, let $P = \sum_\lambda \lambda$ be the sum of all partitions, and let $s_n = \sum_{\lambda \vdash n} f^\lambda$. By @eq:ptab-powers, $s_n$ is the coefficient of $\emptyset$ in $D^n P$, since the partitions of other sizes do not contribute to it. The coefficient of $\lambda$ in $DP$ is the number of addable cells of $\lambda$. Its coefficient in $UP$ is the number of corners of $\lambda$. By the proof of @prop:ptab-commutation the first number is larger by one, also for $\lambda = \emptyset$, where the numbers are 1 and 0. So

$$
DP = UP + P .
$$ {#eq:ptab-all}

The formula $D^n U = U D^n + n D^{n-1}$ for $n \geq 1$ follows from $DU = UD + 1$ by induction, as before. With @eq:ptab-all it gives

$$ D^{n+1} P = D^n U P + D^n P = U D^n P + n D^{n-1} P + D^n P . $$

The coefficient of $\emptyset$ in $U D^n P$ is 0. So $s_{n+1} = n\, s_{n-1} + s_n$ for $n \geq 1$. Also $s_0 = s_1 = 1$, so $s_n = t_n$ for all $n$.
:::

The first values are $1, 1, 2, 4, 10, 26, 76, 232$ for $n = 0, \dots, 7$. For $n = 3$ the shapes $(3)$, $(2, 1)$ and $(1^3)$ give $1 + 2 + 1 = 4$, and the involutions of $S_3$ are the identity and three transpositions. In A8 the same equality came from characters. All irreducible representations of $S_n$ can be written with rational matrices, so the sum of the degrees counts the square roots of 1.

::: check chk:ptab-up-down
1. Compute $DU(1^2)$ and $UD(1^2)$, and check their difference.
2. Where does the proof of @prop:ptab-closed-walks use that the walk starts at $\emptyset$?
3. Compute $t_8$ from the values above.
:::
