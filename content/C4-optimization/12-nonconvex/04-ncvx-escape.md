---
title: Escaping saddles
---

On @eq:ncvx-saddle, gradient descent from a random start reached a minimizer. This section states the general theorem, gives a method that escapes saddles in a bounded number of steps, and shows that saddles attract Newton's method.

## Random starts avoid strict saddles

J. D. Lee, M. Simchowitz, M. I. Jordan and B. Recht proved this in 2016 [@lee2016].

::: theorem thm:ncvx-saddle-measure-zero (Gradient descent avoids strict saddles) {lean="none: Mathlib has no stable manifold theorem"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^2$ with an L-Lipschitz gradient, and let $0 < t < 1/L$. Let $x^*$ be a strict saddle point of $f$. The set of starts $x_0$ from which gradient descent with the step $t$ converges to $x^*$ has Lebesgue measure zero. If the critical points of $f$ are isolated, then for a start drawn from a probability density, the iterates converge to a strict saddle with probability $0$.
:::

The plan of the proof has three steps, with the map $g(x) = x - t \nabla f(x)$ of one step.

1. The map $g$ is a diffeomorphism of $\mathbb{R}^n$ onto its image. It is one to one: if $g(x) = g(y)$, then $\lVert x - y \rVert = t \lVert \nabla f(x) - \nabla f(y) \rVert \le tL \lVert x - y \rVert$, and $tL < 1$ forces $x = y$. Its derivative $I - t \nabla^2 f(x)$ has the eigenvalues $1 - t \lambda_i \ge 1 - tL > 0$, so it is invertible. Hence $g^{-1}$ is of class $C^1$ on the image, and the preimage under $g$ of a set of [[measure-zero|measure zero]] has measure zero.
2. The derivative $Dg(x^*) = I - t \nabla^2 f(x^*)$ has the eigenvalue $1 - t \lambda_{\min} > 1$. The center-stable manifold theorem for maps gives a ball $B$ about $x^*$ and an embedded disc $W$ of dimension less than $n$ that contains every point whose forward orbit stays in $B$. When no eigenvalue of $Dg(x^*)$ equals $1$, the point $x^*$ is a hyperbolic fixed point of $g$. Then N10 proves that its local stable set is the graph of a map on the stable subspace (@thm:stm-unstable-manifold).
3. If $x_k \to x^*$, then $x_k \in B$ for all $k \ge K$, so $x_K = g^K(x_0) \in W$. The set of such $x_0$ lies in the countable union $\bigcup_{K \ge 0} g^{-K}(W)$ of sets of measure zero. Isolated critical points are countable, and a countable union of null sets is null.

The theorem does not say that the iterates converge, nor how long they take. S. S. Du, C. Jin, J. D. Lee, M. I. Jordan, A. Singh and B. Póczos built in 2017 a smooth function on $\mathbb{R}^d$ with $d$ saddles in a chain. On it gradient descent from a random start in a ball takes a time exponential in $d$ to pass them, and perturbed gradient descent a time polynomial in $d$ [@du2017]. The path leaves each saddle close to the stable manifold of the next one.

## Perturbed gradient descent

A small random kick at an ε-stationary point moves the iterate off the stable manifold by a distance that is not tiny, and the escape then takes a bounded time. If $f$ does not fall after the kick, the point was close to a second-order stationary point.

::: algorithm alg:ncvx-perturbed (Perturbed gradient descent) {lean="none: the routine draws random perturbations, so its output is random and has no exact value to prove"}
Input: $f$ and its gradient, a start $x_0$, a step $t$, a tolerance $\varepsilon$, a radius $r$, a decrease $f_{\mathrm{drop}}$ and a waiting time $T$.
1. set $x = x_0$, and mark that no perturbation was made
2. for $k = 0, 1, 2, \dots$:
3. | if $T$ steps have passed since the last perturbation, at the point $\tilde x$, and $f(x) > f(\tilde x) - f_{\mathrm{drop}}$, return $\tilde x$
4. | if $\lVert \nabla f(x) \rVert \le \varepsilon$ and more than $T$ steps have passed since the last perturbation:
5. | | set $\tilde x = x$, draw $u$ uniformly from the unit ball, and set $x = \tilde x + r u$
6. | otherwise set $x = x - t \nabla f(x)$
:::

The function `Run` of the type `PGD` carries out one pass of lines 3 to 6. It draws $u$ by rejection from the cube $[-1, 1]^n$:

```go file=examples/C4/nonconvex/nonconvex.go region=perturbed
if k-last == p.Wait && f(x) > fbase-p.Drop {
    return base, k, kicks // the perturbation did not help: base is nearly second-order stationary
}
g := grad(x)
if Norm(g) <= p.Eps && k-last > p.Wait {
    base, fbase, last = append([]float64(nil), x...), f(x), k
    kicks++
    u := make([]float64, n)
    for { // a uniform point of the unit ball, by rejection from the cube
        for i := range u {
            u[i] = r.Uniform()
        }
        if Norm(u) <= 1 {
            break
        }
    }
    for i := range x {
        x[i] += p.Radius * u[i]
    }
    continue
}
for i := range x {
    x[i] -= p.Step * g[i]
}
```

On @eq:ncvx-saddle, take $t = \frac18$, $\varepsilon = 10^{-3}$, $r = 10^{-2}$, $f_{\mathrm{drop}} = 10^{-4}$ and $T = 200$, with the seed $3$ (`TestPerturbed`). From $(0, 0)$ plain gradient descent stays at the saddle, and from $(1, 0)$ on the stable manifold it goes to the saddle. Perturbed gradient descent kicks at the saddle, leaves it, and reaches the minimizer. There it kicks a second time, $f$ does not fall by $f_{\mathrm{drop}}$ within $200$ steps, and the method returns $(0, 1.00000)$, after $401$ and $453$ steps with $2$ perturbations each.

The analysis of C. Jin, R. Ge, P. Netrapalli, S. M. Kakade and M. I. Jordan sets the parameters as functions of $L$, $\rho$, $\varepsilon$, the dimension $n$ and a failure probability $\delta$ [@jin2017]. The kick lands on a thin slab around the stable manifold with small probability, and from outside the slab the negative curvature lowers $f$ by $f_{\mathrm{drop}}$ within $T$ steps. Since $f$ can fall by at most $f(x_0) - f_{\inf}$ in total, there are few kicks.

::: theorem thm:ncvx-perturbed (Perturbed gradient descent) {lean="none: the claim is about a random method, and Mathlib has no results on its runs"}
Let $f$ be L-smooth and bounded below, with a $\rho$-Lipschitz Hessian. For each $\varepsilon \le L^2/\rho$ and $\delta \in (0, 1)$ there are choices of the threshold of line 4, of $r$, $f_{\mathrm{drop}}$ and $T$, with constants as in [@jin2017], with this property. With the step $t = 1/L$, @alg:ncvx-perturbed returns an ε-second-order stationary point with probability at least $1 - \delta$, after
$$ O \Big( \frac{L \big( f(x_0) - f_{\inf} \big)}{\varepsilon^2} \log^4 \Big( \frac{n L \big( f(x_0) - f_{\inf} \big)}{\varepsilon^2 \delta} \Big) \Big) $$ {#eq:ncvx-perturbed}
steps.
:::

Up to the logarithm, this is the count of @thm:ncvx-gd-stationary, which only promised a small gradient, and the dimension enters only through the logarithm.

## Newton's method goes to saddles

Newton's method solves $\nabla f(x) = 0$, and a saddle solves it as well as a minimizer does.

::: proposition prop:ncvx-newton-saddle (Newton's method converges to the saddle) {lean="none: the proof needs a long analysis of the Newton iterates for this function"}
On @eq:ncvx-saddle, Newton's method $x^+ = x - \nabla^2 f(x)^{-1} \nabla f(x)$ (@def:qnwt-newton-step) converges to the saddle $(0, 0)$ from every start with $\lvert y_0 \rvert < 1/\sqrt5$.
:::

::: proof
With the Hessian $\operatorname{diag}(1, 3y^2 - 1)$, the step gives $x^+ = 0$ and
$$ y^+ = y - \frac{y^3 - y}{3y^2 - 1} = \frac{2y^3}{3y^2 - 1} . $$
For $\lvert y \rvert < 1/\sqrt5$ we have $1 - 3y^2 > \frac25$, so $\lvert y^+ \rvert < 5 \lvert y \rvert^3 < \lvert y \rvert$. So $\lvert y_k \rvert$ decreases and stays below $1/\sqrt5$, and $\lvert y_{k+1} \rvert < 5 \lvert y_k \rvert^3$ drives it to $0$.
:::

The basin of the saddle is a strip of positive area, and near the saddle the convergence is cubic. The Newton direction points uphill in $y$, because the Hessian is indefinite.

This is the reason for the modifications of @sec:qnwt-modified. With the eigenvalue modification, the Hessian becomes $\operatorname{diag}(1, \lvert 3y^2 - 1 \rvert)$, and for $\lvert y \rvert < 1/\sqrt3$ the new step is $y^+ = y + (y - y^3)/(1 - 3y^2)$, which moves away from $0$ and about doubles a small $\lvert y \rvert$. A trust region method (@def:qnwt-trust-region) uses a direction of negative curvature when the model has one, and so it escapes even from the stable manifold.

::: check chk:ncvx-escape
For @eq:ncvx-saddle with $t = \frac18$, find $Dg$ at the saddle and at the minimizer $(0, 1)$, and the eigenvalues of each. Then run two steps of Newton's method from $(1, 0.1)$, and compare with two steps of the modified Newton method of the text from the same point.
:::
