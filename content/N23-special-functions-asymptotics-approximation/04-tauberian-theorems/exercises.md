---
title: Exercises
---

::: exercise exr:taub-cosine {level=1}
Let $0 < \theta < 2\pi$, let $a_0 = 0$, and let $a_n = \frac{\cos n\theta}{n}$ for $n \ge 1$.

1. Show that $\sum_{n \ge 1} a_n x^n = -\frac12 \ln (1 - 2x \cos \theta + x^2)$ for $0 \le x < 1$.
2. Deduce that $\sum_{n \ge 1} \frac{\cos n\theta}{n}$ converges to $-\ln \big( 2 \sin \frac\theta2 \big)$. Which theorem of this chapter do you use, and why is @thm:taub-tauber-first not enough?
3. What happens for $\theta = 0$?
:::

::: exercise exr:taub-shift {level=1}
Let $h \colon \mathbb{R} \to \mathbb{R}$ be bounded and slowly decreasing at $+\infty$.

1. Show that $x \mapsto h(x + a)$ is bounded and slowly decreasing for each real $a$.
2. Show that the sum of two functions of this kind is again of this kind.
3. Give an example in which $-h$ is not slowly decreasing. Is the product of two bounded, slowly decreasing functions slowly decreasing?
:::

::: exercise exr:taub-trapezoid-kernel {level=1}
1. Compute $\int_{-\lambda}^{\lambda} \big( 1 - \frac{|\xi|}{\lambda} \big) e^{2\pi i x \xi} \, d\xi$ for $x \in \mathbb{R}$ and $\lambda > 0$, and compare the result with $F_\lambda(x)$.
2. Show that $V_r(x) = \frac{\cos 2\pi r x - \cos 4\pi r x}{2 \pi^2 r x^2}$ for $x \ne 0$. Find $V_r(0)$ and a point with $V_r(x) < 0$.
3. Let $v \in L^1(\mathbb{R})$ with $\hat v = 1$ on an interval $[-r, r]$ with $r > 0$. Show that $v \ge 0$ almost everywhere is impossible.
:::

::: exercise exr:taub-alternating {level=1}
Let $a_n = (-1)^n$ for $n \ge 0$.

1. Compute $s_N - f(1 - \frac1N)$ for $N \ge 1$, and find its behavior as $N \to \infty$.
2. Which of the hypotheses of @thm:taub-tauber-first and @thm:taub-hardy-littlewood holds, and which one fails?
3. Show that still $(1 - x) f'(x) \to 0$ as $x \to 1-$. Which step in the proof of @thm:taub-hardy-littlewood fails?
:::

::: exercise exr:taub-power-weight {level=2}
Let $\alpha > 0$, let $d_n \ge 0$ for $n \ge 0$, let $D(x) = \sum d_n x^n$ converge for $0 \le x < 1$, and let $(1 - x)^\alpha D(x) \to A$ as $x \to 1-$. The aim is
$$ \frac{1}{N^\alpha} \sum_{n=0}^{N} d_n \to \frac{A}{\Gamma(1 + \alpha)} \qquad (N \to \infty) . $$

1. Let $w(t) = \frac{1}{\Gamma(\alpha)} \big( \ln \frac1t \big)^{\alpha - 1}$ for $0 < t < 1$. Show that $\int_0^1 t^m w(t) \, dt = (m + 1)^{-\alpha}$ for each integer $m \ge 0$, and that $(1 - x)^\alpha \sum d_n x^n q(x^n) \to A \int_0^1 q(t) w(t) \, dt$ for each polynomial $q$.
2. Finish the proof as for @thm:taub-karamata.
3. Check the result for $D(x) = (1 - x)^{-2}$.
:::

::: exercise exr:taub-cesaro {level=2}
Let $a_n$ be real with $n a_n \ge -C$ for all $n \ge 1$, where $C \ge 0$. Let $\sigma_n = \frac{s_0 + \dots + s_n}{n + 1} \to s$. Prove directly that $s_n \to s$, without power series.

