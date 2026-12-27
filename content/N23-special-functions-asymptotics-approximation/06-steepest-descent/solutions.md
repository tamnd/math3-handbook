---
title: Solutions
---

## Check yourself

::: answer chk:sdpt-opening
1. $|t| \le \frac{2}{\sqrt n} = 0.02$ is enough. The missing part is about $1 - \operatorname{erf}(2) = 0.47\%$.
2. For small $t$ the function is about $e^{-nt^4}$, so the width is of order $n^{-1/4}$.
3. The second one. The integral is the real part of $\int_0^1 e^{ixt^2} \, dt$.
:::

::: answer chk:sdpt-laplace
1. $\mu = 3$ and $\alpha = \frac32$, with $p_0 = q_0 = 1$. The first term is $\frac13 \, \Gamma(\frac12) \, x^{-1/2} = \frac{\sqrt\pi}{3} \, x^{-1/2}$.
2. $\varphi_2 = 1$, $\varphi_3 = 0$ and $\varphi_4 = 1$, so $A = -\frac18$.
3. Without it $\varphi$ can come back to values near $\varphi(a)$ far away, and then these parts count too. For $\varphi(t) = \frac{t}{1 + t^2}$ we have $\varphi(t) > 0 = \varphi(0)$, but the infimum over $[c, \infty)$ is 0.
:::

::: answer chk:sdpt-laplace-use
1. $\binom{2n}{n} = \frac{(2n)!}{(n!)^2}$. The powers and roots give $\frac{4^n}{\sqrt{\pi n}}$. The brackets give $\big( 1 + \frac{1}{24n} \big) \big( 1 + \frac{1}{12n} \big)^{-2} = 1 + \frac{1}{24n} - \frac{1}{6n} + O(n^{-2}) = 1 - \frac{1}{8n} + O(n^{-2})$.
2. $\frac1\pi \int_0^\pi (x^2 + 2xr \cos\theta + r^2 \cos^2 \theta) \, d\theta = x^2 + \frac{r^2}2 = \frac{3x^2 - 1}{2} = P_2(x)$.
3. The Hessian matrix has the rows $(2, 1)$ and $(1, 2)$, so $\det H = 3$ and the value is $\frac{2\pi}{\sqrt3 \, x}$. It is exact: with $u = \frac{u'}{\sqrt x}$ and $v = \frac{v'}{\sqrt x}$ the integral is $\frac1x$ times a constant.
:::

::: answer chk:sdpt-stationary
1. The first one is of order $\frac1x$, since $\big| \frac{e^{ix} - 1}{ix} \big| \le \frac2x$. The second one is of order $x^{-1/2}$, because 0 is a stationary point.
2. The only stationary point in the support is 0, with $\varphi(0) = 1$ and $\varphi''(0) = -1$. The leading term is $g(0) \, \sqrt{\frac{2\pi}x} \, e^{i(x - \pi/4)}$.
3. Smoothness of $h$ makes $\int \xi^{2N} |\hat h(\xi)| \, d\xi$ finite for each $N$. If $h$ has only a few derivatives, then only a few terms are allowed.
:::

::: answer chk:sdpt-paths
1. For $z^2 - 2z$ the saddle point is 1 with $f'' = 2$, so the directions are $\pm i$. For $\cos z$ the saddle points are $k\pi$ with $f'' = -\cos k\pi$. For even $k$ the directions are $\pm 1$, and for odd $k$ they are $\pm i$.
2. The function $\operatorname{Re} f$ there is $\cos s < 1$. So these points are in the valley above $2\pi i$.
3. A path of steepest descent has $f''(z_0) \, \omega^2 < 0$. Here only the real part must be negative, so $\omega$ may differ from this direction by any angle below $\frac\pi4$. The rest of the path only has to stay lower.
:::

::: answer chk:sdpt-airy
1. The leading terms give $\mathrm{Bi}' \approx \sqrt x \, \mathrm{Bi}$ and $\mathrm{Ai}' \approx -\sqrt x \, \mathrm{Ai}$. So the Wronskian is about $2\sqrt x \, \mathrm{Ai} \, \mathrm{Bi} \approx 2\sqrt x \cdot \frac{1}{2\pi \sqrt x} = \frac1\pi$. The Wronskian is constant, since the equation has no term with $w'$. So it is equal to its limit $\frac1\pi$.
2. $\frac{5 \cdot 7 \cdot 9 \cdot 11}{216^2 \cdot 2} = \frac{3465}{93312} = \frac{385}{10368}$. For the other form, $\Gamma(\frac{13}2) = \frac{10395}{64} \sqrt\pi$ and $\frac{4}{729} \cdot \frac{10395}{64} \cdot \frac{1}{24} = \frac{385}{10368}$.
3. The expansion says that $\mathrm{Ai}(x)$ has no zeros for large $|x|$ in the sector. On the negative axis there are infinitely many. There $\mathrm{Ai}$ is a sum of two terms of the same size. The constants in the error terms depend on $\delta$, and they become infinite for $\delta \to 0$.
:::

