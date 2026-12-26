---
title: Strong convexity and L-smoothness
---

Convexity says that a function curves upward, but not by how much. The rates of the methods in Chapters 6 to 8 depend on two numbers that bound the curvature of $f$ from below and from above.

## Two quadratic bounds

In this section $f \colon \mathbb{R}^n \to \mathbb{R}$ is differentiable.

::: definition def:cvxf-strongly-convex (Strongly convex function)
Let $\mu > 0$. The function $f$ is **strongly convex** with the modulus $\mu$ when $f(x) - \frac{\mu}{2} \lVert x \rVert^2$ is convex.
:::

::: lean def:cvxf-strongly-convex
:::

::: definition def:cvxf-l-smooth (L-smooth function)
Let $L > 0$. The function $f$ is **L-smooth** when its gradient is a [[lipschitz-map|Lipschitz map]] with the constant $L$: $\lVert \nabla f(x) - \nabla f(y) \rVert \le L \lVert x - y \rVert$ for all $x, y$.
:::

::: lean def:cvxf-l-smooth
:::

A strongly convex function is strictly convex. The function $\frac{\mu}{2} \lVert x \rVert^2$ itself is strongly convex with the modulus $\mu$, and it is $\mu$-smooth, since its gradient is $\mu x$. The function $e^x$ on $\mathbb{R}$ is strictly convex but not strongly convex, since $e^x - \frac{\mu}{2} x^2$ has the second derivative $e^x - \mu < 0$ for $x < \log \mu$. It is not L-smooth either, since $e^x$ grows faster than any linear function.

