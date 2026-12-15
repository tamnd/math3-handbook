---
title: Solutions
---

## Check yourself

::: answer chk:elem-exp
1. $P_4(1) = 1 + 1 + \tfrac12 + \tfrac16 + \tfrac1{24} = 2.70833$, which is $0.00995$ below $e$. $P_4(-1) = 1 - 1 + \tfrac12 - \tfrac16 + \tfrac1{24} = 0.375$, which is $0.0071$ above $1/e$.
2. By @thm:exp-add, $\exp(x - y) \exp y = \exp x$, and $\exp y \ne 0$, so $\exp(x - y) = \exp x / \exp y$.
3. $6x \exp(3x^2)$, by the chain rule and @thm:exp-derivative.
:::

::: answer chk:elem-log
1. $\ln(e^3 \sqrt e) = \ln e^{7/2} = 3.5$ and $\exp(2 \ln 3) = (\exp \ln 3)^2 = 9$.
2. By the chain rule, $(\ln \ln x)' = \dfrac{1}{\ln x} \cdot \dfrac1x = \dfrac{1}{x \ln x}$.
3. With $u = e^x$, $u^2 - 3u + 2 = (u - 1)(u - 2) = 0$, so $u = 1$ or $u = 2$, and $x = 0$ or $x = \ln 2$.
:::

::: answer chk:elem-powers
1. $\log_2 1024 = 10$, $\log_{10} 0.001 = -3$, and $\log_3 2 = \ln 2 / \ln 3 = 0.6309$.
2. $(x^x)' = \exp(x \ln x) (\ln x + 1) = x^x (\ln x + 1)$.
3. $5/\ln 2 = 7.2135$, so $k = 7$ and $r = 5 - 7 \ln 2 = 0.147970$.
:::

::: answer chk:elem-growth
1. With $x = 2t$, $x^3 e^{-x/2} = 8 t^3 e^{-t} \to 0$ by @prop:exp-dominates-polynomials.
2. With $x = e^t$, $(\ln x)^2/\sqrt x = t^2 / e^{t/2}$, and this tends to 0 as in part 1.
3. $(1 + 2/n)^{3n} = \big((1 + 2/n)^n\big)^3 \to (e^2)^3 = e^6 = 403.43$, by @prop:elem-exp-limit and the continuity of $y \mapsto y^3$.
:::

::: answer chk:elem-sin-cos
1. $(\sin^2 x)' = 2 \sin x \cos x$ and $(\cos x^2)' = -2x \sin x^2$.
2. $\tfrac12 - \tfrac1{48} = 0.4791667 \le \sin \tfrac12 \le \tfrac12$. The true value is $0.4794255$.
3. By @eq:elem-addition with $y = x$, $\cos 2x = \cos^2 x - \sin^2 x$, and $\sin^2 x = 1 - \cos^2 x$ gives $2 \cos^2 x - 1$.
:::

::: answer chk:elem-pi
1. $\sin(5\pi/2) = \sin(\pi/2 + 2\pi) = \sin(\pi/2) = \cos 0 = 1$. $\cos(7\pi/2) = \cos(3\pi/2) = -\sin \pi = 0$.
2. By @eq:elem-sin-cos-bounds, $\sin x \ge x - x^3/6 = x(1 - x^2/6) \ge x/3 > 0$ for $0 < x \le 2$.
3. $10/(\pi/2) = 6.366$, so $k = 6$ and $r = 10 - 3\pi = 0.575222$. Then $\sin 10 = \sin(r + 3\pi) = \sin(r + \pi) = -\sin r = -0.5440211$.
:::

::: answer chk:elem-tan
1. $\big(\arctan(1/x)\big)' = \dfrac{1}{1 + 1/x^2} \cdot \Bigl(-\dfrac1{x^2}\Bigr) = -\dfrac{1}{1 + x^2}$. This is the derivative of $\pi/2 - \arctan x$. The two functions differ by a constant on $(0, \infty)$, and at $x = 1$ both are $\pi/4$, so $\arctan(1/x) = \pi/2 - \arctan x$.
2. We need $1/(2n + 1) < 10^{-4}$, so $n \ge 5000$.
3. $\tfrac12 - \tfrac1{24} + \tfrac1{160} = 0.4645833$. The series alternates and its terms decrease, so the error is less than the next term $(1/2)^7/7 = 0.0011161$. The true value is $0.4636476$, with error $0.00094$.
:::

