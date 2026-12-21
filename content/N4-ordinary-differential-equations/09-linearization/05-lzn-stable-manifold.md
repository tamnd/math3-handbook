---
title: Stable and unstable manifolds
---

The Hartman-Grobman theorem says that the points whose solutions tend to a hyperbolic equilibrium form a topological copy of $E^s$. This section proves more: they form a smooth surface, the graph of a smooth function over $E^s$, which touches $E^s$ at the equilibrium. These stable and unstable manifolds organize the phase portrait. In the competition example they separate the two outcomes, and they can be computed with the Runge-Kutta method of Chapter 1.

## Stable sets

::: definition def:lzn-stable-set (Stable and unstable sets)
Let $\mathbf{p}$ be an equilibrium of @eq:lzn-system. The **stable set** of $\mathbf{p}$ is the set $W^s(\mathbf{p})$ of the points $\boldsymbol{\xi} \in W$ whose solution exists for all $t \ge 0$ and satisfies $\varphi_t(\boldsymbol{\xi}) \to \mathbf{p}$ as $t \to \infty$. The **unstable set** $W^u(\mathbf{p})$ is defined in the same way with $t \le 0$ and $t \to -\infty$. For a neighbourhood $U$ of $\mathbf{p}$, the *local stable set* $W^s_U(\mathbf{p})$ is the set of the points $\boldsymbol{\xi} \in U$ with $\varphi_t(\boldsymbol{\xi}) \in U$ for all $t \ge 0$.
:::

::: lean def:lzn-stable-set
:::

Both sets are invariant: with $\boldsymbol{\xi}$ they contain its whole orbit. For the linear system $\mathbf{y}' = A\mathbf{y}$ with a hyperbolic $A$, the stable set of $\mathbf{0}$ is $E^s$ and the unstable set is $E^u$. For a sink, $W^s(\mathbf{p})$ is the basin of attraction, an open set by @thm:lzn-attracting. For a saddle it is thin. For @eq:lzn-quadratic-saddle it is the parabola $y = -x^2/3$, and the unstable set is the $y$-axis.

::: theorem thm:lzn-stable-manifold (Stable manifold theorem)
Let $\mathbf{f}$ be of class $C^k$, $k \ge 1$, on the open set $W \subseteq \mathbb{R}^n$, and let $\mathbf{p}$ be a hyperbolic equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, with the stable and unstable subspaces $E^s$ and $E^u$ of $A = D\mathbf{f}(\mathbf{p})$. There are a neighbourhood $U$ of $\mathbf{p}$, a neighbourhood $B$ of $\mathbf{0}$ in $E^s$ and a map $\boldsymbol{\psi} \colon B \to E^u$ of class $C^k$, with $\boldsymbol{\psi}(\mathbf{0}) = \mathbf{0}$ and $D\boldsymbol{\psi}(\mathbf{0}) = 0$, such that
$$ W^s_U(\mathbf{p}) = \{ \mathbf{p} + \mathbf{u} + \boldsymbol{\psi}(\mathbf{u}) : \mathbf{u} \in B \} . $$
All solutions that start on this set tend to $\mathbf{p}$ exponentially fast, and $W^s(\mathbf{p})$ is the union of the sets $\varphi_{-t}\big(W^s_U(\mathbf{p})\big)$ for $t \ge 0$. The same holds for $W^u_U(\mathbf{p})$, with a map from a neighbourhood of $\mathbf{0}$ in $E^u$ to $E^s$.
:::

The set $W^s_U(\mathbf{p})$ is the **local stable manifold** of $\mathbf{p}$, and $W^s(\mathbf{p})$ is its **stable manifold**. In the same way $W^u(\mathbf{p})$ is its **unstable manifold**. The local stable manifold is a graph over $E^s$, of the dimension of $E^s$, and it is tangent to $E^s$ at $\mathbf{p}$, since $D\boldsymbol{\psi}(\mathbf{0}) = 0$. The global stable manifold can fold and wind through the phase space, as in @fig:lzn-stable-manifold. The last statement of the theorem holds because a solution that tends to $\mathbf{p}$ enters $U$ and from some time on stays in it.

## The planar saddle

