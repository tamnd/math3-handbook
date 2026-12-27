---
title: Solutions
---

## Check yourself

::: answer chk:lopc-opening
1. For $e^{3t}$ both numbers are 3. For $e^{-t^2}$ both are $-\infty$, because $e^{-t^2 - st}$ is integrable for each $s$. For $e^{t^2}$ both are $\infty$: for real $s$ the integrand $e^{t^2 - st}$ tends to $\infty$, so the integral converges at no real $s$, and then at no complex $s$ by @thm:lopc-abscissa.
2. At 3, because $3 > 2$. The points $2$ and $1 + 5i$ have a real part that is not larger than that of $s_0$, and we know nothing there.
3. It is $F(s) = s \int_0^\infty e^{-st} \Phi(t) \, dt$ with $\Phi(t) = \int_0^t \frac{\sin u}{u} \, du$. Since $\Phi$ is bounded with the limit $\frac\pi2$, $F(s)$ is a mean of $\Phi$ with a density that moves to large $t$. So $F(s) \to \frac\pi2$ as $s \to 0+$. This is also the value $F(0)$.
:::

::: answer chk:lopc-uniqueness
1. Yes. We apply the theorem to $f - g$ with $\ell = 2$ and $s_0 = 2$. The transform of $f - g$ converges at 2 by @thm:lopc-abscissa, and it is 0 at $4, 6, 8, \dots$
2. No. This function is 0 at $1, 2, 3, \dots$ and it is not 0 everywhere. A transform that converges for $s > 0$ and is 0 at these points is 0.
3. The function $\Phi$ is made with $s_0$. The proof needs that $\Phi(t)$ is bounded and has a limit as $t \to \infty$, so that the function on $[0, 1]$ is continuous at 0. If the transform converges only at $s_0 + \ell$, one can take this point in the place of $s_0$, and the theorem holds again. So the hypothesis is no loss.
:::

::: answer chk:lopc-rules
1. The factor $e^{-t}$ shifts $s$, and the factor $t$ gives $-\frac{d}{ds}$. So the transform is $-\frac{d}{ds} \big( (s + 1)^2 + 1 \big)^{-1/2} = (s + 1) \big( (s + 1)^2 + 1 \big)^{-3/2}$.
2. $(f * f)(t)$ is the length of the set of $u \in [0, 1)$ with $t - u \in [0, 1)$. This is $t$ for $0 \le t \le 1$, $2 - t$ for $1 \le t \le 2$ and 0 for $t \ge 2$. The transform is $\big( \frac{1 - e^{-s}}{s} \big)^2$.
3. Let $F$ be a transform that converges for a real $s_0 > 0$. By @eq:lopc-by-parts $F(s) = w \, \mathcal{L}\Phi(w)$ with $w = s - s_0$. The function $\Phi$ is continuous with $\Phi(0) = 0$, so part 2 of @prop:lopc-limits gives $F(s) \to 0$ as $s \to +\infty$. But $\frac{s}{s + 1} \to 1$.
:::

::: answer chk:lopc-inversion
1. The limit is 0 at $t = -1$, $\frac12$ at $t = 0$, $1$ at $t = \frac12$ and $\frac12$ at $t = 1$.
2. We take $c > 0$. At $s = -1$ the residue of $\frac{e^{st}}{s^2 (s + 1)}$ is $e^{-t}$. At 0 the residue is the coefficient of $s$ in $e^{st} (1 + s)^{-1}$, and this is $t - 1$. So $f(t) = e^{-t} + t - 1$.
3. For $t < 0$ the factor $e^{st}$ grows to the left. To the right it decays, and there $F$ is holomorphic. If $F$ tends to 0 on large arcs on the right, we get 0. This agrees with $f(t) = 0$ for $t < 0$.
:::

::: answer chk:lopc-post-widder
1. By @eq:lopc-widder-moments with $j = 1$, $L_n f(t) = t \, \frac{n + 1}{n} = t + \frac tn$. The first term of the error in @eq:lopc-widder-error is $\frac1n (t \cdot 1 + 0) = \frac tn$, and here it is the whole error.
2. $L_n f(t) \to 0$ for $t < 1$ and $L_n f(t) \to 1$ for $t > 1$, uniformly on compact sets that do not contain 1. The theorem says nothing at $t = 1$.
3. By @eq:lopc-widder-kernel $|L_n f(t)| \le M$, since $k_n$ has the integral 1. With $s = \frac nt$ this is $|F^{(n)}(s)| \le M n! \, s^{-n-1}$. The direct estimate is the same: $\int_0^\infty t^n e^{-st} M \, dt = M n! \, s^{-n-1}$.
:::

