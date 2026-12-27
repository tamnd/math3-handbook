---
title: Lower bounds for first-order methods
---

Gradient descent reaches the gap $\varepsilon$ on a convex L-smooth function in about $1/\varepsilon$ steps (@thm:gdes-convex-rate), and Nesterov's method of @sec:nest-method in about $1/\sqrt{\varepsilon}$. We fix a model of the methods that use gradients, due to Nemirovski and Yudin [@nemirovski1983], and build a function on which every such method is slow.

## The model of a first-order method

A [[first-order-method|first-order method]] learns about $f$ only through gradients at the points that it chooses, and we count its work by the number of gradients.

::: definition def:nest-first-order-model (First-order method)
Let $f : \mathbb{R}^n \to \mathbb{R}$ be differentiable. A method that starts at $x_0$ is a first-order method if it evaluates the gradient at points $y_0 = x_0, y_1, y_2, \dots$, and if for each $k \ge 1$ the query point $y_k$ and the iterate $x_k$ lie in
$$ x_0 + \operatorname{span} \{ \nabla f(y_0), \dots, \nabla f(y_{k-1}) \} . $$ {#eq:nest-krylov}
The coefficients of the combination may depend on everything the method has seen, in any way.
:::

::: lean def:nest-first-order-model
:::

Gradient descent with any steps fits the definition, with $y_k = x_k$, and so do the heavy ball of @def:nest-heavy-ball and Nesterov's method. A preconditioned method does not fit, but Nemirovski and Yudin show bounds of the same order for every deterministic method that uses only values and gradients [@nemirovski1983].

For a quadratic with the gradient $A x - b$, the set @eq:nest-krylov is $x_0$ plus the [[krylov-subspace|Krylov subspace]] $\mathcal{K}_k(A, r_0)$ of the residual $r_0 = b - A x_0$ (@def:nla-krylov-subspace). The [[conjugate-gradient|conjugate gradient method]] picks the best point of this set in the A-norm (@thm:nla-cg-optimal).

Fix a class of functions, say the convex L-smooth functions with a minimizer at a distance at most $R$ from $x_0$. The worst case of a method after $k$ steps is the largest gap $f(x_k) - f^*$ over the class. A function of $k$ that lies below the worst case of every first-order method is a **lower complexity bound** for the class. A method whose upper bound has the same order is optimal for the class, up to a constant.

## The worst function

The bound comes from a chain: each coordinate is coupled to its two neighbours, and only the first one feels the linear term.

::: proposition prop:nest-worst-function (The worst function) {lean="none: the eigenvalue bounds and the formula for the minimizer of this quadratic need long matrix algebra"}
Let $L > 0$ and $n \ge 1$, and let
$$ f_n(x) = \frac{L}{4} \Big( \frac12 \Big( x_1^2 + \sum_{i=1}^{n-1} (x_i - x_{i+1})^2 + x_n^2 \Big) - x_1 \Big) , \qquad x \in \mathbb{R}^n . $$ {#eq:nest-worst}

1. $f_n(x) = \frac12 x^{\mathsf T} A_n x - b^{\mathsf T} x$, where $A_n = \frac{L}{4} T_n$, the matrix $T_n$ is tridiagonal with $2$ on the diagonal and $-1$ beside it, and $b = \frac{L}{4} e_1$.
2. $0 \le x^{\mathsf T} A_n x \le L \lVert x \rVert^2$ for all $x$, so $f_n$ is convex and L-smooth.
3. The unique minimizer is $x^*_i = 1 - \frac{i}{n+1}$ for $i = 1, \dots, n$, and $f_n^* = \frac{L}{8} \big( \frac{1}{n+1} - 1 \big)$.
4. $\lVert x^* \rVert^2 = \frac{n(2n+1)}{6(n+1)} \le \frac{n+1}{3}$.
5. If $k < n$ and $x_{k+1} = \dots = x_n = 0$, then $f_n(x) = f_k(x_1, \dots, x_k)$. So the least value of $f_n$ on these vectors is $f_k^*$.
:::

::: proof
1. Expand the squares: $x_1^2 + \sum_{i=1}^{n-1} (x_i - x_{i+1})^2 + x_n^2 = 2 \sum_{i=1}^n x_i^2 - 2 \sum_{i=1}^{n-1} x_i x_{i+1} = x^{\mathsf T} T_n x$. The linear term is $\frac{L}{4} x_1 = b^{\mathsf T} x$.
2. The form $x^{\mathsf T} T_n x$ is a sum of squares, so it is at least $0$, and $(s - t)^2 \le 2s^2 + 2t^2$ gives $x^{\mathsf T} T_n x \le 4 \lVert x \rVert^2$. @exr:nest-worst-smooth proves that this makes $f_n$ convex and L-smooth.
3. The form $x^{\mathsf T} T_n x$ is zero only if $x_1 = 0$ and $x_i = x_{i+1}$ for all $i$, so $T_n$ is positive definite and the minimizer is the unique solution of $T_n x = e_1$. Put $x^*_i = 1 - i/(n+1)$ also for $i = 0$ and $i = n + 1$. These entries are linear in $i$, so $-x^*_{i-1} + 2x^*_i - x^*_{i+1} = 0$ for $1 \le i \le n$, and $x^*_0 = 1$, $x^*_{n+1} = 0$ turn these equations into $T_n x^* = e_1$. Since $A_n x^* = b$, the value is $f_n^* = -\frac12 b^{\mathsf T} x^* = -\frac{L}{8} x^*_1 = \frac{L}{8} \big( \frac{1}{n+1} - 1 \big)$.
4. With $j = n + 1 - i$, $\lVert x^* \rVert^2 = \sum_{j=1}^n \frac{j^2}{(n+1)^2} = \frac{n(n+1)(2n+1)}{6(n+1)^2} = \frac{n(2n+1)}{6(n+1)}$. Since $n(2n+1) = 2n^2 + n \le 2(n+1)^2$, this is at most $\frac{n+1}{3}$.
5. When $x_{k+1} = \dots = x_n = 0$, the square $(x_k - x_{k+1})^2$ is $x_k^2$, the later squares and $x_n^2$ are $0$, and @eq:nest-worst becomes the formula for $f_k$.
:::

::: algorithm alg:nest-worst (The worst function and its minimizer) {lean="none: the routine builds the matrix and the minimizer in floating point, and Mathlib has no specification for its output"}
Input: a dimension $n$ and a constant $L > 0$.
1. set $A$ to the $n \times n$ zero matrix
2. for $i = 1, \dots, n$:
3. | set $A_{ii} = L/2$, and $A_{i,i-1} = A_{i,i+1} = -L/4$ where these entries exist
4. set $b = (L/4) e_1$
5. for $i = 1, \dots, n$: set $x^*_i = 1 - i/(n+1)$
6. set $f^* = (L/8)(1/(n+1) - 1)$
7. return $A$, $b$, $x^*$ and $f^*$
:::

The functions `Worst` and `WorstMin` in `examples/C4/accel/` follow the algorithm. The test `TestWorst` checks, for $n = 201$ and $L = 1$, that the gradient at $x^*$ is zero and that $f(x^*) = f^*$.

## One coordinate per gradient

::: proposition prop:nest-krylov-zeros (Each gradient reveals one coordinate) {lean="none: the proof needs the band structure of the matrix with the span condition, which is long to write in Lean"}
Let $f = f_n$ be the function @eq:nest-worst, and let a first-order method start at $x_0 = 0$. Then for each $k < n$ the points $y_k$ and $x_k$ have zero entries in the coordinates $k + 1, \dots, n$.
:::

::: proof
Let $V_j$ be the set of vectors whose entries past the coordinate $j$ are zero, so $V_0 = \{0\}$. Row $i$ of $A_n$ has nonzero entries only in the columns $i - 1$, $i$ and $i + 1$. So if $x \in V_j$ with $j < n$, then $A_n x \in V_{j+1}$, and since $b \in V_1$, also $\nabla f_n(x) = A_n x - b \in V_{j+1}$.

We show by induction on $k$ that $y_k \in V_k$. For $k = 0$, $y_0 = x_0 = 0 \in V_0$. Suppose that $y_j \in V_j$ for all $j < k$. Then $\nabla f_n(y_j) \in V_{j+1} \subseteq V_k$ for $j < k$, so the span in @eq:nest-krylov lies in $V_k$. Since $x_0 = 0$, the points $y_k$ and $x_k$ lie in $V_k$.
:::

In other words $\mathcal{K}_k(A_n, b) = V_k$: the information spreads along the chain by one link per gradient, whatever the method does with it (@fig:nest-lower-bound).

::: figure fig:nest-lower-bound {fig=c4-nest-lower-bound width=0.8}
The entries $x_k(i)$ of Nesterov's method (@sec:nest-method) on the worst function $f_{20}$ with $L = 1$, from $x_0 = 0$, against the index $i$, for $k = 2$, $5$ and $10$. The dots are the minimizer $x^*_i = 1 - i/21$. Each iterate is zero past the coordinate $k$, for example $x_2 = (0.375, 0.0625, 0, \dots, 0)$, while $x^*$ is positive in all $20$ coordinates. The gaps $f(x_k) - f^*$ are $0.0556$, $0.0304$ and $0.0154$, and each is at least $f_k^* - f_{20}^*$.
:::

`TestWorst` checks these zeros for Nesterov's method on $f_{201}$ for $k \le 100$.

## The bound for convex functions

::: theorem thm:nest-lower-convex (Lower bound for convex functions) {lean="none: Mathlib has no lower complexity bounds for first order methods"}
Let $L > 0$, let $k \ge 1$ and $n \ge 2k + 1$, and let $x_0 \in \mathbb{R}^n$. There is a convex L-smooth function $f$ on $\mathbb{R}^n$ with a minimizer $x^*$ such that every first-order method that starts at $x_0$ satisfies
$$ f(x_k) - f^* \ge \frac{3L \lVert x_0 - x^* \rVert^2}{32 (k + 1)^2} . $$ {#eq:nest-lower-convex}
:::

This is [@nesterov2018, Theorem 2.1.7]. The function depends on $k$, but not on the method.

::: proof
Let $m = 2k + 1$ and $f(x) = f_m(P(x - x_0))$, where $P$ keeps the first $m$ coordinates. By @prop:nest-worst-function, $f$ is convex and L-smooth, with $f^* = f_m^*$ at $x^* = x_0 + (x^*_1, \dots, x^*_m, 0, \dots, 0)$. The proof has three steps.

1. The zeros. As in @prop:nest-krylov-zeros, $x_k - x_0$ is zero in the coordinates $k + 1, \dots, n$.
2. The value. By part 5 of @prop:nest-worst-function, $f(x_k) \ge f_k^* = \frac{L}{8} \big( \frac{1}{k+1} - 1 \big)$.
3. The comparison. With $m = 2k + 1$, parts 3 and 4 give $f_k^* - f_m^* = \frac{L}{16 (k+1)}$ and $\lVert x_0 - x^* \rVert^2 \le \frac{m+1}{3} = \frac{2(k+1)}{3}$, and these two facts give @eq:nest-lower-convex.

@exr:nest-lower-convex-proof carries out the algebra of each step.
:::

Nesterov's method satisfies $f(x_k) - f^* \le 2L \lVert x_0 - x^* \rVert^2 / (k+1)^2$ (@thm:nest-convex-rate). The two bounds differ by the factor $64/3$, so Nesterov's method is optimal on the class, up to this factor. Gradient descent, with the bound $L R^2 / (2k)$ of @thm:gdes-convex-rate and $R = \lVert x_0 - x^* \rVert$, guarantees the gap $\varepsilon$ only after about $L R^2 / (2\varepsilon)$ steps, against the order $\sqrt{L R^2 / \varepsilon}$.

The condition $n \ge 2k + 1$ matters: on a quadratic in $\mathbb{R}^n$, conjugate gradients reach $x^*$ in at most $n$ steps (@thm:nla-cg-optimal). The theorem speaks about the first $n/2$ steps, which are all the steps one can afford when $n$ is in the millions.

## The bound for strongly convex functions

For strongly convex functions the same chain, shifted by a multiple of the identity, gives the matching bound. Its minimizer has infinitely many nonzero entries, so we work in the space $\ell^2$ of real sequences $x = (x_1, x_2, \dots)$ with $\sum x_i^2 < \infty$.

::: theorem thm:nest-lower-strong (Lower bound for strongly convex functions) {lean="none: Mathlib has no lower complexity bounds for first order methods"}
Let $0 < \mu < L$, $\kappa = L/\mu$ and $q = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. There is a strongly convex function $f$ on $\ell^2$ with the modulus $\mu$, L-smooth, with the minimizer $x^*$, such that every first-order method that starts at $x_0 = 0$ satisfies, for all $k \ge 0$,
$$ \lVert x_k - x^* \rVert^2 \ge q^{2k} \lVert x_0 - x^* \rVert^2 , \qquad f(x_k) - f^* \ge \frac{\mu}{2} q^{2k} \lVert x_0 - x^* \rVert^2 . $$ {#eq:nest-lower-strong}
:::

This is [@nesterov2018, Theorem 2.1.13]; we give only the idea. The function is
$$ f(x) = \frac{L - \mu}{8} \Big( x_1^2 + \sum_{i \ge 1} (x_i - x_{i+1})^2 - 2x_1 \Big) + \frac{\mu}{2} \lVert x \rVert^2 . $$
Its Hessian is $\frac{L - \mu}{4} T + \mu I$ with the infinite tridiagonal $T$, so its spectrum lies in $[\mu, L]$. The equation $\nabla f(x) = 0$ is a recurrence with constant coefficients, solved by $x^*_i = q^i$, where $q$ is the root below $1$ of $q^2 - 2 \frac{\kappa + 1}{\kappa - 1} q + 1 = 0$. As in @prop:nest-krylov-zeros, $x_k$ is zero past the coordinate $k$, so $\lVert x_k - x^* \rVert^2 \ge \sum_{i > k} q^{2i} = q^{2k} \lVert x^* \rVert^2$. The bound on the gap follows from @eq:cvxf-strong-lower at $x^*$.

The factor $q$ is the rate of the heavy ball in @thm:nest-heavy-ball-quadratic, so on quadratics the heavy ball is optimal. Since $-\log q \approx 2/\sqrt{\kappa}$, the bound forces about $\frac{\sqrt{\kappa}}{4} \log \frac{1}{\varepsilon}$ steps to reach the gap $\varepsilon \mu R^2 / 2$, against about $\kappa \log \frac{1}{\varepsilon}$ for gradient descent (@cor:gdes-iteration-count): a factor of about $400$ for $\kappa = 10^4$. @sec:nest-strong closes this gap for every strongly convex L-smooth function.

::: check chk:nest-lower-bounds
Take $L = 4$ and $n = 3$ in @eq:nest-worst. Write the matrix $A_3$ and the vector $b$, find the minimizer $x^*$ and $f_3^*$, and check the formulas of @prop:nest-worst-function. Then let a first-order method start at $x_0 = 0$. Which entries of $x_1$ can be nonzero, and what is the least value of $f_3$ that $x_1$ can have?
:::