::: proposition prop:cvxf-strong-quadratic-bound (The quadratic lower bound)
Let $f$ be strongly convex with the modulus $\mu$. Then for all $x, y$
$$ f(y) \ge f(x) + \langle \nabla f(x), y - x \rangle + \frac{\mu}{2} \lVert y - x \rVert^2 . $$ {#eq:cvxf-strong-lower}
:::

::: proof
The function $g(x) = f(x) - \frac{\mu}{2} \lVert x \rVert^2$ is convex, with $\nabla g(x) = \nabla f(x) - \mu x$. By @eq:cvxf-first-order for $g$,
$$ f(y) - \frac{\mu}{2} \lVert y \rVert^2 \ge f(x) - \frac{\mu}{2} \lVert x \rVert^2 + \langle \nabla f(x) - \mu x, y - x \rangle . $$
Since $\lVert y \rVert^2 - \lVert x \rVert^2 - 2 \langle x, y - x \rangle = \lVert y - x \rVert^2$, this is @eq:cvxf-strong-lower.
:::

::: lean prop:cvxf-strong-quadratic-bound
:::

::: theorem thm:cvxf-descent-lemma (Descent lemma)
Let $f$ be L-smooth. Then for all $x, y$
$$ f(y) \le f(x) + \langle \nabla f(x), y - x \rangle + \frac{L}{2} \lVert y - x \rVert^2 . $$ {#eq:cvxf-descent}
:::

::: proof
Let $\varphi(t) = f(x + t(y - x))$, so that $\varphi'(t) = \langle \nabla f(x + t(y - x)), y - x \rangle$. By the fundamental theorem of calculus,
$$ f(y) - f(x) - \langle \nabla f(x), y - x \rangle = \int_0^1 \langle \nabla f(x + t(y - x)) - \nabla f(x), y - x \rangle \, dt . $$
By the Cauchy-Schwarz inequality and the Lipschitz condition, the integrand is at most $L t \lVert y - x \rVert^2$, and $\int_0^1 L t \, dt = \frac{L}{2}$.
:::

::: lean thm:cvxf-descent-lemma
:::

The **descent lemma** needs no convexity. @fig:cvxf-strong-smooth shows the two bounds together. At each point $x$, the graph of a function that is $\mu$-strongly convex and L-smooth lies between two parabolas that touch it at $x$, with the curvatures $\mu$ and $L$.

::: figure fig:cvxf-strong-smooth {fig=c4-cvxf-strong-smooth width=0.8}
The function $f(x) = \log(1 + e^x) + \frac{1}{10} x^2$ is strongly convex with $\mu = 0.2$ and L-smooth with $L = 0.45$. At $x = 1$ its graph lies between the lower parabola of @eq:cvxf-strong-lower and the upper parabola of @eq:cvxf-descent. Both touch the graph at $x = 1$, and both have the tangent line there, drawn thin, as their common tangent.
:::

The name comes from the use of @eq:cvxf-descent in Chapter 6. Take $y = x - \frac1L \nabla f(x)$, a step of gradient descent. Then
$$ f(y) \le f(x) - \frac1L \lVert \nabla f(x) \rVert^2 + \frac{1}{2L} \lVert \nabla f(x) \rVert^2 = f(x) - \frac{1}{2L} \lVert \nabla f(x) \rVert^2 . $$ {#eq:cvxf-sufficient-decrease}
So each step lowers $f$ by at least $\frac{1}{2L} \lVert \nabla f(x) \rVert^2$. The lower bound gives the matching statement about the distance to the minimum. Minimize the right side of @eq:cvxf-strong-lower over $y$: the minimum is at $y = x - \frac{1}{\mu} \nabla f(x)$, with the value $f(x) - \frac{1}{2\mu} \lVert \nabla f(x) \rVert^2$. So a strongly convex $f$ has
$$ f(x) - \inf f \le \frac{1}{2\mu} \lVert \nabla f(x) \rVert^2 \qquad \text{for all } x . $$ {#eq:cvxf-pl}
A small gradient guarantees a value close to the minimum. Together, @eq:cvxf-sufficient-decrease and @eq:cvxf-pl give the linear rate of gradient descent in Chapter 6: each step removes at least the fraction $\mu / L$ of the gap $f(x) - \inf f$.

A strongly convex function has exactly one minimizer. By @eq:cvxf-strong-lower it grows at least like $\frac{\mu}{2} \lVert y \rVert^2$ for large $y$, so it is coercive and has a minimum by @prop:ext-coercive-min, and the minimum is unique by @prop:cvxf-minimizers.

## The Hessian bounds

For a matrix inequality, $A \preceq B$ means that $B - A$ is positive semidefinite.

::: proposition prop:cvxf-hessian-bounds (Strong convexity and smoothness by the Hessian) {lean="none: Mathlib has no Hessian test for convexity in several variables"}
Let $f$ be of class $C^2$, and let $0 < \mu \le L$.

1. The function $f$ is strongly convex with the modulus $\mu$ if and only if $\mu I \preceq \nabla^2 f(x)$ for all $x$.
2. If $f$ is convex, it is L-smooth if and only if $\nabla^2 f(x) \preceq L I$ for all $x$.
:::

::: proof
1. The Hessian of $f(x) - \frac{\mu}{2} \lVert x \rVert^2$ is $\nabla^2 f(x) - \mu I$. Apply @prop:cvxf-hessian-test.
2. Let $\nabla^2 f(x) \preceq LI$. Since $f$ is convex, also $0 \preceq \nabla^2 f(x)$, so the eigenvalues of $\nabla^2 f(x)$ lie in $[0, L]$ and its operator norm is at most $L$. By the mean value inequality of N2 (@thm:mean-value-inequality) for the map $\nabla f$, whose derivative is $\nabla^2 f$, $\lVert \nabla f(x) - \nabla f(y) \rVert \le L \lVert x - y \rVert$. Conversely, if $\nabla f$ is L-Lipschitz, then $\lVert \nabla^2 f(x) v \rVert = \lim_{t \to 0} \lVert \nabla f(x + tv) - \nabla f(x) \rVert / t \le L \lVert v \rVert$, so $v^{\mathsf T} \nabla^2 f(x) v \le L \lVert v \rVert^2$.
:::

For the quadratic $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with a symmetric positive definite $A$, the Hessian is $A$ at every point. By the theorem of Rayleigh in A1 (@thm:rayleigh), the best constants are $\mu = \lambda_{\min}(A)$ and $L = \lambda_{\max}(A)$. Their ratio $\kappa = L / \mu$ is the [[condition-number|condition number]] of $A$. The program `Smoothness` in `examples/C4/convfn/` finds them by the power method and inverse iteration of `examples/C1/eigen`. @fig:cvxf-level-sets shows the level sets of $\frac12 (x^2 + \kappa y^2)$, ellipses whose axes have the ratio $\sqrt{\kappa}$. Chapter 6 shows that gradient descent needs about $\kappa$ steps to reduce the error by a fixed factor. Chapter 7 shows how to reduce this to about $\sqrt{\kappa}$.

::: figure fig:cvxf-level-sets {fig=c4-cvxf-level-sets width=0.95}
The level sets $\frac12 (x^2 + \kappa y^2) = c$ for $\kappa = 1$, $10$ and $100$. Here $\mu = 1$ and $L = \kappa$. The circles of $\kappa = 1$ become long thin ellipses with the ratio of axes $\sqrt{10} \approx 3.2$ and $10$. The gradient at a point of a thin ellipse points almost across the valley, not along it.
:::

Least squares is the running example of the later chapters. For $f(x) = \frac12 \lVert Ax - b \rVert^2$ the Hessian is $A^{\mathsf T} A$, whose eigenvalues are the squares of the singular values of $A$ (@thm:svd). So $L = \sigma_{\max}(A)^2$, and $f$ is strongly convex with $\mu = \sigma_{\min}(A)^2$ when $A$ has full column rank. The ridge penalty adds $\frac{\lambda}{2} \lVert x \rVert^2$. It moves both constants up by $\lambda$, so the function becomes strongly convex for every $A$, with $\kappa = (\sigma_{\max}^2 + \lambda) / (\sigma_{\min}^2 + \lambda)$, where $\sigma_{\min}$ is the $n$th singular value, $0$ when the rank is below $n$. The C3 volume on numerical linear algebra treats the same problem by factorizations.

## Co-coercivity

For a convex and L-smooth function the gradient has a property stronger than monotonicity. Chapter 6 uses it to prove the rate of gradient descent without strong convexity.

::: proposition prop:cvxf-cocoercive (Co-coercivity of the gradient) {lean="none: the proof needs a chain of bounds on smooth convex functions that Mathlib does not have"}
Let $f$ be convex and L-smooth. Then for all $x, y$
$$ \langle \nabla f(x) - \nabla f(y), x - y \rangle \ge \frac1L \lVert \nabla f(x) - \nabla f(y) \rVert^2 . $$ {#eq:cvxf-cocoercive}
:::

::: proof
@exr:cvxf-cocoercive-proof. The idea: the function $g(z) = f(z) - \langle \nabla f(x), z \rangle$ is convex and L-smooth with its minimum at $z = x$. Apply @eq:cvxf-sufficient-decrease to $g$ at the point $y$.
:::

::: check chk:cvxf-strong-smooth
Let $f(x, y) = 2x^2 + 2xy + 2y^2$. Find the best constants $\mu$ and $L$, and the condition number. What does the descent lemma say for the points $p = (1, 0)$ and $q = (0, 0)$?
:::
