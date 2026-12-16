---
title: Numerical methods
---

Few boundary value problems have solutions in closed form. This section gives two numerical methods. The first reduces the problem to initial value problems and a root of a function of one variable. The second replaces the derivatives by differences and solves one linear system.

## Shooting

Let $y'' = f(t, y, y')$ on $[a, b]$ with $y(a) = \alpha$ and $y(b) = \beta$. For a number $m$ let $y(t; m)$ solve the initial value problem with $y(a) = \alpha$ and $y'(a) = m$, and let
$$ F(m) = y(b; m) - \beta . $$ {#eq:bvp-miss}
The solutions of the boundary value problem are the functions $y(\cdot\,; m)$ with $F(m) = 0$. The **shooting method** computes $F$ with a solver for initial value problems and finds its roots with a method for equations in one variable, such as the [[bisection-method]] or the secant method. @fig:bvp-opening shows the curves $y(\cdot\,; m)$ for $y'' = \frac32 y^2$, and the misses $F(m)$ are their heights at $t = 1$ minus the target $1$.

::: proposition prop:bvp-shooting (The miss as a function of the slope)
Let $f$ be of class $C^1$, and let $y(\cdot\,; m)$ exist on $[a, b]$ for the slopes $m$ in an open interval $I$.

1. $F$ is differentiable on $I$, and $F'(m) = z(b)$, where $z$ solves the variational equation
$$ z'' = f_y(t, y, y') \, z + f_{y'}(t, y, y') \, z' , \qquad z(a) = 0 , \quad z'(a) = 1 , $$ {#eq:bvp-variational}
along $y = y(\cdot\,; m)$.
2. If the equation is linear, $y'' + p y' + q y = g$, then $F(m) = F(0) + m \, z(b)$, where $z$ solves $z'' + p z' + q z = 0$ with $z(a) = 0$, $z'(a) = 1$. The boundary value problem has exactly one solution if and only if $z(b) \ne 0$, and one step of the secant method from any two slopes $m_0 \ne m_1$ gives it.
:::

::: proof
Write the equation as the system $x_1' = x_2$, $x_2' = f(t, x_1, x_2)$ with the initial value $(\alpha, m)$. By @thm:dep-differentiable the solution is of class $C^1$ in the initial value, and its derivative in the direction $(0, 1)$ solves the variational system $z_1' = z_2$, $z_2' = f_y z_1 + f_{y'} z_2$ with $z(a) = (0, 1)$. This is @eq:bvp-variational for $z = z_1$, and $F'(m) = z_1(b)$.

For a linear equation, $y(t; m) - y(t; 0)$ solves the homogeneous equation with the initial values $0$ and $m$, so it is $m z(t)$, and $F(m) = F(0) + m z(b)$. If $z(b) \ne 0$, $F$ has exactly one root. If $z(b) = 0$, then $z$ is a nonzero solution of the homogeneous problem with $y(a) = y(b) = 0$, and @thm:bvp-alternative excludes a unique solution. The secant through two points of the graph of an affine function with $F(m_0) \ne F(m_1)$ is the graph itself, so its root is the root of $F$.
:::

::: algorithm alg:bvp-shooting (Shooting with the secant method)
1. input: the function $f$, the ends $a < b$, the values $\alpha$, $\beta$, two slopes $m_0 \ne m_1$, the number $n$ of Runge-Kutta steps, a tolerance $\varepsilon$ and a largest number $K$ of iterations
2. compute $F(m_0)$ and $F(m_1)$ from @eq:bvp-miss, by @alg:foe-rk4 with $n$ steps on the system $y' = v$, $v' = f(t, y, v)$
3. for $k = 1, \dots, K$:
4. $\quad$ if $|F(m_1)| < \varepsilon$, return $m_1$
5. $\quad$ if $F(m_1) = F(m_0)$, stop with a failure
6. $\quad$ set $m_2 = m_1 - F(m_1) \frac{m_1 - m_0}{F(m_1) - F(m_0)}$, then $m_0 = m_1$, $m_1 = m_2$, and compute $F(m_1)$
7. stop with a failure
:::

The Go package `bvp` of this volume has the method as the function `Shoot`, which calls `Miss` for @eq:bvp-miss with the Runge-Kutta solver of Chapter 1. Steps 2 to 6 are these lines.

```go file=examples/N4/bvp/bvp.go region=shooting
f0 := Miss(f, a, b, alpha, beta, m0, n)
f1 := Miss(f, a, b, alpha, beta, m1, n)
for k := 0; k < maxit; k++ {
    if math.Abs(f1) < tol {
        return m1, nil
    }
    if f1 == f0 {
        break
    }
    m0, m1 = m1, m1-f1*(m1-m0)/(f1-f0)
    f0, f1 = f1, Miss(f, a, b, alpha, beta, m1, n)
}
```

For $y'' = \frac32 y^2$ with $y(0) = 4$ and $y(1) = 1$, the function $y = \frac{4}{(1 + t)^2}$ has $y'' = \frac{24}{(1 + t)^4} = \frac32 y^2$ and the right end values, so the slope $-8$ is a root of $F$. The secant method from $m_0 = -7$, $m_1 = -9$ finds it in $6$ steps. From $m_0 = -30$, $m_1 = -40$ it finds the second root $-35.8585$ in $5$ steps. Which root the method finds depends on the start, and a scan of $F$ over a range of slopes, as in @fig:bvp-opening, shows how many roots there are.

::: pitfall pit:bvp-shooting-unstable (Shooting through a growing solution)
Shooting needs $y(b; m)$ to depend on $m$ in a reasonable way. For $y'' = k^2 y$ on $[0, 1]$ with $y(0) = y(1) = 1$, the function $z$ of @prop:bvp-shooting is $\sinh(kt)/k$, so $F'(m) = \sinh(k) / k$. For $k = 50$ this is $5.2 \cdot 10^{19}$. The root is close to $m = -50$, and its rounding error in double precision is about $50 \cdot 1.1 \cdot 10^{-16}$, which changes $y(1)$ by about $3 \cdot 10^{5}$. No slope in floating point hits the target. The remedy is multiple shooting, which starts new initial value problems at several points of $[a, b]$ and matches them [@ascherbook1995, Chapter 4], or a method that treats all points at once, such as the next one.
:::

## Finite differences

Take $n$ equal steps $h = \frac{b - a}{n}$ and the grid $t_i = a + i h$ for $0 \le i \le n$. By Taylor's theorem, a function of class $C^4$ satisfies
$$ \frac{y(t_{i-1}) - 2 y(t_i) + y(t_{i+1})}{h^2} = y''(t_i) + \frac{h^2}{12} \, y''''(\xi_i) $$ {#eq:bvp-central-difference}
with some $\xi_i \in (t_{i-1}, t_{i+1})$. The **finite difference method** for $-y'' + q y = g$ with $y(a) = \alpha$, $y(b) = \beta$ replaces $y''(t_i)$ by the difference quotient and asks for numbers $y_0, \dots, y_n$ with $y_0 = \alpha$, $y_n = \beta$ and
$$ -y_{i-1} + \big( 2 + h^2 q(t_i) \big) y_i - y_{i+1} = h^2 g(t_i) , \qquad 1 \le i \le n - 1 . $$ {#eq:bvp-scheme}
These are $n - 1$ linear equations for $y_1, \dots, y_{n-1}$, and each involves only three neighbours, so the matrix is tridiagonal. [[gaussian-elimination]] on a tridiagonal matrix touches only the three diagonals, and its count of operations grows like $n$, not like $n^3$. In this form it is called the Thomas algorithm.

::: algorithm alg:bvp-tridiagonal (Finite differences with the Thomas algorithm)
1. input: the functions $q$, $g$, the ends $a < b$, the values $\alpha$, $\beta$ and the number $n \ge 2$ of steps
2. set $h = (b - a)/n$; for $1 \le i \le n - 1$ set $l_i = -1$, $d_i = 2 + h^2 q(t_i)$, $u_i = -1$ and $r_i = h^2 g(t_i)$; add $\alpha$ to $r_1$ and $\beta$ to $r_{n-1}$
3. set $m_1 = d_1$ and $x_1 = r_1 / m_1$
4. for $i = 2, \dots, n - 1$: set $c_{i-1} = u_{i-1} / m_{i-1}$, $m_i = d_i - l_i c_{i-1}$ and $x_i = (r_i - l_i x_{i-1}) / m_i$
5. set $y_{n-1} = x_{n-1}$, and for $i = n - 2, \dots, 1$ set $y_i = x_i - c_i y_{i+1}$
6. return $y_0 = \alpha$, $y_1, \dots, y_{n-1}$ and $y_n = \beta$
:::

In the package, the function `FiniteDifference` sets up the rows of step 2,

```go file=examples/N4/bvp/bvp.go region=fd
for i := 0; i < k; i++ {
    t := ts[i+1]
    l[i], d[i], u[i] = -1, 2+h*h*q(t), -1
    r[i] = h * h * g(t)
}
r[0] += alpha
r[k-1] += beta
```

and the function `Thomas` does steps 3 to 5, with the indices shifted to start at $0$ and the values $y_i$ stored in place of the $x_i$.

```go file=examples/N4/bvp/bvp.go region=thomas
m := d[0]
x[0] = r[0] / m
for i := 1; i < n; i++ {
    c[i-1] = u[i-1] / m
    m = d[i] - l[i]*c[i-1]
    x[i] = (r[i] - l[i]*x[i-1]) / m
}
for i := n - 2; i >= 0; i-- {
    x[i] -= c[i] * x[i+1]
}
```

The algorithm divides by the pivots $m_i$ without a search for a larger pivot. For $q \ge 0$ this is safe. We have $m_1 = d_1 \ge 2$, and if $m_{i-1} \ge 1$, then $c_{i-1} = -1/m_{i-1}$ and $m_i = d_i - 1/m_{i-1} \ge 2 - 1 = 1$. So all pivots are at least $1$. For $q = 0$ they are $m_i = \frac{i + 1}{i}$.

## The error of finite differences

The values $y_i$ approximate $y(t_i)$ with an error of order $h^2$. The proof is the maximum principle of @sec:bvp-maximum on the grid.

::: theorem thm:bvp-finite-difference (The error of finite differences)
Let $q \ge 0$ and $g$ be continuous on $[a, b]$, and let the solution $y$ of $-y'' + q y = g$, $y(a) = \alpha$, $y(b) = \beta$ be of class $C^4$ with $|y''''| \le M_4$. Then the system @eq:bvp-scheme with $y_0 = \alpha$, $y_n = \beta$ has exactly one solution, and
$$ |y_i - y(t_i)| \le \frac{h^2 M_4}{24} (t_i - a)(b - t_i) \le \frac{h^2 (b - a)^2 M_4}{96} , \qquad 0 \le i \le n . $$ {#eq:bvp-fd-error}
:::

::: proof
Write $(A w)_i = -w_{i-1} + (2 + h^2 q_i) w_i - w_{i+1}$ for $1 \le i \le n - 1$, with $q_i = q(t_i)$. We first prove a discrete maximum principle: if $(A w)_i \le 0$ for $1 \le i \le n - 1$, $w_0 \le 0$ and $w_n \le 0$, then $w_i \le 0$ for all $i$. Suppose that $M = \max_i w_i > 0$, and let $i$ be the smallest index with $w_i = M$. Then $0 < i < n$, and
$$ (A w)_i = (w_i - w_{i-1}) + (w_i - w_{i+1}) + h^2 q_i w_i \le 0 . $$
All three terms are at least $0$, and the first is positive since $w_{i-1} < M$ by the choice of $i$. This is a contradiction.

If $w$ solves the homogeneous system, $A w = 0$ with $w_0 = w_n = 0$, the principle applied to $w$ and to $-w$ gives $w = 0$. So the square system @eq:bvp-scheme has exactly one solution.

Let $Y_i = y(t_i)$ and $e_i = Y_i - y_i$. By @eq:bvp-central-difference and $-y'' + q y = g$,
$$ (A Y)_i = h^2 \big( -y''(t_i) + q_i Y_i \big) - \frac{h^4}{12} y''''(\xi_i) = h^2 g(t_i) - \frac{h^4}{12} y''''(\xi_i) , $$
and subtracting @eq:bvp-scheme gives $|(A e)_i| \le \frac{h^4 M_4}{12}$ with $e_0 = e_n = 0$. Let $W_i = \frac{h^2 M_4}{24} (t_i - a)(b - t_i)$. The central difference is exact for polynomials of degree $2$, so $-W_{i-1} + 2 W_i - W_{i+1} = -h^2 \cdot \frac{h^2 M_4}{24} \cdot (-2) = \frac{h^4 M_4}{12}$, and with $h^2 q_i W_i \ge 0$ we get $(A W)_i \ge \frac{h^4 M_4}{12}$. So $A(e - W) \le 0$ and $A(-e - W) \le 0$, with zero values at both ends. The discrete maximum principle gives $\pm e_i \le W_i$, which is @eq:bvp-fd-error, since $(t - a)(b - t) \le \frac14 (b - a)^2$.
:::

The bound is a discrete form of @eq:bvp-max-bound, with the error of the difference quotient in place of $g$. @fig:bvp-fd-error tests it on $-y'' + (1 + t) y = g$ on $[0, 1]$, with $g$ chosen so that $y = \sin \pi t + t$, for which $M_4 = \pi^4$. The errors at $h = \frac14, \frac18, \frac1{16}, \frac1{32}$ are $4.57 \cdot 10^{-2}$, $1.12 \cdot 10^{-2}$, $2.79 \cdot 10^{-3}$ and $6.98 \cdot 10^{-4}$. Each halving of $h$ divides the error by about $4$, and each error is below the bound $\frac{h^2 \pi^4}{96}$. The Go tests of the package check this ratio and the bound.

::: figure fig:bvp-fd-error {fig=n4-bvp-fd-error width=1.0}
The largest error of the finite difference method for $-y'' + (1 + t) y = g$ on $[0, 1]$ with the exact solution $y = \sin \pi t + t$, for $h = 2^{-2}, \dots, 2^{-10}$, on logarithmic scales (dots). The dashed line is the bound $\frac{h^2 \pi^4}{96}$ of @thm:bvp-finite-difference. Both have the slope $2$.
:::

Nonlinear problems lead to nonlinear systems. For Bratu's problem @eq:bvp-bratu the scheme is $y_{i-1} - 2 y_i + y_{i+1} + h^2 \lambda e^{y_i} = 0$, and the [[newton-method]] for this system solves one tridiagonal system in each step. The function `Bratu` of the package does this. With $\lambda = 1$ and $400$ steps, the start $y = 0$ leads to the lower solution with $u(\frac12) \approx 0.1405$, and the start $4 \sin \pi t$ leads to the upper one with $u(\frac12) \approx 4.09$, as in the table of @sec:bvp-nonlinear.

::: check chk:bvp-numerics
1. Shooting for the linear problem $y'' = y$ on $[0, 1]$ with $y(0) = 0$, $y(1) = 1$: find $F(m)$, and the slope that the first secant step gives from $m_0 = 0$, $m_1 = 1$.
2. Write the system @eq:bvp-scheme for $-y'' = 1$ on $[0, 1]$ with zero end values and $h = \frac14$, and solve it. Compare with $\frac12 t (1 - t)$.
3. How does the bound @eq:bvp-fd-error change when $h$ is divided by $10$?
:::
