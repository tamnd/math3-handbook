---
title: Worked problems
---

This section solves four problems with the KKT conditions. Each time, a guess of the active set turns the conditions into equations, and the signs of the multipliers confirm or reject the guess. In each problem $f$ is convex, so by @thm:kkt-sufficient a KKT point is a global minimizer. The proof of that theorem uses $f$ only on a convex open set that contains the feasible set, so $f$ may be a logarithm that is defined only there.

## The nearest point of a polyhedron

Find the point of the triangle $x \ge 0$, $y \ge 0$, $x + y \le 1$ nearest to $z = (3, -1)$. Minimize $f(x, y) = \frac12 (x - 3)^2 + \frac12 (y + 1)^2$ subject to $g_1 = -x \le 0$, $g_2 = -y \le 0$ and $g_3 = x + y - 1 \le 0$. The point $z$ itself breaks $g_2$ and $g_3$. Try the active set $\{2, 3\}$: then $y = 0$ and $x = 1$, and stationarity reads
$$ (1 - 3, \ 0 + 1) + \lambda_2 (0, -1) + \lambda_3 (1, 1) = 0 , $$
so $\lambda_3 = 2$ and $\lambda_2 = 3$. Both are positive, so $(1, 0)$ is the nearest point. The other guesses fail. With $\{1, 2\}$ the point $(0, 0)$ needs $\lambda_1 = -3$, and with the guess $\{3\}$ the point $(2.5, -1.5)$ is not feasible.

For a convex quadratic objective with linear constraints, each guess gives a linear system. The next algorithm tries all guesses in turn.

::: algorithm alg:kkt-active-set-qp (An active-set method by enumeration) {lean="none: the routine solves linear systems in floating point, and Mathlib has no specification for its output"}
1. for each subset $W$ of the inequalities, in the order of size:
2. | solve $Qx + c + \sum_{i \in W} \lambda_i a_i + E^{\mathsf T} \nu = 0$, $a_i^{\mathsf T} x = b_i$ for $i \in W$, $Ex = d$
3. | if the system is singular: go on to the next $W$
4. | if $a_i^{\mathsf T} x \le b_i$ for all $i$ and $\lambda_i \ge 0$ for $i \in W$: return $x, \lambda, \nu$
5. return "no KKT point"
:::

Here the problem is "minimize $\frac12 x^{\mathsf T} Q x + c^{\mathsf T} x$ subject to $a_i^{\mathsf T} x \le b_i$ and $Ex = d$", with $Q$ positive semidefinite, and $\lambda_i = 0$ for $i \notin W$. The point returned satisfies @eq:kkt-conditions, so it is a minimizer. The function `ActiveSet` runs the loop, and `solveKKT` solves step 2 by Gaussian elimination with pivoting. With $m$ inequalities there are $2^m$ subsets, so the method suits only small problems. The simplex method of Chapter 5 instead moves from one active set to a neighbouring one. The test `TestActiveSetCorner` finds $(1, 0)$ and the multipliers $(0, 3, 2)$.

Now let $Q$ be positive definite, let the rows of $E$ be linearly independent, and let the problem be feasible. For linear constraints $\mathcal{F}(x) = T_S(x)$, since $x + td \in S$ for $d \in \mathcal{F}(x)$ and small $t \ge 0$. So steps 1 to 3 of the proof of @thm:kkt-licq give multipliers at the minimizer. Project the stationarity equation onto the orthogonal complement of the rows of $E$, and apply @lem:cvxs-caratheodory-cone. This gives multipliers whose set $W$ of positive $\lambda_i$ makes the rows $a_i$, $i \in W$, and the rows of $E$ independent. For this $W$ the system of step 2 is nonsingular, so the method returns a point. With a singular $Q$ the method can fail: for "minimize $x_1$ subject to $-x_1 \le 0$" in $\mathbb{R}^2$ both systems are singular.

```go file=examples/C4/kkt/kkt.go region=active-set
x, lam, nu, ok := solveKKT(p, W) // the linear system with the rows of W as equations
if !ok {
    return true // a singular system: try the next set
}
for i := range p.A {
    if dot(p.A[i], x) > p.B[i]+tol {
        return true // x breaks an inequality that W left out
    }
}
for _, v := range lam {
    if v < -tol {
        return true // a negative multiplier: x is not a minimizer
    }
}
found = &Solution{X: x, Lambda: lam, Nu: nu, Active: append([]int(nil), W...)}
return false
```

