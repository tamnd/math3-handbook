---
title: Strong convexity and linear convergence
---

In this section $f$ is strongly convex with the modulus $\mu$ and L-smooth, with $0 < \mu \le L$. Its ratio $\kappa = L / \mu \ge 1$ is the [[condition-number|condition number]] of $f$; for a quadratic it is the condition number of the Hessian. It has exactly one minimizer $x^*$ (@sec:cvxf-strong-smooth). We prove that gradient descent converges linearly, with about $\kappa$ steps per decimal digit.

## The linear rate

::: theorem thm:gdes-strong-rate (Linear rate of gradient descent)
Let $f$ be strongly convex with the modulus $\mu$ and L-smooth. Gradient descent with the fixed step $t = 1/L$ satisfies, for each $k \ge 0$,
$$ f(x_k) - f^* \le \Big( 1 - \frac{\mu}{L} \Big)^k \big( f(x_0) - f^* \big) $$ {#eq:gdes-strong-rate}
and
$$ \lVert x_k - x^* \rVert^2 \le \frac{2}{\mu} \Big( 1 - \frac{\mu}{L} \Big)^k \big( f(x_0) - f^* \big) . $$
:::

::: proof
The proof has one step. By the sufficient decrease @eq:cvxf-sufficient-decrease and by @eq:cvxf-pl, which says $\lVert \nabla f(x_k) \rVert^2 \ge 2\mu (f(x_k) - f^*)$,
$$ f(x_{k+1}) - f^* \le f(x_k) - f^* - \frac{1}{2L} \lVert \nabla f(x_k) \rVert^2 \le \Big( 1 - \frac{\mu}{L} \Big) \big( f(x_k) - f^* \big) . $$
Apply this $k$ times. For the distance, the lower bound @eq:cvxf-strong-lower at the point $x^*$, where $\nabla f(x^*) = 0$, gives $f(x_k) - f^* \ge \frac{\mu}{2} \lVert x_k - x^* \rVert^2$.
:::

::: lean thm:gdes-strong-rate
:::

The one-step inequality contracts the gap by the factor $1 - 1/\kappa$, so on a plot of $\log(f(x_k) - f^*)$ against $k$ the bound is a line of slope $\log(1 - 1/\kappa)$.

The proof used strong convexity only through @eq:cvxf-pl. So the same lines give a linear rate for every L-smooth function that satisfies @eq:cvxf-pl, convex or not, as Polyak observed [@polyak1963]. This is the [Polyak-Łojasiewicz inequality]{.idx}; @exr:gdes-pl-nonconvex gives an example.

@fig:gdes-linear shows the rate on the valley @eq:gdes-valley. With $t = 1/L = 1/\kappa$, the map @eq:gdes-valley-step removes $y$ in the first step and multiplies $x$ by $1 - 1/\kappa$, so the gap falls by $(1 - 1/\kappa)^2$ per step. The next proposition explains the square: the distance contracts by $1 - 1/\kappa$, and the gap of a quadratic is a squared distance.

::: figure fig:gdes-linear {fig=c4-gdes-linear width=0.8}
The gap $f(x_k) - f^*$ of gradient descent with $t = 1/L$ on $\frac12 (x^2 + \kappa y^2)$ from $(1, 1)$, for $\kappa = 10$, $100$ and $1000$, on a logarithmic scale, from $k = 1$. The three lines have the slopes $2 \log_{10}(1 - 1/\kappa)$, about $-0.092$, $-0.0087$ and $-0.00087$ per step. Ten times the condition number costs about ten times the steps per digit. For $\kappa = 100$ the gap falls below $10^{-6}$ at $k = 653$.
:::

## The step as a contraction

For a function of class $C^2$ the step of gradient descent is a [[metric-contraction|contraction]] of $\mathbb{R}^n$, and Banach's fixed point theorem (@thm:cmap-banach) gives the rate of the distance.

::: proposition prop:gdes-contraction (The step of gradient descent is a contraction) {lean="none: Mathlib has no Hessian bounds for functions of several variables"}
Let $f$ be of class $C^2$ with $\mu I \preceq \nabla^2 f(x) \preceq L I$ for all $x$, where $0 < \mu \le L$. For $t > 0$ let $T(x) = x - t \nabla f(x)$. Then $T$ is Lipschitz with the constant
$$ q(t) = \max \big( \lvert 1 - t\mu \rvert , \lvert 1 - tL \rvert \big) . $$ {#eq:gdes-contraction-factor}
For $0 < t < 2/L$ we have $q(t) < 1$, and the iterates of gradient descent with the step $t$ satisfy
$$ \lVert x_k - x^* \rVert \le q(t)^k \lVert x_0 - x^* \rVert . $$
:::

::: proof
The derivative of $T$ is $DT(x) = I - t \nabla^2 f(x)$. It is a symmetric matrix, and its eigenvalues are $1 - t\lambda$ for the eigenvalues $\lambda$ of $\nabla^2 f(x)$, which lie in $[\mu, L]$. The function $\lambda \mapsto \lvert 1 - t\lambda \rvert$ is convex, so on $[\mu, L]$ it is largest at an end. So the operator norm of $DT(x)$, the largest $\lvert 1 - t\lambda \rvert$, is at most $q(t)$. By the mean value inequality (@thm:mean-value-inequality), $\lVert T(x) - T(y) \rVert \le q(t) \lVert x - y \rVert$.

For $0 < t < 2/L$ we have $-1 < 1 - tL \le 1 - t\mu < 1$, so $q(t) < 1$. The map $T$ is then a contraction of the complete metric space $\mathbb{R}^n$. The point $x^*$ is a fixed point of $T$, since $\nabla f(x^*) = 0$. So $\lVert x_{k+1} - x^* \rVert = \lVert T(x_k) - T(x^*) \rVert \le q(t) \lVert x_k - x^* \rVert$, and we apply this $k$ times. By @thm:cmap-banach, $x^*$ is the only fixed point, and the iterates converge to it from each start.
:::

The constant $q(t)$ cannot be improved: on the valley the map @eq:gdes-valley-step multiplies the coordinates by $1 - t$ and $1 - \kappa t$, so $q(t)$ is attained along an axis. For a quadratic whose largest eigenvalue is $L$ and $t > 2/L$, the iterates diverge from almost every start, as in @fig:gdes-step-sizes; @exr:gdes-quadratic-steps proves this.

## The best fixed step

::: proposition prop:gdes-optimal-step (The best fixed step)
The factor $q(t)$ of @eq:gdes-contraction-factor is smallest at $t = 2/(\mu + L)$, where
$$ q \Big( \frac{2}{\mu + L} \Big) = \frac{L - \mu}{L + \mu} = \frac{\kappa - 1}{\kappa + 1} . $$
So under the hypotheses of @prop:gdes-contraction, gradient descent with the step $2/(\mu + L)$ satisfies $\lVert x_k - x^* \rVert \le \big( \frac{\kappa - 1}{\kappa + 1} \big)^k \lVert x_0 - x^* \rVert$.
:::

::: proof
For $t \le 1/L$ the factor is $q(t) = 1 - t\mu$, which falls as $t$ grows. For $t \ge 1/\mu$ it is $q(t) = tL - 1$, which grows with $t$. Between $1/L$ and $1/\mu$, the term $1 - t\mu$ falls and the term $tL - 1$ grows, and $q(t)$ is the larger of the two. So the minimum is where they are equal: $1 - t\mu = tL - 1$, that is $t = 2/(\mu + L)$. There $q = 1 - 2\mu/(\mu + L) = (L - \mu)/(L + \mu)$. Divide by $\mu$.
:::

::: lean prop:gdes-optimal-step
:::

The best step balances the flat and the steep direction, which then contract by the same factor with opposite signs. For $\kappa = 10$ the step is $2/11$, and from $(10, 1)$ the iterates are $(\frac{9}{11})^k (10, (-1)^k)$, so $f(x_k) = 55 \, (\frac{81}{121})^k$. This falls below $10^{-3}$ at $k = 28$, against $52$ steps for the step $1/L$. For large $\kappa$ its factor is about $1 - 2/\kappa$, so it is about twice as fast as the step $1/L$, but not faster in order (`TestOptimalStep`).

The best step needs $\mu$, which is often unknown; exact line search avoids this (@sec:gdes-line-search). The same rate holds without the $C^2$ hypothesis, as @exr:gdes-strong-rate-proof shows.

## Steps for a tolerance

::: corollary cor:gdes-iteration-count (Steps for a tolerance) {lean="none: the proof needs the convergence rates of gradient descent, which Mathlib does not have"}
Let $\varepsilon > 0$ and $\delta > 0$.

1. If $f$ is convex and L-smooth with a minimizer $x^*$, gradient descent with $t = 1/L$ has $f(x_k) - f^* \le \varepsilon$ for all $k \ge L \lVert x_0 - x^* \rVert^2 / (2\varepsilon)$.
2. If $f$ is also strongly convex with the modulus $\mu$, the step $t = 1/L$ gives $f(x_k) - f^* \le \varepsilon$ for all $k \ge \kappa \log \big( (f(x_0) - f^*)/\varepsilon \big)$.
3. Under the hypotheses of @prop:gdes-contraction, the step $t = 2/(\mu + L)$ gives $\lVert x_k - x^* \rVert \le \delta$ for all $k \ge \frac{\kappa + 1}{2} \log \big( \lVert x_0 - x^* \rVert / \delta \big)$.
:::

::: proof
Part 1 is @eq:gdes-convex-rate. For parts 2 and 3 we use $1 - s \le e^{-s}$ for real $s$. In part 2, $(1 - 1/\kappa)^k \le e^{-k/\kappa} \le \varepsilon / (f(x_0) - f^*)$ for the given $k$, and @eq:gdes-strong-rate gives the claim. In part 3, $\frac{\kappa - 1}{\kappa + 1} = 1 - \frac{2}{\kappa + 1}$, so the factor after $k$ steps is at most $e^{-2k/(\kappa + 1)} \le \delta / \lVert x_0 - x^* \rVert$, and @prop:gdes-optimal-step gives the claim.
:::

So each decimal digit of the gap costs at most $\kappa \log 10 \approx 2.3 \kappa$ steps, and each digit of the distance about $1.15 (\kappa + 1)$ steps. The bounds can be pessimistic by a small factor. On the valley with $\kappa = 10$ from $(10, 1)$, part 2 asks for $10 \log(55 / 10^{-3}) \approx 109$ steps, and $52$ are enough. For $\kappa = 100$ from $(1, 1)$ and $\varepsilon = 10^{-6}$, part 2 asks for about $1774$ steps, and $653$ are enough. The gap of a quadratic falls with the square of the factor of the theorem; @exr:gdes-step-counts compares the counts.

A change of variables can reduce $\kappa$ (@sec:gdes-practice), and the momentum methods of Chapter 7 need only about $\sqrt{\kappa}$ steps per digit.

::: check chk:gdes-strong
Let $f(x, y) = 2x^2 + 2xy + 2y^2$. Find $\mu$, $L$ and $\kappa$. What is the best fixed step, and by which factor does the distance to the minimizer shrink in each step with it? About how many steps does this step need to reduce the distance by the factor $10^{-6}$?
:::
