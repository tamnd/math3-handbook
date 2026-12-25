---
title: Projected gradient
---

Many problems ask for the minimum of $f$ over a closed convex set $C$, such as a box or a simplex. A step of gradient descent can leave $C$, and the simplest remedy is to go back to the nearest point of $C$. The rates of @sec:gdes-convex survive this change.

## The method

Throughout, $C \subseteq \mathbb{R}^n$ is closed, convex and not empty, and $P_C$ is the projection onto $C$ (@def:cvxs-projection), characterized by the obtuse-angle inequality @eq:cvxs-obtuse of @thm:cvxs-projection.

::: definition def:gdes-projected-gradient (Projected gradient method)
Let $f$ be differentiable and $t > 0$. The **projected gradient method** starts at $x_0 \in C$ and sets
$$ x_{k+1} = P_C \big( x_k - t \nabla f(x_k) \big) , \qquad k = 0, 1, 2, \dots $$ {#eq:gdes-projected}
:::

::: lean def:gdes-projected-gradient
:::

A. Goldstein proposed the method in 1964 [@goldstein1964], and E. Levitin and B. Polyak studied it in 1966 [@levitin1966]. When $C = \mathbb{R}^n$ it is gradient descent. By @prop:kkt-fixed-point its fixed points are the points that satisfy the condition @eq:kkt-variational, so for a convex $f$ they are the minimizers of $f$ on $C$.

::: algorithm alg:gdes-projected (Projected gradient method) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, the projection $P_C$, a start $x_0$, a step $t > 0$ and a count of steps $n$.
1. set $x = P_C(x_0)$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $g = \nabla f(x)$ and $y = x - t g$
4. | set $x^{+} = P_C(y)$ and record $f(x)$ and $\lVert x - x^{+} \rVert / t$
5. | set $x = x^{+}$
6. return $x$ and the record
:::

The function `Projected` takes the projection as a Go function, for example one of @alg:cvxs-project-box-ball or @alg:cvxs-project-simplex. The step is

```go file=examples/C4/gradient/gradient.go region=projected
for i := range x {
    y[i] = x[i] - t*g[i] // a step of gradient descent
}
xn := proj(y) // back to the nearest point of C
```

## The gradient mapping

At a minimizer on the boundary of $C$ the gradient need not be zero, so $\lVert \nabla f(x_k) \rVert$ cannot measure progress. The scaled step can.

::: definition def:gdes-gradient-mapping (Gradient mapping)
Let $f$ be differentiable and $t > 0$. The **gradient mapping** of $f$ on $C$ is
$$ G_t(x) = \frac{1}{t} \Big( x - P_C \big( x - t \nabla f(x) \big) \Big) , \qquad x \in C . $$ {#eq:gdes-gradient-mapping}
:::

::: lean def:gdes-gradient-mapping
:::

Then @eq:gdes-projected is $x_{k+1} = x_k - t \, G_t(x_k)$, and $G_t = \nabla f$ when $C = \mathbb{R}^n$. For a convex $f$, $G_t(x) = 0$ exactly when $x$ minimizes $f$ on $C$, and $\lVert G_t(x) \rVert \le \lVert \nabla f(x) \rVert$ by @prop:cvxs-nonexpansive (@exr:gdes-mapping-zero). The next inequality replaces @eq:gdes-basic.

::: proposition prop:gdes-gradient-mapping (One step of the projected gradient method) {lean="none: Mathlib has no results on the gradient mapping, and the proof needs a long chain of bounds"}
Let $f$ be convex and L-smooth on $\mathbb{R}^n$, $t = 1/L$, $x \in C$, $G = G_t(x)$ and $x^{+} = x - t G$. Then for all $z \in C$
$$ f(x^{+}) \le f(z) + \langle G , x - z \rangle - \frac{t}{2} \lVert G \rVert^2 . $$ {#eq:gdes-key}
:::

::: proof
Let $g = \nabla f(x)$. By the descent lemma @eq:cvxf-descent, with $x^{+} - x = -tG$ and $L t^2 = t$,
$$ f(x^{+}) \le f(x) - t \langle g , G \rangle + \frac{t}{2} \lVert G \rVert^2 . $$
Add the convexity bound $f(x) \le f(z) + \langle g , x - z \rangle$ of @eq:cvxf-first-order. Since $x - z - tG = x^{+} - z$,
$$ f(x^{+}) \le f(z) + \langle g , x^{+} - z \rangle + \frac{t}{2} \lVert G \rVert^2 . $$
Now $x^{+} = P_C(x - tg)$ and $(x - tg) - x^{+} = t (G - g)$, so @eq:cvxs-obtuse gives $\langle g , x^{+} - z \rangle \le \langle G , x^{+} - z \rangle$ for $z \in C$. Put this into the last bound and use $\langle G , x^{+} - z \rangle = \langle G , x - z \rangle - t \lVert G \rVert^2$.
:::

::: theorem thm:gdes-projected-rate (Rate of the projected gradient method) {lean="none: Mathlib has no convergence rates for the projected gradient method"}
Let $f$ be convex and L-smooth on $\mathbb{R}^n$, and let $x^*$ minimize $f$ on $C$, with $f^* = f(x^*)$. Run the projected gradient method with $t = 1/L$ from $x_0 \in C$.

1. The values $f(x_k)$ do not increase, and for $k \ge 1$
$$ f(x_k) - f^* \le \frac{L \lVert x_0 - x^* \rVert^2}{2k} . $$
2. If $f$ is also $\mu$-strongly convex, then
$$ \lVert x_k - x^* \rVert^2 \le \Big( 1 - \frac{\mu}{L} \Big)^k \lVert x_0 - x^* \rVert^2 . $$
:::

::: proof
1. Apply @eq:gdes-key at $x = x_j$, so that $x^{+} = x_{j+1}$ and $G = G_t(x_j)$. With $z = x_j$ it gives $f(x_{j+1}) \le f(x_j) - \frac{t}{2} \lVert G \rVert^2$, so the values do not increase. With $z = x^*$ it gives
$$ f(x_{j+1}) - f^* \le \langle G , x_j - x^* \rangle - \frac{t}{2} \lVert G \rVert^2 = \frac{L}{2} \Big( \lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2 \Big) , $$
by the expansion of the square with $x_j - tG = x_{j+1}$. This is @eq:gdes-basic. Sum over $j = 0, \dots, k - 1$ as in the proof of @thm:gdes-convex-rate: the right side telescopes to at most $\frac{L}{2} \lVert x_0 - x^* \rVert^2$, and the left side is at least $k \big( f(x_k) - f^* \big)$.
2. Strong convexity adds $-\frac{\mu}{2} \lVert x - z \rVert^2$ to @eq:gdes-key, and the same computation with $z = x^*$ gives the factor $1 - \mu/L$ (@exr:gdes-projected-rate-proof).
:::

The constraint costs one projection per step. `Projected` records $\lVert G_t(x_k) \rVert$ for the stopping test of @sec:gdes-practice.

## An example on a triangle

Let $C$ be the triangle $x \ge 0$, $y \ge 0$, $x + y \le 1$, and
$$ f(x, y) = \frac12 \big( (x - 1)^2 + 4 (y - 0.8)^2 \big) . $$
Here $L = 4$ and $t = \frac14$. The minimizer on $C$ is $x^* = (0.36, 0.64)$, where the gradient $(-0.64, -0.64)$ is normal to the edge $x + y = 1$. From $x_0 = (0, 0)$ the step gives $y_0 = (0.25, 0.8)$, and the projection moves it back to $x_1 = (0.225, 0.775)$ on the edge, where the iterates then stay. Then $x_2 \approx (0.3094, 0.6906)$ and $x_3 \approx (0.3410, 0.6590)$, and the gap $f(x_k) - f^*$ is $1.524$, $0.0456$, $6.41 \cdot 10^{-3}$, $9.0 \cdot 10^{-4}$ for $k = 0, \dots, 3$ (`TestProjectedTriangle`). Along the edge $f$ has the curvature $\frac52$, so the distance to $x^*$ shrinks by $1 - \frac52 t = \frac38$ in each step, faster than the factor of part 2 (@fig:gdes-projected).

::: figure fig:gdes-projected {fig=c4-gdes-projected width=0.95}
The projected gradient method with $t = \frac14$ on the triangle $C$. (a) Level sets of $f$; the level $f^*$ touches $C$ at $x^*$. The dashed arrow is the step from $x_0$ to $y_0$, and the solid segment is the projection back to $x_1$. (b) Near the edge, each step leaves the edge to $y_k$, and the projection returns at a right angle.
:::

With $f(x) = \frac12 \lVert Ax - b \rVert^2$ and $C = \{ x \ge 0 \}$ the method solves nonnegative least squares with products by $A$ and $A^{\mathsf T}$ only, where each step of the method of Lawson and Hanson (@alg:cvxs-nnls-cone) solves a least squares problem [@lawson1974].

## The Frank-Wolfe method

When the projection is expensive, a linear problem over $C$ is often cheap. M. Frank and P. Wolfe proposed in 1956 a method that uses only such problems [@frank1956]. For a compact convex $C$, the **Frank-Wolfe method**, also called the conditional gradient method, starts at $x_0 \in C$ and sets
$$ s_k \in \operatorname*{arg\,min}_{s \in C} \, \langle \nabla f(x_k) , s \rangle , \qquad x_{k+1} = x_k + \gamma_k (s_k - x_k) , \qquad \gamma_k = \frac{2}{k + 2} . $$ {#eq:gdes-frank-wolfe}
The point $x_{k+1}$ stays in $C$. On the standard simplex, $s_k$ is the vertex $e_j$ for the least entry of the gradient.

::: algorithm alg:gdes-frank-wolfe (Frank-Wolfe method on the simplex) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, a start $x_0$ in the standard simplex of $\mathbb{R}^n$ and a count of steps $N$.
1. set $x = x_0$
2. for $k = 0, 1, \dots, N - 1$:
3. | set $g = \nabla f(x)$ and choose $j$ with $g_j = \min_i g_i$
4. | set $\gamma = 2/(k + 2)$ and record the gap $\langle g , x \rangle - g_j$
5. | set $x = (1 - \gamma) x + \gamma e_j$
6. return $x$ and the record
:::

The function `FrankWolfe` of the package follows the algorithm:

```go file=examples/C4/gradient/gradient.go region=frank-wolfe
j := 0
for i := range g {
    if g[i] < g[j] {
        j = i // the vertex e_j minimizes <g, s> over the simplex
    }
}
gamma := 2 / float64(k+2)
gap := convex.Dot(g, x) - g[j] // <g, x − e_j>
for i := range x {
    x[i] *= 1 - gamma // x_{k+1} = (1 − γ) x_k + γ e_j
}
x[j] += gamma
```

Here $x^*$ minimizes $f$ on $C$ and $f^* = f(x^*)$. The Frank-Wolfe gap $\langle \nabla f(x_k) , x_k - s_k \rangle$ costs nothing extra and, by convexity and the choice of $s_k$, bounds the error:
$$ f(x_k) - f^* \le \langle \nabla f(x_k) , x_k - x^* \rangle \le \langle \nabla f(x_k) , x_k - s_k \rangle . $$ {#eq:gdes-fw-gap}

::: proposition prop:gdes-frank-wolfe (Rate of the Frank-Wolfe method) {lean="none: Mathlib has no convergence rate for the Frank Wolfe method"}
Let $C$ be compact and convex with the diameter $D = \max_{x, y \in C} \lVert x - y \rVert$, let $f$ be convex and L-smooth, and let $f^* = \min_C f$. The Frank-Wolfe method @eq:gdes-frank-wolfe satisfies, for $k \ge 1$,
$$ f(x_k) - f^* \le \frac{2 L D^2}{k + 2} . $$
:::

::: proof
Let $h_k = f(x_k) - f^*$. By the descent lemma @eq:cvxf-descent with $x_{k+1} - x_k = \gamma_k (s_k - x_k)$ and $\lVert s_k - x_k \rVert \le D$,
$$ f(x_{k+1}) \le f(x_k) - \gamma_k \langle \nabla f(x_k) , x_k - s_k \rangle + \frac{L D^2}{2} \gamma_k^2 . $$
By @eq:gdes-fw-gap the inner product is at least $h_k$, so $h_{k+1} \le (1 - \gamma_k) h_k + \frac{L D^2}{2} \gamma_k^2$. For $k = 0$ the step is $\gamma_0 = 1$, so $h_1 \le \frac{L D^2}{2} \le \frac{2 L D^2}{3}$. If $h_k \le 2 L D^2/(k + 2)$ for some $k \ge 1$, then with $\gamma_k = 2/(k + 2)$
$$ h_{k+1} \le \frac{k}{k + 2} \cdot \frac{2 L D^2}{k + 2} + \frac{2 L D^2}{(k + 2)^2} = 2 L D^2 \, \frac{k + 1}{(k + 2)^2} \le \frac{2 L D^2}{k + 3} , $$
since $(k + 1)(k + 3) = (k + 2)^2 - 1$. Induction on $k$ gives the claim.
:::

The rate does not improve under strong convexity, but each step is cheap [@beck2017]. `TestFrankWolfe` writes the triangle as the simplex of $\mathbb{R}^3$ and starts at the vertex $(0, 0)$. The first step goes to the vertex $x_1 = (0, 1)$, and then the iterates jump along the edge: $x_2 = (\frac23, \frac13)$, $x_3 = (\frac13, \frac23)$, $x_4 = (\frac35, \frac25)$. With $L = 4$ and $D^2 = 2$ the bound is $16/(k + 2)$. The error is $1.78 \cdot 10^{-3}$ at $k = 3$ but $0.144$ at $k = 4$, so it is not monotone, and it is $3.4 \cdot 10^{-4}$ at $k = 100$ (@fig:gdes-frank-wolfe).

::: figure fig:gdes-frank-wolfe {fig=c4-gdes-frank-wolfe width=0.95}
The Frank-Wolfe method on the problem of @fig:gdes-projected. (a) The iterates jump along the edge toward the two vertices in turn and close in on $x^*$. The jumps are drawn as arcs on the two sides of the edge, so that they do not overlap. (b) On logarithmic scales: the error $f(x_k) - f^*$, the Frank-Wolfe gap above it, and the bound $16/(k + 2)$.
:::

::: check chk:gdes-projected
Let $C = \{ x \in \mathbb{R} : x \ge 0 \}$ and $f(x) = \frac12 (x + 1)^2$, so $L = 1$ and $t = 1$. Find the minimizer $x^*$ of $f$ on $C$ and $f'(x^*)$. Compute the gradient mapping $G_1(x)$ at $x = 0$ and at $x = 2$, and compare it with $f'(x)$.
:::
