---
title: Solutions
---

## Check yourself

::: answer chk:asxp-opening
1. $s_4(0.05) = 1 - 0.05 + 0.005 - 0.00075 = 0.95425$. The error $S - s_4$ is positive and at most $4! \cdot 0.05^4 = 1.5 \cdot 10^{-4}$.
2. The quotient of the bounds for $N$ and $N - 1$ is $0.2 N$. It is 1 for $N = 5$. So $N = 4$ and $N = 5$ both give the smallest bound $0.0384$.
3. Positive. The sign is $(-1)^2$ by @eq:asxp-euler-remainder.
:::

::: answer chk:asxp-definition
1. The first one is a scale: it has no zeros, and the quotient of two consecutive functions is $\frac1x \to 0$. The second one has zeros for arbitrarily large $x$, so it is no scale.
2. $\frac{1}{x - 2} = \frac1x \cdot \frac{1}{1 - 2/x} \sim \frac1x + \frac{2}{x^2} + \frac{4}{x^3} + \cdots$. The function $e^{-\sqrt x}$ is beyond all orders and changes nothing.
3. By @eq:asxp-coefficients, $a_0$ is a limit of real numbers, and then $a_1, a_2, \dots$ are too, one after the other.
:::

::: answer chk:asxp-operations
1. $1 - 2x + (2 + 1 + 2) x^2 = 1 - 2x + 5x^2$.
2. $f(t) \sim t^{-2} - t^{-4} + t^{-6} - \cdots$, so $\frac\pi2 - \arctan x \sim \frac1x - \frac{1}{3x^3} + \frac{1}{5x^5} - \cdots$. This is $\arctan \frac1x$, and the series even converges for $x > 1$.
3. The proposition asks for an expansion that is uniform in all directions. For $\operatorname{Re} z < 0$ the function $e^{-z}$ is exponentially large.
:::

::: answer chk:asxp-borel-ritt
1. $F = 0$. The function $G(z) = e^{-z^{-1/3}}$ has the same expansion, because $|G(z)| \le e^{-|z|^{-1/3}/2}$ for $|\arg z| < \pi$.
2. All $b_n = \frac12$, so $F(z) = \frac{1 - e^{-z^{-1/3}/2}}{1 - z}$. The factor is $1 - e^{-z^{-1/3}/2}$, and it differs from 1 by a function beyond all orders.
3. For $|\arg z|$ close to $\pi$ the argument of $z^{-1/2}$ is close to $\pm \frac\pi2$. So $\operatorname{Re} z^{-1/2}$ is not at least a constant times $|z|^{-1/2}$, and $e^{-b z^{-1/2}}$ is not uniformly small.
:::

::: answer chk:asxp-watson
1. $\cos t = \sum \frac{(-1)^n}{(2n)!} t^{2n}$ gives $\lambda_n = 2n + 1$ and the terms $\frac{(-1)^n}{x^{2n+1}}$. This is the geometric series of $\frac{x}{x^2 + 1} = \frac1x \cdot \frac{1}{1 + x^{-2}}$. Here it converges for $x > 1$.
2. $e^{\sqrt t} = \sum \frac{t^{n/2}}{n!}$, so $\lambda_n = \frac n2 + 1$ and $a_n = \frac{1}{n!}$. The first terms are $\frac1x + \frac{\sqrt\pi}{2} x^{-3/2} + \frac{1}{2x^2}$.
3. It does not differ. The difference of the integrals is less than $\int_5^\infty e^{-xt} \, dt = \frac{e^{-5x}}{x}$.
:::

::: answer chk:asxp-loop
1. The poles are $\pm i$, so $\beta = \frac\pi2$, and $f$ is bounded for $|t| \ge 1$ in each smaller closed sector. The expansion holds for $|\operatorname{Arg} z| \le \pi - \delta$.
2. $f(t) = \sum (-1)^n t^{n-2}$, so $\lambda_n = n - 1$ and the terms are $\frac{(-1)^n x^{1-n}}{\Gamma(2 - n)}$. Only $n = 0$ and $n = 1$ are not 0, so $J(x) \sim x - 1$. The residues at 0 and $-1$ give $J(x) = x - 1 + e^{-x}$. The last term is beyond all orders.
3. The function $t^{\lambda_0 - 1} = t^{-3/2}$ is not integrable at 0, so the integral diverges.
:::

