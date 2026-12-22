---
title: Data and well-posed problems
---

## Three kinds of data

Let $U$ be a bounded open set in $\mathbb{R}^n$ with a boundary of class $C^1$ and the outward unit normal $\nu$. Dirichlet data give the values of $u$ on $\partial U$. Neumann data give the normal derivative $\partial_\nu u$ on $\partial U$. The [[dirichlet-problem]] for the Laplace equation asks for a harmonic function with given Dirichlet data.

Cauchy data give $u$ and all normal derivatives of order less than $m$ on a surface $S$, for an equation of order $m$. For $m = 2$ they give $u$ and $\partial_\nu u$. The **Cauchy problem** asks for a solution near $S$ with given Cauchy data. For an ordinary equation the surface is a point, and the Cauchy problem is the [[initial-value-problem]]. When $S$ is the set $t = 0$ and the equation has order $m$ in $t$, the data are $u$, $u_t$, ..., $\partial_t^{m-1} u$ at the time $0$. For the heat equation the order in $t$ is $1$, and one speaks of the Cauchy problem although only $u(x, 0) = g(x)$ is given.

::: figure fig:pcl-data {fig=n9-pcl-data width=0.95}
Where the data are given for each type. (a) Laplace equation: one condition on the whole boundary. (b) Heat equation on an interval: $u$ at $t = 0$ and one condition at each end. (c) Wave equation on an interval: $u$ and $u_t$ at $t = 0$ and one condition at each end.
:::

@fig:pcl-data shows the data that fit each type, as Chapters 3 to 6 prove. Nothing is given at the final time.

::: definition def:pcl-well-posed (Well-posed problem)
A problem consists of an equation, a set $X$ of data and a set $Y$ of functions in which a solution is sought. On $X$ and $Y$ a distance is given. The problem is a **well-posed problem** if:

1. for each $g \in X$ there is a solution $u \in Y$;
2. for each $g \in X$ there is at most one solution in $Y$;
3. the solution depends continuously on the data: if $g_n \to g$ in $X$, then the solutions satisfy $u_n \to u$ in $Y$.
:::

Hadamard asked for the first two properties in 1902 [@hadamard1902], and his lectures discuss the third [@hadamard1923]. The third property has a practical meaning. Data from a measurement have errors, and a program rounds numbers. Without the third property the computed solution can have nothing to do with the true one. The answer depends on $X$ and $Y$, so a claim that a problem is well posed must name them.

::: example ex:pcl-neumann (A problem without uniqueness)
Consider $\Delta u = 0$ in $U$ with $\partial_\nu u = h$ on $\partial U$. If $u$ is a solution, then so is $u + C$ for each constant $C$, and the second property fails. The first one fails too. By the divergence theorem $\int_{\partial U} h \, dS = \int_U \Delta u \, dx = 0$ for a solution of class $C^2$ up to the boundary. So there is no such solution when $\int_{\partial U} h \, dS \ne 0$.
:::

::: example ex:pcl-heat-circle (The heat equation on the circle)
Let $X$ be the set of real continuous functions on the circle whose Fourier series converges absolutely, with the distance $\max |f - g|$. Let $Y$ be the set of continuous functions on $\mathbb{T} \times [0, \infty)$ that solve $u_t = u_{\theta\theta}$ for $t > 0$, with the distance $\sup |u - v|$. By @thm:fwrk-heat there is exactly one solution for each $f \in X$. Part 3 of that theorem, applied to $f - g$, gives $\sup |u - v| \le \max |f - g|$. So the problem is well posed.
:::

## Hadamard's example

