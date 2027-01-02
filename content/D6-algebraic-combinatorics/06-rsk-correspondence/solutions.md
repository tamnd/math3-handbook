---
title: Solutions
---

## Check yourself

::: answer chk:rskc-opening
1. The rows are $2$, then $2\,7$, then $1\,7 \mid 2$, then $1\,7\,8 \mid 2$, then $1\,2\,8 \mid 2\,7$, and at the end $1\,2\,8\,8 \mid 2\,7$.
2. The subsequence $2\,7\,8\,8$ never goes down, and no subsequence of length $5$ does. Its length $4$ is the length of row $1$.
3. The first, second, fourth and sixth cards make row $1$ longer, and the third and fifth cards make row $2$ longer. So the record is $1\,2\,4\,6 \mid 3\,5$.
:::

::: answer chk:rskc-insertion
1. In row $1$ the leftmost entry greater than $2$ is the $4$ in column $4$. The letter $2$ takes its place, and $4$ goes to row $2$. There no entry is greater than $4$, so $4$ goes to the end of the row. The result is $1\,2\,2\,2 \mid 3\,3\,4 \mid 4$, with the bumping path $(1, 4), (2, 3)$.
2. Remove the $4$ in the cell $(3, 1)$. In row $2$ the rightmost entry less than $4$ is the $3$ in column $2$. It gives its place to $4$ and moves up. In row $1$ the rightmost entry less than $3$ is the $2$ in column $4$. It gives its place to $3$ and leaves. So the tableau is $1\,2\,2\,3 \mid 3\,4\,4$ and the letter is $x = 2$.
3. The letter $3$ bumps $4$, which gives $2\,3 \mid 4$ with the new cell $(2, 1)$. Then $1$ bumps $2$, and $2$ bumps $4$. This gives $1\,3 \mid 2 \mid 4$ with the new cell $(3, 1)$. Here $3 > 1$, and the second new cell lies strictly below the first one and weakly to the left of it, as part 2 says.
:::

::: answer chk:rskc-robinson-schensted
1. The insertion tableaux are $4$, then $1 \mid 4$, then $1\,3 \mid 4$, and at the end $P(w) = 1\,2 \mid 3 \mid 4$. The new cells lie in the rows $1, 2, 1, 3$, so $Q(w) = 1\,3 \mid 2 \mid 4$.
2. $\operatorname{Des}(w) = \{1, 3\}$, since $4 > 1$ and $3 > 2$. In $Q(w)$ the entry $2$ lies below $1$, and $4$ lies below $3$, so $\operatorname{Des}(Q(w)) = \{1, 3\}$ as well.
3. The entry $3$ of $Q$ lies in row $1$. Remove the last cell of row $1$ of $P$: the letter $w_3 = 2$ leaves, and $P$ becomes $1 \mid 3$. The entry $2$ of $Q$ lies in row $2$. Remove the $3$: it bumps $1$ out of row $1$, so $w_2 = 1$, and $P$ becomes $3$. So $w_1 = 3$ and $w = 3\,1\,2$.
:::

::: answer chk:rskc-rsk
1. The entry $a_{12} = 2$ gives the column $(1, 2)$ twice, and $a_{21} = a_{22} = 1$ give $(2, 1)$ and $(2, 2)$. The array has the top line $1\,1\,2\,2$ and the bottom line $2\,2\,1\,2$.
2. Insert $2, 2, 1, 2$. This gives $2$, then $2\,2$, then $1\,2 \mid 2$, and $P = 1\,2\,2 \mid 2$. The top letters $1, 1, 2, 2$ go into the new cells, so $Q = 1\,1\,2 \mid 2$. The weight of $P$ is $(1, 3)$, the list of the column sums. The weight of $Q$ is $(2, 2)$, the list of the row sums.
3. There are two such matrices, the identity matrix and the matrix with the rows $0\;1$ and $1\;0$. There are also two pairs: $P = Q = 1\,2$ of shape $(2)$, and $P = Q = 1 \mid 2$ of shape $(1, 1)$.
:::

::: answer chk:rskc-symmetry
1. The rows of corners for $i = 0, 1, 2, 3$ carry $\varnothing\ \varnothing\ \varnothing\ \varnothing$, then $\varnothing\ \varnothing\ \varnothing\ 1$, then $\varnothing\ 1\ 1\ 11$, then $\varnothing\ 1\ 2\ 21$. Along the bottom edge the cells come in the rows $1, 1, 2$, so $P(w) = 1\,2 \mid 3$. Along the right edge they come in the rows $1, 2, 1$, so $Q(w) = 1\,3 \mid 2$.
2. For $\mu = (2)$ and $\kappa = (1, 1)$ the three partitions are pairwise different, so rule 3 gives $\lambda = (2, 1)$. For $\mu = \kappa = (1, 1)$ the cell of $\mu$ that is not in $\nu$ lies in row $2$, so rule 4 gives $\lambda = (1, 1, 1)$.
3. The involutions are $1\,2\,3$, $1\,3\,2$, $2\,1\,3$ and $3\,2\,1$. Their insertion tableaux are $1\,2\,3$, $1\,2 \mid 3$, $1\,3 \mid 2$ and $1 \mid 2 \mid 3$. These are the four standard tableaux with $3$ cells, each once.
:::