A program that claims a solution should also give a certificate. The four residuals of @eq:kkt-conditions are easy to compute at any candidate.

::: algorithm alg:kkt-check (The KKT residuals) {lean="none: the routine compares floating point residuals with a tolerance, and Mathlib has no specification for its output"}
1. $r_{\mathrm{st}} \leftarrow \lVert \nabla f(x) + \sum_i \lambda_i \nabla g_i(x) + \sum_j \nu_j \nabla h_j(x) \rVert_\infty$
2. $r_{\mathrm{fe}} \leftarrow \max ( \max_i g_i(x), \ \max_j \lvert h_j(x) \rvert, \ 0 )$
3. $r_{\mathrm{si}} \leftarrow \max ( \max_i (-\lambda_i), 0 )$, $\ r_{\mathrm{sl}} \leftarrow \max_i \lvert \lambda_i g_i(x) \rvert$
4. accept $x$ if all four residuals are at most a tolerance
:::

```go file=examples/C4/kkt/kkt.go region=kkt-check
grad := append([]float64(nil), p.GradF(x)...) // the gradient of the Lagrange function in x
for i, g := range p.G {
    gi := g(x)
    addScaled(grad, lambda[i], p.GradG[i](x))
    r.Feasibility = math.Max(r.Feasibility, gi)                 // g_i(x) ≤ 0
    r.Sign = math.Max(r.Sign, -lambda[i])                       // λ_i ≥ 0
    r.Slackness = math.Max(r.Slackness, math.Abs(lambda[i]*gi)) // λ_i g_i(x) = 0
}
for j, h := range p.H {
    addScaled(grad, nu[j], p.GradH[j](x))
    r.Feasibility = math.Max(r.Feasibility, math.Abs(h(x))) // h_j(x) = 0
}
for _, v := range grad {
    r.Stationarity = math.Max(r.Stationarity, math.Abs(v))
}
```

The test `TestCheckDisc` minimizes $x + y$ on the unit disc. At $-(1, 1)/\sqrt2$ with $\lambda = 1/\sqrt2$ all residuals are below $10^{-15}$. At the maximizer $(1, 1)/\sqrt2$ stationarity needs $\lambda = -1/\sqrt2$, and the sign residual $0.707$ rejects it.

## The portfolio of Markowitz

Return to @eq:kkt-markowitz, first without the signs $w \ge 0$. Let $\Sigma$ be positive definite, let $\mathbf 1 = (1, \dots, 1)$, and let $\mu$ not be a multiple of $\mathbf 1$. Put
$$ A = \mathbf 1^{\mathsf T} \Sigma^{-1} \mathbf 1 , \quad B = \mathbf 1^{\mathsf T} \Sigma^{-1} \mu , \quad C = \mu^{\mathsf T} \Sigma^{-1} \mu , \quad D = AC - B^2 . $$

::: proposition prop:kkt-markowitz (The portfolios of least risk) {lean="none: Mathlib has no result on this portfolio problem, and the proof needs long matrix algebra"}
For each $r$, the problem "minimize $w^{\mathsf T} \Sigma w$ subject to $\mu^{\mathsf T} w = r$ and $\mathbf 1^{\mathsf T} w = 1$" has exactly one minimizer
$$ w = \Sigma^{-1} (\alpha \mu + \beta \mathbf 1) , \qquad \alpha = \frac{Ar - B}{D} , \quad \beta = \frac{C - Br}{D} , $$
and its variance is $\sigma^2(r) = (A r^2 - 2Br + C)/D$. The least variance over all $r$ is $1/A$, at $r = B/A$.
:::

::: proof
The problem is a convex program, so a KKT point is a minimizer by @thm:kkt-sufficient. Stationarity reads $2 \Sigma w + \nu_1 \mu + \nu_2 \mathbf 1 = 0$, so $w = \Sigma^{-1}(\alpha \mu + \beta \mathbf 1)$ with $\alpha = -\nu_1/2$ and $\beta = -\nu_2/2$. The two constraints become $C \alpha + B \beta = r$ and $B \alpha + A \beta = 1$. By the Cauchy-Schwarz inequality for the inner product $u^{\mathsf T} \Sigma^{-1} v$, $B^2 < AC$, so $D > 0$ and the system has the solution above. The objective is strictly convex, so this KKT point is the only minimizer. Its variance is $w^{\mathsf T} \Sigma w = w^{\mathsf T}(\alpha \mu + \beta \mathbf 1) = \alpha r + \beta$, which is the formula. Its derivative in $r$ is zero at $r = B/A$, where the value is $(C - B^2/A)/D = 1/A$.
:::

