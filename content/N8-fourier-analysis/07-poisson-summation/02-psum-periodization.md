---
title: Periodization
---

A function on the line becomes a function on the circle when the line is wrapped around it. Points that differ by a whole number of turns land on the same point, and their values are added.

This chapter uses the circle $\mathbb{R}/\mathbb{Z}$ of length $1$, with the variable $x$, since the integers are then the points that matter. Chapters 1 to 4 used the angle $\theta = 2\pi x$. A function $F$ of period $1$ is the function $\theta \mapsto F(\frac{\theta}{2\pi})$ of period $2\pi$, and $e^{in\theta}$ becomes $e^{2\pi i n x}$. By @def:fser-fourier-coefficient the $k$-th coefficient is
$$ c_k(F) = \int_0^1 F(x) e^{-2\pi i k x} \, dx , $$ {#eq:psum-coefficient}
and the mean over the circle is $\int_0^1 F$. With this change of variable, every theorem of Chapters 1 to 4 applies to functions of period $1$. The notation $\hat f$ is now only for the transform on the line.

::: definition def:psum-periodization (Periodization)
Let $f \in L^1(\mathbb{R})$. The **periodization** of $f$ is the function of period $1$
$$ f_{\mathrm{per}}(x) = \sum_{n \in \mathbb{Z}} f(x + n) , $$ {#eq:psum-periodization}
defined at every $x$ where the series converges absolutely.
:::

The box $f = \mathbf{1}_{[0, 1)}$ has $f_{\mathrm{per}} = 1$ everywhere: each $x$ has exactly one $n$ with $x + n \in [0, 1)$. The triangle $\Lambda(x) = \max(1 - |x|, 0)$ also has $\Lambda_{\mathrm{per}} = 1$, since for $0 \le x < 1$ the two terms that are not zero are $1 - x$ and $x$. So different functions can have the same periodization. The function $\frac{1}{1 + |x|}$ is not integrable, and its series diverges at every $x$.

::: figure fig:psum-periodization {fig=n8-psum-periodization width=0.95}
The Gaussian $f(x) = \frac1\sigma e^{-\pi x^2/\sigma^2}$ (dashed) and its periodization (solid). (a) $\sigma = 0.2$: the shifted copies hardly overlap, and $f_{\mathrm{per}}$ is a row of separate bumps of height $5$. (b) $\sigma = 1$: the copies overlap, and $f_{\mathrm{per}}$ stays between $0.9136$ and $1.0864$.
:::

@fig:psum-periodization shows two Gaussians of integral $1$. For the wide one almost nothing is left of the shape. The next proposition says what is left: the values of $\hat f$ at the integers.

::: proposition prop:psum-periodization-coefficients (Coefficients of a periodization)
Let $f \in L^1(\mathbb{R})$.

1. The series @eq:psum-periodization converges absolutely for almost every $x$, and $\int_0^1 |f_{\mathrm{per}}| \le \lVert f \rVert_1$.
2. For every $k \in \mathbb{Z}$, $c_k(f_{\mathrm{per}}) = \hat f(k)$.
3. Suppose that $f$ is continuous and $|f(x)| \le C (1 + |x|)^{-1-\delta}$ for some $C, \delta > 0$ and all $x$. Then the series converges absolutely at every $x$ and uniformly on $[0, 1]$, and $f_{\mathrm{per}}$ is continuous.
:::

::: proof
Part 1. By Tonelli's theorem (@thm:fub-tonelli),
$$ \int_0^1 \sum_{n \in \mathbb{Z}} |f(x + n)| \, dx = \sum_{n \in \mathbb{Z}} \int_n^{n+1} |f(y)| \, dy = \lVert f \rVert_1 < \infty . $$
So the sum of absolute values is finite for almost every $x$, and it bounds $|f_{\mathrm{per}}|$.

Part 2. The function $\sum_n |f(x + n)|$ is integrable on $[0, 1]$ and bounds all partial sums. By dominated convergence (@thm:mct-dominated) the sum and the integral change places. Since $e^{-2\pi i k x} = e^{-2\pi i k (x + n)}$,
$$ c_k(f_{\mathrm{per}}) = \sum_{n \in \mathbb{Z}} \int_0^1 f(x + n) e^{-2\pi i k (x + n)} \, dx = \sum_{n \in \mathbb{Z}} \int_n^{n+1} f(y) e^{-2\pi i k y} \, dy = \hat f(k) . $$

Part 3. For $0 \le x \le 1$ we have $|x + n| \ge |n| - 1$, so $|f(x + n)| \le C |n|^{-1-\delta}$ for $n \ne 0$. These bounds have a finite sum. The series converges uniformly on $[0, 1]$, and a uniform limit of continuous functions is continuous. A shift of $x$ by an integer only renumbers the terms, so the same holds on every bounded interval.
:::

The proof of part 2 turns one integral over the line into an integral over one period. The wave $e^{-2\pi i k x}$ must have the same value at $x$ and $x + n$, so it works only for integer frequencies. Between the integers, $\hat f$ is lost: the box $\mathbf{1}_{[-1/2, 1/2]}$ and the triangle $\Lambda$ have different transforms, $\frac{\sin \pi\xi}{\pi\xi}$ and its square, which agree at every integer.

## The heat kernel is positive

Section 4.6 defined the [[heat-kernel-circle|heat kernel on the circle]] by its Fourier series, $H_t(\theta) = \sum_n e^{-n^2 t} e^{in\theta}$. The terms have both signs, and the series does not show that $H_t > 0$. The proof there went through the heat equation. Periodization gives a formula that shows it at once.

::: proposition prop:psum-heat-positive (The heat kernel as a sum of Gaussians)
For $t > 0$ and every real $\theta$,
$$ H_t(\theta) = \sqrt{\frac{\pi}{t}} \, \sum_{k \in \mathbb{Z}} e^{-(\theta - 2\pi k)^2/(4t)} . $$ {#eq:psum-heat}
In particular $H_t(\theta) > 0$.
:::

::: proof
Let $g(x) = \sqrt{\pi/t} \; e^{-\pi^2 x^2/t}$. This is $\sqrt{\pi/t} \; e^{-\pi\delta x^2}$ with $\delta = \frac{\pi}{t}$, so by @thm:ftr-gaussian $\hat g(\xi) = \sqrt{\pi/t} \, \sqrt{t/\pi} \; e^{-t\xi^2} = e^{-t\xi^2}$. By @prop:psum-periodization-coefficients, $g_{\mathrm{per}}$ is continuous with the coefficients $e^{-k^2 t}$. Their sum is finite, so by @thm:fser-absolute-convergence the Fourier series of $g_{\mathrm{per}}$ converges to it at every point:
$$ g_{\mathrm{per}}(x) = \sum_{k \in \mathbb{Z}} e^{-k^2 t} e^{2\pi i k x} = H_t(2\pi x) . $$
Put $x = \frac{\theta}{2\pi}$. Then $\frac{\pi^2 (x + n)^2}{t} = \frac{(\theta + 2\pi n)^2}{4t}$, and $n = -k$ gives @eq:psum-heat. Every term is positive.
:::

::: figure fig:psum-heat {fig=n8-psum-heat width=0.85}
The heat kernel $H_1$ on $[-\pi, \pi]$ (solid) as a sum of the Gaussians $\sqrt\pi \, e^{-(\theta - 2\pi k)^2/4}$ for $k = -1, 0, 1$ (dashed). At $\theta = 0$ the middle Gaussian gives $1.77245$ of $H_1(0) = 1.77264$. At $\theta = \pi$ two Gaussians give $0.15031$ each, and together $H_1(\pi) = 0.30063$.
:::

The Gaussian $\frac{1}{\sqrt{4\pi t}} e^{-x^2/(4t)}$ is the heat kernel of the line (@exr:ftr-heat). On the circle, heat that has gone around $k$ times is added up, as @fig:psum-heat shows. The factor $2\pi$ between $\frac{1}{\sqrt{4\pi t}}$ and $\sqrt{\pi/t}$ appears because the mean of $H_t$ over the circle is $1$, not its integral.

The two formulas for $H_t$ serve different times. For large $t$ the Fourier series needs few terms, and for small $t$ the sum of Gaussians does. At $t = 0.1$ and $\theta = \pi$ the terms of the Fourier series have sizes up to $1$, and they cancel to a value of size $10^{-10}$. The sum of Gaussians gives this value from two terms (@exr:psum-heat-small).

## The Poisson kernel

The same step applied to the Cauchy density gives the [[poisson-kernel|Poisson kernel]] of the disc. For $y > 0$ let
$$ q_y(x) = \frac{y}{\pi(x^2 + y^2)} . $$
This is the Poisson kernel of the upper half-plane, at height $y$ above the real line. It is $\frac1y C(\frac xy)$ with the Cauchy density $C$, so $\hat q_y(\xi) = e^{-2\pi y|\xi|}$ by @ex:ftr-four and @prop:ftr-rules. With $r = e^{-2\pi y}$ the coefficients of the periodization are $r^{|k|}$, those of $P_r$ (@prop:fejr-poisson-good). So, at every $x$,
$$ \sum_{n \in \mathbb{Z}} \frac{y}{\pi \big( (x + n)^2 + y^2 \big)} = \sum_{k \in \mathbb{Z}} r^{|k|} e^{2\pi i k x} = \frac{1 - r^2}{1 - 2r \cos 2\pi x + r^2} . $$ {#eq:psum-poisson-kernel}
The map $z \mapsto e^{2\pi i z}$ wraps the half-plane around the disc without its center, takes the height $y$ to the radius $r$, and adds up the kernels of the points $x + n$ over one point of the circle.

::: check chk:psum-periodization
1. Let $f = \mathbf{1}_{[0, 5/2)}$. Find $f_{\mathrm{per}}$ on $[0, 1)$, and check $c_0(f_{\mathrm{per}}) = \hat f(0)$.
2. Let $f \in L^1(\mathbb{R})$ and $g(x) = f(x - h)$. Express $c_k(g_{\mathrm{per}})$ by $\hat f(k)$.
3. Put $x = \frac12$ in @eq:psum-poisson-kernel and let $y \to \infty$. What is the limit, and why?
:::