::: answer chk:rskc-dual
1. In dual row insertion the second $1$ bumps the first one, and the third $1$ bumps again. This gives one column $1 \mid 1 \mid 1$ of shape $(1, 1, 1)$. Row insertion gives the row $1\,1\,1$ of shape $(3)$. The two shapes are conjugate.
2. The array has the top line $1\,1\,2$ and the bottom line $1\,2\,1$. Dual insertion of $1, 2, 1$ gives $1$, then $1\,2$, and then the last $1$ bumps the $1$ of row $1$ into row $2$. So $P = 1\,2 \mid 1$ and $Q = 1\,1 \mid 2$.
3. The coefficient is $2$ on both sides. The $0$-$1$ matrices with the row sums $(1, 1)$ and the column sums $(1, 1)$ are the identity matrix and the matrix with the rows $0\;1$ and $1\;0$. The identity has the array $1\,2$ over $1\,2$ and the pair $P = 1\,2$, $Q = 1\,2$. The other matrix has the array $1\,2$ over $2\,1$ and the pair $P = 1 \mid 2$, $Q = 1 \mid 2$. On the side of Schur functions the coefficient comes from $s_2(x)\, s_{11}(y)$ and from $s_{11}(x)\, s_2(y)$.
:::

::: answer chk:rskc-greene
1. $w(T) = 4\,3\,3\,1\,2\,2$. The insertion gives $4$, then $3 \mid 4$, then $3\,3 \mid 4$, then $1\,3 \mid 3 \mid 4$, then $1\,2 \mid 3\,3 \mid 4$, and at the end $1\,2\,2 \mid 3\,3 \mid 4 = T$.
2. In $2\,1\,3$ the letters have the form $y x z$ with $x = 1 < y = 2 \le z = 3$. So (K2) gives $2\,3\,1$. No other move applies to $2\,1\,3$ or to $2\,3\,1$. So the class is $\{2\,1\,3,\ 2\,3\,1\}$, and both words have the insertion tableau $1\,3 \mid 2$.
3. $P(w) = 1\,2 \mid 3\,4$, of shape $(2, 2)$ with $\lambda' = (2, 2)$. The subsequences $3\,4$ and $1\,2$ give $a_1(w) = 2$ and $a_2(w) = 4$. The subsequences $3\,1$ and $4\,2$ give $d_1(w) = 2$ and $d_2(w) = 4$. These are $\lambda_1$, $\lambda_1 + \lambda_2$, $\lambda'_1$ and $\lambda'_1 + \lambda'_2$.
:::

::: answer chk:rskc-gessel
1. The partitions of $3$ with at most $2$ parts are $(3)$ and $(2, 1)$, so $u_2(3) = 1^2 + 2^2 = 5 = C_3$. The partitions of $4$ with at most $3$ parts are $(4)$, $(3, 1)$, $(2, 2)$ and $(2, 1, 1)$, so $u_3(4) = 1 + 9 + 4 + 9 = 23$.
2. $I_0(2t) = 1 + t^2 + t^4/4 + \cdots$ and $I_1(2t) = t + t^3/2 + \cdots$. So $I_0(2t)^2 = 1 + 2t^2 + \tfrac{3}{2} t^4 + \cdots$ and $I_1(2t)^2 = t^2 + t^4 + \cdots$. The difference is $1 + t^2 + \tfrac{1}{2} t^4 + \cdots$. So $u_2(1) / 1 = 1$ and $u_2(2) / 4 = 1/2$, that is, $u_2(1) = 1$ and $u_2(2) = 2$.
3. The coefficient of $t^{2n}$ is $u_k(n) / (n!)^2$. A permutation of $n$ letters has no increasing subsequence of length $k + 1 > n$. So $u_k(n) = n!$ for $k \ge n$, and the coefficient is $1 / n!$.
:::

::: answer chk:rskc-random
1. The shapes $(4)$, $(3, 1)$, $(2, 2)$, $(2, 1, 1)$ and $(1, 1, 1, 1)$ have $f^\lambda = 1, 3, 2, 3, 1$ and $\lambda_1 = 4, 3, 2, 2, 1$. So $\mathbb{E}\, l_4 = (4 \cdot 1 + 3 \cdot 9 + 2 \cdot 4 + 2 \cdot 9 + 1 \cdot 1) / 24 = 58/24 = 29/12$.
2. The product is $\lambda_1 \ell(\lambda)$, and it equals $4 = \lvert \lambda \rvert$ only for a rectangle. These are $(4)$, $(2, 2)$ and $(1, 1, 1, 1)$. So $1 + 4 + 1 = 6$ permutations have these shapes.
3. For $k = 1$ the determinant is $I_0(2t)$, and $u_1(n) = 1$. With $t^2 = s$, the probability is $e^{-s} \sum_{m \ge 0} s^m / (m!)^2 = e^{-s} I_0(2\sqrt{s})$.
:::

## Exercises

