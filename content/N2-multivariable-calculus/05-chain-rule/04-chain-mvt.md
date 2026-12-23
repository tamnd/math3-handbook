---
title: The mean value inequality
---

The mean value theorem of N1 (@thm:mean-value) says that $f(b) - f(a) = f'(c)(b - a)$ for some $c$ between $a$ and $b$. In several variables the way from $\mathbf{a}$ to $\mathbf{b}$ is the segment
$$ [\mathbf{a}, \mathbf{b}] = \{ \mathbf{a} + t(\mathbf{b} - \mathbf{a}) : 0 \le t \le 1 \} . $$
Along the segment a function of several variables becomes a function of the one variable $t$, and N1 applies to it.

::: proposition prop:chain-mvt-scalar (Mean value theorem for a function of several variables)
Let $f \colon U \to \mathbb{R}$ be differentiable on an open set $U \subseteq \mathbb{R}^n$, and let $\mathbf{a}, \mathbf{b} \in U$ with $[\mathbf{a}, \mathbf{b}] \subseteq U$. Then there is a point $\mathbf{c} \in [\mathbf{a}, \mathbf{b}]$ with
$$ f(\mathbf{b}) - f(\mathbf{a}) = \nabla f(\mathbf{c}) \cdot (\mathbf{b} - \mathbf{a}) . $$
:::

::: proof
Let $\varphi(t) = f(\mathbf{a} + t(\mathbf{b} - \mathbf{a}))$ for $t \in [0, 1]$. The map $t \mapsto \mathbf{a} + t(\mathbf{b} - \mathbf{a})$ is affine with velocity $\mathbf{b} - \mathbf{a}$, so by @eq:chain-along-curve $\varphi$ is differentiable with $\varphi'(t) = \nabla f(\mathbf{a} + t(\mathbf{b} - \mathbf{a})) \cdot (\mathbf{b} - \mathbf{a})$. By @thm:mean-value there is a $\tau \in (0, 1)$ with $\varphi(1) - \varphi(0) = \varphi'(\tau)$. Take $\mathbf{c} = \mathbf{a} + \tau(\mathbf{b} - \mathbf{a})$.
:::

::: lean prop:chain-mvt-scalar
:::

@fig:chain-mvt-segment shows the segment in a convex set. For a map $\mathbf{f}$ with values in $\mathbb{R}^m$ we could apply the proposition to each component, but each component would get its own point $\mathbf{c}_i$. One point for all components does not exist in general.

::: figure fig:chain-mvt-segment {fig=n2-mvt-segment width=0.55}
A convex open set $U$, two of its points $\mathbf{a}$ and $\mathbf{b}$, and the segment $[\mathbf{a}, \mathbf{b}]$ inside $U$. The point $\mathbf{c} = \mathbf{a} + \tau(\mathbf{b} - \mathbf{a})$ lies on the segment, and the function $\varphi(t) = f(\mathbf{a} + t(\mathbf{b} - \mathbf{a}))$ carries the problem to the interval $[0, 1]$.
:::

::: example ex:chain-circle-no-mvt (No mean value equality for curves)
Let $\mathbf{f}(t) = (\cos t, \sin t)$ on $[0, 2\pi]$. Then $\mathbf{f}(2\pi) - \mathbf{f}(0) = \mathbf{0}$, but $\mathbf{f}'(c)(2\pi - 0) = 2\pi(-\sin c, \cos c)$ has the length $2\pi$ for each $c$. So no $c$ gives $\mathbf{f}(2\pi) - \mathbf{f}(0) = \mathbf{f}'(c)(2\pi - 0)$.
:::

The inequality survives. For maps into $\mathbb{R}^m$ the useful form of the mean value theorem is the **mean value inequality**.

::: theorem thm:mean-value-inequality (Mean value inequality)
Let $\mathbf{f} \colon U \to \mathbb{R}^m$ be differentiable on an open set $U \subseteq \mathbb{R}^n$, let $[\mathbf{a}, \mathbf{b}] \subseteq U$, and suppose that $\lVert D\mathbf{f}(\mathbf{x}) \rVert \le M$ for all $\mathbf{x} \in [\mathbf{a}, \mathbf{b}]$. Then
$$ \lVert \mathbf{f}(\mathbf{b}) - \mathbf{f}(\mathbf{a}) \rVert \le M \lVert \mathbf{b} - \mathbf{a} \rVert . $$
:::