The formula can be written $\sigma^2 - \frac{A}{D} (r - \frac{B}{A})^2 = \frac1A$. In the plane of the risk $\sigma$ and the return $r$, the portfolios of least risk lie on a hyperbola. Only its upper half is of interest, the *efficient frontier*: below $r = B/A$, a portfolio with the same risk has a larger return.

Take three assets with the mean returns $\mu = (0.06, 0.10, 0.14)$, the risks $0.2$, $0.3$ and $0.4$, and the covariance matrix with the rows $(0.04, 0.006, 0)$, $(0.006, 0.09, 0.018)$ and $(0, 0.018, 0.16)$. Then $A \approx 37.50$, $B \approx 3.012$, $C \approx 0.2775$ and $D \approx 1.332$. The portfolio of least risk has $r \approx 0.0803$, $\sigma \approx 0.163$ and $w \approx (0.633, 0.226, 0.141)$. Its risk is less than that of each single asset, since the assets partly cancel. For $r = 0.10$, $w \approx (0.336, 0.328, 0.336)$ and $\sigma \approx 0.194$.

The weights are affine in $r$. The weight $w_3$ is negative for $r < 0.0661$ and $w_1$ is negative for $r > 0.1223$. With the signs $w \ge 0$, the formula still gives the minimizer for $0.0661 \le r \le 0.1223$: it is a KKT point with all $\lambda_i = 0$. For $0.06 < r < 0.0661$ and for $0.1223 < r < 0.14$ one sign constraint is active, and the minimizer uses only two assets. At $r = 0.06$ and $r = 0.14$ it holds one asset. The returns $r < 0.06$ and $r > 0.14$ are not feasible. The function `Portfolio` solves both versions with `ActiveSet`, and @fig:kkt-markowitz shows the two frontiers.

::: figure fig:kkt-markowitz {fig=c4-kkt-markowitz width=0.8}
The portfolios of least risk for the three assets, in the plane of the risk $\sigma$ and the return $r$. The thin curve is the hyperbola for short positions allowed. The thick curve is the frontier for $w \ge 0$, from asset 1 at $(0.2, 0.06)$ to asset 3 at $(0.4, 0.14)$. It follows the hyperbola between the dashed lines at $r = 0.0661$ and $r = 0.1223$.
:::

## Water-filling

A transmitter sends over $n$ channels with the noise levels $\alpha_i > 0$ and has the total power $P > 0$. The power $p_i$ in channel $i$ gives the rate $\log(1 + p_i/\alpha_i)$. To find the best split, minimize $-\sum_i \log(\alpha_i + p_i)$ subject to $p_i \ge 0$ and $\sum_i p_i = P$. This differs from minus the total rate by a constant.