::: answer chk:elem-hyperbolic
1. $\tanh' = (\cosh^2 - \sinh^2)/\cosh^2 = 1/\cosh^2 = 1 - \tanh^2$. Since $\tanh x = (1 - e^{-2x})/(1 + e^{-2x})$, it tends to 1 as $x \to \infty$, and to $-1$ as $x \to -\infty$, since it is odd.
2. $\cosh(\ln 2) = (2 + \tfrac12)/2 = \tfrac54$ and $\sinh(\ln 2) = (2 - \tfrac12)/2 = \tfrac34$.
3. $\dfrac{d}{dy} \ln\big(y + \sqrt{y^2 + 1}\big) = \dfrac{1 + y/\sqrt{y^2 + 1}}{y + \sqrt{y^2 + 1}} = \dfrac{1}{\sqrt{y^2 + 1}}$. By @thm:inverse-derivative it is $1/\cosh(\operatorname{arsinh} y) = 1/\sqrt{1 + y^2}$, since $\cosh = \sqrt{1 + \sinh^2}$.
:::

::: answer chk:elem-irrational
1. We need $1/(n!\,n) < 10^{-10}$. For $n = 12$ the bound is $1.7 \times 10^{-10}$, for $n = 13$ it is $1.2 \times 10^{-11}$. So $n = 13$: the 14 terms $1/k!$ with $k = 0, \dots, 13$.
2. $\cos(\pi/12) = \sqrt{(1 + \sqrt3/2)/2} = 0.9659258$ and $\sin(\pi/12) = (1/2)/(2 \cdot 0.9659258) = 0.2588190$. Then $12 \sin(\pi/12) = 3.1058285$.
3. $f(x) = x(\pi - x)$, $f'' = -2$, and $F(x) = x(\pi - x) + 2$. So $F(0) + F(\pi) = 4$. Two integrations by parts give $\int_0^\pi x(\pi - x) \sin x \, dx = 4$ as well.
:::

## Exercises

::: solution exr:elem-derivatives
1. $\cos x \, e^{\sin x}$, for all $x$.
2. $-\sin x / \cos x = -\tan x$, where $\cos x > 0$, that is on the intervals $(-\pi/2 + 2k\pi, \pi/2 + 2k\pi)$.
3. $(2^x)' = 2^x \ln 2$ for all $x$, and $(x^{\sqrt2})' = \sqrt2\, x^{\sqrt2 - 1}$ for $x > 0$.
4. $e^x / (1 + e^{2x})$, for all $x$.
5. $\ln x + 1 - 1 = \ln x$, for $x > 0$.
:::

::: solution exr:elem-series-values
1. $1 + 0.1 + 0.005 + 0.0001667 = 1.1051667$. The tail is at most $\frac{0.1^4}{4!}(1 + 0.1 + 0.1^2 + \cdots) = 4.63 \times 10^{-6}$. The true value is $1.1051709$, with error $4.25 \times 10^{-6}$.
2. $1 - 0.125 + 0.0026042 = 0.8776042$. The next term is $0.5^6/6! = 2.17 \times 10^{-5}$, so the error is less than this. The true value is $0.8775826$.
3. $0.2 + 0.008/6 = 0.2013333$. The true value is $0.2013360$; the error is about the next term $0.2^5/120 = 2.7 \times 10^{-6}$.
:::

::: solution exr:elem-log-rules
1. $\ln 8 / \ln 2 = 3 \ln 2 / \ln 2 = 3$, and $e^{3 \ln 2 - \ln 4} = 8/4 = 2$.
2. $(3/2)^x = 7$, so $x = \ln 7 / \ln 1.5 = 4.7992$.
3. $\ln\big(x(x - 1)\big) = \ln 6$ and $\ln$ is injective, so $x^2 - x - 6 = (x - 3)(x + 2) = 0$. Only $x = 3$ satisfies $x > 1$.
4. $\log_{10} 2^{100} = 30.103 > 30$, so $2^{100}$ is larger.
:::

