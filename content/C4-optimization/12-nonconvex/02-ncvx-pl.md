---
title: The Polyak-Łojasiewicz inequality
---

The linear rate of Chapter 6 used strong convexity only through one inequality, @eq:cvxf-pl. This section takes that inequality as the assumption. It holds for some functions that are not convex.

## The inequality

::: definition def:ncvx-pl (Polyak-Łojasiewicz inequality)
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be differentiable and bounded below, with $f_{\inf} = \inf f$, and let $\mu > 0$. The function $f$ satisfies the **Polyak-Łojasiewicz inequality** with the constant $\mu$ if
$$ \frac12 \lVert \nabla f(x) \rVert^2 \ge \mu \big( f(x) - f_{\inf} \big) \qquad \text{for all } x . $$ {#eq:ncvx-pl}
:::

::: lean def:ncvx-pl
:::

We also call it the PL inequality. In particular every critical point is a global minimizer: if $\nabla f(x) = 0$, then $f(x) = f_{\inf}$. The minimizers need not be unique, and $f$ need not be convex.

::: proposition prop:ncvx-strongly-convex-pl (Strongly convex functions)
A differentiable function that is $\mu$-strongly convex (@def:cvxf-strongly-convex) satisfies the PL inequality with the constant $\mu$.
:::

::: proof
This is @eq:cvxf-pl. For a fixed $x$, the right side of @eq:cvxf-strong-lower is a quadratic function of $y$, least at $y = x - \nabla f(x)/\mu$, with the value $f(x) - \lVert \nabla f(x) \rVert^2/(2\mu)$. So $f(y)$ is at least this value for every $y$, and so is $f_{\inf}$.
:::

::: lean prop:ncvx-strongly-convex-pl
:::

## A function that is not convex

::: proposition prop:ncvx-pl-example (A nonconvex function with the PL inequality) {lean="none: the PL bound for this function needs a careful estimate of trigonometric terms that is long in Lean"}
The function $f(x) = x^2 + 3 \sin^2 x$ on $\mathbb{R}$ is L-smooth with $L = 8$ and is not convex. It satisfies the PL inequality with the constant $\mu = \frac{1}{32}$.
:::

Here $f'(x) = 2x + 3 \sin 2x$ and $f''(x) = 2 + 6 \cos 2x$. So $-4 \le f'' \le 8$, hence $\lvert f'' \rvert \le 8$ and $f'$ is 8-Lipschitz by the mean value theorem, so $L = 8$. Since $f''(\pi/2) = -4$, $f$ is not convex. The infimum is $f(0) = 0$. The plan of the proof of the PL inequality has two bounds, and @exr:ncvx-pl-example asks for the details.

1. Since $\lvert \sin x \rvert \le \lvert x \rvert$, we have $f(x) \le 4x^2$.
2. The derivative satisfies $\lvert f'(x) \rvert \ge \lvert x \rvert/2$. Check this on three ranges: $\lvert x \rvert \le \pi/2$, where $\sin 2x$ has the sign of $x$; $\pi/2 \le \lvert x \rvert \le 2$, where $\lvert f'(x) \rvert \ge 3\pi - 4\lvert x \rvert$; and $\lvert x \rvert \ge 2$, where $\lvert f'(x) \rvert \ge 2 \lvert x \rvert - 3$.

Together, $\frac12 f'(x)^2 \ge x^2/8 \ge f(x)/32$.

The constant $\frac{1}{32}$ is safe but small. @fig:ncvx-pl plots the ratio $f'(x)^2/(2f(x))$, whose least value is the best constant. It is about $0.1755$, at $x = \pm 2.2017$, the value that @exr:gdes-pl-nonconvex found numerically.

::: figure fig:ncvx-pl {fig=c4-ncvx-pl width=1}
A function that is not convex and satisfies the PL inequality. (a) The graph of $f(x) = x^2 + 3 \sin^2 x$ on $[-4, 4]$. The function $f''(x) = 2 + 6 \cos 2x$ is negative near $\pm \pi/2$, where the graph bends down, but $0$ is the only critical point. (b) The ratio $f'(x)^2/(2f(x))$ on a logarithmic axis. It tends to $8$ at $0$ and has the least value $0.1755$ at $x = \pm 2.2017$. The PL inequality with the constant $\mu$ holds exactly when the ratio stays above $\mu$. The dashed line is the constant $\frac{1}{32}$ of @prop:ncvx-pl-example.
:::

## The linear rate

::: theorem thm:ncvx-pl-linear (Linear rate under the PL inequality)
Let $f$ be L-smooth and satisfy the PL inequality with the constant $\mu$. Gradient descent with the step $t = 1/L$ satisfies
$$ f(x_k) - f_{\inf} \le \Big( 1 - \frac{\mu}{L} \Big)^k \big( f(x_0) - f_{\inf} \big) . $$ {#eq:ncvx-pl-linear}
The iterates converge to a global minimizer $\bar x$ of $f$, and $\lVert x_k - \bar x \rVert \le C q^k$ with $q = \sqrt{1 - \mu/L}$ and a constant $C$.
:::

::: lean thm:ncvx-pl-linear
:::

The plan of the proof follows. @exr:ncvx-pl-linear-proof asks for the details and for the constant $C$.

1. By @eq:cvxf-sufficient-decrease, $f(x_{k+1}) \le f(x_k) - \frac{1}{2L} \lVert \nabla f(x_k) \rVert^2$. The PL inequality bounds the last term by $-\frac{\mu}{L} (f(x_k) - f_{\inf})$. Subtract $f_{\inf}$ to get the factor $1 - \mu/L$ for one step.
2. The length of a step is $\lVert x_{k+1} - x_k \rVert = \lVert \nabla f(x_k) \rVert / L$. By the same decrease bound it is at most $\sqrt{2(f(x_k) - f_{\inf})/L}$, which is at most a constant times $q^k$ by part 1.
3. The lengths are bounded by the terms of a convergent geometric series, so $(x_k)$ is a Cauchy sequence. Its limit $\bar x$ has $f(\bar x) = f_{\inf}$ by continuity, and the tail of the series bounds $\lVert x_k - \bar x \rVert$.

Step 1 is the proof of @thm:gdes-strong-rate with @eq:cvxf-pl in place of strong convexity, as Polyak observed in 1963 [@polyak1963]. Step 3 is new, since the minimizers may form a set, and the limit depends on the start.

## Least squares without full rank

The PL inequality holds for least squares with a matrix of any rank, while strong convexity needs full column rank (@prop:gdes-least-squares-constants).

::: proposition prop:ncvx-least-squares-pl (Least squares satisfies the PL inequality) {lean="none: the constants need singular values of matrices, which Mathlib does not link to smoothness or the PL inequality"}
Let $A$ be a nonzero $m \times n$ matrix of rank $r$ with the singular values $\sigma_1 \ge \dots \ge \sigma_r > 0$, let $b \in \mathbb{R}^m$, and let $f(x) = \frac12 \lVert Ax - b \rVert^2$. Then $f$ is L-smooth with $L = \sigma_1^2$, and it satisfies the PL inequality with the constant $\mu = \sigma_r^2$. Gradient descent with the step $1/\sigma_1^2$ has the rate @eq:ncvx-pl-linear with $\mu/L = (\sigma_r/\sigma_1)^2$.
:::

::: proof
The value of $L$ is @prop:gdes-least-squares-constants. Let $x^*$ be a minimizer, and let $r^* = Ax^* - b$ be its residual, so that $A^{\mathsf T} r^* = 0$ by the normal equations. For any $x$ put $u = A(x - x^*)$. Then $Ax - b = u + r^*$ and $\langle u, r^* \rangle = \langle x - x^*, A^{\mathsf T} r^* \rangle = 0$, so
$$ f(x) - f(x^*) = \frac12 \lVert u + r^* \rVert^2 - \frac12 \lVert r^* \rVert^2 = \frac12 \lVert u \rVert^2 , \qquad \nabla f(x) = A^{\mathsf T}(u + r^*) = A^{\mathsf T} u . $$
Write the [[svd|singular value decomposition]] as $A = \sum_{i \le r} \sigma_i u_i v_i^{\mathsf T}$. The vector $u$ lies in the range of $A$, spanned by $u_1, \dots, u_r$, so $u = \sum_{i \le r} c_i u_i$ and $A^{\mathsf T} u = \sum_{i \le r} \sigma_i c_i v_i$. Hence $\lVert A^{\mathsf T} u \rVert^2 = \sum_i \sigma_i^2 c_i^2 \ge \sigma_r^2 \lVert u \rVert^2$, and
$$ \frac12 \lVert \nabla f(x) \rVert^2 \ge \frac{\sigma_r^2}{2} \lVert u \rVert^2 = \sigma_r^2 \big( f(x) - f(x^*) \big) . $$
The rate follows from @thm:ncvx-pl-linear.
:::

When $r < n$, the minimizers form an affine set of dimension $n - r$, and $f$ is flat along it, so $f$ is not strongly convex. Each step moves $x$ by a vector in the range of $A^{\mathsf T}$, so the limit is the minimizer closest to $x_0$. From $x_0 = 0$ it is $A^+ b$, with the [[pseudoinverse|pseudoinverse]] $A^+$, as @sec:gdes-least-squares found from the singular value decomposition.

## The Łojasiewicz inequality

The PL inequality fails for $f(x) = x^4$: the ratio $f'(x)^2/(2f(x)) = 8x^2$ tends to $0$ at the minimizer. Yet $f'(x) = 4x^3$ is still tied to the value: $\lvert f(x) \rvert^{3/4} = \lvert x \rvert^3 = \frac14 \lvert f'(x) \rvert$. S. Łojasiewicz proved in 1963 that a tie of this kind holds near every critical point $\bar x$ of a real [[analytic-function|analytic function]] [@lojasiewicz1963]. There are an exponent $\theta \in [\frac12, 1)$, a constant $C > 0$ and a neighbourhood $U$ of $\bar x$ with
$$ \lvert f(x) - f(\bar x) \rvert^{\theta} \le C \lVert \nabla f(x) \rVert \qquad \text{for all } x \in U . $$ {#eq:ncvx-lojasiewicz}
The PL inequality is the case $\theta = \frac12$ with $U = \mathbb{R}^n$. For $x^4$ the exponent is $\theta = \frac34$.

K. Kurdyka extended the inequality in 1998 to the functions definable in an o-minimal structure, among them the semialgebraic functions, whose graphs are defined by finitely many polynomial equations and inequalities [@kurdyka1998]. His form replaces the power by a concave function $\psi$ with $\psi(0) = 0$ and $\psi' > 0$, and asks that $\lVert \nabla (\psi \circ (f - f(\bar x)))(x) \rVert \ge 1$ near $\bar x$ where $f(x) > f(\bar x)$. This is the **Kurdyka-Łojasiewicz inequality**, also called the KL inequality. With $\psi(s) = C s^{1 - \theta}/(1 - \theta)$ it is @eq:ncvx-lojasiewicz.

The inequality is the usual tool to prove that the iterates converge to one point. Absil, Mahony and Andrews proved in 2005 that if $f$ is L-smooth and real analytic and the iterates of gradient descent with a step $t \in (0, 2/L)$ have a limit point, then they converge to it [@absil2005]. The proof bounds the length of the path by @eq:ncvx-lojasiewicz, as step 2 above did. Their hat of @sec:ncvx-stationary is smooth but not analytic.

::: check chk:ncvx-pl
Let $f(x) = \frac12 (x_1 + x_2 - 2)^2$ on $\mathbb{R}^2$. Find its minimizers and show that it is not strongly convex. Find $L$ and the PL constant from @prop:ncvx-least-squares-pl. Run one step of gradient descent with $t = 1/L$ from $x_0 = (3, 0)$. Where does it go, and is this the point of the minimizing line closest to $x_0$?
:::
