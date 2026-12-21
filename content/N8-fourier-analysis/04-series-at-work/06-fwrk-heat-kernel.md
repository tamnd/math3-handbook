---
title: The heat kernel on the circle
---

The solution @eq:fwrk-heat-series multiplies the coefficients of $f$ by $e^{-n^2 t}$. By part 2 of @thm:fser-convolution, multiplying coefficients is convolving functions. So $u(\cdot, t)$ should be the convolution of $f$ with the function whose coefficients are $e^{-n^2 t}$.

## The kernel

::: definition def:fwrk-heat-kernel (Heat kernel on the circle)
For $t > 0$ the **heat kernel on the circle** is
$$ H_t(\theta) = \sum_{n \in \mathbb{Z}} e^{-n^2 t} e^{in\theta} = 1 + 2 \sum_{n=1}^{\infty} e^{-n^2 t} \cos n\theta . $$ {#eq:fwrk-heat-kernel}
:::

The series converges uniformly, with the bounds $e^{-n^2 t}$, so $H_t$ is continuous, real and even. Integrating term by term gives $\hat H_t(n) = e^{-n^2 t}$. For $f \in L^1(\mathbb{T})$, the uniform convergence also lets us integrate term by term in
$$ (H_t * f)(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} H_t(\theta - \varphi) f(\varphi) \, d\varphi = \sum_{n} e^{-n^2 t} e^{in\theta} \, \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\varphi) e^{-in\varphi} \, d\varphi . $$
So $H_t * f$ is the series @eq:fwrk-heat-series. Informally, $H_t(\theta)$ is the temperature that starts as a unit of heat concentrated at $\theta = 0$. @fig:fwrk-heat-kernel draws it.

::: figure fig:fwrk-heat-kernel {fig=n8-fwrk-heat-kernel panels=1 width=0.8}
The heat kernel on the circle $H_t$ on $[-\pi, \pi]$ for $t = 0.01$, $0.1$ and $1$. The peaks $H_t(0)$ are $17.72454$, $5.60499$ and $1.77264$, and the values at $\theta = \pi$ are $0.00000$, $0.00000$ and $0.30063$. Each curve has mean $1$ over the circle.
:::

The peak $H_1(0) = \sum_n e^{-n^2} = 1.7726372$ is close to $\sqrt\pi = 1.7724539$, and $H_{0.01}(0)$ and $H_{0.1}(0)$ agree with $\sqrt{\pi/t}$ to all the digits shown. This is no accident. Chapter 7 proves, by the Poisson summation formula, that $\sum_n e^{-n^2 t} = \sqrt{\pi/t} \sum_k e^{-\pi^2 k^2/t}$. At $t = 1$ the terms $k = \pm 1$ add the relative amount $2 e^{-\pi^2} = 0.00010$.

## A good kernel

::: proposition prop:fwrk-heat-kernel-good (The heat kernel is a good kernel)
The family $(H_t)_{t > 0}$ is a family of good kernels as $t \to 0$, in the sense of @def:fejr-good-kernel. More precisely, for every $t > 0$:

1. $\frac{1}{2\pi} \int_{-\pi}^{\pi} H_t = 1$;
2. $H_t \ge 0$, so that $\frac{1}{2\pi} \int_{-\pi}^{\pi} |H_t| = 1$;
3. for $0 < \delta < \pi$, $\int_{\delta \le |\theta| \le \pi} H_t(\theta) \, d\theta \le \frac{2\pi (1 - e^{-t})}{1 - \cos\delta}$, which tends to $0$ as $t \to 0$.
:::

::: proof
Part 1 is $\hat H_t(0) = 1$.

Part 2. For $N \ge 0$ the Fejér kernel $F_N$ is a trigonometric polynomial with $F_N \ge 0$, by @prop:fejr-fejer-formula. Its coefficients are summable, since only finitely many are nonzero. By part 3 of @thm:fwrk-heat, the temperature $H_t * F_N$ that starts as $F_N$ is at least $\min F_N \ge 0$. Also $H_t * F_N = F_N * H_t$, and $F_N * H_t \to H_t$ uniformly as $N \to \infty$ by @thm:fejr-fejer, since $H_t$ is continuous. So $H_t \ge 0$, and then $|H_t| = H_t$ has mean $1$ by part 1.

Part 3. Since $1 - \cos\theta = 1 - \frac12 (e^{i\theta} + e^{-i\theta})$, the coefficients give
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} H_t(\theta) (1 - \cos\theta) \, d\theta = \hat H_t(0) - \frac12 \big( \hat H_t(1) + \hat H_t(-1) \big) = 1 - e^{-t} . $$
On $\delta \le |\theta| \le \pi$ we have $1 - \cos\theta \ge 1 - \cos\delta$, and the integrand is at least $0$ everywhere by part 2. So $(1 - \cos\delta) \frac{1}{2\pi} \int_{\delta \le |\theta| \le \pi} H_t \le 1 - e^{-t}$.
:::

The proof of part 2 gives $H_t \ge 0$ from the maximum principle. Chapter 7 writes $H_t$ as a sum of Gaussians by Poisson summation, which shows the stronger fact $H_t > 0$. The kernel is concentrated: for $\delta = \frac12$ and $t = 0.01$ the bound of part 3 is $0.51$, against the total $2\pi$.

## Every continuous initial temperature

With the kernel, @thm:fwrk-heat extends to every continuous $f$. Put $u(\cdot, t) = H_t * f$ for $t > 0$ and $u(\cdot, 0) = f$.

1. Part 1 of @thm:fwrk-heat holds, since its proof used only $|\hat f(n)| \le \lVert f \rVert_1$.
2. $u(\cdot, t) \to f$ uniformly, by part 2 of @thm:fejr-good-kernel.
3. For real $f$, $\min f \le u \le \max f$, since $H_t \ge 0$ has mean $1$.
4. The proof of part 4 of @thm:fwrk-heat used only the continuity of $f$, so $u$ is the only solution.

For a bounded integrable $f$ the temperature tends to $f(\theta)$ at each point of continuity, by part 1 of @thm:fejr-good-kernel. At a jump it tends to the average of the two one-sided limits, by part 4, since $H_t$ is even. For the square wave this explains @fig:fwrk-heat. The curves stay between $-1$ and $1$, and they pass through $0$ at the jumps.

## Weierstrass's theorem by heat

In @exr:sw-heat, N3 followed Weierstrass's own proof of his approximation theorem, which smooths a function with the kernel $e^{-x^2/s}$ on the line. The same idea on the circle proves the trigonometric form. Let $f$ be continuous on $\mathbb{T}$ and $\varepsilon > 0$. Choose $t$ with $|H_t * f - f| < \varepsilon$ everywhere. The coefficients $e^{-n^2 t} \hat f(n)$ of $H_t * f$ are summable, so by @thm:fser-absolute-convergence its partial sums converge to it uniformly. A partial sum $P$ with $|P - H_t * f| < \varepsilon$ is a trigonometric polynomial with $|P - f| < 2\varepsilon$. Here heat does the work that the Fejér kernel did in Chapter 2.

::: check chk:fwrk-heat-kernel
1. Compute $\hat H_t(n)$ and use it to show $H_s * H_t = H_{s + t}$ for $s, t > 0$.
2. Why does part 3 of @prop:fwrk-heat-kernel-good need $H_t \ge 0$?
3. Find $H_t * f$ for $f(\theta) = \cos 2\theta$.
:::
