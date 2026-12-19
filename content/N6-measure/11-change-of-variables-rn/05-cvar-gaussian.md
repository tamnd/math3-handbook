---
title: Gaussian integrals and balls
---

Chapter 7 found $\int_{\mathbb{R}} e^{-x^2} \, dx = \sqrt{\pi}$ with substitutions on the line (@ex:fub-gaussian). Polar coordinates give a shorter proof, and the Gaussian integral then gives the volume of every ball.

::: proposition prop:cvar-gaussian (The Gaussian integral)
For every $n \ge 1$, $\int_{\mathbb{R}^n} e^{-|x|^2} \, dm(x) = \pi^{n/2}$.
:::

::: proof
For $n = 2$, @eq:cvar-polar-plane gives $\int_0^\infty \int_0^{2\pi} e^{-r^2} \, d\theta \, r \, dr = 2\pi \cdot \frac12 = \pi$. Since $e^{-|x|^2} = e^{-x_1^2} \cdots e^{-x_n^2}$, Tonelli's theorem gives $\int_{\mathbb{R}^n} e^{-|x|^2} \, dm = I^n$ with $I = \int_{\mathbb{R}} e^{-t^2} \, dt$. The case $n = 2$ says $I^2 = \pi$, so $I = \sqrt{\pi}$ and the integral is $\pi^{n/2}$.
:::

::: proposition prop:cvar-ball-volume (Volume of the ball)
The unit ball of $\mathbb{R}^n$ has the volume $\omega_n = \frac{\pi^{n/2}}{\Gamma(n/2 + 1)}$, and $\sigma(S^{n-1}) = n \omega_n = \frac{2 \pi^{n/2}}{\Gamma(n/2)}$. With $\omega_0 = 1$, $\omega_1 = 2$ and $n \ge 2$,
$$ \omega_n = \frac{2\pi}{n} \, \omega_{n-2} . $$ {#eq:cvar-ball-recursion}
:::

::: proof
The function $e^{-|x|^2}$ is radial, so @eq:cvar-radial and @prop:cvar-gaussian give $\pi^{n/2} = n \omega_n \int_0^\infty e^{-r^2} r^{n-1} \, dr$. Put $t = r^2$. The integral is $\frac12 \int_0^\infty e^{-t} t^{n/2 - 1} \, dt = \frac12 \Gamma(\frac{n}{2})$ (@ex:mct-gamma). So $n \omega_n = 2\pi^{n/2} / \Gamma(\frac n2)$, and $\Gamma(\frac n2 + 1) = \frac n2 \Gamma(\frac n2)$ gives the formula for $\omega_n$. It gives @eq:cvar-ball-recursion too, since $\Gamma(\frac n2 + 1) = \frac n2 \Gamma(\frac{n-2}{2} + 1)$.
:::

So $\omega_2 = \pi$, $\omega_3 = \frac{4\pi}{3}$, $\omega_4 = \frac{\pi^2}{2}$, $\omega_5 = \frac{8\pi^2}{15} \approx 5.264$ and $\omega_6 = \frac{\pi^3}{6} \approx 5.168$. @fig:cvar-ball-volume shows that $\omega_n$ is largest at $n = 5$ and then tends to $0$. By @eq:cvar-ball-recursion, $\omega_n < \omega_{n-2}$ as soon as $n > 2\pi$.

::: figure fig:cvar-ball-volume {fig=n6-cvar-ball-volume width=0.9}
The volume $\omega_n$ of the unit ball (lower row) and the area $\sigma(S^{n-1}) = n \omega_n$ of the unit sphere (upper row) for $n = 1, \dots, 20$. The volume is largest at $n = 5$, about $5.26$, and the area at $n = 7$, about $33.07$. Both tend to $0$.
:::

@alg:cvar-ball-volume computes $\omega_n$ in two ways. Sampling works also for sets with no formula, but its error falls like $1 / \sqrt{N}$ for $N$ points.

::: algorithm alg:cvar-ball-volume (Volume of the unit ball)
1. given $n \ge 0$
2. start with $\omega_0 = 1$ and $\omega_1 = 2$, and apply $\omega_k = 2\pi \omega_{k-2} / k$ for $k = 2, \dots, n$
3. to check, take $N$ uniform points of $[-1, 1]^n$, count the $c$ points with $|x| < 1$, and compare $2^n c / N$ with $\omega_n$
:::

```go file=examples/N6/jacobian/jacobian.go region=ball
w := [2]float64{1, 2} // omega_0 and omega_1
for k := 2; k <= n; k++ {
    w[k%2] = 2 * math.Pi * w[k%2] / float64(k)
}
```

The ball $B(0, 1 - \varepsilon)$ has the volume $(1 - \varepsilon)^n \omega_n$ by @prop:omeas-dilation. So the shell $\{ 1 - \varepsilon < |x| < 1 \}$ holds the part $1 - (1 - \varepsilon)^n$ of the volume of the ball, which tends to $1$ as $n \to \infty$. In high dimension almost all the volume of a ball lies near its surface. @fig:cvar-shell shows this.

::: figure fig:cvar-shell {fig=n6-cvar-shell width=0.9}
The part $1 - (1 - \varepsilon)^n$ of the volume of the unit ball in the shell $1 - \varepsilon < |x| < 1$, for $n = 1, \dots, 100$ and $\varepsilon = 0.1$, $0.05$ and $0.01$. At $n = 100$ the parts are about $0.99997$, $0.994$ and $0.634$.
:::

::: check chk:cvar-gaussian
1. Find $\omega_7$ from $\omega_5 = \frac{8\pi^2}{15}$.
2. Find $\int_{\mathbb{R}^3} e^{-|x|^2} \, dm(x)$.
3. Which part of the volume of the unit ball of $\mathbb{R}^{10}$ lies in $B(0, \frac12)$?
:::