::: solution exr:rskc-25314
The insertion tableaux are $2$, then $2\,5$, then $2\,3 \mid 5$, then $1\,3 \mid 2 \mid 5$, and at the end $P(w) = 1\,3\,4 \mid 2 \mid 5$. The third letter bumps $5$, and the fourth letter bumps $2$, which bumps $5$. The new cells lie in the rows $1, 1, 2, 3, 1$, so $Q(w) = 1\,2\,5 \mid 3 \mid 4$.

The subsequence $2\,3\,4$ is increasing. The letters $5, 3, 1$ appear in this order and decrease, so an increasing subsequence contains at most one of them. So it has at most $3$ letters, and the greatest length is $3 = \lambda_1$, as @thm:rskc-schensted says.
:::

::: solution exr:rskc-inverse-pair
The entry $5$ of $Q$ lies in the cell $(2, 2)$. Remove the $4$ of $P$ in this cell. In row $1$ the rightmost entry less than $4$ is $3$. So $4$ takes its place, $w_5 = 3$, and $P$ becomes $1\,4\,5 \mid 2$. The entry $4$ of $Q$ lies in $(1, 3)$, so $w_4 = 5$, and $P$ becomes $1\,4 \mid 2$. The entry $3$ of $Q$ lies in $(2, 1)$. Remove the $2$. It bumps $1$ out of row $1$, so $w_3 = 1$, and $P$ becomes $2\,4$. Then $w_2 = 4$ and $w_1 = 2$. So $w = 2\,4\,1\,5\,3$.

Check: the insertion of $w$ gives $2$, then $2\,4$, then $1\,4 \mid 2$, then $1\,4\,5 \mid 2$, and then $3$ bumps $4$ into row $2$. So $P(w) = 1\,3\,5 \mid 2\,4$. The new cells lie in the rows $1, 1, 2, 1, 2$, so $Q(w) = 1\,2\,4 \mid 3\,5$.
:::

::: solution exr:rskc-word-11221
The first four letters give the rows $1$, $1\,1$, $1\,1\,2$ and $1\,1\,2\,2$. The last letter $1$ bumps the leftmost entry greater than $1$. This is the $2$ in column $3$, which came from place $3$, and it goes to row $2$. So $P = 1\,1\,1\,2 \mid 2$ and $Q = 1\,2\,3\,4 \mid 5$. The third letter ends in row $2$, and the other four letters end in row $1$.
:::

::: solution exr:rskc-matrix-array
The nonzero entries are $a_{11}, a_{13}, a_{21}, a_{22}, a_{32}, a_{33}$, all equal to $1$. So the array has the top line $1\,1\,2\,2\,3\,3$ and the bottom line $1\,3\,1\,2\,2\,3$. The insertion of $1, 3, 1, 2, 2, 3$ gives $1$, $1\,3$, $1\,1 \mid 3$, $1\,1\,2 \mid 3$, $1\,1\,2\,2 \mid 3$ and $1\,1\,2\,2\,3 \mid 3$. The new cells lie in the rows $1, 1, 2, 1, 1, 1$, and they get the top letters. So

$$ P = 1\,1\,2\,2\,3 \mid 3 , \qquad Q = 1\,1\,2\,3\,3 \mid 2 . $$

The transpose has the rows $1\;1\;0$, $0\;1\;1$ and $1\;0\;1$. Its array has the top line $1\,1\,2\,2\,3\,3$ and the bottom line $1\,2\,2\,3\,1\,3$. The insertion gives $1\,2\,2\,3$ after four letters. Then $1$ bumps the first $2$ into row $2$, and the last $3$ goes to the end of row $1$. So $P(A^{\mathsf{T}}) = 1\,1\,2\,3\,3 \mid 2$ and $Q(A^{\mathsf{T}}) = 1\,1\,2\,2\,3 \mid 3$. The pair of $A^{\mathsf{T}}$ is $(Q, P)$, as part 2 of @thm:rskc-symmetry says.
:::

::: solution exr:rskc-knuth-s3
A move needs three neighboring letters. In a permutation of $S_3$ these are all three letters. (K1) changes $x z y$ into $z x y$ for $x < y < z$, so it connects $1\,3\,2$ and $3\,1\,2$. (K2) changes $y x z$ into $y z x$ for $x < y < z$, so it connects $2\,1\,3$ and $2\,3\,1$. No move applies to $1\,2\,3$ or to $3\,2\,1$. So the classes are

$$ \{1\,2\,3\} , \qquad \{1\,3\,2,\ 3\,1\,2\} , \qquad \{2\,1\,3,\ 2\,3\,1\} , \qquad \{3\,2\,1\} . $$

Their insertion tableaux are $1\,2\,3$, then $1\,2 \mid 3$ for both words, then $1\,3 \mid 2$ for both words, and $1 \mid 2 \mid 3$. The class sizes $1, 2, 2, 1$ are $f^{(3)}$, $f^{(2,1)}$, $f^{(2,1)}$ and $f^{(1,1,1)}$.
:::

