---
title: Solutions
---

## Check yourself

::: answer chk:psum-examples
1. $\hat f(\xi) = \frac{4\pi}{4\pi^2 + 4\pi^2 \xi^2} = \frac{1}{\pi(1 + \xi^2)}$. The sums are $\sum_n e^{-2\pi|n|} = \coth \pi$ and $\sum_k \frac{1}{\pi(1 + k^2)}$, the first example with the sides exchanged.
2. Both are $\sum_n e^{-\pi n^2} = 1 + 2e^{-\pi} + 2e^{-4\pi} + \cdots = 1.086435$.
3. Only $n = 0$ lies in the interval, so the first sum is $1$. By @ex:ftr-four, $\hat f(k) = \frac{\sin \pi k}{\pi k} = 0$ for $k \ne 0$ and $\hat f(0) = 1$. The second sum is $1$ too.
:::

::: answer chk:psum-periodization
1. $f_{\mathrm{per}} = 3$ on $[0, \frac12)$, from $n = 0, 1, 2$, and $f_{\mathrm{per}} = 2$ on $[\frac12, 1)$. The mean is $\frac52 = \int f = \hat f(0)$.
2. By @prop:ftr-rules, $c_k(g_{\mathrm{per}}) = \hat g(k) = e^{-2\pi i k h} \hat f(k)$.
3. The right side is $\frac{1 - r}{1 + r}$ with $r = e^{-2\pi y} \to 0$, so the limit is $1$. The kernel $q_y$ has the integral $1$ and becomes flat, so its values at the points $\frac12 + n$ add up to nearly its integral.
:::

::: answer chk:psum-formula
1. $L^* = \frac12 \mathbb{Z}$ and $\operatorname{vol}(L) = 2$, so $\sum_n e^{-4\pi n^2} = \frac12 \sum_k e^{-\pi k^2/4}$. Both are $1.00001$.
2. $\sum_n f(n + \frac12) = \sum_k (-1)^k \hat f(k)$.
3. The right side is $1$ for every $x$. The left side is $1$ if $x$ is not an integer and $0$ if it is. So the formula holds exactly when $x \notin \mathbb{Z}$.
:::

::: answer chk:psum-theta
1. $\vartheta(4) = 1 + 2e^{-4\pi} = 1.000007$, and $\vartheta(\frac14) = \sqrt4 \, \vartheta(4) = 2.000014$.
2. Take $f(x) = t^{-1/2} e^{-\pi x^2/t}$ with $\hat f(\xi) = e^{-\pi t\xi^2}$, and $x = \frac12$.
3. The shift by $2i$ multiplies the $n$-th term by $e^{-2\pi i n^2} = 1$.
:::

::: answer chk:psum-zeta
1. The factor is $\frac{(1 + i) \cdot 2}{2}$, so $G(8) = (1 + i)\sqrt8 = 2\sqrt2 \, (1 + i)$. The squares modulo $8$ are $0, 1, 4, 1, 0, 1, 4, 1$, and $2 + 4e^{\pi i/4} + 2e^{\pi i} = 4e^{\pi i/4}$ is the same number.
2. $\vartheta(t)^2 = t^{-1} \vartheta(\frac1t)^2$, so the power is $t^{-1}$.
3. $|G(N)|^2 = \frac{2 \, |1 + i^{-N}|^2}{4} N$, and $|1 + i^{-N}|^2$ is $2, 4, 2, 0$ when $N$ is $1, 0, 3, 2$ modulo $4$.
:::

::: answer chk:psum-sampling
1. Here $\frac W2 = 3400$, so $W = 6800$ samples per second.
2. $7 - 10 = -3$, so the frequency $-3$.
3. The transform is the triangle $\Lambda$, which is $0$ exactly for $|\xi| \ge 1$. So the Nyquist rate is $2$. With $W = 2$ the samples are $\operatorname{sinc}(\frac n2)^2$, and $\int \operatorname{sinc}^4 = \frac12 \sum_n \operatorname{sinc}(\frac n2)^4 = \int \Lambda^2 = \frac23$. The value of the sum, $\frac43$, is also found in @exr:psum-zeta-four.
:::

