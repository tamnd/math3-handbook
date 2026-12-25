---
title: The rate for L-smooth convex functions
---

In this section $f$ is convex and L-smooth, and it has a minimizer $x^*$, so that $f^* = f(x^*)$ and $\nabla f(x^*) = 0$. We prove that gradient descent with the step $1/L$ brings the gap down at least like $1/k$. The proof is an inequality for one step and then a sum that telescopes, the pattern of all later rate proofs of this volume.

## The iterates do not move away

::: proposition prop:gdes-monotone-distance (The iterates do not move away from a minimizer) {lean="none: the proof needs the co coercivity of the gradient, which Mathlib does not have"}
Let $f$ be convex and L-smooth, let $x^*$ be a minimizer of $f$, and let $0 < t \le 2/L$. Then the iterates of @eq:gdes-iteration with $t_k = t$ satisfy
$$ \lVert x_{k+1} - x^* \rVert^2 \le \lVert x_k - x^* \rVert^2 - t \Big( \frac{2}{L} - t \Big) \lVert \nabla f(x_k) \rVert^2 . $$ {#eq:gdes-monotone-distance}
In particular $\lVert x_{k+1} - x^* \rVert \le \lVert x_k - x^* \rVert$.
:::

::: proof
Write $g_k = \nabla f(x_k)$. Expand the square:
$$ \lVert x_{k+1} - x^* \rVert^2 = \lVert x_k - x^* - t g_k \rVert^2 = \lVert x_k - x^* \rVert^2 - 2t \langle g_k, x_k - x^* \rangle + t^2 \lVert g_k \rVert^2 . $$
Co-coercivity (@prop:cvxf-cocoercive) with $x = x_k$, $y = x^*$ and $\nabla f(x^*) = 0$ gives $\langle g_k, x_k - x^* \rangle \ge \frac1L \lVert g_k \rVert^2$. Since $t > 0$,
$$ \lVert x_{k+1} - x^* \rVert^2 \le \lVert x_k - x^* \rVert^2 - \frac{2t}{L} \lVert g_k \rVert^2 + t^2 \lVert g_k \rVert^2 , $$
which is @eq:gdes-monotone-distance. For $t \le 2/L$ the last term of @eq:gdes-monotone-distance is not positive.
:::

So all iterates lie in the ball with center $x^*$ and radius $\lVert x_0 - x^* \rVert$, for each minimizer $x^*$.

## The rate

::: theorem thm:gdes-convex-rate (Rate of gradient descent for convex functions) {lean="none: Mathlib has no convergence rates for gradient descent, and the proof needs a long telescoping argument"}
Let $f$ be convex and L-smooth with a minimizer $x^*$. Gradient descent with the fixed step $t = 1/L$ satisfies, for each $k \ge 1$,
$$ f(x_k) - f^* \le \frac{L \lVert x_0 - x^* \rVert^2}{2k} . $$ {#eq:gdes-convex-rate}
:::

The proof follows a plan in two steps.

1. The one-step inequality. For each $k \ge 0$,
$$ f(x_{k+1}) - f^* \le \frac{L}{2} \Big( \lVert x_k - x^* \rVert^2 - \lVert x_{k+1} - x^* \rVert^2 \Big) . $$ {#eq:gdes-basic}
It comes from the descent lemma and from convexity.
2. The sum. Add @eq:gdes-basic for $j = 0, \dots, k - 1$. The right sides telescope to at most $\frac{L}{2} \lVert x_0 - x^* \rVert^2$. Since the values $f(x_j)$ fall, the left side is at least $k (f(x_k) - f^*)$.

::: proof
Step 1. Write $g = \nabla f(x_k)$. The sufficient decrease @eq:cvxf-sufficient-decrease gives
$$ f(x_{k+1}) \le f(x_k) - \frac{1}{2L} \lVert g \rVert^2 . $$
The first-order condition for convexity, @eq:cvxf-first-order with $x = x_k$ and $y = x^*$, gives $f(x_k) \le f^* + \langle g, x_k - x^* \rangle$. Together,
$$ f(x_{k+1}) - f^* \le \langle g, x_k - x^* \rangle - \frac{1}{2L} \lVert g \rVert^2 . $$
Now complete the square. With $a = x_k - x^*$ and $x_{k+1} - x^* = a - g/L$,
$$ \frac{L}{2} \Big( \lVert a \rVert^2 - \lVert a - \tfrac1L g \rVert^2 \Big) = \frac{L}{2} \Big( \frac2L \langle g, a \rangle - \frac{1}{L^2} \lVert g \rVert^2 \Big) = \langle g, a \rangle - \frac{1}{2L} \lVert g \rVert^2 . $$
So the right side above equals the right side of @eq:gdes-basic.

Step 2. Add @eq:gdes-basic for $j = 0, 1, \dots, k - 1$:
$$ \sum_{j=1}^{k} \big( f(x_j) - f^* \big) \le \frac{L}{2} \Big( \lVert x_0 - x^* \rVert^2 - \lVert x_k - x^* \rVert^2 \Big) \le \frac{L}{2} \lVert x_0 - x^* \rVert^2 . $$
By @prop:gdes-one-step with $t = 1/L$, the values fall: $f(x_k) \le f(x_j)$ for $j \le k$. So the sum on the left is at least $k (f(x_k) - f^*)$. Divide by $k$.
:::

The bound holds for each minimizer, and it does not depend on the dimension $n$. @exr:gdes-convex-rate-proof extends it to each fixed step $t \in (0, 1/L]$, with the bound $\lVert x_0 - x^* \rVert^2 / (2tk)$.

## Sublinear convergence

A sequence of errors $e_k \to 0$ shows **sublinear convergence** when it tends to $0$ more slowly than every geometric sequence, as $c/k$ or $c/k^2$ do. On a plot of $\log e_k$ against $\log k$, the error $c/k^p$ is a line of slope $-p$, and for $c/k$ each new digit costs ten times the steps of the one before.

Is the rate $1/k$ what happens? The linear rate of @sec:gdes-strong depends on $\mu$, and for a small $\mu$ it says little. @fig:gdes-sublinear shows such a case. The function
$$ f(x) = \frac12 \sum_{i=0}^{29} 2^{-i} x_i^2 \qquad \text{on } \mathbb{R}^{30} $$ {#eq:gdes-octaves}
has $L = 1$ and $\mu = 2^{-29} \approx 1.9 \cdot 10^{-9}$. Gradient descent with $t = 1$ from $x_0 = (1, \dots, 1)$ multiplies the coordinate $x_i$ by $1 - 2^{-i}$ in each step. So
$$ f(x_k) = \frac12 \sum_{i=0}^{29} 2^{-i} \big( 1 - 2^{-i} \big)^{2k} . $$
The bound @eq:gdes-convex-rate is $15/k$. The product $k f(x_k)$ is $0.238$ at $k = 1$, $0.3589$ at $k = 100$ and $0.3606$ at $k = 10^5$ (`TestConvexRate`).

::: figure fig:gdes-sublinear {fig=c4-gdes-sublinear width=0.8}
Gradient descent with $t = 1/L$ on @eq:gdes-octaves from $(1, \dots, 1)$, on logarithmic axes. The bound $15/k$ of @thm:gdes-convex-rate is a line of slope $-1$. The gap $f(x_k)$ bends at first, and from about $k = 100$ on it runs parallel to the bound, at about $0.36/k$.
:::

The term of the coordinate $i$ is at most $\frac12 \lambda e^{-2k\lambda}$ with $\lambda = 2^{-i}$. After $k$ steps the terms with $\lambda$ much larger than $1/k$ are gone. The terms with $\lambda < 1/k$ add up to less than $1/k$, and the few terms with $\lambda$ near $1/k$ add an amount of the order $1/k$. Each octave of curvatures is cleared in its turn. The rate $1/k$ is not the best for a first-order method: Chapter 7 reaches the order $1/k^2$.

## Nonconvex functions

Without convexity there is no gap to bound. But the descent lemma needs no convexity, and the sufficient decrease gives a rate for the norm of the gradient.

::: theorem thm:gdes-nonconvex-rate (Rate of gradient descent for nonconvex functions)
Let $f$ be L-smooth and bounded below, with $f_{\inf} = \inf f$. Gradient descent with the fixed step $t = 1/L$ satisfies, for each $k \ge 1$,
$$ \min_{0 \le j < k} \lVert \nabla f(x_j) \rVert^2 \le \frac{2L \big( f(x_0) - f_{\inf} \big)}{k} . $$ {#eq:gdes-nonconvex-rate}
Moreover $\nabla f(x_k) \to 0$.
:::

::: proof
By @eq:cvxf-sufficient-decrease, $\frac{1}{2L} \lVert \nabla f(x_j) \rVert^2 \le f(x_j) - f(x_{j+1})$ for each $j$. Add these inequalities for $j = 0, \dots, k - 1$. The right sides telescope:
$$ \frac{1}{2L} \sum_{j=0}^{k-1} \lVert \nabla f(x_j) \rVert^2 \le f(x_0) - f(x_k) \le f(x_0) - f_{\inf} . $$
The minimum of $k$ numbers is at most their mean, which gives @eq:gdes-nonconvex-rate. The bound on the partial sums holds for every $k$, so the series $\sum_j \lVert \nabla f(x_j) \rVert^2$ converges, and its terms tend to $0$.
:::

::: lean thm:gdes-nonconvex-rate
:::

The theorem gives an approximate critical point among the first $k$ iterates, not a point near a minimum. Take
$$ f(x, y) = 1 - \cos x + \tfrac12 (1 - \cos 3y) , $$
with the Hessian $\operatorname{diag}(\cos x, \frac92 \cos 3y)$, so $L = \frac92$ by the mean value inequality (@thm:mean-value-inequality). From $(\pi, 1)$ the first coordinate stays at $\pi$, since $\sin \pi = 0$, and the iterates converge to the saddle point $(\pi, 0)$, where the Hessian is $\operatorname{diag}(-1, \frac92)$. Chapter 12 returns to saddle points and uses @thm:gdes-nonconvex-rate.

::: check chk:gdes-convex
Gradient descent with $t = 1/L$ runs on a convex function with $L = 2$, from a point at the distance $3$ from a minimizer. How many steps does @thm:gdes-convex-rate need to guarantee $f(x_k) - f^* \le 10^{-2}$? What does @prop:gdes-monotone-distance say about the position of the iterates?
:::