::: solution exr:elem-limits
1. 1. This is the derivative of $\exp$ at 0; @eq:elem-exp-near-zero gives it directly.
2. 1. This is the derivative of $\ln(1 + x)$ at 0.
3. 0. With $x = e^{-t}$, $x \ln x = -t e^{-t} \to 0$ as $t \to \infty$, by @prop:exp-dominates-polynomials.
4. 1. $n^{1/n} = \exp(\ln n / n)$, and $\ln n/n \to 0$ by @prop:elem-log-slow; $\exp$ is continuous at 0.
5. 0. With $t = x \ln 1.01$, the quotient is $(t/\ln 1.01)^{100} e^{-t}$, a constant times $t^{100} e^{-t}$.
:::

::: solution exr:elem-special-values
1. $\cos(\pi/6) = \sqrt{1 - 1/4} = \sqrt3/2$, since it is positive. Then $\sin(\pi/3) = 2 \sin(\pi/6) \cos(\pi/6) = \sqrt3/2$ and $\cos(\pi/3) = 1 - 2 \sin^2(\pi/6) = 1/2$.
2. $\sin(3\pi/4) = \cos(\pi/4) = 1/\sqrt2$ by @eq:elem-quarter-turn. $\cos(-2\pi/3) = \cos(\pi/6 + \pi/2) = -\sin(\pi/6) = -1/2$. $\tan(5\pi/6) = \tan(-\pi/6) = -1/\sqrt3$, by the period $\pi$.
3. $\tan(\pi/3) = \sqrt3$ and $\pi/3 \in (-\pi/2, \pi/2)$, so $\arctan \sqrt3 = \pi/3$. In the same way $\arctan(-1) = -\pi/4$.
:::

::: solution exr:elem-exp-inequalities
1. Let $g(x) = e^x - 1 - x$. Then $g(0) = 0$, and $g'(x) = e^x - 1$ is positive for $x > 0$ and negative for $x < 0$. So $g$ is strictly increasing on $[0, \infty)$ and strictly decreasing on $(-\infty, 0]$, and $g(x) > g(0) = 0$ for $x \ne 0$.
2. Let $y = \ln(1 + x)$, so $y \ne 0$. Part 1 gives $1 + x = e^y > 1 + y$, so $\ln(1 + x) < x$. Part 1 with $-y$ gives $1/(1 + x) = e^{-y} > 1 - y$, so $y > 1 - 1/(1 + x) = x/(1 + x)$.
3. Put $x = 1/n$ in part 2. Then $n \ln(1 + 1/n) < 1$, and $(n + 1) \ln(1 + 1/n) > (n + 1) \cdot \frac{1}{n + 1} = 1$. Apply the increasing function $\exp$.
:::

::: solution exr:elem-double-angle
1. $\cos 3x = \cos 2x \cos x - \sin 2x \sin x = (2\cos^2 x - 1)\cos x - 2(1 - \cos^2 x)\cos x = 4\cos^3 x - 3\cos x$. From $\cos 2x = 1 - 2\sin^2 x$ we get $\sin^2 x = (1 - \cos 2x)/2$.
2. $\tan 2x = \dfrac{2 \sin x \cos x}{\cos^2 x - \sin^2 x}$; divide the top and the bottom by $\cos^2 x$.
3. $\int_0^\pi \frac{1 - \cos 2x}{2}\,dx = \Big[\frac x2 - \frac{\sin 2x}{4}\Big]_0^\pi = \frac\pi2$.
:::

::: solution exr:elem-arcsin
1. $\sin' = \cos > 0$ on $(-\pi/2, \pi/2)$, by @prop:elem-periodic, so by @prop:derivative-sign-monotone the sine is strictly increasing on $[-\pi/2, \pi/2]$. Its values at the ends are $-1$ and $1$, and @thm:intermediate-value gives the image $[-1, 1]$.
2. By @thm:inverse-derivative, $\arcsin' y = 1/\cos(\arcsin y)$. Here $\arcsin y \in (-\pi/2, \pi/2)$, so $\cos(\arcsin y) > 0$, and $\cos^2 = 1 - \sin^2$ gives $\cos(\arcsin y) = \sqrt{1 - y^2}$.
3. At $y = \pm 1$, $\cos(\arcsin y) = \cos(\pm \pi/2) = 0$. The graph of $\sin$ has a horizontal tangent there, so the graph of $\arcsin$ has a vertical one, and the difference quotients of $\arcsin$ tend to $\infty$.
:::

