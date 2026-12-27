---
title: The symmetric tridiagonal problem
---

A symmetric matrix reduces to a symmetric [[tridiagonal-matrix|tridiagonal]] $T$ in $4 n^{3} / 3$ flops (@thm:qra-hessenberg-reduction). Its eigenvalues are real and its eigenvectors orthogonal. This section gives three ways to finish: the QR step, bisection, and divide and conquer.

## The implicit symmetric QR step

Let $T$ have the diagonal $a_1, \dots, a_n$ and the off-diagonal $b_1, \dots, b_{n - 1}$. The step of @sec:qra-step with the Wilkinson shift $\mu$ (@eq:evc-wilkinson-shift) stays tridiagonal and costs $O(n)$ flops (@prop:qra-step-cost). It runs implicitly: the first rotation comes from $(a_1 - \mu, b_1)$, and the rest chase a bulge.

::: algorithm alg:qra-symmetric-qr (Symmetric QR with the Wilkinson shift)
1. $m \leftarrow n$; while $m > 1$:
2. $\quad$ find the largest $l \le m$ with $l = 1$ or $\lvert b_{l - 1} \rvert \le u (\lvert a_{l - 1} \rvert + \lvert a_l \rvert)$, and set that $b_{l - 1} \leftarrow 0$
3. $\quad$ if $l = m$: accept $a_m$, $m \leftarrow m - 1$, and go to step 1
4. $\quad \mu \leftarrow$ the Wilkinson shift of the block with rows $(a_{m - 1}, b_{m - 1})$ and $(b_{m - 1}, a_m)$
5. $\quad x \leftarrow a_l - \mu$, $z \leftarrow b_l$
6. $\quad$ for $k = l, \dots, m - 1$: find the rotation $G_k$ in the coordinates $k, k + 1$ that zeroes $z$ against $x$; $T \leftarrow G_k^{\mathsf T} T G_k$; if $k < m - 1$, then $x \leftarrow b_k$ and $z \leftarrow t_{k + 2, k}$, the bulge
7. return $a_1, \dots, a_n$
:::

`SymmetricQR` in `examples/C3/hqr/` follows the algorithm. On the Laplacian of order 100 it takes 210 steps, about two for each eigenvalue, and the largest error is $1.0 \cdot 10^{-14}$. The Francis algorithm gives $2.2 \cdot 10^{-14}$ on the same matrix. The eigenvalues without the vectors cost $O(n^{2})$ flops after the reduction. Accumulating the rotations for the eigenvectors raises the total to about $9 n^{3}$ [@golubvanloan2013, Section 8.3].

## Bisection

C1 counted the eigenvalues of $T$ below $x$ by the signs of a [[sturm-sequence|Sturm sequence]] (@thm:evc-sturm-count). Each count costs $O(n)$ flops. Bisection on the count finds the $k$th eigenvalue to any accuracy, about one bit per count. This is the method of choice for a few eigenvalues, or for those in an interval. Inverse iteration then gives their eigenvectors.

## Divide and conquer

