---
title: Computing
---

The program @eq:aps-program is a linear program after a change of variables, and every solver for linear programs can treat it. For large $n$ a short iteration is enough. It uses two maps that are easy to compute. The first one makes each coordinate smaller,
$$ S(z)_i = \operatorname{sgn}(z_i) \, ( \lvert z_i \rvert - 1 )_+ , $$ {#eq:aps-soft}
and the second one is the orthogonal projection on the solutions of $Az = b$. If $A$ has the rank $m$, this is $P(v) = v - A^{\mathsf T} (AA^{\mathsf T})^{-1} (Av - b)$. The iteration is the splitting method of Douglas and Rachford [@douglasrachford1956; @lionsmercier1979].

::: algorithm alg:aps-l1 (Least $\ell^1$ norm)
1. given an $m \times n$ matrix $A$ of rank $m$, a vector $b$ and a number $\eta > 0$
2. set $z = 0$
3. repeat
4. | set $x = S(z)$
5. | set $y = P(2x - z)$
6. | if $\lvert y - x \rvert \le \eta$, return $y$
7. | replace $z$ by $z + y - x$
:::

The point $x$ has many zero coordinates in most steps, and $y$ solves $Ay = b$. When the two agree, the point is a solution of the program. The next bound says this with an error, so the stopping rule is safe.

::: proposition prop:aps-stopping (The stopping rule) {lean="none: not in Mathlib"}
Let $x$ and $y$ be the points of one step of @alg:aps-l1, and let $d = \lvert y - x \rvert$. For each $u$ with $Au = b$
$$ \lVert y \rVert_1 \le \lVert u \rVert_1 + d \, \big( 2 \sqrt n + \lvert u - y \rvert \big) . $$ {#eq:aps-stopping}
:::

::: proof
Let $v = z - x$. By @eq:aps-soft $\lvert v_i \rvert \le 1$ for all $i$, and $v_i = \operatorname{sgn} x_i$ if $x_i \ne 0$. So $\langle v, x \rangle = \lVert x \rVert_1$ and $\langle v, u \rangle \le \lVert u \rVert_1$. Since $2x - z = x - v$, the vector $y - (x - v)$ is orthogonal to $\ker A$, which contains $u - y$. Hence $\langle v, u - y \rangle = \langle x - y, u - y \rangle \ge - d \lvert u - y \rvert$, and
$$ \lVert u \rVert_1 \ge \langle v, x \rangle + \langle v, y - x \rangle + \langle v, u - y \rangle \ge \lVert x \rVert_1 - d \sqrt n - d \lvert u - y \rvert . $$
Finally $\lVert x \rVert_1 \ge \lVert y \rVert_1 - d \sqrt n$.
:::

That $\lvert y - x \rvert$ tends to $0$ is a theorem of Lions and Mercier for this method, which we use without a proof [@lionsmercier1979]. The threshold $1$ in @eq:aps-soft fits vectors with coordinates of the order $1$. For other data one divides $b$ by a number first.

In the program the rows of $A$ are first made orthonormal, which does not change the solutions. A random vector $x$ has $s$ random places with $N(0, 1)$ values. The matrix $A$ is Gaussian and new for each $x$. The run is a success if the distance of the last $y$ from this vector is at most $0.001$ times its length. Here $\eta = 10^{-5}$. For $n = 1{,}000$, $s = 10$ and $m = 160$ all ten vectors of the test were found, nine of them in fewer than $600$ steps and one in $2{,}103$. The table has $n = 200$ and $s = 10$, with $50$ vectors for each $m$ and at most $1{,}000$ steps.

| $m$ | $20$ | $30$ | $40$ | $50$ | $60$ | $70$ |
| --- | --- | --- | --- | --- | --- | --- |
| successes | $0$ | $2$ | $26$ | $46$ | $50$ | $50$ |

The bound @eq:aps-descent-width is $72.4$ here, and the best $\tau$ gives $40.8$. For small matrices a test compares the algorithm with a complete search. A linear program has a solution with at most $m$ nonzero coordinates, so for $m = 3$ and $n = 7$ it is enough to solve $\binom73 = 35$ systems.

The covariance needs no iteration except for the norm of $\Sigma_N - \Sigma$, which the program finds with the power method. For the Gaussian vector in $\mathbb{R}^{100}$ the samples of $100$, $1{,}000$ and $10{,}000$ points gave the errors $3.11$, $0.68$ and $0.20$.

::: check chk:aps-computing
1. What does the algorithm do for $b = 0$?
2. Let $n = 2$ and $A = (3, 1)$, $b = 3$. Do the first step from $z = 0$.
3. The algorithm stops with $y$ far from the vector $x$ of the experiment. Is this an error of the algorithm?
:::
