---
title: Any curve is possible
---

@prop:gmr-finite says that the residuals of GMRES do not increase. The next theorem [@greenbaum1996] says that this is the only rule that holds for every matrix: the eigenvalues put no further limit on the curve.

::: theorem thm:gmr-any-curve (Greenbaum, Pták and Strakoš) {lean="none: the proof builds A and b from a companion matrix and a basis chosen for the given residual norms, a long construction that is not done here"}
Let $f_0 \ge f_1 \ge \dots \ge f_{n - 1} > 0$, and let $\lambda_1, \dots, \lambda_n$ be nonzero real numbers. There are a matrix $A$ with the eigenvalues $\lambda_1, \dots, \lambda_n$ and a vector $b$ such that GMRES on $A x = b$ from $x_0 = 0$ has $\lVert r_k \rVert = f_k$ for $k = 0, \dots, n - 1$.
:::

::: proof
Let $g \in \mathbb{R}^n$ have the entries $g_j = (f_{j - 1}^2 - f_j^2)^{1/2}$ for $j < n$ and $g_n = f_{n - 1}$. Then $\sum_{j > k} g_j^2 = f_k^2$. Let $w_1, \dots, w_n$ be the columns of an orthogonal matrix $W$, and set $b = W g$.

First we show what we need. Suppose that $A$ is nonsingular and that $A^j b = w_j$ for $j = 1, \dots, n - 1$. Then $A \mathcal{K}_k(A, b)$ is spanned by $w_1, \dots, w_k$ for $k < n$. The residual $b - A x$ with $x \in \mathcal{K}_k$ is smallest when $A x$ is the orthogonal projection of $b$ onto that span. So $r_k = \sum_{j > k} g_j w_j$ and $\lVert r_k \rVert = f_k$.

Now we build $A$. Let $\chi(z) = z^n + a_{n - 1} z^{n - 1} + \dots + a_0 = \prod_i (z - \lambda_i)$, so $a_0 = (-1)^n \prod_i \lambda_i \ne 0$. The vectors $b, w_1, \dots, w_{n - 1}$ are a basis of $\mathbb{R}^n$, since $g_n \ne 0$. Define $A$ on this basis by
$$ A b = w_1 , \qquad A w_j = w_{j + 1} \ (j < n - 1) , \qquad A w_{n - 1} = -a_0 b - \sum_{i = 1}^{n - 1} a_i w_i . $$
Then $A^j b = w_j$ for $j < n$, and $A^n b = -a_0 b - \sum_{i \ge 1} a_i A^i b$, so $\chi(A) b = 0$. In the basis $b, A b, \dots, A^{n - 1} b$ the matrix of $A$ is the companion matrix of $\chi$, whose characteristic polynomial is $\chi$. So the eigenvalues of $A$ are $\lambda_1, \dots, \lambda_n$, and $A$ is nonsingular.
:::

The proof gives $A = W R K^{-1} W^{\mathsf T}$, where $K = [g, e_1, \dots, e_{n - 1}]$ and $R$ is upper triangular: the identity in its first $n - 1$ columns, then the column $-a_0 g - \sum_i a_i e_i$. The Go function `AnyCurve` scales $e_j$ by $c^j$ for some $c > 0$, which changes nothing in exact arithmetic but keeps the numbers of moderate size.

@fig:gmr-any-curve shows two curves with the same eigenvalues. One stays at 1 for five steps and at $0.5$ for four. The other falls like $0.3^k$. GMRES reproduces both to $10^{-7}$. On $[1, 10]$ the Chebyshev polynomial gives $\min_p \max_i \lvert p(\lambda_i) \rvert \le 2 \cdot 0.52^k$, which is $0.0106$ at $k = 8$. The first matrix has $\lVert r_8 \rVert = 0.5$, so by @thm:gmr-diagonalizable its $\kappa(X)$ is at least 47.

::: figure fig:gmr-any-curve {fig=c3-gmr-any-curve width=0.85}
Two matrices of order 10 with the eigenvalues $1, 2, \dots, 10$, built as in the proof of @thm:gmr-any-curve. Open circles mark the prescribed residuals and the lines join the residuals that GMRES computes. Both reach 0 at step 10.
:::

So a bound for GMRES that uses only the eigenvalues cannot hold for all matrices. It must also use $\kappa(X)$, or a set such as $W(A)$ or $\Lambda_\varepsilon(A)$ that sees the nonnormality. The theorem also allows $f_0 = \dots = f_{n - 1}$: GMRES can make no progress at all until step $n$. Arioli, Pták and Strakoš describe all the pairs $A$, $b$ with a given curve and given eigenvalues [@arioli1998]. @sec:gmr-restart gives a simple matrix that does this.

::: check chk:gmr-any-curve
1. Why is $\lVert r_k \rVert = f_k$ once $A \mathcal{K}_k(A, b)$ is spanned by $w_1, \dots, w_k$?
2. Why are $b, w_1, \dots, w_{n - 1}$ a basis?
3. What does the theorem say about bounds that use only the eigenvalues?
:::