::: proof
Let $\mathbf{v} = \mathbf{f}(\mathbf{b}) - \mathbf{f}(\mathbf{a})$. If $\mathbf{v} = \mathbf{0}$ there is nothing to prove. Otherwise let
$$ \varphi(t) = \mathbf{v} \cdot \mathbf{f}(\mathbf{a} + t(\mathbf{b} - \mathbf{a})), \qquad 0 \le t \le 1 . $$
This is the composition of the affine path, the map $\mathbf{f}$ and the linear function $\mathbf{y} \mapsto \mathbf{v} \cdot \mathbf{y}$. By @thm:chain-rule-rn it is differentiable, with $\varphi'(t) = \mathbf{v} \cdot D\mathbf{f}(\mathbf{x}_t)(\mathbf{b} - \mathbf{a})$, where $\mathbf{x}_t = \mathbf{a} + t(\mathbf{b} - \mathbf{a})$. By @thm:mean-value there is a $\tau \in (0, 1)$ with $\varphi(1) - \varphi(0) = \varphi'(\tau)$. The left side is $\mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{v} \rVert^2$. On the right, the Cauchy-Schwarz inequality and @eq:rn-operator-inequality give
$$ \lVert \mathbf{v} \rVert^2 = \mathbf{v} \cdot D\mathbf{f}(\mathbf{x}_\tau)(\mathbf{b} - \mathbf{a}) \le \lVert \mathbf{v} \rVert \, \lVert D\mathbf{f}(\mathbf{x}_\tau) \rVert \, \lVert \mathbf{b} - \mathbf{a} \rVert \le \lVert \mathbf{v} \rVert \, M \, \lVert \mathbf{b} - \mathbf{a} \rVert . $$
Divide by $\lVert \mathbf{v} \rVert > 0$.
:::

::: lean thm:mean-value-inequality
:::

The choice of $\mathbf{v}$ is the idea of the proof. Among all the components of $\mathbf{f}$ in different directions, the component in the direction of $\mathbf{f}(\mathbf{b}) - \mathbf{f}(\mathbf{a})$ carries the whole change, and for this one real function N1 applies. For the circle of @ex:chain-circle-no-mvt, $\lVert \mathbf{f}'(t) \rVert = 1$, and the theorem gives $\lVert \mathbf{f}(t) - \mathbf{f}(s) \rVert \le |t - s|$: a chord is not longer than its arc.

If $U$ is convex, each segment between two points of $U$ lies in $U$, and the theorem holds for all pairs of points.

::: corollary cor:chain-convex-lipschitz (A bound on the derivative on a convex set)
Let $U \subseteq \mathbb{R}^n$ be open and convex, and let $\mathbf{f} \colon U \to \mathbb{R}^m$ be differentiable with $\lVert D\mathbf{f}(\mathbf{x}) \rVert \le M$ for all $\mathbf{x} \in U$. Then $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert \le M \lVert \mathbf{x} - \mathbf{y} \rVert$ for all $\mathbf{x}, \mathbf{y} \in U$.
:::

::: lean cor:chain-convex-lipschitz
:::

The convexity matters. @fig:chain-mvt-failure shows an open set that is not convex and a function on it with a small derivative and a large jump.

::: example ex:chain-angle-jump (The angle on a slit annulus)
Let $U$ be the annulus $1 < x^2 + y^2 < 4$ without its points on the positive $x$-axis, and let $\theta(x, y) \in (0, 2\pi)$ be the polar angle of $(x, y)$. Away from the slit, $\theta$ is a differentiable function. Its gradient is $\nabla \theta = (-y, x) / (x^2 + y^2)$, with $\lVert \nabla \theta \rVert = 1/r < 1$ on $U$. Let $\mathbf{a} = (1.5, 0.05)$ and $\mathbf{b} = (1.5, -0.05)$. Then $\lVert \mathbf{b} - \mathbf{a} \rVert = 0.1$, but $\theta(\mathbf{a}) \approx 0.033$ and $\theta(\mathbf{b}) \approx 2\pi - 0.033$, so the jump is about $6.22$. The segment $[\mathbf{a}, \mathbf{b}]$ crosses the slit, so @thm:mean-value-inequality does not apply. Inside $U$ each path from $\mathbf{a}$ to $\mathbf{b}$ goes around the hole, and its length is more than $2\pi$.
:::

