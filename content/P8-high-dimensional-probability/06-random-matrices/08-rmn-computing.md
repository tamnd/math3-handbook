---
title: Computing
---

If only the largest and the smallest singular value are needed, repeated multiplication is enough. Apply $S = A^{\mathsf T} A$ many times to a random direction $x$. The part of $x$ in the direction of the largest eigenvalue $s_1(A)^2$ grows fastest. For the smallest singular value apply $S^{-1}$.

::: algorithm alg:rmn-singular (The largest and the smallest singular value)
1. given an $m \times n$ matrix $A$ of rank $n$ and a number $k$ of steps
2. draw a random unit vector $x \in \mathbb{R}^n$ and put $y = x$, $S = A^{\mathsf T} A$
3. compute the Cholesky factor $L$ of $S = L L^{\mathsf T}$
4. repeat $k$ times
5. | set $x = Sx$ and divide $x$ by its length
6. | solve $L L^{\mathsf T} z = y$, and set $y = z / \lvert z \rvert$
7. return $\lvert Ax \rvert$ and $\lvert Ay \rvert$
:::

By @eq:rmn-extreme the result satisfies $\lvert Ax \rvert \le s_1(A)$ and $\lvert Ay \rvert \ge s_n(A)$. The error has a bound that needs no gap between the singular values.

::: proposition prop:rmn-power (The error of the power method) {lean="none: a computation with a random start"}
Let $x$ be the result of @alg:rmn-singular after $k$ steps. With a probability of at least $\frac12$ over the start
$$ (4n)^{-1/(4k+2)} \, s_1(A) \le \lvert Ax \rvert \le s_1(A) . $$ {#eq:rmn-power}
:::

::: proof
Let $\theta$ be the start, let $u_1, \ldots, u_n$ be an orthonormal basis with $S u_i = \lambda_i u_i$ and $\lambda_1 = s_1(A)^2$, and put $b_i = \langle \theta, u_i \rangle^2$. The $b_i$ have the sum $1$. Since $x$ is $S^k \theta$ divided by its length,
$$ \lvert Ax \rvert^2 = \langle Sx, x \rangle = \frac{\sum_i b_i \lambda_i^{2k+1}}{\sum_i b_i \lambda_i^{2k}} \ge \Big( \sum_i b_i \lambda_i^{2k+1} \Big)^{1/(2k+1)} \ge b_1^{1/(2k+1)} \lambda_1 . $$
The first inequality is Jensen's inequality (@prop:lsp-jensen) for the weights $b_i$: $\sum b_i \lambda_i^{2k} \le \big( \sum b_i \lambda_i^{2k+1} \big)^{2k/(2k+1)}$. As in the proof of @thm:rmn-smallest, $b_1 \ge \frac{1}{4n}$ with a probability of at least $\frac12$. Take the root.
:::

For $n = 250$ and $k = 100$ the factor is $0.983$. For the smallest value put $\mu_i = 1/\lambda_i$, so that $\lvert Ay \rvert^2 = \sum_i b_i \mu_i^{2k-1} / \sum_i b_i \mu_i^{2k}$. The same proof with these two exponents gives $\lvert Ay \rvert \le (4n)^{1/(4k)} s_n(A)$, again with a probability of at least $\frac12$.

The proof of @prop:rmn-packing adds points as long as possible. A program can only try some points.

::: algorithm alg:rmn-net (A random search for a net of the sphere)
1. given $n$, $\varepsilon > 0$ and a number $R$ of failures
2. start with the empty list of points
3. repeat until $R$ draws in a row have failed
4. | draw a uniform point $\theta$ of $S^{n-1}$
5. | if $\lvert \theta - x \rvert \ge \varepsilon$ for each $x$ in the list, add $\theta$ to the list
6. | otherwise the draw has failed
7. return the list
:::

All distances are at least $\varepsilon$, so by @prop:rmn-volume the program stops with at most $(1 + 2/\varepsilon)^n$ points. The list is a net of the points tried, but it need not be a net of the sphere. If the points of the sphere that are not within $\varepsilon$ of the list have the share $\eta$ of the area, then the next $R$ draws all fail only with the probability $(1 - \eta)^R$.

With $\varepsilon = \frac14$ and $R = 10{,}000$ one run gave $18$ points in the plane, $136$ in $\mathbb{R}^3$ and $808$ in $\mathbb{R}^4$. The bounds $9^n$ are $81$, $729$ and $6{,}561$. Of $10{,}000$ further random points, the first two lists covered all, and the third one left out $4$. For the $250$ columns of @ex:rmn-signs a net is far too large, and @alg:rmn-singular needs none.

::: check chk:rmn-computing
1. What does @alg:rmn-singular return as $\lvert Ax \rvert$ if $A$ is the identity matrix?
2. How many steps $k$ does @eq:rmn-power ask for, for the factor $0.99$ and $n = 250$?
3. The sphere $S^0$ has two points. Which lists can @alg:rmn-net return for $n = 1$ and $\varepsilon = 1$, and which of them are nets?
:::
