---
title: Families and the devil's staircase
---

In the Arnold family the rotation number is a function of two parameters. For each $K > 0$ it is constant on an interval around every rational value, and it passes each irrational value at one point. Its graph is a staircase with a step at each rational height, and the steps leave room for nothing else when $K = 1$.

## Mode locking

Fix $0 \le K \le 1$, and write $\rho(\omega) = \rho(F_{\omega, K})$ for the translation number of the lift @eq:rotn-arnold. For $K = 0$, $\rho(\omega) = \omega$. In general $F_{\omega + 1, K} = F_{\omega, K} + 1$, so $\rho(\omega + 1) = \rho(\omega) + 1$, and $\rho$ is continuous and nondecreasing by @prop:rotn-continuity.

::: theorem thm:rotn-staircase (The devil's staircase of the Arnold family)
Let $0 < K \le 1$.

1. For every irrational $r$ there is exactly one $\omega$ with $\rho(\omega) = r$.
2. For every rational $p/q$ the set of $\omega$ with $\rho(\omega) = p/q$ is a closed interval $[\omega^-, \omega^+]$. It consists of the $\omega$ for which
$$ \min_x \big( F_{\omega, K}^q(x) - x \big) \le p \le \max_x \big( F_{\omega, K}^q(x) - x \big) . $$ {#eq:rotn-locked}
3. For $K = 1$ every such interval has positive length.
:::

::: proof
Write $F_\omega = F_{\omega, K}$. If $\delta > 0$, then $F_{\omega + \delta} = F_\omega + \delta$, and by induction $F_{\omega + \delta}^q(x) \ge F_\omega^q(x) + \delta$, since $F_\omega$ increases.

1. Since $\rho$ is continuous and $\rho(\omega + 1) = \rho(\omega) + 1$, every value is taken, by the intermediate value theorem. Let $\rho(\omega) = r$ be irrational and $0 < \delta < 1$. The fractional parts of $qr$, $q \ge 1$, are dense in $[0, 1]$, so there is a $q$ with $p - \delta \le qr < p$ for the integer $p = \lceil qr \rceil$. Let $x$ be a point where $F_\omega^q(x) - x$ is largest. By @eq:rotn-error and its proof, this largest value $M_q$ is at least $qr$. Then
$$ F_{\omega + \delta}^q(x) \ge F_\omega^q(x) + \delta \ge x + qr + \delta \ge x + p , $$
and @lem:rotn-compare gives $\rho(\omega + \delta) \ge p/q > r$. So $\rho$ increases strictly at $\omega$, and it takes the value $r$ only once.
2. Let $g_\omega(x) = F_\omega^q(x) - x - p$. By @lem:rotn-compare, $\rho(\omega) \ge p/q$ exactly when $\max g_\omega \ge 0$, and $\rho(\omega) \le p/q$ exactly when $\min g_\omega \le 0$. This is @eq:rotn-locked. The functions $\omega \mapsto \max g_\omega$ and $\omega \mapsto \min g_\omega$ are continuous, and they increase strictly, by the first paragraph. So the first condition holds on an interval $[\omega^-, \infty)$ and the second on $(-\infty, \omega^+]$. Their intersection is not empty, since $\rho$ takes the value $p/q$.
3. If $\omega^- = \omega^+$, then $\max g_\omega = \min g_\omega = 0$ at this $\omega$, so $F_\omega^q(x) = x + p$ for all $x$. The derivative of the left side at $x = \frac12$ is $0$, by the chain rule, since $F_\omega'(\frac12) = 1 - K = 0$. The derivative of the right side is $1$. This is a contradiction.
:::

The intervals of part 2 have positive length for $0 < K < 1$ too, but the proof needs another idea: the identity $F_\omega^q(x) = x + p$ would extend to complex $x$, where $F_\omega$ is not one to one. We use this fact and omit its proof. So for every $K > 0$ the rotation number of the family *locks* to each rational value $p/q$ over a whole interval of $\omega$. This is **mode locking**: the kicked oscillator of @sec:rotn-homeomorphisms completes $p$ cycles during every $q$ kicks, for a whole range of its natural frequencies, and it keeps a periodic orbit when $\omega$ changes a little.

A continuous nondecreasing function that is not constant, but is constant on each of a family of open intervals whose union is dense, is a **devil's staircase**. The Cantor function of N3 (@prop:bv-cantor-function) is one: it is constant on each interval removed from the Cantor set. For $0 < K \le 1$, the function $\rho$ is a devil's staircase. Between two values of $\omega$ with $\rho(\omega) < \rho(\omega')$ lies a whole interval on which $\rho$ is a rational number, so the open steps are dense. @fig:rotn-opening at the start of the chapter shows the staircase for $K = 1$.

## Arnold tongues

In the plane of the two parameters, the steps fit together into regions that grow from the points of the line $K = 0$.

::: definition def:rotn-tongue (Arnold tongue)
For a rational $p/q$, the **Arnold tongue** of $p/q$ is the set
$$ T_{p/q} = \{ (\omega, K) : 0 \le K \le 1, \ \rho(F_{\omega, K}) = p/q \} . $$
:::

By @thm:rotn-staircase, each horizontal line $K = K_0$ meets $T_{p/q}$ in a closed interval, which is a point for $K = 0$. The tongue of $0$ is easy to find: $F_{\omega, K}(x) - x = \omega + (K/2\pi) \sin 2\pi x$, and @eq:rotn-locked with $q = 1$ says that $|\omega| \le K/2\pi$. So the tongue of $0$ has the width $K/\pi$ at the height $K$. The tongue of $p/q$ is much thinner for small $K$: its width is of the order of $K^q$. @fig:rotn-tongues shows the tongues with $q \le 5$, computed by the following algorithm.

::: algorithm alg:rotn-tongue (The edges of a tongue by bisection)
1. input: a fraction $p/q$, a number $0 \le K \le 1$, a tolerance $\tau > 0$
2. for $\omega$ given, let $M(\omega)$ and $m(\omega)$ be the largest and the least value of $F_{\omega, K}^q(x) - x - p$ over $x \in [0, 1)$, found on a grid of points refined by golden section search
3. $a \leftarrow p/q - K/2\pi$, $b \leftarrow p/q + K/2\pi$; while $b - a > \tau$: $c \leftarrow (a + b)/2$; if $M(c) \ge 0$ then $b \leftarrow c$, else $a \leftarrow c$
4. $\omega^- \leftarrow (a + b)/2$
5. repeat step 3 with $m$ in place of $M$, and let $\omega^+$ be the result
6. return $[\omega^-, \omega^+]$
:::

The ends lie in the starting interval of step 3: since $|F_{\omega, K}(x) - x - \omega| \le K/2\pi$, the displacement of $F^q$ lies within $qK/2\pi$ of $q\omega$. The function `Tongue` of the package `rotation` follows the algorithm.

```go file=examples/N10/rotation/rotation.go region=tongue
c := k / (2 * math.Pi)
r := float64(p) / float64(q)
bisect := func(useMax bool) float64 {
    // |F(x) - x - omega| <= c, so the end lies in [r - c, r + c].
    a, b := r-c-tol, r+c+tol
    for b-a > tol {
        w := (a + b) / 2
        hi, lo := extremes(Arnold(w, k), p, q, 64*q)
        v := lo
        if useMax {
            v = hi
        }
        if v >= 0 {
            b = w
        } else {
            a = w
        }
    }
    return (a + b) / 2
}
return bisect(true), bisect(false), nil
```

For $K = 1$ the algorithm gives the widths $1/\pi = 0.3183$ for the step at $0$, $0.0740$ at $\frac12$, $0.0306$ at $\frac13$ and $0.0102$ at $\frac25$. For $K = \frac12$ the same steps have the widths $0.1592$, $0.0195$, $0.0042$ and $0.00035$.

::: figure fig:rotn-tongues {fig=n10-rotn-tongues panels=2 width=1.0}
(a) The Arnold tongues $T_{p/q}$ with $q \le 5$ in the plane of $\omega \in [0, 1]$ and $K \in [0, 1]$, computed with @alg:rotn-tongue at $41$ heights; the tongue of $0$ is the pair of regions at the two sides. (b) The rotation number $\rho(\omega)$ for $K = \frac12$ (grey) and $K = 1$ (black) on $[0.3, 0.45]$: the steps at $\frac13$, $\frac25$ and $\frac38$ are visible at $K = 1$, and much shorter at $K = \frac12$.
:::

At $K = 1$ the steps fill almost everything. Świątek proved that the set of $\omega \in [0, 1]$ with an irrational rotation number $\rho(F_{\omega, 1})$ has length $0$ [@swiatek1988]. So the steps have the total length $1$, as for the Cantor function. For $0 < K < 1$ the set of irrational rotation numbers has positive length, and it fills almost all of $[0, 1]$ as $K \to 0$, as Arnold showed [@arnold1961]. For $K > 1$ the maps are not homeomorphisms, the tongues overlap, and an orbit no longer has a single rotation number.

::: check chk:rotn-staircase
1. For which $\omega \in [0, 1)$ does $f_{\omega, 1/2}$ have a fixed point?
2. Why is the function $\omega \mapsto \rho(\omega)$ for $K = 0$ not a devil's staircase?
3. The step of $\frac12$ at $K = 1$ is the interval $[0.4630, 0.5370]$. On which interval of $\omega$ is $\rho(F_{\omega, 1}) = \frac32$?
:::
