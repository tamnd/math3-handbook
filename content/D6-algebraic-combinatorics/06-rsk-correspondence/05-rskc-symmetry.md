---
title: Symmetry
---

The permutation matrix of $w^{-1}$ is the transpose of the permutation matrix of $w$. So passing to the inverse exchanges the places and the values. The insertion treats places and values in different ways: it inserts the values in the order of the places. Still the two tableaux exchange their roles. For $w = 2\,4\,1\,3$ we have $P(w) = 1\,3 \mid 2\,4$ and $Q(w) = 1\,2 \mid 3\,4$. The inverse $w^{-1} = 3\,1\,4\,2$ has $P(w^{-1}) = 1\,2 \mid 3\,4$ and $Q(w^{-1}) = 1\,3 \mid 2\,4$. This section proves the symmetry with a picture that makes it visible, the growth diagram. We follow the account of van Leeuwen [@vanleeuwen1996, Section 3.2].

## Small letters

Let $T$ be a semistandard tableau and $j \ge 0$. The cells of $T$ with entries at most $j$ form the diagram of a partition, since the entries increase along rows and down columns. With their entries they form a semistandard tableau $T|_{\le j}$. For a word $u$, let $u|_{\le j}$ be the subword of the letters at most $j$.

::: lemma lem:rskc-restrict (Insertion and small letters) {lean="none: Mathlib has no row insertion"}
Let $T$ be a semistandard tableau, let $z$ be a positive integer and let $j \ge 0$.

1. If $z > j$, then $(T \leftarrow z)|_{\le j} = T|_{\le j}$.
2. If $z \le j$, then $(T \leftarrow z)|_{\le j} = T|_{\le j} \leftarrow z$.

Hence $P(u)|_{\le j} = P(u|_{\le j})$ for every word $u$.
:::

::: proof
Let $x_1 = z$, and let $x_r$ be the letter that the insertion puts into row $r$, for $r = 1, \dots, m$. For $r < m$ the letter $x_r$ bumps $x_{r+1}$, the leftmost entry of row $r$ that is greater than $x_r$. So $x_1 < x_2 < \dots < x_m$. The insertion changes only the cells into which some $x_r$ goes, and each such cell had the entry $x_{r+1}$ or was new.

Part 1. All $x_r$ are greater than $j$. So each changed cell has an entry greater than $j$ before and after the insertion. The cells with entries at most $j$ and their entries do not change.

Part 2. Let $s$ be the greatest index with $x_s \le j$. For $r < s$ the bumped letter $x_{r+1}$ is at most $j$, so it lies in $T|_{\le j}$. Row $r$ of $T|_{\le j}$ is an initial segment of row $r$ of $T$. So $x_{r+1}$ is also the leftmost entry greater than $x_r$ in row $r$ of $T|_{\le j}$, and both insertions make the same change in row $r$. In row $s$ the letter $x_s$ goes into a cell $(s, c)$. The entries of row $s$ left of column $c$ are at most $x_s \le j$. The cell $(s, c)$ is new, or its entry $x_{s+1}$ is greater than $j$. So row $s$ of $T|_{\le j}$ consists of the columns $1, \dots, c - 1$. There $x_s$ finds no greater entry and goes into the new cell $(s, c)$, and the insertion into $T|_{\le j}$ stops. In $T$ the insertion goes on with letters greater than $j$. As in part 1, these steps change no cell with an entry at most $j$. So the two sides agree.