::: proposition prop:kkt-water-filling (Water-filling) {lean="none: Mathlib has no result on this allocation problem, and the proof needs a long argument with the multiplier"}
There is exactly one number $\nu$ with $\sum_i \max(\nu - \alpha_i, 0) = P$, and the only minimizer is
$$ p_i = \max(\nu - \alpha_i, 0) \qquad (i = 1, \dots, n) . $$ {#eq:kkt-water-filling}
:::

::: proof
The function $\varphi(\nu) = \sum_i \max(\nu - \alpha_i, 0)$ is continuous and nondecreasing, $0$ for $\nu \le \min \alpha_i$, and strictly increasing after that, with the limit $+\infty$. So $\varphi(\nu) = P$ has one solution. Write the multiplier of the equality as $\eta = 1/\nu$ and that of $-p_i \le 0$ as $\lambda_i$. Stationarity reads $-1/(\alpha_i + p_i) - \lambda_i + \eta = 0$. Take $p$ from @eq:kkt-water-filling. If $p_i > 0$, put $\lambda_i = 0$, and stationarity holds since $\alpha_i + p_i = \nu$. If $p_i = 0$, then $\alpha_i \ge \nu$, and $\lambda_i = 1/\nu - 1/\alpha_i \ge 0$. So $p$ is a KKT point, and a minimizer. The objective is strictly convex, so it is the only one.
:::

The picture gives the method its name, **water-filling**. Draw channel $i$ as a vessel with the floor at height $\alpha_i$ and pour the amount $P$ of water into all vessels at once. The water settles at the level $\nu$, and the depth over floor $i$ is $p_i$, as in @fig:kkt-water-filling. The noisy channels whose floor is above the level get nothing. For the floors $1, 2, 4$ and $P = 3$, the level is $\nu = 3$ and the powers are $(2, 1, 0)$. The third channel is off, with $\lambda_3 = \frac13 - \frac14 = \frac1{12}$.

::: figure fig:kkt-water-filling {fig=c4-kkt-water-filling width=0.7}
Water-filling for the floors $\alpha = (1, 2, 4)$ and the total power $3$. The water, tinted, settles at the level $\nu = 3$, with the depths $2$ and $1$ over the first two floors. The third floor lies above the level and gets no power.
:::

::: algorithm alg:kkt-water-filling (Water-filling by bisection) {lean="none: the routine uses bisection on floating point numbers with a tolerance, and Mathlib has no specification for its output"}
1. $\ell \leftarrow \min_i \alpha_i$, $u \leftarrow \max_i \alpha_i + P$
2. while $u - \ell >$ tolerance:
3. | $m \leftarrow (\ell + u)/2$; if $\sum_i \max(m - \alpha_i, 0) < P$: $\ell \leftarrow m$, else $u \leftarrow m$
4. $\nu \leftarrow (\ell + u)/2$; return $\nu$ and $p_i = \max(\nu - \alpha_i, 0)$
:::

At $\ell$ the water is $0 < P$, and at $u$ it is at least $P$, so the level stays in $[\ell, u]$. Each step halves the interval, so the bisection needs about $\log_2((\max \alpha_i - \min \alpha_i + P)/\text{tolerance})$ steps. The test `TestWaterFill` checks the example above to $10^{-12}$. As for @prop:cvxs-simplex-projection, sorting the $\alpha_i$ gives the exact level in $O(n \log n)$ operations.

```go file=examples/C4/kkt/kkt.go region=water-filling
filled := func(level float64) float64 { // the water above the floors at this level
    s := 0.0
    for _, a := range alpha {
        s += math.Max(level-a, 0)
    }
    return s
}
for hi-lo > tol {
    mid := (lo + hi) / 2
    if filled(mid) < total {
        lo = mid // too little water: raise the level
    } else {
        hi = mid
    }
}
nu = (lo + hi) / 2
```

## The largest box in an ellipsoid

Find the largest box with edges parallel to the axes inside the ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 \le 1$. The box with the corners $(\pm x, \pm y, \pm z)$ has the volume $8xyz$, and it lies inside when its corner does. The product is not concave, but its logarithm is. So minimize $-\log x - \log y - \log z$ on the open orthant, subject to $g = x^2/a^2 + y^2/b^2 + z^2/c^2 - 1 \le 0$. This is a convex program.

The constraint must be active, since a box with a slack corner can grow. Stationarity gives $-1/x + 2\lambda x/a^2 = 0$, so $x^2/a^2 = 1/(2\lambda)$, and the same for $y$ and $z$. The constraint gives $3/(2\lambda) = 1$, so $\lambda = \frac32$ and
$$ x = \frac{a}{\sqrt3} , \quad y = \frac{b}{\sqrt3} , \quad z = \frac{c}{\sqrt3} , \qquad \text{volume } \frac{8abc}{3\sqrt3} . $$
The box fills $2/(\sqrt3 \pi) \approx 0.37$ of the ellipsoid, whose volume is $\frac43 \pi abc$. The ratio does not depend on $a$, $b$ and $c$, since a stretch of the axes maps the problem onto the case of a ball.

::: check chk:kkt-worked
Find the point of the triangle $x \ge 0$, $y \ge 0$, $x + y \le 1$ nearest to $(-1, 3)$, with its multipliers. Then find the water level and the powers for the floors $1, 2, 4$ and the total power $6$.
:::