1. Let $\lambda > 1$ and $m = \lfloor \lambda n \rfloor$. Show that the mean of $s_k$ over $n < k \le m$ tends to $s$ as $n \to \infty$.
2. Compare $s_n$ with this mean, and show that the upper limit of $s_n$ is at most $s + C (\lambda - 1)$.
3. Use the numbers $k$ with $\lfloor n/\lambda \rfloor < k \le n$ for the lower limit.
:::

::: exercise exr:taub-fourier {level=2}
Let $f$ be a complex function of bounded variation $V$ on $[-\pi, \pi]$, extended with the period $2\pi$ from $(-\pi, \pi]$. Let $S_N(\theta) = \sum_{|n| \le N} \hat f(n) e^{i n \theta}$ be the partial sums of its Fourier series.

1. Show with Fejér's theorem (@thm:fejr-fejer) and @exr:taub-cesaro that $S_N(\theta) \to \frac12 (f(\theta+) + f(\theta-))$ for each $\theta$.
2. Let the extended $f$ also be continuous. Show that $S_N \to f$ uniformly.
:::

::: exercise exr:taub-closure-l2 {level=2}
Let $k \in L^2(\mathbb{R})$, and let $\hat k$ be its Fourier transform in $L^2(\mathbb{R})$ (@thm:plch-plancherel).

1. Show that the finite linear combinations of the translates $k(\cdot - y)$, $y \in \mathbb{R}$, are dense in $L^2(\mathbb{R})$ if and only if $\hat k(\xi) \ne 0$ for almost all $\xi$. Use a function $g$ that is orthogonal to all translates.
2. Let $k$ be the indicator of $[0, 1]$. Are the linear combinations of its translates dense in $L^2(\mathbb{R})$? Are they dense in $L^1(\mathbb{R})$?
:::

::: exercise exr:taub-pi-psi {level=2}
Let $\vartheta(x) = \sum_{p \le x} \ln p$, where $p$ runs through the primes. Without using the prime number theorem, show that the statements
$$ \frac{\psi(x)}{x} \to 1 , \qquad \frac{\vartheta(x)}{x} \to 1 , \qquad \frac{\pi(x) \ln x}{x} \to 1 $$
are equivalent. First show that $0 \le \psi(x) - \vartheta(x) \le \sqrt x \, \ln x$ for $x \ge 1$.
:::

::: exercise exr:taub-nth-prime {level=2}
Let $p_n$ be the $n$th prime number.

1. Deduce from @thm:taub-prime-number that $\frac{p_n}{n \ln n} \to 1$ as $n \to \infty$. Use $\pi(p_n) = n$ and take logarithms.
2. Conversely, let $\frac{p_n}{n \ln n} \to 1$. Deduce that $\frac{\pi(x) \ln x}{x} \to 1$.
3. We have $p_{100} = 541$, $p_{1000} = 7919$ and $p_{10000} = 104729$. Compute the quotients of part 1. Are they close to 1?
:::

::: exercise exr:taub-phi {level=2}
Let $\varphi(n)$ be the number of integers $1 \le m \le n$ that have no common divisor with $n$ except 1. You may use $\sum_{d \mid n} \varphi(d) = n$.

1. Show that $\sum_{n \ge 1} \frac{\varphi(n)}{n} n^{-s} = \frac{\zeta(s)}{\zeta(s + 1)}$ for $\operatorname{Re} s > 1$.
2. Deduce that $\frac1x \sum_{n \le x} \frac{\varphi(n)}{n} \to \frac{6}{\pi^2}$.
3. Deduce that $\frac{1}{x^2} \sum_{n \le x} \varphi(n) \to \frac{3}{\pi^2}$.
:::

::: exercise exr:taub-zero-constant {level=2}
1. Let $S \ge 0$ be nondecreasing on $[0, \infty)$ and let $f(s) = \int_0^\infty S(t) e^{-st} \, dt$ converge for $\operatorname{Re} s > 1$. Suppose that $f(1 + \sigma + i\tau)$ converges uniformly on $|\tau| \le \lambda$ as $\sigma \to 0+$, for one number $\lambda > 0$. Show that $e^{-t} S(t) \to 0$, with one kernel and without Pitt's theorem.
2. Let $a_n \ge 0$ and $\sum_{n \ge 1} \frac{a_n}{n} < \infty$. Deduce from part 1 that $\frac1x \sum_{n \le x} a_n \to 0$. Then find a proof in two lines without any transform.
:::