::: answer chk:asxp-ode
1. $\rho = -1$ and $a_k = -\frac{1}{2k} (-1 - k + 1)(-1 - k) \, a_{k-1} = -\frac{k + 1}{2} a_{k-1}$. So $a_1 = -1$ and $a_2 = \frac32$.
2. Here $\rho = 0$ and $a_k = -\frac{1}{2k} (k(k - 1) - 2) \, a_{k-1}$. So $a_1 = 1$ and $a_2 = 0$, and all later coefficients are 0. The sum is the exact solution $w_- = e^{-x} (1 + \frac1x)$.
3. The function $w_-$ is beyond all orders against $w_+$. So $w_+ + \alpha w_-$ has the same expansion as $w_+$.
:::

::: answer chk:asxp-stokes
1. $N = 25$ terms, and the bound is $\frac{e}{0.2} \, e^{-25} = 1.9 \cdot 10^{-10}$.
2. The two limits are conjugate, so the imaginary part is half of the jump divided by $i$. It is $-\frac{\pi}{0.2} \, e^{-5} = -0.1058$.
3. The modulus is $\frac{2\pi}r e^{\cos \theta / r}$. It tends to 0 exactly if $\cos \theta < 0$, that is for $\frac\pi2 < \theta < \frac{3\pi}2$ and for $\frac{5\pi}2 < \theta < 3\pi$.
:::

::: answer chk:asxp-roots
1. $x_{10} \approx 31.4159265 + 0.0318310 = 31.4477575$. The third term is $-4.3 \cdot 10^{-5}$.
2. The derivative of $\frac{1}{\tan x}$ is $-\frac{1}{\sin^2 x}$. At the root $\sin^2 x_k = \frac{1}{1 + x_k^2}$, so the derivative is $-(1 + x_k^2)$. Each step makes the error larger by this factor.
3. The logarithm of $W e^W = y$ is $\ln W + W = \ln y$. Since $1 \cdot e^1 = e$ and $2 \cdot e^2 = 2e^2$, $W(e) = 1$ and $W(2e^2) = 2$.
:::

::: answer chk:asxp-link-li
1. $\ln 10^{12} = 27.63$, so $n = 27$. The bound is $0.52$, and the term is $0.48$. This is small against $\operatorname{li}(10^{12}) = 3.8 \cdot 10^{10}$.
2. The two functions differ by the constant $1.045$, and this is $O(x/(\ln x)^{N+1})$ for every $N$. So both have the same expansion.
:::

## Solutions

::: solution exr:asxp-square-root
$\sqrt{x^2 + x} = x \big( 1 + \frac1x \big)^{1/2} \sim x + \frac12 - \frac{1}{8x} + \frac{1}{16 x^2} - \cdots$ by the binomial series. For $x = 10$ the first three terms give $\sqrt{110} \approx 10.4875$. The true value is $10.4880885$. The error is $5.9 \cdot 10^{-4}$, and the next term is $6.3 \cdot 10^{-4}$.
:::

::: solution exr:asxp-exponential
1. For each $N$ the quotient $e^{-x} / x^{-N} = x^N e^{-x}$ tends to 0. So with all $a_n = 0$ the error after $N$ terms is $O(x^{-N})$.
2. For example $\frac{x}{x - 1}$, $\frac{x}{x - 1} + e^{-x}$ and $\frac{x}{x - 1} + e^{-\sqrt x} \sin x$.
:::

::: solution exr:asxp-exponential-integral
1. One step is $\int_x^\infty e^{-t} t^{-n} \, dt = e^{-x} x^{-n} - n \int_x^\infty e^{-t} t^{-n-1} \, dt$. We start with $n = 1$ and use it $N$ times:
$$ E(x) = e^{-x} \sum_{n=0}^{N-1} \frac{(-1)^n n!}{x^{n+1}} + (-1)^N N! \int_x^\infty \frac{e^{-t}}{t^{N+1}} \, dt . $$
2. In the last integral $t^{-N-1} < x^{-N-1}$ for $t > x$. So the integral is less than $x^{-N-1} e^{-x}$.
3. The remainder has the sign $(-1)^N$. So $E(10)$ lies between the sums $4.14955 \cdot 10^{-6}$ with four terms and $4.16045 \cdot 10^{-6}$ with five terms. The true value is $4.15697 \cdot 10^{-6}$.
:::