We prove the theorem for a saddle in the plane, in coordinates in which the linear part is diagonal and the nonlinear part has a small global Lipschitz constant. The general case follows the same lines, with $E^s$ and $E^u$ in place of the two axes and the adapted norms of @lem:lzn-adapted in place of the absolute values [@teschl2012, Section 9.2]. In the plane we use the max norm $|\mathbf{z}| = \max(|x|, |y|)$ for $\mathbf{z} = (x, y)$.

::: proposition prop:lzn-planar-saddle (Stable manifold of a planar saddle)
Let $\lambda, \mu > 0$, and consider
$$ x' = -\lambda x + g(x, y) , \qquad y' = \mu y + h(x, y) , $$ {#eq:lzn-planar-saddle}
where $g$ and $h$ vanish at $\mathbf{0}$ and satisfy $|g(\mathbf{z}) - g(\mathbf{w})| \le L |\mathbf{z} - \mathbf{w}|$ and $|h(\mathbf{z}) - h(\mathbf{w})| \le L |\mathbf{z} - \mathbf{w}|$ for all $\mathbf{z}, \mathbf{w} \in \mathbb{R}^2$, with $4L \le \min(\lambda, \mu)$. Then there is a function $\psi \colon \mathbb{R} \to \mathbb{R}$ with $\psi(0) = 0$ and $|\psi(\xi) - \psi(\eta)| \le \frac13 |\xi - \eta|$ such that:

1. The solution through $(\xi, \zeta)$ is bounded for $t \ge 0$ exactly when $\zeta = \psi(\xi)$.
2. These solutions satisfy $|\mathbf{z}(t)| \le 2 |\xi| e^{-\lambda t / 2}$ for $t \ge 0$.
3. If $h$ is of class $C^1$ with $Dh(\mathbf{0}) = 0$, then $\psi$ is differentiable at $0$ with $\psi'(0) = 0$.

So the stable set of $\mathbf{0}$ is the graph of $\psi$.
:::

::: proof
The right side of @eq:lzn-planar-saddle is globally Lipschitz, so it grows at most linearly, and all solutions exist for all $t$ by @prop:exu-linear-growth. Let $X$ be the space of the bounded continuous maps $\mathbf{z} \colon [0, \infty) \to \mathbb{R}^2$ with the norm $\lVert \mathbf{z} \rVert = \sup_{t \ge 0} |\mathbf{z}(t)|$. It is complete: by @thm:cmpl-bounded-functions the bounded functions form a complete space, and a uniform limit of continuous functions is continuous.

*Bounded solutions are fixed points.* Let $\mathbf{z} = (x, y)$ be a solution that is bounded for $t \ge 0$, with $x(0) = \xi$, and write $g(s)$ and $h(s)$ for $g(\mathbf{z}(s))$ and $h(\mathbf{z}(s))$. These are bounded, since $|h(\mathbf{z})| \le L|\mathbf{z}|$. Variation of constants (@thm:lsys-variation-constants) gives
$$ x(t) = e^{-\lambda t} \xi + \int_0^t e^{-\lambda(t - s)} g(s) \, ds , \qquad y(t) = e^{\mu t} \Big( y(0) + \int_0^t e^{-\mu s} h(s) \, ds \Big) . $$
The integral $\int_0^\infty e^{-\mu s} h(s) \, ds$ converges. Since $y$ is bounded and $e^{\mu t} \to \infty$, the bracket tends to $0$, so $y(0) = -\int_0^\infty e^{-\mu s} h(s) \, ds$ and
$$ y(t) = -\int_t^\infty e^{-\mu(s - t)} h(s) \, ds . $$
So $\mathbf{z}$ is a fixed point of the operator $T_\xi$ on $X$ defined by
$$ T_\xi(\mathbf{z})(t) = \Big( e^{-\lambda t} \xi + \int_0^t e^{-\lambda(t - s)} g(\mathbf{z}(s)) \, ds , \; -\int_t^\infty e^{-\mu(s - t)} h(\mathbf{z}(s)) \, ds \Big) . $$ {#eq:lzn-saddle-operator}
Conversely, a fixed point of $T_\xi$ is differentiable, solves @eq:lzn-planar-saddle, as differentiation of the two integrals shows, and is bounded, since it lies in $X$.

*$T_\xi$ is a contraction.* For $\mathbf{z} \in X$ the two components of $T_\xi(\mathbf{z})$ are continuous and bounded by $|\xi| + \frac{L}{\lambda} \lVert \mathbf{z} \rVert$ and $\frac{L}{\mu} \lVert \mathbf{z} \rVert$, so $T_\xi$ maps $X$ to $X$. For $\mathbf{z}, \mathbf{w} \in X$,
$$ \Big| \int_0^t e^{-\lambda(t - s)} \big( g(\mathbf{z}(s)) - g(\mathbf{w}(s)) \big) ds \Big| \le L \lVert \mathbf{z} - \mathbf{w} \rVert \int_0^t e^{-\lambda(t - s)} ds \le \frac{L}{\lambda} \lVert \mathbf{z} - \mathbf{w} \rVert , $$
and in the same way the second components differ by at most $\frac{L}{\mu} \lVert \mathbf{z} - \mathbf{w} \rVert$. So $\lVert T_\xi(\mathbf{z}) - T_\xi(\mathbf{w}) \rVert \le \frac14 \lVert \mathbf{z} - \mathbf{w} \rVert$. By @thm:cmap-banach, $T_\xi$ has exactly one fixed point $\mathbf{z}_\xi$. So there is exactly one bounded solution with $x(0) = \xi$, and it starts at $(\xi, \psi(\xi))$ with
$$ \psi(\xi) = -\int_0^\infty e^{-\mu s} h(\mathbf{z}_\xi(s)) \, ds . $$
This proves 1. Since $T_0(\mathbf{0}) = \mathbf{0}$, $\mathbf{z}_0 = \mathbf{0}$ and $\psi(0) = 0$.

*Lipschitz bound.* The operators $T_\xi$ and $T_\eta$ differ only in the term $e^{-\lambda t} \xi$, so
$$ \lVert \mathbf{z}_\xi - \mathbf{z}_\eta \rVert \le \lVert T_\xi(\mathbf{z}_\xi) - T_\xi(\mathbf{z}_\eta) \rVert + \lVert T_\xi(\mathbf{z}_\eta) - T_\eta(\mathbf{z}_\eta) \rVert \le \tfrac14 \lVert \mathbf{z}_\xi - \mathbf{z}_\eta \rVert + |\xi - \eta| , $$
and $\lVert \mathbf{z}_\xi - \mathbf{z}_\eta \rVert \le \frac43 |\xi - \eta|$. Then $|\psi(\xi) - \psi(\eta)| \le \frac{L}{\mu} \cdot \frac43 |\xi - \eta| \le \frac13 |\xi - \eta|$.

*Decay.* Let $\alpha = \lambda / 2$, and let $X_\alpha$ be the space of the continuous maps $\mathbf{z}$ with $\lVert \mathbf{z} \rVert_\alpha = \sup_{t \ge 0} e^{\alpha t} |\mathbf{z}(t)| < \infty$, a weighted sup norm as in @def:cmap-weighted-norm, but with a weight that grows. It is complete for the same reason as $X$, and $X_\alpha \subseteq X$. For $\mathbf{z}, \mathbf{w} \in X_\alpha$,
$$ e^{\alpha t} \int_0^t e^{-\lambda(t - s)} L |\mathbf{z}(s) - \mathbf{w}(s)| \, ds \le L \lVert \mathbf{z} - \mathbf{w} \rVert_\alpha \int_0^t e^{-(\lambda - \alpha)(t - s)} ds \le \frac{2L}{\lambda} \lVert \mathbf{z} - \mathbf{w} \rVert_\alpha , $$
$$ e^{\alpha t} \int_t^\infty e^{-\mu(s - t)} L |\mathbf{z}(s) - \mathbf{w}(s)| \, ds \le L \lVert \mathbf{z} - \mathbf{w} \rVert_\alpha \int_t^\infty e^{-(\mu + \alpha)(s - t)} ds \le \frac{L}{\mu} \lVert \mathbf{z} - \mathbf{w} \rVert_\alpha , $$
and $e^{\alpha t} e^{-\lambda t} |\xi| \le |\xi|$. So $T_\xi$ maps $X_\alpha$ to itself and is a contraction there with the constant $\frac12$. Its fixed point in $X_\alpha$ is a fixed point in $X$, so it is $\mathbf{z}_\xi$. From $\lVert \mathbf{z}_\xi \rVert_\alpha \le |\xi| + \frac12 \lVert \mathbf{z}_\xi \rVert_\alpha$ we get $\lVert \mathbf{z}_\xi \rVert_\alpha \le 2|\xi|$, which is 2.

*Tangency.* Let $\eta(r)$ be the largest norm of $Dh(\mathbf{w})$ for $|\mathbf{w}| \le r$. Then $\eta(r) \to 0$ as $r \to 0$, and $|h(\mathbf{w})| \le \eta(r) |\mathbf{w}|$ for $|\mathbf{w}| \le r$, by the mean value inequality. By 2, $|\mathbf{z}_\xi(s)| \le 2|\xi|$ for all $s \ge 0$, so
$$ |\psi(\xi)| \le \int_0^\infty e^{-\mu s} \eta(2|\xi|) \, 2|\xi| \, ds = \frac{2 \eta(2|\xi|)}{\mu} |\xi| , $$
which is $o(|\xi|)$. This is 3.
:::

For the local statement of @thm:lzn-stable-manifold at a planar saddle, write the system near $\mathbf{p}$ in the coordinates of the eigenvectors. It then has the form @eq:lzn-planar-saddle with $g$ and $h$ of class $C^1$. Their derivatives vanish at $\mathbf{0}$, so the Lipschitz constant of $g$ and $h$ on a small square $|\mathbf{z}| \le r$ is small. Replace $g$ by $g \circ \boldsymbol{\pi}$ and $h$ by $h \circ \boldsymbol{\pi}$. Here $\boldsymbol{\pi}$ is the radial projection onto the square: $\boldsymbol{\pi}(\mathbf{z}) = \mathbf{z}$ for $|\mathbf{z}| \le r$ and $\boldsymbol{\pi}(\mathbf{z}) = r\mathbf{z}/|\mathbf{z}|$ otherwise. The projection has the Lipschitz constant $2$, so for small $r$ the new system satisfies the hypotheses of the proposition, and it agrees with the old one on the square. A solution that stays in the open square for $t \ge 0$ is a bounded solution of the new system, so it starts on the graph of $\psi$. Conversely, by 2 a solution that starts on the graph with $|\xi| < r/2$ stays in the square and tends to $\mathbf{0}$.

## Stable manifolds as limits

The contraction in the proof has a picture. Start with the line $E^s$, which is the first guess for $W^s$, and move it backward in time with the flow. A point that reaches $E^s$ after the time $t$ is close to the stable manifold, since $E^s$ is close to it near $\mathbf{p}$ and the backward flow pulls points toward $W^s$ and away from $W^u$. So the curves $\varphi_{-t}(E^s)$ converge to $W^s$ near $\mathbf{p}$ as $t \to \infty$. For @eq:lzn-quadratic-saddle the solution formula of @sec:lzn-hartman-grobman gives them explicitly: the points with $\varphi_t(x, y)$ on the $x$-axis are the points with
$$ y = -\frac{x^2}{3} \big( 1 - e^{-3t} \big) , $$
which tend to the parabola $y = -x^2/3$, as @fig:lzn-graph-transform shows.

::: figure fig:lzn-graph-transform {fig=n4-lzn-graph-transform width=0.62}
The curves $\Gamma_k = \varphi_{-kT}(E^s)$ for @eq:lzn-quadratic-saddle with $T = 0.3$ and $k = 0, \dots, 4$, starting with the $x$-axis $\Gamma_0 = E^s$. They approach the stable manifold $y = -x^2/3$ (accent).
:::

## Computing the manifolds

For the unstable manifold the picture is simpler still. Points near $\mathbf{p}$ on $E^u$ are close to $W^u$, and the forward flow pulls points toward $W^u$. So the solution that starts at $\mathbf{p} + \varepsilon \mathbf{v}$, for a unit eigenvector $\mathbf{v}$ of the positive eigenvalue and a small $\varepsilon$, runs close to one branch of $W^u$. Its error is about $\varepsilon^2$ at the start, from the tangency, and does not grow, since nearby solutions approach $W^u$. The stable manifold is the unstable manifold of the reversed system $\mathbf{x}' = -\mathbf{f}(\mathbf{x})$, so the same method in backward time gives it.

::: algorithm alg:lzn-unstable-manifold (The branches of the manifolds of a planar saddle)
1. input: the field $\mathbf{f}$, the saddle $\mathbf{p}$, a small $\varepsilon > 0$, a step $h$, a number $n$ of steps and a radius $r$
2. compute the Jacobian matrix $A$ of $\mathbf{f}$ at $\mathbf{p}$ by central differences, and stop with a failure unless $\det A < 0$
3. compute the eigenvalues $\lambda_s < 0 < \lambda_u$ of $A$ and unit eigenvectors $\mathbf{v}_s$ and $\mathbf{v}_u$
4. for each of $\mathbf{v} = \pm \mathbf{v}_u$, with $\sigma = 1$, and $\mathbf{v} = \pm \mathbf{v}_s$, with $\sigma = -1$:
5. $\quad$ set $\mathbf{z}_0 = \mathbf{p} + \varepsilon \mathbf{v}$
6. $\quad$ for $i = 0, \dots, n - 1$: compute $\mathbf{z}_{i+1}$ by one step of @alg:foe-rk4 with the step $h$ for the field $\sigma \mathbf{f}$, and stop the branch when $|\mathbf{z}_{i+1} - \mathbf{p}| > r$
7. $\quad$ return the points $\mathbf{z}_0, \mathbf{z}_1, \dots$ as one branch
:::

The Go package `manifold` of this volume has the method as the function `Manifolds`, which calls `Jacobian` and `Saddle` for steps 2 and 3 and `Branch` for each branch. Steps 5 to 7 are these lines of `Branch`, with the Runge-Kutta step `rk.RK4` of Chapter 1.

```go file=examples/N4/manifold/manifold.go region=unstable-manifold
s := 1.0
if backward {
    s = -1
}
field := func(_ float64, z []float64) []float64 {
    u, w := f(z[0], z[1])
    return []float64{s * u, s * w}
}
z := []float64{p[0] + eps*v[0], p[1] + eps*v[1]}
pts := [][2]float64{{z[0], z[1]}}
for i := 0; i < n; i++ {
    z = rk.RK4(field, 0, z, h)
    pts = append(pts, [2]float64{z[0], z[1]})
    if math.Hypot(z[0]-p[0], z[1]-p[1]) > r {
        break
    }
}
return pts
```

The tests of the package check the method on two systems where the answer is known. For @eq:lzn-quadratic-saddle the computed unstable branches lie on the $y$-axis and the stable branches on the parabola $y = -x^2/3$, to within $10^{-8}$. For $x' = y$, $y' = x - x^3$ the function $H = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$ is constant along solutions, and the right unstable branch of the saddle $\mathbf{0}$ is the curve $H = 0$. It goes out to $x = \sqrt 2$ and comes back to the saddle. The tests confirm $H = 0$ along the branch to within $10^{-9}$, the largest $x$ to within $10^{-4}$, and the return to within $10^{-3}$. Such an orbit, which leaves a saddle and returns to it, is a homoclinic orbit. It breaks under small changes of the system, and the next example shows how.

With a little damping it does break. @fig:lzn-stable-manifold shows the manifolds of the saddle of the damped Duffing equation
$$ x' = y , \qquad y' = x - x^3 - \tfrac14 y . $$ {#eq:lzn-duffing}
Now $H' = -\frac14 y^2 \le 0$. The two branches of the unstable manifold spiral into the sinks $(\pm 1, 0)$. The two branches of the stable manifold come in from far away and wind between them. They divide the plane into the two basins of attraction of the sinks, which wind around each other.

::: figure fig:lzn-stable-manifold {fig=n4-lzn-stable-manifold width=0.7}
The damped Duffing equation @eq:lzn-duffing in the box $[-2, 2] \times [-1.5, 1.5]$, computed with @alg:lzn-unstable-manifold. The stable manifold (solid accent) and the unstable manifold (dashed accent) of the saddle $\mathbf{0}$ touch the eigenvector lines (muted dashed) there. The unstable branches spiral into the sinks $(\pm 1, 0)$. The black orbits from the edges of the box end at one sink or the other, on either side of the stable manifold.
:::

In the competition example, the stable manifold of the saddle $(1, 1)$ is the curve in @fig:lzn-competition that separates the orbits ending at $(3, 0)$ from those ending at $(0, 2)$. Its unstable manifold consists of two orbits, one to each node.

::: check chk:lzn-stable-manifold
1. What are the stable and unstable sets of the origin for $x' = -x$, $y' = -2y$?
2. For $x' = -x$, $y' = y + x^2$, which solutions are bounded for $t \ge 0$?
3. In @alg:lzn-unstable-manifold, why do the stable branches use the field $-\mathbf{f}$?
:::
