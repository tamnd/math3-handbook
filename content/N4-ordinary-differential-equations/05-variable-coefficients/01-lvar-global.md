---
title: Linear systems exist for all time
---

Chapter 2 solved $\mathbf{x}' = A\mathbf{x}$ with a constant matrix $A$ by the matrix exponential. From now on the matrix may depend on the time. There is no formula for the solutions in general, but the structure of the solution set stays the same, and this structure is the subject of the chapter. The first fact is that a linear system has no blow-up: its solutions live as long as its coefficients.

## The theorem

Let $J$ be an open interval, and let $A \colon J \to \mathbb{R}^{n \times n}$ and $\mathbf{b} \colon J \to \mathbb{R}^n$ be continuous. We study the system
$$ \mathbf{x}' = A(t) \mathbf{x} + \mathbf{b}(t) , \qquad t \in J , $$ {#eq:lvar-system}
and the homogeneous system
$$ \mathbf{x}' = A(t) \mathbf{x} . $$ {#eq:lvar-homogeneous}
A solution is a differentiable function on a subinterval of $J$ that satisfies the equation there. We use the operator norm $\lVert A(t) \rVert$ that belongs to a norm on $\mathbb{R}^n$.

::: theorem thm:lvar-global (Linear systems exist on the whole interval)
For each $t_0 \in J$ and each $\boldsymbol{\xi} \in \mathbb{R}^n$ there is exactly one solution of @eq:lvar-system on all of $J$ with $\mathbf{x}(t_0) = \boldsymbol{\xi}$. For $t \in J$ it satisfies
$$ \lVert \mathbf{x}(t) \rVert \le \Big( \lVert \boldsymbol{\xi} \rVert + \Big| \int_{t_0}^t \lVert \mathbf{b}(s) \rVert \, ds \Big| \Big) \exp \Big| \int_{t_0}^t \lVert A(s) \rVert \, ds \Big| . $$ {#eq:lvar-bound}
:::

::: proof
The field $\mathbf{f}(t, \mathbf{x}) = A(t)\mathbf{x} + \mathbf{b}(t)$ is continuous on $U = J \times \mathbb{R}^n$. On a compact interval $K \subset J$ the number $L = \max_K \lVert A \rVert$ is finite, and
$$ \lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert = \lVert A(t)(\mathbf{x} - \mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert \qquad (t \in K) . $$
So $\mathbf{f}$ is locally Lipschitz in $\mathbf{x}$, and by @thm:exu-maximal there is exactly one maximal solution with $\mathbf{x}(t_0) = \boldsymbol{\xi}$. Each solution is a restriction of it. Since $\lVert \mathbf{f}(t, \mathbf{x}) \rVert \le \lVert \mathbf{b}(t) \rVert + \lVert A(t) \rVert \, \lVert \mathbf{x} \rVert$, the field has linear growth, and @prop:exu-linear-growth says that the maximal solution exists on all of $J$.

For the bound, let $t \ge t_0$. The integral form of the equation gives
$$ \lVert \mathbf{x}(t) \rVert \le \lVert \boldsymbol{\xi} \rVert + \int_{t_0}^t \lVert \mathbf{b}(s) \rVert \, ds + \int_{t_0}^t \lVert A(s) \rVert \, \lVert \mathbf{x}(s) \rVert \, ds . $$
The first two terms form an increasing function of $t$, so the last part of @thm:dep-gronwall gives @eq:lvar-bound. For $t < t_0$ apply the same argument to $\mathbf{y}(s) = \mathbf{x}(t_0 - s)$, which solves the system with $-A(t_0 - s)$ and $-\mathbf{b}(t_0 - s)$.
:::

The theorem fails for nonlinear equations with smooth coefficients. The solution of $x' = x^2$ with $x(0) = 1$ is $1/(1 - t)$, which leaves every bounded set before $t = 1$, although the field is a polynomial. A linear system cannot do this. Its solutions can become large only at an end of $J$, where $A$ or $\mathbf{b}$ may become large.

A second consequence is that the set of all solutions on $J$ has the same description for every initial time. Each solution on $J$ is fixed by its value at any one point of $J$, and each value at any point is taken by a solution on $J$. In the next section this becomes a statement about a vector space.

## Equations of order n

A linear equation of order $n$ with continuous coefficients $p_0, \dots, p_{n-1}$ and $g$ on $J$ is
$$ y^{(n)} + p_{n-1}(t) y^{(n-1)} + \dots + p_1(t) y' + p_0(t) y = g(t) . $$ {#eq:lvar-order-n}
With $\mathbf{x} = (y, y', \dots, y^{(n-1)})$ it becomes a system @eq:lvar-system. The matrix $A(t)$ is the companion matrix @eq:lsys-companion with $p_k(t)$ in place of $a_k$, and $\mathbf{b}(t) = (0, \dots, 0, g(t))$. A function $y$ solves @eq:lvar-order-n exactly when $\mathbf{x}$ solves the system, so @thm:lvar-global gives exactly one solution on $J$ for given values $y(t_0), y'(t_0), \dots, y^{(n-1)}(t_0)$.

The leading coefficient of @eq:lvar-order-n is $1$. An equation $a(t) y'' + b(t) y' + c(t) y = 0$ is of this form only after division by $a(t)$, and so only on an interval where $a$ has no zero. The zeros of $a$ divide the line into intervals, and the theorem holds on each of them. At a zero of $a$ the solutions may become infinite. Chapter 6 studies these singular points.

::: example ex:lvar-legendre (Legendre's equation of degree one)
The equation $(1 - t^2) y'' - 2t y' + 2y = 0$ has the leading coefficient $1 - t^2$, with zeros at $\pm 1$. On $J = (-1, 1)$ it is
$$ y'' - \frac{2t}{1 - t^2} y' + \frac{2}{1 - t^2} y = 0 , $$
with continuous coefficients, and all solutions exist on all of $(-1, 1)$. One solution is $y = t$, which extends to $\mathbb{R}$. Another one is
$$ Q_1(t) = \frac{t}{2} \ln \frac{1 + t}{1 - t} - 1 , $$
which we derive in @sec:lvar-second-order. With $L(t) = \frac12 \ln \frac{1 + t}{1 - t}$ we have $L' = 1/(1 - t^2)$, and a direct computation gives
$$ (1 - t^2) Q_1'' - 2t Q_1' + 2 Q_1 = 1 + \frac{1 + t^2}{1 - t^2} - \frac{2t^2}{1 - t^2} - 2 = 0 . $$
As $t \to 1$, $Q_1(t) \to \infty$. So the solution exists on the whole interval $(-1, 1)$, as the theorem says, and it does not extend past its end.
:::

::: example ex:lvar-airy (Airy's equation)
The equation $y'' = t y$ of @ex:foe-airy has the coefficients $p_1 = 0$ and $p_0 = -t$, continuous on $\mathbb{R}$. So each solution exists for all $t \in \mathbb{R}$. The bound @eq:lvar-bound with the norm $\lVert (y, y') \rVert = \max(|y|, |y'|)$ and $\lVert A(t) \rVert = \max(1, |t|)$ gives $|y(t)| \le C e^{t^2/2}$ for $|t| \ge 1$. The true growth of the Airy functions is like $e^{\frac23 t^{3/2}}$, much smaller. The bound of Grönwall's inequality is often far from the truth, but it is enough to exclude blow-up.
:::

::: check chk:lvar-global
1. On which intervals does @thm:lvar-global apply to $t y'' + y' + t y = 0$?
2. Why does the proof of @thm:lvar-global not work for $x' = x^2$?
3. Use @eq:lvar-bound to bound the solution of $x' = (\sin t) x$ with $x(0) = 1$, and compare with the exact solution.
:::