::: answer chk:psum-link-c1
1. $c_5 = c_{-5} = \frac12$. Since $5 = 1 + 4$ and $-5 = -1 - 4$, $\tilde c_1 = \tilde c_{-1} = \frac12$, and $p(x) = \cos x$.
2. The left side is $a(0) + a(2) = 1 + 3 = 4$. On the right, $\hat a(0) = 10$ and $\hat a(2) = 1 - 2 + 3 - 4 = -2$, and $\frac12 (10 - 2) = 4$.
:::

## Solutions

::: solution exr:psum-exp
For $0 \le x \le 1$ the terms $n \ge 0$ add up to $\frac{e^{-x}}{1 - e^{-1}}$, and the terms $n \le -1$ are $e^{x - |n|}$ with the sum $\frac{e^{x-1}}{1 - e^{-1}}$. Multiply numerator and denominator by $e^{1/2}$: the total is $\frac{e^{1/2 - x} + e^{x - 1/2}}{e^{1/2} - e^{-1/2}} = \frac{\cosh(x - 1/2)}{\sinh(1/2)}$. Next, $\int_0^1 e^{-x} e^{-2\pi i k x} \, dx = \frac{1 - e^{-1}}{1 + 2\pi i k}$ and $\int_0^1 e^{x-1} e^{-2\pi i k x} \, dx = \frac{1 - e^{-1}}{1 - 2\pi i k}$. So $c_k(f_{\mathrm{per}}) = \frac{1}{1 + 2\pi i k} + \frac{1}{1 - 2\pi i k} = \frac{2}{1 + 4\pi^2 k^2}$, which is $\hat f(k)$ by @ex:ftr-four.
:::

::: solution exr:psum-dual-lattice
1. $\operatorname{vol}(L) = |1 \cdot 1 - 0 \cdot \frac12| = 1$. The basis $(1, -\frac12)$, $(0, 1)$ of $L^*$ has the products $(1, 0) \cdot (1, -\frac12) = 1$, $(\frac12, 1) \cdot (1, -\frac12) = 0$, $(1, 0) \cdot (0, 1) = 0$ and $(\frac12, 1) \cdot (0, 1) = 1$.
2. The turn $(x, y) \mapsto (-y, x)$ takes $(1, 0)$ to $(0, 1)$ and $(\frac12, 1)$ to $(-1, \frac12) = -(1, -\frac12)$. So it takes a basis of $L$ to a basis of $L^*$. By @thm:ftr-gaussian, $\hat f(\xi) = \frac1t e^{-\pi|\xi|^2/t}$, and a turn keeps lengths, so $\sum_{v \in L} e^{-\pi t|v|^2} = \frac1t \sum_{v \in L} e^{-\pi|v|^2/t}$.
:::

::: solution exr:psum-nyquist
The frequencies are $100$ and $150$ hertz, so the Nyquist rate is $300$. At $250$ samples per second the frequency $150$ is folded to $150 - 250 = -100$: at $t = \frac{n}{250}$, $\sin(300\pi t) = \sin(300\pi t - 2\pi n) = \sin(-200\pi t)$. So $\cos(200\pi t) - \sin(200\pi t)$ has the same samples. The two waves of the signal cannot be told apart any more.
:::

::: solution exr:psum-coth-a
1. $f(x) = \frac{1}{a^2 + x^2} = \frac{1}{a^2} \cdot \frac{1}{1 + (x/a)^2}$ has $\hat f(\xi) = \frac\pi a e^{-2\pi a|\xi|}$ by @prop:ftr-rules. Both functions satisfy @eq:psum-decay. The sum of $\hat f(k)$ is $\frac\pi a \cdot \frac{1 + e^{-2\pi a}}{1 - e^{-2\pi a}} = \frac\pi a \coth \pi a$.
2. $2 \sum_{n \ge 1} \frac{1}{a^2 + n^2} = \frac\pi a \coth \pi a - \frac{1}{a^2}$. From $\coth y = \frac1y + \frac y3 + O(y^3)$ the right side is $\frac{\pi^2}{3} + O(a^2)$. The left side increases to $2 \sum \frac{1}{n^2}$ as $a$ decreases to $0$. So $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

