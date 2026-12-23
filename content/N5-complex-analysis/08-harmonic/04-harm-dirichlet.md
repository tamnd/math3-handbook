---
title: The Dirichlet problem in the disc
---

The Poisson integral of a continuous function on the circle is harmonic in the disc. This section shows that it takes the given values on the circle, so that it solves the Dirichlet problem.

## Existence in the disc

::: theorem thm:harm-dirichlet-disc (Solution of the Dirichlet problem in the disc) {lean="none: Mathlib does not have the limit of the Poisson integral at the boundary; the proof is long"}
Let $g$ be continuous on $\mathbb{R}$ with the period $2\pi$. Put $u = P[g]$ on $\mathbb{D}$ and $u(e^{i\theta}) = g(\theta)$ on the circle. Then $u$ is harmonic on $\mathbb{D}$ and continuous on $\bar{\mathbb{D}}$. It is the only solution of the Dirichlet problem for $\mathbb{D}$ with these boundary values.
:::

::: proof
@eq:harm-herglotz shows that $u$ is harmonic on $\mathbb{D}$. Uniqueness is @cor:harm-uniqueness. It remains to show that $u(z) \to g(\theta_0)$ as $z \to e^{i\theta_0}$ from inside the disc.

Let $\varepsilon > 0$, and let $M = \max |g|$. The function $g$ is uniformly continuous, so there is $\delta \in (0, \pi/2)$ with $|g(t) - g(\theta_0)| < \varepsilon$ for $|t - \theta_0| < 2\delta$. Let $z = re^{i\theta}$ with $|\theta - \theta_0| < \delta$. By part 2 of @prop:harm-kernel-properties,
$$ u(z) - g(\theta_0) = \frac{1}{2\pi} \int_{\theta - \pi}^{\theta + \pi} P_r(\theta - t) \big( g(t) - g(\theta_0) \big) \, dt . $$
Split the integral. Where $|t - \theta| < \delta$ we have $|t - \theta_0| < 2\delta$, and since $P_r > 0$ with mean $1$ this part is at most $\varepsilon$ in absolute value. On the rest, $|g(t) - g(\theta_0)| \le 2M$, and this part is at most $2M \max_{\delta \le |s| \le \pi} P_r(s)$. By part 3 of @prop:harm-kernel-properties this is less than $\varepsilon$ for $r$ close to $1$. So $|u(z) - g(\theta_0)| < 2\varepsilon$ for all $z$ in the disc near $e^{i\theta_0}$. With the continuity of $g$ on the circle, this shows that $u$ is continuous at $e^{i\theta_0}$.
:::

The proof uses only the three properties of the kernel. A family of positive functions with mean $1$ that gathers its mass at $0$ is an approximate identity. N8 meets other approximate identities in the theory of Fourier series.

## Boundary values with a jump

