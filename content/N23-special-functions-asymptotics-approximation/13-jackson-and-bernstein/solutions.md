---
title: Solutions
---

## Check yourself

::: answer chk:jkbn-opening
1. The error is about $\frac{0.4}{\sqrt n}$. So $n$ is about $(0.4 / 0.001)^2 = 160000$.
2. For fixed $n$ the error is smaller near the ends if $f''$ is bounded there. At the ends it is 0, since $B_n f(0) = f(0)$ and $B_n f(1) = f(1)$.
:::

::: answer chk:jkbn-moduli
1. It is 0, because the second difference of a linear function is 0.
2. Three steps of length at most $0.1$ are enough, so $\omega(f, 0.25) \le 3 \cdot 0.02 = 0.06$. Part 2 of @prop:jkbn-moduli-rules gives $0.07$.
3. $|\sin t|$ is a Lipschitz function, so it is in the class. For $\sqrt{|\sin t|}$ the second difference at 0 is $2 \sqrt{|\sin h|}$. It is not $O(h)$, so the function is not in the class.
:::

::: answer chk:jkbn-jackson
1. The mean of $f$. The convolution of $f'$ and $B$ gives $f$ minus its mean.
2. $E_n^*(f) \le 2 \sqrt{\frac{\pi}{2(n+1)}}$, that is, the rate $n^{-1/2}$.
3. The triangle wave of part 3 has $\lVert f' \rVert = 1$ and the error $\frac{\pi}{2(n+1)}$ exactly.
:::

::: answer chk:jkbn-smooth
1. By @thm:jkbn-smooth with $r = 2$ we need $\frac{\pi}{2(n+1)} \le 10^{-2}$, so $n + 1 \ge 157.1$ and $n \ge 157$.
2. The derivative of order 4 is $120 |x|$. It is absolutely continuous, and its derivative is bounded. So $r \le 5$.
3. On the interval the derivative of a polynomial of degree $n$ has the degree $n - 1$, so each step has its own degree. In the periodic case the degree is the same in each step.
:::

::: answer chk:jkbn-inequalities
1. At most 30, by @thm:jkbn-bernstein.
2. Bernstein gives $|p'(0)| \le 10$ and Markov gives $100$.
3. Bernstein's bound tends to infinity there. The lemma uses it only at the zeros of $T_n$, and the largest zero is $\cos \frac{\pi}{2n} < 1$.
:::

::: answer chk:jkbn-inverse
1. $f$ is Hölder continuous with the exponent $\frac12$, so $\omega(f, \delta) \le C \sqrt\delta$. It is not Hölder continuous with a larger exponent, because then $E_n^*(f)$ would be smaller.
2. Here $r + \alpha = 2 + \frac12$. So $f$ has two continuous derivatives, and $f''$ is Hölder continuous with the exponent $\frac12$. It has no continuous third derivative, since otherwise $E_n^*(f)$ would be $O(n^{-3})$.
3. The terms $h \lVert P_k' \rVert$ for $k \le m$ are all of the size $h$. There are $m + 1$ of them, and $m$ is about $\log_2 \frac1h$. So the sum is not $O(h)$.
:::

::: answer chk:jkbn-analytic
1. The singularity is at $2$. The ellipse through it has $\frac12(\rho + \frac1\rho) = 2$, so $\rho = 2 + \sqrt3 = 3.732$. The function is holomorphic in $D_\rho$ for all $\rho \le 2 + \sqrt 3$.
2. By @thm:jkbn-analytic-converse $f$ has a holomorphic continuation to $D_3$. The point $1.5$ is inside, since $1.5 < \frac12 (3 + \frac13)$. So $f$ determines a value there, although it was given only on $[-1, 1]$.
3. The theorem is about $g(\theta) = f(\cos \theta)$ and not about $f$. Here $g$ is smoother than $f$.
:::

::: answer chk:jkbn-saturation
1. Only for constant functions, since $\frac{1}{n^2} = o(\frac1n)$.
2. The quotient of two powers of 3 is odd, so all $T_{3^k}$ with $k \ge m$ have the same sign at the points $x_j$. For powers of 2 we have $T_{2^k}(x_j) = 1$ at all points for $k > m$, and the signs do not alternate.
:::

