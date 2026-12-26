---
title: The upwind scheme
---

@alg:pfo-characteristics follows curves. Most equations of this volume have no such curves, and there one computes on a grid. The transport equation is the best place to learn how a grid method works and how it can fail, because we know the exact solution.

Let $n = 1$, and let the velocity $b > 0$ be constant. Take a step $h > 0$ in space and a step $\tau > 0$ in time. Let $U_j^k$ be the computed value at the point $x = jh$ at the time $t_k = k\tau$, with $U_j^0 = g(jh)$. The wind blows from the left. So the new value at $jh$ should use the old values at $jh$ and at its left neighbor $(j - 1)h$, the one on the side from which the wind comes. Replace $u_t$ and $u_x$ by difference quotients:
$$ \frac{U_j^{k+1} - U_j^k}{\tau} + b \, \frac{U_j^k - U_{j-1}^k}{h} = 0 . $$

::: definition def:pfo-upwind (Upwind scheme)
The number $\lambda = \frac{b\tau}{h}$ is the **Courant number**. The **upwind scheme** for $u_t + bu_x = 0$ with $b > 0$ is
$$ U_j^{k+1} = (1 - \lambda) U_j^k + \lambda U_{j-1}^k , \qquad U_j^0 = g(jh) \qquad (j \in \mathbb{Z}, \; k \ge 0) . $$ {#eq:pfo-upwind}
:::

::: lean def:pfo-upwind
:::

The Courant number is the distance that the wind covers in one time step, measured in cells of length $h$. For $0 \le \lambda \le 1$ the new value is a mean of two old values, with weights $1 - \lambda$ and $\lambda$. There is a geometric reason. The exact solution takes the value at $jh$ from the point $jh - b\tau = (j - \lambda)h$ of the old time. For $0 \le \lambda \le 1$ this point lies between the two grid points, and the scheme reads the value there by linear interpolation.

::: theorem thm:pfo-upwind (Convergence of the upwind scheme) {lean="none: this library has only the bounds of the computed values, not the error bound"}
Let $b > 0$, $h > 0$ and $\tau > 0$ with $0 < \lambda \le 1$, where $\lambda = \frac{b\tau}{h}$. Let $g$ be a bounded function on $\mathbb{R}$.

1. All computed values satisfy $\inf g \le U_j^k \le \sup g$.
2. Let $g \in C^2(\mathbb{R})$ with $|g''| \le M$ on $\mathbb{R}$, and let $u(x, t) = g(x - bt)$. Then for all $j \in \mathbb{Z}$ and $k \ge 0$
$$ \big| U_j^k - u(jh, t_k) \big| \le \tfrac12 (1 - \lambda) \, b \, t_k M h . $$ {#eq:pfo-upwind-error}
So at the times $t_k \le t_{\max}$ the error is at most $C(\tau + h)$ with $C = \frac12 b M t_{\max}$. For $\lambda = 1$ the scheme is exact.
:::

::: proof
The plan: we show the bounds by induction, then we find the error that one step makes on the exact solution, and then we add these errors.

Step 1, the maximum principle. If $m \le U_j^k \le m'$ for all $j$, then the mean $U_j^{k+1}$ of two such values lies in $[m, m']$. Induction on $k$ with $m = \inf g$ and $m' = \sup g$ gives part 1. In the same way, if numbers $E_j^k$ satisfy $E_j^{k+1} = (1 - \lambda)E_j^k + \lambda E_{j-1}^k + r_j^k$ with $|r_j^k| \le r$, then
$$ \sup_j |E_j^{k+1}| \le \sup_j |E_j^k| + r . $$ {#eq:pfo-stability}

Step 2, the error of one step. Let $u_j^k = u(jh, t_k)$ and $y = jh - bt_k$. Then $u_j^k = g(y)$, $u_{j-1}^k = g(y - h)$ and $u_j^{k+1} = g(y - \lambda h)$. By Taylor's formula at the point $z = y - \lambda h$, with $y - z = \lambda h$ and $(y - h) - z = -(1 - \lambda)h$,
$$ \begin{aligned} g(y) &= g(z) + \lambda h g'(z) + \tfrac12 \lambda^2 h^2 g''(z_1) , \\ g(y - h) &= g(z) - (1 - \lambda) h g'(z) + \tfrac12 (1 - \lambda)^2 h^2 g''(z_2) . \end{aligned} $$
Multiply by $1 - \lambda$ and $\lambda$ and add. The terms with $g'(z)$ cancel, and
$$ \big| (1 - \lambda) u_j^k + \lambda u_{j-1}^k - u_j^{k+1} \big| \le \tfrac12 \lambda (1 - \lambda) \big( \lambda + (1 - \lambda) \big) h^2 M = \tfrac12 \lambda (1 - \lambda) h^2 M . $$

Step 3, the sum. The error $E_j^k = U_j^k - u_j^k$ satisfies the recursion of Step 1 with $r = \frac12 \lambda(1 - \lambda)h^2 M$, and $E_j^0 = 0$. By @eq:pfo-stability, $\sup_j |E_j^k| \le kr$. Since $k\lambda h = kb\tau = bt_k$, this is @eq:pfo-upwind-error. As $1 - \lambda \le 1$ and $h \le \tau + h$, the bound with $C$ follows.
:::

The proof has two parts that return in every convergence proof for a grid method. The scheme nearly holds for the exact solution (Step 2), and it does not enlarge errors (Step 1). The second part is the stability of the scheme, and it is where $\lambda \le 1$ was used.

Stability fails for $\lambda > 1$. Take $U_j^0 = (-1)^j \varepsilon$. Then $U_{j-1}^0 = -U_j^0$, and each step multiplies by $1 - 2\lambda < -1$. An error of size $\varepsilon$ grows like $(2\lambda - 1)^k \varepsilon$. With $\lambda = 1.5$ and $50$ steps the factor is $2^{50} \approx 10^{15}$, so rounding errors destroy the result.

## The centered scheme

Why not use both neighbors? The centered quotient $\frac{U_{j+1} - U_{j-1}}{2h}$ approximates $u_x$ better than the one-sided quotient, and it leads to
$$ U_j^{k+1} = U_j^k - \frac{\lambda}{2} \big( U_{j+1}^k - U_{j-1}^k \big) . $$ {#eq:pfo-centered}

::: proposition prop:pfo-centered (The centered scheme grows)
Let $\lambda > 0$ and $\theta \in \mathbb{R}$. If $U_j^0 = e^{ij\theta}$, then @eq:pfo-centered gives $U_j^k = (1 - i\lambda \sin \theta)^k e^{ij\theta}$, and
$$ |U_j^k| = \big( 1 + \lambda^2 \sin^2 \theta \big)^{k/2} . $$
For the bounded data $U_j^0 = \cos \frac{j\pi}{2}$ the values satisfy $\sup_j |U_j^k| \ge \frac{1}{\sqrt2} (1 + \lambda^2)^{k/2}$.
:::

::: proof
For $U_j = e^{ij\theta}$ we have $U_{j+1} - U_{j-1} = (e^{i\theta} - e^{-i\theta}) U_j = 2i \sin \theta \, U_j$. So one step multiplies by $1 - i\lambda \sin \theta$, whose modulus is $(1 + \lambda^2 \sin^2 \theta)^{1/2}$. The scheme is linear with real coefficients, so for the real parts with $\theta = \frac\pi2$ we get $U_j^k = \operatorname{Re} \big( (1 - i\lambda)^k i^j \big)$. For $j = 0$ and $j = 1$ this is, up to sign, the real and the imaginary part of $(1 - i\lambda)^k$. The larger of the two is at least $\frac{1}{\sqrt2} |1 - i\lambda|^k$.
:::

::: lean prop:pfo-centered
:::

So no fixed Courant number helps: every wave with $\sin \theta \ne 0$ grows, and for a fixed time the number $k = \frac{t}{\tau}$ of steps goes to infinity as $h \to 0$. A better approximation of the derivative gave a scheme that is useless. @fig:pfo-upwind shows both schemes on a step.

::: figure fig:pfo-upwind {fig=n9-pfo-upwind width=0.95}
A step moves to the right, with Courant number $0.8$, after $10$ time steps. The line is the exact solution. (a) The upwind scheme stays between $0$ and $1$ and smears the step over a few cells. (b) The centered scheme reaches the values $3.16$ and $-1.18$.
:::

::: algorithm alg:pfo-upwind (The upwind scheme on a finite grid)
1. input: a list $U_0, \dots, U_m$ of initial values, where $U_0$ is the constant value that flows in from the left, the Courant number $\lambda \in [0, 1]$ and a number $K$ of steps
2. repeat $K$ times: for $j = m, m - 1, \dots, 1$ set $U_j = (1 - \lambda) U_j + \lambda U_{j-1}$
3. return $U_0, \dots, U_m$
:::

The loop runs from right to left. Then $U_{j-1}$ is still the old value when $U_j$ is computed, and one list is enough.

```go file=examples/N9/transport/transport.go region=upwind
for k := 0; k < steps; k++ {
    for j := len(v) - 1; j > 0; j-- {
        v[j] = (1-lambda)*v[j] + lambda*v[j-1]
    }
}
return v
```

For the bump $g(x) = e^{-4x^2}$ we have $M = 8$. With $b = 1$, $\lambda = 0.8$ and $t = 1$ the largest errors for $h = \frac{1}{20}, \frac{1}{40}, \frac{1}{80}$ are $0.0377$, $0.0194$ and $0.0099$. The bounds @eq:pfo-upwind-error are $0.04$, $0.02$ and $0.01$. The error halves with $h$: the scheme has the order $1$.

## The Courant number and the data that a value sees

There is a reason for the condition $\lambda \le 1$ that does not depend on the formula of the scheme. The computed value $U_j^k$ uses only the data $g(ih)$ with $j - k \le i \le j$. The exact value is $g(jh - bt_k)$, and $jh - bt_k = (j - k\lambda)h$. For $\lambda > 1$ this point lies to the left of all the data that the scheme has used. We may change $g$ near that point: the exact solution changes, and the computed value does not. So no scheme with these neighbors can converge for all smooth data when $\lambda > 1$. This is the condition of Courant, Friedrichs and Lewy [@courant1928]. It is necessary and not sufficient, since the centered scheme satisfies it for $\lambda \le 1$ and still fails (@exr:pfo-courant1928).

For $b < 0$ the wind comes from the right, and the upwind scheme uses $U_{j+1}^k$ instead of $U_{j-1}^k$. For a velocity $b(x)$ with both signs one chooses the side at each grid point.

::: check chk:pfo-upwind
1. Let $b = 2$ and $h = 0.1$. Which time steps does @thm:pfo-upwind allow?
2. Do two upwind steps with $\lambda = \frac12$ on the step data $U_j^0 = 1$ for $j \le 0$ and $U_j^0 = 0$ for $j > 0$.
3. Why is the upwind scheme with $\lambda = 1$ exact, and why is this of little use for a velocity $b(x)$ that varies?
:::
