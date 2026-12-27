---
title: Inner and matrix products
---

Every algorithm of this volume is built from inner products. Elimination updates entries by inner products, and so do substitution, Householder reflections and the matrix-vector products of the Krylov methods. So the error of one inner product is the first thing to know.

## Inner products

A2 proved the bound for an inner product summed from left to right (@prop:nla-dot). The order of the sum matters for the constants, and the proof below follows each term.

::: proposition prop:bks-dot-order (Inner products in any order) {lean="none: the order of the additions is a binary tree that the text leaves informal, and the rounding model is an assumption about the hardware, as in A2"}
Let $x, y \in \mathbb{R}^n$ hold numbers of $F$ with $nu < 1$, and let $\hat{s}$ be $s = x^{\mathsf T} y$ computed under the standard model with the products added in any order. Then
$$ \hat{s} = \sum_{i = 1}^{n} x_i y_i (1 + \theta^{(i)}) , \qquad \lvert \theta^{(i)} \rvert \le \gamma_{1 + a_i} , $$ {#eq:bks-dot-order}
where $a_i$ is the number of additions that the term $x_i y_i$ passes through. So $\lvert \hat{s} - s \rvert \le \gamma_n \lvert x \rvert^{\mathsf T} \lvert y \rvert$ in every order, and $\lvert \hat{s} - s \rvert \le \gamma_{\lceil \log_2 n \rceil + 1} \lvert x \rvert^{\mathsf T} \lvert y \rvert$ when the sum goes by pairs.
:::

::: proof
The computed product is $x_i y_i (1 + \delta)$. Each addition multiplies its result, and so every term in it, by a factor $1 + \delta$. So the term $x_i y_i$ reaches $\hat{s}$ with $1 + a_i$ factors, and @lem:bks-gamma-rules gives @eq:bks-dot-order. A sum of $n$ terms has $n - 1$ additions, so $a_i \le n - 1$. In a sum by pairs each term passes through at most $\lceil \log_2 n \rceil$ additions, as in @prop:flp-pairwise. The bounds on $\lvert \hat{s} - s \rvert$ follow from the triangle inequality and $\gamma_k \le \gamma_n$ for $k \le n$.
:::

From left to right the first two terms pass through $n - 1$ additions and the last one through 1. So it pays to add the small terms first. Another choice splits the sum into blocks of $b$ terms. Then each term passes through at most $b - 1 + n/b - 1$ additions, which is about $2 \sqrt n$ for $b = \sqrt n$. With an FMA a step $s \leftarrow \operatorname{fl}(x_i y_i + s)$ makes one rounding instead of two. The same proof then gives one factor fewer for every term except the first.

The bound $\gamma_n$ is a worst case. Each rounding error has a sign, and the errors of many roundings partly cancel. @fig:bks-dot-error shows inner products of random numbers in single precision. The test `TestDotError` measures the relative error $1.35u$ for $n = 10$, $13.1u$ for $n = 10^4$ and $2.44 \cdot 10^3 u$ for $n = 10^6$. The last is $2.44 \sqrt n \, u$ and $400$ times less than $nu$. @sec:bks-precision explains the rate $\sqrt n$.

::: figure fig:bks-dot-error {fig=c3-bks-dot-error width=0.95}
The relative error of the inner product of two vectors of length $n$ with entries uniform on $[0, 1]$, in single precision, with $u = 2^{-24}$. From left to right the error follows the line $\sqrt n \, u$ and rises above it near $n = 10^6$, far below the bound $nu$. The sum by pairs stays below $2u$ for every $n$.
:::

## Matrix products

A product $C = AB$ with $A$ of size $m \times n$ and $B$ of size $n \times p$ consists of $mp$ inner products of length $n$. The usual orders of the loops, and the blocked forms that fast libraries use, all compute each $c_{ij}$ as a sum of the $n$ products $a_{ik} b_{kj}$ in some order. So the next theorem holds for all of them.

::: theorem thm:bks-matmul (Error of a matrix product) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Let $A$ and $B$ hold numbers of $F$, with $nu < 1$, and let $\hat{C}$ be computed by any algorithm that forms each entry of $C = AB$ as a sum of the products $a_{ik} b_{kj}$ under the standard model. Then
$$ \lvert C - \hat{C} \rvert \le \gamma_n \lvert A \rvert \, \lvert B \rvert . $$ {#eq:bks-matmul}
In the 1-norm, the $\infty$-norm and the Frobenius norm, $\lVert C - \hat{C} \rVert \le \gamma_n \lVert A \rVert \, \lVert B \rVert$.
:::

::: proof
The entry $\hat{c}_{ij}$ is the inner product of row $i$ of $A$ and column $j$ of $B$, computed in some order. By @prop:bks-dot-order, $\lvert c_{ij} - \hat{c}_{ij} \rvert \le \gamma_n \sum_k \lvert a_{ik} \rvert \lvert b_{kj} \rvert = \gamma_n (\lvert A \rvert \, \lvert B \rvert)_{ij}$. This is @eq:bks-matmul. For the three norms, $\lVert M \rVert = \lVert\, \lvert M \rvert \,\rVert$ for every matrix $M$, and $\lvert M \rvert \le \lvert N \rvert$ gives $\lVert M \rVert \le \lVert N \rVert$. So $\lVert C - \hat{C} \rVert \le \gamma_n \lVert\, \lvert A \rvert \, \lvert B \rvert \,\rVert \le \gamma_n \lVert A \rVert \, \lVert B \rVert$, since these norms are consistent.
:::

The bound is componentwise, which is the strongest form. It says that each entry has a small error relative to $(\lvert A \rvert \, \lvert B \rvert)_{ij}$, not relative to $\lvert c_{ij} \rvert$. When the products cancel, $\lvert c_{ij} \rvert$ can be far below $(\lvert A \rvert \, \lvert B \rvert)_{ij}$, and then $\hat{c}_{ij}$ can have a large relative error. No algorithm that forms the products and adds them can avoid this. @fig:bks-matmul measures the ratio for random matrices.

::: figure fig:bks-matmul {fig=c3-bks-matmul width=0.95}
The largest and the mean of $\lvert c_{ij} - \hat{c}_{ij} \rvert / (\lvert A \rvert \, \lvert B \rvert)_{ij}$ over the entries of a product of random $n \times n$ matrices with entries uniform on $[-1, 1]$, in single precision. The largest stays between $u$ and $4u$, and the mean near $u/3$, while the bound $\gamma_n$ of @thm:bks-matmul grows to $256 u$.
:::

The test `TestMatmul` gives the largest ratios $1.24u$, $1.98u$, $2.58u$ and $3.83u$ for $n = 8$, 32, 128 and 256. In this example the bound $\gamma_n$ is too large by a factor of 6 to 70.

## Strassen's method

A2 proved Strassen's identity (@prop:tp-strassen), which multiplies $2 \times 2$ block matrices with seven block products instead of eight. Applied recursively, it multiplies $n \times n$ matrices with $O(n^{\log_2 7}) \approx O(n^{2.81})$ operations [@strassen1969]. In practice the recursion stops at blocks of an order $n_0$, which are multiplied in the classical way. The method forms sums such as $A_{11} + A_{22}$ before it multiplies. So an entry of $\hat{C}$ is no longer a sum of the products $a_{ik} b_{kj}$, and @thm:bks-matmul does not apply. The best known bound is normwise in the largest entry, $\lVert M \rVert_{\max} = \max_{i, j} \lvert m_{ij} \rvert$.

::: proposition prop:bks-strassen (Error of Strassen's method) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Let $n = 2^k$ and let $\hat{C}$ be the product $AB$ of $n \times n$ matrices computed by Strassen's method with the classical method for the blocks of order $n_0 = 2^r$. Then
$$ \lVert C - \hat{C} \rVert_{\max} \le \Bigl[ \Bigl( \frac{n}{n_0} \Bigr)^{\log_2 12} (n_0^2 + 5 n_0) - 5n \Bigr] u \, \lVert A \rVert_{\max} \lVert B \rVert_{\max} + O(u^2) . $$ {#eq:bks-strassen}
:::

For $n_0 = n$ the bracket is $n^2$, which is the bound $n \gamma_n \approx n^2 u$ that @thm:bks-matmul gives in this norm. Each further level of the recursion multiplies the bound by about 3 to 4, and it saves one block product in eight. The proof follows the error through one level of the recursion and solves the recurrence [@higham2002, Theorem 23.2]. @exr:bks-strassen-error asks for it. The bound has no componentwise form, and @fig:bks-strassen shows that the growth with the depth of the recursion is real, though much slower than the bound.

::: figure fig:bks-strassen {fig=c3-bks-strassen width=0.95}
The error $\lVert C - \hat{C} \rVert_{\max} / (u \lVert A \rVert_{\max} \lVert B \rVert_{\max})$ of Strassen's method for random matrices of order 256 in single precision, against the number of levels of recursion. The depth 0 is the classical method. The bound @eq:bks-strassen (dashed) rises by about 3 powers of ten, the observed error by about 1.
:::

The test `TestStrassen` finds the errors $1.16 \cdot 10^3$ at the depth 0 and $2.25 \cdot 10^4$ at the depth 6, in units of $u \lVert A \rVert_{\max} \lVert B \rVert_{\max}$, against the bounds $6.55 \cdot 10^4$ and $1.07 \cdot 10^8$. So in this test the error grows by a factor of 19 while the number of scalar multiplications falls by a factor of $(8/7)^6 \approx 2.2$. With the block additions counted, the total number of flops falls by a factor of about 1.4. Strassen's method is stable in the normwise sense but not in the componentwise sense. Libraries use it only when this is acceptable.

::: check chk:bks-products
1. In a sum of $n = 8$ terms from left to right, how many additions does each term pass through? What is the constant for the last term?
2. For $A = \begin{bmatrix} 1 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} 1 \\ -1 + 10^{-8} \end{bmatrix}$, compute $\lvert A \rvert \, \lvert B \rvert$ and $AB$. What relative error of $\hat{c}_{11}$ does @eq:bks-matmul allow in double precision?
3. For $n = 256$ and $n_0 = 32$, evaluate the bracket of @eq:bks-strassen.
:::