::: answer chk:jkbn-absolute
1. $n$ is about $\frac{0.28}{0.001} = 280$.
2. $3 e^{-\sqrt n} \le 10^{-3}$ for $\sqrt n \ge \ln 3000 = 8.01$, so for $n \ge 65$. The best rational functions need less.
3. For odd $n$ we have $E_n(|x|) = E_{n-1}(|x|)$. The best polynomial of degree at most $n$ for an even function can be chosen even, so its degree is even.
:::

::: answer chk:jkbn-link
1. The values at $x \pm \frac{\pi}{2\sigma}$, for $k = 0$ and $k = -1$. The factors are $\pm \frac{4\sigma}{\pi^2}$.
2. $\sum_{k \in \mathbb{Z}} \frac{4\sigma}{\pi^2 (2k+1)^2} = \sigma = 2\pi R$.
:::

## Exercises

::: solution exr:jkbn-cubic
1. Let $X = x(1 - x)$ and $u_k = \frac kn - x$. The means of $u_k$, $u_k^2$ and $u_k^3$ with the weights $b_{n,k}(x)$ are $0$, $\frac Xn$ and $\frac{\mu_3}{n^3} = \frac{X(1 - 2x)}{n^2}$, by the proof of @thm:jkbn-voronovskaya. From $(x + u_k)^3 = x^3 + 3x^2 u_k + 3x u_k^2 + u_k^3$ we get
$$ B_n f(x) = x^3 + \frac{3x^2 (1 - x)}{n} + \frac{x(1 - x)(1 - 2x)}{n^2} . $$
2. $n(B_n f(x) - f(x)) \to 3x^2 (1 - x)$, and $\frac{x(1 - x)}{2} \cdot 6x$ is the same.
:::

::: solution exr:jkbn-second-moduli
For $x^2$ the second difference is $(x + h)^2 - 2x^2 + (x - h)^2 = 2h^2$. So $\omega_2(f, \delta) = 2\delta^2$.

For $\sqrt x$ and fixed $h$, let $D(x) = 2\sqrt x - \sqrt{x + h} - \sqrt{x - h}$ with $h \le x \le 1 - h$. This is $\int_0^h \int_{-s}^{s} \frac14 (x + t)^{-3/2} \, dt \, ds$. It is positive and decreases in $x$. So the largest value is $D(h) = (2 - \sqrt2) \sqrt h$, and $\omega_2(f, \delta) = (2 - \sqrt2) \sqrt\delta$.
:::

::: solution exr:jkbn-sine-bounds
1. From $\sin a = \sin(a - b) \cos b + \cos(a - b) \sin b$ we get $|\sin a| \le |\sin(a - b)| + |\sin b|$. The same holds with $a$ and $b$ exchanged. So $\big| |\sin a| - |\sin b| \big| \le |\sin(a - b)| \le \sin \delta$ for $|a - b| \le \delta \le \frac\pi2$. Equality holds for $a = \delta$ and $b = 0$.
2. Let $q = \frac{\pi}{10} = 0.314159$. Jackson gives $2 \sin q = 0.618034$, and Favard gives $q = 0.314159$, because $\lVert f' \rVert = 1$. For all $n$ we have $q = \frac{\pi}{2(n+1)} \le \frac\pi2$, so $2 \sin q \ge 2 \cdot \frac{2q}{\pi} > q$. So Favard is always better here. The true value is smaller than Favard's bound by a factor between 4 and 5.
:::

::: solution exr:jkbn-general-interval
1. Let $x = \frac{a + b}{2} + \frac{b - a}{2} y$ and $P(y) = p(x)$. Then $p'(x) = \frac{2}{b - a} P'(y)$. The bound of Markov is $|P'(y)| \le n^2 M$. The bound of Bernstein is $|P'(y)| \le \frac{nM}{\sqrt{1 - y^2}}$, and $1 - y^2 = \frac{4(x - a)(b - x)}{(b - a)^2}$.
2. $|p'(0)| \le \frac{2 \cdot 9 \cdot 2}{4} = 9$, and $|p'(2)| \le \frac{3 \cdot 2}{\sqrt{2 \cdot 2}} = 3$.
:::