::: solution exr:elem-exp-unique
1. Let $g(x) = f(x) e^{-x}$. Then $g' = f' e^{-x} - f e^{-x} = 0$, so $g$ is constant by @prop:zero-derivative-constant, and $g = g(0) = 1$. So $f(x) = e^x$.
2. Let $g(x) = f(x) e^{-cx}$. Then $g' = (f' - cf) e^{-cx} = 0$, so $g = g(0) = f(0)$.
3. Let $u = f - \sin$. Then $u'' = -u$ and $u(0) = u'(0) = 0$. For $E = u^2 + u'^2$, $E' = 2uu' + 2u'u'' = 0$, so $E = E(0) = 0$, and $u = 0$.
:::

::: solution exr:elem-ln2-series
1. $L(t) = \ln(1 + t) - \ln(1 - t)$, so $L'(t) = \frac{1}{1 + t} + \frac{1}{1 - t} = \frac{2}{1 - t^2}$. The series $M(t) = 2\sum t^{2k+1}/(2k + 1)$ has radius 1, and by @thm:power-series-differentiable $M'(t) = 2 \sum t^{2k} = 2/(1 - t^2)$. So $(L - M)' = 0$ on $(-1, 1)$, and $L(0) = M(0) = 0$, so $L = M$ by @prop:zero-derivative-constant.
2. $(1 + \tfrac13)/(1 - \tfrac13) = 2$. The terms with $k \ge n$ have $2k + 1 \ge 2n + 1$, so the tail is at most $\frac{2 (1/3)^{2n+1}}{2n + 1} \sum_{j \ge 0} 9^{-j} = \frac{9}{8} \cdot \frac{2 (1/3)^{2n+1}}{2n + 1}$.
3. The partial sums are 0.6666667, 0.6913580, 0.6930041 for $n = 1, 2, 3$, then 0.6931460474 for $n = 5$ (error $1.1 \times 10^{-6}$) and 0.693147180550 for $n = 10$ (error $1.0 \times 10^{-11}$). The bound of part 2 is $1.13 \times 10^{-15}$ for $n = 14$ and $1.18 \times 10^{-16}$ for $n = 15$, so 15 terms give an error below $10^{-15}$. In `float64` the sum then agrees with $\ln 2$ to the last digit.
4. $t = (m - 1)/(m + 1)$. For $m \in [1/\sqrt2, \sqrt2)$, $|t| \le (\sqrt2 - 1)/(\sqrt2 + 1) = 3 - 2\sqrt2 = 0.172$, so each new term is smaller by a factor $t^2 < 0.03$.
:::

::: solution exr:elem-hyperbolic
1. Put $y = x$ in part 3 of @prop:elem-hyperbolic.
2. $\tanh' = 1/\cosh^2 > 0$, as in @chk:elem-hyperbolic, so $\tanh$ is strictly increasing. $|\sinh x| < \cosh x$, so $|\tanh x| < 1$, and $\tanh x \to \pm 1$ as $x \to \pm\infty$; @thm:intermediate-value gives the image $(-1, 1)$. To solve $\tanh x = y$ put $u = e^{2x}$: then $y = (u - 1)/(u + 1)$, so $u = (1 + y)/(1 - y)$ and $x = \tfrac12 \ln \frac{1 + y}{1 - y}$.
3. $\operatorname{artanh} y = L(y)/2 = y + y^3/3 + y^5/5 + \cdots$ for $|y| < 1$.
:::

::: solution exr:elem-tan-addition
1. Divide the two formulas of @eq:elem-addition: $\tan(x + y) = \dfrac{\sin x \cos y + \cos x \sin y}{\cos x \cos y - \sin x \sin y}$, and divide the top and the bottom by $\cos x \cos y$.
2. Let $a = \arctan \tfrac12$ and $b = \arctan \tfrac13$. Both lie in $(0, \pi/4)$, since $\arctan$ is increasing and $\arctan 1 = \pi/4$, so $a + b \in (0, \pi/2)$. Then $\tan(a + b) = \frac{1/2 + 1/3}{1 - 1/6} = 1$, and $\tan$ is injective on $(-\pi/2, \pi/2)$, so $a + b = \pi/4$.
3. Let $a = \arctan \tfrac15$ and $b = \arctan \tfrac1{239}$. Then $\tan 2a = \frac{2/5}{1 - 1/25} = \frac5{12}$ and $\tan 4a = \frac{10/12}{1 - 25/144} = \frac{120}{119}$. Since $\tan 2a < 1$, $2a < \pi/4$, so $4a \in (0, \pi/2)$, and $4a - b \in (-\pi/2, \pi/2)$. Finally $\tan(4a - b) = \frac{120/119 - 1/239}{1 + 120/(119 \cdot 239)} = \frac{120 \cdot 239 - 119}{119 \cdot 239 + 120} = \frac{28561}{28561} = 1$.
:::

