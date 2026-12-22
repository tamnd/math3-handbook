---
title: Exercises
---

::: exercise exr:psum-exp {level=1}
Let $f(x) = e^{-|x|}$. Show that $f_{\mathrm{per}}(x) = \frac{\cosh(x - 1/2)}{\sinh(1/2)}$ for $0 \le x \le 1$, by summing two geometric series. Compute $c_k(f_{\mathrm{per}})$ from this formula, and compare with @prop:psum-periodization-coefficients.
:::

::: exercise exr:psum-dual-lattice {level=1}
Let $L$ be the lattice in $\mathbb{R}^2$ spanned by $(1, 0)$ and $(\frac12, 1)$.

1. Find $\operatorname{vol}(L)$ and a basis of $L^*$. Check the four dot products of the basis vectors.
2. Show that $L^*$ is $L$ turned by $90^\circ$. What does @thm:psum-lattice say for $f(x) = e^{-\pi t|x|^2}$?
:::

::: exercise exr:psum-nyquist {level=1}
Find the Nyquist rate of $\cos(200\pi t) + \sin(300\pi t)$, with $t$ in seconds. The signal is sampled $250$ times per second. Find a sum of waves with frequencies of modulus at most $125$ that has the same samples.
:::

::: exercise exr:psum-coth-a {level=2}
Let $a > 0$.

1. Prove that $\sum_{n \in \mathbb{Z}} \frac{1}{a^2 + n^2} = \frac{\pi}{a} \coth \pi a$.
2. Subtract the term $n = 0$, let $a \to 0$, and deduce that $\sum_{n \ge 1} \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

::: exercise exr:psum-zeta-four {level=2}
Let $g = \Lambda * \Lambda$ with the triangle $\Lambda$, so $\hat g(\xi) = \operatorname{sinc}(\xi)^4$. Apply the Poisson summation formula to $f(x) = 2g(2x)$, use $g(0) = \frac23$, and find $\sum_{k \ge 1} \frac{1}{k^4}$.
:::

::: exercise exr:psum-fejer {level=2}
Let $N \ge 1$ be an integer and $f(x) = N \operatorname{sinc}(Nx)^2$. Show that $f_{\mathrm{per}}(x)$ is the Fejér kernel $\sum_{|k| < N} \big( 1 - \frac{|k|}{N} \big) e^{2\pi i k x}$. From the case $N = 1$ deduce that $\sum_{n \in \mathbb{Z}} \frac{1}{(x + n)^2} = \frac{\pi^2}{\sin^2 \pi x}$ for $x \notin \mathbb{Z}$, and find $\sum_{n \in \mathbb{Z}} \frac{1}{(2n + 1)^2}$.
:::

::: exercise exr:psum-heat-small {level=2}
1. Show that $H_t(\pi) = 2\sqrt{\pi/t} \, \sum_{k \ge 0} e^{-(2k+1)^2 \pi^2/(4t)}$, and compute $H_{0.1}(\pi)$ to three digits.
2. Prove that $0 < H_t(\theta) - \sqrt{\pi/t} \; e^{-\theta^2/(4t)} \le H_t(\pi)$ for $|\theta| \le \pi$.
3. A computer with sixteen digits adds the Fourier series of $H_{0.1}(\pi)$. How many correct digits can it reach?
:::

::: exercise exr:psum-gauss-small {level=2}
Compute $G(3)$ by hand. For $p = 7$ let $\eta = \zeta + \zeta^2 + \zeta^4$ with $\zeta = e^{2\pi i/7}$. Find $\eta + \overline\eta$ and $\eta\overline\eta$, decide the sign of $\operatorname{Im} \eta$, and find $G(7)$. Compare both with @prop:psum-gauss-sum.
:::

::: exercise exr:psum-sine-own {level=2}
Let $f(x) = A \sin(2\pi\nu x + \varphi)$ with $\nu > 0$, sampled at the points $\frac nW$.

1. Find the samples for $W = \nu$, the frequency of the wave itself. What do they show?
2. Find the samples for $W = 2\nu$, and give two different waves of frequency $\nu$ with the same samples.
3. Let $W > 2\nu$. Show that $f(0)$ and $f(\frac1W)$ determine $A \sin\varphi$ and $A \cos\varphi$, and so the wave.
:::