::: solution exr:jkbn-convex
1. From $b_{n,k}' = n(b_{n-1,k-1} - b_{n-1,k})$ (with $b_{n-1,-1} = b_{n-1,n} = 0$) we get
$$ (B_n f)'(x) = n \sum_{k=0}^{n-1} \Big( f \Big( \frac{k+1}{n} \Big) - f \Big( \frac kn \Big) \Big) b_{n-1,k}(x) , $$
and in the same way
$$ (B_n f)''(x) = n(n-1) \sum_{k=0}^{n-2} \Big( f \Big( \frac{k+2}{n} \Big) - 2 f \Big( \frac{k+1}{n} \Big) + f \Big( \frac kn \Big) \Big) b_{n-2,k}(x) . $$
For convex $f$ all second differences are at least 0. So $(B_n f)'' \ge 0$ on $[0, 1]$.
2. Let $g = B_n f - f$. On $[0, \frac12]$ the function $f$ is linear with the slope $-1$, so $g$ is convex there. Moreover $g(0) = 0$, and $g'(0) = n(f(\frac1n) - f(0)) + 1 = 0$. So $g$ does not decrease on $[0, \frac12]$. By symmetry $g(1 - x) = g(x)$. So the largest value is $g(\frac12)$.

   Again by symmetry, $g(\frac12) = 2 \cdot 2^{-n} \sum_{k < n/2} (\frac12 - \frac kn) \binom nk$. With $\binom nk = \binom{n-1}{k} + \binom{n-1}{k-1}$ and $\frac kn \binom nk = \binom{n-1}{k-1}$ a term is $\frac12 \big( \binom{n-1}{k} - \binom{n-1}{k-1} \big)$. The sum is $\frac12 \binom{n-1}{n/2 - 1} = \frac14 \binom{n}{n/2}$. So $g(\frac12) = 2^{-n-1} \binom{n}{n/2}$.
:::

::: solution exr:jkbn-second-zero
*On $[a, b]$.* Let $L$ be the linear function with $L(a) = f(a)$ and $L(b) = f(b)$, and let $g = f - L$. Then $g(a) = g(b) = 0$, and all second differences of $g$ are 0. Suppose that $m = \max g > 0$, and let $x$ be the smallest point with $g(x) = m$. It is inside $(a, b)$. For small $h > 0$ we have $g(x - h) + g(x + h) = 2m$, and both values are at most $m$. So $g(x - h) = m$, a contradiction to the choice of $x$. In the same way $\min g < 0$ is impossible. So $g = 0$.

*On the circle.* By the first part $f$ is linear on each interval. A linear function with a period is constant.
:::

::: solution exr:jkbn-x-log
For $0 < x \le 1$ the quotient $\frac{f(x) - f(0)}{x} = \ln x$ is not bounded. So $f$ is not a Lipschitz function.

For $h \ge \frac14$ we have $\omega_2(f, h) \le 4 \lVert f \rVert \le 16 \lVert f \rVert h$. Let $0 < h < \frac14$ and $|x| \le \pi$.

*Near 0.* Let $|x| \le 2h$ and $x = hu$. Then $x$ and $x \pm h$ are in $[-1, 1]$. With $\varphi(u) = u \ln |u|$ we have $f(hu) = h \varphi(u) + u h \ln h$. The last term is linear in $u$, so its second difference is 0. Hence the second difference of $f$ is $h(\varphi(u + 1) - 2 \varphi(u) + \varphi(u - 1))$ with $|u| \le 2$. It is at most $4h \max_{|v| \le 3} |\varphi(v)|$.

*Away from 0.* Let $|x| > 2h$. The points between $x - h$ and $x + h$ have a distance of at least $\frac{|x|}{2}$ from 0, and they are in $[-\pi - \frac14, \pi + \frac14]$. On this interval $|f''(y)| \le \frac{C}{|y|}$ for some $C$: near 0 we have $f''(y) = \frac1y$, and on the rest $f''$ is bounded. So the second difference is at most $h^2 \cdot \frac{2C}{|x|} \le Ch$.
:::

::: solution exr:jkbn-quarter
Let $g(\theta) = f(\cos \theta) = 2^{1/4} |\sin \frac\theta2|^{1/2}$. Since $|\sqrt a - \sqrt b| \le \sqrt{|a - b|}$ for $a, b \ge 0$, we have $|g(\theta) - g(\theta')| \le 2^{1/4} \big| \frac{\theta - \theta'}{2} \big|^{1/2}$. So $g$ is Hölder continuous with the exponent $\frac12$, and $E_n(f) = E_n^*(g) = O(n^{-1/2})$ by @thm:jkbn-inverse.