::: solution exr:asxp-tan-x
Let $x_k = q - y$ with $0 < y < \frac\pi2$. Then $\tan x_k = \cot y$, so the equation is $\tan y = \frac{1}{q - y}$, that is $y = \arctan \frac{1}{q - y}$. All errors are for $q \to \infty$. First $y = O(\frac1q)$, because $q - y > q - \frac\pi2$. Then $\frac{1}{q - y} = \frac1q + O(q^{-3})$ and $y = \frac1q + O(q^{-3})$. The next step is
$$ \frac{1}{q - y} = \frac1q + \frac{y}{q^2} + O(q^{-5}) = \frac1q + \frac{1}{q^3} + O(q^{-5}) , \qquad y = \frac1q + \frac{1}{q^3} - \frac{1}{3q^3} + O(q^{-5}) . $$
For $k = 1$, $q = 4.712389$ and the three terms give $4.49381$. The exact root is $4.4934095$.
:::

::: solution exr:asxp-erfc
1. Substitute $v = \sqrt{x^2 + u}$ with $dv = \frac{du}{2 \sqrt{x^2 + u}}$. Then $\operatorname{erfc} x = \frac{1}{\sqrt\pi} \int_0^\infty \frac{e^{-x^2 - u}}{\sqrt{x^2 + u}} \, du$. Take out $\frac1x$.
2. As in @ex:asxp-watson, the error of the binomial series of $(1 + v)^{-1/2}$ after $N$ terms has the sign of the first omitted term, and it is smaller for every $v > 0$. We put $v = \frac{u}{x^2}$, multiply by $e^{-u}$ and integrate. The term $(-1)^n \frac{(1/2)_n}{n!} v^n$ becomes $(-1)^n (\frac12)_n x^{-2n}$, and the property of the error stays.
3. The quotient of the first omitted terms for $N$ and $N - 1$ terms is $\frac{N - 1/2}{x^2}$. At $x = 3$ it is less than 1 for $N \le 9$. So 9 terms are best by this rule. They give $0.9519006$ for the series, and the exact factor is $0.9518138$. So we get $\operatorname{erfc} 3 \approx 2.2093 \cdot 10^{-5}$ with a relative error of $9 \cdot 10^{-5}$.
:::

::: solution exr:asxp-derivative
1. Take $f(x) = e^{-x} \sin(e^{2x})$. Then $|f(x)| \le e^{-x}$, and $f'(x) = 2 e^x \cos(e^{2x}) - e^{-x} \sin(e^{2x})$ is unbounded.
2. We have $f(x) - f(x_0) = \int_{x_0}^x f' \, dt = b_0 x + b_1 \ln x + O(1)$, because $f'(t) - b_0 - \frac{b_1}t = O(t^{-2})$. The left side is bounded, so $b_0 = 0$ and then $b_1 = 0$. Now @prop:asxp-integration gives $a_0 - f(x) = \int_x^\infty f' \, dt \sim \sum_{n \ge 2} \frac{b_n}{n - 1} x^{1-n}$. By uniqueness $a_{n-1} = -\frac{b_n}{n - 1}$ for $n \ge 2$, and this is $b_{n+1} = -n a_n$ for $n \ge 1$.
:::