::: solution exr:psum-zeta-four
$g$ is $0$ outside $(-2, 2)$, so $\sum_n f(n) = 2 \sum_n g(2n) = 2g(0) = \frac43$, where $g(0) = \int \Lambda^2 = \frac23$. By @prop:ftr-rules, $\hat f(\xi) = \hat g(\frac\xi2) = \operatorname{sinc}(\frac\xi2)^4$. So $f$ satisfies @eq:psum-decay. At $k = 0$ this is $1$, at the other even $k$ it is $0$, and at odd $k$ it is $\frac{16}{\pi^4 k^4}$. The formula gives $\frac43 = 1 + \frac{32}{\pi^4} \sum_{k \text{ odd}, \, k > 0} \frac{1}{k^4}$, so the sum over odd $k$ is $\frac{\pi^4}{96}$. The even $k$ add $\frac{1}{16}$ of the whole sum. So $\sum \frac{1}{k^4} = \frac{16}{15} \cdot \frac{\pi^4}{96} = \frac{\pi^4}{90}$.
:::

::: solution exr:psum-fejer
$\operatorname{sinc}^2$ has the transform $\Lambda$, so $\hat f(\xi) = \Lambda(\frac\xi N)$. Both functions satisfy @eq:psum-decay, and @eq:psum-poisson is the claim. For $N = 1$ only $k = 0$ remains, and $\sum_n \frac{\sin^2 \pi(x + n)}{\pi^2 (x + n)^2} = 1$. Here $\sin^2 \pi(x + n) = \sin^2 \pi x$, which gives the formula. At $x = \frac12$ it reads $\sum_n \frac{4}{(2n + 1)^2} = \pi^2$, so $\sum_n \frac{1}{(2n + 1)^2} = \frac{\pi^2}{4}$.
:::

::: solution exr:psum-heat-small
1. In @eq:psum-heat at $\theta = \pi$ the numbers $\pi - 2\pi k$ are the odd multiples of $\pi$, each of $\pm(2k + 1)\pi$ once. For $t = 0.1$ the term $k = 0$ gives $2\sqrt{10\pi} \, e^{-5\pi^2/2} = 2.16 \cdot 10^{-10}$, and the next is smaller by the factor $e^{-20\pi^2}$.
2. The difference is the sum over $k \ne 0$, which is positive. For $|\theta| \le \pi$, $|\theta - 2\pi k| \ge (2|k| - 1)\pi$. So the sum is at most $2\sqrt{\pi/t} \, \sum_{k \ge 1} e^{-(2k-1)^2\pi^2/(4t)} = H_t(\pi)$.
3. The term $n = 0$ is $1$, so the partial sums are rounded with errors near $10^{-16}$. The result is near $2 \cdot 10^{-10}$, so at best six of its digits are correct.
:::

::: solution exr:psum-gauss-small
$G(3) = 1 + 2e^{2\pi i/3} = i\sqrt3$. For $p = 7$, $\overline\eta = \zeta^6 + \zeta^5 + \zeta^3$. So $\eta + \overline\eta = -1$, the sum of all powers $\zeta, \dots, \zeta^6$. In the product $\eta\overline\eta$ three of the nine terms are $1$ and the others are $\zeta, \dots, \zeta^6$ once each, so $\eta\overline\eta = 3 - 1 = 2$. So $\eta$ is a root of $X^2 + X + 2$, that is $\eta = \frac{-1 \pm i\sqrt7}{2}$. Now $\operatorname{Im} \eta = \sin \frac{2\pi}{7} + \sin \frac{4\pi}{7} - \sin \frac\pi7 > 0$, since $\sin \frac{2\pi}{7} > \sin \frac\pi7$. The sign is $+$. The squares $n^2$ modulo $7$ for $n = 1, \dots, 6$ are $1, 4, 2, 2, 4, 1$, so $G(7) = 1 + 2\eta = i\sqrt7$. Both agree with the proposition, since $3$ and $7$ are $3$ modulo $4$.
:::