::: answer chk:lopc-monotone
1. The number 2 gives the mass 2 at the point 0. The function $\frac1s$ gives the Lebesgue measure, and $\frac{e^{-s}}{s}$ gives the Lebesgue measure on $[1, \infty)$. So $\mu$ has the mass 2 at 0 and the density 1 on $(0, 1)$ and 2 on $(1, \infty)$.
2. No. The second derivative is $\frac{6s^2 - 2}{(1 + s^2)^3}$, and it is negative for $s < \frac{1}{\sqrt3}$. Also, the function is the transform of $\sin t$, which changes its sign, and the measure is unique.
3. For $F(s + 1)$ the measure is $e^{-t} \, d\mu(t)$. For $e^{-s} F(s)$ it is $\mu$, moved to the right by 1.
:::

::: answer chk:lopc-operational
1. By @prop:lopc-fractional it is $I^1 f(t) = t$.
2. Here $g(t) = t$, $g(0) = 0$ and $g' = 1$. So $f(t) = \frac{1}{\sqrt\pi} \int_0^t (t - u)^{-1/2} \, du = 2 \sqrt{\frac t\pi}$.
3. The zeros of $Q = s^2 + 3s + 2$ are $-1$ and $-2$, with $Q'(-1) = 1$ and $Q'(-2) = -1$. With $P(-1) = 2$ and $P(-2) = 1$ the function is $2e^{-t} - e^{-2t}$.
:::

::: answer chk:lopc-heat
1. We need $\frac{3}{2\sqrt t} = 1$, so $t = \frac94$.
2. For $s \to 0$ we have $F(s) = 1 - \sqrt s + O(s)$. The term $1 = s^{1 - 1}$ gives 0. The term $-s^{1/2}$ has $\lambda = \frac32$ and gives $-\frac{1}{\Gamma(-1/2)} t^{-3/2} = \frac{1}{2\sqrt\pi} \, t^{-3/2}$.
3. Hypothesis 1 fails: $e^{\sqrt s}$ is unbounded for $s \to +\infty$. A transform tends to 0 as $s \to +\infty$ (by @eq:lopc-by-parts and @prop:lopc-limits), so $F$ is not a transform.
:::

::: answer chk:lopc-talbot
1. The poles are $\pm 2i$, and $z = st$ gives $\pm 6i$. We need $0.3268 \, N > 6$, so $N \ge 20$, because $N$ is even.
2. The contour crosses the real axis at $0.1708 \, \frac Nt$. For $t = 1$ we need $0.1708 \, N > 2$, so $N \ge 12$. For the pole at 50 we would need $N \ge 294$, and the rounding errors would be huge. It is better to compute the inverse of $F(s + 50)$, which is $e^{-50t} f(t)$, and to multiply the result by $e^{50t}$.
3. On the left $|e^{-s}|$ grows. For $t < 1$ the product $e^{st} \frac{e^{-s}}{s}$ grows like $e^{(1 - t) |\operatorname{Re} s|}$ to the left, and the integral over a contour with ends on the left has no relation to $f(t)$. The function $F$ is not bounded in the left half-plane, and the deformation of the line needs a bound.
:::

::: answer chk:lopc-link-response
1. The poles of $H(s) = \frac{3}{(s + 1)^2 + 9}$ are $-1 \pm 3i$. With $\tau = \frac\pi3$ both give $e^{-\pi/3} e^{\pm i\pi} = -e^{-\pi/3}$. The samples are $h[n] = e^{-n\pi/3} \sin n\pi = 0$. So the two terms cancel, and the discrete system does not see the oscillation at all.
2. The poles are $\pm i$. The bounded input $x(t) = \sin t$ gives $Y(s) = \frac{1}{(s^2 + 1)^2}$ and $y(t) = \frac12 (\sin t - t \cos t)$, which is unbounded.
:::

## Exercises