The last statement follows by induction on the length of $u$. For $u = u' z$, parts 1 and 2 give $P(u)|_{\le j} = P(u')|_{\le j}$ if $z > j$, and $P(u)|_{\le j} = P(u')|_{\le j} \leftarrow z$ if $z \le j$.
:::

## Growth diagrams

::: definition def:rskc-growth-diagram (Growth diagram) {lean="none: Mathlib has no row insertion"}
Let $w \in S_n$. Take an $n \times n$ grid of squares. The square $(i, j)$ lies in row $i$ from the top and in column $j$ from the left, and it holds an X if $w_i = j$. The corners of the grid are the points $(i, j)$ with $0 \le i, j \le n$, and the square $(i, j)$ has the corners $(i - 1, j - 1)$, $(i - 1, j)$, $(i, j - 1)$ and $(i, j)$. The **growth diagram** of $w$ puts at each corner $(i, j)$ the partition

$$ g(i, j) = \text{the shape of } P\bigl( (w_1 \cdots w_i)|_{\le j} \bigr) . $$
:::

The word $(w_1 \cdots w_i)|_{\le j}$ lists the columns of the X in the rectangle of squares above and left of the corner $(i, j)$, row by row. So $g(i, j)$ depends only on the X in this rectangle. @fig:rskc-growth shows the growth diagram of $w = 2\,4\,1\,3$.

::: figure fig:rskc-growth {fig=d6-rskc-growth width=0.97}
The growth diagram of $w = 2\,4\,1\,3$. The shaded squares hold the X in the row $i$ and the column $w_i$. Each corner carries a partition, written by its parts, so $21$ means $(2, 1)$. The top and left edges carry $\varnothing$. Along the thick bottom edge the partitions grow to $22$ by cells in the rows $1, 2, 1, 2$, which gives $P(w) = 1\,3 \mid 2\,4$. Along the thick right edge they grow by cells in the rows $1, 1, 2, 2$, which gives $Q(w) = 1\,2 \mid 3\,4$.
:::

The diagram has three properties.

1. The top edge and the left edge carry $\varnothing$.
2. Along each row and each column of corners, each partition contains the one before it and has at most one cell more.
3. The bottom edge gives $P(w)$, and the right edge gives $Q(w)$. More exactly, $P(w)$ has the entry $j$ in the cell of $g(n, j)$ that is not in $g(n, j - 1)$. $Q(w)$ has the entry $i$ in the cell of $g(i, n)$ that is not in $g(i - 1, n)$.

For property 2, go down from $(i - 1, j)$ to $(i, j)$. The word gains the letter $w_i$ at its end if $w_i \le j$, and the insertion of $w_i$ adds one cell. Otherwise the word does not change. Now go right from $(i, j - 1)$ to $(i, j)$. By @lem:rskc-restrict, $g(i, j)$ is the shape of $P(w_1 \cdots w_i)|_{\le j}$. This tableau has the same cells as $P(w_1 \cdots w_i)|_{\le j - 1}$, together with the cell of the entry $j$ if $j$ is among $w_1, \dots, w_i$. For property 3, the bottom row of corners gives the shapes of $P(w)|_{\le j}$. The cell added at step $j$ is the cell of $j$ in $P(w)$. The right column gives the shapes of $P(w_1 \cdots w_i)$, and the cell added at step $i$ carries $i$ in $Q(w)$ by @def:rskc-pq.

## Local rules

The growth diagram can be filled without any insertion. The partition at the lower right corner of a square depends only on the other three corners and on the X.

::: proposition prop:rskc-local-rules (Local rules) {lean="none: Mathlib has no row insertion"}
In the growth diagram of $w \in S_n$, take a square $(i, j)$. Let $\nu = g(i - 1, j - 1)$, $\mu = g(i - 1, j)$, $\kappa = g(i, j - 1)$ and $\lambda = g(i, j)$ be the partitions at its upper left, upper right, lower left and lower right corners.

1. If the square holds an X, then $\nu = \mu = \kappa$, and $\lambda$ is $\nu$ with one more cell in row $1$.
2. If the square holds no X and $\kappa = \nu$, then $\lambda = \mu$. If it holds no X and $\mu = \nu$, then $\lambda = \kappa$.
3. If $\mu$, $\kappa$ and $\nu$ are pairwise different, then $\lambda = \mu \cup \kappa$.
4. Let $\mu = \kappa \ne \nu$, and let the cell of $\mu$ that is not in $\nu$ lie in row $r$. Then $\lambda$ is $\mu$ with one more cell in row $r + 1$.

These rules determine $\lambda$ from $\nu$, $\mu$, $\kappa$ and the X. They do not change when $\mu$ and $\kappa$ are exchanged.
:::

::: proof
Let $T = P(w_1 \cdots w_{i-1})$ and $z = w_i$. By @lem:rskc-restrict, $\nu$, $\mu$, $\kappa$ and $\lambda$ are the shapes of $T|_{\le j-1}$, $T|_{\le j}$, $(T \leftarrow z)|_{\le j-1}$ and $(T \leftarrow z)|_{\le j}$. The letter $j$ is in $T$ if and only if $\mu \ne \nu$. By the lemma, $\kappa \ne \nu$ if and only if $z \le j - 1$.

Part 1. Here $z = j$, so $j$ is not in $T$, and $\mu = \nu$. Since $z > j - 1$, also $\kappa = \nu$. Next, $(T \leftarrow j)|_{\le j} = T|_{\le j} \leftarrow j = T|_{\le j - 1} \leftarrow j$. The letter $j$ is greater than all entries of $T|_{\le j - 1}$, so it goes to the end of row $1$.

Part 2. Let $\kappa = \nu$. Then $z \ge j$, and $z \ne j$ since there is no X. So $z > j$, and $\lambda$ is the shape of $T|_{\le j}$, which is $\mu$. Now let $\mu = \nu$, so $j$ is not in $T$ and $T|_{\le j} = T|_{\le j - 1}$. If $z > j$, then $\lambda = \mu = \nu = \kappa$. If $z < j$, then $\lambda$ is the shape of $T|_{\le j} \leftarrow z = T|_{\le j - 1} \leftarrow z$, which is $\kappa$.

Parts 3 and 4. Now $\mu \ne \nu$ and $\kappa \ne \nu$. So $j$ is in $T$, in a cell $c$, and $z < j$. Let $U = T|_{\le j - 1}$. Then $\mu = \nu + c$, where $\nu + c$ is $\nu$ with the cell $c$ added, and $c$ is at the end of its row in $T|_{\le j}$. The insertion $U \leftarrow z$ adds a cell $d$, and $\kappa = \nu + d$. Compare it with the insertion $T|_{\le j} \leftarrow z$. The two tableaux differ only by the entry $j$ in $c$, the greatest entry, at the end of its row. Suppose that a row of $U$ has an entry greater than the moving letter. Then the leftmost such entry is the same in both tableaux, and both insertions bump it. So the two insertions bump the same letters, until a letter $x$ reaches the row of $d$ and finds no greater entry of $U$. If $d \ne c$, then $x$ goes into $d$ in both cases, and $\lambda = \nu + c + d = \mu \cup \kappa$. Here $\mu \ne \kappa$. If $d = c$, then $\mu = \kappa$, and in $T|_{\le j}$ the letter $x$ bumps $j$. The letter $j$ goes to the end of the next row, since it is greater than all other entries. So $\lambda$ is $\mu$ with one more cell in row $r + 1$, where $r$ is the row of $c$.

The four parts cover all cases. Without an X, either $\kappa = \nu$, or $\mu = \nu$, or both differ from $\nu$, and then $\mu \ne \kappa$ or $\mu = \kappa$. Each rule treats $\mu$ and $\kappa$ in the same way.
:::

In @fig:rskc-growth, look at the square $(3, 4)$. There $\nu = 1$, $\mu = 2$ and $\kappa = 11$ are pairwise different, and $\lambda = 21 = 2 \cup 11$ by rule 3. In the square $(4, 4)$, $\mu = \kappa = 21$ and $\nu = 11$. The cell of $\mu$ that is not in $\nu$ lies in row $1$, so rule 4 gives $\lambda = 22$. Our program fills the diagram from the top left corner with the following switch. It counts rows from $0$, so `addCell(0)` adds a cell in row $1$.

```go file=examples/D6/rsk/growth.go region=local-rules
switch {
case x: // then nu = mu = kappa
    return nu.addCell(0)
case mu.Equal(nu) && kappa.Equal(nu):
    return nu
case kappa.Equal(nu):
    return mu
case mu.Equal(nu):
    return kappa
case !mu.Equal(kappa):
    return union(mu, kappa)
default: // mu = kappa = nu plus one cell in row r
    return mu.addCell(addedRow(nu, mu) + 1)
}
```

The rules can also be read backwards. If $\mu \ne \kappa$, the square holds no X and $\nu = \mu \cap \kappa$. If $\mu = \kappa = \lambda$, the square holds no X and $\nu = \mu$. If $\mu = \kappa$ and the cell of $\lambda$ that is not in $\mu$ lies in row $1$, the square holds an X and $\nu = \mu$. If this cell lies in a row $s \ge 2$, the square holds no X and $\nu$ is $\mu$ without its last cell in row $s - 1$. So the bottom edge and the right edge determine all corners, from the lower right to the upper left, and with them the X. This is a second way to invert the Robinson-Schensted correspondence.

## Standardization

Matrices reduce to permutations. The [[standardization]] $\operatorname{std}(u)$ of a word $u$ of length $N$ is the permutation in $S_N$ that is made as for tableaux in @def:qsym-standardization. Number the places of the least letter from left to right by $1, 2, \dots$. Then number the places of the next letter, and go on in this way. For example, $\operatorname{std}(2\,1\,1\,2\,1) = 4\,1\,2\,5\,3$. So $\operatorname{std}(u)_k < \operatorname{std}(u)_l$ if and only if $u_k < u_l$, or $u_k = u_l$ and $k < l$.

::: lemma lem:rskc-standardize (Standardization commutes with insertion) {lean="none: Mathlib has no row insertion"}
Let $u$ be a word of length $N$ and let $\sigma = \operatorname{std}(u)$. Then the insertions of $u$ and of $\sigma$ create the same cells in the same order. So $Q(u) = Q(\sigma)$, and $P(u)$ arises from $P(\sigma)$ when each entry $\sigma_k$ is replaced by $u_k$. Moreover $P(\sigma) = \operatorname{std}(P(u))$.
:::

::: proof
Give each letter $u_k$ the tag $k$. The insertion moves letters together with their tags. First a fact about a semistandard tableau $T$. If $T(r, c) = T(r', c') = v$ with $r < r'$, then $c' < c$. Otherwise $c' \ge c$ gives $v = T(r, c) \le T(r, c') < T(r', c') = v$. So the copies of $v$ in a lower row lie further left.

