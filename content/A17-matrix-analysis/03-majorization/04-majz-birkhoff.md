---
title: Hall's theorem and Birkhoff's theorem
---

In @sec:majz-opening a doubly stochastic matrix was an average of permutation matrices. This section shows that each doubly stochastic matrix has this form.

## Distinct representatives

Let $A_1, \dots, A_n$ be finite sets. A choice of distinct representatives is a list of elements $r_1 \in A_1, \dots, r_n \in A_n$ that are pairwise distinct. For $S \subseteq \{1, \dots, n\}$ put $N(S) = \bigcup_{i \in S} A_i$. If distinct representatives exist, then $|N(S)| \ge |S|$ for each $S$, since the $r_i$ with $i \in S$ are distinct elements of $N(S)$. P. Hall proved the converse.

Draw the indices as dots in one row and the elements as dots in a second row, and join $i$ to each element of $A_i$, as in @fig:majz-hall. Such a picture, with lines only between the two rows, is a bipartite graph. A set of lines no two of which share a dot is a matching. Distinct representatives are a matching that uses each index.

::: figure fig:majz-hall {fig=a17-majz-hall width=0.95}
The sets $A_1 = \{a, b\}$, $A_2 = \{a\}$, $A_3 = \{b, c, d\}$ and $A_4 = \{c\}$ as lines from the indices (top) to the elements (bottom). The thick lines are the distinct representatives $(b, a, d, c)$. The set $S = \{1, 2\}$ has $|N(S)| = |S|$, so $A_1$ and $A_2$ use up $a$ and $b$.
:::