::: solution exr:lopc-power
1. By @eq:lopc-power with $\alpha = a + 1$ the transform of $t^a$ is $\Gamma(a + 1) \, s^{-a-1}$ for $\operatorname{Re} s > 0$, with the principal branch. The factor $e^{bt}$ replaces $s$ by $s - b$. So
$$ \mathcal{L}\{t^a e^{bt}\}(s) = \frac{\Gamma(a + 1)}{(s - b)^{a + 1}} \qquad (\operatorname{Re} s > \operatorname{Re} b) . $$
2. Let $s > 0$ and $|a| < \frac12$. The derivative of $t^a e^{-st}$ with respect to $a$ is $t^a \ln t \, e^{-st}$, and its modulus is at most $(t^{-1/2} + t^{1/2}) \, |{\ln t}| \, e^{-st}$, which is integrable. So we can differentiate under the integral (@thm:mct-parameter-derivative). At $a = 0$
$$ \int_0^\infty e^{-st} \ln t \, dt = \frac{d}{da} \Big( \Gamma(a + 1) \, e^{-(a + 1) \ln s} \Big) \Big|_{a=0} = \frac{\Gamma'(1) - \ln s}{s} = -\frac{\gamma + \ln s}{s} , $$
where $\gamma = -\Gamma'(1)$ is Euler's constant.
:::

::: solution exr:lopc-periodic
1. Let $\sigma = \operatorname{Re} s > 0$. The integral of $|f(t)| e^{-\sigma t}$ over $[nP, (n+1)P]$ is $e^{-nP\sigma} \int_0^P |f(t)| e^{-\sigma t} \, dt$, and the sum over $n$ is finite. So the transform converges absolutely, and the same decomposition for $e^{-st} f(t)$ gives $F(s) = \sum_{n \ge 0} e^{-nPs} \int_0^P e^{-st} f(t) \, dt$. The geometric series has the sum $\frac{1}{1 - e^{-Ps}}$.
2. Here $\int_0^2 e^{-st} f(t) \, dt = \frac{1 - e^{-s}}{s} - e^{-s} \, \frac{1 - e^{-s}}{s} = \frac{(1 - e^{-s})^2}{s}$. So
$$ F(s) = \frac{(1 - e^{-s})^2}{s (1 - e^{-2s})} = \frac{1 - e^{-s}}{s (1 + e^{-s})} = \frac1s \tanh \frac s2 . $$
We get $s F(s) \to 1 = f(0+)$ as $s \to \infty$, as @prop:lopc-limits says. As $s \to 0+$ the limit is 0. This is the mean value of $f$ over a period, although $f$ has no limit at $\infty$.
:::

::: solution exr:lopc-damped
*With the rules.* We have $s^2 + 2s + 5 = (s + 1)^2 + 4$. The transform of $\frac12 \sin 2t$ is $\frac{1}{s^2 + 4}$, and the factor $e^{-t}$ replaces $s$ by $s + 1$. So $f(t) = \frac12 e^{-t} \sin 2t$.

*With residues.* The poles are $-1 \pm 2i$. On arcs with $R \to \infty$ the function is $O(R^{-2})$. At $a = -1 + 2i$ the residue of $\frac{e^{st}}{s^2 + 2s + 5}$ is $\frac{e^{at}}{2a + 2} = \frac{e^{-t} e^{2it}}{4i}$. The other residue is its conjugate. The sum is $2 \operatorname{Re} \frac{e^{-t} e^{2it}}{4i} = \frac12 e^{-t} \sin 2t$.
:::

::: solution exr:lopc-half-integral
1. $I^{1/2} f(t) = \frac{c}{\sqrt\pi} \int_0^t (t - u)^{-1/2} \, du = 2c \sqrt{\frac t\pi}$.
2. $I^{1/2} \{ t^{-1/2} \} = \frac{1}{\sqrt\pi} \int_0^t (t - u)^{-1/2} u^{-1/2} \, du = \frac{1}{\sqrt\pi} \, \Gamma\big( \tfrac12 \big)^2 = \sqrt\pi$, by the substitution $u = tw$ and @prop:gz-beta-gamma.
3. By part 2 $f(t) = \frac{1}{\sqrt{\pi t}}$, and by @thm:lopc-abel-equation there is no other solution. By part 1 $I^{1/2}$ of a constant $c \ne 0$ is never constant. The half integral of a function at $t$ depends on the whole past, and the past began at 0.
:::

::: solution exr:lopc-bessel-more
1. Since $J_1 = -J_0'$ and $J_0(0) = 1$, @eq:lopc-derivative-rule gives
$$ \mathcal{L}J_1(s) = 1 - \frac{s}{\sqrt{s^2 + 1}} . $$
The estimate of @ex:lopc-bessel shows that $|J_1| \le 1$, so the transform converges for $\operatorname{Re} s > 0$. By @eq:lopc-derivative
$$ \mathcal{L}\{t J_0(t)\}(s) = -\frac{d}{ds} (s^2 + 1)^{-1/2} = \frac{s}{(s^2 + 1)^{3/2}} . $$
2. For $s = 1$ the first integral is $2^{-3/2} = 0.353553$ and the second is $1 - \frac{1}{\sqrt2} = 0.292893$.
3. The transform of the convolution is $\frac{1}{\sqrt{s^2 + 1}} - \frac{s}{s^2 + 1}$. So by @cor:lopc-unique the integral is $J_0(t) - \cos t$.
:::

::: solution exr:lopc-beta
Let $h = t^a * t^b$. The transforms of $t^a$ and $t^b$ converge absolutely for $s > 0$, so by @thm:lopc-convolution and @exr:lopc-power
$$ \mathcal{L}h(s) = \frac{\Gamma(a + 1) \, \Gamma(b + 1)}{s^{a + b + 2}} . $$
Since $a + b + 1 > -1$, this is the transform of $\frac{\Gamma(a+1) \Gamma(b+1)}{\Gamma(a+b+2)} \, t^{a+b+1}$. For $t > 0$ the substitution $u = tw$ gives
$$ h(t) = \int_0^t (t - u)^a u^b \, du = t^{a + b + 1} \int_0^1 (1 - w)^a w^b \, dw . $$
So $h$ is a constant times $t^{a+b+1}$. By @cor:lopc-unique the two functions agree almost everywhere, and so the constants agree:
$$ \int_0^1 (1 - w)^a w^b \, dw = \frac{\Gamma(a + 1) \, \Gamma(b + 1)}{\Gamma(a + b + 2)} . $$
The proof uses Euler's integral for the gamma function, the theorem on convolutions, which rests on Fubini's theorem, and Lerch's theorem. It uses no formula for the beta function.
:::

::: solution exr:lopc-delay
1. On $[0, 1]$ the right side $-y(t - 1)$ is known, and $y(t) = y(0) - \int_0^t y(u - 1) \, du$. With $y$ on $[0, 1]$ we find $y$ on $[1, 2]$ in the same way, and so on. This proves existence and uniqueness. Let $b_n = \max |y|$ on $[n - 1, n]$. Then $b_0 = 1$ and $b_{n+1} \le |y(n)| + b_n \le 2b_n$, so $b_n \le 2^n$. For $t \in [n - 1, n]$ with $n \ge 1$ this gives $|y(t)| \le 2^n \le 2^{t+1}$.
2. By part 1 the transform converges for $s > \ln 2$. The function $y(t - 1)$ is 1 on $[0, 1)$, and for $t \ge 1$ it is $y$ moved to the right by 1. So the equation gives
$$ s Y(s) - 1 = -\frac{1 - e^{-s}}{s} - e^{-s} \, Y(s) , \qquad Y(s) = \frac{s - 1 + e^{-s}}{s (s + e^{-s})} = \frac1s - \frac{1}{s (s + e^{-s})} . $$
For $s > 1$ we have $\frac{e^{-s}}{s} < 1$, and the geometric series gives
$$ \frac{1}{s (s + e^{-s})} = \frac{1}{s^2} \cdot \frac{1}{1 + e^{-s}/s} = \sum_{n=0}^\infty (-1)^n \, \frac{e^{-ns}}{s^{n+2}} . $$
3. The function $\frac{(t - n)^{n+1}}{(n + 1)!}$ for $t \ge n$, and 0 for $t < n$, has the transform $\frac{e^{-ns}}{s^{n+2}}$. These functions are $\ge 0$ and the sum of their transforms is finite, so we can take the transform term by term (@thm:fub-tonelli and dominated convergence). By @cor:lopc-unique
$$ y(t) = 1 - \sum_{0 \le n \le t} (-1)^n \, \frac{(t - n)^{n+1}}{(n + 1)!} . $$
On $[0, 1]$ this is $1 - t$, and on $[1, 2]$ it is $1 - t + \frac12 (t - 1)^2$. The values are $y(2) = 1 - 2 + \frac12 = -\frac12$ and $y(3) = 1 - 3 + 2 - \frac16 = -\frac16$. The error changes its sign: the water that was too hot becomes too cold.
:::

::: solution exr:lopc-monotone-product
1. The sum is clear. For the product, Leibniz's rule gives
$$ (-1)^n (F G)^{(n)} = \sum_{k=0}^n \binom nk \, (-1)^k F^{(k)} \, (-1)^{n-k} G^{(n-k)} \ge 0 . $$
2. Let $\mu_k$ be the measure of $F_k$, and let $\mu = \sum_k \mu_k$. This is a positive Borel measure on $[0, \infty)$, and by monotone convergence $\int e^{-st} \, d\mu(t) = \sum_k F_k(s) < \infty$ for each $s > 0$. By @thm:lopc-bernstein the sum is completely monotone.
3. We have $e^{1/s} = 1 + \sum_{n \ge 1} \frac{1}{n!} s^{-n}$, and each term is completely monotone. By part 2 the sum is too. The measure is the sum of the measures of the terms: the mass 1 at the point 0, and the density
$$ \sum_{n=1}^\infty \frac{1}{n!} \cdot \frac{t^{n-1}}{(n - 1)!} \qquad (t > 0) . $$
This is $\frac{I_1(2\sqrt t)}{\sqrt t}$ with the modified Bessel function $I_1(z) = \sum_{m \ge 0} \frac{(z/2)^{2m+1}}{m! \, (m+1)!}$.
:::

::: solution exr:lopc-stable
1. We show by induction on $n$: for every completely monotone $F$ the function $G = F \circ \varphi$ satisfies $(-1)^k G^{(k)} \ge 0$ for $0 \le k \le n$. For $n = 0$ this is $F \ge 0$. Let it hold for $n$. We have $-G' = (-F' \circ \varphi) \cdot \varphi'$. The function $-F'$ is completely monotone, so by induction $-F' \circ \varphi$ has the right signs up to the order $n$. The function $\varphi'$ has them for all orders. By Leibniz's rule, as in @exr:lopc-monotone-product, the product $-G'$ has the right signs up to the order $n$. So $G$ has them up to the order $n + 1$.
2. Let $\varphi(s) = s^a$ with $0 < a \le 1$. Then $\varphi > 0$ and $\varphi'(s) = a s^{a-1}$. The derivatives of $s^{a-1}$ have alternating signs, because the exponents $a - 1, a - 2, \dots$ are $\le 0$. So $\varphi'$ is completely monotone, and part 1 with $F(s) = e^{-s}$ gives the claim. For $a = \frac12$ the first formula in @eq:lopc-heat with $x = 1$ shows that $\mu$ has the density $\frac{1}{2\sqrt\pi} \, t^{-3/2} e^{-1/(4t)}$.
3. For $a > 1$ the second derivative of $e^{-s^a}$ is $\big( a^2 s^{2a-2} - a(a - 1) s^{a-2} \big) e^{-s^a}$. It is negative if $a s^a < a - 1$, that is, for all small $s > 0$.
:::