::: solution exr:asxp-log-laplace
1. $\ln(1 + t) = \sum_{n \ge 1} \frac{(-1)^{n-1}}{n} t^n$ near 0, and $\ln (1 + t) \le t$. Here $\lambda = n + 1$, so by Watson's lemma
$$ F(x) \sim \sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n} \cdot \frac{n!}{x^{n+1}} = \frac{1}{x^2} - \frac{1}{x^3} + \frac{2!}{x^4} - \frac{3!}{x^5} + \cdots . $$
2. By parts $F(x) = \frac1x \int_0^\infty \frac{e^{-xt}}{1 + t} \, dt$, and this integral is $\frac1x S(\frac1x)$ by @eq:asxp-integral-laplace. So @prop:asxp-euler-error holds: the error has the sign of the first omitted term, and it is smaller.
3. At $x = 10$ the bound is smallest for 9 and for 10 terms, and the sum of ten terms is $0.0091545632$. The error (sum minus value) is $-1.8 \cdot 10^{-6}$, since $F(10) = 0.0091563334$.
:::

::: solution exr:asxp-arctan-laplace
1. By @eq:asxp-geometric with $u = t^2$, the error of $\sum_{n<N} (-1)^n t^{2n}$ is $\frac{(-1)^N t^{2N}}{1 + t^2}$. Its modulus is at most $t^{2N}$. So the error after $N$ terms is at most $\int_0^\infty e^{-xt} t^{2N} \, dt = \frac{(2N)!}{x^{2N+1}}$.
2. The quotient of the bounds for $N$ and $N - 1$ is $\frac{2N(2N - 1)}{100}$. It is $0.9$ for $N = 5$ and $1.32$ for $N = 6$. So $N = 5$. The sum is $0.1 - 0.002 + 0.00024 - 0.000072 + 0.00004032 = 0.09820832$. The true value is $0.09819104$, so the error (sum minus value) is $1.7 \cdot 10^{-5}$. The bound is $3.6 \cdot 10^{-5}$.
3. Differentiation under the integral sign gives $G'' = \int_0^\infty e^{-xt} \frac{t^2}{1 + t^2} \, dt$, so $G'' + G = \int_0^\infty e^{-xt} \, dt = \frac1x$. Also $G' = -\int_0^\infty e^{-xt} \frac{t}{1 + t^2} \, dt$. By Watson's lemma $G \sim \sum g_n x^{-n}$, $G'$ and $G''$ all have expansions. By @exr:asxp-derivative, used twice, $G'' \sim \sum n(n + 1) g_n x^{-n-2}$. The coefficients of $x^{-1}$, $x^{-2}$ and $x^{-n-2}$ give $g_1 = 1$, $g_2 = 0$ and $g_{n+2} = -n(n + 1) g_n$. So $g_{2n+1} = (-1)^n (2n)!$, and the others are 0.
:::

::: solution exr:asxp-borel
Let $F$ be the function of @thm:asxp-borel-ritt for the coefficients $\frac{a_n}{n!}$. For $0 < x < 1$ it is real. In the variable $\zeta = \frac1z$ we may use @thm:asxp-differentiation. Since $\frac{d}{dz} = -\zeta^2 \frac{d}{d\zeta}$, it gives $F'(z) \sim \sum_{n \ge 1} \frac{a_n}{(n-1)!} z^{n-1}$ as $z \to 0$, uniformly in a smaller sector. By induction $F^{(m)}(z)$ has the expansion $\sum_{n \ge m} \frac{a_n}{(n - m)!} z^{n-m}$. In particular $F^{(m)}(x) \to a_m$ as $x \to 0+$.

Let $F_1$ be the function for the coefficients $(-1)^n \frac{a_n}{n!}$. Define $h(x) = F(x)$ on $(0, 1)$, $h(0) = a_0$ and $h(x) = F_1(-x)$ on $(-1, 0)$. Then $h$ is smooth for $x \ne 0$, and $h^{(m)}(x) \to a_m$ as $x \to 0$ from both sides, for all $m$. We show $h^{(m)}(0) = a_m$ by induction. For $m = 0$ this is the definition. If it holds for $m$, then $h^{(m)}$ is continuous at 0. By the mean value theorem $\frac{h^{(m)}(x) - h^{(m)}(0)}{x} = h^{(m+1)}(\xi)$ with $\xi$ between 0 and $x$. This tends to $a_{m+1}$. So $h$ is smooth on $(-1, 1)$.