::: solution exr:rskc-u2
Call a sequence $\varepsilon_1, \dots, \varepsilon_m$ of signs $\pm 1$ a ballot sequence if all its partial sums are $\ge 0$. First we show that $T \mapsto (\varepsilon_1(T), \dots, \varepsilon_n(T))$ is a bijection from the standard tableaux with at most $2$ rows and $n$ cells to the ballot sequences of length $n$. The sum of the sequence is the length of row $1$ minus the length of row $2$.

Let $T$ be such a tableau. The partial sum up to $i$ is the number of entries $\le i$ in row $1$ minus the number in row $2$. Let row $2$ hold $c$ entries $\le i$. The last one lies in the cell $(2, c)$, and the entries $T(1, 1), \dots, T(1, c)$ above and left of it are smaller. So row $1$ holds at least $c$ entries $\le i$, and the partial sum is $\ge 0$. Conversely, a ballot sequence puts $i$ into row $1$ or row $2$ by its sign. The rows increase. The $c$-th entry of row $2$ comes after the $c$-th entry of row $1$, since otherwise the partial sum before it would be negative. So the columns increase, and the two maps are inverse to each other.

Now let $(P, Q)$ have the shape $(n - k, k)$, and put $d = n - 2k \ge 0$. The first $n$ steps of the path form the ballot sequence of $P$, and they end at the height $d$. After $n + m$ steps with $0 \le m \le n$, the height is

$$ d - \sum_{i > n - m} \varepsilon_i(Q) = \sum_{i \le n - m} \varepsilon_i(Q) \ge 0 . $$

At $m = n$ the height is $0$. So the path is a Dyck path with $2n$ steps. Conversely, cut a Dyck path at the middle. The first half is a ballot sequence, so it comes from one standard tableau $P$ with at most $2$ rows. Its sum $d$ is the height at the middle. The second half, read backwards with the signs changed, has the partial sums $\sum_{i \le n - m} \varepsilon_i$ given by the heights. So it is a ballot sequence with the sum $d$, and it comes from one $Q$. Both tableaux have the shape $((n + d)/2, (n - d)/2)$. This inverts the map.

By the Robinson-Schensted correspondence and conjugation, $u_2(n)$ is the sum of $(f^\lambda)^2$ over the $\lambda \vdash n$ with $\ell(\lambda) \le 2$ (@sec:rskc-gessel). This sum counts the pairs above, so it counts the Dyck paths with $2n$ steps. There are $C_n$ of them by @prop:gf-dyck-count.
:::

::: solution exr:rskc-erdos-szekeres
Replace each number by its rank among the $ab + 1$ numbers. This gives a permutation $w \in S_{ab+1}$ with the same increasing and decreasing subsequences. Let $\lambda$ be the shape of $P(w)$. By @thm:rskc-schensted, $\lambda_1$ is the greatest length of an increasing subsequence. By @thm:rskc-greene with $k = 1$, $\ell(\lambda) = \lambda'_1$ is the greatest length of a decreasing subsequence. Suppose that $\lambda_1 \le a$ and $\ell(\lambda) \le b$. Each of the $\ell(\lambda)$ rows has at most $\lambda_1$ cells, so $ab + 1 = \lvert \lambda \rvert \le \lambda_1 \ell(\lambda) \le ab$. This is false. So $\lambda_1 \ge a + 1$ or $\ell(\lambda) \ge b + 1$. This is @thm:erdos-szekeres with $r = a$ and $s = b$.

For the example, take $a$ blocks of $b$ letters:

$$ w = b\ (b - 1) \cdots 1 \ \ 2b\ (2b - 1) \cdots (b + 1) \ \ \cdots \ \ ab\ (ab - 1) \cdots ((a - 1) b + 1) . $$

Each block decreases, and each letter of a block is greater than all letters of the blocks before it. An increasing subsequence takes at most one letter from each block, so its length is at most $a$. A decreasing subsequence stays in one block, so its length is at most $b$. For $a = 2$ and $b = 3$ this is $3\,2\,1\,6\,5\,4$.
:::

::: solution exr:rskc-odd-small
There are ten involutions in $S_4$. The table gives each with its insertion tableau, the number of fixed points and the number of columns of odd length.

| $w$ | $P(w)$ | fixed points | odd columns |
| --- | --- | --- | --- |
| $1\,2\,3\,4$ | $1\,2\,3\,4$ | $4$ | $4$ |
| $1\,2\,4\,3$ | $1\,2\,3 \mid 4$ | $2$ | $2$ |
| $1\,3\,2\,4$ | $1\,2\,4 \mid 3$ | $2$ | $2$ |
| $1\,4\,3\,2$ | $1\,2 \mid 3 \mid 4$ | $2$ | $2$ |
| $2\,1\,3\,4$ | $1\,3\,4 \mid 2$ | $2$ | $2$ |
| $2\,1\,4\,3$ | $1\,3 \mid 2\,4$ | $0$ | $0$ |
| $3\,2\,1\,4$ | $1\,4 \mid 2 \mid 3$ | $2$ | $2$ |
| $3\,4\,1\,2$ | $1\,2 \mid 3\,4$ | $0$ | $0$ |
| $4\,2\,3\,1$ | $1\,3 \mid 2 \mid 4$ | $2$ | $2$ |
| $4\,3\,2\,1$ | $1 \mid 2 \mid 3 \mid 4$ | $0$ | $0$ |

