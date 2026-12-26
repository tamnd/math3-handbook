---
title: The best approximation of lower rank
---

The partial sums $A_k$ of @sec:reading-the-svd keep the $k$ largest pieces of $A$. The theorem of this section says that no other matrix of rank $k$ is closer to $A$. This is the reason the SVD is used to compress data: it finds the best summary of a given size.

::: theorem thm:eckart-young (Eckart and Young)
Let $A$ have the reduced SVD @eq:svd-reduced, and for $k < r$ let $A_k = \sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \dots + \sigma_k\mathbf{u}_k\mathbf{v}_k^{\mathsf T}$. For every matrix $B$ of the same size with $\operatorname{rank} B \le k$,
$$ \lVert A - B \rVert \ge \lVert A - A_k \rVert = \sigma_{k+1} \qquad\text{and}\qquad \lVert A - B \rVert_F \ge \lVert A - A_k \rVert_F = \sqrt{\sigma_{k+1}^2 + \dots + \sigma_r^2} . $$ {#eq:eckart-young}
:::

::: lean thm:eckart-young
:::

The two equalities come first. The difference $A - A_k = \sigma_{k+1}\mathbf{u}_{k+1}\mathbf{v}_{k+1}^{\mathsf T} + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^{\mathsf T}$ is itself in the form of a reduced SVD, with the singular values $\sigma_{k+1}, \dots, \sigma_r$. So @thm:norm-sigma gives both norms. The work is in the two inequalities.

::: proof
*Spectral norm.* Let $B$ have rank at most $k$. By @thm:rank-nullity its null space has dimension at least $n - k$. The span $S$ of $\mathbf{v}_1, \dots, \mathbf{v}_{k+1}$ has dimension $k + 1$. The two dimensions add up to more than $n$, so $N(B)$ and $S$ have a common unit vector $\mathbf{x}$. Write $\mathbf{x} = c_1\mathbf{v}_1 + \dots + c_{k+1}\mathbf{v}_{k+1}$ with $c_1^2 + \dots + c_{k+1}^2 = 1$. Then $B\mathbf{x} = \mathbf{0}$, and the vectors $\sigma_i c_i \mathbf{u}_i$ are orthogonal, so
$$ \lVert (A - B)\mathbf{x} \rVert^2 = \lVert A\mathbf{x} \rVert^2 = \sigma_1^2c_1^2 + \dots + \sigma_{k+1}^2c_{k+1}^2 \ge \sigma_{k+1}^2(c_1^2 + \dots + c_{k+1}^2) = \sigma_{k+1}^2 . $$
So $\lVert A - B \rVert \ge \sigma_{k+1}$. The argument works for every $k$ if we put $\sigma_i = 0$ for $i > r$.

*Frobenius norm.* We use the lemma below with $X = A - B$, $Y = B$ and $j = k + 1$. Since $\operatorname{rank} B \le k$, $\sigma_{k+1}(B) = 0$, and the lemma gives $\sigma_{i+k}(A) \le \sigma_i(A - B)$ for each $i$. Summing squares,
$$ \lVert A - B \rVert_F^2 = \sum_{i \ge 1} \sigma_i(A - B)^2 \ge \sum_{i \ge 1} \sigma_{i+k}(A)^2 = \sigma_{k+1}^2 + \dots + \sigma_r^2 . $$
:::

The lemma is due to Weyl. Here $\sigma_i(X)$ is the singular value number $i$ of $X$, and $\sigma_i(X) = 0$ when $i$ is larger than the number of singular values.

::: lemma lem:weyl-singular (Weyl's inequality)
For matrices $X$ and $Y$ of the same size and all $i, j \ge 1$,
$$ \sigma_{i+j-1}(X + Y) \le \sigma_i(X) + \sigma_j(Y) . $$
:::

::: proof
Let $X_{i-1}$ and $Y_{j-1}$ be the partial sums of the SVDs of $X$ and $Y$ with $i - 1$ and $j - 1$ terms. Their sum has rank at most $i + j - 2$. By the spectral part of @thm:eckart-young, applied to $X + Y$ with $k = i + j - 2$, and by the triangle inequality,
$$ \sigma_{i+j-1}(X + Y) \le \lVert (X + Y) - (X_{i-1} + Y_{j-1}) \rVert \le \lVert X - X_{i-1} \rVert + \lVert Y - Y_{j-1} \rVert = \sigma_i(X) + \sigma_j(Y) . $$
:::

::: lean lem:weyl-singular
:::

For the running example and $k = 1$, the error matrix is the second piece $\begin{bmatrix} 1.5 & -1.5 \\ -0.5 & 0.5 \end{bmatrix}$ of @sec:reading-the-svd. It has rank one, so both of its norms are $\sigma_2 = \sqrt5$. No matrix of rank one comes closer to $A$ than $\sqrt5$ in either norm.

The relative errors $\sigma_{k+1}/\sigma_1$ and $\lVert A - A_k \rVert_F/\lVert A \rVert_F$ tell how much of $A$ the approximation misses. @fig:eckart-young-error plots them for the $128 \times 128$ picture of the next section. The error falls fast at first and slowly later. Both curves reach zero at $k = 66$, the rank of the picture.

::: figure fig:eckart-young-error {fig=a1-eckart-young-error width=0.7}
The relative errors of the best rank-$k$ approximation of the $128 \times 128$ picture of @sec:image-compression, in the spectral norm ($\sigma_{k+1}/\sigma_1$) and the Frobenius norm, against $k$. The marks are at $k = 1, 5, 20, 50$, the ranks of @fig:compression-ranks.
:::

::: pitfall pit:low-rank-entries
The best approximation of rank $k$ is best in the two norms. It need not respect the range of the data. The picture of the next section has gray values from 35 to 250, but its approximation $A_{20}$ has entries up to 282.5, above the largest value 255 that a picture file can hold. A program that writes $A_k$ as a picture must clip the entries to the range 0 to 255.
:::

The theorem was proved for the Frobenius norm by Schmidt in 1907, in a paper on integral equations [@schmidt1907], and found again by Eckart and Young in 1936 [@eckart1936] for the analysis of psychological tests. Mirsky extended it in 1960 to all norms that do not change under orthogonal matrices; Stewart tells the story [@stewart1993].

::: check chk:svd-low-rank
1. A matrix has the singular values 10, 3, 1, 0.5. What is the error of the best rank-2 approximation in both norms?
2. Why can no matrix of rank 1 be closer to $\operatorname{diag}(5, 5)$ than $5$ in the spectral norm? Is the best one unique?
3. How many numbers does the rank-$k$ approximation of an $m \times n$ matrix store, if you keep $\mathbf{u}_i$, $\sigma_i$ and $\mathbf{v}_i$?
:::