Finally let $H$ be the smooth function of @exr:tay-bump with $H = 0$ on $(-\infty, 0]$ and $H = 1$ on $[1, \infty)$. The function $\chi(x) = H(3 - 4|x|)$ is 1 for $|x| \le \frac12$ and 0 for $|x| \ge \frac34$, and it is smooth. So $f = \chi h$, with the value 0 for $|x| \ge 1$, is smooth on $\mathbb{R}$, and it is equal to $h$ near 0.
:::

::: solution exr:asxp-liouville
1. We have $\frac{d\xi}{dx} = x^{1/2}$. So $w' = x^{1/4} W' - \frac14 x^{-5/4} W$, where $W'$ is the derivative by $\xi$, and
$$ w'' = x^{3/4} W'' + \Big( \frac14 - \frac14 \Big) x^{-3/4} W' + \frac{5}{16} x^{-9/4} W . $$
This must be $xw = x^{3/4} W$. So $W'' = \big( 1 - \frac{5}{16 x^3} \big) W$, and $x^3 = \frac94 \xi^2$ gives $\frac{5}{16 x^3} = \frac{5}{36 \xi^2}$.
2. In @thm:asxp-irregular $q_1 = 0$ and $q_2 = -\frac{5}{36}$. For $\kappa = -1$ @eq:asxp-ode-recurrence gives $a_1 = \frac{q_2}{2} = -\frac{5}{72}$ and $a_2 = -\frac14 (2 - q_2) a_1 = \frac{385}{10368}$. So one decaying solution is
$$ w(x) = x^{-1/4} e^{-\xi} \Big( 1 - \frac{5}{72 \xi} + \frac{385}{10368 \xi^2} + O(\xi^{-3}) \Big) , \qquad \xi = \tfrac23 x^{3/2} . $$
3. Let $t = -x > 0$. The equation is $\frac{d^2 w}{dt^2} = -tw$. With $\xi = \frac23 t^{3/2}$ and $w = t^{-1/4} W(\xi)$ the same calculation gives $W'' = \big( -1 - \frac{5}{36 \xi^2} \big) W$. By @cor:asxp-oscillating with $q_1 = 0$ the real solutions are $w = t^{-1/4} \big( A \cos(\xi + \phi) + O(\xi^{-1}) \big)$ with constants $A$ and $\phi$. They oscillate faster and faster, and the amplitude decreases slowly.
:::

::: solution exr:asxp-x-to-x
1. Let $v = \ln x > 0$. The logarithm of $x^x = y$ is $x \ln x = L$, that is $v e^v = L$. So $v = W(L)$, and $x = e^v = \frac{L}{v}$.
2. By @prop:asxp-lambert at the point $L$, $W(L) = \ell - m + O(\frac m\ell)$. So $\frac{\ell}{W(L)} = \frac{1}{1 - m/\ell + O(m/\ell^2)} = 1 + \frac m\ell + O \big( \frac{m^2}{\ell^2} \big)$, because $m \ge 1$ for large $y$.
3. $L = 23.0259$, $\ell = 3.13662$ and $m = 1.14315$. One term gives $7.341$, and two terms give $10.016$. The solution is $x = 10$.
:::