For example, the shape $(2, 1, 1)$ has the columns of lengths $3$ and $1$, both odd. The shape $(2, 2)$ has two columns of length $2$. The ten tableaux are the ten standard tableaux with $4$ cells, each once.
:::

::: solution exr:rskc-tail
Let $X$ be the number of sets $S$ of $k$ places such that the letters of a random $w$ at the places of $S$ increase. If $l_n(w) \ge k$, then $X(w) \ge 1$. So $\Pr(l_n \ge k) \le \mathbb{E}\, X$. For a fixed set $S$, the $k!$ orders of the letters at $S$ are equally likely, and one of them increases. So $\mathbb{E}\, X = \binom{n}{k} / k!$. Next, $\binom{n}{k} = n (n - 1) \cdots (n - k + 1) / k! \le n^k / k!$. This gives both inequalities.

The series $e^k = \sum_{m \ge 0} k^m / m!$ has the term $k^k / k!$, so $k! \ge (k/e)^k$. Hence

$$ \Pr(l_n \ge k) \le \frac{n^k}{(k!)^2} \le \Bigl( \frac{e^2 n}{k^2} \Bigr)^k . $$

Let $k = \lceil 3\sqrt{n} \rceil$. Since $l_n$ is an integer, $\Pr(l_n \ge 3\sqrt{n}) = \Pr(l_n \ge k)$. If $k > n$, this probability is $0$. Otherwise $k^2 \ge 9n$, and the bound is at most $(e^2/9)^k$. Now $e^2 < 7.4 < 9$, and $k \to \infty$ as $n \to \infty$. So the probability tends to $0$.

The test `TestMeanLongest` in `examples/D6/rsk/rsk_test.go` computes $\Pr(l_n \ge k)$ exactly from the shapes. It checks the two inequalities for $n \le 20$ and $1 \le k \le n$.
:::

::: solution exr:rskc-u3-compute
The determinant is

$$ \det \begin{pmatrix} I_0 & I_1 & I_2 \\ I_1 & I_0 & I_1 \\ I_2 & I_1 & I_0 \end{pmatrix} = I_0^3 - 2 I_0 I_1^2 + 2 I_1^2 I_2 - I_0 I_2^2 , $$

with $I_r = I_r(2t)$ and $I_{-r} = I_r$. Expand along the first row: $I_0 (I_0^2 - I_1^2) - I_1 (I_1 I_0 - I_1 I_2) + I_2 (I_1^2 - I_0 I_2)$.

The function `UByDeterminant(3, 15)` in `examples/D6/rsk/gessel.go` multiplies the power series of the $I_r(2t)$ with exact rational coefficients, up to $t^{30}$. It takes the terms of the determinant, one for each permutation of the columns, and multiplies the coefficient of $t^{2n}$ by $(n!)^2$. The function `UByShapes(3, n)` sums $(f^\lambda)^2$ over the $\lambda \vdash n$ with $\lambda_1 \le 3$, with $f^\lambda$ from the hook length formula. The test `TestGessel` checks that the two agree for $n \le 15$. For $n = 0, 1, \dots, 15$ the values are

$$ \begin{aligned} & 1, 1, 2, 6, 23, 103, 513, 2761, 15767, 94359, 586590, \\ & 3763290, 24792705, 167078577, 1148208090, 8026793118 . \end{aligned} $$
:::

::: solution exr:rskc-lean-row
We define `rowInsert` by recursion on the row. An empty row becomes $[x]$, and no letter is bumped. For a row $y :: ys$ with $x < y$, the letter $x$ takes the place of $y$, and $y$ is bumped. If $y \le x$, then $y$ stays, and $x$ goes into $ys$. So $x$ replaces the leftmost entry that is greater than $x$, as in @sec:rskc-insertion.

The proof has two steps. The first step, `mem_rowInsert`, says that each entry of the new row is $x$ or an entry of the old row. It is an induction on the row. The second step, `rowInsert_sorted`, is also an induction on the row. If $x < y$, the new row is $x :: ys$, and $x < y \le b$ for each entry $b$ of $ys$. If $y \le x$, the new row is $y$ followed by the new tail. The new tail is weakly increasing by the induction hypothesis. By the first step, each entry of the new tail is $x$ or an entry of $ys$. Both kinds of entries are at least $y$. The tactic `omega` does the steps with inequalities.

`List.orderedInsert` of Mathlib keeps all the entries. It puts $x$ before the first entry $b$ with $x \le b$. So the length of the list grows by one. `rowInsert` keeps the length when it bumps an entry. The length grows by one only when no entry is greater than $x$. Also `orderedInsert` puts $x$ before the entries equal to $x$, but `rowInsert` puts it after them. For the row $[1, 2, 2, 5]$, `orderedInsert` of $2$ gives $[1, 2, 2, 2, 5]$. `rowInsert 2` gives the row $[1, 2, 2, 2]$, and $5$ is bumped. The file checks this case and two other cases by `rfl`.

The file below compiles with Lean 4.36.0 and uses core Lean only.