Take the Laplace equation in the plane with Cauchy data on the line $y = 0$:
$$ u_{xx} + u_{yy} = 0 , \qquad u(x, 0) = 0 , \qquad u_y(x, 0) = g(x) . $$ {#eq:pcl-hadamard-problem}
The line is not characteristic, so by @prop:pcl-cauchy-data the data fit the equation.

::: proposition prop:pcl-hadamard (Hadamard's example)
For $n \ge 1$ let $g_n(x) = e^{-\sqrt n} \sin nx$ and
$$ u_n(x, y) = \frac{e^{-\sqrt n}}{n} \sin nx \, \sinh ny . $$

1. The function $u_n$ solves @eq:pcl-hadamard-problem with $g = g_n$ on the whole plane.
2. For each $k \ge 0$, $\sup_x |g_n^{(k)}(x)| \to 0$ as $n \to \infty$.
3. For each $y \ne 0$, $\sup_x |u_n(x, y)| \to \infty$ as $n \to \infty$.

So the Cauchy problem @eq:pcl-hadamard-problem on a strip $|y| < \delta$ is not well posed, if the distance on $X$ uses the sup norms of $g$ and of finitely many derivatives, and convergence in $Y$ implies uniform convergence on one line $y = y_0$ with $0 < |y_0| < \delta$.
:::

::: proof
Part 1. We have $(u_n)_{xx} = -n^2 u_n$ and $(u_n)_{yy} = n^2 u_n$. Also $\sinh 0 = 0$, and $(u_n)_y = e^{-\sqrt n} \sin nx \cosh ny$ is $g_n$ at $y = 0$.

Part 2. The derivative $g_n^{(k)}$ is $\pm n^k e^{-\sqrt n}$ times $\sin nx$ or $\cos nx$. So its largest absolute value is $n^k e^{-\sqrt n}$, which tends to $0$, since with $s = \sqrt n$ it is $s^{2k} e^{-s}$.

Part 3. The maximum over $x$ is
$$ \sup_x |u_n(x, y)| = \frac{e^{-\sqrt n}}{n} \sinh n|y| = \frac{e^{n|y| - \sqrt n}}{2n} \big( 1 - e^{-2n|y|} \big) . $$ {#eq:pcl-hadamard-size}
For fixed $y \ne 0$ the exponent $n|y| - \sqrt n$ is at least $n|y|/2$ for large $n$, and $e^{n|y|/2}/n \to \infty$.

For the last claim, suppose that the problem is well posed. By uniqueness $u_n$ is the solution for $g_n$, and $0$ is the solution for $g = 0$. By part 2, $g_n \to 0$ in $X$. So $u_n \to 0$ uniformly on the line $y = y_0$, against part 3.
:::

::: example ex:pcl-hadamard-numbers (Hadamard's data with $n = 100$)
For $n = 100$ the data have the size $e^{-10} = 4.54 \cdot 10^{-5}$. The wave length is $2\pi/100 = 0.063$, so a graph of $g_{100}$ looks like a thick line. At $y = 1$ the solution has the size
$$ \frac{e^{-10}}{100} \sinh 100 = \frac{e^{90}}{200} \big( 1 - e^{-200} \big) = 6.10 \cdot 10^{36} . $$
At $y = 0.1$, where $e^{-10} \sinh 10$ is close to $\frac12$, the size is still only $0.0050$. The growth comes from the factor $\sinh(ny)/n$.
:::

::: figure fig:pcl-hadamard {fig=n9-pcl-hadamard width=0.75}
The size $e^{-\sqrt n}$ of the data and the size @eq:pcl-hadamard-size of the solution at $y = 1$, on a logarithmic scale. At $n = 100$ they are $4.5 \cdot 10^{-5}$ and $6.1 \cdot 10^{36}$.
:::

Existence fails too. If $g$ is not real analytic, @eq:pcl-hadamard-problem has no solution of class $C^2$ on $y \ge 0$, however small the strip (@exr:pcl-hadamard-lectures). In contrast, one condition on the whole boundary of a disc gives a well-posed problem for the same equation.

## The heat equation backward in time

Let the temperature of a rod be known at the time $T$. What was it at the time $0$? With $s = T - t$ the heat equation $u_t = u_{xx}$ becomes $u_s = -u_{xx}$. Its solution with the data $\sin nx$ at $s = 0$ is $e^{n^2 s} \sin nx$. An error of the size $\varepsilon$ and the frequency $n$ grows by the factor $e^{n^2 s}$, which is even larger than in Hadamard's example. @exr:pcl-backward-heat makes this precise. Forward in time the same modes decrease, and the problem is well posed.

Such problems occur in practice, for example in the search for the source of a pollution from later measurements. One then needs more information, such as a bound for the size of the solution [@isakov2017].

::: check chk:pcl-well-posed
1. Which of the three properties fail for $u_x = 0$ on the plane with the data $u(x, 0) = g(x)$?
2. In @prop:pcl-hadamard replace $e^{-\sqrt n}$ by $\frac1n$. Do parts 2 and 3 stay true?
3. A program solves @eq:pcl-hadamard-problem with rounding errors of the size $10^{-16}$. About which $n$ makes the error of size $1$ at $y = 1$?
:::