::: answer chk:sdpt-examples
1. The path does not cross $-\alpha$. There $\operatorname{Re} f = \alpha - \tanh\alpha > 0$, more than at $\alpha$.
2. $\cosh\alpha = 2$ gives $\alpha = 1.316958$ and $\tanh\alpha = 0.866025$. The formula gives $J_{100}(50) \approx 1.118 \cdot 10^{-21}$. The value is $1.1159 \cdot 10^{-21}$.
3. For $w = ib$ the exponent $n(\sinh w - w) = in(\sin b - b)$ is imaginary. So the integrand has the modulus 1 on this segment, and there is no peak.
:::

::: answer chk:sdpt-uniform
1. $E$ is 0 if $h' = 0$, that is for $g(t) = g(0) + g'(0) \, t$. Conversely, if $E = 0$ for all $a$, then $\int_a^\infty h'(t) \, e^{-xt^2} \, dt = 0$ for all $a$, and so $h' = 0$. So exactly for the functions $g$ of degree at most 1.
2. The quotient is $\frac{x}{a + x}$. For $a = x$ it is $\frac12$, so the statement is not uniform for $a \ge 0$. For $0 \le a \le 1$ the quotient differs from 1 by $\frac{a}{a + x} \le \frac1x$, so it is uniform there.
3. $\alpha - \tanh\alpha = \frac{\alpha^3}3 + O(\alpha^5)$, so $\zeta^{3/2} \sim \frac{\alpha^3}2$ and $\zeta \sim 2^{-2/3} \alpha^2$. Then $\frac{4\zeta}{\tanh^2 \alpha} \to 2^{4/3}$, and the fourth root is $2^{1/3}$.
:::

::: answer chk:sdpt-computing
1. Ten values, with $h = 0.1$ and the error $2.2 \cdot 10^{-11}$.
2. For $N \to \infty$ the sum tends to the infinite trapezoidal sum with the step $h$. This sum has its own error of the order $e^{-2\pi a/h}$.
3. Then $\operatorname{Arg} \zeta \to \frac\pi2$ and $\operatorname{Re} \zeta \to 0$, so the integrand loses its decay. The strip that we may use becomes narrow, and the step must tend to 0. At $\operatorname{Arg} x = \frac\pi3$ the integral no longer converges absolutely.
:::

::: answer chk:sdpt-link-coefficients
1. $a_n = \frac{1}{n!}$, and $\frac{e^r}{r^n}$ is smallest at $r = n$. So $\frac{1}{n!} \le \frac{e^n}{n^n}$, that is $n! \ge \big( \frac ne \big)^n$.
2. The factor $\sqrt{2\pi n}$.
:::

## Solutions

::: solution exr:sdpt-sine
Put $u = \sin t$. The integral is $\int_0^1 e^{-xu} (1 - u^2)^{-1/2} \, du$, and $(1 - u^2)^{-1/2} = 1 + \frac{u^2}2 + \frac{3u^4}8 + \cdots$. Watson's lemma (@thm:asxp-watson) gives
$$ \int_0^{\pi/2} e^{-x \sin t} \, dt = \frac1x + \frac{1}{x^3} + \frac{9}{x^5} + O(x^{-7}) . $$
At $x = 10$ the sum of three terms is $0.10109$. The error is $-3.6 \cdot 10^{-5}$.
:::

::: solution exr:sdpt-beta
We have $\varphi(t) = -\ln(1 - t^2) = t^2 + \frac{t^4}2 + \cdots$, so $\varphi_2 = 2$, $\varphi_3 = 0$ and $\varphi_4 = 12$. With $g = 1$, $A = -\frac{12}{8 \cdot 4} = -\frac38$, and $\sqrt{\frac{2\pi}{n\varphi_2}} = \sqrt{\frac\pi n}$. The values for $n = 10$, $100$ and $1000$ are $0.539480$, $0.1765807$ and $0.05602889$. The errors are $-1.0 \cdot 10^{-3}$, $-3.5 \cdot 10^{-6}$ and about $-1.1 \cdot 10^{-8}$. The relative error falls like $\frac{1}{n^2}$.
:::

::: solution exr:sdpt-reciprocal
1. $\varphi(t) = t + \frac1t$ has its minimum at 1 with $\varphi(1) = 2$, $\varphi_2 = 2$, $\varphi_3 = -6$ and $\varphi_4 = 24$. So $A = -\frac{24}{32} + \frac{5 \cdot 36}{24 \cdot 8} = \frac{3}{16}$, and
$$ \int_0^\infty e^{-x(t + 1/t)} \, dt = \sqrt{\frac\pi x} \, e^{-2x} \Big( 1 + \frac{3}{16x} + O \Big( \frac1{x^2} \Big) \Big) . $$
2. The leading term is $1.155275 \cdot 10^{-9}$, too small by $1.8\%$. With the correction we get $1.176936 \cdot 10^{-9}$, too large by $0.028\%$.
:::