::: solution exr:lopc-widder-power
1. By @eq:lopc-widder-kernel and @eq:lopc-widder-moments
$$ L_n f(t) = \int_0^\infty k_n(v) \, (tv)^k \, dv = \frac{(n + k)!}{n! \, n^k} \, t^k . $$
2. $\frac{13!}{10! \cdot 1000} = \frac{11 \cdot 12 \cdot 13}{1000} = 1.716$. The value is 72 percent too large.
3. The factor is $\prod_{j=1}^k (1 + \frac jn) = 1 + \frac{k(k+1)}{2n} + O(n^{-2})$. The formula @eq:lopc-widder-error has the term $\frac1n \big( k + \frac12 k(k - 1) \big) t^k$, which is the same. For $k = 3$ the relative error is about $\frac6n$, so $n$ must be about 600. The first $n$ with an error below 1 percent is $n = 602$.
:::

::: solution exr:lopc-never-absolute
1. By @thm:lopc-abscissa it is enough to show the convergence for each real $s$. The substitution $w = e^{t^2}$, with $dw = 2t \, w \, dt$ and $t = \sqrt{\ln w}$, gives
$$ \int_0^T e^{-st} f(t) \, dt = \int_1^{e^{T^2}} \psi(w) \cos w \, dw , \qquad \psi(w) = w^{-1/2} e^{-s \sqrt{\ln w}} . $$
The derivative of $\ln \psi$ is $-\frac{1}{2w} \Big( 1 + \frac{s}{\sqrt{\ln w}} \Big)$. It is negative as soon as $\sqrt{\ln w} > |s|$. Also $\psi(w) \to 0$ as $w \to \infty$, because $\sqrt{\ln w} = o(\ln w)$. So $\psi$ decreases to 0 from some point $w_1$ on. By the second mean value theorem (@prop:bv-second-mean-value) $\big| \int_A^B \psi(w) \cos w \, dw \big| \le 2 \psi(A) + 2 \psi(B)$ for $w_1 \le A < B$, which tends to 0 as $A \to \infty$. So the integral converges. The abscissa of convergence is $-\infty$, and $F$ is entire.
2. The same substitution with $s = c$ turns the integral into $\int_1^\infty \psi(w) \, |{\cos w}| \, dw$. Now $|{\cos w}| \ge \cos^2 w = \frac12 + \frac12 \cos 2w$. The integral $\int_1^\infty \psi(w) \cos 2w \, dw$ converges as in part 1. But $\int_1^\infty \psi(w) \, dw = \infty$, because $\psi(w) \ge w^{-3/4}$ for large $w$. So the integral is $\infty$ for each real $c$.
:::

