---
title: Direct sums of many subspaces
---

A1, @sec:subspace-sums, joined two subspaces $U$ and $W$ into the sum $U + W$, and called the sum direct when each vector of it splits in one way (@def:direct-sum-two). The test was $U \cap W = \{0\}$ (@thm:direct-sum-criterion). An operator with three eigenvalues breaks the space into three eigenspaces, and a Jordan form can need many more pieces. So we need direct sums of any finite number of subspaces. Throughout, $V$ is a vector space over a field $F$.

::: definition def:inv-direct-sum-family (Direct sum of subspaces)
Let $V_1, \dots, V_k$ be subspaces of $V$. Their sum $V_1 + \dots + V_k$ is the set of all vectors $v_1 + \dots + v_k$ with $v_j$ in $V_j$ for each $j$. The sum is a **direct sum of subspaces** when each vector of it can be written as $v_1 + \dots + v_k$, with $v_j$ in $V_j$, in only one way. Then we write the sum as $V_1 \oplus \dots \oplus V_k$, and call $v_j$ the part of the vector in $V_j$.
:::

::: lean def:inv-direct-sum-family
:::

The sum is a subspace: it contains $0 = 0 + \dots + 0$, and sums and multiples of vectors of this form have the same form. For $k = 2$ the definition is the direct sum of A1. The next theorem gives five ways to test a sum. The third one is the test of A1, applied to one subspace at a time.

::: theorem thm:inv-direct-sum-many (Tests for a direct sum) {lean="none: this library has the tests 1 and 2 for a family and the dimension test only for two subspaces, not the third test"}
Let $V_1, \dots, V_k$ be subspaces of $V$, and let $S = V_1 + \dots + V_k$. The following statements are equivalent:

1. the sum is direct;
2. if $v_1 + \dots + v_k = 0$ with $v_j$ in $V_j$, then $v_j = 0$ for each $j$;
3. $V_j \cap (V_1 + \dots + V_{j-1}) = \{0\}$ for $j = 2, \dots, k$.

When each $V_j$ is finite-dimensional, they are also equivalent to:

4. $\dim S = \dim V_1 + \dots + \dim V_k$;
5. if $\mathcal{B}_j$ is a basis of $V_j$ for each $j$, the list $\mathcal{B}_1, \dots, \mathcal{B}_k$ joined end to end is a basis of $S$.
:::

::: proof
1 gives 2: the zero vector has the splitting $0 + \dots + 0$, and by 1 it has no other. 2 gives 1: if $v_1 + \dots + v_k = w_1 + \dots + w_k$ with $v_j, w_j$ in $V_j$, then $(v_1 - w_1) + \dots + (v_k - w_k) = 0$, so $v_j = w_j$ for each $j$.

2 gives 3: let $v$ be in $V_j$ and also $v = v_1 + \dots + v_{j-1}$ with $v_i$ in $V_i$. Then $v_1 + \dots + v_{j-1} + (-v) + 0 + \dots + 0 = 0$, so all parts are $0$, and $v = 0$. 3 gives 2: suppose $v_1 + \dots + v_k = 0$ and not all $v_j$ are $0$. Let $j$ be the largest index with $v_j \neq 0$. Then $j \geq 2$, because $v_1 = 0$ when $j = 1$. The vector $v_j = -(v_1 + \dots + v_{j-1})$ is a nonzero vector of $V_j \cap (V_1 + \dots + V_{j-1})$, against 3.

2 gives 5: the joined list spans $S$, because each $v_j$ is a combination of $\mathcal{B}_j$. Take a combination of the joined list that is $0$, and let $w_j$ be its part with the vectors of $\mathcal{B}_j$. Then $w_1 + \dots + w_k = 0$ with $w_j$ in $V_j$, so each $w_j = 0$ by 2. The list $\mathcal{B}_j$ is independent, so the weights of $w_j$ are $0$. 5 gives 2: if $v_1 + \dots + v_k = 0$, write each $v_j$ in the basis $\mathcal{B}_j$. This is a combination of the joined list that is $0$, so all its weights are $0$, and each $v_j = 0$.

5 and 4: the joined list spans $S$ and has $\dim V_1 + \dots + \dim V_k$ vectors. A spanning list of $S$ is a basis exactly when its length is $\dim S$ (A1, @thm:basis-exists and @cor:n-vectors-basis). So 5 holds exactly when 4 holds.
:::