::: exercise exr:taub-stieltjes {level=3}
Let $U \colon [0, \infty) \to \mathbb{R}$ be nondecreasing with $U(0) = 0$. Let $\omega(x) = \int_0^\infty e^{-xt} \, dU(t) = \lim_{R \to \infty} \int_0^R e^{-xt} \, dU(t)$ be finite for each $x > 0$, with the integral of Riemann and Stieltjes (@def:bv-rs-integral). Let $\alpha > 0$ and $x^\alpha \omega(x) \to A$ as $x \to 0+$.

1. Show that $T^{-\alpha} U(T) \to B = \frac{A}{\Gamma(1 + \alpha)}$ as $T \to \infty$.
2. Let in addition $U(T) = \int_0^T u(t) \, dt$ with a nondecreasing function $u \ge 0$. Show that $T^{1 - \alpha} u(T) \to \frac{A}{\Gamma(\alpha)}$. Compare $u(T)$ with the means of $u$ over $[T, \lambda T]$ and $[T/\lambda, T]$.
3. For which step is it important that $u$ is monotone? Give a function $u \ge 0$ for which part 1 holds with $\alpha = 1$ and the conclusion of part 2 is false.
:::

::: exercise exr:taub-lambert {level=3}
Let $\ell(w) = \frac{w}{e^w - 1}$ for $w > 0$ and $\ell(0) = 1$. The series $\sum_{n \ge 1} a_n$ is summable to $s$ by *Lambert's method* if $L(w) = \sum_{n \ge 1} a_n \, \ell(nw)$ converges for each $w > 0$ and $L(w) \to s$ as $w \to 0+$. Let this hold, let the $a_n$ be real, and let $n a_n \ge -C$ for all $n \ge 1$, where $C > 0$. We show that $\sum a_n$ converges to $s$. Let $s(y) = \sum_{1 \le n \le y} a_n$.

1. Show that the series for $L(w)$ converges absolutely. Show that $L(e^{-x}) = (k * h)(x)$ with $h(u) = s(e^u)$ and $k(v) = -e^{-v} \ell'(e^{-v})$, and that $k \ge 0$ is integrable.
2. Show that $\hat k(\xi) = z \, \Gamma(1 + z) \, \zeta(1 + z)$ for $z = 2\pi i \xi \ne 0$, that $\hat k(0) = 1$, and that $\hat k$ has no zero. Start with $\operatorname{Re} z > 0$, integrate by parts, and use a geometric series.
3. Show that $L(w) - L(2w) = w \sum_{n \ge 1} \frac{n a_n}{e^{nw} + 1}$. Deduce that $\sum_{n \le t} (n a_n + C) = O(t)$ for $t \ge 1$.
4. Show that $s(y)$ is bounded, by a comparison of $s(t)$ with $L(\frac1t)$. Then finish the proof.
:::

::: exercise exr:taub-mobius-sum {level=3}
1. Show that $\sum_{n \ge 1} \mu(n) \frac{x^n}{1 - x^n} = x$ for $0 \le x < 1$.
2. Deduce from @exr:taub-lambert that $\sum_{n \ge 1} \frac{\mu(n)}{n}$ converges and that its sum is 0.
3. Deduce $M(x)/x \to 0$ from part 2. Which fact about $\zeta$ does this proof of @prop:taub-mobius use, and where?
:::

::: exercise exr:taub-other-shifts {level=3}
For $\theta > 0$ let $K_\theta(v) = 2k(v) - k(v - 1) - k(v - \theta)$, with $k$ from @eq:taub-prime-functions. In @sec:taub-prime we had $\theta = \sqrt2$.

