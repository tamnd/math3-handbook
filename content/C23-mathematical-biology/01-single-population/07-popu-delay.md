---
title: Delay
---

An animal that eats today breeds later, and its young grow up later still. So the brake on growth acts with a delay: the crowding that the adults feel now reflects the size of the population some time ago. What does a delay do to the steady approach to $K$ of @thm:popu-carrying-capacity?

## The equation and its history

::: definition def:popu-hutchinson (Hutchinson's delay equation) {lean="none: a definition of a model, with no statement to check"}
Let $r, K, \tau > 0$. **Hutchinson's delay equation** is
$$ x'(t) = r x(t) \Big( 1 - \frac{x(t - \tau)}{K} \Big) , \qquad t \ge 0 , $$ {#eq:popu-hutchinson}
with a history $x(t) = \phi(t)$ for $-\tau \le t \le 0$, where $\phi$ is continuous, $\phi \ge 0$ and $\phi(0) > 0$. A solution is a continuous function on $[-\tau, \infty)$ that equals $\phi$ on $[-\tau, 0]$ and is differentiable with @eq:popu-hutchinson on $[0, \infty)$, with a right derivative at $0$.
:::

The equation carries the name of Hutchinson [@hutchinson1948]. Its state at time $t$ is not the number $x(t)$, but the whole piece of history $x$ on $[t - \tau, t]$.

::: proposition prop:popu-delay-bound (Existence and an upper bound) {lean="none: Mathlib has no theory of delay equations"}
The equation @eq:popu-hutchinson has exactly one solution, it is positive on $[0, \infty)$, and
$$ \limsup_{t \to \infty} x(t) \le K e^{r\tau} . $$
If $x(t^*) = K$ for some $t^* \ge 0$, then $x(t) \le K e^{r\tau}$ for all $t \ge t^*$.
:::

::: proof
On $[0, \tau]$ the delayed value $x(t - \tau) = \phi(t - \tau)$ is known, so the equation is linear in $x$. Its only solution is
$$ x(t) = \phi(0) \exp \Big( \int_0^t r \Big( 1 - \frac{\phi(s - \tau)}{K} \Big) ds \Big) > 0 . $$
The same step on $[\tau, 2\tau]$, then on $[2\tau, 3\tau]$, and so on, gives one positive solution on $[0, \infty)$. This is the method of steps.

Put $u(t) = \ln(x(t)/K)$ for $t \ge 0$. Then $u' = r(1 - x(t - \tau)/K) \le r$, since $x \ge 0$ on $[-\tau, \infty)$. First let $u(t^*) = 0$ and $t > t^*$, and let $t_1$ be the last zero of $u$ in $[t^*, t]$. If $u(t) > 0$ and $t - t_1 \le \tau$, then $u(t) \le r(t - t_1) \le r\tau$. If $u(t) > 0$ and $t - t_1 > \tau$, then $u > 0$ on $(t_1, t]$, so $u' < 0$ on $(t_1 + \tau, t]$, and $u(t) \le u(t_1 + \tau) \le r\tau$. In all cases $u(t) \le r\tau$, which is the last claim.

If $u$ has no zero in $[0, \infty)$, it has one sign. If $u < 0$, then $x < K$. If $u > 0$, then $u' < 0$ for $t \ge \tau$, so $u$ decreases to a limit $L \ge 0$. If $L > 0$, then $u' \to -r(e^L - 1) < 0$, and $u \to -\infty$, which is false. So $u \to 0$, and the bound holds in every case.
:::

The proof shows the mechanism of overshoot. While $x < K$ the population grows, and it keeps growing for one delay after it passes $K$, because the brake sees the old, smaller size. The growth $u' \le r$ during that time gives the factor $e^{r\tau}$.

::: example ex:popu-delay-steps (One step by hand)
Take $\phi \equiv K/2$. On $[0, \tau]$ the equation is $x' = rx/2$, so $x(t) = (K/2) e^{rt/2}$. At $t = \tau$ the population is $(K/2) e^{r\tau/2}$. For $r\tau = 1$ this is $0.8244 K$, and for $r\tau = 2$ it is $1.359 K$, already above the capacity.
:::

::: pitfall pit:popu-delay-history (The present size does not fix the future)
Take $K = \tau = r = 1$. The history $\phi \equiv 1$ gives the constant solution $1$. The history $\phi(t) = 1 + t/2$ on $[-1, 0]$ also has $\phi(0) = 1$, but on $[0, 1]$ it gives $x' = x(1 - (1 + (t - 1)/2)) = x(1 - t)/2 > 0$, so $x$ rises above $1$. Two solutions with the same value at $t = 0$ have different futures. For a delay equation the initial value is the function $\phi$, not the number $x(0)$.
:::

## Linear stability

Put $s = t/\tau$ and $u(s) = \ln(x(\tau s)/K)$, and write $\alpha = r\tau$. Then
$$ u'(s) = -\alpha \big( e^{u(s - 1)} - 1 \big) . $$ {#eq:popu-delay-scaled}
Only the product $\alpha = r\tau$ matters. Near $u = 0$ the equation is close to $v'(s) = -\alpha v(s - 1)$, which has the solutions $e^{\lambda s}$ for the roots $\lambda \in \mathbb{C}$ of
$$ \lambda + a e^{-\lambda} = 0 , \qquad a = \alpha . $$ {#eq:popu-characteristic}

::: theorem thm:popu-delay-roots (Roots in the left half plane) {lean="none: Mathlib has the complex exponential, but this statement about the roots of a transcendental equation is not formalized"}
Let $a > 0$. Every root of @eq:popu-characteristic has negative real part if and only if $a < \pi/2$. Every real root is negative.
:::

::: proof
A real root has $\lambda = -a e^{-\lambda} < 0$.

Let $0 < a < \pi/2$, and suppose a root $\lambda = x + iy$ has $x \ge 0$. Then $\lvert \lambda \rvert = a \lvert e^{-\lambda} \rvert = a e^{-x} \le a < \pi/2$, so $\lvert y \rvert < \pi/2$ and $\cos y > 0$. The real part of @eq:popu-characteristic is $x + a e^{-x} \cos y = 0$, which gives $x < 0$. This is false.

Let $a \ge \pi/2$. For $a = \pi/2$ the number $\lambda = i\pi/2$ is a root, since $i\pi/2 + (\pi/2) e^{-i\pi/2} = i\pi/2 - i\pi/2 = 0$. For $a > \pi/2$, consider
$$ G(y) = \frac{y}{\sin y} \, e^{-y \cot y} , \qquad \frac{\pi}{2} \le y < \pi . $$
It is continuous, $G(\pi/2) = \pi/2$, and $G(y) \to \infty$ as $y \to \pi$, since $\sin y \to 0^+$ and $-y \cot y \to \infty$. So $G(y) = a$ for some $y \in (\pi/2, \pi)$. Put $x = -y \cot y > 0$ and $\lambda = x + iy$. Then $a e^{-\lambda} = (y/\sin y) e^{x} e^{-x} e^{-iy} = y \cot y - iy$, so $\lambda + a e^{-\lambda} = 0$, and $\lambda$ has positive real part.
:::

At $a = \pi/2$ the roots $\pm i\pi/2$ cross the imaginary axis. The linear solutions then oscillate with period $4$ in $s$, that is, with period $4\tau$ in $t$. As $a$ grows past $\pi/2$, the equilibrium loses its stability by a Hopf bifurcation, and a periodic solution appears [@vandenbergjaquette2018].

The root theorem is about the linear equation. It says nothing about solutions that start far from $K$. To prove that they also tend to $K$, we need the nonlinear equation itself.

## Global stability up to r tau = 1

::: theorem thm:popu-delay-global (Global attraction for small delays) {lean="none: Mathlib has no theory of delay equations"}
If $0 < r\tau \le 1$, every solution of @eq:popu-hutchinson tends to $K$.
:::

The plan of the proof has four steps.

1. In the form @eq:popu-delay-scaled, a solution with one sign in the end is monotone and tends to $0$.
2. Otherwise, $u$ changes sign arbitrarily late, and the size of a late excursion above $0$ is bounded by the depth of the excursions below $0$, and conversely.
3. The two bounds together give $M \le \varphi(M)$ for the upper limit $M$, with a function $\varphi$ below the diagonal when $\alpha \le 1$.
4. Hence $M = 0$, and then the lower limit is $0$ too.

::: proof
We work with @eq:popu-delay-scaled for $s \ge 1$, where $\alpha = r\tau \le 1$ and all values are finite. Put $M = \limsup u$ and $m = \liminf u$.

Step 1. Suppose $u > 0$ for all $s \ge S$. Then $u' < 0$ for $s \ge S + 1$, so $u$ decreases to a limit $L \ge 0$. If $L > 0$, then $u' \to -\alpha(e^L - 1) < 0$, and $u \to -\infty$, which is false. So $u \to 0$. If $u < 0$ for all $s \ge S$, then $u$ increases for $s \ge S + 1$ to a limit $L \le 0$, and $L < 0$ would give $u' \to \alpha(1 - e^L) > 0$ and $u \to \infty$. So again $u \to 0$. The same holds if $u = 0$ from some time on.

Step 2. Otherwise $u$ has zeros $z_1 < z_2 < \cdots \to \infty$, and $m \le 0 \le M$. By @prop:popu-delay-bound, $u \le \alpha$ after $z_1$, so $M \le \alpha$. We show $m > -\infty$. Take a zero $z_j \ge z_1 + 1$, let $s > z_j$ with $u(s) < 0$, and let $s_1 \ge z_j$ be the last zero of $u$ before $s$. If $s - s_1 \le 1$, then
$$ u(s) = -\alpha \int_{s_1}^{s} \big( e^{u(\sigma - 1)} - 1 \big) d\sigma \ge -\alpha \big( e^{\alpha} - 1 \big) , $$
since $\sigma - 1 \ge z_1$ and $u \le \alpha$ after $z_1$. If $s - s_1 > 1$, then $u(\sigma - 1) < 0$ for $\sigma \in (s_1 + 1, s]$, so $u$ increases there, and $u(s) \ge u(s_1 + 1)$, which has the same bound. So $m \ge -\alpha(e^\alpha - 1)$.

Now let $\varepsilon > 0$, and take $S$ so large that $m - \varepsilon \le u(s) \le M + \varepsilon$ for $s \ge S$. Repeat the argument for a time $s$ after the first zero beyond $S + 1$. If $u(s) > 0$, the integral over $(s_1, \min(s, s_1 + 1))$ gives
$$ u(s) \le \alpha \big( 1 - e^{m - \varepsilon} \big) . $$
If $u(s) < 0$, it gives $u(s) \ge -\alpha \big( e^{M + \varepsilon} - 1 \big)$. Let $s \to \infty$ and then $\varepsilon \to 0$:
$$ M \le \alpha \big( 1 - e^{m} \big) , \qquad m \ge -\alpha \big( e^{M} - 1 \big) . $$ {#eq:popu-excursions}

Step 3. Put the second bound into the first. Since $1 - e^m$ falls as $m$ grows, and $\alpha \le 1$,
$$ M \le \alpha \big( 1 - e^{-\alpha (e^M - 1)} \big) \le 1 - \exp \big( -(e^M - 1) \big) . $$
Suppose $M > 0$. If $M \ge 1$, the right side is less than $1 \le M$. If $0 < M < 1$, compare the series
$$ e^M - 1 = \sum_{k \ge 1} \frac{M^k}{k!} < \sum_{k \ge 1} \frac{M^k}{k} = -\ln(1 - M) , $$
which holds term by term since $k! \ge k$, with strict inequality for $k \ge 3$. So $\exp(-(e^M - 1)) > 1 - M$, and the right side is less than $M$. In both cases $M < M$, which is false.

Step 4. So $M = 0$, and @eq:popu-excursions gives $m \ge 0$. Hence $u(s) \to 0$, and $x(t) = K e^{u(t/\tau)} \to K$.
:::

The argument uses $\alpha \le 1$ only in Step 3, and Step 2 holds for every $\alpha$. Wright proved global attraction for $\alpha \le 3/2$, and he conjectured it up to $\pi/2$ [@vandenbergjaquette2018]. The substitution $y = e^u - 1$, that is, $x = K(1 + y)$, turns @eq:popu-delay-scaled into Wright's equation $y'(s) = -\alpha y(s - 1)(1 + y(s))$.

::: theorem thm:popu-wright (Wright's conjecture, proved by van den Berg and Jaquette) {lean="none: a computer-assisted proof, stated here without proof"}
If $0 < r\tau \le \pi/2$, every solution of @eq:popu-hutchinson with $\phi > 0$ on $[-\tau, 0]$ tends to $K$ [@vandenbergjaquette2018, Theorem 1.5].
:::

The theorem also covers a history $\phi \ge 0$ with $\phi(0) > 0$. By @prop:popu-delay-bound the solution is positive for $t \ge 0$, so we can start the clock at $t = \tau$, with the positive history on $[0, \tau]$.

The proof joins Wright's argument for $\alpha \le 3/2$, a computer-assisted proof by Bánhelyi, Csendes, Krisztin and Neumaier for $\alpha \in [1.5, \pi/2 - 1.9633 \cdot 10^{-4}]$ [@banhelyi2014], and a careful analysis of the neighbourhood of the Hopf bifurcation at $\pi/2$. For $\alpha > \pi/2$, Wright's equation has periodic solutions that oscillate slowly, as Jones proved in 1962, so $K$ no longer attracts every solution [@vandenbergjaquette2018].

::: example ex:popu-delay (Four delays)
Take $K = \tau = 1$ and $\phi \equiv 0.5$, and solve @eq:popu-hutchinson numerically for $\alpha = r = 0.3$, $1$, $1.4$ and $2$ (@fig:popu-delay). The rightmost roots of @eq:popu-characteristic and the values at $t = 10$ are these.

| $\alpha$ | rightmost root | $x(10)$ |
| --- | --- | --- |
| $0.3$ | $-0.4894$ | $0.9851$ |
| $1$ | $-0.3181 \pm 1.3372 i$ | $0.9830$ |
| $1.4$ | $-0.0817 \pm 1.5170 i$ | $1.1898$ |
| $2$ | $0.1728 \pm 1.6737 i$ | $2.8247$ |

For $\alpha = 0.3$ the root is real, and $x$ rises to $1$ without crossing it. For $\alpha = 1$, the border value of @thm:popu-delay-global, the solution overshoots to the maximum $1.2166$ at $t = 2.44$, about 22 percent above the capacity, and settles; from $\phi \equiv 0.01$ it agrees with $1$ to within $10^{-6}$ at $t = 100$. For $\alpha = 1.4$ the swings shrink slowly. For $\alpha = 2$ the solution swings between about $0.07$ and $2.90$, below the bound $e^2 = 7.39$ of @prop:popu-delay-bound. The function `Delay` of the examples uses the Runge-Kutta method of order four, with interpolated delayed values.

```go file=examples/C23/growth/delay.go region=delay
// Delay integrates x'(t) = F(x(t), x(t - tau)) for t in [0, steps*h] with
// the start x = phi on [-tau, 0], by RK4 with the step h = tau/m. A delayed
// value at a half step comes from the cubic Hermite interpolation of the
// two nearest grid values and their slopes.
func Delay(F func(x, xd float64) float64, phi func(t float64) float64, tau float64, m, steps int) []float64 {
    h := tau / float64(m)
    x := make([]float64, steps+1)
    d := make([]float64, steps+1)
    x[0] = phi(0)
    at := func(i int) float64 { // x(ih)
        if i < 0 {
            return phi(float64(i) * h)
        }
        return x[i]
    }
    mid := func(i int) float64 { // x(ih + h/2)
        if i < 0 {
            return phi((float64(i) + 0.5) * h)
        }
        return (x[i]+x[i+1])/2 + h*(d[i]-d[i+1])/8
    }
    for i := range steps {
        j := i - m
        d[i] = F(x[i], at(j))
        xm := mid(j)
        k2 := F(x[i]+h/2*d[i], xm)
        k3 := F(x[i]+h/2*k2, xm)
        k4 := F(x[i]+h*k3, at(j+1))
        x[i+1] = x[i] + h/6*(d[i]+2*k2+2*k3+k4)
    }
    return x
}
```
:::

::: figure fig:popu-delay {fig=c23-popu-delay panels=2 width=1.0}
Solutions of Hutchinson's equation with $K = \tau = 1$ and $\phi \equiv 0.5$. (a) $\alpha = 0.3$ rises to $1$ without crossing it, and $\alpha = 1$ overshoots to $1.22$ and settles. (b) $\alpha = 1.4$ swings around $1$ with slowly shrinking swings, and $\alpha = 2$ swings between about $0.07$ and $2.9$ without settling.
:::

::: check chk:popu-delay
1. A population has $r = 0.5$ per day and a delay of $\tau = 3$ days. Is it covered by @thm:popu-delay-global, and by @thm:popu-wright?
2. Check that $\lambda = -1$ is a root of @eq:popu-characteristic for $a = 1/e$, and that it is a double root.
3. Give the bound of @prop:popu-delay-bound for $K = 100$, $r = 0.2$ and $\tau = 5$.
:::
