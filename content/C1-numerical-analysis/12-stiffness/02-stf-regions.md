---
title: The test equation and stability regions
---

The linearization @eq:stf-linearized reduces the question of stability to linear systems $e' = J e$. If $J$ is diagonalizable, a change of variables splits such a system into scalar equations $w' = \lambda w$, one for each eigenvalue. So we first study a method on one scalar equation.

::: definition def:stf-test-equation (Test equation)
The **test equation** of Dahlquist is
$$ y' = \lambda y , \qquad y(0) = 1 , \qquad \lambda \in \mathbb{C} , $$ {#eq:stf-test}
with the solution $y(t) = e^{\lambda t}$. It decays when $\operatorname{Re} \lambda < 0$.
:::

::: lean def:stf-test-equation
:::

The number $\lambda$ is complex, since real matrices can have complex eigenvalues, such as $\pm i \omega$ for an oscillator. A method applied to @eq:stf-test with the step $h$ depends on $h$ and $\lambda$ only through the product $z = h \lambda$. We want the computed values to decay, or at least to stay bounded, when the exact solution decays.

## The stability function

::: theorem thm:stf-stability-function (Stability function of a Runge-Kutta method)
Let a Runge-Kutta method have the tableau $A$, $b$, $c$ with $s$ stages, and let $\mathbb{1} = (1, \dots, 1)^{T} \in \mathbb{R}^{s}$. One step of the method on @eq:stf-test from $y_0$ gives $y_1 = R(z) \, y_0$, $z = h \lambda$, whenever $I - z A$ is invertible, with
$$ R(z) = 1 + z \, b^{T} (I - z A)^{-1} \mathbb{1} = \frac{\det (I - z A + z \mathbb{1} b^{T})}{\det (I - z A)} . $$ {#eq:stf-stability-function}
So $R$ is a rational function whose numerator and denominator have degree at most $s$. For an explicit method $R$ is a polynomial of degree at most $s$. If the method has order $p$, then $R(z) = e^{z} + O(z^{p + 1})$ as $z \to 0$.
:::

::: proof
Write $K_i = h k_i$ for the stages of @eq:osm-runge-kutta. On $f(t, y) = \lambda y$ they satisfy $K_i = z (y_0 + \sum_j a_{ij} K_j)$, that is $(I - z A) K = z y_0 \mathbb{1}$. Then $y_1 = y_0 + b^{T} K = (1 + z b^{T} (I - z A)^{-1} \mathbb{1}) \, y_0$. For the second form, the matrix determinant lemma $\det (M + u v^{T}) = \det M \, (1 + v^{T} M^{-1} u)$ with $M = I - z A$, $u = z \mathbb{1}$ and $v = b$ gives the quotient. Each determinant is a polynomial of degree at most $s$ in $z$, since each entry has degree at most 1. For an explicit method $A$ is strictly lower triangular, so $\det (I - z A) = 1$. A method of order $p$ has the local error $O(h^{p + 1})$ on the smooth problem @eq:stf-test with fixed $\lambda$. Since $y(h) = e^{z}$, this gives $R(z) - e^{z} = O(z^{p + 1})$.
:::

::: lean thm:stf-stability-function
:::

::: definition def:stf-stability-function (Stability function)
The rational function $R$ of @eq:stf-stability-function is the **stability function** of the Runge-Kutta method.
:::

::: lean def:stf-stability-function
:::

For explicit Euler, $R(z) = 1 + z$, which is @eq:stf-euler-factor with $z = -50 h$. For implicit Euler, $R(z) = 1/(1 - z)$, and for the trapezoidal method, $R(z) = (1 + z/2)/(1 - z/2)$. For an explicit method with $s$ stages and order $p = s \le 4$, the polynomial $R$ agrees with $e^{z}$ up to $z^{s}$, so it is the Taylor polynomial $1 + z + \dots + z^{s}/s!$. For RK4 this is
$$ R(z) = 1 + z + \frac{z^{2}}{2} + \frac{z^{3}}{6} + \frac{z^{4}}{24} . $$ {#eq:stf-rk4}
The program computes $R(z)$ for any tableau. It solves the complex linear system $(I - z A) k = \mathbb{1}$ by Gaussian elimination and forms $1 + z \, b^{T} k$.

```go file=examples/C1/stiff/stiff.go region=stability-function
s := len(m.B)
M := make([][]complex128, s) // I - zA
one := make([]complex128, s)
for i := range M {
    M[i] = make([]complex128, s)
    for j := range M[i] {
        M[i][j] = -z * complex(m.A[i][j], 0)
    }
    M[i][i]++
    one[i] = 1
}
k := csolve(M, one) // the stages: (I - zA) k = 1
r := complex(1, 0)
for i := range k {
    r += z * complex(m.B[i], 0) * k[i]
}
return r
```

## The region of absolute stability

::: definition def:stf-region (Region of absolute stability)
The **region of absolute stability** of a Runge-Kutta method with the stability function $R$ is
$$ \mathcal{S} = \{ z \in \mathbb{C} : \lvert R(z) \rvert \le 1 \} . $$ {#eq:stf-region}
For a linear multistep method @eq:lmm-method, $\mathcal{S}$ is the set of $z$ with $\alpha_k - z \beta_k \ne 0$ for which the polynomial $\rho(\zeta) - z \sigma(\zeta)$ satisfies the root condition of @def:lmm-root-condition.
:::

::: lean def:stf-region
:::

For $z \in \mathcal{S}$ the values $y_n = R(z)^{n}$ stay bounded. When $\lvert R(z) \rvert > 1$ they grow like $\lvert R(z) \rvert^{n}$, while the exact solution may decay. @sec:stf-multistep-regions explains the multistep case. The figures of this chapter compute $\mathcal{S}$ on a grid: the program evaluates a test at each grid point, and the boundary of the region is drawn as a contour of $\lvert R \rvert = 1$.

```go file=examples/C1/stiff/stiff.go region=region-grid
g := make([][]bool, ny)
for j := range g {
    g[j] = make([]bool, nx)
    y := y0 + float64(j)*(y1-y0)/float64(ny-1)
    for i := range g[j] {
        x := x0 + float64(i)*(x1-x0)/float64(nx-1)
        g[j][i] = stable(complex(x, y))
    }
}
return g
```

@fig:stf-rk-regions shows the regions of five explicit methods. The region of explicit Euler is the disc $\lvert 1 + z \rvert \le 1$, of centre $-1$ and radius 1. All five regions are bounded, as they must be for polynomials, and they grow slowly with the number of stages: on the negative real axis they reach $-2$, $-2$, $-2.51$, $-2.79$ and $-3.31$. RK3 and RK4 contain a segment of the imaginary axis, up to $\sqrt{3}$ and $2 \sqrt{2}$, which matters for oscillations without damping. Explicit Euler and Heun's method contain no point of the imaginary axis except 0, since $\lvert 1 + i y \rvert^{2} = 1 + y^{2}$ and $\lvert 1 + i y - y^{2}/2 \rvert^{2} = 1 + y^{4}/4$.

::: figure fig:stf-rk-regions {fig=c1-stf-rk-regions width=0.8}
The regions of absolute stability of explicit Euler, Heun's method, RK3, RK4 and the Dormand-Prince method of order 5 (shaded). On the negative real axis they end at $-2$, $-2$, $-2.51$, $-2.79$ and $-3.31$. The region of Dormand-Prince has two small islands near $0.95 \pm 3.6 i$, and it does not contain the region of RK4.
:::

## Linear systems

The scalar regions decide the stability of linear systems with a diagonalizable matrix. Here $\kappa(V) = \lVert V \rVert_2 \lVert V^{-1} \rVert_2$ is the [[condition-number|condition number]] of $V$.

::: proposition prop:stf-linear-system (Stability for a linear system) {lean="none: the proof needs the spectral norm of the matrix V and its condition number, and it is long"}
Let $J = V \Lambda V^{-1}$ with $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_m)$, and apply a Runge-Kutta method with the step $h$ to $y' = J y$. Then
$$ \lVert y_n \rVert_2 \le \kappa(V) \, \max_i \lvert R(h \lambda_i) \rvert^{n} \, \lVert y_0 \rVert_2 . $$ {#eq:stf-system-bound}
In particular, if $h \lambda_i \in \mathcal{S}$ for all $i$, then $\lVert y_n \rVert_2 \le \kappa(V) \lVert y_0 \rVert_2$ for all $n$.
:::

::: proof
Let $w = V^{-1} y$. The method commutes with the linear change of variables: if $k_1, \dots, k_s$ are the stages for $y' = J y$ from $y_n$, then $V^{-1} k_i$ are the stages for $w' = \Lambda w$ from $V^{-1} y_n$. This holds since each stage equation of @eq:osm-runge-kutta is linear in the stages and the values. The system $w' = \Lambda w$ is $m$ test equations, one for each component. So $w_{n, i} = R(h \lambda_i)^{n} w_{0, i}$, and $\lVert w_n \rVert_2 \le \max_i \lvert R(h \lambda_i) \rvert^{n} \lVert w_0 \rVert_2$. Then $\lVert y_n \rVert_2 = \lVert V w_n \rVert_2 \le \lVert V \rVert_2 \lVert w_n \rVert_2$ and $\lVert w_0 \rVert_2 \le \lVert V^{-1} \rVert_2 \lVert y_0 \rVert_2$.
:::

For a normal matrix $V$ is unitary and $\kappa(V) = 1$. For a matrix far from normal the factor $\kappa(V)$ can be large, and the eigenvalues give the behaviour for large $n$ but not the transient growth. A typical source of large stiff systems is the method of lines. Replace $u_t = u_{xx}$ on $[0, 1]$, with $u = 0$ at both ends, by the values $u_i(t) \approx u(i \Delta x, t)$ on a grid with $\Delta x = 1/(N + 1)$ and the second difference in $x$:
$$ u_i' = \frac{u_{i - 1} - 2 u_i + u_{i + 1}}{\Delta x^{2}} \qquad (i = 1, \dots, N) , $$ {#eq:stf-heat}
with $u_0 = u_{N + 1} = 0$. The matrix of this system is symmetric, with the eigenvalues
$$ \lambda_k = -\frac{4}{\Delta x^{2}} \sin^{2} \frac{k \pi \Delta x}{2} \qquad (k = 1, \dots, N) , $$
from $-\pi^{2}$ to about $-4/\Delta x^{2}$. For $N = 20$ they lie in $[-1754, -9.85]$. By @prop:stf-linear-system, RK4 is stable for $h \le 2.79/1754 \approx 1.59 \cdot 10^{-3}$, and @fig:stf-eigenvalues shows the two sides of this limit. Halving $\Delta x$ divides the stable step by 4, while the slowest mode, which is the one we want, does not change.

::: figure fig:stf-eigenvalues {fig=c1-stf-eigenvalues width=0.95}
The system @eq:stf-heat with $N = 20$ and RK4. (a) The points $h \lambda_k$ against the region of RK4 (grey): for $h = 1.5 \cdot 10^{-3}$ (drawn above the axis) all lie inside; for $h = 2 \cdot 10^{-3}$ (below) the six largest in size lie outside, the last at $-3.51$. (b) The largest $\lvert u_i \rvert$ for $u_i(0) = 1$ up to $t = 0.1$, logarithmic scale. The smaller step ends at $0.47$; with the larger step $\lvert R(-3.51) \rvert = 2.76$, and the values grow to about $10^{18}$.
:::

::: check chk:stf-regions
1. Compute $R(z)$ for Heun's method from its tableau with @eq:stf-stability-function.
2. Is $z = -1 + i$ in the region of explicit Euler? Is $z = -2.5$ in the region of RK4?
3. With $N = 40$ in @eq:stf-heat, what is the largest stable step of RK4?
:::
