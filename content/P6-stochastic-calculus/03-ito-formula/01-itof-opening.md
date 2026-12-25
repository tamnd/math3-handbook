---
title: "The chain rule fails"
---

For a path $a$ in $C^1$ and $f$ in $C^1$, the chain rule of ordinary calculus gives $f(a(t)) = f(a(0)) + \int_0^t f'(a(s)) \, a'(s) \, ds$. The same holds for a continuous path of finite variation, with the Stieltjes integral $\int f'(a) \, da$. Indeed, for a partition $0 = t_0 < t_1 < \dots < t_n = t$, the mean value theorem and the continuity of $a$ give points $s_k$ in $[t_k, t_{k+1}]$ with $f(a(t_{k+1})) - f(a(t_k)) = f'(a(s_k)) \, (a(t_{k+1}) - a(t_k))$. The sum of these terms is $f(a(t)) - f(a(0))$ for every partition, and as the mesh tends to $0$ it tends to the Stieltjes integral, which exists by @thm:bv-rs-exists because $f'(a)$ is continuous. Applied to a Brownian path with $f(x) = x^2$, it would give $B_t^2 = 2 \int_0^t B_s \, dB_s$. Section 2.5 found instead
$$ B_t^2 = 2 \int_0^t B_s \, dB_s + t , $$
which is @eq:itoi-bdb. The extra term $t$ is the quadratic variation of $B$.

Taylor's formula shows where such a term comes from for any $f$ in $C^2$. Take a partition $0 = t_0 < \dots < t_n = t$ and write $\Delta_k B = B_{t_{k+1}} - B_{t_k}$ and $\Delta_k t = t_{k+1} - t_k$. Then
$$ f(B_t) - f(B_0) = \sum_k f'(B_{t_k}) \, \Delta_k B + \frac12 \sum_k f''(\xi_k) \, (\Delta_k B)^2 , $$
with $\xi_k$ between $B_{t_k}$ and $B_{t_{k+1}}$. As the mesh tends to $0$, the first sum tends to $\int_0^t f'(B) \, dB$ by @prop:itoi-riemann. For a path of finite variation the second sum tends to $0$. For $B$ it does not: $(\Delta_k B)^2$ has the mean $\Delta_k t$, the sums of squares tend to $t$, and the second sum behaves like $\frac12 \sum_k f''(B_{t_k}) \, \Delta_k t$, which tends to $\frac12 \int_0^t f''(B_s) \, ds$. The result should be
$$ f(B_t) = f(B_0) + \int_0^t f'(B_s) \, dB_s + \frac12 \int_0^t f''(B_s) \, ds . $$ {#eq:itof-one}
The rule of thumb is $(dB)^2 = dt$: in the expansion of $df(B)$ to second order, the square of $dB$ is of the same size as $dt$ and stays. Section 3.3 proves @eq:itof-one in a general form, and @exr:itof-taylor turns the Taylor argument itself into a proof.

::: example ex:itof-exp (The exponential of a Brownian path)
Take $f(x) = e^x$, so $f' = f'' = f$, and the path of @ex:itoi-three-sums on $[0, 1]$ with $2000$ steps, which ends at $B_1 = -0.0520$. The change is $e^{B_1} - 1 = -0.0507$. The left sum of $e^{B} \, dB$ is $-0.7394$, so the chain rule misses the change by about $0.689$. Half the left sum of $e^{B} \, dt$ is $0.7033$, and the two sums of @eq:itof-one together give $-0.0361$. The remaining error, about $-0.015$, comes from the grid; on every tenth point of the same path, with $200$ steps, it is about $-0.077$. @fig:itof-taylor follows the three terms in time.
:::

::: algorithm alg:itof-terms (The terms of the formula along a path)
The function `ExpTerms` reads a path on a grid of $[0, t]$ and returns the change $e^{B_t} - e^{B_0}$ and the two sums of @eq:itof-one for $f(x) = e^x$.

```go file=examples/P6/itoformula/itoformula.go region=terms
for k := 0; k < n; k++ {
    e := math.Exp(b[k])          // f'(B) = f''(B) = e^B at the left end
    first += e * (b[k+1] - b[k]) // the sum of f'(B) dB
    second += 0.5 * e * h        // the sum of f''(B) dt / 2
}
```
:::

::: check chk:itof-opening
1. What does the chain rule of ordinary calculus predict for $B_t^3$, and what term does @eq:itof-one add?
2. Why does the second sum of the Taylor expansion tend to $0$ for a path in $C^1$?
:::