::: solution exr:sdpt-directions
1. $f'(z) = 1 - z^2$, so the saddle points are $\pm 1$ with the values $f(\pm1) = \pm\frac23$. Since $f''(z) = -2z$, we have $f''(1) = -2$ and the directions $\pm 1$. At $-1$ we have $f''(-1) = 2$ and the directions $\pm i$.
2. The path is the real axis. On it $f'(z) > 0$ for $-1 < z < 1$. So $f$ falls from $\frac23$ to $-\frac23$ on the way to $-1$. There $f' = 0$, and to the left of $-1$ the function $f$ rises again. So the path ends in the other saddle point and not at infinity.
3. With $z = a + ib$ we have $\operatorname{Im} f = b \, \big( 1 - a^2 + \frac{b^2}3 \big)$. So the paths from $-1$ are the two halves of the left branch of $a^2 = 1 + \frac{b^2}3$. They have the directions $e^{\pm 2\pi i/3}$ at infinity. There $z^3$ is close to $|z|^3$ and $\operatorname{Re} f \to -\infty$. The valleys at infinity are the sectors around the directions $1$ and $e^{\pm 2\pi i/3}$, and these paths end in the last two.
:::

::: solution exr:sdpt-gamma-forms
1. With $t = xe^w$ we have $dt = xe^w \, dw$ and $t^x e^{-t} = x^x e^{x(w - e^w)}$. This gives the first formula. For $\Gamma(x) = \int_0^\infty t^x e^{-t} \, \frac{dt}t$ use $\frac{dt}t = dw$.
2. The function $\varphi(w) = e^w - w$ has its minimum at 0 with $\varphi_2 = \varphi_3 = \varphi_4 = 1$. For $g = 1$ we get $A = -\frac18 + \frac{5}{24} = \frac1{12}$. For $g = e^w$ the two terms $\frac12 - \frac12$ are added, and $A = \frac{1}{12}$ again. For $\varphi(s) = s - \ln s$ and $g = \frac1s$ we have $g'(1) = -1$, $g''(1) = 2$, $\varphi_2 = 1$, $\varphi_3 = -2$ and $\varphi_4 = 6$. So $A = 1 - 1 - \frac34 + \frac56 = \frac1{12}$.
3. The second and the third integral are the same integral in two variables. By $\Gamma(x + 1) = x \, \Gamma(x)$ the first integral is equal to the second one. So all three have the same expansion, and its coefficients are unique.
:::

::: solution exr:sdpt-wallis
1. With $\theta = \frac\pi2 - t$ we have $W_n = \int_0^{\pi/2} \cos^n t \, dt = \frac12 \int_{-\pi/2}^{\pi/2} e^{-n\varphi(t)} \, dt$, where $\varphi(t) = -\ln \cos t = \frac{t^2}2 + \frac{t^4}{12} + \cdots$. So $\varphi_2 = 1$, $\varphi_3 = 0$, $\varphi_4 = 2$ and $A = -\frac14$. For $n = 10$ this gives $0.386424$, and $W_{10} = 0.386563$.
2. The product of the two forms is
$$ \frac{\pi}{2n} \Big( 1 - \frac1n \Big)^{-1/2} \Big( 1 - \frac{1}{4n} \Big) \Big( 1 - \frac{1}{4(n-1)} \Big) \big( 1 + O(n^{-2}) \big) = \frac{\pi}{2n} \Big( 1 + \frac{1}{2n} - \frac{1}{4n} - \frac{1}{4n} + O(n^{-2}) \Big) , $$
and the terms with $\frac1n$ cancel, as they must.
:::

::: solution exr:sdpt-fresnel-tail
1. We integrate by parts two times, first with $e^{it^2} = \frac{1}{2it} \big( e^{it^2} \big)'$:
$$ \int_x^\infty e^{it^2} \, dt = - \frac{e^{ix^2}}{2ix} + R , \qquad R = \frac{1}{2i} \int_x^\infty \frac{e^{it^2}}{t^2} \, dt = \frac{1}{2i} \Big( - \frac{e^{ix^2}}{2ix^3} + \frac{3}{2i} \int_x^\infty \frac{e^{it^2}}{t^4} \, dt \Big) . $$
The bracket is at most $\frac{1}{2x^3} + \frac{1}{2x^3} = \frac{1}{x^3}$, so $|R| \le \frac{1}{2x^3}$. And $-\frac{1}{2ix} = \frac{i}{2x}$.
2. The real part of $\frac{i}{2x} \, e^{ix^2}$ is $-\frac{\sin x^2}{2x}$. So by @prop:res-fresnel
$$ \int_0^5 \cos(t^2) \, dt \approx \sqrt{\frac\pi8} + \frac{\sin 25}{10} = 0.6266571 - 0.0132352 = 0.6134219 . $$
The error is $0.00196$, and the bound is $\frac{1}{250} = 0.004$.
:::

::: solution exr:sdpt-cubic-phase
Let $0 \le \theta \le \frac\pi6$. For $z = re^{i\theta}$ we have $|e^{ixz^3}| = e^{-xr^3 \sin 3\theta}$. Since $\sin 3\theta \ge \frac{6\theta}\pi$, the integral over the arc $|z| = R$ of this sector is at most
$$ \int_0^{\pi/6} R \, e^{-6xR^3\theta/\pi} \, d\theta \le \frac{\pi}{6xR^2} \to 0 . $$
By Cauchy's theorem the improper integral $\int_0^\infty e^{ixt^3} \, dt$ exists. It is equal to the integral over the ray with the angle $\frac\pi6$, where $z^3 = ir^3$:
$$ \int_0^\infty e^{ixt^3} \, dt = e^{i\pi/6} \int_0^\infty e^{-xr^3} \, dr = e^{i\pi/6} \, \Gamma \big( \tfrac43 \big) \, x^{-1/3} . $$
The part over $[1, \infty)$ has no stationary point. One integration by parts with $e^{ixt^3} = \frac{1}{3ixt^2} \big( e^{ixt^3} \big)'$ gives
$$ \Big| \int_1^\infty e^{ixt^3} \, dt \Big| \le \frac{1}{3x} + \int_1^\infty \frac{2}{3xt^3} \, dt = \frac{2}{3x} . $$
For $x = 100$ the main term is $0.16661 + 0.09619i$, and the integral is $0.16490 + 0.09333i$.
:::

