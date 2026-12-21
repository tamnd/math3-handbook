---
title: The Gibbs phenomenon
---

The Fourier series of the square wave $w$ converges at every point (@thm:fejr-jordan), but near the jump at $0$ the partial sums overshoot $1$, as @fig:fejr-opening shows. The peak moves towards the jump and tends to a value of the sine integral
$$ \operatorname{Si}(x) = \int_0^x \frac{\sin u}{u} \, du . $$
Since $\operatorname{Si}' (x) = \frac{\sin x}{x}$, $\operatorname{Si}$ increases on $[0, \pi]$, decreases on $[\pi, 2\pi]$, and so on; its largest value on $[0, \infty)$ is $\operatorname{Si}(\pi) = 1.85194$, and $\operatorname{Si}(x) \to \frac{\pi}{2}$ as $x \to \infty$. Since $\hat w(n) = 0$ for even $n$, $S_{2m} w = S_{2m-1} w$, so we take $N = 2m - 1$.

::: theorem thm:fejr-gibbs (The Gibbs phenomenon for the square wave)
Let $m \ge 1$ and $N = 2m - 1$.

1. $S_N w(\theta) = \dfrac{2}{\pi} \displaystyle\int_0^\theta \frac{\sin 2mt}{\sin t} \, dt$ for $0 \le \theta \le \pi$.
2. On $[0, \pi]$ the largest value of $S_N w$ is taken at $\theta = \frac{\pi}{2m} = \frac{\pi}{N + 1}$ and at $\pi - \frac{\pi}{N + 1}$.
3. $S_N w \big( \frac{\pi}{N + 1} \big) \to \frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$ as $N \to \infty$.
4. For each $\delta \in (0, \frac{\pi}{2})$, $S_N w \to 1$ uniformly on $[\delta, \pi - \delta]$.
:::

