---
title: Adams methods
---

Let $y$ solve the initial value problem @eq:osm-ivp in $\mathbb{R}^{d}$, with the step $h$, the points $t_n = t_0 + nh$ and the approximations $y_n$ to $y(t_n)$. We write $f_n = f(t_n, y_n)$. A one-step method forgets $f_{n - 1}, f_{n - 2}, \dots$ after it has used them. The Adams methods keep them. They start from the integral form of the equation,
$$ y(t_{n + k}) = y(t_{n + k - 1}) + \int_{t_{n + k - 1}}^{t_{n + k}} f(t, y(t)) \, dt , $$ {#eq:lmm-integral}
and replace the integrand by a polynomial through known values of $f$.

## Adams-Bashforth methods

Suppose that $y_n, \dots, y_{n + k - 1}$ are known, and so $f_n, \dots, f_{n + k - 1}$. Let $p$ be the polynomial of degree at most $k - 1$ with $p(t_{n + j}) = f_{n + j}$ for $j = 0, \dots, k - 1$ (@eq:itp-problem). Put $p$ into @eq:lmm-integral in place of the integrand. In the variable $s = (t - t_n)/h$ the nodes are $0, 1, \dots, k - 1$, and with the Lagrange basis $\ell_0, \dots, \ell_{k - 1}$ of these nodes (@eq:itp-lagrange) the interpolant is $p(t_n + sh) = \sum_j f_{n + j} \ell_j(s)$. So
$$ y_{n + k} = y_{n + k - 1} + h \sum_{j = 0}^{k - 1} \beta_j f_{n + j} , \qquad \beta_j = \int_{k - 1}^{k} \ell_j(s) \, ds . $$ {#eq:lmm-ab}
This is the **Adams-Bashforth method** with $k$ steps. It is explicit: $y_{n + k}$ is given by known values. @fig:lmm-adams-interpolant shows the idea for $k = 3$. The interpolant through three past values of $f$ is carried on over the next step, and the area under it is the increment.

::: figure fig:lmm-adams-interpolant {fig=c1-lmm-adams-interpolant width=0.75}
The Adams-Bashforth method with $k = 3$ and $h = 1$. The quadratic $p$ (accent) interpolates $g(t) = f(t, y(t))$ (grey) at $t_n$, $t_{n + 1}$ and $t_{n + 2}$. The shaded area under $p$ over $[t_{n + 2}, t_{n + 3}]$ is $h (5 f_n - 16 f_{n + 1} + 23 f_{n + 2})/12$, the increment $y_{n + 3} - y_{n + 2}$.
:::

For $k = 3$ the basis is $\ell_0(s) = \frac{1}{2} (s - 1)(s - 2)$, $\ell_1(s) = -s (s - 2)$ and $\ell_2(s) = \frac{1}{2} s (s - 1)$. With $u = s - 2$,
$$ \beta_0 = \int_0^1 \tfrac{1}{2} u (u + 1) \, du = \tfrac{5}{12} , \quad \beta_1 = -\int_0^1 u (u + 2) \, du = -\tfrac{16}{12} , \quad \beta_2 = \int_0^1 \tfrac{1}{2} (u + 1)(u + 2) \, du = \tfrac{23}{12} . $$
The same computation for $k = 1, 2, 4$ gives the first rows of the table below. For $k = 1$ the interpolant is the constant $f_n$, and the method is Euler's method. The weights add up to 1, because the constant $f = 1$ is interpolated exactly and its integral over a step is $h$.

| Method | Formula |
| --- | --- |
| AB1 | $y_{n + 1} = y_n + h f_n$ |
| AB2 | $y_{n + 2} = y_{n + 1} + \frac{h}{2} (3 f_{n + 1} - f_n)$ |
| AB3 | $y_{n + 3} = y_{n + 2} + \frac{h}{12} (23 f_{n + 2} - 16 f_{n + 1} + 5 f_n)$ |
| AB4 | $y_{n + 4} = y_{n + 3} + \frac{h}{24} (55 f_{n + 3} - 59 f_{n + 2} + 37 f_{n + 1} - 9 f_n)$ |
| AM1 | $y_{n + 1} = y_n + h f_{n + 1}$ |
| AM2 | $y_{n + 1} = y_n + \frac{h}{2} (f_{n + 1} + f_n)$ |
| AM3 | $y_{n + 2} = y_{n + 1} + \frac{h}{12} (5 f_{n + 2} + 8 f_{n + 1} - f_n)$ |
| AM4 | $y_{n + 3} = y_{n + 2} + \frac{h}{24} (9 f_{n + 3} + 19 f_{n + 2} - 5 f_{n + 1} + f_n)$ |

The program computes the weights with exact fractions. It builds the Lagrange basis with `math/big`, integrates it, and gets the table for any $k$. We name the methods by their order, as in the table: ABp has $p$ steps.

```go file=examples/C1/multistep/multistep.go region=adams-bashforth
nodes := make([]int, p) // f is interpolated at t_n, ..., t_{n+p-1}
for j := range nodes {
    nodes[j] = j
}
return adams("AB"+itoa(p), p, nodes) // and the interpolant is integrated over [t_{n+p-1}, t_{n+p}]
```

## Adams-Moulton methods

The interpolant of the Adams-Bashforth method is used outside its nodes, where interpolation is least accurate (@thm:itp-error). The **Adams-Moulton method** with $k$ steps adds the new point as a node. Its interpolant $p$ has degree at most $k$ and the nodes $t_n, \dots, t_{n + k}$, and
$$ y_{n + k} = y_{n + k - 1} + h \sum_{j = 0}^{k} \beta_j f_{n + j} , \qquad \beta_j = \int_{k - 1}^{k} \ell_j(s) \, ds , $$ {#eq:lmm-am}
now with the basis of the $k + 1$ nodes $0, \dots, k$. The value $f_{n + k} = f(t_{n + k}, y_{n + k})$ depends on the unknown $y_{n + k}$, so the method is implicit. With $k = 1$ it is the [[trapezoidal-method|trapezoidal method]], and the [[implicit-euler-method|implicit Euler method]] is the case with the single node $t_{n + 1}$. The table lists AMp, the method of order $p$ with $p - 1$ steps (one step for $p = 1$).

```go file=examples/C1/multistep/multistep.go region=adams-moulton
k := max(p-1, 1)
nodes := make([]int, p) // f is interpolated at the p points t_{n+k-p+1}, ..., t_{n+k}, the new one included
for j := range nodes {
    nodes[j] = k - p + 1 + j
}
return adams("AM"+itoa(p), k, nodes)
```

The equation for $y_{n + k}$ has the form $z = g + h \beta_k f(t_{n + k}, z)$ with a known $g$. As in @prop:osm-implicit-solvable, it has exactly one solution when $h \lvert \beta_k \rvert L < 1$, and fixed point iteration converges to it. Newton's method also works for larger $h$.

## The local error

The error of one step comes from the error of the interpolant. Suppose that the values $y_n, \dots, y_{n + k - 1}$ are exact, $y_{n + j} = y(t_{n + j})$. Then the values of $f$ are the values of $y'$, and the error of the new value is the integral of the interpolation error of $y'$.

::: proposition prop:lmm-adams-coefficients (The error of the Adams methods) {lean="none: the proof needs the error of polynomial interpolation, which this library has not stated yet"}
Let $y$ be a scalar solution, and let the values $y_n, \dots, y_{n + k - 1}$ be exact. If $y \in C^{k + 1}$, the Adams-Bashforth method @eq:lmm-ab gives
$$ y(t_{n + k}) - y_{n + k} = \gamma_k h^{k + 1} y^{(k + 1)}(\xi) , \qquad \gamma_k = \frac{1}{k!} \int_{k - 1}^{k} s (s - 1) \cdots (s - k + 1) \, ds , $$
for some $\xi \in (t_n, t_{n + k})$. If $y \in C^{k + 2}$ and $y_{n + k}$ solves @eq:lmm-am, then $y(t_{n + k}) - y_{n + k} - h \beta_k (f(t_{n + k}, y(t_{n + k})) - f_{n + k}) = \gamma_{k + 1}^{*} h^{k + 2} y^{(k + 2)}(\xi)$ with $\gamma_{k + 1}^{*} = \frac{1}{(k + 1)!} \int_{k - 1}^{k} s (s - 1) \cdots (s - k) \, ds$. In particular the Adams-Bashforth method is exact when $y$ is a polynomial of degree at most $k$, and the Adams-Moulton method when $y$ has degree at most $k + 1$.
:::

::: proof
Take the Adams-Bashforth case. Since the values are exact, $f_{n + j} = y'(t_{n + j})$, and $p$ interpolates $g = y'$. Subtract @eq:lmm-ab from @eq:lmm-integral: $y(t_{n + k}) - y_{n + k} = \int (g - p) \, dt$ over $[t_{n + k - 1}, t_{n + k}]$. By @thm:itp-error, $g(t) - p(t) = g^{(k)}(\xi_t) \, \ell(t) / k!$ with the node polynomial $\ell(t) = \prod_{j < k} (t - t_{n + j})$. Inside the last step $\ell$ has no zero, so it keeps one sign. The quotient $(g - p)/\ell$ is continuous there and lies between the least and the largest value of $g^{(k)}/k!$ on $[t_n, t_{n + k}]$. By the mean value theorem for integrals, $\int (g - p) = c \int \ell$ for a $c$ between these two values, and by the intermediate value theorem $c = g^{(k)}(\xi)/k!$ for some $\xi$. Finally $g^{(k)} = y^{(k + 1)}$, and $\int \ell \, dt = h^{k + 1} \int_{k - 1}^{k} s (s - 1) \cdots (s - k + 1) \, ds$. The Adams-Moulton case is the same with the extra node $t_{n + k}$; the extra term on the left is there because $f_{n + k}$ is computed from $y_{n + k}$ and not from $y(t_{n + k})$.
:::

So the method with $k$ past values of $f$ has the local error $O(h^{k + 1})$, and the implicit one with the same $k$ has $O(h^{k + 2})$. The constants are $\gamma_1, \dots, \gamma_4 = \frac{1}{2}, \frac{5}{12}, \frac{3}{8}, \frac{251}{720}$ for AB1 to AB4, and $\gamma^{*} = -\frac{1}{2}, -\frac{1}{12}, -\frac{1}{24}, -\frac{19}{720}$ for AM1 to AM4. For the same order, the implicit method has the smaller constant: by a factor 5 for order 2, 9 for order 3 and about 13 for order 4. @fig:lmm-adams-errors measures this on $y' = y \cos t$, $y(0) = 1$, with the solution $e^{\sin t}$. The lines have the slopes $-1$ to $-4$, so ABp and AMp converge with the order $p$. The global error is one power of $h$ less than the local error, as for one-step methods; @sec:lmm-equivalence proves this.

::: figure fig:lmm-adams-errors {fig=c1-lmm-adams-errors width=0.8}
The error at $t = 1$ for $y' = y \cos t$, $y(0) = 1$ of AB1 to AB4 (solid) and AM1 to AM4 (dashed) against the number $n$ of steps, with starting values from the classical Runge-Kutta method. Lines of the same colour have the same order $p = 1, 2, 3, 4$ and the slope $-p$. With $n = 320$ the errors of AB4 and AM4 are $7.2 \cdot 10^{-11}$ and $5.5 \cdot 10^{-12}$.
:::

## Predictor and corrector

An implicit method needs a solver at each step. A good start value makes the solver short, and the explicit method of the same order gives one. This is the idea of a **predictor-corrector method**. One step of the pair ABp and AMp has four parts, named by their letters:

1. P (predict): $y^{P}$ by ABp from the past values.
2. E (evaluate): $f^{P} = f(t_{n + k}, y^{P})$.
3. C (correct): $y^{C}$ by AMp, with $f^{P}$ in place of the unknown $f_{n + k}$.
4. E (evaluate): $f_{n + k} = f(t_{n + k}, y^{C})$, the value for later steps.

This PECE scheme is one fixed point step for the corrector equation, started at the predictor. It is explicit and costs two evaluations of $f$ per step. If the values are exact, the predictor has the error $O(h^{p + 1})$. Then $f^{P}$ differs from the exact value by $O(h^{p + 1})$, and the corrector uses it with the factor $h \beta_k$. So $y^{C}$ differs from the solution of the corrector equation by $O(h^{p + 2})$, and the pair has the order $p$ and almost the error of the corrector.

```go file=examples/C1/multistep/multistep.go region=pece
yp := append([]float64(nil), ys[m-1]...) // P: y^P = y_{m-1} + h sum beta*_j f_{m-p+j}
for j := 0; j < p; j++ {
    for i := range yp {
        yp[i] += h * bp[j] * fs[m-p+j][i]
    }
}
fp := f(t, yp)                           // E
yc := append([]float64(nil), ys[m-1]...) // C: y^C = y_{m-1} + h (sum beta_j f_{m-kc+j} + beta_kc f^P)
for j := 0; j < kc; j++ {
    for i := range yc {
        yc[i] += h * bc[j] * fs[m-kc+j][i]
    }
}
for i := range yc {
    yc[i] += h * bc[kc] * fp[i]
}
ys = append(ys, yc)
fs = append(fs, f(t, yc)) // E
```

The pair also estimates its own error, with no extra cost. Let $C^{*} = \gamma_p$ and $C = \gamma_p^{*}$ be the constants of ABp and AMp. For exact past values,
$$ y(t_{n + k}) - y^{P} \approx C^{*} h^{p + 1} y^{(p + 1)} , \qquad y(t_{n + k}) - y^{C} \approx C h^{p + 1} y^{(p + 1)} . $$
Subtract the two: $y^{C} - y^{P} \approx (C^{*} - C) h^{p + 1} y^{(p + 1)}$. So
$$ y(t_{n + k}) - y^{C} \approx \frac{C}{C^{*} - C} \, (y^{C} - y^{P}) . $$ {#eq:lmm-milne}
This is Milne's device. The factor is $-\frac{1}{6}$ for $p = 2$ and $-\frac{19}{270}$ for $p = 4$. The difference of two results of the same order estimates the error, as with the step halving of Chapter 10. On a test problem the Go tests check that the estimate lies between 0.7 and 1.4 times the true local error. A code compares it with the tolerance, and accepts or rejects the step.

## The cost against Runge-Kutta methods

The classical Runge-Kutta method of order 4 needs four evaluations of $f$ per step. AB4 needs one, and the PECE pair of order 4 needs two. When the evaluations dominate the cost, as for the orbits of planets with many bodies or for $f$ given by a large simulation, this is a factor of 2 to 4. The price is that the method needs $k$ starting values, and that a change of the step is not free: the past values lie on the old grid. @sec:lmm-practice returns to both points. First we need the theory of the general method, which will show that not every choice of coefficients works.

::: pitfall pit:lmm-start-order
The starting values $y_1, \dots, y_{k - 1}$ must be as accurate as the method. If AB4 starts with Euler steps, the error $O(h^{2})$ of the start values spoils the order 4 of all later values. A Runge-Kutta method of order $p$, or of order $p - 1$ for the few start steps, keeps the order.
:::

::: check chk:lmm-adams
1. Show that the weights $\beta_j$ of @eq:lmm-ab add up to 1 for every $k$.
2. Make one step of AB2 for $y' = -y$ with $h = 0.1$, $y_0 = 1$ and $y_1 = e^{-0.1}$. Compare $y_2$ with $e^{-0.2}$.
3. In a PECE step of order 2, $y^{P} = 1.2340$ and $y^{C} = 1.2316$. Estimate the error of $y^{C}$.
:::