Let $T_t = P(u_1 \cdots u_t)$ with its tags. We prove by induction on $t$ two claims.

(a) If two entries of $T_t$ are equal, the left one has the smaller tag.

(b) The insertion of $\sigma_1 \cdots \sigma_t$ creates the same cells as the insertion of $u_1 \cdots u_t$. It gives the tableau with the entry $\sigma_k$ in the cell of the tag $k$.

For $t = 0$ there is nothing to prove. Insert $u_{t+1}$. Each step compares a moving letter $x$ with the tag $p$ and an entry $y$ with the tag $q$ in the row that $x$ enters. The rule for $u$ asks whether $y > x$. By (b), the rule for $\sigma$ asks whether $\sigma_q > \sigma_p$. If $x \ne y$, the two questions have the same answer. If $x = y$, the answer for $u$ is no, and we show $q < p$, so that the answer for $\sigma$ is also no. If $x$ enters row $1$, then $p = t + 1 > q$. If $x$ was bumped from the cell $(r, c)$ into row $r + 1$, then all entries of row $r + 1$ from column $c$ on are greater than $T_t(r, c) = x$. So $y$ lies in a column left of $c$, and $q < p$ by (a) and the fact. Hence the two insertions bump in the same cells, and (b) holds for $t + 1$.

For (a), the moving letters increase strictly, so at most one copy of each value $v$ moves. By the fact, the copies of $v$ from left to right are those of the lowest row, then those of the next row up, and so on. If $u_{t+1} = v$ enters row $1$, it goes to the right of all copies of $v$, with the greatest tag $t + 1$. If a copy of $v$ is bumped from $(r, c)$, it is the leftmost copy of $v$ in row $r$. It goes to the right of all copies of $v$ in row $r + 1$, and to a column at most $c$, since $T_t(r + 1, c) > v$ if this cell exists. So the copies of $v$ keep their order from left to right, and (a) holds for $t + 1$.