::: figure fig:chain-mvt-failure {fig=n2-mvt-failure width=0.55}
The annulus $1 < r < 2$, slit along the positive $x$-axis, with the polar angle $\theta \in (0, 2\pi)$ on it. The points $\mathbf{a}$ and $\mathbf{b}$ lie at distance $0.1$ on the two sides of the slit, where $|\nabla \theta| < 1$, but $\theta(\mathbf{b}) - \theta(\mathbf{a}) \approx 6.22$. The segment between them leaves the set; a path inside the set must go around the hole.
:::

## Zero derivative

In N1 a function with zero derivative on an interval is constant (@prop:zero-derivative-constant). In $\mathbb{R}^n$ the interval becomes a path-connected open set (@def:path-connected).

::: proposition prop:zero-derivative-constant-rn (Zero derivative on a path-connected open set)
Let $U \subseteq \mathbb{R}^n$ be open and path-connected, and let $\mathbf{f} \colon U \to \mathbb{R}^m$ be differentiable with $D\mathbf{f}(\mathbf{x}) = 0$ for all $\mathbf{x} \in U$. Then $\mathbf{f}$ is constant on $U$.
:::

::: proof
First, $\mathbf{f}$ is constant on each ball $B \subseteq U$: a ball is convex, and @cor:chain-convex-lipschitz with $M = 0$ gives $\mathbf{f}(\mathbf{x}) = \mathbf{f}(\mathbf{y})$ for $\mathbf{x}, \mathbf{y} \in B$.

Now let $\mathbf{a}, \mathbf{b} \in U$, and let $\boldsymbol{\gamma} \colon [0, 1] \to U$ be a continuous path with $\boldsymbol{\gamma}(0) = \mathbf{a}$ and $\boldsymbol{\gamma}(1) = \mathbf{b}$. Let $T$ be the set of the $t \in [0, 1]$ such that $\mathbf{f}(\boldsymbol{\gamma}(u)) = \mathbf{f}(\mathbf{a})$ for all $u \in [0, t]$, and let $s = \sup T$; the set $T$ contains 0. Choose a ball $B = B(\boldsymbol{\gamma}(s), r) \subseteq U$. Since $\boldsymbol{\gamma}$ is continuous at $s$, there is a $\delta > 0$ with $\boldsymbol{\gamma}(u) \in B$ for all $u \in [0, 1]$ with $|u - s| < \delta$. By the definition of $s$ there is a $t \in T$ with $t > s - \delta$, and $\boldsymbol{\gamma}(t) \in B$. On $B$ the map $\mathbf{f}$ has one value, and at $\boldsymbol{\gamma}(t)$ this value is $\mathbf{f}(\mathbf{a})$. So $\mathbf{f}(\boldsymbol{\gamma}(u)) = \mathbf{f}(\mathbf{a})$ for all $u \in [0, 1]$ with $u < s + \delta$. Thus $\min(s + \delta/2, 1) \in T$. Each number of $T$ is at most $s$, so this minimum is not $s + \delta/2$. Hence it is 1, and $1 \in T$, which gives $\mathbf{f}(\mathbf{b}) = \mathbf{f}(\mathbf{a})$.
:::

::: lean prop:zero-derivative-constant-rn
:::

The set must be path-connected. On the union of two disjoint open discs, the function that is 0 on one disc and 1 on the other has zero derivative everywhere and is not constant.

::: check chk:chain-mvt
1. Let $\mathbf{f}(x, y) = (\sin x, \ \tfrac12 \cos y)$. Show that $\lVert D\mathbf{f}(x, y) \rVert \le 1$, and deduce a bound for $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert$.
2. In @ex:chain-angle-jump, give a path in $U$ from $\mathbf{a}$ to $\mathbf{b}$ and estimate its length.
:::
