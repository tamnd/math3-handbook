---
title: Computing norms
---

How large is the norm of a given matrix $A$ from $\ell^p$ to $\ell^q$? Three cases have formulas. From $\ell^1$ to $\ell^q$ it is the largest $\ell^q$ norm of a column, from $\ell^p$ to $\ell^\infty$ it is the largest $\ell^{p'}$ norm of a row, and from $\ell^2$ to $\ell^2$ it is the largest singular value. In general we must maximize $\lVert Ax \rVert_q$ over the unit sphere of $\ell^p$, and this function can have many local maxima.

The method below goes up from a start. For a vector $y \ne 0$ and $1 < q < \infty$ let $D_q(y)$ be the vector with the entries $\operatorname{sgn}(y_i) |y_i|^{q-1}$, divided by its norm in $\ell^{q'}$. This is the case of equality in Hölder's inequality: $D_q(y)$ is the only vector $u$ with $\lVert u \rVert_{q'} = 1$ and $\sum_i y_i \overline{u_i} = \lVert y \rVert_q$.

::: algorithm alg:hip-norm (Power method for a norm)
1. input: a matrix $A \ne 0$, exponents $1 < p, q < \infty$, a start $x$ with $\lVert x \rVert_p = 1$ and $Ax \ne 0$, and a number $N$ of steps
2. repeat $N$ times: set $u = D_q(Ax)$, then $z = A^* u$, then $x = D_{p'}(z)$
3. return $\lVert Ax \rVert_q$ and $x$
:::

```go file=examples/N13/interpolation/interpolation.go region=power
value := Norm(Mul(a, x), q)
for k := 0; k < steps && value > 0; k++ {
    u := Dual(Mul(a, x), q)
    x = Dual(MulAdj(a, u), Conj(p))
    value = Norm(Mul(a, x), q)
}
```

For $p = q = 2$ this is the usual power method for the matrix $A^* A$. The next proposition says what the output means.

::: proposition prop:hip-power (What the method finds) {lean="none: Mathlib has no norms of matrices between two different spaces of this kind computed by iteration"}
Let $1 < p, q < \infty$, and let $\lVert A \rVert$ be the norm of $A \ne 0$ from $\ell^p$ to $\ell^q$.

1. The values $\lVert Ax \rVert_q$ never fall from one step to the next, and none is above $\lVert A \rVert$.
2. Let $A$ have entries at least $0$, and let $p \ge q$. If a vector $x$ with entries $x_j > 0$ and $\lVert x \rVert_p = 1$ satisfies $A^{T} (Ax)^{q-1} = \lambda^q x^{p-1}$, with powers taken entry by entry, then $\lVert A \rVert = \lambda$.
3. If all entries of $A$ are positive and $p \ge q$, then the values converge to $\lVert A \rVert$ from each start with entries at least $0$.
:::

::: proof
1. Let $y = Ax$, $u = D_q(y)$, $z = A^* u$ and $x^+ = D_{p'}(z)$. By Hölder's inequality
$$ \lVert Ax \rVert_q = \sum_i y_i \overline{u_i} = \sum_j x_j \overline{z_j} \le \lVert z \rVert_{p'} = \sum_j x_j^+ \overline{z_j} = \sum_i (A x^+)_i \overline{u_i} \le \lVert A x^+ \rVert_q . $$ {#eq:hip-power}

2. Let $f$ be a vector. Since $|Af| \le A|f|$, we may take $f_j \ge 0$. Let $y = Ax$. The function $t \mapsto t^q$ is convex, and $\sum_j a_{ij} x_j = y_i$. So Jensen's inequality gives
$$ (Af)_i^q = \Big( \sum_j a_{ij} x_j \, \frac{f_j}{x_j} \Big)^q \le y_i^{q-1} \sum_j a_{ij} x_j \Big( \frac{f_j}{x_j} \Big)^q . $$
We add these inequalities over $i$ and use the equation for $x$. The result is $\lVert Af \rVert_q^q \le \lambda^q \sum_j x_j^p (f_j / x_j)^q$. The numbers $x_j^p$ have the sum $1$, and $q \le p$, so the sum is at most $\big( \sum_j x_j^p (f_j / x_j)^p \big)^{q/p} = \lVert f \rVert_p^q$. For $f = x$ all steps are equalities.

3. Let $K$ be the compact set of the $x$ with entries at least $0$ and $\lVert x \rVert_p = 1$. For $x \in K$ all entries of $Ax$ are positive, so the step $x \mapsto x^+$ is a continuous map of $K$ into the vectors with positive entries. Let $x^{(k)}$ be the vectors of the method. Their values increase to a limit $\lambda$. A subsequence of $(x^{(k)})_{k \ge 1}$ converges to some $x$ in the compact image of $K$, so $x$ has positive entries. By continuity $\lVert Ax \rVert_q = \lambda = \lVert Ax^+ \rVert_q$. So all terms of @eq:hip-power are equal, and $\sum_j x_j z_j = \lVert z \rVert_{p'}$. By the uniqueness in Hölder's inequality $x = D_{p'}(z)$. Hence $x^{p-1}$ is a multiple of $z$, and so of $A^{T} (Ax)^{q-1}$. The product with $x$ and a sum over $j$ show that $A^T (Ax)^{q-1} = \lambda^q x^{p-1}$. By part 2, $\lambda = \lVert A \rVert$.
:::

::: example ex:hip-power (Three runs)
Let $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, $p = 3$ and $q = 2$, with the start $(1, 0)$. The values are $3.162278$, $6.089615$, $6.089672$, and later ones agree to six decimals. The limit is $6.089671801$, at $x = (0.719185, 0.856362)$. By part 3 it is the norm. @thm:hip-riesz-thorin with the end points $\ell^2 \to \ell^2$ and $\ell^\infty \to \ell^2$ gives the bound $5.4650^{2/3} \cdot 7.6158^{1/3} = 6.1044$, which is only a little larger.

For the matrix of @ex:hip-real-complex, $p = 4$ and $q = \frac43$, real random starts lead to $1.732051$ at best and complex ones to $2$. The matrix has a negative entry, so a run gives a lower bound only, and the proof is in the example.

For the identity from $\ell^2$ to $\ell^4$ the start $\frac{1}{\sqrt2} (1, 1)$ does not move. Its value is $2^{-1/4} = 0.8409$, but the norm is $1$. Here the entries are at least $0$, but $p < q$.
:::

::: check chk:hip-computing
1. What is the norm of $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ from $\ell^1$ to $\ell^2$, and from $\ell^2$ to $\ell^\infty$?
2. A run for a matrix with entries of both signs ends at the value $5$. What do you know about the norm?
3. Which step of the proof of part 2 fails for $p < q$?
:::