::: solution exr:lopc-no-converse
1. For $f(t) = \sin t$ we have $s F(s) = \frac{s}{s^2 + 1} \to 0$, and $\sin t$ has no limit.
2. For $f(t) = t \sin t$ we have $F(s) = -\frac{d}{ds} \frac{1}{s^2 + 1} = \frac{2s}{(s^2 + 1)^2}$. So $s F(s) \to 0$, and $f$ is unbounded.
3. The transform converges for $s > 0$. The substitution $w = st$ gives $s F(s) = \int_0^\infty e^{-w} f\big( \frac ws \big) \, dw$. As $s$ decreases to 0, $f(\frac ws)$ increases to $M = \lim_{t \to \infty} f(t) \le \infty$ for each $w > 0$, and all these functions are at least $f(0)$. By monotone convergence (@thm:mct-monotone) $s F(s) \to M$. So $M = L$. A Tauberian condition, here that $f$ is nondecreasing, turns the direction around.
:::

::: solution exr:lopc-abel-square
*With the transform.* The left side is the convolution of $f$ and $t^{-1/2}$. So $F(s) \, \sqrt{\frac\pi s} = \frac{2}{s^3}$ and $F(s) = \frac{2}{\sqrt\pi} \, s^{-5/2}$. By @eq:lopc-power
$$ f(t) = \frac{2}{\sqrt\pi} \cdot \frac{t^{3/2}}{\Gamma(\frac52)} = \frac{2}{\sqrt\pi} \cdot \frac{4}{3\sqrt\pi} \, t^{3/2} = \frac{8}{3\pi} \, t^{3/2} . $$

