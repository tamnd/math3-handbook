---
title: Gaussian integrals and the sphere
---

N2 found $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$ with polar coordinates (@prop:gaussian-integral-polar), the Gaussian integral in $\mathbb{R}^n$ (@prop:gaussian-integral-rn), and the volume $\omega_n$ of the unit ball with a recursion (@thm:volume-ball). The area of the sphere came from thin shells (@rem:cov-sphere-area). Here the integrals are Lebesgue integrals, the area is the measure $\sigma$ of @def:cvar-surface-measure, and the Gaussian integral gives $\sigma(S^{n-1})$ directly.

::: proposition prop:cvar-gaussian (The Gaussian integral)
For every $n \ge 1$, $\int_{\mathbb{R}^n} e^{-|x|^2} \, dm(x) = \pi^{n/2}$.
:::

::: proof
Chapter 7 found $\int_{\mathbb{R}} e^{-t^2} \, dm(t) = \sqrt{\pi}$ with Tonelli's theorem (@ex:fub-gaussian). Since $e^{-|x|^2} = e^{-x_1^2} \cdots e^{-x_n^2}$, Tonelli's theorem gives the product of $n$ such integrals, which is $\pi^{n/2}$.
:::

::: proposition prop:cvar-sphere-area (The area of the sphere)
For every $n \ge 1$,
$$ \sigma(S^{n-1}) = n \omega_n = \frac{2 \pi^{n/2}}{\Gamma(n/2)} , \qquad \omega_n = \frac{\pi^{n/2}}{\Gamma(n/2 + 1)} . $$ {#eq:cvar-sphere-area}
:::

::: proof
The first equality is in @sec:cvar-polar. The function $e^{-|x|^2}$ is radial, so @eq:cvar-radial and @prop:cvar-gaussian give $\pi^{n/2} = n \omega_n \int_0^\infty e^{-r^2} r^{n-1} \, dr$. On each $[c, b]$ with $0 < c < b$, put $t = r^2$. By @thm:lint-improper and the monotone convergence theorem, the integral is $\frac12 \int_0^\infty t^{n/2 - 1} e^{-t} \, dt = \frac12 \Gamma(\frac{n}{2})$, with the gamma function of N1 (@def:gamma-function). So $n \omega_n = 2\pi^{n/2} / \Gamma(\frac n2)$. Last, $\Gamma(\frac n2 + 1) = \frac n2 \Gamma(\frac n2)$ by @exr:tech-gamma-recursion.
:::

So $\sigma(S^1) = 2\pi$, $\sigma(S^2) = 4\pi$ and $\sigma(S^3) = 2\pi^2$. By @eq:cov-ball-recursion, $(n + 2) \omega_{n+2} / (n \omega_n) = 2\pi / n$. So the area grows from $n$ to $n + 2$ exactly when $n \le 6$. The largest area is at $n = 7$, since $7 \omega_7 = \frac{16\pi^3}{15} \approx 33.07$ and $8 \omega_8 = \frac{\pi^4}{3} \approx 32.47$. The volume is largest at $n = 5$, as N2 found. @fig:cvar-ball-volume shows both.

::: figure fig:cvar-ball-volume {fig=n6-cvar-ball-volume width=0.9}
The volume $\omega_n$ of the unit ball (lower row) and the area $\sigma(S^{n-1}) = n \omega_n$ of the unit sphere (upper row) for $n = 1, \dots, 20$. The volume is largest at $n = 5$, about $5.26$, and the area at $n = 7$, about $33.07$. Both tend to $0$.
:::

@alg:cvar-ball-volume computes $\omega_n$ with the recursion @eq:cov-ball-recursion of N2, and checks it by sampling. Its error falls like $1 / \sqrt{N}$ for $N$ points.

::: algorithm alg:cvar-ball-volume (Volume of the unit ball and area of the sphere)
1. given $n \ge 0$
2. start with $\omega_0 = 1$ and $\omega_1 = 2$, and apply $\omega_k = 2\pi \omega_{k-2} / k$ for $k = 2, \dots, n$
3. return $\omega_n$ and the area $n \omega_n$
4. to check, take $N$ uniform points of $[-1, 1]^n$, count the $c$ points with $|x| < 1$, and compare $2^n c / N$ with $\omega_n$
:::

```go file=examples/N6/jacobian/jacobian.go region=ball
w := [2]float64{1, 2} // omega_0 and omega_1
for k := 2; k <= n; k++ {
    w[k%2] = 2 * math.Pi * w[k%2] / float64(k)
}
```

N2 found that in high dimension almost all of the volume of a ball lies near its surface. A Gaussian vector shows a similar effect. Let $X$ have the density $(2\pi)^{-n/2} e^{-|x|^2/2}$ on $\mathbb{R}^n$. By @eq:cvar-radial and @eq:cvar-sphere-area, for $0 \le a < b$,
$$ \mathbb{P}(a < |X| < b) = \int_a^b q_n(r) \, dr , \qquad q_n(r) = \frac{r^{n-1} e^{-r^2/2}}{2^{n/2 - 1} \, \Gamma(n/2)} . $$
The density $q_n$ is largest at $r = \sqrt{n - 1}$, and the mean of $|X|^2$ is $n$. So $|X|$ is almost always near $\sqrt n$, though the density of $X$ is largest at $0$. For $n = 10$, $50$ and $100$ the probability of $\big| |X| - \sqrt n \big| < 1$ is about $0.84$, and that of $\big| |X| - \sqrt n \big| < 2$ is more than $0.995$. @fig:cvar-shell shows $q_n$.

::: figure fig:cvar-shell {fig=n6-cvar-shell width=0.9}
The density $q_n$ of the length $|X|$ of a standard Gaussian vector $X$ in $\mathbb{R}^n$, for $n = 2$, $10$, $50$ and $100$. The peaks are at $r = \sqrt{n - 1}$, that is at $1$, $3$, $7$ and about $9.95$, and they have about the same height. The curves move to the right, but they do not get wider.
:::

::: check chk:cvar-gaussian
1. Find $\sigma(S^3)$ from @eq:cvar-sphere-area.
2. Find $\int_{\mathbb{R}^3} e^{-|x|^2} \, dm(x)$.
3. Where is $q_3$ largest?
:::