::: theorem thm:majz-hall (Hall's theorem) {lean="none: Mathlib has Hall's theorem in Combinatorics/Hall, and this chapter writes its own proof"}
Let $A_1, \dots, A_n$ be finite sets. They have distinct representatives if and only if $|N(S)| \ge |S|$ for each $S \subseteq \{1, \dots, n\}$.
:::

::: proof
We have shown the direction "only if". For the other direction we use induction on $n$. For $n = 1$ the condition gives $|A_1| \ge 1$, and any element of $A_1$ is a representative. Let $n \ge 2$, and assume the theorem for fewer than $n$ sets. We call $S$ tight when $S$ is nonempty, $S \ne \{1, \dots, n\}$ and $|N(S)| = |S|$.

Case 1: no set $S$ is tight. Then $|N(S)| \ge |S| + 1$ for each nonempty $S \ne \{1, \dots, n\}$. Choose any $r_n \in A_n$, and put $A_i' = A_i \setminus \{r_n\}$ for $i < n$. For nonempty $S \subseteq \{1, \dots, n - 1\}$, the union of the sets $A_i'$ with $i \in S$ is $N(S)$ with at most one element removed, so it has at least $|S|$ elements. By induction the sets $A_1', \dots, A_{n - 1}'$ have distinct representatives, and none of them is $r_n$.

Case 2: some $S_0$ is tight. By induction the sets $A_i$ with $i \in S_0$ have distinct representatives. These are $|S_0|$ distinct elements of $N(S_0)$, so they use all of $N(S_0)$. Let $T$ be the complement of $S_0$, and put $A_i'' = A_i \setminus N(S_0)$ for $i \in T$. For $S \subseteq T$ the union of the sets $A_i''$ with $i \in S$ is $N(S \cup S_0) \setminus N(S_0)$, which has at least
$$ |N(S \cup S_0)| - |N(S_0)| \ge |S| + |S_0| - |S_0| = |S| $$
elements. By induction the sets $A_i''$ with $i \in T$ have distinct representatives. They lie outside $N(S_0)$, so together with the first choice they are distinct representatives of all $n$ sets.
:::

## Birkhoff's theorem

A convex combination of points $P_1, \dots, P_m$ is a sum $\theta_1P_1 + \dots + \theta_mP_m$ with all $\theta_k \ge 0$ and $\theta_1 + \dots + \theta_m = 1$. A point $D$ of a set $K$ is an extreme point of $K$ when $D = tE + (1 - t)F$ with $E, F \in K$ and $0 < t < 1$ forces $E = F = D$.

::: theorem thm:majz-birkhoff (Birkhoff's theorem) {lean="none: Mathlib has this theorem as doublyStochastic_eq_convexHull_permMatrix and extremePoints_doublyStochastic, and the chapter proves it with its own Hall theorem"}
Let $M$ be a real $n \times n$ matrix with entries $\ge 0$ whose rows and columns all have the same sum $s > 0$.

1. There is a permutation $\sigma$ of $\{1, \dots, n\}$ with $m_{i\sigma(i)} > 0$ for all $i$.
2. $M = \theta_1P_1 + \dots + \theta_mP_m$ for permutation matrices $P_k$ and numbers $\theta_k > 0$ with $\theta_1 + \dots + \theta_m = s$, and $m \le n^2 - n + 1$.

In particular, the doubly stochastic $n \times n$ matrices are exactly the convex combinations of permutation matrices. The extreme points of the set of doubly stochastic matrices are exactly the permutation matrices.
:::

::: proof
Part 1. Put $A_i = \{j : m_{ij} > 0\}$. For a set $S$ of rows, every positive entry of a row in $S$ lies in a column of $N(S)$. So
$$ s|S| = \sum_{i \in S} \sum_{j \in N(S)} m_{ij} \le \sum_{j \in N(S)} \sum_{i = 1}^n m_{ij} = s|N(S)| . $$
So $|N(S)| \ge |S|$, and @thm:majz-hall gives distinct representatives $\sigma(i) \in A_i$.

Part 2, by induction on the number $z$ of positive entries of $M$. Each row has a positive entry, so $z \ge n$. Take $\sigma$ from part 1, let $P$ be the permutation matrix with the entries $1$ at the places $(i, \sigma(i))$, and put $\theta = \min_i m_{i\sigma(i)} > 0$. Then $M' = M - \theta P$ has entries $\ge 0$, all its row and column sums are $s - \theta$, and it has at most $z - 1$ positive entries, since the entry where the minimum is reached becomes $0$. If $s = \theta$, then $M' = 0$ and $M = \theta P$. Otherwise $M'$ has fewer positive entries than $M$, and the induction gives $M'$ as a sum $\sum_k \theta_k P_k$ with $\sum_k \theta_k = s - \theta$. Add $\theta P$. Each step removes a positive entry, and a matrix that is not $0$ keeps at least $n$ of them, so $m \le z - n + 1 \le n^2 - n + 1$.

A convex combination of doubly stochastic matrices is doubly stochastic, and part 2 with $s = 1$ gives the converse.

Each permutation matrix $P$ is an extreme point. Let $P = tE + (1 - t)F$ with $E$ and $F$ doubly stochastic and $0 < t < 1$. Where $P$ has the entry $0$, both $E$ and $F$ have the entry $0$, since their entries are $\ge 0$. So each row of $E$ has at most one nonzero entry, at the place of the $1$ of $P$, and the row sum makes it $1$. So $E = P$, and then $F = P$.

There is no other extreme point. Let $D$ be doubly stochastic but not a permutation matrix, and write $D = \sum_k \theta_kP_k$ with all $\theta_k > 0$ and distinct $P_k$. Then $m \ge 2$, so $0 < \theta_1 < 1$. Put $F = \sum_{k \ge 2} \theta_kP_k/(1 - \theta_1)$, a doubly stochastic matrix. Then $D = \theta_1P_1 + (1 - \theta_1)F$. If $F = P_1$, then $D = P_1$, which is false. So $D$ is not an extreme point.
:::

::: example ex:majz-birkhoff-three (A matrix of size three)
Let $D = \begin{pmatrix} 1/2 & 1/4 & 1/4 \\ 1/2 & 1/2 & 0 \\ 0 & 1/4 & 3/4 \end{pmatrix}$. The diagonal is positive, so the first step takes $P = I$ and $\theta = 1/2$. In $D - \tfrac12 I$ the permutation $1 \mapsto 2$, $2 \mapsto 1$, $3 \mapsto 3$ has positive entries, with $\theta = 1/4$. The rest is $\tfrac14$ times the permutation matrix of $1 \mapsto 3$, $2 \mapsto 1$, $3 \mapsto 2$, as @fig:majz-birkhoff shows.
:::

::: figure fig:majz-birkhoff {fig=a17-majz-birkhoff width=0.95}
The decomposition of the matrix $D$ of @ex:majz-birkhoff-three. The area of a shaded square is the entry. The weights are $\tfrac12$, $\tfrac14$ and $\tfrac14$.
:::

The theorem gives the form of linear problems over doubly stochastic matrices that Chapter 6 needs.

::: corollary cor:majz-linear (Linear functions) {lean="none: Mathlib has the extreme points of the doubly stochastic matrices, but not this corollary"}
Let $C$ be a real $n \times n$ matrix. Among the doubly stochastic $n \times n$ matrices $D$, the sum $\sum_{i, j} c_{ij}d_{ij}$ takes its smallest value, and also its largest value, at a permutation matrix.
:::

::: proof
Put $f(D) = \sum_{i, j} c_{ij}d_{ij}$. Of the finitely many permutation matrices, let $P_0$ give the smallest value of $f$. Write $D = \sum_k \theta_kP_k$ by @thm:majz-birkhoff. Then $f(D) = \sum_k \theta_kf(P_k) \ge \sum_k \theta_kf(P_0) = f(P_0)$, since $f$ is linear. For the largest value, apply this to $-f$.
:::

::: check chk:majz-birkhoff
1. Do the sets $\{1, 2\}$, $\{1, 2\}$, $\{1, 2\}$ have distinct representatives? Which set $S$ fails Hall's condition?
2. Write $\begin{pmatrix} 1/3 & 2/3 \\ 2/3 & 1/3 \end{pmatrix}$ as a convex combination of permutation matrices.
3. For $C = \begin{pmatrix} 1 & 3 \\ 2 & 5 \end{pmatrix}$, find the smallest value of $\sum c_{ij}d_{ij}$ over the doubly stochastic $2 \times 2$ matrices.
:::