Suppose that $E_n(f) = O(n^{-\alpha})$ with $\frac12 < \alpha < 1$; this is enough. Then $g$ is Hölder continuous with the exponent $\alpha$ by the same theorem. But $g(\theta) - g(0)$ has the size $\theta^{1/2}$ near 0, a contradiction.

On $[-1, 1]$ the Hölder exponent of $f$ is only $\frac14$, and part 2 of @cor:jkbn-jackson-interval gives the rate $n^{-1/4}$.
:::

::: solution exr:jkbn-jackson-kernel
1. By @prop:fejr-fejer-formula $\big( \frac{\sin(nt/2)}{\sin(t/2)} \big)^2 = n F_{n-1}(t)$, a trigonometric polynomial of degree $n - 1$. So $J_n = c_n n^2 F_{n-1}^2$ has the degree $2n - 2$. By Parseval's formula the mean of $F_{n-1}^2$ is
$$ \sum_{|l| < n} \Big( 1 - \frac{|l|}{n} \Big)^2 = 1 + \frac{2}{n^2} \sum_{j=1}^{n-1} j^2 = 1 + \frac{(n-1)(2n-1)}{3n} = \frac{2n^2 + 1}{3n} . $$
So the mean of $J_n$ is $c_n n^2 \cdot \frac{2n^2 + 1}{3n} = 1$.
2. The example shows $\int_{-\pi}^{\pi} |t| F_{n-1}^2 \, dt \le 2\pi^2$. Its proof works for each $n$ in place of $M$. So the mean is at most $c_n n^2 \cdot \pi = \frac{3\pi n}{2n^2 + 1} \le \frac{3\pi}{2n}$.
3. By part 2 of @prop:jkbn-moduli-rules $|f(x) - f(x - t)| \le (1 + n|t|) \, \omega(f, \frac1n)$. We multiply by $J_n(t) \ge 0$ and take the mean.
4. $J_n$ is even, so $J_n * \cos$ is $\cos$ times the mean of $J_n(t) \cos t$. The error is the mean of $(1 - \cos t) J_n(t)$, and $1 - \cos t = 2 \sin^2 \frac t2$. So
$$ (1 - \cos t) J_n(t) = 2 c_n \, \frac{\sin^4 (nt/2)}{\sin^2 (t/2)} \le 2 c_n \, n F_{n-1}(t) , $$
and the mean is at most $2 c_n n = \frac{6}{2n^2 + 1}$. The means of Fejér have the error $\frac{1}{n+1}$ for $\cos t$. So Jackson's kernel is better for smooth functions, and it is not saturated with the order $\frac1n$.
:::

::: solution exr:jkbn-square-mean
Let $T(t) = \sum_{|k| \le n} c_k e^{ikt}$. By Parseval's formula $\lVert T' \rVert_2^2 = \sum k^2 |c_k|^2 \le n^2 \sum |c_k|^2 = n^2 \lVert T \rVert_2^2$. Equality holds if and only if $c_k = 0$ for all $|k| < n$, that is, for $T(t) = c_n e^{int} + c_{-n} e^{-int}$.
:::

::: solution exr:jkbn-net
1. Let $|p(x_0)| = \lVert p \rVert$, and let $s \in S$ with $|x_0 - s| \le \frac{1}{2n^2}$. By @thm:jkbn-markov
$$ |p(x_0) - p(s)| \le n^2 \lVert p \rVert \cdot \frac{1}{2n^2} = \tfrac12 \lVert p \rVert . $$
So $|p(s)| \ge \frac12 \lVert p \rVert$.
2. Let $T(\theta) = p(\cos \theta)$ and $|T(\theta_0)| = \lVert p \rVert$ with $0 \le \theta_0 \le \pi$. There is a $j$ with $|\theta_0 - \frac{j\pi}{N}| \le \frac{\pi}{2N} \le \frac{1}{2n}$. By @thm:jkbn-bernstein $|T(\theta_0) - T(\frac{j\pi}{N})| \le n \lVert p \rVert \cdot \frac{1}{2n}$, and the claim follows as before.

   For $n = 100$ part 1 needs steps of at most $\frac{1}{n^2} = 10^{-4}$, so about 20000 points. Part 2 needs $N = 315$, so 316 points. The points $\cos \frac{j\pi}{N}$ are dense near the ends, where the derivative can be large.
:::

