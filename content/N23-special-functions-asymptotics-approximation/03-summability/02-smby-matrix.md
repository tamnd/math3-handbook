---
title: Methods given by a matrix
---

## Rules and matrices

The Cesàro mean $\sigma_n$ is a combination of $s_0, \dots, s_n$ with the coefficients $\frac{1}{n + 1}$. We now allow every table of coefficients. A method acts on the *sequence* $(s_n)$. We say that it sums the *series* $\sum a_n$ if it sums the sequence of the partial sums $s_n = a_0 + \dots + a_n$. We always write $a_n$ with one index for the terms of a series, and $a_{nk}$ with two indices for the entries of a matrix.

::: definition def:smby-method (Summability method) {lean="none: Mathlib has no summability methods for divergent series"}
A **summability method** is a rule $M$ that gives a number $s = M\text{-}\lim s_n$ to each sequence of a certain set of complex sequences, its *domain*. A sequence in the domain is *summable* by $M$ to $s$. A **regular summability method** is one with every convergent sequence in its domain, such that $M\text{-}\lim s_n = \lim s_n$ for each of them.

Let $A = (a_{nk})_{n, k \ge 0}$ be an infinite matrix of complex numbers. The method of $A$ sums $(s_k)$ to $s$ if the series
$$ t_n = \sum_{k=0}^{\infty} a_{nk} s_k $$ {#eq:smby-transform}
converges for each $n \ge 0$, and $t_n \to s$ as $n \to \infty$. We call $A$ *regular* if its method is regular.
:::

A method of this kind is linear, because sums and limits are linear. The matrix of the Cesàro means has $a_{nk} = \frac{1}{n + 1}$ for $k \le n$ and $a_{nk} = 0$ for $k > n$. Such a matrix with zeros above the diagonal is *triangular*, and then @eq:smby-transform is a finite sum.

::: theorem thm:smby-silverman-toeplitz (Silverman-Toeplitz theorem) {lean="none: Mathlib has the Banach-Steinhaus theorem, but no summability methods"}
The complex matrix $A = (a_{nk})$ is regular if and only if these three conditions hold.

1. There is a number $C$ with $\sum_{k=0}^{\infty} |a_{nk}| \le C$ for every $n \ge 0$.
2. For each $k$, $a_{nk} \to 0$ as $n \to \infty$.
3. $\sum_{k=0}^{\infty} a_{nk} \to 1$ as $n \to \infty$.
:::

::: proof
*The conditions are sufficient.* Let $s_k \to s$, and let $H$ be a bound of $|s_k - s|$. The series $\sum_k a_{nk} s_k$ converges absolutely by condition 1, because $(s_k)$ is bounded. We write
$$ t_n - s = \sum_{k=0}^{\infty} a_{nk} (s_k - s) + s \Big( \sum_{k=0}^{\infty} a_{nk} - 1 \Big) . $$ {#eq:smby-split}
The last part tends to 0 by condition 3. For the first part let $\varepsilon > 0$, and choose $K$ with $|s_k - s| \le \varepsilon$ for $k \ge K$. Then
$$ \Big| \sum_{k=0}^{\infty} a_{nk} (s_k - s) \Big| \le H \sum_{k < K} |a_{nk}| + \varepsilon \sum_{k \ge K} |a_{nk}| \le H \sum_{k < K} |a_{nk}| + C \varepsilon . $$
The sum over $k < K$ has a fixed number of terms, and each tends to 0 by condition 2. So the left side is at most $2 C \varepsilon + \varepsilon$ for large $n$. Hence $t_n \to s$.

*Conditions 2 and 3 are necessary.* Let $A$ be regular. The sequence with $1$ in place $k$ and $0$ elsewhere tends to 0, and its transform is $t_n = a_{nk}$. This is condition 2. The sequence with $s_k = 1$ for all $k$ gives $t_n = \sum_k a_{nk}$, which must exist and tend to 1. This is condition 3.

*Condition 1 is necessary.* Let $c$ be the space of all convergent complex sequences with the norm $\lVert x \rVert = \sup_k |x_k|$. It is a Banach space, since a uniform limit of convergent sequences converges. We use the [[banach-steinhaus-theorem]] (@thm:omap-banach-steinhaus) twice.

First fix $n$. For $K \ge 0$ let $T_{n,K} x = \sum_{k \le K} a_{nk} x_k$ for $x \in c$. This functional has the norm $\sum_{k \le K} |a_{nk}|$. It is at most this number by the triangle inequality. For the other direction take $x_k = \overline{a_{nk}} / |a_{nk}|$ if $k \le K$ and $a_{nk} \ne 0$, and $x_k = 0$ for all other $k$. This sequence ends with zeros, so it is in $c$. Its norm is at most 1, and $T_{n,K} x = \sum_{k \le K} |a_{nk}|$. Since $A$ is regular, $T_{n,K} x$ converges for each $x \in c$ as $K \to \infty$. By the theorem of Banach and Steinhaus the norms are bounded in $K$, so $\sum_k |a_{nk}| < \infty$.

Now let $T_n x = \sum_{k=0}^{\infty} a_{nk} x_k$, the limit of the $T_{n,K} x$. Then $|T_n x| \le \lVert x \rVert \sum_k |a_{nk}|$, and the test sequences above show that $\lVert T_n \rVert \ge \sum_{k \le K} |a_{nk}|$ for each $K$. So $\lVert T_n \rVert = \sum_k |a_{nk}|$. Since $A$ is regular, $T_n x = t_n$ converges for each $x \in c$ as $n \to \infty$. The theorem of Banach and Steinhaus gives $\sup_{n \ge 0} \lVert T_n \rVert < \infty$, and this is condition 1 for all rows, the first ones too.
:::

This result is the **Silverman-Toeplitz theorem**. The first half is elementary, and we use it many times. It has a variant for null sequences, which we also need: if conditions 1 and 2 hold and $s_k \to 0$, then $t_n \to 0$. This is the same proof with $s = 0$ in @eq:smby-split, and condition 3 is not used.

::: example ex:smby-three-matrices (Row sums of three matrices)
@fig:smby-matrix shows the first rows of three triangular matrices.

(a) The matrix of the Cesàro means. The absolute row sums are 1, the row sums are 1, and the entries in column $k$ are $\frac{1}{n + 1} \to 0$. It is regular.

(b) The matrix with $a_{nk} = 2^{-n} \binom nk$. The entries are $\ge 0$ and the row sums are $2^{-n} (1 + 1)^n = 1$. In column $k$ we have $2^{-n} \binom nk \le 2^{-n} n^k \to 0$. It is regular, and it is the matrix of Euler's means in @sec:smby-euler.

(c) The matrix of $t_n = (n + 1) s_n - n s_{n-1}$. The row sums are $(n + 1) - n = 1$, and each column has only two entries that are not 0. So conditions 2 and 3 hold. But the absolute row sums are $2n + 1$, and they are not bounded. The matrix is not regular. In fact it sends the null sequence $s_k = \frac{(-1)^k}{k + 1}$ to $t_0 = 1$ and $t_n = 2 (-1)^n$ for $n \ge 1$, which does not converge.
:::

::: figure fig:smby-matrix {fig=n23-smby-matrix width=1}
The rows $n = 0, \dots, 9$ of three triangular matrices, with $n$ downward and $k$ to the right. The shade of a square is $|a_{nk}|$ divided by the largest absolute value in its row. (a) The Cesàro means spread the weight over all $s_k$ with $k \le n$. (b) The weights $2^{-n} \binom nk$ move to the right around $k = \frac n2$. (c) The matrix of $(n + 1) s_n - n s_{n-1}$ is not regular, because its entries grow. The picture does not show this, since each row has its own scale.
:::

## What a regular matrix cannot do

Can one regular matrix sum all bounded sequences? Then no other method would be needed for them. The answer is no, and it does not help to choose the matrix well.

::: theorem thm:smby-steinhaus (Steinhaus's theorem) {lean="none: Mathlib has no summability methods for divergent series"}
For each regular matrix $A$ there is a sequence of zeros and ones that the method of $A$ does not sum.
:::

::: proof
We build the sequence in blocks. In each step the weight of a certain row lies almost completely on one new block.

Let $k_0 = -1$. For $j = 1, 2, \dots$ we choose a row $n_j > n_{j-1}$ (with $n_0 = 0$) and then an index $k_j > k_{j-1}$ such that
$$ \sum_{k \le k_{j-1}} |a_{n_j k}| \le \frac18 , \qquad \Big| \sum_{k=0}^{\infty} a_{n_j k} - 1 \Big| \le \frac18 , \qquad \sum_{k > k_j} |a_{n_j k}| \le \frac18 . $$
The first two are possible for all large $n_j$, by conditions 2 and 3 of @thm:smby-silverman-toeplitz. The third holds for all large $k_j$, because the row is absolutely summable by condition 1.

For $k_{j-1} < k \le k_j$ let $s_k = 1$ if $j$ is odd, and $s_k = 0$ if $j$ is even. All transforms $t_n$ exist, because $(s_k)$ is bounded.

Let $j$ be odd. The number $1 - s_k$ is 0 on block $j$, and it is 0 or 1 elsewhere. So
$$ | t_{n_j} - 1 | \le \Big| \sum_{k=0}^{\infty} a_{n_j k} - 1 \Big| + \Big| \sum_{k=0}^{\infty} a_{n_j k} (1 - s_k) \Big| \le \frac18 + \frac18 + \frac18 = \frac38 . $$
Let $j$ be even. Then $s_k = 0$ on block $j$, and $|t_{n_j}| \le \frac18 + \frac18 = \frac14$. So infinitely many $t_n$ lie in the disc $|t| \le \frac14$, and infinitely many in the disc $|t - 1| \le \frac38$. These discs have a distance of $\frac38$, and $(t_n)$ does not converge.
:::

A regular method can also not make a bounded sequence jump out of its range, if all weights are $\ge 0$. For the Cesàro means this is clear. For a general matrix the row sums need not be 1, and the statement is about the limits.

::: proposition prop:smby-core (The limits stay between lim inf and lim sup) {lean="none: Mathlib has no summability methods for divergent series"}
Let $A$ be a regular matrix with $a_{nk} \ge 0$ for all $n, k$. For each bounded real sequence $(s_k)$,
$$ \liminf_{k \to \infty} s_k \le \liminf_{n \to \infty} t_n \le \limsup_{n \to \infty} t_n \le \limsup_{k \to \infty} s_k . $$ {#eq:smby-core}
:::

::: proof
Let $L = \limsup s_k$, let $|s_k| \le H$, and let $\varepsilon > 0$. There is a $K$ with $s_k \le L + \varepsilon$ for $k \ge K$. For $k < K$ we have $s_k \le (L + \varepsilon) + 2H$, since $|L| \le H$. The weights are $\ge 0$, so
$$ t_n \le (L + \varepsilon) \sum_{k=0}^{\infty} a_{nk} + 2H \sum_{k < K} a_{nk} . $$
As $n \to \infty$, the right side tends to $L + \varepsilon$ by conditions 3 and 2. So $\limsup t_n \le L + \varepsilon$ for each $\varepsilon > 0$, and this is the last inequality. The first inequality is the last one for the sequence $(-s_k)$. The middle inequality is always true.
:::

::: example ex:smby-core (Weights with a sign can leave the range)
The matrix of $t_n = 2 s_n - s_{n-1}$ (with $t_0 = s_0$) is regular: the absolute row sums are at most 3, and the row sums are 1. For $s_k = (-1)^k$ it gives $t_n = 3 (-1)^n$ for $n \ge 1$. So the condition $a_{nk} \ge 0$ in @prop:smby-core is needed.
:::

Some methods use a continuous parameter in place of the index $n$. Abel's method takes the limit $x \to 1-$ of $\sum_k (1 - x) x^k s_k$. The sufficient half of @thm:smby-silverman-toeplitz covers them: a limit as $x \to 1-$ exists if it exists along each sequence $x_n \to 1$ in $(0, 1)$, and then $a_{nk} = (1 - x_n) x_n^k$ is a matrix.

::: check chk:smby-matrix
1. For which numbers $c \in \mathbb{C}$ is the matrix of $t_n = c s_n + (1 - c) s_{n+1}$ regular?
2. Which of the three conditions fail for the matrix of $t_n = s_n + s_0$? Find a convergent sequence that shows each failure.
3. In the proof of @thm:smby-steinhaus for the Cesàro means, how long must the block $j$ be compared with all blocks before it?
:::