::: solution exr:asxp-gamma-quotient
1. For $|\operatorname{Im} t| < \pi$ the number $e^t - 1$ is real and $\le 0$ only if $t$ is real and $t \le 0$. So the principal power $(e^t - 1)^{s-1}$ is holomorphic in this strip without $(-\infty, 0]$. It is bounded as $\operatorname{Re} t \to -\infty$, so the integral converges for $x + a > 0$. First let $s > 0$. We move the path to the two sides of the negative axis. The small circle around 0 contributes at most a constant times $r^s \to 0$. For $t = -u$ on the upper side $e^t - 1 = (1 - e^{-u}) e^{i\pi}$, and on the lower side it is $(1 - e^{-u}) e^{-i\pi}$. So the right side is
$$ \frac{e^{-i\pi(s-1)} - e^{i\pi(s-1)}}{2\pi i} \int_0^\infty e^{-(x+a)u} (1 - e^{-u})^{s-1} \, du = \frac{\sin \pi s}{\pi} \cdot \frac{\Gamma(x + a) \Gamma(s)}{\Gamma(x + a + s)} . $$
The last integral is the beta function (@prop:gz-beta-gamma) after the substitution $v = e^{-u}$. By the reflection formula (@thm:gz-reflection) $\frac{\sin \pi s}{\pi} \Gamma(s) = \frac{1}{\Gamma(1 - s)}$, and $x + a + s = x + b$. For fixed $x + a > 0$ both sides of the claim are entire functions of $s$, so they agree for all $s$ (@thm:cif-identity).
2. The integrand is $e^{xt} f(t)$ with $f(t) = e^{at} (e^t - 1)^{s-1} = \sum c_n t^{n + s - 1}$ near 0, so $\lambda_n = n + s$. We take the path that comes in and leaves on the rays $\operatorname{Arg} t = \mp (\pi - \eta)$ for $|t| \le 1$, and then goes to $-\infty$ on two horizontal lines. The proof of @thm:asxp-loop works for this path: only the part with $|t| \ge T$ is different, and it is still exponentially small. The term number $n$ is $\frac{c_n x^{-n-s}}{\Gamma(1 - s - n)}$, and $\frac{\Gamma(1 - s)}{\Gamma(1 - s - n)} = (-s)(-s - 1) \cdots (-s - n + 1) = (-1)^n (s)_n$. Multiply by $\Gamma(1 - s)$.
3. $e^{at} \big( 1 + \frac t2 + \cdots \big)^{s-1}$ gives $c_1 = a + \frac{s - 1}{2} = \frac{a + b - 1}{2}$. So the quotient is $x^{-s} \big( 1 - \frac{s(a + b - 1)}{2x} + O(x^{-2}) \big)$. For $a = \frac13$ and $b = -\frac13$ we have $s = -\frac23$, and at $x = 10$ the bracket is $1 - \frac{1}{30} = 0.96667$. The exact factor is $0.96655$.
:::

::: solution exr:asxp-series-ends
1. Here $\rho = 0$, $q_2 = a$, and @eq:asxp-ode-recurrence is $a_k = \frac{k(k - 1) - a}{2 \kappa k} \, a_{k-1}$. The series ends exactly if $a = k(k - 1)$ for an integer $k \ge 1$. So $a \in \{0, 2, 6, 12, \dots\}$, the numbers $m(m + 1)$ with $m \ge 0$, and there are $m + 1$ terms. The finite sum is an exact solution, because all coefficients in @eq:asxp-compare agree.
2. For $a = 0$, $2$, $6$ the solutions $w_-$ are $e^{-x}$, $e^{-x} \big( 1 + \frac1x \big)$ and $e^{-x} \big( 1 + \frac3x + \frac{3}{x^2} \big)$.
3. In all other cases no $a_k$ is 0, and $\big| \frac{a_k x^{-k}}{a_{k-1} x^{1-k}} \big| = \frac{|k(k - 1) - a|}{2k |x|} \to \infty$. So the terms do not tend to 0.
:::

::: solution exr:asxp-half
With $x = \frac1N$, @eq:asxp-euler-remainder is $R_N(\frac1N) = \frac{(-1)^N}{N^N} \int_0^\infty t^N e^{-t} \, \frac{N}{N + t} \, dt$. We compare the last factor with its value $\frac12$ at $t = N$:
$$ \Big| \frac{N}{N + t} - \frac12 \Big| = \frac{|N - t|}{2 (N + t)} \le \frac{|t - N|}{2N} . $$
Since $\int_0^\infty t^{N+j} e^{-t} \, dt = (N + j)!$, the mean of $(t - N)^2$ with the weight $\frac{1}{N!} t^N e^{-t}$ is $(N + 1)(N + 2) - 2N(N + 1) + N^2 = N + 2$. By the inequality of Cauchy and Schwarz the mean of $|t - N|$ is at most $\sqrt{N + 2}$. So $R_N(\frac1N) = (-1)^N \frac{N!}{N^N} \big( \frac12 + \eta \big)$ with $|\eta| \le \frac{\sqrt{N + 2}}{2N}$, and $\eta_N = 2 \eta$.

So it is a good idea to add half of the first omitted term to the best partial sum. At $x = 0.1$ this gives $0.91545632 + 0.00018144 = 0.91563776$. The error is now $4.4 \cdot 10^{-6}$ in place of $-1.77 \cdot 10^{-4}$.
:::

