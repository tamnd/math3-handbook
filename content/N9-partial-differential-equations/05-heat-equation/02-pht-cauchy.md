---
title: The Cauchy problem
---

## Many drops

Now the start is not a drop but a given function $g$ on $\mathbb{R}^n$. Think of $g$ as many drops, with the amount $g(y) \, dy$ at the point $y$. Each drop spreads like $K_t(x - y)$, and the equation is linear, so we add:
$$ u(x, t) = \int_{\mathbb{R}^n} K_t(x - y) g(y) \, dy = (K_t * g)(x) , \qquad t > 0 . $$ {#eq:pht-solution}
The Cauchy problem asks for a solution of
$$ u_t = \Delta u \ \text{ for } t > 0 , \qquad u(x, 0) = g(x) . $$ {#eq:pht-cauchy}
The integral makes sense for bounded $g$. It also makes sense for data that grow, if the kernel falls faster than the data grow. Let $A, a \ge 0$, and suppose that
$$ |g(x)| \le A e^{a|x|^2} \qquad (x \in \mathbb{R}^n) . $$ {#eq:pht-growth}
The kernel contains $e^{-|y|^2/(4t)}$, so we need $\frac{1}{4t} > a$. Let $T_a = \frac{1}{4a}$ for $a > 0$ and $T_a = \infty$ for $a = 0$.

::: lemma lem:pht-gaussian-data (Gaussian data)
Let $c \in \mathbb{R}$ and $t > 0$ with $4ct < 1$. Then
$$ \int_{\mathbb{R}^n} K_t(x - y) \, e^{c|y|^2} \, dy = (1 - 4ct)^{-n/2} \exp\Big( \frac{c|x|^2}{1 - 4ct} \Big) . $$ {#eq:pht-gaussian-data}
:::

::: proof
Let $q = 1 - 4ct > 0$. We complete the square:
$$ -\frac{|x - y|^2}{4t} + c|y|^2 = -\frac{q}{4t} \Big| y - \frac xq \Big|^2 + \frac{|x|^2}{4t} \Big( \frac1q - 1 \Big) = -\frac{q}{4t} \Big| y - \frac xq \Big|^2 + \frac{c|x|^2}{q} . $$
The integral of $(4\pi t)^{-n/2} e^{-q|y - x/q|^2/(4t)}$ over $y$ is $q^{-n/2}$, since $K_{t/q}$ has the integral $1$.
:::

::: theorem thm:pht-cauchy (Solution of the Cauchy problem)
Let $g$ be a measurable function on $\mathbb{R}^n$ with $|g(x)| \le A e^{a|x|^2}$ for all $x$, and let $u$ be given by @eq:pht-solution for $0 < t < T_a$. For a bounded $g$ this is the case $a = 0$, with $T_a = \infty$.

1. $u$ has continuous partial derivatives of all orders on $\mathbb{R}^n \times (0, T_a)$. Each of them is the integral of the same derivative of $K_t(x - y)$ against $g(y) \, dy$, and $u_t = \Delta u$.
2. If $g$ is continuous at $x_0$, then $u(x, t) \to g(x_0)$ as $(x, t) \to (x_0, 0)$ with $t > 0$.
3. If $g$ is continuous on $\mathbb{R}^n$, then $u(\cdot, t) \to g$ uniformly on each bounded set as $t \to 0$. With $u(x, 0) = g(x)$, $u$ is continuous on $\mathbb{R}^n \times [0, T_a)$.
4. If $m \le g \le M$ with constants $m, M$, then $m \le u \le M$. In general
$$ |u(x, t)| \le A (1 - 4at)^{-n/2} \exp\Big( \frac{a|x|^2}{1 - 4at} \Big) . $$ {#eq:pht-solution-growth}
:::

::: proof
The plan. Step 1 bounds the derivatives of the kernel by one integrable function of $y$, for all $(x, t)$ in a compact set. Then dominated convergence gives part 1. Step 2 proves the limits at $t = 0$ for bounded $g$: most of the mass of the kernel is near $x$, and the rest is small. Step 3 changes Step 2 for data that grow. Step 4 proves part 4.

Step 1. The derivatives of $K_t(z)$ are $\partial_{z_i} K_t = -\frac{z_i}{2t} K_t$ and $\partial_t K_t = \big( \frac{|z|^2}{4t^2} - \frac{n}{2t} \big) K_t$. By induction, each partial derivative of $K_t(z)$ in $z$ and $t$ is $p(z, \frac1t) K_t(z)$ with a polynomial $p$.

First let $g$ be bounded, $|g| \le A$. Let $|x| \le R$ and $0 < \tau_0 \le t \le \tau_1$. From $|y| \le |x - y| + R$ we get $|y|^2 \le 2|x - y|^2 + 2R^2$, so
$$ K_t(x - y) \le \frac{1}{(4\pi\tau_0)^{n/2}} \, e^{-|x - y|^2/(4\tau_1)} \le \frac{e^{R^2/(4\tau_1)}}{(4\pi\tau_0)^{n/2}} \, e^{-|y|^2/(8\tau_1)} . $$ {#eq:pht-envelope}
The polynomial satisfies $|p(x - y, \frac1t)| \le C(1 + |y|)^m$ for these $(x, t)$, with numbers $C$ and $m$. So the integrand of the differentiated integral is at most a constant times
$$ (1 + |y|)^m \, e^{-|y|^2/(8\tau_1)} , $$
which is integrable and does not depend on $(x, t)$. By @thm:mct-parameter-derivative, applied in one variable at a time, the partial derivatives of $u$ of each order exist and may be taken under the integral. By @thm:mct-parameter-continuity they are continuous. Since $R$, $\tau_0$ and $\tau_1$ were arbitrary, this holds on $\mathbb{R}^n \times (0, \infty)$. The kernel $K_t(x - y)$ solves the equation in $(x, t)$ for each $y$, so $u$ does.

Now let $a > 0$ and $\tau_1 < T_a$. Then $4a\tau_1 < 1$, and we choose $\eta > 0$ with $4a\tau_1(1 + \eta) < 1$. For $|x| \le R$ we have $|y|^2 \le (1 + \eta)|x - y|^2 + (1 + \frac1\eta)R^2$. In place of $e^{-|y|^2/(8\tau_1)}$ we now get, with the factor $e^{a|y|^2}$ of the data, a constant times
$$ (1 + |y|)^m e^{-\gamma|y|^2} , \qquad \gamma = \frac{1}{4\tau_1(1 + \eta)} - a > 0 . $$
This is again integrable, and the rest of the argument is the same. So part 1 is proved.

Step 2. Let $|g| \le A$, let $g$ be continuous at $x_0$, and let $\varepsilon > 0$. Choose $\delta > 0$ with $|g(y) - g(x_0)| \le \varepsilon$ for $|y - x_0| \le 2\delta$. Let $|x - x_0| \le \delta$. Since $K_t$ has the integral $1$,
$$ |u(x, t) - g(x_0)| \le \int_{\mathbb{R}^n} K_t(z) \, |g(x - z) - g(x_0)| \, dz \le \varepsilon + 2A \int_{|z| > \delta} K_t(z) \, dz . $$ {#eq:pht-near-far}
By part 3 of @prop:pht-kernel the last term tends to $0$ as $t \to 0$. This proves part 2.

Let $g$ be continuous everywhere, and let $R > 0$. Then $g$ is uniformly continuous on the closed ball of radius $R + 1$. So there is one $\delta \le 1$ with $|g(x - z) - g(x)| \le \varepsilon$ for all $|x| \le R$ and $|z| \le \delta$. As before, $|u(x, t) - g(x)| \le \varepsilon + 2A \int_{|z| > \delta} K_t \, dz$ for all $|x| \le R$, with a right side that does not depend on $x$. So the limit is uniform for $|x| \le R$. The continuity of $u$ at the points $(x_0, 0)$ follows from part 2 and the continuity of $g$, and part 1 gives it for $t > 0$.

Step 3. Let $a > 0$. Only the integral over $|z| > \delta$ needs a new bound. For $|x| \le R$, with $R \ge |x_0| + \delta$, we have $|x - z|^2 \le 2R^2 + 2|z|^2$. So
$$ |g(x - z) - g(x_0)| \le 2A e^{2aR^2 + 2a|z|^2} , $$
and the same bound holds with $g(x)$ in place of $g(x_0)$. Let $t \le \frac{1}{16a}$. Then $2a|z|^2 \le \frac{|z|^2}{8t}$, and $K_t(z) e^{2a|z|^2} \le (4\pi t)^{-n/2} e^{-|z|^2/(8t)} = 2^{n/2} K_{2t}(z)$. The integral over $|z| > \delta$ is at most
$$ 2A e^{2aR^2} \, 2^{n/2} \int_{|z| > \delta} K_{2t}(z) \, dz , $$
and this tends to $0$ as $t \to 0$, uniformly for $|x| \le R$. The rest is as in Step 2.

Step 4. If $m \le g \le M$, then $u - m = K_t * (g - m) \ge 0$ and $M - u \ge 0$, since the kernel is positive with the integral $1$. The bound @eq:pht-solution-growth is @lem:pht-gaussian-data with $c = a$.
:::

The theorem says that $u$ is a solution. It does not say that $u$ is the only one. This question waits until @sec:pht-growth.

## Examples

::: example ex:pht-gaussian (Three solutions)
Let $n = 1$. For $g(x) = e^{-x^2}$, @lem:pht-gaussian-data with $c = -1$ gives
$$ u(x, t) = \frac{1}{\sqrt{1 + 4t}} \, e^{-x^2/(1 + 4t)} . $$ {#eq:pht-gaussian-solution}
At the time $t = 2$ the height has fallen to $\frac13$.

For $g(x) = \cos x$ the integral is the Fourier transform of $K_t$ at the frequency $\xi = \frac{1}{2\pi}$, shifted by $x$. The transform is $e^{-4\pi^2 t \xi^2} = e^{-t}$, so $u(x, t) = e^{-t} \cos x$. In the same way $\cos \omega x$ becomes $e^{-\omega^2 t} \cos \omega x$: short waves disappear first.

For $g(x) = x^2$ we have $u(x, t) = \int K_t(z) (x - z)^2 \, dz = x^2 + 2t$, by the symmetry of the kernel and part 2 of @prop:pht-kernel. A parabola keeps its shape and rises.
:::

::: pitfall pit:pht-blow-up (Smooth data, and a solution that ends)
For $g(x) = e^{ax^2}$ with $a > 0$, @lem:pht-gaussian-data gives $u(0, t) = (1 - 4at)^{-1/2}$. This tends to $\infty$ as $t \to T_a = \frac{1}{4a}$. So the bound on $t$ in @thm:pht-cauchy is needed. The heat from far away arrives at $0$ all at once.
:::

The next start is not continuous. Its solution uses the error function
$$ \operatorname{erf}(z) = \frac{2}{\sqrt\pi} \int_0^z e^{-s^2} \, ds . $$ {#eq:pht-erf}
It is odd and increasing, and $\operatorname{erf}(z) \to 1$ as $z \to \infty$. In other words, $\int_{-r}^r K_t(x) \, dx = \operatorname{erf}\big( r/\sqrt{4t} \big)$ for $n = 1$.

::: example ex:pht-layer (A hot layer)
A layer $|x| < 1$ in a large body has the temperature $1$ at the start, and the rest has the temperature $0$. The temperature depends only on $x$, so $n = 1$ and $g = \mathbf{1}_{(-1, 1)}$. Then
$$ u(x, t) = \int_{-1}^1 K_t(x - y) \, dy = \frac12 \Big( \operatorname{erf}\Big( \frac{x + 1}{\sqrt{4t}} \Big) - \operatorname{erf}\Big( \frac{x - 1}{\sqrt{4t}} \Big) \Big) . $$ {#eq:pht-layer}
At the center $u(0, t) = \operatorname{erf}\big( \frac{1}{2\sqrt t} \big)$. This is $0.9747$ at $t = 0.1$, $0.5205$ at $t = 1$ and $0.1769$ at $t = 10$. For large $t$ it is close to $\frac{1}{\sqrt{\pi t}}$, which is $2K_t(0)$: from far away the layer looks like a drop with the amount $2$. @fig:pht-layer draws the three curves.

By @thm:pht-cauchy, $u(x, t) \to g(x)$ as $t \to 0$ at each point except $x = \pm 1$. At the jumps $u(1, t) = \frac12 \operatorname{erf}\big( \frac{1}{\sqrt t} \big) \to \frac12$.
:::

::: figure fig:pht-layer {fig=n9-pht-layer width=0.8}
The hot layer @eq:pht-layer at $t = 0.1$, $1$ and $10$, with the start (thin). The marks are the values $0.9747$, $0.5205$ and $0.1769$ at the center.
:::

## Infinite speed

::: definition def:pht-infinite-speed (Infinite speed of propagation)
Take an equation of evolution and a start that is $0$ outside a bounded set. If the solution can be different from $0$ at points as far away as we like, at each later time, then the equation has **infinite speed of propagation**.
:::

The heat equation has this property. Let $g \ge 0$ be bounded and measurable, with $\int g \, dx > 0$. Then $u(x, t) > 0$ for all $x$ and all $t > 0$, since the kernel is positive everywhere. A change of $g$ near $0$ changes $u$ at once in the whole space. For the transport equation this is impossible, and Chapter 6 proves a finite speed for the wave equation.

No thermometer can see this effect. In the hot layer, $u(10, 1) = 9.8 \cdot 10^{-11}$. By @eq:pht-near-far the influence of points at a distance $r \gg \sqrt t$ is about $e^{-r^2/(4t)}$. The equation is a model, and the model has no particles and no largest speed.

## Decay

::: proposition prop:pht-decay (Decay for integrable data)
Let $g$ be bounded and integrable on $\mathbb{R}^n$, let $m = \int g \, dx$, and let $u = K_t * g$. For all $t > 0$:

1. $|u(x, t)| \le (4\pi t)^{-n/2} \int |g| \, dy$ for all $x$;
2. $\int u(x, t) \, dx = m$;
3. $t^{n/2} \sup_x |u(x, t) - m K_t(x)| \to 0$ as $t \to \infty$.
:::

@exr:pht-decay asks for the proof. By part 3 all starts with the same total amount look alike after a long time, and only the number $m$ is remembered. For the layer, $m = 2$.

## The program

The integral @eq:pht-solution is easy to compute if $g$ is $0$ outside an interval.

::: algorithm alg:pht-convolve (The heat kernel by the trapezoid rule)
Input: a function $g$ on $[a, b]$, a point $x$, a time $t > 0$ and a number $m$ of panels. Output: an approximation of $\int_a^b K_t(x - y) g(y) \, dy$.

1. Put $h = \frac{b - a}{m}$.
2. Add the values $K_t(x - y) g(y)$ at the points $y = a + ih$ for $0 < i < m$, and half the values at $a$ and $b$.
3. Return $h$ times the sum.
:::

```go file=examples/N9/heat/heat.go region=convolve
// Convolve returns the trapezoid rule with m panels for the integral of
// K_t(x-y) g(y) over the interval [a, b], for t > 0.
func Convolve(g func(float64) float64, a, b, x, t float64, m int) float64 {
    h := (b - a) / float64(m)
    sum := (Kernel(x-a, t)*g(a) + Kernel(x-b, t)*g(b)) / 2
    for i := 1; i < m; i++ {
        y := a + float64(i)*h
        sum += Kernel(x-y, t) * g(y)
    }
    return h * sum
}
```

For the hot layer at $x = 0$ and $t = 0.1$ the error is $2.4 \cdot 10^{-5}$ with $m = 100$, $2.4 \cdot 10^{-7}$ with $m = 1000$ and $2.4 \cdot 10^{-9}$ with $m = 10^4$. The rule has the order $2$ in $h$. For small $t$ the kernel is a narrow peak, and $h$ must be small against $\sqrt t$.

::: check chk:pht-cauchy
1. Solve the Cauchy problem for $n = 1$ and $g(x) = 3 + \cos 2x$.
2. For which times does @thm:pht-cauchy give a solution with the data $g(x) = e^{x^2/8}$ on $\mathbb{R}$?
3. In Step 1 of the proof, why do we need $t \ge \tau_0 > 0$?
4. Let $g = 1$ for $x > 0$ and $g = 0$ for $x < 0$. Find $u(x, t)$, and the limit of $u(x, t)$ as $t \to \infty$ for fixed $x$.
:::
