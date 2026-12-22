---
title: Kernels and boundary values
---

A ball mean of $f$ is a convolution with the function $\frac{1}{\omega_n r^n} 1_{B_r(0)}$. Many other operators are convolutions with a kernel that is spread over a length $t$. We show that $Mf$ controls them all at once, if the kernel lies below a decreasing function of $|x|$.

For a function $k$ on $\mathbb{R}^n$ and $t > 0$ let $k_t(x) = t^{-n} k(x/t)$. This keeps the integral. A function $\psi$ is a **radial majorant** of $k$ if $|k(x)| \le \psi(x)$ for all $x$ and $\psi(x) = \psi_0(|x|)$ with a decreasing function $\psi_0 : (0, \infty) \to [0, \infty)$.

::: theorem thm:hmx-majorant (Convolutions and the maximal function)
Let $k$ be a measurable function on $\mathbb{R}^n$ with a radial majorant $\psi \in L^1(\mathbb{R}^n)$. For each $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ and each $x$
$$ \sup_{t > 0} \int |k_t(y)| \, |f(x - y)| \, dy \le \lVert \psi \rVert_1 \, Mf(x) . $$ {#eq:hmx-majorant}
In particular $\sup_{t > 0} |f * k_t| \le \lVert \psi \rVert_1 \, Mf$ wherever $Mf$ is finite.
:::

The idea is to cut $\psi$ into horizontal layers. Each layer is a ball around $0$, and for a ball the claim is the definition of $Mf$.

::: proof
The function $\psi_t$ is a radial majorant of $k_t$ with the same integral as $\psi$. So it is enough to prove $\int \psi(y) |f(x - y)| \, dy \le \lVert \psi \rVert_1 Mf(x)$ for each radial majorant. For $s > 0$ let $L_s = \{y \ne 0 : \psi(y) > s\}$. As $\psi_0$ decreases, $L_s$ is empty, or it is an open or closed ball around $0$ without its center. Its measure is at most $\frac1s \lVert \psi \rVert_1$, so its radius is finite. Spheres have measure $0$, so $\int_{L_s} |f(x - y)| \, dy \le |L_s| \, Mf(x)$. Now $\psi(y) = \int_0^\infty 1_{L_s}(y) \, ds$ for $y \ne 0$, and Tonelli's theorem gives
$$ \int \psi(y) |f(x - y)| \, dy = \int_0^\infty \int_{L_s} |f(x - y)| \, dy \, ds \le Mf(x) \int_0^\infty |L_s| \, ds = \lVert \psi \rVert_1 \, Mf(x) . $$ {#eq:hmx-layers}
:::

The Gaussian $k(x) = e^{-\pi |x|^2}$ is its own radial majorant with the integral $1$. So $\sup_t |f * k_t| \le Mf$. On the other hand the kernel $1_{[1, 2]}$ on the line has the majorant $1_{[-2, 2]}$, so its constant is $4$ although its integral is $1$. This loss is natural, since the interval $[1, 2]$ does not hold $0$.

## The Poisson kernel

N8 solved the Dirichlet problem in the half-plane with the [[poisson-kernel-half-plane|Poisson kernel]] $\frac1\pi \frac{y}{x^2 + y^2}$. In $\mathbb{R}^n$ we look for functions $P_t$ with the transform $e^{-2\pi t |\xi|}$. Then $\hat{f}(\xi) e^{-2\pi t|\xi|} e^{2\pi i x \cdot \xi}$ is harmonic in the $n + 1$ variables $(x, t)$, and it is $\hat{f}(\xi) e^{2\pi i x \cdot \xi}$ at $t = 0$. We know the transform of a Gaussian, so we write $e^{-2\pi t|\xi|}$ as a mean of Gaussians. By @eq:ftr-subordination with $\beta = 2\pi t |\xi|$
$$ e^{-2\pi t |\xi|} = \frac{1}{\sqrt \pi} \int_0^\infty \frac{e^{-u}}{\sqrt u} \, e^{-\pi^2 t^2 |\xi|^2 / u} \, du . $$ {#eq:hmx-subordination}
By @thm:ftr-gaussian the function $a^{n/2} e^{-\pi a |x|^2}$ has the transform $e^{-\pi |\xi|^2 / a}$. We need $a = \frac{u}{\pi t^2}$. The same mean of these functions is
$$ \frac{1}{\sqrt \pi} \int_0^\infty \frac{e^{-u}}{\sqrt u} \Big( \frac{u}{\pi t^2} \Big)^{n/2} e^{-u |x|^2 / t^2} \, du = \frac{t^{-n}}{\pi^{(n+1)/2}} \int_0^\infty u^{\frac{n-1}{2}} e^{-u (1 + |x|^2/t^2)} \, du , $$
and the last integral is $\Gamma\big( \frac{n+1}{2} \big) \big( 1 + \frac{|x|^2}{t^2} \big)^{-(n+1)/2}$.

::: definition def:hmx-poisson (Poisson kernel and extension)
The Poisson kernel of the half-space $\mathbb{R}^{n+1}_+ = \{(x, t) : x \in \mathbb{R}^n, \, t > 0\}$ is
$$ P_t(x) = c_n \frac{t}{(t^2 + |x|^2)^{(n+1)/2}} , \qquad c_n = \frac{\Gamma\big( \frac{n+1}{2} \big)}{\pi^{(n+1)/2}} . $$ {#eq:hmx-poisson}
For $1 \le p \le \infty$ and $f \in L^p(\mathbb{R}^n)$ the Poisson extension of $f$ is $u(x, t) = P_t * f(x)$.
:::

::: proposition prop:hmx-poisson (Properties of the Poisson kernel)
1. $P_t > 0$, $\int P_t \, dx = 1$, and $\hat{P_t}(\xi) = e^{-2\pi t |\xi|}$.
2. $P_s * P_t = P_{s + t}$ for $s, t > 0$.
3. For $f \in L^p(\mathbb{R}^n)$, $1 \le p \le \infty$, the function $u$ is harmonic in $\mathbb{R}^{n+1}_+$.
4. For $f \in L^p(\mathbb{R}^n)$, $\sup_{t > 0} |u(x, t)| \le Mf(x)$ for each $x$.
:::

::: proof
*Part 1.* We computed that $P_t$ is a mean of positive Gaussians. Each of them has the integral $1$, and the weight $\frac{1}{\sqrt\pi} e^{-u} u^{-1/2}$ has the integral $\frac{1}{\sqrt\pi} \Gamma(\frac12) = 1$. So $\int P_t = 1$ by Tonelli's theorem, and Fubini's theorem lets us take the transform under the integral. This gives @eq:hmx-subordination.

*Part 2.* Both sides are continuous integrable functions with the transform $e^{-2\pi(s + t)|\xi|}$. This transform is integrable, so Fourier inversion (@thm:ftr-inversion) shows that both sides are equal.

*Part 3.* Let $X = (x, t)$ and $N = n + 1$. For $X \ne 0$ we have $\Delta |X|^{-N} = 2N |X|^{-N-2}$ and $\partial_t |X|^{-N} = -N t |X|^{-N-2}$. So
$$ \Delta \big( t |X|^{-N} \big) = t \cdot 2N |X|^{-N-2} + 2 \cdot \big( {-N} t |X|^{-N-2} \big) = 0 , $$
and $P_t(x)$ is harmonic in $(x, t)$. For $(x, t)$ in a small ball in the half-space, $P_t(x - y)$ and its derivatives up to order $2$ are at most $C (1 + |y|)^{-n-1}$. This function is in $L^{p'}$ for each $p'$, so we may differentiate under the integral (@thm:mct-parameter-derivative), and $\Delta u = 0$.

*Part 4.* $P_t = (P_1)_t$, and $P_1$ is its own radial majorant with the integral $1$. Use @thm:hmx-majorant.
:::

There is also a bound from below. For $|x| < t$ we have $P_t(x) \ge c_n 2^{-(n+1)/2} t^{-n}$. So the mean of $|f|$ over $B_t(x)$ is at most a constant times $P_t * |f|(x)$. Hence for $f \ge 0$ the functions $Mf$ and $\sup_t P_t * f$ are comparable at each point. This links the maximal function to harmonic functions, and Chapter 8 builds the Hardy space on this link.

## Nontangential limits

Does $u(x, t)$ go back to $f$ as $t \to 0$? In the norm of $L^p$ it does for $p < \infty$, as for each approximate identity. For almost every $x$ we want more: the point may go to $(x, 0)$ along any path that does not come too close to the boundary. For $\beta > 0$ the set $\{(y, t) : |y - x| < \beta t\}$ is a cone with its tip at $(x, 0)$. A function $u$ on the half-space has the **nontangential limit** $L$ at $x$ if, for each $\beta > 0$, $u(y, t) \to L$ when $(y, t) \to (x, 0)$ inside this cone.

::: theorem thm:hmx-fatou (Nontangential limits)
Let $1 \le p \le \infty$, $f \in L^p(\mathbb{R}^n)$, and let $u$ be its Poisson extension.

1. For each $\beta > 0$ and each $x$
$$ \sup_{|y - x| < \beta t} |u(y, t)| \le C_\beta \, Mf(x) , \qquad C_\beta = (2 + 2\beta^2)^{(n+1)/2} . $$ {#eq:hmx-cone-maximal}
2. At each [[lebesgue-point|Lebesgue point]] $x$ of $f$, and so for almost every $x$, $u$ has the nontangential limit $f(x)$.
:::

The proof moves the point from $y$ to the axis of the cone, at the price of the factor $C_\beta$. Then only the kernel $P_t$ at $x$ remains. Near $x$ we use @thm:hmx-majorant for the part of the kernel over a small ball, and far from $x$ we use that the kernel is small.

::: proof
*A comparison of kernels.* Let $|y - x| < \beta t$. For each $z$ we have $|x - z|^2 \le 2|y - z|^2 + 2\beta^2 t^2$, so $t^2 + |x - z|^2 \le (2 + 2\beta^2)(t^2 + |y - z|^2)$. Hence
$$ P_t(y - z) \le C_\beta \, P_t(x - z) \qquad (|y - x| < \beta t) . $$ {#eq:hmx-kernel-shift}

*Part 1.* By @eq:hmx-kernel-shift, $|u(y, t)| \le C_\beta \int P_t(x - z) |f(z)| \, dz$, and by @thm:hmx-majorant this is at most $C_\beta Mf(x)$.

*Part 2.* Let $x$ be a Lebesgue point of $f$, and put $h(z) = |f(z) - f(x)|$. As $\int P_t = 1$, @eq:hmx-kernel-shift gives for $|y - x| < \beta t$
$$ |u(y, t) - f(x)| \le \int P_t(y - z) \, h(z) \, dz \le C_\beta \int P_t(x - z) \, h(z) \, dz . $$ {#eq:hmx-fatou-split}
Let $\varepsilon > 0$. There is $\delta > 0$ such that the mean of $h$ over $B_r(x)$ is at most $\varepsilon$ for each $r \le \delta$. Split the last integral at $|x - z| = \delta$.

*Near $x$.* The kernel $P_t 1_{B_\delta(0)}$ is a decreasing function of the radius with an integral of at most $1$. Its layers $L_s$ are balls of radius at most $\delta$. So @eq:hmx-layers for this kernel and the function $h$ needs only the means of $h$ over balls with a radius of at most $\delta$, and the integral over $|x - z| < \delta$ is at most $\varepsilon$.

*Far from $x$.* Let $P_t^\delta = P_t 1_{\{|\cdot| \ge \delta\}}$. By Hölder's inequality
$$ \int_{|x - z| \ge \delta} P_t(x - z) \, h(z) \, dz \le \lVert P_t^\delta \rVert_{p'} \lVert f \rVert_p + |f(x)| \, \lVert P_t^\delta \rVert_1 . $$
We have $\lVert P_t^\delta \rVert_\infty \le c_n t \delta^{-n-1} \to 0$ for $t \to 0$, and $\lVert P_t^\delta \rVert_1 = \int_{|y| \ge \delta/t} P_1 \, dy \to 0$. For $1 < p' < \infty$ we use $\lVert P_t^\delta \rVert_{p'}^{p'} \le \lVert P_t^\delta \rVert_\infty^{p'-1} \lVert P_t^\delta \rVert_1$. So the far part goes to $0$ for each $p$.

Hence the upper limit of $|u(y, t) - f(x)|$ in the cone is at most $C_\beta \varepsilon$ for each $\varepsilon$, so it is $0$. Almost every point is a Lebesgue point by @thm:ldiff-lebesgue-differentiation.
:::

Part 2 uses the Lebesgue points themselves, and so it does not need a dense class. It holds for $p = \infty$ as well, where continuous functions with compact support are not dense. For the block $f = 1_{[0, 1]}$ on the line, $u(x, t) = \frac1\pi \big( \arctan \frac{x}{t} + \arctan \frac{1 - x}{t} \big)$. This is $\frac1\pi$ times the angle under which the point $(x, t)$ sees the interval. @fig:hmx-cone shows the arcs on which this angle is constant. At the boundary point $x = \frac12$, all paths in the cone lead to the value $1$. At the end point $x = 0$ the arcs run together. The limit along a path depends on its direction there, so there is no nontangential limit.

::: figure fig:hmx-cone {fig=n13-hmx-cone width=0.95}
Left: the half-plane, with a cone $|y - \frac12| < t$ over the point $\frac12$ and the arcs on which the Poisson extension $u$ of $1_{[0,1]}$ has the values $\frac14$, $\frac12$ and $\frac34$. Right: the largest and the smallest value of $u(y, t)$ in the cone at the height $t$. CAPTION
:::

::: pitfall
A path to $(x, 0)$ outside every cone can miss the limit. On the line let $f = 1$ on the intervals $[2^{-i}, 2^{-i} + 4^{-i}]$ for $i \ge 1$, and $f = 0$ elsewhere. The part of these intervals in $[0, r]$ has a length of at most $\frac43 r^2$, so $0$ is a Lebesgue point, and the nontangential limit there is $0$. But over the midpoint of the $i$-th interval, at the height $t = 8^{-i}$, the extension is at least $\frac2\pi \arctan 2^{i-1}$, and this goes to $1$.
:::

The same proof works for each kernel with a radial majorant that decays fast enough. For a general $k$ with the majorant $\psi \in L^1$ and $\int k = a$, @thm:hmx-majorant and the density of $C_c(\mathbb{R}^n)$ show that $f * k_t \to a f$ almost everywhere for $f \in L^p$, $1 \le p < \infty$, by the argument of @cor:hmx-differentiation.

::: check chk:hmx-kernels
1. Find $c_2$, and write down $P_t(x)$ for $n = 2$.
2. Let $k(x) = \frac{1}{1 + x^2}$ on the line. Bound $\sup_t |f * k_t|$ by $Mf$.
3. Let $f = 1_{(0, \infty)}$ on the line. Find the limit of $u(st, t)$ for $t \to 0$ and fixed $s \in \mathbb{R}$. What does this say about @thm:hmx-fatou?
:::