For $t = N$, (b) gives the first two statements. By (a), the copies of a letter $v$ in $P(u)$ carry increasing tags from left to right. Their numbers $\sigma_k$ then increase from left to right, and they come after the numbers of the smaller letters. This is the numbering of @def:qsym-standardization, so $P(\sigma) = \operatorname{std}(P(u))$.
:::

For $u = 2\,1\,1\,2\,1$ the insertion gives $P(u) = 1\,1\,1 \mid 2\,2$ and $Q(u) = 1\,3\,4 \mid 2\,5$. For $\sigma = 4\,1\,2\,5\,3$ it gives $P(\sigma) = 1\,2\,3 \mid 4\,5$ and the same $Q$. Replacing $1, 2, 3$ by the letter $1$ and $4, 5$ by the letter $2$ turns $P(\sigma)$ into $P(u)$.

## The symmetry theorem

::: theorem thm:rskc-symmetry (Symmetry of the RSK correspondence) {lean="none: Mathlib has no row insertion"}

1. For every $w \in S_n$, $P(w^{-1}) = Q(w)$ and $Q(w^{-1}) = P(w)$.
2. If a matrix $A$ with entries in $\mathbb{N}$ has the pair $(P, Q)$, then its transpose $A^{\mathsf{T}}$ has the pair $(Q, P)$.
3. A permutation $w$ is an involution if and only if $P(w) = Q(w)$. A matrix $A$ is symmetric if and only if $P = Q$.
:::