The **divide and conquer eigenvalue method** of Cuppen splits the tridiagonal problem in two halves [@cuppen1981]. Let $m = \lfloor n / 2 \rfloor$, $\beta = b_m$ and $v = e_m + e_{m + 1}$. Then
$$ T = \begin{pmatrix} T_1' & 0 \\ 0 & T_2' \end{pmatrix} + \beta v v^{\mathsf T} , $$ {#eq:qra-dc-split}
where $T_1'$ is the leading block of order $m$ with $\beta$ taken from its last diagonal entry, and $T_2'$ the trailing block with $\beta$ taken from its first. Solve the halves, $T_i' = Q_i D_i Q_i^{\mathsf T}$. With $Q = \operatorname{diag}(Q_1, Q_2)$ and $D = \operatorname{diag}(D_1, D_2)$,
$$ T = Q (D + \beta z z^{\mathsf T}) Q^{\mathsf T} , \qquad z = Q^{\mathsf T} v . $$ {#eq:qra-dc-merge}
The vector $z$ holds the last row of $Q_1$ and the first row of $Q_2$. What remains is a diagonal matrix plus a rank-one matrix.

::: definition def:qra-secular (Secular equation)
Let $D = \operatorname{diag}(d_1, \dots, d_n)$, $z \in \mathbb{R}^n$ and $\rho \ne 0$. The **secular function** of $D + \rho z z^{\mathsf T}$ is
$$ f(\lambda) = 1 + \rho \sum_{i = 1}^{n} \frac{z_i^{2}}{d_i - \lambda} , $$ {#eq:qra-secular}
and $f(\lambda) = 0$ is the **secular equation**.
:::

::: lean def:qra-secular
:::

The name of the [[secular-equation|secular equation]] comes from celestial mechanics, where such equations gave the slow (secular) changes of planetary orbits. @fig:qra-secular draws the secular function for $n = 4$.

::: theorem thm:qra-secular (Eigenvalues of a rank-one change)
Let $n \ge 2$, let $d_1 < d_2 < \dots < d_n$, let every $z_i \ne 0$, and let $\rho > 0$. The eigenvalues of $D + \rho z z^{\mathsf T}$ are the $n$ roots $\lambda_1 < \dots < \lambda_n$ of the secular equation, and they interlace with the $d_i$:
$$ d_1 < \lambda_1 < d_2 < \lambda_2 < \dots < d_n < \lambda_n < d_n + \rho \lVert z \rVert^{2} . $$ {#eq:qra-interlace}
An eigenvector for $\lambda_i$ is $(D - \lambda_i I)^{-1} z$.
:::

::: proof
No $d_j$ is an eigenvalue. If $(D + \rho z z^{\mathsf T}) x = d_j x$, row $j$ gives $\rho z_j (z^{\mathsf T} x) = 0$, so $z^{\mathsf T} x = 0$ and $D x = d_j x$. Then $x$ is a multiple of $e_j$, and $z^{\mathsf T} x = z_j x_j \ne 0$, a contradiction.

Let $\lambda$ be an eigenvalue with eigenvector $x$. Then $(D - \lambda I) x = -\rho (z^{\mathsf T} x) z$, and $z^{\mathsf T} x \ne 0$ since $D - \lambda I$ is invertible. Hence $x$ is a multiple of $(D - \lambda I)^{-1} z$. Multiplying $x = -\rho (z^{\mathsf T} x) (D - \lambda I)^{-1} z$ by $z^{\mathsf T}$ and dividing by $z^{\mathsf T} x$ gives $f(\lambda) = 0$. Conversely, if $f(\lambda) = 0$, then
$$ (D + \rho z z^{\mathsf T}) (D - \lambda I)^{-1} z = \lambda (D - \lambda I)^{-1} z + f(\lambda) z = \lambda (D - \lambda I)^{-1} z . $$
Now $f'(\lambda) = \rho \sum z_i^{2} / (d_i - \lambda)^{2} > 0$, so $f$ increases between its poles. Near $d_i$ it tends to $+\infty$ from the left and to $-\infty$ from the right. So $f$ has one root in each interval $(d_i, d_{i + 1})$ and one right of $d_n$, where it rises toward 1. It has none left of $d_1$, where it lies above 1. At $\lambda = d_n + \rho \lVert z \rVert^{2}$ every $\lvert d_i - \lambda \rvert \ge \rho \lVert z \rVert^{2}$, with strict inequality for $i < n$, so $f(\lambda) > 0$. These are $n$ roots, so they are all the eigenvalues.
:::

::: lean thm:qra-secular
:::

::: figure fig:qra-secular {fig=c3-qra-secular width=0.9}
The secular function for $d = (1, 2, 3.5, 4.5)$, $z_i = 0.5$ and $\rho = 1$. The poles are dashed. Each branch rises once through zero (accent dots), at 1.17, 2.23, 3.73 and 4.87; the last root lies below $d_4 + \rho \lVert z \rVert^{2} = 5.5$.
:::

If $\rho < 0$, apply the theorem to $-D - \rho z z^{\mathsf T}$. If some $z_i = 0$, then $d_i$ is an eigenvalue with the eigenvector $e_i$. If $d_i = d_j$, a rotation in the coordinates $i, j$ makes one of $z_i, z_j$ zero. This [[matrix-deflation|deflation]] is frequent in practice and saves much work.

Each root is found in its interval by Newton's method on @eq:qra-secular, safeguarded by bisection. The origin is moved to the nearer pole, so that $\lambda - d_i$ is computed with small relative error. `Secular` in `examples/C3/hqr/` does this.

The formula $(D - \lambda_i I)^{-1} z$ loses orthogonality when roots are close to poles. Gu and Eisenstat repaired this [@gu1995]. The determinant of $D + \rho z z^{\mathsf T} - \lambda I$ is $\prod_i (d_i - \lambda) f(\lambda) = \prod_i (\lambda_i - \lambda)$, and at $\lambda = d_j$ this gives
$$ z_j^{2} = \frac{\prod_{i} (\lambda_i - d_j)}{\rho \prod_{i \ne j} (d_i - d_j)} . $$ {#eq:qra-gu-eisenstat}
They put the computed roots into @eq:qra-gu-eisenstat to get a vector $\hat z$, of which the computed roots are the exact eigenvalues. The vectors $(D - \hat\lambda_i I)^{-1} \hat z$ are then orthogonal to working accuracy.

::: proposition prop:qra-cuppen-cost (Cost of divide and conquer) {lean="none: a count of flops, and the book has no model of the cost of an algorithm in Lean"}
Let $n = 2^{p}$. If each merge solves its secular equations in $O(n^{2})$ flops and multiplies $Q$ by the eigenvector matrix of $D + \rho z z^{\mathsf T}$ as dense matrices, then the divide and conquer method costs
$$ \sum_{j = 0}^{p - 1} 2^{j} \Bigl( \frac{n}{2^{j}} \Bigr)^{3} + O(n^{2}) = \frac{4}{3} n^{3} \bigl( 1 - 4^{-p} \bigr) + O(n^{2}) \text{ flops.} $$ {#eq:qra-cuppen-cost}
:::

::: proof
A merge of order $r$ multiplies $Q = \operatorname{diag}(Q_1, Q_2)$, with two blocks of order $r / 2$, by an $r \times r$ matrix. That costs $2 \cdot 2 (r / 2)^{2} r = r^{3}$ flops. Level $j$ of the tree has $2^{j}$ merges of order $n / 2^{j}$, at the cost $n^{3} / 4^{j}$. Sum the geometric series; @fig:qra-dc-tree shows the levels for $n = 16$. The secular equations add $O(r^{2})$ per merge, which is $O(n^{2})$ over all levels.
:::

::: figure fig:qra-dc-tree {fig=c3-qra-dc-tree width=0.9}
The tree of splittings for $n = 16$, with 31 nodes. The merges at the four levels cost $n^{3}$, $n^{3} / 4$, $n^{3} / 16$ and $n^{3} / 64$; for $n = 16$ that is $4096 + 1024 + 256 + 64 = 5440$ flops in all.
:::

::: algorithm alg:qra-divide-conquer (Divide and conquer)
1. if $n = 1$, return $d_1$ and $Q = [1]$
2. split $T$ by @eq:qra-dc-split, and solve $T_1'$ and $T_2'$ by this algorithm
3. form $D$, $z$ and $\rho = \beta$ by @eq:qra-dc-merge; if $\rho < 0$, negate $D$ and $\rho$, and the eigenvalues at the end
4. deflate the $z_i$ below $u \lVert T \rVert$ and the close pairs $d_i, d_j$
5. solve the secular equation for each remaining root by Newton's method safeguarded by bisection
6. form $\hat z$ by @eq:qra-gu-eisenstat and the unit vectors $w_i \parallel (D - \lambda_i I)^{-1} \hat z$
7. return the $\lambda_i$ and $Q [w_1, \dots, w_n]$, sorted
:::

`DivideConquer` in `examples/C3/hqr/` follows @alg:qra-divide-conquer. On the Laplacian of order 100 its largest error is $6.7 \cdot 10^{-16}$, and its eigenvectors are orthogonal to $10^{-14}$. With deflation the method is often much faster than @eq:qra-cuppen-cost, and LAPACK uses it in its routine `dsyevd` for all eigenvectors.

Dhillon and Parlett went further with the method of multiple relatively robust representations [@dhillon2004]. It works with factorizations $L D L^{\mathsf T}$ of shifted copies of $T$ and finds each eigenvector in $O(n)$ flops, so all of them in $O(n^{2})$.

::: check chk:qra-symmetric
1. Find the eigenvalues of $\operatorname{diag}(1, 2) + z z^{\mathsf T}$ with $z = (1, 1) / \sqrt{2}$ from the secular equation, and check @eq:qra-interlace.
2. Write the splitting @eq:qra-dc-split for a tridiagonal matrix of order 4.
3. How many Sturm counts does bisection need to find an eigenvalue in $[0, 4]$ to within $10^{-12}$?
:::