::: hint exr:elem-addition-series
Both series converge absolutely, so @thm:cauchy-product applies. The terms of degree $2n + 1$ in $\sin x \cos y$ are $(-1)^n x^{m} y^{2n+1-m}/(m!\,(2n + 1 - m)!)$ for odd $m$, and those in $\cos x \sin y$ are the same for even $m$. Together they are $\frac{(-1)^n}{(2n + 1)!} \sum_{m=0}^{2n+1} \binom{2n+1}{m} x^m y^{2n+1-m} = \frac{(-1)^n (x + y)^{2n+1}}{(2n + 1)!}$.
:::

::: hint exr:elem-log-integral-route
1. By @thm:ftc-first and the chain rule, the derivative of $x \mapsto L(xy)$ is $y/(xy) = 1/x = L'(x)$, so $L(xy) - L(x)$ is constant; put $x = 1$. 2. $L' = 1/x > 0$; $L(2) > 0$ and $L(1/x) = -L(x)$, so $L$ takes values beyond each bound in both directions, and @thm:intermediate-value does the rest. 3. @thm:inverse-derivative gives $E' = 1/L'(E) = E$.
:::

::: hint exr:elem-functional-equation
1. $f(x) = f(x/2)^2 \ge 0$, and if $f(x_0) = 0$ then $f(x) = f(x_0) f(x - x_0) = 0$ for all $x$. Then $f(0) = f(0)^2$ gives $f(0) = 1$. 2. $f(n) = a^n$ by induction, and $f(p/q)^q = f(p)$. 3. Two continuous functions that agree on the rationals agree everywhere, since each real number is a limit of rationals. 4. $h(t) = g(e^t)$ satisfies $h(s + t) = h(s) + h(t)$; apply part 3 to $\exp \circ h$. The answer is $g = c \ln$ for a constant $c$.
:::

::: hint exr:elem-e-bounds
1. $e - (1 + 1/n)^n < (1 + 1/n)^{n+1} - (1 + 1/n)^n = (1 + 1/n)^n / n < e/n$. 2. $n \ln(1 + 1/n) = 1 - \frac{1}{2n} + \varepsilon_n$ with $|\varepsilon_n| \le 1/n^2$, so $(1 + 1/n)^n = e \cdot e^{-h_n}$ with $n h_n \to \tfrac12$; use $(1 - e^{-h})/h \to 1$. 3. Ten terms $1/k!$, $k \le 9$, against $n$ of about $1.4 \times 10^6$.
:::

::: hint exr:elem-pi-three
1. With $x = \pi/n$: $\frac{2 s_n t_n}{s_n + t_n} = \frac{2n \sin x \tan x}{\sin x + \tan x} = 2n \frac{\sin x}{1 + \cos x} = t_{2n}$, and $s_n t_{2n} = 2n^2 \sin x \tan(x/2) = 4 n^2 \sin^2(x/2) = s_{2n}^2$. 2. $s_{12} = 3.1058285$, $t_{12} = 3.2153903$, $s_{24} = 3.1326286$, $t_{24} = 3.1596599$. 3. $s_{2n} > s_n$, and $t_{2n} - s_n = s_n (t_n - s_n)/(s_n + t_n) < (t_n - s_n)/2$.
:::

::: hint exr:elem-float-cos-tan
1. Use $\cos(r + k\pi/2)$: the four cases return $\cos r$, $-\sin r$, $-\cos r$, $\sin r$. 2. $1/(6.123 \times 10^{-17}) = 1.633 \times 10^{16}$; Go prints `1.6331239353195392e+16`. 3. $\cos(\pi/2 - h) = \sin h \approx h$; Go prints `6.123233995736757e-17`.
:::