The plan of the proof has four steps:

1. The growth diagram of $w$ carries $P(w)$ on its bottom edge and $Q(w)$ on its right edge.
2. By the local rules, the growth diagram of $w^{-1}$ is the reflection of the growth diagram of $w$ in the main diagonal. This gives part 1.
3. Standardization turns the array of $A$ into a permutation $\sigma$, and the array of $A^{\mathsf{T}}$ into $\sigma^{-1}$. This gives part 2.
4. Part 3 follows from parts 1 and 2, since the correspondences are bijections.

::: proof
Step 1 is property 3 of the growth diagram.

Step 2. Let $g$ and $g'$ be the growth diagrams of $w$ and $w^{-1}$. The square $(j, i)$ of $g'$ holds an X if and only if $w^{-1}_j = i$, that is, if and only if $w_i = j$. So the X of $g'$ are the reflections of the X of $g$. We show $g'(j, i) = g(i, j)$ by induction on $i + j$. Both are $\varnothing$ if $i = 0$ or $j = 0$. Let $i, j \ge 1$. The square $(j, i)$ of $g'$ has the upper left corner $g'(j - 1, i - 1) = g(i - 1, j - 1)$. Its upper right corner is $g'(j - 1, i) = g(i, j - 1)$, and its lower left corner is $g'(j, i - 1) = g(i - 1, j)$. So the reflection exchanges the roles of $\mu$ and $\kappa$, and it keeps $\nu$ and the X. The local rules (@prop:rskc-local-rules) do not see this exchange. So $g'(j, i) = g(i, j)$. In particular the bottom edge of $g'$ is the right edge of $g$, and the right edge of $g'$ is the bottom edge of $g$. By step 1, $P(w^{-1}) = Q(w)$ and $Q(w^{-1}) = P(w)$.

Step 3. Let the array of $A$ have the columns $(i_k, j_k)$ for $k = 1, \dots, N$, and let $\sigma = \operatorname{std}(j_1 \cdots j_N)$ and $\tau = \sigma^{-1}$. By @lem:rskc-standardize, the insertion of the bottom line creates the same cells as the insertion of $\sigma$. So $Q(A)$ is $Q(\sigma)$ with each entry $k$ replaced by $i_k$. Also $P(A)$ is $P(\sigma)$ with each entry $m$ replaced by $j_{\tau(m)}$.

The array of $A^{\mathsf{T}}$ has the columns $(j_k, i_k)$. Put the column $(j_k, i_k)$ at the place $\sigma_k$. This order is lexicographic. Indeed, let $\sigma_k < \sigma_l$. Then $j_k \le j_l$, and if $j_k = j_l$, then $k < l$, so $i_k \le i_l$. Hence the array of $A^{\mathsf{T}}$ has at the place $m$ the top entry $j_{\tau(m)}$ and the bottom entry $i_{\tau(m)}$. Next we standardize its bottom line. Let $i_k = i_l$ with $k < l$. Then $j_k \le j_l$, since the array of $A$ is in lexicographic order, so $\sigma_k < \sigma_l$. So among equal letters $i_k$, the order of the places $\sigma_k$ is the order of the indices $k$. Standardization numbers the places of the smaller letters first, and the places of one letter in their order. Since the $i_k$ increase weakly with $k$, it gives the place $\sigma_k$ the number $k$. So the standardization of the bottom line is $\tau$.