*With the theorem.* The equation is $I^{1/2} f = g$ with $g(t) = \frac{t^2}{\sqrt\pi}$, $g(0) = 0$ and $g'(u) = \frac{2u}{\sqrt\pi}$. So
$$ f(t) = \frac{1}{\sqrt\pi} \int_0^t \frac{2u}{\sqrt\pi \, \sqrt{t - u}} \, du = \frac2\pi \, t^{3/2} \int_0^1 \frac{w}{\sqrt{1 - w}} \, dw = \frac2\pi \cdot \frac43 \, t^{3/2} . $$

*Check.* $\frac{8}{3\pi} \int_0^t u^{3/2} (t - u)^{-1/2} \, du = \frac{8}{3\pi} \, t^2 \, \frac{\Gamma(\frac52) \Gamma(\frac12)}{\Gamma(3)} = \frac{8}{3\pi} \, t^2 \cdot \frac{3\pi}{8} = t^2$.
:::

::: solution exr:lopc-mittag-leffler
1. By Stirling's formula the series converges absolutely and uniformly on each $[0, T]$, so $f$ is continuous. By @eq:lopc-power and the rules for $I^\alpha$, or by the beta integral, $I^\alpha \big\{ \frac{t^{\alpha n}}{\Gamma(\alpha n + 1)} \big\} = \frac{t^{\alpha(n+1)}}{\Gamma(\alpha(n + 1) + 1)}$. The uniform convergence lets us apply $I^\alpha$ to each term. So $I^\alpha f = 1 - f$.

   Let $d$ be the difference of two solutions on $[0, T]$. Then $d = -I^\alpha d$, and by @prop:lopc-fractional $d = (-1)^n I^{n\alpha} d$ almost everywhere. By @eq:lopc-fractional-bound $\lVert d \rVert_1 \le \frac{T^{n\alpha}}{\Gamma(n\alpha + 1)} \lVert d \rVert_1$ for every $n$. The factor tends to 0, so $d = 0$ almost everywhere.
2. Let $s > 1$. By @eq:lopc-power $\int_0^\infty e^{-st} \frac{t^{\alpha n}}{\Gamma(\alpha n + 1)} \, dt = s^{-\alpha n - 1}$, and $\sum_n s^{-\alpha n - 1} < \infty$. So we can integrate term by term, and $F(s) = \frac1s \cdot \frac{1}{1 + s^{-\alpha}} = \frac{s^{\alpha - 1}}{1 + s^\alpha}$. For $|\operatorname{Arg} s| < \pi$ we have $|\operatorname{Arg} s^\alpha| < \alpha\pi < \pi$. So $s^\alpha$ is never $-1$, and the function is holomorphic in the slit plane. By part 3 $f$ is bounded, so $F$ converges for $\operatorname{Re} s > 0$, and the identity theorem gives the formula there.
3. We apply @thm:lopc-large-time with any $\eta \in (0, \frac\pi2)$. It needs only that $F$ converges at one point. In the closed sector $|\operatorname{Arg} s^\alpha| \le \alpha\pi$, so $|1 + s^\alpha| \ge m > 0$ with a constant $m$, and $|F(s)| = O(|s|^{\alpha - 1})$. This tends to 0 as $|s| \to \infty$. For $|s| < 1$
$$ F(s) = \sum_{n=0}^\infty (-1)^n s^{\alpha(n + 1) - 1} , $$
and the remainder after $n$ terms is $(-1)^n \frac{s^{\alpha(n+1) - 1}}{1 + s^\alpha}$, which is small uniformly in the sector. So $\lambda_n = (n + 1)\alpha$ and
$$ f(t) \sim \sum_{n=0}^\infty \frac{(-1)^n}{\Gamma(1 - (n + 1)\alpha)} \, t^{-(n+1)\alpha} \qquad (t \to \infty) . $$
The first term is $\frac{t^{-\alpha}}{\Gamma(1 - \alpha)}$, and it is not 0. The function $f$ is continuous on $[0, \infty)$ and tends to 0, so it is bounded.
4. For $\alpha = \frac12$ the transform is $\frac{1}{\sqrt s (1 + \sqrt s)}$, and by @ex:lopc-large-time $f(t) = e^t \operatorname{erfc}(\sqrt t)$.
:::