::: proof
Part 1. By @eq:fejr-square-sum, $\frac{d}{d\theta} S_N w(\theta) = \frac{4}{\pi} \sum_{j=1}^{m} \cos (2j - 1) \theta$. The product formula gives $2 \sin \theta \cos (2j - 1)\theta = \sin 2j\theta - \sin (2j - 2)\theta$, and the sum over $j$ telescopes:
$$ \sum_{j=1}^{m} \cos (2j - 1) \theta = \frac{\sin 2m\theta}{2 \sin \theta} , \qquad 0 < \theta < \pi . $$ {#eq:fejr-odd-cosines}
Since $S_N w(0) = 0$, integration gives part 1.

Part 2. Each $\sin k\theta$ with odd $k$ is symmetric about $\frac{\pi}{2}$, so $S_N w(\pi - \theta) = S_N w(\theta)$, and it is enough to look at $[0, \frac{\pi}{2}]$. Let $\theta_k = \frac{k\pi}{2m}$. By part 1, $S_N w$ increases on $[\theta_k, \theta_{k+1}]$ for even $k$ and decreases for odd $k$. So its largest value on $[0, \frac{\pi}{2}]$ is taken at one of the points $\theta_k$ with $k$ odd and $k \le m$. Let $k$ be odd with $k + 2 \le m$. For $t \in [\theta_k, \theta_{k+1}]$ put $t' = t + \frac{\pi}{2m}$. Then $\sin 2mt' = -\sin 2mt \ge 0$, and $\sin t' > \sin t > 0$ because $t < t' \le \frac{\pi}{2}$. So
$$ \int_{\theta_{k+1}}^{\theta_{k+2}} \frac{\sin 2mt'}{\sin t'} \, dt' = \int_{\theta_k}^{\theta_{k+1}} \frac{-\sin 2mt}{\sin (t + \frac{\pi}{2m})} \, dt < \int_{\theta_k}^{\theta_{k+1}} \frac{-\sin 2mt}{\sin t} \, dt , $$
and by part 1 this says $S_N w(\theta_{k+2}) < S_N w(\theta_k)$. The values at $\theta_1, \theta_3, \dots$ decrease, and the largest is at $\theta_1 = \frac{\pi}{2m}$.

Part 3. Put $u = 2mt$ in part 1:
$$ S_N w \Big( \frac{\pi}{2m} \Big) = \frac{2}{\pi} \int_0^\pi \frac{\sin u}{2m \sin (u / 2m)} \, du . $$
As $m \to \infty$, $2m \sin (u/2m) \to u$ for each $u$. Since $\sin x \ge \frac{2x}{\pi}$ on $[0, \frac{\pi}{2}]$ and $\frac{u}{2m} \le \frac{\pi}{2}$, the denominator is at least $\frac{2u}{\pi}$, and the integrand is at most $\frac{\pi}{2}$. By dominated convergence the integral tends to $\int_0^\pi \frac{\sin u}{u} \, du = \operatorname{Si}(\pi)$.

Part 4. By the symmetry it is enough to take $\theta \in [\delta, \frac{\pi}{2}]$. By Section 2.3, $S_N w(\frac{\pi}{2}) \to 1$. By part 1 and an integration by parts,
$$ \int_\theta^{\pi/2} \frac{\sin 2mt}{\sin t} \, dt = \Big[ -\frac{\cos 2mt}{2m \sin t} \Big]_\theta^{\pi/2} - \int_\theta^{\pi/2} \frac{\cos 2mt \cos t}{2m \sin^2 t} \, dt . $$
The boundary terms are at most $\frac{1}{2m} + \frac{1}{2m \sin \delta}$. The last integral is at most $\frac{1}{2m} \int_\theta^{\pi/2} \frac{\cos t}{\sin^2 t} \, dt = \frac{1}{2m} \big( \frac{1}{\sin \theta} - 1 \big)$. So $|S_N w(\theta) - S_N w(\frac{\pi}{2})| \le \frac{2}{\pi} \cdot \frac{3}{2m \sin \delta}$ for every $\theta \in [\delta, \frac{\pi}{2}]$.
:::

So the partial sums converge to $1$ on each $[\delta, \pi - \delta]$, but their maxima on $(0, \pi)$ tend to $1.17898$. The jump of $w$ at $0$ is $2$, and the overshoot $0.17898$ is $8.95$ percent of it. This is the **Gibbs phenomenon**. @fig:fejr-gibbs shows the peak moving to $0$ at the same height. In the variable $u = \frac{(N + 1) \theta}{\pi}$ the curves approach $\frac{2}{\pi} \operatorname{Si}(\pi u)$, by the proof of part 3 with $\pi u$ in place of $\pi$.

::: figure fig:fejr-gibbs {fig=n8-fejr-gibbs width=0.95}
(a) $S_9 w$, $S_{99} w$ and $S_{999} w$ on $[0, 0.8]$, with the peaks $1.18233$, $1.17901$ and $1.17898$ at $\frac{\pi}{N + 1}$ (dots). (b) The same sums against $u = \frac{(N + 1) \theta}{\pi}$, with the limit curve $\frac{2}{\pi} \operatorname{Si}(\pi u)$ (dashed). The peak is at $u = 1$.
:::

Henry Wilbraham found the overshoot in 1848 [@wilbraham1848], and J. Willard Gibbs described it again in 1899 [@gibbs1899].

## Computing the peak

The program below finds the peak without part 2, by Newton's method on the derivative $\sum_{k \text{ odd}} \cos k\theta$, from $\frac{3}{N + 1}$.

::: algorithm alg:fejr-gibbs (The peak of the partial sum)
1. given an odd $N$
2. set $x = 3/(N + 1)$
3. repeat: compute $d_1 = \sum_{k \text{ odd} \le N} \cos kx$ and $d_2 = -\sum_{k \text{ odd} \le N} k \sin kx$, and replace $x$ by $x - d_1/d_2$, until the step is below $10^{-15} x$
4. return $x$ and $S_N w(x)$
:::

```go file=examples/N8/kernels/kernels.go region=gibbs
x = 3 / float64(n+1) // a first guess near pi/(N + 1)
for step := 0; step < 50; step++ {
    d1, d2 := 0.0, 0.0 // the first and second derivatives
    for k := 1; k <= n; k += 2 {
        d1 += math.Cos(float64(k) * x)
        d2 -= float64(k) * math.Sin(float64(k)*x)
    }
    dx := d1 / d2
    x -= dx
    if math.Abs(dx) < 1e-15*x {
        break
    }
}
return x, Square(n, x)
```

The tests find the peaks $1.18233$, $1.17901$ and $1.17898$ for $N = 9$, $99$ and $999$, within $10^{-12}$ of $\frac{\pi}{N + 1}$, and $\frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$ by Simpson's rule.

## Other jumps, and the Fejér means

The same percentage appears at every jump of a piecewise smooth function. A2 Section 8.7 observed it for the sawtooth $\frac{\pi - x}{2}$ of @ex:cip-sawtooth, and @exr:fejr-gibbs-sawtooth proves that its overshoot is $(\operatorname{Si}(\pi) - \frac{\pi}{2})/\pi = 0.0895$ of the jump $\pi$. For a piecewise smooth $f$ with the jumps $J_i$ at $x_i$, subtract $\frac{J_i}{\pi}$ times the sawtooth moved to $x_i$. What is left is a continuous piecewise smooth $g$, with $\hat g(n) = \widehat{g'}(n)/(in)$ for $n \ne 0$. By the Cauchy-Schwarz and Bessel inequalities $\sum_n |\hat g(n)| < \infty$, so $S_N g \to g$ uniformly, by Fejér's theorem. Each sawtooth converges uniformly away from its own jump, so near $x_i$ the partial sums of $f$ overshoot by $0.0895 \, |J_i|$ in the limit.

The Fejér means behave differently. If $m \le f \le M$, then $m \le \sigma_N f \le M$, because $\sigma_N f(\theta)$ is an average of $f(\theta - t)$ with the weight $F_N \ge 0$ of mean $1$. For the square wave $-1 < \sigma_N w < 1$, since $F_N$ vanishes only at finitely many points. The Fejér means never overshoot. @fig:fejr-fejer-means compares them with the partial sums.

::: figure fig:fejr-fejer-means {fig=n8-fejr-fejer-means width=0.95}
(a) The Fejér means $\sigma_9 w$ and $\sigma_{99} w$ of the square wave on $[-\pi, \pi]$. They stay strictly between $-1$ and $1$. (b) Near the jump: $S_{99} w$, with its peak $1.17901$, and $\sigma_{99} w$, which rises to $1$ without overshoot.
:::

::: check chk:fejr-gibbs
1. Where are the local maxima of $S_3 w = \frac{4}{\pi} (\sin \theta + \frac13 \sin 3\theta)$ in $(0, \pi)$? Compare with part 2 of @thm:fejr-gibbs.
2. Why can the overshoot not be removed by adding a constant to $w$?
3. For a function $f$ with $0 \le f \le 1$, what can be said about $\sigma_N f$ and about $S_N f$?
:::