::: solution exr:jkbn-entire
1. Let $\rho = \frac{2n}{\sigma} \ge 2$. In $D_\rho$ we have $|z| \le \frac12 (\rho + \frac1\rho)$, so $|f| \le M$ with $M = A e^{\sigma\rho/2} e^{\sigma/(2\rho)}$. Here $\frac{\sigma\rho}{2} = n$ and $\frac{\sigma}{2\rho} \le \frac\sigma4$. Since $\rho - 1 \ge 1$, @thm:jkbn-analytic gives
$$ E_n(f) \le 2M \rho^{-n} \le 2A e^{\sigma/4} \, e^n \Big( \frac{\sigma}{2n} \Big)^n . $$
2. If $f$ is holomorphic on $\mathbb{C}$, then it is bounded on each $D_\rho$. So $\limsup E_n(f)^{1/n} \le \frac1\rho$ for each $\rho > 1$, and the limit is 0. Conversely let $E_n(f)^{1/n} \to 0$. By @thm:jkbn-analytic-converse there is a holomorphic continuation to $D_\rho$ for each $\rho$. They agree on $[-1, 1]$, so by the identity theorem they agree on the common sets. The sets $D_\rho$ cover the plane.
:::

::: solution exr:jkbn-equality
We may take $T'(t_0) = n$, with $-T$ in place of $T$ if necessary. In @eq:jkbn-riesz for $t = t_0$ the numbers $(-1)^{k+1} T(t_0 + t_k)$ are at most 1, and their sum with the positive weights $w_k$ is $n = \sum w_k$. So $T(t_0 + t_k) = (-1)^{k+1} = \sin n t_k$ for all $k$.

Let $D(t) = T(t_0 + t) - \sin nt$. It is 0 at $t_1, \dots, t_{2n}$. At these points $T(t_0 + t)$ has the value $\pm 1$ and so a maximum or a minimum, because $\lVert T \rVert = 1$. So its derivative is 0 there, and the derivative of $\sin nt$ is $n \cos n t_k = 0$ too. So $D$ has $2n$ double zeros in $[0, 2\pi)$, that is, $4n$ zeros with multiplicity. A function of $\mathcal{T}_n$ that is not 0 has at most $2n$. So $D = 0$.
:::

::: solution exr:jkbn-dini-lipschitz
1. Let $T \in \mathcal{T}_n$ be a best approximation of $f$. Then $S_n T = T$, so $S_n f - f = S_n(f - T) - (f - T)$. Moreover $\lVert S_n g \rVert \le L_n \lVert g \rVert$ for each continuous $g$.
2. By @eq:fejr-lebesgue-bounds $L_n \le 1 + \ln(\pi(n + \frac12))$ for $n \ge 1$. Let $\delta = \frac{\pi}{2(n+1)}$. By @thm:jkbn-jackson $\lVert S_n f - f \rVert \le 2(1 + L_n) \, \omega(f, \delta)$. Here $1 + L_n \le 2 + \ln(\pi(n + 1)) = 2 + \ln \frac{\pi^2}{2} + \ln \frac1\delta$. So the right side tends to 0 if $\omega(f, \delta) \ln \frac1\delta \to 0$.
:::

::: solution exr:jkbn-absolute-convergence
1. There are $2 \cdot 2^j$ numbers $k$ in the sum. Let $T$ be a best approximation of $f$ in $\mathcal{T}_{2^j}$. For $|k| > 2^j$ the coefficient of $f$ is that of $f - T$. By the inequality of Cauchy and Schwarz and by Parseval's formula the sum is at most
$$ (2^{j+1})^{1/2} \Big( \sum_{|k| > 2^j} |\hat f(k)|^2 \Big)^{1/2} \le 2^{(j+1)/2} \Big( \frac{1}{2\pi} \int_0^{2\pi} |f - T|^2 \Big)^{1/2} \le 2^{(j+1)/2} E_{2^j}^*(f) . $$
2. For $j \ge 1$ and $2^{j-1} < n \le 2^j$ we have $n^{-1/2} E_n^*(f) \ge 2^{-j/2} E_{2^j}^*(f)$. There are $2^{j-1}$ such $n$. So
$$ \sum_{2^{j-1} < n \le 2^j} n^{-1/2} E_n^*(f) \ge \tfrac12 \, 2^{j/2} E_{2^j}^*(f) , $$
and $\sum_j 2^{j/2} E_{2^j}^*(f) < \infty$. With part 1 this gives $\sum_k |\hat f(k)| < \infty$.
3. The condition is $\sum_j 2^{j/2} \omega(f, 2^{-j}) < \infty$. For $2^j \le n < 2^{j+1}$ we have $\frac{\pi}{2(n+1)} \le 2 \cdot 2^{-j}$. So @thm:jkbn-jackson gives $E_n^*(f) \le 4 \, \omega(f, 2^{-j})$. The $2^j$ terms with these $n$ add up to at most $2^j \cdot 2^{-j/2} \cdot 4 \, \omega(f, 2^{-j})$, and the sum over $j$ is finite.
:::