::: solution exr:asxp-log-factor
1. Both sides of @eq:asxp-laplace-power are differentiable in $\lambda$. The derivative of the right side is $\Gamma'(\lambda) z^{-\lambda} - \Gamma(\lambda) z^{-\lambda} \operatorname{Log} z$. We may differentiate under the integral sign (@lem:gmfn-parameter), and $\frac{d}{d\lambda} t^{\lambda - 1} = t^{\lambda - 1} \ln t$.
2. The claim is
$$ \int_0^\infty e^{-zt} f(t) \, dt = \sum_{n=0}^{N-1} a_n z^{-\lambda_n} \big( \Gamma'(\lambda_n) - \Gamma(\lambda_n) \operatorname{Log} z \big) + O \big( |z|^{-\lambda_N} \ln |z| \big) . $$
The proof of @thm:asxp-watson stays the same except for the integral over $(0, T)$. With $p = |z| \sin \delta > 1$ and $u = pt$ it is at most
$$ K \int_0^\infty e^{-pt} t^{\lambda_N - 1} |\ln t| \, dt \le K p^{-\lambda_N} \int_0^\infty e^{-u} u^{\lambda_N - 1} (|\ln u| + \ln p) \, du . $$
3. Here $\lambda_n = n + 1$ and $a_n = (-1)^n$. With $\Gamma'(1) = -\gamma$ and $\Gamma'(2) = 1 - \gamma$ the two terms are $-\frac{\gamma + \operatorname{Log} z}{z} - \frac{1 - \gamma - \operatorname{Log} z}{z^2}$. At $z = 10$ they give $-0.28798 + 0.01880 = -0.26918$. The integral is $-0.27145$.
:::

::: solution exr:asxp-watson-unique
1. *An exponential bound.* Let $0 < A |z| \le 1$, and take $N = \lfloor \frac{1}{A|z|} \rfloor$. In the proof of @prop:asxp-euler-error we saw that $N! \, x^N \le e x^{-1/2} e^{-1/x}$ for $x = A|z|$. So $|f(z)| \le C e \, (A|z|)^{-1/2} e^{-1/(A|z|)}$. Let $b = \frac{1}{2A}$. The function $x^{-1/2} e^{-1/(2x)}$ is bounded, so $|f(z)| \le C' e^{-b/|z|}$ with a constant $C'$.

*A half-plane.* Let $R > \max(\frac1r, A)$. For $\operatorname{Re} w \ge 0$ let $G(w) = f \big( \frac{1}{w + R} \big)$. The point $w + R$ has a real part $\ge R$, so $G$ is holomorphic in a neighborhood of the closed half-plane, and $|G(w)| \le C' e^{-b|w + R|} \le C' e^{-b|w|}$.

*Phragmén and Lindelöf.* Let $0 < \theta < \pi$ and $\kappa = b / \cos \frac\theta2$. On the two rays $\arg w = \pm \frac\theta2$ the function $G(w) e^{\kappa w}$ is at most $C' e^{-b|w|} e^{\kappa |w| \cos(\theta/2)} = C'$. In the sector between them it is at most $C' e^{\kappa |w|}$. The opening of the sector is $\theta$, and $1 < \frac\pi\theta$. So @prop:uncp-phragmen-lindelof, after a rotation, gives $|G(w) e^{\kappa w}| \le C'$ in the whole sector. For real $u > 0$ this says $|G(u)| \le C' e^{-\kappa u}$. Now let $\theta \to \pi$. Then $\kappa \to \infty$, and $G(u) = 0$. By the identity theorem $f = 0$.

If two functions have the same coefficients and such bounds, then their difference satisfies the hypothesis with other constants $C$ and $A$. So it is 0. The proof uses only the points $\operatorname{Re} \frac1z \ge R$, and this is a disc that touches the imaginary axis at 0.

2. For $|\arg z| < \frac\pi2 - \delta$ we have $|e^{-1/z}| = e^{-\cos(\arg z)/|z|} \le e^{-\sin \delta / |z|}$. Since $e^u \ge \frac{u^N}{N!}$ for $u > 0$, this is at most $N! \, \big( \frac{|z|}{\sin \delta} \big)^N$ for every $N$. So the hypothesis holds with $C = 1$ and $A = \frac{1}{\sin \delta}$, and the function is not 0.
:::

::: solution exr:asxp-table
1. The package `examples/N23/asymptotics` has the terms as `Euler` and the integral as `S`.

| $N$ | $s_N(0.05)$ | $s_N(0.1)$ | $s_N(0.2)$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $1$ | $1$ |
| $2$ | $0.95$ | $0.9$ | $0.8$ |
| $5$ | $0.9544$ | $0.9164$ | $0.8704$ |
| $10$ | $0.9543706788$ | $0.9154563200$ | $0.7309926400$ |
| $15$ | $0.9543709324$ | $0.9161481144$ | $11.429$ |
| $20$ | $0.9543708985$ | $0.9076137084$ | $-5059.9$ |
| $25$ | $0.9543709303$ | $1.3551800935$ | $8.6 \cdot 10^6$ |

2. Substitute $t = \exp(u - e^{-u})$ in @eq:asxp-integral. The new integrand decays fast at both ends, and the trapezoidal rule with the step $\frac{1}{64}$ gives full accuracy. The values are $S(0.05) = 0.954370909919$, $S(0.1) = 0.915633339398$ and $S(0.2) = 0.852110881424$.
3. The best $N$ is 20, 10 and 5. The errors $s_N - S$ are $-1.15 \cdot 10^{-8}$, $-1.77 \cdot 10^{-4}$ and $1.83 \cdot 10^{-2}$. For $x = 0.05$ only $N = 1$ gives an error above one percent. For $x = 0.1$ these are $N = 1$, $N = 2$ and all $N$ from 21 to 25. For $x = 0.2$ it is every $N$.
:::

::: solution exr:asxp-lean
Induction on $N$. If $a_n = b_n$ for $n < N$, then the difference of the two hypotheses for $N + 1$ says that $(a_N - b_N) x^{-N} = O(x^{-N-1})$. We multiply by $x^N$. So the constant $a_N - b_N$ is $O(\frac1x)$, and it tends to 0.

```lean
import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Topology.Algebra.Order.Field

open Filter Asymptotics Finset

theorem expansion_unique (f : ℝ → ℝ) (a b : ℕ → ℝ)
    (ha : ∀ N, (fun x => f x - ∑ n ∈ range N, a n * x⁻¹ ^ n)
      =O[atTop] fun x => x⁻¹ ^ N)
    (hb : ∀ N, (fun x => f x - ∑ n ∈ range N, b n * x⁻¹ ^ n)
      =O[atTop] fun x => x⁻¹ ^ N) : a = b := by
  funext N
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    have hs (x : ℝ) : ∑ n ∈ range N, a n * x⁻¹ ^ n
        = ∑ n ∈ range N, b n * x⁻¹ ^ n :=
      sum_congr rfl fun n hn => by rw [ih n (mem_range.1 hn)]
    have h1 : (fun x : ℝ => (a N - b N) * x⁻¹ ^ N)
        =O[atTop] fun x => x⁻¹ ^ (N + 1) := by
      refine ((hb (N + 1)).sub (ha (N + 1))).congr_left fun x => ?_
      rw [sum_range_succ, sum_range_succ, hs x]
      ring
    have h2 : (fun _ : ℝ => a N - b N) =O[atTop] fun x : ℝ => x⁻¹ := by
      refine (h1.mul (isBigO_refl (fun x : ℝ => x ^ N) atTop)).congr' ?_ ?_
      · filter_upwards [eventually_gt_atTop 0] with x hx
        rw [mul_assoc, ← mul_pow, inv_mul_cancel₀ hx.ne', one_pow, mul_one]
      · filter_upwards [eventually_gt_atTop 0] with x hx
        rw [pow_succ', mul_assoc, ← mul_pow, inv_mul_cancel₀ hx.ne', one_pow,
          mul_one]
    have h3 := tendsto_const_nhds_iff.1 (h2.trans_tendsto tendsto_inv_atTop_zero)
    linarith
```
:::