Now apply @lem:rskc-standardize and part 1 to $A^{\mathsf{T}}$. $P(A^{\mathsf{T}})$ is $P(\tau) = Q(\sigma)$ with each entry $k$ replaced by the bottom letter $i_k$ at the place $\sigma_k$. This is $Q(A)$. $Q(A^{\mathsf{T}})$ is $Q(\tau) = P(\sigma)$ with each entry $m$ replaced by the top entry $j_{\tau(m)}$ at the place $m$. This is $P(A)$.

Step 4. If $w^{-1} = w$, then $P(w) = P(w^{-1}) = Q(w)$ by part 1. Conversely, let $P(w) = Q(w)$. Then $w^{-1}$ has the pair $(Q(w), P(w)) = (P(w), Q(w))$. By @thm:rskc-robinson-schensted, $w^{-1} = w$. The same argument with part 2 and @thm:rskc-rsk works for matrices.
:::

For $w = 2\,4\,1\,3$ the transposed diagram is the growth diagram of $3\,1\,4\,2$. Our test program compared the diagram by insertion with the diagram by the local rules for all permutations with $n \le 7$. It also read $P$ and $Q$ off the edges, inverted the diagram from its edges and checked part 1 for these permutations. It checked part 2 for $1500$ random matrices of size at most $4 \times 4$. It checked @lem:rskc-standardize for $2000$ random words of length at most $9$ in the letters $1, 2, 3, 4$.

## Consequences

By @prop:rskc-descents applied to $w^{-1}$, $\operatorname{Des}(w^{-1}) = \operatorname{Des}(Q(w^{-1})) = \operatorname{Des}(P(w))$. So the descents of $w^{-1}$ can be read from the insertion tableau of $w$.

By part 3, the map $w \mapsto P(w)$ is a bijection from the involutions in $S_n$ to the standard tableaux with $n$ cells. This gives a bijective proof of @thm:ptab-involutions, which Chapter 1 proved with the operators $U$ and $D$. The bijection also sees the fixed points. An involution with $k$ fixed points has a shape with exactly $k$ columns of odd length (@exr:rskc-odd-columns). In the same way, the symmetric matrices correspond to single semistandard tableaux of all shapes.

::: corollary cor:rskc-schur-sum (The sum of all Schur functions) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
In $\mathbb{Z}[\![x]\!]$,

$$ \sum_{\lambda} s_\lambda(x) = \prod_{i \ge 1} \frac{1}{1 - x_i} \prod_{i < j} \frac{1}{1 - x_i x_j} , $$

where $\lambda$ runs over all partitions.
:::

::: proof
Consider the symmetric matrices with entries in $\mathbb{N}$ and finitely many nonzero entries. By part 3 of @thm:rskc-symmetry and @thm:rskc-rsk, the map $A \mapsto P$ is a bijection from these matrices to the semistandard tableaux of all shapes. The weight of $P$ is the list of the column sums $c_j = \sum_i a_{ij}$. A symmetric matrix is determined by the entries $a_{ii} \ge 0$ and $a_{ij} \ge 0$ for $i < j$, and

$$ x^{c(A)} = \prod_{i} x_i^{a_{ii}} \prod_{i < j} (x_i x_j)^{a_{ij}} . $$

A monomial comes from only finitely many matrices. So the sum of $x^{c(A)}$ over all symmetric $A$ is the product on the right. The sum of $x^P$ over all semistandard tableaux is $\sum_\lambda s_\lambda(x)$ by @def:schf-schur.
:::

In two variables the corollary says $\sum_\lambda s_\lambda(x_1, x_2) = 1 / \bigl( (1 - x_1)(1 - x_2)(1 - x_1 x_2) \bigr)$. The coefficient of $x_1 x_2$ is $2$ on both sides. On the left it comes from $s_{2}$ and $s_{11}$. On the right it comes from $x_1 \cdot x_2$ and from $x_1 x_2$.

::: check chk:rskc-symmetry
1. Compute the growth diagram of $w = 3\,1\,2$, and read $P(w)$ and $Q(w)$ off its edges.
2. A square holds no X, and $\nu = (1)$. Find $\lambda$ by the local rules if $\mu = (2)$ and $\kappa = (1, 1)$, and if $\mu = \kappa = (1, 1)$.
3. List the four involutions in $S_3$ with their insertion tableaux. Check that each standard tableau with $3$ cells occurs once.
:::