```lean
/-! D6 Chapter 6, exercise exr:rskc-lean-row: row insertion keeps a row sorted.
Core Lean only, no imports. -/

/-- Insert `x` into a weakly increasing row: it replaces the leftmost entry
greater than `x`, which is bumped, or it goes to the end of the row. -/
def rowInsert (x : Nat) : List Nat → List Nat × Option Nat
  | [] => ([x], none)
  | y :: ys =>
    if x < y then (x :: ys, some y)
    else (y :: (rowInsert x ys).1, (rowInsert x ys).2)

theorem mem_rowInsert (x : Nat) (row : List Nat) (a : Nat)
    (h : a ∈ (rowInsert x row).1) : a = x ∨ a ∈ row := by
  induction row with
  | nil => simp [rowInsert] at h; simp [h]
  | cons y ys ih =>
    by_cases hxy : x < y
    · simp [rowInsert, hxy] at h
      rcases h with h | h <;> simp [h]
    · simp [rowInsert, hxy] at h
      rcases h with h | h
      · simp [h]
      · rcases ih h with h' | h' <;> simp [h']

theorem rowInsert_sorted (x : Nat) (row : List Nat) (h : row.Pairwise (· ≤ ·)) :
    (rowInsert x row).1.Pairwise (· ≤ ·) := by
  induction row with
  | nil => simp [rowInsert]
  | cons y ys ih =>
    rw [List.pairwise_cons] at h
    by_cases hxy : x < y
    · simp only [rowInsert, ite_eq_left hxy, List.pairwise_cons]
      refine ⟨fun b hb => ?_, h.2⟩
      have := h.1 b hb
      omega
    · simp only [rowInsert, ite_eq_right hxy, List.pairwise_cons]
      refine ⟨fun b hb => ?_, ih h.2⟩
      rcases mem_rowInsert x ys b hb with hb' | hb'
      · omega
      · exact h.1 b hb'

example : rowInsert 3 [1, 2, 4, 5] = ([1, 2, 3, 5], some 4) := rfl
example : rowInsert 6 [1, 2, 4, 5] = ([1, 2, 4, 5, 6], none) := rfl
example : rowInsert 2 [1, 2, 2, 5] = ([1, 2, 2, 2], some 5) := rfl
```
:::

::: solution exr:rskc-major
Put $x = (1, q, q^2, \dots)$. Then $h_1(x) = 1 + q + q^2 + \cdots = 1/(1 - q)$, so the left side of $h_1^n = \sum_\lambda f^\lambda s_\lambda$ becomes $1/(1 - q)^n$. By @eq:qsym-schur and @eq:qsym-principal,

$$ s_\lambda(1, q, q^2, \dots) = \sum_{T \in \operatorname{SYT}(\lambda)} \frac{q^{\operatorname{comaj}(T)}}{(q)_n} = \frac{1}{(q)_n} \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{maj}(T)} , $$

where the second step is the first equality in @eq:qsym-major-hook. So

$$ \sum_{\lambda \vdash n} f^\lambda \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{maj}(T)} = \frac{(q)_n}{(1 - q)^n} = \prod_{m = 1}^{n} \frac{1 - q^m}{1 - q} = [n]! . $$

By @prop:rskc-descents, in the form of the first identity in @eq:rskc-h1n, the left side is $\sum_{w \in S_n} q^{\operatorname{maj}(w)}$. For $n = 3$ the major indices of $1\,2\,3$, $1\,3\,2$, $2\,1\,3$, $2\,3\,1$, $3\,1\,2$, $3\,2\,1$ are $0, 2, 1, 2, 1, 3$, and $1 + 2q + 2q^2 + q^3 = (1 + q)(1 + q + q^2)$. The test `TestMajor` checks the formula for $n \le 7$.
:::

::: solution exr:rskc-odd-columns
For a partition $\lambda$ put $o(\lambda) = \lambda_1 - \lambda_2 + \lambda_3 - \lambda_4 + \cdots$. Column $c$ has the length $\lambda'_c$, and it contributes $1 - 1 + 1 - \cdots$ with $\lambda'_c$ terms, since its cells lie in the rows $1, \dots, \lambda'_c$. This is $1$ if $\lambda'_c$ is odd and $0$ if it is even. So $o(\lambda)$ is the number of columns of odd length.

Let $g$ be the growth diagram of $w$. Since $w = w^{-1}$, step 2 of the proof of @thm:rskc-symmetry gives $g(j, i) = g(i, j)$ for all corners. We show by induction on $i$ that $o(g(i, i))$ is the number of fixed points among $1, \dots, i$. For $i = 0$ both are $0$. Look at the square $(i, i)$. Its corners are $\nu = g(i - 1, i - 1)$, $\mu = g(i - 1, i)$, $\kappa = g(i, i - 1)$ and $\lambda = g(i, i)$, and $\mu = \kappa$ by the symmetry.