::: solution exr:jkbn-bernstein-saturation
Suppose that $f$ is not linear. Let $L$ be the linear function with $L(0) = f(0)$ and $L(1) = f(1)$. Since $B_n L = L$, the function $g = f - L$ has the same property as $f$. It is not 0, and $g(0) = g(1) = 0$. If necessary we take $-g$, so that $g$ is positive somewhere.

*The parabola.* For small $\varepsilon > 0$ the function $g(x) - \varepsilon x(1 - x)$ is still positive somewhere. Let $m > 0$ be its maximum, at the point $y$. It is 0 at the ends, so $0 < y < 1$. With $q(x) = m + \varepsilon x(1 - x)$ we have $g \le q$ on $[0, 1]$ and $g(y) = q(y)$.

*The Bernstein polynomials.* The weights $b_{n,k}(y)$ are not negative, so $B_n g(y) \le B_n q(y)$. By @lem:fs-bernstein-moments the Bernstein polynomial of $x(1 - x)$ is $(1 - \frac1n) x(1 - x)$. So $B_n q(y) = q(y) - \frac{\varepsilon}{n} y(1 - y)$, and
$$ n \big( B_n g(y) - g(y) \big) \le - \varepsilon \, y(1 - y) < 0 \qquad \text{for all } n \ge 1 . $$
So $n(B_n g - g)$ does not tend to 0 at $y$, a contradiction.
:::

::: solution exr:jkbn-sine-compute
1. The Go package of the chapter gives the following values. For odd $n > 1$ the value is that of $n - 1$, and $E_0^* = E_1^* = \frac12$.

   | $n$ | $E_n^*$ | $n$ | $E_n^*$ |
   | --- | --- | --- | --- |
   | $2$ | $0.1250000$ | $12$ | $0.0232473$ |
   | $4$ | $0.0676209$ | $14$ | $0.0199488$ |
   | $6$ | $0.0459291$ | $16$ | $0.0174681$ |
   | $8$ | $0.0346897$ | $18$ | $0.0155350$ |
   | $10$ | $0.0278451$ | $20$ | $0.0139866$ |

2. These are the numbers $E_n(|x|)$. By part 1 of @cor:jkbn-jackson-interval $E_n(|x|) = E_n^*(|\cos \theta|)$, and a shift by $\frac\pi2$ maps $\mathcal{T}_n$ to itself and $|\cos \theta|$ to $|\sin \theta|$. Since $|\sin t|$ has the period $\pi$, the function of $\mathcal{T}_n$ can be taken with even frequencies only. So odd $n$ bring nothing new.
:::

::: solution exr:jkbn-lean
Each term of the sum is a product of numbers that are not negative.

```lean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Positivity

theorem bernstein_nonneg {f : ℝ → ℝ} {n : ℕ} {x : ℝ}
    (hf : ∀ y ∈ Set.Icc (0 : ℝ) 1, 0 ≤ f y) (hx : x ∈ Set.Icc (0 : ℝ) 1) :
    0 ≤ ∑ k ∈ Finset.range (n + 1),
      f (k / n) * (n.choose k * x ^ k * (1 - x) ^ (n - k)) := by
  refine Finset.sum_nonneg fun k hk => ?_
  have hkn : k ≤ n := Nat.lt_succ_iff.1 (Finset.mem_range.1 hk)
  refine mul_nonneg (hf _ ⟨by positivity, ?_⟩) ?_
  · exact div_le_one_of_le₀ (by exact_mod_cast hkn) (by positivity)
  · have h0 : 0 ≤ x := hx.1
    have h1 : 0 ≤ 1 - x := sub_nonneg.2 hx.2
    positivity
```
:::