::: solution exr:sdpt-middle-trinomial
1. $T_n$ is the constant term of $z^{-n} (1 + z + z^2)^n = (z^{-1} + 1 + z)^n$. For $z = e^{i\theta}$ this is $(1 + 2\cos\theta)^n$, and the mean over the circle gives the constant term.
2. For $\frac\pi2 \le |\theta| \le \pi$ we have $|1 + 2\cos\theta| \le 1$. So this part is at most 1, and against $3^n n^{-1/2}$ it is exponentially small, with any sign. For $|\theta| < \frac\pi2$ the integrand is $e^{-n\varphi}$ with
$$ \varphi(\theta) = -\ln(1 + 2\cos\theta) = -\ln 3 + \frac{\theta^2}3 + \frac{\theta^4}{36} + \cdots . $$
So $\varphi_2 = \frac23$, $\varphi_3 = 0$, $\varphi_4 = \frac23$ and $A = -\frac23 \cdot \frac{9}{32} = -\frac{3}{16}$. The leading term is $\frac{1}{2\pi} \, 3^n \sqrt{\frac{3\pi}n} = \frac{3^{n+1/2}}{2\sqrt{\pi n}}$. For $n = 30$ we have $T_{30} = 18252025766941$, and the leading term is $1.83668 \cdot 10^{13}$, too large by $0.63\%$.
:::

::: solution exr:sdpt-legendre-large
We take $x = \cosh a$ and $r = \sinh a$ in @eq:sdpt-legendre-integral, and $\varphi(\theta) = -\ln(\cosh a + \sinh a \cos\theta)$. The argument of the logarithm falls from $e^a$ at $\theta = 0$ to $e^{-a} > 0$ at $\theta = \pi$. So $\varphi$ is smallest at 0, with $\varphi(0) = -a$. Also $\cosh a + \sinh a \cos\theta = e^a - \frac12 \sinh a \; \theta^2 + O(\theta^4)$, so $\varphi_2 = e^{-a} \sinh a$. The integrand is even in $\theta$. By @cor:sdpt-interior the integral over $(-\pi, \pi)$ is asymptotic to $e^{na} \sqrt{\frac{2\pi e^a}{n \sinh a}}$, and
$$ P_n(\cosh a) \sim \frac{1}{2\pi} \, e^{na} \sqrt{\frac{2\pi e^a}{n \sinh a}} = \frac{e^{(n + 1/2)a}}{\sqrt{2\pi n \sinh a}} . $$
For $a = 1$ and $n = 20$ the quotient of the two sides is $0.99578$.
:::