1. If the square holds an X, that is, $w_i = i$, then rule 1 adds one cell in row $1$. So $o(\lambda) = o(\nu) + 1$.
2. If it holds no X and $\mu = \nu$, then rule 2 gives $\lambda = \kappa = \nu$.
3. If it holds no X and $\mu \ne \nu$, then rule 4 applies, since $\mu = \kappa$. The cell of $\mu$ that is not in $\nu$ lies in some row $r$, and $\lambda$ has one more cell in row $r + 1$. So $\lambda$ is $\nu$ with one cell in row $r$ and one in row $r + 1$. These two cells change $o$ by $(-1)^{r+1} + (-1)^{r} = 0$, so $o(\lambda) = o(\nu)$.

This completes the induction. At $i = n$, $g(n, n)$ is the shape of $P(w)$, and $o$ of this shape is the number $k$ of fixed points. For example, the involution $2\,1$ has the diagonal corners $\varnothing$, $\varnothing$ and $11$, and $o(11) = 0$. The test `TestInvolutions` checks the statement for $n \le 9$.
:::

::: solution exr:rskc-even-columns
Let $A$ be a symmetric matrix with entries in $\mathbb{N}$ and finitely many nonzero entries, and let $P = Q$ be its tableaux. We show that $o(\operatorname{sh} P) = \operatorname{tr} A$, where $o$ counts the columns of odd length as in @exr:rskc-odd-columns.

Use the notation of step 3 of the proof of @thm:rskc-symmetry. The array of $A$ has the columns $(i_k, j_k)$, and $\sigma = \operatorname{std}(j_1 \cdots j_N)$. That step shows that the array of $A^{\mathsf{T}}$ has the bottom line with the standardization $\sigma^{-1}$. Since $A^{\mathsf{T}} = A$, the two arrays are equal, so $\sigma^{-1} = \sigma$, and $\sigma$ is an involution. By @lem:rskc-standardize, $P(\sigma)$ has the same cells as $P(A)$. By @exr:rskc-odd-columns, $o(\operatorname{sh} P)$ is the number of fixed points of $\sigma$.

It remains to count these fixed points. The column $k$ of the array is placed by the same step at the place $\sigma_k$ of the array of $A^{\mathsf{T}}$, as the column $(j_k, i_k)$. For $A^{\mathsf{T}} = A$, the place $\sigma_k$ of the array of $A$ holds this column. So $\sigma_k = k$ implies $i_k = j_k$. Conversely, let $i_k = j_k = m$. The columns before $k$ are the columns $(i, j)$ with $i < m$, and the columns $(m, j)$ with $j < m$. Let $e$ be the number of the columns $(m, m)$ before $k$. Then $k - 1 = \sum_{i < m} r_i + \sum_{j < m} a_{mj} + e$, with the row sums $r_i$. The standardization gives $k$ the number of the letters $j_l < m$, plus the number of places $l \le k$ with $j_l = m$. The letters $j_l < m$ number $\sum_{j < m} c_j$, with the column sums $c_j = r_j$. The places $l \le k$ with $j_l = m$ are the columns $(i, m)$ with $i < m$, and the columns $(m, m)$ up to $k$. So they number $\sum_{i < m} a_{im} + e + 1$. Since $a_{im} = a_{mi}$, this gives

$$ \sigma_k = \sum_{j < m} r_j + \sum_{i < m} a_{mi} + e + 1 = k . $$

So the fixed points of $\sigma$ are the $k$ with $i_k = j_k$, and there are $\operatorname{tr} A$ of them. This proves $o(\operatorname{sh} P) = \operatorname{tr} A$.

Now repeat the proof of @cor:rskc-schur-sum with the symmetric matrices with zero diagonal. By the claim, $A \mapsto P$ is a bijection from these matrices to the semistandard tableaux whose shapes have no column of odd length. The weight of $A$ is $\prod_{i < j} (x_i x_j)^{a_{ij}}$. Summing over all $a_{ij} \ge 0$ with $i < j$ gives the product $\prod_{i < j} (1 - x_i x_j)^{-1}$.

In two variables both sides are $\sum_{k \ge 0} (x_1 x_2)^k$. On the left, the shapes with more than two rows give $0$, and the other shapes with even columns are the $(k, k)$, with $s_{(k,k)}(x_1, x_2) = (x_1 x_2)^k$. The test `TestSymmetricTrace` checks $P = Q$ and $o(\operatorname{sh} P) = \operatorname{tr} A$ for $3000$ random symmetric matrices of size at most $4 \times 4$ with entries at most $3$.
:::

::: solution exr:rskc-greedy
The insertion of $2\,3\,6\,1\,4\,5$ gives $P = 1\,3\,4\,5 \mid 2\,6$, of shape $(4, 2)$. By @thm:rskc-greene, $a_1(w) = 4$ and $a_2(w) = 6$.

An increasing subsequence of length $4$ cannot contain $6$: the only letters after $6$ are $1, 4, 5$, and before $6$ stand $2, 3$. With $6$ the longest are $2\,3\,6$. Without $6$, the letters $2, 3, 1, 4, 5$ remain. An increasing subsequence of length $4$ omits one of them. It must omit $1$, since $2$ and $3$ stand before $1$. So $2\,3\,4\,5$ is the only one. Its complement is $6\,1$, which decreases. So an increasing subsequence disjoint from $2\,3\,4\,5$ has at most one letter, and the pair covers at most $5$ places. On the other hand, $2\,3\,6$ and $1\,4\,5$ cover all $6$ places.