1. Let $\theta$ be irrational. Show that $K_\theta \in L^1(\mathbb{R})$, that $h * K_\theta \to 1 + \theta$ and that $\hat K_\theta$ has no zero. So the proof of the prime number theorem works with $K_\theta$.
2. Let $\theta = \frac pq$ with integers $p, q \ge 1$. Find a bounded and slowly decreasing function $h_1$ such that $K_\theta * h_1 = 0$ and $h_1(x)$ has no limit.
3. Prove the prime number theorem with the two kernels $k(v) - k(v - 1)$ and $k(v) - k(v - \sqrt2)$. Each of them has a transform with zeros. Which form of Pitt's theorem do you need?
:::

::: exercise exr:taub-littlewood-best {level=4 source=littlewood1911}
Let $\varphi(n) > 0$ for $n \ge 1$, and let $\varphi(n) \to \infty$ as $n \to \infty$. Littlewood showed that the condition $n |a_n| \le \varphi(n)$ is not enough in @cor:taub-littlewood. Construct a series $\sum a_n$ with $n |a_n| \le \varphi(n)$ for all $n \ge 1$ that is Abel summable and does not converge.

1. Let $\Phi(n) = \frac12 \min \big( \inf_{m \ge n} \varphi(m), \, 1 + \ln n \big)$ for $n \ge 1$. Let $\omega \colon [0, \infty) \to \mathbb{R}$ have the values $\omega(\ln n) = \Phi(n)$ and be linear between these points. Show that $\omega$ is continuous, positive and nondecreasing, and that $\omega(u) \to \infty$.
2. Let $G(u) = \int_0^u \omega(v) \, dv$, let $s_0 = 1$ and $s_n = \cos G(\ln n)$ for $n \ge 1$, and let $a_0 = s_0$ and $a_n = s_n - s_{n-1}$. Show that $n |a_n| \le 2 \omega(\ln n) \le \varphi(n)$ for $n \ge 1$, and that $s_n$ does not converge.
3. Show that $\big| \int_x^y \cos G(u) \, du \big| \le \frac{2}{\omega(x)}$ for $0 \le x \le y$, with @prop:bv-second-mean-value.
4. Show that $\sum a_n$ is (C, 1) summable to 0. Why is this enough?
:::

::: exercise exr:taub-least-value {level=2 compute=true}
This exercise is about the least value of $|\hat K(\xi)|$ for $|\xi| \le 20$, with the formula @eq:taub-kernel-transform.

1. Compute $|\hat K|$ on the grid $0, 0.1, 0.2, \dots, 20$. What is the smallest value, and how far is it from the least value $5.0 \cdot 10^{-5}$? Then look at each local minimum on a finer grid and find the three deepest minima.
2. Show that $\big| |\hat K(\xi)| - |\hat K(\xi')| \big| \le 38 \, |\xi - \xi'|$. Use $|K| \le 2$ on $[0, \sqrt2]$ and @eq:taub-kernel-decay.
3. A program knows the value $|\hat K(\xi)|$ at one point. How far can it go to the right and still be sure that $|\hat K| \ge m$? Write a program that proves $|\hat K| \ge 4.99 \cdot 10^{-5}$ on $[-20, 20]$ in this way, up to rounding errors.
4. What is the least value for $|\xi| \le 30$?
:::

::: exercise exr:taub-lean {level=3 lean=true}
Prove @thm:taub-tauber-first in Lean for real numbers $a_n$. State the convergence of the power series with `Summable`, its sum with `∑'`, and the limit from the left with `𝓝[<] 1`. The proof needs Bernoulli's inequality `one_add_mul_le_pow`, the geometric series `hasSum_geometric_of_lt_one`, and the theorem `Filter.Tendsto.cesaro` on arithmetic means.
:::

## Talk about it

- A thermometer shows the mean of the temperature over the last hour. What must you know about the temperature before you can say anything about one single minute? Compare your answer with the two obstacles of @sec:taub-opening.
- The theorem of Hardy and Littlewood has a proof with polynomials and a proof with Fourier transforms. Explain to a friend which one you would use for a new method of summation, and why.
- In our proof of the prime number theorem we know that $\zeta$ has no zero on the line $\operatorname{Re} s = 1$, and we use no bound for its size. Which part of the proof does the rest of the work?