::: solution exr:sdpt-constant-phase
1. $\frac{d}{ds} f(\gamma(s)) = f'(\gamma(s)) \, \gamma'(s)$ is a complex number with the modulus $|f'(\gamma(s))|$. So its real part is at least $-|f'|$. Equality holds exactly if $f' \gamma' = -|f'|$, that is for $\gamma' = -\frac{|f'|}{f'} = -\frac{\overline{f'}}{|f'|}$.
2. Then $f' \gamma'$ is real, so $\frac{d}{ds} \operatorname{Im} f(\gamma(s)) = \operatorname{Im} (f' \gamma') = 0$.
3. Now $f' \gamma'$ is real for all $s$ and has the modulus $|f'| \ne 0$. So it is $-|f'|$ for all $s$ or $|f'|$ for all $s$, because it is continuous. By part 1, applied to $f$ and to $-f$, this is the fastest fall or the fastest rise.
:::

::: solution exr:sdpt-square
1. We can put $g = 1$ on the square and $g = 0$ outside. Then $\varphi = s + t + st$ is smallest on the square at the corner $(0, 0)$. But the gradient there is $(1, 1)$ and not 0, and $g$ is not continuous there.
2. The integral over $t$ is elementary:
$$ Q(x) = \int_0^1 e^{-xs} \, \frac{1 - e^{-x(1+s)}}{x(1 + s)} \, ds . $$
With $u = xs$ we have $\int_0^\infty \frac{e^{-xs}}{x(1 + s)} \, ds = \frac{1}{x^2} \, S \big( \frac1x \big)$. So $\frac{1}{x^2} S \big( \frac1x \big) - Q(x)$ consists of two positive parts:
$$ \int_1^\infty \frac{e^{-xs}}{x(1 + s)} \, ds \le \frac{e^{-x}}{2x^2} , \qquad \int_0^1 \frac{e^{-x} e^{-2xs}}{x(1 + s)} \, ds \le \frac{e^{-x}}{2x^2} . $$
3. The difference is beyond all orders, so $Q(x) \sim \sum_{n=0}^\infty (-1)^n n! \, x^{-n-2}$. For $x = 10$ we have $Q = 0.0091559$ and $\frac{1}{100} \, S(0.1) = 0.0091563$.
:::

::: solution exr:sdpt-airy-fourier
1. Let $y$ be real. We turn the ray of $C$ in @eq:sdpt-airy-integral from the angle $\frac\pi3$ to $\frac\pi2$. For $t = R \, e^{i(\pi/2 - \eta)}$ with $0 \le \eta \le \frac\pi6$ we have $\operatorname{Re} t^3 = -R^3 \sin 3\eta \le -\frac{6\eta R^3}\pi$ and $|\operatorname{Re} yt| = |y| R \sin\eta \le |y| R \eta$. So for $R^2 \ge \pi |y|$ the real part of the exponent is at most $-\frac{2\eta R^3}{\pi} + |y| R \eta \le -\frac{\eta R^3}\pi$. The integral over the arc is at most $R \int_0^\infty e^{-\eta R^3/\pi} \, d\eta = \frac{\pi}{R^2} \to 0$. The lower ray is the mirror image. So the improper integral over the imaginary axis exists. With $t = is$ on it, and then $-s$ in place of $s$, we get
$$ \mathrm{Ai}(y) = \frac{1}{2\pi} \int_{-\infty}^\infty e^{i(s^3/3 + ys)} \, ds . $$
In the given integral put $t = x^{-1/3} s$. The exponent becomes $i \big( \frac{s^3}3 + a x^{2/3} s \big)$.
2. For $\varphi(t) = \frac{t^3}3 - t$ the stationary points are $\pm1$ with $\varphi(\pm1) = \mp\frac23$ and $\varphi''(\pm1) = \pm2$. The two terms are
$$ \sqrt{\frac\pi x} \, \Big( e^{-2ix/3 + i\pi/4} + e^{2ix/3 - i\pi/4} \Big) = 2 \sqrt{\frac\pi x} \cos \Big( \frac{2x}3 - \frac\pi4 \Big) . $$
In @eq:sdpt-airy-minus the argument is $x^{2/3}$, so $\zeta = \frac{2x}3$. The leading term of $2\pi x^{-1/3} \, \mathrm{Ai}(-x^{2/3})$ is $\frac{2\pi x^{-1/3}}{\sqrt\pi \, x^{1/6}} \cos \big( \frac{2x}3 - \frac\pi4 \big)$, the same function.
:::

::: solution exr:sdpt-moving-minimum
1. The function $\frac{1}{\sqrt t}$ has no minimum. It decreases to 0 as $t \to \infty$, and there $g$ is small. The integrand is largest where $t + \frac{x}{\sqrt t}$ is smallest: $1 = \frac x2 \, t^{-3/2}$, so $t = t_0 = (x/2)^{2/3}$. This point moves with $x$.
2. The two parts of the exponent have the same size if $t$ is of the order $x^{2/3}$. With $t = x^{2/3} s$
$$ G(x) = x^{2/3} \int_0^\infty e^{-x^{2/3} \varphi(s)} \, ds , \qquad \varphi(s) = s + \frac{1}{\sqrt s} . $$
Now $\varphi$ is fixed, and the large parameter is $X = x^{2/3}$. The minimum is at $s_0 = 2^{-2/3}$, and $t_0 = X s_0$. Since $s_0^{-3/2} = 2$, we have $s_0^{-1/2} = 2s_0$ and $\varphi(s_0) = 3s_0$. In the same way
$$ \varphi_2 = \frac34 \, s_0^{-5/2} = \frac{3}{2 s_0} , \qquad \varphi_3 = - \frac{15}{8} \, s_0^{-7/2} = - \frac{15}{4 s_0^2} , \qquad \varphi_4 = \frac{105}{16} \, s_0^{-9/2} = \frac{105}{8 s_0^3} . $$
So $A = \frac{1}{s_0} \big( {-\frac{105}{144}} + \frac{1125}{1296} \big) = \frac{5}{36 s_0}$, and $\frac AX = \frac{5}{36 t_0}$. The factor in front is $X \sqrt{\frac{2\pi}{X\varphi_2}} = \sqrt{\frac{4\pi X s_0}{3}} = 2 \sqrt{\frac{\pi t_0}3}$. By @cor:sdpt-interior this is the statement. For $x = 100$ the quotient of $G(x)$ and the leading term is $1.0101611$, and the bracket gives $1.0102334$.
:::

::: solution exr:sdpt-airy-zeros
1. For $x > 0$ the integrand of @eq:sdpt-airy-cosh is positive, so $\mathrm{Ai}(x) > 0$. For $0 \le x \le 1$ the power series of N4 (@eq:frob-ai-bi) give
$$ \mathrm{Ai}(-x) = \mathrm{Ai}(0) \Big( 1 - \frac{x^3}{2 \cdot 3} + \cdots \Big) + |\mathrm{Ai}'(0)| \Big( x - \frac{x^4}{3 \cdot 4} + \cdots \Big) . $$
In both brackets the terms have alternating signs, and their size decreases. So $\mathrm{Ai}(-x) > 0$. This settles $\zeta \le \frac23$. For $\frac23 \le \zeta \le \frac\pi4$ we use @eq:sdpt-airy-bound: $W(\zeta) \ge \cos \big( \zeta - \frac\pi4 \big) - \frac{0.115}{\zeta} > \frac{1}{\sqrt2} - 0.18 > 0$.
2. At $\zeta_j$ the cosine in @eq:sdpt-airy-bound is $(-1)^j$, and $\frac{0.115}{\zeta_j} < 0.15$.
3. The equation is part 3 of @exr:asxp-liouville. For $\zeta > \zeta_0$ the factor $q(\zeta) = 1 + \frac{5}{36\zeta^2}$ is less than $m^2$ with $m = 1.107$. Let $p < p'$ be two zeros with no zero between them, and let $W > 0$ there (otherwise take $-W$). Suppose that $p' - p < \frac\pi m$. Then $s(\zeta) = \sin(m(\zeta - p))$ is positive on $(p, p']$, and
$$ (W's - Ws')' = W''s - Ws'' = (m^2 - q) \, W s \ge 0 \qquad \text{on } [p, p'] . $$
So $W's - Ws'$ does not decrease. At $p$ it is 0, and at $p'$ it is $W'(p') \, s(p')$. A nonzero solution cannot have $W = W' = 0$ at a point, so $W'(p') < 0$, and the value is negative. This is a contradiction. So $p' - p \ge \frac\pi m > \frac{9\pi}{10}$.
4. By part 1 a real zero $-x$ of $\mathrm{Ai}$ has $\zeta > \zeta_0$, and by part 2 it is no $\zeta_j$. By part 2 the interval $(\zeta_{k-1}, \zeta_k)$ contains a zero for each $k \ge 1$. All zeros are simple, so $W$ changes its sign at each of them, and their number in the interval is odd. Three zeros need a length of at least $\frac{18\pi}{10} > \pi$. So there is exactly one. Let $\zeta = \big( k - \frac14 \big) \pi + v$ be this zero. The center of the interval is $\big( k - \frac14 \big) \pi$, so $|v| < \frac\pi2$ and
$$ \frac{2|v|}\pi \le |\sin v| = \big| \cos \big( \zeta - \tfrac\pi4 \big) \big| \le \frac{0.115}\zeta . $$
So $v = O(\frac1k)$, and $\zeta = \big( k - \frac14 \big) \pi \, \big( 1 + O(k^{-2}) \big)$. With $a_k = - \big( \frac{3\zeta}2 \big)^{2/3}$ and $\frac32 \big( k - \frac14 \big) \pi = \frac{3\pi(4k-1)}8$ this is the formula.

| $k$ | $a_k$ | $-(3\pi(4k-1)/8)^{2/3}$ |
| --- | --- | --- |
| $1$ | $-2.3381074$ | $-2.3202508$ |
| $2$ | $-4.0879494$ | $-4.0818100$ |
| $3$ | $-5.5205598$ | $-5.5171639$ |
| $10$ | $-12.8287768$ | $-12.8281442$ |
:::

::: solution exr:sdpt-debye-oscillating
The exponent in @eq:sdpt-bessel-contour is $nf(w)$ with $f(w) = \frac{\sinh w}{\cos\beta} - w$. The points $\pm i\beta$ are saddle points, with
$$ f(\pm i\beta) = \pm i(\tan\beta - \beta) , \qquad f''(\pm i\beta) = \pm i \tan\beta . $$

*The path.* The given path runs from $c - i\pi$ to $c + i\pi$ with $c = \delta(\pi - \beta)$, and it goes through both saddle points. Let $u = \delta(|v| - \beta)$. On it
$$ \operatorname{Re} f = \frac{\sinh u \cos v}{\cos\beta} - u = u \, \Big( \frac{\sinh u}{u} \cdot \frac{\cos v}{\cos\beta} - 1 \Big) . $$
We show that this is negative for $|v| \ne \beta$, if $\delta$ is small. For $|v| < \beta$ we have $u < 0$ and $\cos v > \cos\beta$, so the bracket is positive. For $|v| > \beta$ we have $u > 0$, and we need a negative bracket. This is clear if $\cos v \le 0$. Let $\cos v > 0$. The quotient $\frac{\cos\beta - \cos v}{|v| - \beta}$ is positive for $\beta < |v| \le \frac\pi2$, and it tends to $\sin\beta > 0$ for $|v| \to \beta$. So it is at least some $\kappa > 0$. If $\delta \pi \le 1$, then $u \le 1$ and $\frac{\sinh u}u \le 1 + u^2$. So with $\varepsilon = |v| - \beta$ the bracket is at most
$$ (1 + \delta^2 \varepsilon^2) \Big( 1 - \frac{\kappa\varepsilon}{\cos\beta} \Big) - 1 \le \varepsilon \, \Big( \delta^2 \varepsilon - \frac{\kappa}{\cos\beta} \Big) < 0 $$
for a small $\delta$, since $\varepsilon \le \pi$.

*The two terms.* We split the path at $v = 0$, where $\operatorname{Re} f < 0$. Each half contains one saddle point with $\operatorname{Re} f = 0$, and $\operatorname{Re} f < 0$ on the rest, so @thm:sdpt-saddle applies. For small $\delta$ the direction $\omega$ at $i\beta$ is near $i$, on the side of $1$, and at $-i\beta$ it is near $i$ on the side of $-1$. At $i\beta$ the product $f'' \omega^2$ has the argument $\frac\pi2 + 2\arg\omega$ between $\pi$ and $\frac{3\pi}2$, so its real part is negative. At $-i\beta$ this holds by symmetry. The roots of @eq:sdpt-saddle, with arguments that differ from $\arg\omega$ by less than $\frac\pi4$, are $e^{i\pi/4}$ and $e^{3i\pi/4}$ times $\sqrt{\frac{2\pi}{n \tan\beta}}$. Let $\psi = n(\tan\beta - \beta) + \frac\pi4$. Since $e^{3i\pi/4} = -e^{-i\pi/4}$, the sum of the two terms is
$$ \frac{1}{2\pi i} \sqrt{\frac{2\pi}{n\tan\beta}} \; \big( e^{i\psi} - e^{-i\psi} \big) = \sqrt{\frac{2}{\pi n \tan\beta}} \, \sin\psi , $$
and $\sin\psi = \cos \big( n(\tan\beta - \beta) - \frac\pi4 \big)$. The errors have the relative size $O(\frac1n)$ in each term. For $\beta = 1$ and $n = 40$ the formula gives $-0.0896554$, and the value is $-0.0894907$.
:::

::: solution exr:sdpt-coefficient-bound
1. For $|\tau| \le r$ we have $p(\tau) = p_0(1 + \varepsilon)$ with $|\varepsilon| \le \frac12$. So the principal power $p(\tau)^{-s}$ with $s = \frac{n+\alpha}\mu$ is holomorphic there, and $|p(\tau)^{-s}| = |p(\tau)|^{-s} \le \big( \frac{2}{p_0} \big)^s$. By Cauchy's estimates (@thm:cif-estimates) the coefficient of $\tau^n$ in $q \, p^{-s}$ is at most $M \big( \frac2{p_0} \big)^s r^{-n}$. By @eq:sdpt-cn the number $c_n$ is $\frac1\mu$ times this coefficient.
2. Let $s = \frac{n + \alpha}\mu$. The bound for the term with the number $n$ is
$$ B_n = \frac M\mu \, \Gamma(s) \, r^{-n} \Big( \frac{2}{p_0 x} \Big)^s . $$
For $0 \le \theta \le 1$ we have $\Gamma(s + \theta) \le \Gamma(s)^{1-\theta} \, \Gamma(s + 1)^\theta = s^\theta \, \Gamma(s)$, because $\Gamma$ is log-convex (@prop:gmfn-gamma-log-convex). With $\theta = \frac1\mu$
$$ \frac{B_{n+1}}{B_n} \le s^{1/\mu} \, \frac1r \Big( \frac{2}{p_0 x} \Big)^{1/\mu} = \Big( \frac{2s}{p_0 r^\mu x} \Big)^{1/\mu} , $$
and this is at most 1 for $s \le \frac12 \, p_0 \, r^\mu x$.
:::

::: solution exr:sdpt-transition
1. Let $|a| \le a^*$, and let $x = n + an^{1/3} > 0$. We use @eq:sdpt-bessel-contour with the path $P$ of @prop:sdpt-cauchy-bessel. It consists of two segments of the length $R$ on the rays with the directions $e^{\mp i\pi/3}$. The exponent is
$$ x \sinh w - nw = n(\sinh w - w) + an^{1/3} \sinh w . $$
We put $w = (2/n)^{1/3} t$. Then
$$ \Big( \frac n2 \Big)^{1/3} J_n(x) = \frac{1}{2\pi i} \int_{P_n} e^{E_n(t, a)} \, dt , $$
where $P_n$ is the part of the path $C$ of @prop:sdpt-airy-integral with $|t| \le (n/2)^{1/3} R$. For a fixed $t$ the first part of the exponent tends to $\frac{t^3}3$ and the second one to $2^{1/3} at$, uniformly for $|a| \le a^*$. For the bound let $K = \max_{|w| \le R} \big| \frac{\sinh w}w \big|$. By @eq:sdpt-cubic-bound with its number $\kappa > 0$
$$ \operatorname{Re} E_n(t, a) \le -\kappa n |w|^3 + a^* K n^{1/3} |w| = -2\kappa |t|^3 + 2^{1/3} a^* K |t| . $$
The exponential of the right side is integrable on $C$ and does not depend on $n$ and $a$. For each $t$ let $D_n(t)$ be the supremum over $|a| \le a^*$ of the difference of $e^{E_n(t, a)}$ (or 0 for $t \notin P_n$) and $e^{t^3/3 + 2^{1/3} at}$. Then $D_n(t) \to 0$, and $D_n$ is at most the sum of two integrable functions, since $-\frac13 |t|^3 \le -2\kappa |t|^3$. By @thm:mct-dominated $\int_C D_n \, |dt| \to 0$. So the limit is uniform, and it is
$$ \frac{1}{2\pi i} \int_C e^{t^3/3 + 2^{1/3} at} \, dt = \mathrm{Ai} \big( {-2^{1/3}} a \big) . $$
2. *No zero up to $n$.* Write $\vartheta = x \frac{d}{dx}$. Bessel's equation (@eq:frob-bessel) is $\vartheta^2 J_n = (n^2 - x^2) J_n$. By the power series $J_n$ and $\vartheta J_n$ are positive for small $x > 0$. As long as $J_n > 0$ and $x \le n$, we have $\vartheta^2 J_n \ge 0$, so $\vartheta J_n$ does not decrease and stays positive. Then $J_n$ increases. So $J_n$ has no zero in $(0, n]$.

*The first zero.* Let $b = 2^{-1/3} |a_1| = 1.855757$, so $a \mapsto \mathrm{Ai}(-2^{1/3} a)$ is positive on $[0, b)$ and has a simple zero at $b$. Let $\varepsilon > 0$ be small. On $[0, b - \varepsilon]$ this function has a positive minimum, and at $b + \varepsilon$ it is negative. By part 1, for all large $n$ the function $J_n(n + an^{1/3})$ is positive for $0 \le a \le b - \varepsilon$ and negative for $a = b + \varepsilon$. So $n + (b - \varepsilon) n^{1/3} < j_n < n + (b + \varepsilon) n^{1/3}$. This holds for each $\varepsilon$.

For $n = 100$ the form gives $100 + 1.855757 \cdot 100^{1/3} = 108.6137$, too small by $0.22$.
:::

::: solution exr:sdpt-airy-program
1. The function `Airy` of the package `examples/N23/steepest` is @eq:sdpt-airy-rule.

```go file=examples/N23/steepest/path.go region=airy
// Airy returns the trapezoidal rule with the step h and the nodes 0, h, ...,
// (n-1)h for the integral of Ai(x) on the path of steepest descent. The
// argument of x must be between -pi/3 and pi/3.
func Airy(x complex128, h float64, n int) complex128 {
    zeta := 2 * x * cmplx.Sqrt(x) / 3
    sum := cmplx.Exp(-zeta) / 2
    for k := 1; k < n; k++ {
        t := complex(float64(k)*h, 0)
        sum += cmplx.Exp(-zeta*cmplx.Cosh(3*t)) * cmplx.Cosh(t)
    }
    return cmplx.Sqrt(3*x) * complex(h/math.Pi, 0) * sum
}
```

With 25 digits $\mathrm{Ai}(2 + i) = 0.0016977668572655 - 0.0407180170532240 \, i$.

| $N$ | $h$ | Result | Relative error |
| --- | --- | --- | --- |
| $5$ | $0.17$ | $0.0016990373 - 0.0407211800 \, i$ | $8.4 \cdot 10^{-5}$ |
| $10$ | $0.1$ | $0.0016977651 - 0.0407180114 \, i$ | $1.5 \cdot 10^{-7}$ |
| $20$ | $0.06$ | $0.0016977669 - 0.0407180171 \, i$ | $2.9 \cdot 10^{-13}$ |

2. Compute with $h$ and $\frac h2$ and the same $Nh$. The number of correct digits doubles, so the difference shows the error of the first result. Then compute with a larger $Nh$, to see that the end of the sum does not matter.
3. The leading term is $0.0011070 - 0.0416495 \, i$, with a relative error of $2.7\%$. With the term $u_1$ the error is $0.57\%$. The expansion is better for larger $|x|$ only.
:::

::: solution exr:sdpt-lean
Let $F(t) = t \, (1 - t^2)^{n+1}$. Then
$$ F'(t) = (1 - t^2)^{n+1} - 2(n + 1) \, t^2 (1 - t^2)^n = (2n + 3)(1 - t^2)^{n+1} - (2n + 2)(1 - t^2)^n , $$
since $t^2 = 1 - (1 - t^2)$. And $F(1) = F(-1) = 0$.

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

open intervalIntegral

theorem peak_recurrence (n : ℕ) :
    (2 * n + 3 : ℝ) * ∫ t in (-1 : ℝ)..1, (1 - t ^ 2) ^ (n + 1)
      = (2 * n + 2 : ℝ) * ∫ t in (-1 : ℝ)..1, (1 - t ^ 2) ^ n := by
  have hd (t : ℝ) : HasDerivAt (fun t : ℝ => t * (1 - t ^ 2) ^ (n + 1))
      ((2 * n + 3 : ℝ) * (1 - t ^ 2) ^ (n + 1)
        - (2 * n + 2 : ℝ) * (1 - t ^ 2) ^ n) t := by
    have h := (hasDerivAt_id t).mul
      ((((hasDerivAt_id t).pow 2).const_sub 1).pow (n + 1))
    refine HasDerivAt.congr_deriv h ?_
    simp only [Pi.pow_apply, id, Nat.add_sub_cancel]
    push_cast
    ring
  have hi (k : ℕ) (c : ℝ) : IntervalIntegrable
      (fun t : ℝ => c * (1 - t ^ 2) ^ k) MeasureTheory.volume (-1) 1 :=
    (by fun_prop : Continuous fun t : ℝ => c * (1 - t ^ 2) ^ k).intervalIntegrable _ _
  have h := integral_eq_sub_of_hasDerivAt (fun t _ => hd t)
    ((hi (n + 1) _).sub (hi n _))
  rw [integral_sub (hi (n + 1) _) (hi n _), integral_const_mul,
    integral_const_mul] at h
  norm_num at h
  linarith
```
:::