::: solution exr:psum-sine-own
1. $f(\frac n\nu) = A \sin(2\pi n + \varphi) = A \sin \varphi$ for every $n$. The samples show a constant.
2. $f(\frac{n}{2\nu}) = (-1)^n A \sin \varphi$. The waves with $\varphi$ and $\pi - \varphi$ have the same samples, and they are different unless $\cos \varphi = 0$. For $\varphi = 0$ all samples are $0$.
3. $f(0) = A \sin \varphi$, and $f(\frac1W) = A \cos \varphi \, \sin \frac{2\pi\nu}{W} + A \sin \varphi \, \cos \frac{2\pi\nu}{W}$. Since $0 < \frac{2\pi\nu}{W} < \pi$, the factor $\sin \frac{2\pi\nu}{W}$ is not $0$, and we can solve for $A \cos \varphi$. Then $f(x) = A \cos \varphi \, \sin 2\pi\nu x + A \sin \varphi \, \cos 2\pi\nu x$.
:::

::: hint exr:psum-poisson-variation
1. There is a $y \in [n, n + 1]$ with $|f(y)| \le \int_n^{n+1} |f|$, and $|f(x) - f(y)| \le \int_n^{n+1} |f'|$. The bounds add up to $\lVert f \rVert_1 + \lVert f' \rVert_1$.
2. Write $f(b + n) - f(a + n)$ as the integral of $f'$, sum over $n$, and use @thm:fub-tonelli. The variation is at most $\lVert f' \rVert_1$.
3. $f_{\mathrm{per}}$ is continuous of bounded variation. Apply @thm:fejr-jordan at $x = 0$ to its real and imaginary parts.
:::

::: solution exr:psum-theta-hermite
1. By @eq:psum-poisson-zero, $\sum_n f(n) = \sum_k \hat f(k) = \lambda \sum_n f(n)$. Since $\lambda \ne 1$, the sum is $0$.
2. With $\lambda = -1$, $\sum_n n^2 e^{-\pi n^2} = \frac{1}{4\pi} \vartheta(1)$. The series of $\vartheta$ can be differentiated term by term, so $\vartheta'(1) = -\pi \sum_n n^2 e^{-\pi n^2} = -\frac14 \vartheta(1)$.
3. By @eq:psum-theta with $t = e^{2u}$, $\varphi(-u) = e^{-u/2} \vartheta(e^{-2u}) = e^{-u/2} e^u \vartheta(e^{2u}) = \varphi(u)$. So $0 = \varphi'(0) = \frac12 \vartheta(1) + 2\vartheta'(1)$.
:::

::: hint exr:psum-lattice-theta
1. Use @thm:psum-lattice for $e^{-\pi t|x|^2}$, and $\vartheta_{L^*}(\frac1t) \to 1$ as $t \to 0$.
2. $\operatorname{vol}(L) = 1$, since it equals $\operatorname{vol}(L^*)$. Extend part 1 to $\operatorname{Re} z > 0$ by @thm:cif-identity, with $(\sqrt z)^n$ for $t^{n/2}$. Then use $\vartheta_L(z + i) = \vartheta_L(z)$.
3. Let $z_1 = \frac{1}{z + i}$ and $z_2 = \frac{1}{z_1 + i}$. Three steps give $\vartheta_L(z) = P(z)^n \vartheta_L(z)$ with $P(z) = \sqrt{z + i} \sqrt{z_1 + i} \sqrt{z_2 + i}$. Check that $z z_1 z_2 = -i$, so $P^2 = i$. $P$ is continuous, so it is constant, and at $z = e^{-\pi i/6}$ it is $(e^{\pi i/12})^3 = e^{\pi i/4}$. Now take $z > 0$, where $\vartheta_L(z) > 0$. Do not take the fixed point: $\vartheta_L$ can be $0$ there.
:::

::: hint exr:psum-oversampling
1. The boxes are $\mathbf{1}$ on $[-\frac W2, \frac W2]$ and $\frac{1}{W-1}$ on $[-\frac{W-1}{2}, \frac{W-1}{2}]$.
2. The series $\frac1W \sum_n f(\frac nW) e_n$ is the extension of $\hat f$ with period $W$, by @eq:psum-band-series. It is $0$ for $\frac12 < |\xi| < W - \frac12$. So its product with $\hat\kappa$ is $\hat f$. Transform back term by term.
3. For $|n| > N \ge 2W|x|$ we have $|\kappa(x - \frac nW)| \le \frac{C}{n^2}$, but only $|\operatorname{sinc}(Wx - n)| \le \frac{C}{|n|}$. Use the Cauchy-Schwarz inequality and @eq:psum-sampling-energy.
:::