::: solution exr:lopc-square-zero
1. By @thm:lopc-convolution $F(s)^2 = 0$ for $\operatorname{Re} s \ge c$. So $F(s) = 0$ there, and by @thm:lopc-lerch $f = 0$ almost everywhere.
2. Let $g \ne 0$ be continuous with compact support. Its transform $G$ is entire and not 0 everywhere, by @thm:lopc-lerch. From $f * g = g$ we get $F G = G$ for $\operatorname{Re} s > c$. So $F(s) = 1$ except at isolated points, and by continuity $F = 1$ for all real $s > c$. But a transform tends to 0 as $s \to +\infty$ (by @eq:lopc-by-parts and @prop:lopc-limits). So the convolution has no unit among functions. The unit would be the point mass at 0.
:::

::: solution exr:lopc-hausdorff
*The condition is necessary.* If @eq:lopc-hausdorff holds, then
$$ d_{n,k} = \int_{[0,1]} x^n \sum_{j=0}^k (-1)^j \binom kj x^j \, d\mu(x) = \int_{[0,1]} x^n (1 - x)^k \, d\mu(x) \ge 0 . $$

*Plan for the converse.* We define masses at the points $\frac kN$ whose moments are almost right. Their distribution functions have a convergent subsequence, and the limit gives $\mu$.

*The masses.* For a polynomial $q(x) = \sum_i q_i x^i$ let $\Lambda(q) = \sum_i q_i c_i$. This is a linear functional with $\Lambda(x^n (1 - x)^k) = d_{n,k} \ge 0$. For $0 \le k \le N$ let
$$ m_{N,k} = \binom Nk d_{k,N-k} = \Lambda\Big( \binom Nk x^k (1 - x)^{N-k} \Big) \ge 0 , $$
and let $\mu_N$ be the measure with the masses $m_{N,k}$ at the points $\frac kN$. The binomial theorem gives $\sum_k \binom Nk x^k (1 - x)^{N-k} = 1$, so the total mass is $\Lambda(1) = c_0$.

*The moments of $\mu_N$.* Let $1 \le i \le N$ and $q_i(k) = \frac{k (k-1) \cdots (k - i + 1)}{N (N-1) \cdots (N - i + 1)}$. Since $q_i(k) \binom Nk = \binom{N - i}{k - i}$ for $k \ge i$ and $q_i(k) = 0$ for $k < i$,
$$ \sum_{k=0}^N q_i(k) \binom Nk x^k (1 - x)^{N-k} = x^i \sum_{k=i}^N \binom{N-i}{k-i} x^{k-i} (1 - x)^{N-k} = x^i . $$
We apply $\Lambda$ and get $\sum_k q_i(k) \, m_{N,k} = c_i$ exactly. For $0 \le k \le N$ each factor satisfies $\big| \frac{k - j}{N - j} - \frac kN \big| = \frac{j (N - k)}{N (N - j)} \le \frac{j}{N - j}$ for $0 \le j < i$. For large $N$ all these factors have modulus at most 1. So $|q_i(k) - (\frac kN)^i| \le \sum_{j<i} \frac{j}{N - j} \le \frac{i^2}{N - i}$, and
$$ \Big| \int_{[0,1]} x^i \, d\mu_N - c_i \Big| \le \frac{i^2}{N - i} \, c_0 \to 0 \qquad (N \to \infty) . $$

*The limit.* Let $M_N(x) = \mu_N([0, x])$ for $0 \le x \le 1$, $M_N = 0$ for $x < 0$ and $M_N = c_0$ for $x > 1$. By @lem:opol-selection a subsequence $M_{N_j}$ converges at each point to a nondecreasing function $M$ with values in $[0, c_0]$. For $i \ge 1$ we have $x^i = 1 - \int_x^1 i v^{i-1} \, dv$, and Tonelli's theorem gives
$$ \int_{[0,1]} x^i \, d\mu_N = c_0 - \int_0^1 i v^{i-1} M_N(v) \, dv . $$
Let $\mu$ be the Lebesgue-Stieltjes measure of $M(x+)$ (@thm:omeas-stieltjes). It has no mass outside $[0, 1]$, its total mass is $c_0$, and $\mu([0, v]) = M(v)$ except at countably many points. So the same formula holds for $\mu$ and $M$. By dominated convergence $\int x^i \, d\mu = \lim_j \int x^i \, d\mu_{N_j} = c_i$ for $i \ge 1$. For $i = 0$ both sides are $c_0$.