The integral $P[g]$ makes sense when $g$ is only piecewise continuous, and it is still harmonic in the disc. Let $g = 1$ on $(0, \pi)$ and $g = 0$ on $(\pi, 2\pi)$. A computation (@exr:harm-step) gives
$$ P[g](re^{i\theta}) = \frac{1}{2} + \frac{1}{\pi} \arctan \frac{2r \sin\theta}{1 - r^2} . $$ {#eq:harm-step}
@fig:harm-radius shows this function on three circles. At each point of continuity of $g$ it tends to $g$. At the two jumps it stays at the mean $1/2$ of the two one-sided values.

::: figure fig:harm-radius {fig=n5-harm-radius width=0.6}
The Poisson integral $u(re^{i\theta})$ of the boundary values $1$ on the upper half and $0$ on the lower half of the circle, as a function of $\theta \in [-\pi, \pi]$, for $r = 0.5$, $0.9$ and $0.99$. As $r \to 1$ the curves approach the step. At $\theta = 0$ and $\theta = \pm\pi$ all of them pass through $1/2$.
:::

## The Fourier series picture

Let $g$ be a trigonometric polynomial $g(t) = \sum_{|n| \le N} c_n e^{int}$. By @eq:harm-poisson-series its Poisson integral is $\sum_{|n| \le N} c_n r^{|n|} e^{in\theta}$. For $n \ge 0$ the term $r^n e^{in\theta}$ is $z^n$, and for $n < 0$ it is $\bar z^{|n|}$. So the solution of the Dirichlet problem with boundary values $g$ is a polynomial in $x$ and $y$. We find it from $g$ when we replace $e^{int}$ by $z^n$ and $e^{-int}$ by $\bar z^n$.

This gives a second proof of @thm:harm-dirichlet-disc. By @cor:sw-trigonometric there are real trigonometric polynomials $g_k$ with $g_k \to g$ uniformly. Let $u_k$ be the harmonic polynomials with $u_k = g_k$ on the circle. By the maximum principle, $\max_{\bar{\mathbb{D}}} |u_k - u_l| = \max |g_k - g_l|$. So the $u_k$ form a uniformly Cauchy sequence on $\bar{\mathbb{D}}$, and the limit is continuous on $\bar{\mathbb{D}}$ and equal to $g$ on the circle. Inside the disc, $u_k = P[g_k] \to P[g]$, so the limit is $P[g]$.

## A holomorphic function from its real part

The function $H[g]$ of @eq:harm-herglotz is holomorphic with real part $P[g]$. This recovers a holomorphic function from the values of its real part on the circle.

::: proposition prop:harm-schwarz-formula (Schwarz's formula)
Let $f$ be holomorphic on an open set that contains $\bar{\mathbb{D}}$, and let $u = \operatorname{Re} f$. Then for $z \in \mathbb{D}$
$$ f(z) = \frac{1}{2\pi} \int_0^{2\pi} \frac{e^{it} + z}{e^{it} - z} \, u(e^{it}) \, dt + i \operatorname{Im} f(0) . $$
:::

::: proof
Both sides are holomorphic on $\mathbb{D}$. By @thm:harm-poisson-formula and @eq:harm-herglotz they have the same real part $u$. Their difference has real part $0$, so it is an imaginary constant by @prop:hol-modulus-constant. At $z = 0$ the integral is the mean of $u$, which is $\operatorname{Re} f(0)$. So the difference is $0$ at $z = 0$.
:::

::: lean prop:harm-schwarz-formula
:::

For example, let $u(e^{it}) = \cos t$. Expand $\frac{e^{it} + z}{e^{it} - z} = 1 + 2 \sum_{n \ge 1} z^n e^{-int}$ and integrate term by term against $\cos t$. Only the term with $n = 1$ remains, and the integral is $z$. So the holomorphic functions with real part $\cos t$ on the circle are $z + ic$ with $c$ real.

## Computing the Poisson integral

The integrand of the Poisson integral has the period $2\pi$ in $t$. The trapezoid rule on $N$ equally spaced points is the right tool, as in Chapter 4 (@prop:cif-trapezoid-error).

::: algorithm alg:harm-poisson (Poisson integral by the trapezoid rule)
Input: boundary values $g$, a point $z = re^{i\theta}$ with $r < 1$, and a number $N$ of nodes.

1. For $k = 0, \dots, N - 1$ put $t_k = 2\pi k/N$.
2. Return $\frac{1}{N} \sum_{k = 0}^{N - 1} P_r(\theta - t_k) \, g(t_k)$.
:::

The Go function below does this.

```go file=examples/N5/poisson/poisson.go region=poisson
var s float64
for k := 0; k < n; k++ {
    t := 2 * math.Pi * float64(k) / float64(n)
    s += Kernel(r, phi-t) * g(t)
}
return s / float64(n), nil
```

The Fourier coefficients of $t \mapsto P_r(\theta - t)$ are $r^{|n|} e^{-in\theta}$. So for a trigonometric polynomial $g$ of degree $d$ the error is at most a constant times $r^{N - d}$, and it falls fast when $r$ is not close to $1$. The tests check $u = x$, $x^2 - y^2$ and $1 + 3x^2 y - y^3$ at three points with $N = 64$; the errors are below $10^{-11}$.

For a jump the kernel decides the accuracy. Near $r = 1$ its peak has the width $1 - r$, and the nodes must resolve it. For the step of @eq:harm-step at $z = ir$, $N = 64$ gives the error $2 \cdot 10^{-3}$ for $r = 0.9$, but the value $3.2$ instead of $0.997$ for $r = 0.99$. With $N = 256$ the error at $r = 0.99$ is still $0.17$. We need $N$ large compared with $1/(1 - r)$.

## Relaxation on a grid

A second method uses no formula and works on any region. Cover the disc with a square grid of step $h$. By @prop:hder-five-point, a harmonic function at a node is close to the mean of the values at the four neighbours. Relaxation makes this exact, step by step.

::: algorithm alg:harm-relax (Jacobi relaxation)
Input: boundary values $g$, a grid of step $h = 2/m$ on the square $[-1, 1]^2$, and a tolerance.

1. At each node outside the open disc, fix the value $g$ at the nearest point of the circle. At each node inside, start with $0$.
2. Replace the value at each inside node by the mean of the old values at its four neighbours.
3. Repeat step 2 until the largest change is below the tolerance.
:::

```go file=examples/N5/poisson/poisson.go region=relax
var change float64
for i := 1; i < m; i++ {
    for j := 1; j < m; j++ {
        if !g.Inside[i][j] {
            continue
        }
        v := (g.U[i-1][j] + g.U[i+1][j] + g.U[i][j-1] + g.U[i][j+1]) / 4
        change = math.Max(change, math.Abs(v-g.U[i][j]))
        next[i][j] = v
    }
}
g.U, next = next, g.U
```

For $g(t) = \cos 2t$ the solution is $x^2 - y^2$. With $m = 20$, $40$ and $80$ and the tolerance $10^{-10}$, relaxation needs $309$, $1141$ and $4171$ sweeps, and the largest errors at the nodes are $0.057$, $0.040$ and $0.020$. The error is of the order $h$. It comes from the nodes near the circle, which take the boundary value of a point at a distance up to $h$. The number of sweeps grows like $m^2$. For the disc the Poisson integral is faster and more accurate; for other regions relaxation still works.

::: check chk:harm-dirichlet
1. Solve the Dirichlet problem in the disc with the boundary values $\sin^2 \theta$.
2. Find a holomorphic $f$ on $\mathbb{D}$ with $\operatorname{Re} f = \cos 2\theta + \sin \theta$ on the circle and $f(0) = 0$.
3. Use @eq:harm-step to find $u(0)$ and the limit of $u(ir)$ as $r \to 1$.
:::