The test `TestGreenePairs` checks that for $n \le 5$ every permutation has such a pair with a member of length $a_1$. For $n = 6$ it finds exactly two permutations without one, $2\,3\,6\,1\,4\,5$ and $4\,1\,2\,5\,6\,3$.
:::

::: solution exr:rskc-descent-pairs
By @thm:rskc-robinson-schensted, $w \mapsto (P(w), Q(w))$ is a bijection from $S_n$ to the pairs of standard tableaux of one shape $\lambda \vdash n$. By @prop:rskc-descents, $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$. By @sec:rskc-symmetry, $\operatorname{Des}(w^{-1}) = \operatorname{Des}(P(w))$. So the number of $w$ is

$$ \sum_{\lambda \vdash n} N_\lambda(\beta)\, N_\lambda(\alpha) , $$

where $N_\lambda(\gamma)$ is the number of $T \in \operatorname{SYT}(\lambda)$ with $\operatorname{Des}(T) = D(\gamma)$. By part 4 of @prop:qsym-ribbon, $N_\lambda(\gamma) = \langle r_\gamma, s_\lambda \rangle$. The $s_\lambda$ with $\lambda \vdash n$ form an orthonormal basis (@cor:schf-orthonormal), so $r_\alpha = \sum_\lambda N_\lambda(\alpha)\, s_\lambda$, and

$$ \langle r_\alpha, r_\beta \rangle = \sum_{\lambda \vdash n} N_\lambda(\alpha)\, N_\lambda(\beta) . $$

For $n = 3$ and $\alpha = \beta = (1, 2)$, $D(\alpha) = \{1\}$. The permutations with $\operatorname{Des}(w) = \{1\}$ are $2\,1\,3$ and $3\,1\,2$. The inverse of $2\,1\,3$ is $2\,1\,3$, with the descent set $\{1\}$. The inverse of $3\,1\,2$ is $2\,3\,1$, with the descent set $\{2\}$. So the count is $1$. On the other side, only $1\,3 \mid 2$ has the descent set $\{1\}$, so $N_{(2,1)}(\alpha) = 1$ and $N_\lambda(\alpha) = 0$ for the other $\lambda$. So $r_{(1,2)} = s_{(2,1)}$ and $\langle r_\alpha, r_\beta \rangle = 1$. The test `TestDescentPairs` checks the sum over $\lambda$ for $n \le 6$ and all pairs of sets.
:::

::: solution exr:rskc-column-word
Let $T$ have the columns $1, \dots, q$, and let $T_c$ be the tableau of the cells of $T$ in the columns $1, \dots, c$. We show by induction on $c$ that the insertion of the first $c$ columns of $\operatorname{col}(T)$ gives $T_c$. For $c = 0$ both are empty.

Let column $c$ have the length $m$ and the entries $y_1 < y_2 < \dots < y_m$ from the top, so $y_r = T(r, c)$. The word inserts $y_m, y_{m-1}, \dots, y_1$ into $T_{c-1}$. We claim: after the insertion of $y_m, \dots, y_s$, the tableau is $T_{c-1}$ together with the entries $y_s, \dots, y_m$ in the cells $(1, c), \dots, (m - s + 1, c)$. For $s = m + 1$ this is $T_{c-1}$. Insert $y_{s-1}$. In row $1$ the entries in the columns left of $c$ are $T(1, j) \le T(1, c) = y_1 \le y_{s-1}$. So $y_{s-1}$ bumps the entry $y_s$ in $(1, c)$, or it goes into $(1, c)$ if $s = m + 1$. In the same way, the letter $y_{s+r-2}$ enters row $r$ for $r \ge 2$. The entries of row $r$ left of $c$ are at most $T(r, c) = y_r \le y_{s+r-2}$. So the letter bumps $y_{s+r-1}$ from $(r, c)$, or it goes into this cell if it is empty. The last step puts $y_m$ into $(m - s + 2, c)$. This proves the claim. For $s = 1$ it gives $T_c$, since row $r$ of $T_{c-1}$ has exactly $c - 1$ cells for $r \le m$. So $P(\operatorname{col}(T)) = T_q = T$.

By part 2 of @prop:rskc-knuth-word, $\operatorname{col}(T) \equiv w(P(\operatorname{col}(T))) = w(T)$.

For $T = 1\,2 \mid 3\,4$, $\operatorname{col}(T) = 3\,1\,4\,2$ and $w(T) = 3\,4\,1\,2$. In $3\,1\,4\,2$ the letters $3\,1\,4$ in the places $1, 2, 3$ have the form $y x z$ with $x = 1 < y = 3 \le z = 4$. So (K2) changes them into $y z x = 3\,4\,1$, and $3\,1\,4\,2 \equiv 3\,4\,1\,2$ in one move. The test `TestColumnWord` checks $P(\operatorname{col}(T)) = T$ for the insertion tableaux of $3000$ random words of length at most $12$ in the letters $1, \dots, 5$.
:::