*Uniqueness.* Let $\mu$ and $\nu$ have the same moments, with the distribution functions $M$ and $M'$ on $[0, 1]$. Then $M(1) = c_0 = M'(1)$, and the formula above gives $\int_0^1 v^{i-1} (M - M')(v) \, dv = 0$ for all $i \ge 1$. We put $v = e^{-t}$ and $h(t) = (M - M')(e^{-t}) \, e^{-t}$. Then $\int_0^\infty e^{-nt} h(t) \, dt = 0$ for $n = 0, 1, 2, \dots$, so $h = 0$ almost everywhere by @thm:lopc-lerch. Hence $M = M'$ almost everywhere on $[0, 1]$. Both are continuous from the right, so they are equal, and $\mu = \nu$.
:::

::: solution exr:lopc-compute
In the slit plane $\operatorname{Re} \sqrt s > 0$. So $|e^{-\sqrt s}| \le 1$ and $|1 + \sqrt s| \ge 1$, $F$ is holomorphic, and $F(s) \to 0$ as $|s| \to \infty$ in each sector $|\operatorname{Arg} s| \le \pi - \eta$.

*Method 1.* Talbot's rule @eq:lopc-talbot-rule with $N = 24$ gives $f(1) = 0.1889403153$ and $f(100) = 0.000553183541$.

*Method 2.* The loop of @thm:lopc-large-time can be pressed onto the negative axis. Above the axis $\sqrt s = i\sqrt x$ for $s = -x$, and below it is $-i\sqrt x$. Near 0 the function $F$ is bounded, so the small circle gives nothing in the limit. With $x = y^2$ we get
$$ f(t) = \frac1\pi \int_0^\infty e^{-xt} \, \frac{\sin\sqrt x + \sqrt x \cos\sqrt x}{1 + x} \, dx = \frac2\pi \int_0^\infty e^{-ty^2} \, \frac{y (\sin y + y \cos y)}{1 + y^2} \, dy . $$
The integrand is an even function of $y$, holomorphic for $|{\operatorname{Im} y}| < 1$, so the trapezoidal rule on the line converges fast (@thm:eums-trapezoid-line). The step $\frac{1}{20}$ for $t = 1$ and $\frac{1}{100}$ for $t = 100$ gives the same digits: $f(1) = 0.188940315309$ and $f(100) = 0.000553183541123$.

*Large times.* With $q = \sqrt s$ we have $\frac{e^{-q}}{1 + q} = 1 - 2q + \frac52 q^2 - \frac83 q^3 + \cdots$. The even powers of $q$ give 0. The others give
$$ f(t) = \frac{1}{\sqrt\pi} \, t^{-3/2} - \frac{2}{\sqrt\pi} \, t^{-5/2} + O(t^{-7/2}) . $$
At $t = 100$ the two terms are $5.64190 \cdot 10^{-4}$ and $-1.12838 \cdot 10^{-5}$, with the sum $5.52906 \cdot 10^{-4}$. The error of this sum, approximation minus value, is $-2.8 \cdot 10^{-7}$.
:::

::: solution exr:lopc-lean
We integrate by parts. The factor 1 in the outer integral is the derivative of $v - t$, and this primitive makes the boundary terms 0 at both ends.

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

open intervalIntegral

theorem double_integral (f : ℝ → ℝ) (hf : Continuous f) (t : ℝ) :
    ∫ v in (0 : ℝ)..t, (∫ u in (0 : ℝ)..v, f u) =
      ∫ u in (0 : ℝ)..t, (t - u) * f u := by
  have h := integral_mul_deriv_eq_deriv_mul (a := 0) (b := t)
    (u := fun v => ∫ u in (0 : ℝ)..v, f u) (v := fun v => v - t)
    (u' := f) (v' := fun _ => 1)
    (fun x _ => hf.integral_hasStrictDerivAt 0 x |>.hasDerivAt)
    (fun x _ => (hasDerivAt_id x).sub_const t)
    (hf.intervalIntegrable _ _) (continuous_const.intervalIntegrable _ _)
  simp only [mul_one, sub_self, mul_zero, integral_same, zero_mul, zero_sub] at h
  rw [h, ← integral_neg]
  congr 1
  ext u
  ring
```
:::