::: hint exr:psum-zeta-general
1. $\int_0^\infty f(nt) t^{s-1} \, dt = n^{-s} M_f(s)$. The sum and the integral change places by @thm:fub-tonelli and @thm:mct-dominated.
2. Since $f$ and $\hat f$ are even, $\sum_{n \ge 1} f(nt) = \frac1t \sum_{k \ge 1} \hat f(\frac kt) + \frac{\hat f(0)}{2t} - \frac{f(0)}{2}$. Put $t = \frac1u$ in the integral of the first term over $(0, 1)$.
3. The integral over $(1, \infty)$ is entire in $s$, so the formula holds for $\operatorname{Re} s > 0$, $s \ne 1$, by @thm:cif-identity. Its right side does not change when $f$ and $\hat f$ are exchanged and $s$ becomes $1 - s$. For the Gaussian, $M_f(s) = \frac12 \pi^{-s/2} \Gamma(\frac s2)$, and the result is $\Lambda(s) = \Lambda(1 - s)$.
:::

::: hint exr:psum-shannon
1. Take $W = 2F$. Shannon writes $f$ as an integral over the band and reads its samples as the Fourier coefficients of $\hat f$ there. This covers band-limited functions in $L^2$. It does not cover the wave $\sin 2\pi F x$.
2. The functions are $\sum_{n=1}^{2FT} a_n \operatorname{sinc}(2Fx - n)$ with any numbers $a_n$. Use @eq:psum-sampling-energy.
3. Let $f$ and $f'$ be $0$ at the points $\frac{2n}{W}$. The transform of $f'$ is $2\pi i \xi \hat f(\xi)$. Write both families of samples as Fourier coefficients on $[0, \frac W2]$, by adding the values at $\xi$ and $\xi - \frac W2$. So $\hat f(\xi) + \hat f(\xi - \frac W2) = 0$ and $\xi \hat f(\xi) + (\xi - \frac W2) \hat f(\xi - \frac W2) = 0$ for almost every $\xi \in [0, \frac W2]$. The determinant of this system is $-\frac W2$.
:::

::: hint exr:psum-jacobi
1. Use @eq:psum-poisson at $x = \frac12$, as in the check question of Section 7.4.
2. If $m + n$ is even, put $m = a + b$ and $n = a - b$, so $m^2 + n^2 = 2a^2 + 2b^2$. If it is odd, $a$ and $b$ are both in $\mathbb{Z} + \frac12$. For $\vartheta_2(t)^2$ one of $a$, $b$ is an integer and the other is in $\mathbb{Z} + \frac12$.
3. $\vartheta_3^4 - \vartheta_4^4$ is the product of the sum and the difference of the squares.
:::

::: solution exr:psum-theta-compute
The error of the first sum is $2 \sum_{n > N} e^{-\pi n^2 t}$, and that of the second is the same with $\frac1t$ and $N'$, times $t^{-1/2}$. The test `TestThetaTerms` of the package finds the smallest numbers:

| $t$ | $N$ | $N'$ | $\vartheta(t)$ |
| --- | --- | --- | --- |
| 0.01 | 26 | 0 | 10.0000000000 |
| 0.1 | 8 | 0 | 3.1622776602 |
| 1 | 2 | 2 | 1.0864348112 |

At $t = 0.01$ both sums give $\vartheta(t) = 10$ and $\sqrt t \, \vartheta(t) = 1$ to nine decimals, the first from $53$ terms and the second from one.
:::

::: solution exr:psum-lean
Write $\sqrt a$ as the power $a^{1/2}$ with `Real.sqrt_eq_rpow`, use the law, and cancel $\sqrt a \ne 0$.

```lean
import Mathlib

open Real

theorem sqrt_mul_tsum_exp {a : ℝ} (ha : 0 < a) :
    √a * ∑' n : ℤ, Real.exp (-π * a * (n : ℝ) ^ 2) =
      ∑' n : ℤ, Real.exp (-π / a * (n : ℝ) ^ 2) := by
  have h : √a ≠ 0 := (Real.sqrt_pos.2 ha).ne'
  rw [Real.tsum_exp_neg_mul_int_sq ha, ← Real.sqrt_eq_rpow, ← mul_assoc,
    mul_one_div_cancel h, one_mul]
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