::: example ex:inv-three-lines-direct (Three lines in space)
Let $V_1$, $V_2$ and $V_3$ be the lines of $\mathbb{R}^3$ through $(1, 0, 0)$, $(1, 1, 0)$ and $(1, 1, 1)$. The three vectors are the columns of an upper triangular matrix with determinant $1$, so they are a basis. By test 5, $\mathbb{R}^3 = V_1 \oplus V_2 \oplus V_3$. To split $v = (2, 3, 5)$, solve $a(1, 0, 0) + b(1, 1, 0) + c(1, 1, 1) = v$ from the bottom up: $c = 5$, $b = -2$ and $a = -1$. The parts are $(-1, 0, 0)$, $(-2, -2, 0)$ and $(5, 5, 5)$.
:::

::: pitfall pit:inv-pairwise (Pairs are not enough)
For more than two subspaces, $V_i \cap V_j = \{0\}$ for each pair $i \neq j$ does not make the sum direct. Three different lines through $0$ in $\mathbb{R}^2$ meet in pairs only at $0$, but their sum is the plane, of dimension $2 < 1 + 1 + 1$ (A1, @pit:three-lines). Test 3 compares each subspace with the sum of all the earlier ones, not with each of them.
:::

@fig:inv-direct-sum-lines shows the case $k = 2$ in the plane. Two different lines $U$ and $W$ through $0$ give $\mathbb{R}^2 = U \oplus W$, and the parts of a vector are the sides of a parallelogram.

::: figure fig:inv-direct-sum-lines {fig=a2-inv-direct-sum-lines width=0.6}
The plane is the direct sum of the lines $U$ and $W$. The vector $v = (4, 3)$ splits in one way as $u + w$, with $u = (3, 1)$ on $U$ and $w = (1, 2)$ on $W$.
:::

So far the subspaces lived in one space $V$. We can also start with spaces that have nothing in common and build a space that contains a copy of each.

::: definition def:inv-external-direct-sum (External direct sum)
Let $V_1, \dots, V_k$ be vector spaces over $F$. Their **external direct sum** $V_1 \oplus \dots \oplus V_k$ is the set of lists $(v_1, \dots, v_k)$ with $v_j$ in $V_j$, with the sum and the multiples taken entry by entry.
:::

::: lean def:inv-external-direct-sum
:::

Each rule of a vector space holds entry by entry, so the external direct sum is a vector space, with zero $(0, \dots, 0)$. The space $F^n$ is the external direct sum of $n$ copies of $F$. If $\mathcal{B}_j$ is a basis of $V_j$, the lists with one entry from $\mathcal{B}_j$ and all other entries $0$ form a basis. So the dimension is $\dim V_1 + \dots + \dim V_k$.

::: proposition prop:inv-internal-external (Internal and external sums)
Let $V_1, \dots, V_k$ be subspaces of $V$. The map $\sigma(v_1, \dots, v_k) = v_1 + \dots + v_k$ from the external direct sum to $V$ is linear, and its image is $V_1 + \dots + V_k$. It is one-to-one exactly when the sum $V_1 + \dots + V_k$ is direct.
:::

::: proof
The map is linear because the sum in $V$ is. Its image is the set of all sums $v_1 + \dots + v_k$. Its kernel is the set of lists with $v_1 + \dots + v_k = 0$. A linear map is one-to-one exactly when its kernel is $\{0\}$, and the kernel is $\{0\}$ exactly when test 2 holds.
:::

::: lean prop:inv-internal-external
:::

So a direct sum of subspaces is a copy of the external direct sum, by the map $\sigma$. This is why both get the same symbol $\oplus$. In the rest of the book, the context says which one we mean.

::: example ex:inv-eigenspace-sum (Eigenspaces)
Let $T$ be an operator on a finite-dimensional space $V$, with distinct eigenvalues $\lambda_1, \dots, \lambda_k$ and eigenspaces $E_1, \dots, E_k$. Bases of the eigenspaces joined end to end are linearly independent (A1, @prop:eig-union-independent; the proof works over any field). By test 5, the sum $E_1 + \dots + E_k$ is direct. A1, @thm:diagonalizable-criterion, says that $T$ is diagonalizable exactly when $\dim E_1 + \dots + \dim E_k = \dim V$. By test 4, this means
$$ V = E_1 \oplus E_2 \oplus \dots \oplus E_k . $$
:::

::: check chk:inv-direct-sums
Is $\mathbb{R}^3$ the direct sum of the lines through $(1, 0, 0)$, $(0, 1, 0)$ and $(1, 1, 0)$? Which test of @thm:inv-direct-sum-many fails?
:::
