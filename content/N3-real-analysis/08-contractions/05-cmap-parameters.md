---
title: Dependence on data
---

The data of an equation are rarely known exactly. A measured initial value, a rounded coefficient or a step of a computer changes the equation a little. A useful theorem of existence should also say that the solution then changes only a little. For a contraction this comes almost free from the a posteriori bound.

::: proposition prop:cmap-parameter (Fixed points that depend on a parameter)
Let $X$ be a nonempty complete metric space, let $P$ be a metric space, and let $f \colon X \times P \to X$. Let $0 \le L < 1$, and assume:

1. $d(f(x, \mu), f(y, \mu)) \le L \, d(x, y)$ for all $x, y \in X$ and $\mu \in P$;
2. for each $x \in X$ the map $\mu \mapsto f(x, \mu)$ is continuous.

For each $\mu \in P$ let $p(\mu)$ be the fixed point of $f(\cdot, \mu)$. Then
$$ d(p(\mu), p(\nu)) \le \frac{d \big( f(p(\nu), \mu), f(p(\nu), \nu) \big)}{1 - L} , $$ {#eq:cmap-parameter}
and the map $\mu \mapsto p(\mu)$ is continuous. If $d(f(x, \mu), f(x, \nu)) \le M \, d(\mu, \nu)$ for all $x$, then $p$ is a Lipschitz map with the constant $M/(1 - L)$.
:::

::: proof
The fixed point $p(\mu)$ exists by @thm:cmap-banach. Apply @eq:cmap-distance-bound to the contraction $f(\cdot, \mu)$ at the point $x = p(\nu)$. Since $p(\nu) = f(p(\nu), \nu)$, the distance $d(x, f(x, \mu))$ is the numerator of @eq:cmap-parameter. As $\mu \to \nu$, this numerator tends to $0$ by condition 2, so $p(\mu) \to p(\nu)$. The last claim follows from @eq:cmap-parameter.
:::

::: lean prop:cmap-parameter
:::

The proposition needs one constant $L$ for all parameters. Without it the fixed point can jump. On $[0, 1]$, the map $x \mapsto \mu x$ has the fixed point $0$ for $0 \le \mu < 1$, and every point is fixed for $\mu = 1$.

## Initial values and right sides

For the initial value problem the data are the initial value and the right side. Let $f$ and $g$ be continuous on $[a, b] \times \mathbb{R}^n$, and let $f$ satisfy the Lipschitz condition @eq:cmap-lipschitz with the constant $L$. Let $y$ solve $y' = f(t, y)$, $y(a) = y_0$, and let $z$ solve $z' = g(t, z)$, $z(a) = z_0$.

The weighted norm and @prop:cmap-parameter compare $y$ and $z$ at once. The Picard operator of $f$ with the initial value $y_0$ is a contraction for $\lVert \cdot \rVert_{2L}$ with the constant $\tfrac12$. It moves $z$ by at most $|y_0 - z_0| + (b - a) \varepsilon$ in the max norm, where $\varepsilon = \max |f - g|$. So @eq:cmap-distance-bound gives $\lVert y - z \rVert_{2L} \le 2 \big( |y_0 - z_0| + (b - a) \varepsilon \big)$. Grönwall's inequality of N1 gives a sharper bound, with $e^{L(t - a)}$ in place of $2 e^{2L(t - a)}$.

::: theorem thm:cmap-dependence (Continuous dependence on the data)
Let $f$, $g$, $y$ and $z$ be as above, with $|f(t, x) - g(t, x)| \le \varepsilon$ for all $(t, x)$. Then
$$ |y(t) - z(t)| \le \big( |y_0 - z_0| + \varepsilon (t - a) \big) e^{L(t - a)} \qquad (a \le t \le b) . $$
:::

::: proof
Fix $c \in (a, b]$, and let $u(t) = |y(t) - z(t)|$. By @eq:cmap-ivp-integral for $y$ and for $z$,
$$ y(t) - z(t) = y_0 - z_0 + \int_a^t \big( f(s, y(s)) - f(s, z(s)) \big) \, ds + \int_a^t \big( f(s, z(s)) - g(s, z(s)) \big) \, ds . $$
The first integrand has the size at most $L u(s)$, and the second has the size at most $\varepsilon$. So for $a \le t \le c$,
$$ u(t) \le |y_0 - z_0| + \varepsilon (c - a) + L \int_a^t u(s) \, ds . $$
The function $u$ is continuous and $u \ge 0$, so @thm:gronwall gives $u(t) \le \big( |y_0 - z_0| + \varepsilon (c - a) \big) e^{L(t - a)}$ for $a \le t \le c$. Take $t = c$.
:::

The bound is sharp. For $y' = y$, the solutions with $y(0) = 1$ and $z(0) = 1 + \delta$ are $e^t$ and $(1 + \delta) e^t$, with the difference $\delta e^t$. This is the bound with $L = 1$ and $\varepsilon = 0$. An error in the initial value can grow by the factor $e^{L(t - a)}$, and no method of computation avoids this growth.

The theorem also controls a parameter in the equation. Let $f(t, y, \mu)$ be continuous on $[a, b] \times \mathbb{R}^n \times P$ for a compact metric space $P$ of parameters, with one Lipschitz constant $L$ in $y$. On a compact set, $f$ is uniformly continuous, and the theorem with $g = f(\cdot, \cdot, \nu)$ shows that the solution depends continuously on $\mu$ (@exr:cmap-ode-dependence). The derivative of the solution with respect to a parameter needs a derivative of $f$. Grönwall proved his inequality for this question [@gronwall1919], and N4 treats it.

::: check chk:cmap-parameters
1. Let $p(\mu)$ be the fixed point of $x \mapsto \tfrac12 \cos x + \mu$ on $\mathbb{R}$. Show that $|p(\mu) - p(\nu)| \le 2 |\mu - \nu|$.
2. The solutions of $y' = \sin y$ with $y(0) = 0$ and with $y(0) = 10^{-3}$ are compared on $[0, 5]$. Bound their difference.
3. Why does @prop:cmap-parameter fail for $f(x, \mu) = \mu x$ on $[0, 1]$ with $P = [0, 1]$?
:::