::: exercise exr:psum-poisson-variation {level=3}
Let $f$ be continuously differentiable on $\mathbb{R}$ with $f, f' \in L^1(\mathbb{R})$. There is no hypothesis on $\hat f$.

1. Show that $|f(x)| \le \int_n^{n+1} (|f| + |f'|)$ for $n \le x \le n + 1$. Deduce that $\sum_n f(x + n)$ converges absolutely and uniformly on $[0, 1]$.
2. Show that $|f_{\mathrm{per}}(b) - f_{\mathrm{per}}(a)| \le \int_a^b \sum_n |f'(x + n)| \, dx$, so $f_{\mathrm{per}}$ has bounded variation on $[0, 1]$.
3. Conclude that $\sum_n f(n) = \lim_{K \to \infty} \sum_{|k| \le K} \hat f(k)$.
:::

::: exercise exr:psum-theta-hermite {level=3}
1. Let $f \in \mathcal{S}(\mathbb{R})$ with $\hat f = \lambda f$ and $\lambda \ne 1$. Show that $\sum_n f(n) = 0$.
2. By @exr:ftr-derivative-gaussian, $h(x) = (x^2 - \frac{1}{4\pi}) e^{-\pi x^2}$ has $\hat h = -h$. Deduce that $\vartheta'(1) = -\frac14 \vartheta(1)$.
3. Show that $\varphi(u) = e^{u/2} \vartheta(e^{2u})$ is an even function of $u \in \mathbb{R}$. Use $\varphi'(0) = 0$ to prove part 2 again, and $\varphi'''(0) = 0$ to show that $\sum_n \big( 1 - 124\pi n^2 + 240\pi^2 n^4 - 64\pi^3 n^6 \big) e^{-\pi n^2} = 0$.
:::

::: exercise exr:psum-lattice-theta {level=3}
For a lattice $L$ in $\mathbb{R}^n$ and $\operatorname{Re} z > 0$ let $\vartheta_L(z) = \sum_{v \in L} e^{-\pi z|v|^2}$.

1. Show that $\vartheta_{L^*}(\frac1t) = \operatorname{vol}(L) \, t^{n/2} \, \vartheta_L(t)$ for $t > 0$. Deduce that $t^{n/2} \vartheta_L(t) \to \frac{1}{\operatorname{vol}(L)}$ as $t \to 0$.
2. Let $L^* = L$, and let $|v|^2$ be an even integer for every $v \in L$. Show that $\vartheta_L(\frac{1}{z + i}) = (\sqrt{z + i})^n \, \vartheta_L(z)$.
3. The map $z \mapsto \frac{1}{z + i}$ gives the identity when it is applied three times, and it fixes $e^{-\pi i/6}$. Deduce from part 2 that $n$ is a multiple of $8$.
:::

::: exercise exr:psum-oversampling {level=3}
Let $f$ be continuous and band-limited to $[-\frac12, \frac12]$, and let $W > 1$. Let $\hat\kappa$ be $1$ on $[-\frac12, \frac12]$, $0$ for $|\xi| \ge W - \frac12$, and linear between.

1. Show that $\kappa(x) = W \operatorname{sinc}(Wx) \operatorname{sinc}((W - 1)x)$, by writing $\hat\kappa$ as a convolution of two boxes.
2. Show that $f(x) = \frac1W \sum_n f(\frac nW) \, \kappa(x - \frac nW)$, with absolute convergence.
3. For a fixed $x$, compare the error of the sum over $|n| \le N$ with that of @eq:psum-sampling. Show that it is $O(N^{-3/2})$, while the argument for @eq:psum-sampling gives $O(N^{-1/2})$.
:::

::: exercise exr:psum-zeta-general {level=3}
Let $f \in \mathcal{S}(\mathbb{R})$ be even, and let $M_f(s) = \int_0^\infty f(t) t^{s-1} \, dt$ for $\operatorname{Re} s > 0$.

1. For $\operatorname{Re} s > 1$ show that $\zeta(s) M_f(s) = \int_0^\infty \sum_{n \ge 1} f(nt) \, t^{s-1} \, dt$.
2. Use $\sum_n f(nt) = \frac1t \sum_k \hat f(\frac kt)$ on $(0, 1)$ to show that
$$ \zeta(s) M_f(s) = \int_1^\infty \sum_{n \ge 1} \big( f(nt) t^{s-1} + \hat f(nt) t^{-s} \big) \, dt + \frac{\hat f(0)}{2(s - 1)} - \frac{f(0)}{2s} . $$
3. Deduce that $\zeta(s) M_f(s) = \zeta(1 - s) M_{\hat f}(1 - s)$ for $0 < \operatorname{Re} s < 1$. What does $f(x) = e^{-\pi x^2}$ give?
:::

::: exercise exr:psum-shannon {level=4 source=shannon1949b}
Shannon's Theorem 1 says that a function of time with no frequencies above $F$ cycles per second is determined by its ordinates at points $\frac{1}{2F}$ seconds apart.

1. Derive this from @thm:psum-sampling. State which functions Shannon's argument covers, and where it uses that $\hat f$ vanishes outside the band.
2. Let only the samples at $\frac{n}{2F}$ with $1 \le n \le 2FT$ be different from $0$, where $2FT$ is an integer. Show that these functions form a space of dimension $2FT$, and that $\int |f|^2$ is $\frac{1}{2F}$ times the square of the distance of the vector of samples from $0$.
3. Shannon adds, without proof, that the values of $f$ and $f'$ at every other sample point are sufficient. Prove it.
:::

::: exercise exr:psum-jacobi {level=4 source=jacobi1829}
Jacobi's theory uses three theta series. For $t > 0$ let $\vartheta_3 = \vartheta$, $\vartheta_2(t) = \sum_n e^{-\pi (n + 1/2)^2 t}$ and $\vartheta_4(t) = \sum_n (-1)^n e^{-\pi n^2 t}$.

1. Show that $\vartheta_4(\frac1t) = \sqrt t \, \vartheta_2(t)$.
2. Sort the pairs $(m, n)$ in $\vartheta_3(t)^2$ and $\vartheta_4(t)^2$ by the parity of $m + n$. Show that $\vartheta_3(t)^2 + \vartheta_4(t)^2 = 2\vartheta_3(2t)^2$ and $\vartheta_3(t)^2 - \vartheta_4(t)^2 = 2\vartheta_2(2t)^2$. Show in the same way that $\vartheta_2(t)^2 = 2\vartheta_2(2t) \vartheta_3(2t)$.
3. Deduce Jacobi's identity $\vartheta_3^4 = \vartheta_2^4 + \vartheta_4^4$.
:::

::: exercise exr:psum-theta-compute {level=2 compute=true}
Write a program that computes $\vartheta(t)$ from the terms $|n| \le N$ of its series, and also as $t^{-1/2} \vartheta(\frac1t)$ from the terms $|n| \le N'$. For $t = 0.01$, $0.1$ and $1$, find the smallest $N$ and $N'$ for which the error is below $5 \cdot 10^{-10}$. Print $\vartheta(t)$ and $\sqrt t \, \vartheta(t)$ at $t = 0.01$ to ten decimals from both sums.
:::

::: exercise exr:psum-lean {level=2 lean=true}
Mathlib has the law of the theta function as `Real.tsum_exp_neg_mul_int_sq`: for `0 < a` it writes the sum of `Real.exp (-π * a * n ^ 2)` over the integers as `1 / a ^ (1 / 2 : ℝ)` times the sum of `Real.exp (-π / a * n ^ 2)`. State and prove in Lean the form $\sqrt a \, \sum_n e^{-\pi a n^2} = \sum_n e^{-\pi n^2/a}$ with `√a`.
:::

## Talk about it

- The points of $\mathbb{Z}$ cannot tell a wave of frequency $k$ from a constant. Explain to a classmate how this one remark is behind the Poisson summation formula, the trapezoid rule and the folding of frequencies.
- A slow sum became a fast one in Section 7.1. Discuss for which functions the change helps, and when it makes things worse.
- In a film the wheels of a car can seem to turn backward. Explain this with @cor:psum-aliasing: what is $W$, and which frequencies are folded?
- Project: record or compute a signal with a known highest frequency. Sample it above and below its Nyquist rate, rebuild it with @alg:psum-sampling, and present what you see and hear.
