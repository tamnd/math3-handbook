---
title: Solutions
---

## Check yourself

::: answer chk:tech-table
1. $\int_0^1 \frac{dx}{2x + 1} = \big[ \tfrac12 \ln(2x + 1) \big]_0^1 = \tfrac12 \ln 3 \approx 0.5493$, and $\int_0^{\pi/2} \cos 2x \, dx = \big[ \tfrac12 \sin 2x \big]_0^{\pi/2} = 0$.
2. $\ln(1 + e^x)$, by the rule for $g'/g$ with $g = 1 + e^x > 0$.
3. The function $1/x$ is not defined at 0, and $\ln \lvert x \rvert$ is not defined at 0 either. The second form of the fundamental theorem needs an antiderivative on the whole closed interval. The integral $\int_{-1}^1 dx/x$ does not exist as a Riemann integral, since $1/x$ is unbounded near 0.
:::

::: answer chk:tech-partial-fractions
1. $\frac{1}{x^2 - 4} = \frac{1/4}{x - 2} - \frac{1/4}{x + 2}$. The cover-up rule gives $\frac{1}{2 + 2}$ at $x = 2$ and $\frac{1}{-2 - 2}$ at $x = -2$.
2. $\tfrac14 \big[ \ln(x - 2) - \ln(x + 2) \big]_3^5 = \tfrac14 (\ln 3 - \ln 7 + \ln 5) = \tfrac14 \ln \tfrac{15}{7} \approx 0.1905$.
3. It is already a simple part $\frac{Bx + C}{(x^2 + 1)^2}$ with $B = 1$ and $C = 0$. The rule for $g^r g'$ with $g = x^2 + 1$ and $r = -2$ gives the antiderivative $-\frac{1}{2 (x^2 + 1)}$.
:::

::: answer chk:tech-trigonometric
1. $\cos^2 x = \tfrac12 (1 + \cos 2x)$ gives $\frac\pi4$. With $\sin x \cos x = \tfrac12 \sin 2x$, the second integral is $\big[ -\tfrac14 \cos 2x \big]_0^{\pi/2} = \tfrac12$.
2. $\sin 2x \sin 3x = \tfrac12 (\cos x - \cos 5x)$, and both cosines have the integral 0 over $[0, \pi]$. So the integral is 0, as @eq:tech-orthogonality says.
3. With $x = \sin \theta$ for $\theta \in [0, \pi/6]$, $dx = \cos \theta \, d\theta$ and $\sqrt{1 - \sin^2 \theta} = \cos \theta$, since $\cos \theta > 0$ there. The integral is $\int_0^{\pi/6} d\theta = \frac\pi6$. The table gives $\arcsin \tfrac12 - \arcsin 0 = \frac\pi6$ as well.
:::

::: answer chk:tech-improper
1. $\int_0^b x e^{-x^2} \, dx = \tfrac12 (1 - e^{-b^2}) \to \tfrac12$. For $c < 1$, $\int_0^c \frac{dx}{\sqrt{1 - x}} = 2 - 2 \sqrt{1 - c} \to 2$.
2. Yes at $\infty$: $0 < \frac{1}{x^3 + x} \le \frac{1}{x^3}$, and @prop:improper-comparison applies. No at 0: on $(0, 1]$, $\frac{1}{x^3 + x} = \frac{1}{x (1 + x^2)} \ge \frac{1}{2x}$, and $\int_0^1 \frac{dx}{x}$ diverges.
3. No. Part 1 of @exr:tech-tail-not-zero gives a continuous $f \ge 0$ with a convergent integral and $f(n) = 1$ for each $n \ge 2$. If $f$ decreases, or if $f(x)$ has a limit, the limit is 0 (parts 2 and 3).
:::

::: answer chk:tech-integral-test
1. Let $f(x) = \frac{x}{x^2 + 1}$. Then $f'(x) = \frac{1 - x^2}{(x^2 + 1)^2} \le 0$ for $x \ge 1$, so $f$ decreases on $[1, \infty)$. Since $\int_1^b f = \tfrac12 \ln \frac{b^2 + 1}{2} \to \infty$, the series diverges.
2. The partial sum is $1 + \tfrac18 + \tfrac{1}{27} + \tfrac{1}{64} + \tfrac{1}{125} \approx 1.18566$. The tail lies between $\int_6^\infty x^{-3} \, dx = \tfrac{1}{72}$ and $\int_5^\infty x^{-3} \, dx = \tfrac{1}{50}$. So $1.19955 < \sum 1/k^3 < 1.20567$. The sum is about $1.20206$.
3. $H_{1000} \approx \ln 1000 + \gamma + \frac{1}{2000} \approx 6.9078 + 0.5772 + 0.0005 = 7.4855$.
:::

::: answer chk:tech-gaussian
1. Substitute $u = 2x$ on $[-b, b]$ (@cor:ftc-linear-substitution). The integral is $\tfrac12 \int_{-\infty}^\infty e^{-u^2} \, du = \frac{\sqrt \pi}{2}$.
2. $-\tfrac12 e^{-x^2}$ is an antiderivative, so the integral is $\tfrac12$. The factor $x$ is, up to the constant $-2$, the derivative of the inner function $-x^2$, so the rule for $e^{g} g'$ applies. Without the factor $x$ there is no antiderivative in closed form.
3. The lemma is applied on $J = (-T, T)$, an open interval that contains 0, and @prop:zero-derivative-constant is applied on $\mathbb{R}$. Both need $t$ on both sides of 0. The proof can avoid negative $t$: on $[0, T]$ the functions $G$ and $H$ are continuous, and their derivatives on $(0, T)$ have the sum 0, so the mean value theorem gives $G(t) + H(t) = G(0) + H(0)$ for $t \in [0, T]$.
:::

::: answer chk:tech-gamma-stirling
1. $\Gamma(4) = 3! = 6$. The substitution $u = 2t$ gives $\int_0^\infty t^3 e^{-2t} \, dt = \frac{1}{16} \int_0^\infty u^3 e^{-u} \, du = \frac{6}{16} = \frac38$.
2. $W_4 = \frac\pi2 \cdot \frac{1 \cdot 3}{2 \cdot 4} = \frac{3\pi}{16}$ and $W_5 = \frac{2 \cdot 4}{3 \cdot 5} = \frac{8}{15}$.
3. $\sqrt{40\pi} \, (20/e)^{20} \approx 2.4228 \times 10^{18}$. The ratio to $20!$ is about $1.0042$, so the error is about $0.4$ percent, close to $\frac{1}{12 \cdot 20} \approx 0.0042$.
:::

## Exercises

::: solution exr:tech-table-practice
1. $\big[ e^x + x^2 \big]_0^1 = e + 1 - 1 = e$.
2. $\big[ \tfrac12 \sin 2x \big]_0^{\pi/4} = \tfrac12$.
3. $\big[ \tfrac12 (\ln x)^2 \big]_1^e = \tfrac12$, by the rule for $g^r g'$ with $g = \ln$.
4. $\big[ e^{x^2} \big]_0^1 = e - 1$.
5. $\big[ 2 \sqrt{1 + x} \big]_0^3 = 4 - 2 = 2$.
:::

::: solution exr:tech-parts-practice
1. $\int_0^1 x e^x \, dx = \big[ x e^x \big]_0^1 - \int_0^1 e^x \, dx = e - (e - 1) = 1$.
2. With $f = \ln x$ and $g = x^2/2$: $\big[ \tfrac12 x^2 \ln x \big]_1^e - \int_1^e \tfrac12 x \, dx = \tfrac{e^2}{2} - \tfrac{e^2 - 1}{4} = \tfrac{e^2 + 1}{4} \approx 2.0973$.
3. Two steps give the antiderivative $-x^2 \cos x + 2x \sin x + 2 \cos x$. Its values are $\pi^2 - 2$ at $\pi$ and $2$ at 0, so the integral is $\pi^2 - 4 \approx 5.8696$.
4. As in @ex:tech-exp-sine, two steps give the antiderivative $\tfrac12 e^x (\sin x + \cos x)$. The integral is $\tfrac12 e^{\pi/2} - \tfrac12 = \frac{e^{\pi/2} - 1}{2} \approx 1.9052$.
:::

::: solution exr:tech-pf-practice
1. $\frac{1}{x^2 - 1} = \frac12 \big( \frac{1}{x - 1} - \frac{1}{x + 1} \big)$, so the integral is $\tfrac12 \big[ \ln \frac{x - 1}{x + 1} \big]_2^3 = \tfrac12 \big( \ln \tfrac12 - \ln \tfrac13 \big) = \tfrac12 \ln \tfrac32 \approx 0.2027$.
2. Divide first: $\frac{x^2}{x + 1} = x - 1 + \frac{1}{x + 1}$. The integral is $\tfrac12 - 1 + \ln 2 = \ln 2 - \tfrac12 \approx 0.1931$.
3. $\frac{1}{x^2 (x + 1)} = \frac{1}{x^2} - \frac1x + \frac{1}{x + 1}$. The integral is $\tfrac12 - \ln 2 + (\ln 3 - \ln 2) = \tfrac12 + \ln \tfrac34 \approx 0.2123$.
4. $x^2 + x + 1 = (x + \tfrac12)^2 + \tfrac34$, so an antiderivative is $\frac{2}{\sqrt 3} \arctan \frac{2x + 1}{\sqrt 3}$. The integral is $\frac{2}{\sqrt 3} \big( \frac\pi3 - \frac\pi6 \big) = \frac{\pi}{3 \sqrt 3} \approx 0.6046$.
:::

::: solution exr:tech-improper-practice
1. $\int_1^b x^{-3} \, dx = \tfrac12 (1 - b^{-2}) \to \tfrac12$. It converges.
2. $\int_c^1 \ln x \, dx = \big[ x \ln x - x \big]_c^1 = -1 - c \ln c + c \to -1$, since $c \ln c \to 0$ by @prop:elem-log-slow. It converges to $-1$.
3. By parts, $\int_0^b x e^{-x} \, dx = 1 - (b + 1) e^{-b} \to 1$. It converges to $1 = \Gamma(2)$.
4. $\int_2^b \frac{dx}{x \ln x} = \ln \ln b - \ln \ln 2 \to \infty$. It diverges.
5. $\int_c^1 x^{-2} \, dx = \frac1c - 1 \to \infty$ as $c \to 0^+$. The part over $[0, 1]$ diverges, so the whole integral diverges. The formula $\big[ -\frac1x \big]_{-1}^{1} = -2$ is wrong, since the integrand is positive.
:::

::: solution exr:tech-trig-powers
1. $\sin^4 x = \tfrac14 (1 - \cos 2x)^2 = \tfrac14 \big( 1 - 2 \cos 2x + \tfrac12 + \tfrac12 \cos 4x \big)$. Over $[0, \pi/2]$ the cosines have the integral 0, so the integral is $\tfrac14 \cdot \tfrac32 \cdot \tfrac\pi2 = \tfrac{3\pi}{16}$.
2. With $s = \sin x$, the rule for $g^r g'$ gives $\big[ s - \tfrac23 s^3 + \tfrac15 s^5 \big]_0^1 = 1 - \tfrac23 + \tfrac15 = \tfrac{8}{15}$.
3. $\sin^2 x \cos^2 x = \tfrac14 \sin^2 2x = \tfrac18 (1 - \cos 4x)$. The integral over $[0, \pi]$ is $\tfrac\pi8$.
:::

::: solution exr:tech-weierstrass
1. Let $\theta = \arctan t$, so $\tan \theta = t$ and $\cos \theta > 0$. From $\cos^2 \theta + \sin^2 \theta = 1$ we get $\cos^2 \theta = \frac{1}{1 + t^2}$. The addition formulas give $\cos 2\theta = \cos^2 \theta - \sin^2 \theta = \cos^2 \theta \, (1 - t^2) = \frac{1 - t^2}{1 + t^2}$ and $\sin 2\theta = 2 \sin \theta \cos \theta = 2t \cos^2 \theta = \frac{2t}{1 + t^2}$.
2. $g(0) = 0$, $g(1) = \frac\pi2$ and $g'(t) = \frac{2}{1 + t^2}$. Since $2 + \cos g(t) = \frac{3 + t^2}{1 + t^2}$, @thm:substitution gives $\int_0^1 \frac{2 \, dt}{3 + t^2} = \frac{2}{\sqrt 3} \big[ \arctan \frac{t}{\sqrt 3} \big]_0^1 = \frac{2}{\sqrt 3} \cdot \frac\pi6 = \frac{\pi}{3 \sqrt 3} \approx 0.6046$.
3. The functions $\cos g$, $\sin g$ and $g'$ are rational functions of $t$, and sums, products and quotients of rational functions are rational. So the new integrand is rational, and @cor:tech-rational-antiderivative applies.
:::

::: solution exr:tech-quadratic-recursion
1. With $f = (1 + x^2)^{-k}$ and $g = x$: $J_k = \big[ x (1 + x^2)^{-k} \big]_0^1 + 2k \int_0^1 \frac{x^2}{(1 + x^2)^{k+1}} \, dx$. Write $x^2 = (1 + x^2) - 1$. Then $J_k = 2^{-k} + 2k (J_k - J_{k+1})$, which is the formula.
2. $J_1 = \arctan 1 = \frac\pi4$. Then $J_2 = \frac{1/2 + \pi/4}{2} = \frac14 + \frac\pi8 \approx 0.6427$, as in @ex:tech-tan-substitution, and $J_3 = \frac{1/4 + 3 J_2}{4} = \frac14 + \frac{3\pi}{32} \approx 0.5445$.
3. The product rule gives $\big( x (1 + x^2)^{-k} \big)' = (1 + x^2)^{-k} - 2k x^2 (1 + x^2)^{-k-1} = (1 - 2k)(1 + x^2)^{-k} + 2k (1 + x^2)^{-k-1}$. Solve for $(1 + x^2)^{-k-1}$.
:::

::: solution exr:tech-sin-over-x
1. $\int_1^b \frac{\sin x}{x} \, dx = \big[ -\frac{\cos x}{x} \big]_1^b - \int_1^b \frac{\cos x}{x^2} \, dx$. The boundary term tends to $\cos 1$, since $\lvert \cos b / b \rvert \le 1/b$. The last integral converges absolutely, since $\lvert \cos x \rvert / x^2 \le 1/x^2$ (@prop:tech-absolute-convergence). So the integral converges.
2. $\lvert \sin x \rvert \le 1$ gives $\lvert \sin x \rvert \ge \sin^2 x$. Then $\int_1^b \frac{\lvert \sin x \rvert}{x} \, dx \ge \frac12 \int_1^b \frac{dx}{x} - \frac12 \int_1^b \frac{\cos 2x}{x} \, dx$. The last integral has a limit as $b \to \infty$, by the method of part 1, and $\frac12 \ln b \to \infty$. So the integral diverges.
3. Let $f(0) = 1$ and $f(x) = \frac{\sin x}{x}$ for $x > 0$. Then $f$ is continuous on $[0, 1]$, so $\int_0^1 f$ is an ordinary integral, and the improper integral over $(0, 1]$ has the same value by the continuity of the integral function. Over $[1, \infty)$ the integral converges by part 1. The integral of $\lvert f \rvert$ diverges by part 2. The value is $\frac\pi2$, which a later volume proves.
:::

::: solution exr:tech-gamma-recursion
1. On $[c, b]$, $\int_c^b t^x e^{-t} \, dt = \big[ -t^x e^{-t} \big]_c^b + x \int_c^b t^{x-1} e^{-t} \, dt$. As $c \to 0^+$, $c^x e^{-c} \to 0$ since $x > 0$. As $b \to \infty$, $b^x e^{-b} \le b^n e^{-b} \to 0$ for an integer $n \ge x$ and $b \ge 1$. So $\Gamma(x + 1) = x \Gamma(x)$.
2. $\Gamma(\tfrac52) = \tfrac32 \cdot \tfrac12 \sqrt \pi = \tfrac34 \sqrt \pi \approx 1.3293$ and $\Gamma(\tfrac72) = \tfrac52 \Gamma(\tfrac52) = \tfrac{15}{8} \sqrt \pi \approx 3.3234$.
3. By induction, $\Gamma(n + \tfrac12) = (n - \tfrac12)(n - \tfrac32) \cdots \tfrac12 \sqrt \pi = \frac{1 \cdot 3 \cdots (2n - 1)}{2^n} \sqrt \pi$. Multiply the numerator and the denominator by $2 \cdot 4 \cdots (2n) = 2^n n!$.
:::

::: solution exr:tech-which-converge
1. It converges, since the integrand is at most $x^{-3/2}$. With $u = \sqrt{1 + x}$ the integral is $\int_{\sqrt 2}^\infty \frac{2 \, du}{u^2 - 1} = \ln \frac{\sqrt 2 + 1}{\sqrt 2 - 1} = 2 \ln(1 + \sqrt 2) \approx 1.7627$.
2. It diverges, since the integrand is at least $\frac{1}{2x}$ on $(0, 1]$.
3. With $x = u^2$ the integral becomes $\int_0^\infty \frac{2 \, du}{1 + u^2} = \pi$. It converges.
4. An antiderivative is $2 \sqrt x \ln x - 4 \sqrt x$, and $\sqrt x \ln x \to 0$ as $x \to 0^+$ by @prop:elem-log-slow. The integral converges to $-4$.
5. An antiderivative is $-\frac{\ln x + 1}{x}$, which tends to 0 at $\infty$. The integral converges to 1.
6. $0 < \sin x \le x$ on $(0, \pi/2]$, so $\frac{1}{\sin x} \ge \frac1x$, and the integral diverges at 0.
:::

::: solution exr:tech-tail-not-zero
1. For $n \ge 2$ let $f$ be the tent of height 1 on $[n - n^{-2}, n + n^{-2}]$, and let $f = 0$ elsewhere. The tents do not overlap, since $n^{-2} \le \frac14$. The tent at $n$ has the area $n^{-2}$. So $\int_1^b f \le \sum_{n \ge 2} n^{-2} < 1$ for each $b$. The integral function increases and is bounded, so it has a limit.
2. Let $F(x) = \int_a^x f$, with the limit $I$. For $x > a$ let $m = \frac{a + x}{2}$. Since $f$ decreases, $f \ge f(x)$ on $[m, x]$, so $0 \le f(x) \cdot \frac{x - a}{2} \le F(x) - F(m)$. As $x \to \infty$, $F(x) - F(m) \to I - I = 0$, and so $f(x) \le \frac{2}{x - a} (F(x) - F(m)) \to 0$.
3. Suppose $L > 0$. Then $f \ge \frac L2$ on some $[x_0, \infty)$, so $\int_{x_0}^b f \ge \frac L2 (b - x_0) \to \infty$, which is a contradiction. The case $L < 0$ is the same with $-f$.
:::

::: solution exr:tech-zeta-tails
1. The tail after $n$ terms lies between $\frac{1}{n + 1}$ and $\frac1n$. So you need about a million terms: $n = 10^6$ gives a tail a little below $10^{-6}$, and $n < 10^6 - 1$ gives a tail above $10^{-6}$.
2. Add the partial sum to the bounds for the tail. The width is $\frac1n - \frac{1}{n + 1} = \frac{1}{n (n + 1)} \approx 10^{-6}$ for $n = 1000$. With $\sum_{k=1}^{1000} 1/k^2 \approx 1.6439346$ this gives $1.6449336 \le \sum 1/k^2 \le 1.6449346$.
3. The tail after $n$ terms lies between $\frac{1}{3 (n + 1)^3}$ and $\frac{1}{3n^3}$. For $n = 70$ the upper bound is about $9.7 \times 10^{-7}$, and for $n = 68$ the lower bound is about $1.01 \times 10^{-6}$. So 70 terms are enough, and 68 terms are not.
:::

::: solution exr:tech-harmonic-compute
1. The table of @sec:tech-integral-test continues with $\varepsilon_n \approx 5.0 \times 10^{-6}$ for $n = 10^5$ and $\varepsilon_n \approx 5.0 \times 10^{-7}$ for $n = 10^6$. In each row $n \varepsilon_n$ is close to $\frac12$.
2. The least $n$ is 12367. Since $e^{10 - \gamma} \approx 12366.97$, the estimate $H_n \approx \ln n + \gamma$ predicts it, and the term $\frac{1}{2n}$ is too small to move it.
3. With 32-bit floats, the sum from $k = 1$ upward stops at $15.403683$ after $2097151$ terms. From there on, $1/k$ is less than half the gap between neighbouring floats near 15.4, so each addition rounds back to the same number. The sum from $k = 10^7$ down gives about $16.68603$, near the true value $H_{10^7} \approx 16.69531$. When you add the small terms first, they add up to a value that the float can hold.
:::

::: solution exr:tech-gaussian-moments
1. On $[0, b]$, with $f = x$ and $g = -\frac12 e^{-x^2}$: $\int_0^b x^2 e^{-x^2} \, dx = -\tfrac12 b e^{-b^2} + \tfrac12 \int_0^b e^{-x^2} \, dx \to \frac{\sqrt \pi}{4}$. By symmetry the whole integral is $\frac{\sqrt \pi}{2}$.
2. On $[c, b]$, @thm:substitution with $g(x) = x^2$ gives $\int_c^b x^{2n} e^{-x^2} \, dx = \frac12 \int_c^b (x^2)^{n - 1/2} e^{-x^2} \, 2x \, dx = \frac12 \int_{c^2}^{b^2} t^{n - 1/2} e^{-t} \, dt$. Let $c \to 0^+$ and $b \to \infty$.
3. Substitute $x = \sqrt 2 \, u$. The integral becomes $\frac{1}{\sqrt{2\pi}} \int 2u^2 e^{-u^2} \sqrt 2 \, du = \frac{2 \sqrt 2}{\sqrt{2\pi}} \cdot \frac{\sqrt \pi}{2} = 1$.
:::

::: solution exr:tech-limit-comparison
1. Take $x_0$ with $\lvert f/g - L \rvert < \frac L2$ for $x \ge x_0$. Then $\frac L2 g \le f \le \frac{3L}{2} g \le 2L g$ on $[x_0, \infty)$, and @prop:improper-comparison gives both directions. On $[a, x_0]$ both integrals are ordinary.
2. $\frac{1}{\sqrt{x^3 + 1}} \big/ x^{-3/2} \to 1$, so the first integral converges. $\frac{x + 1}{x^2 + 5} \big/ \frac1x \to 1$, so the second diverges.
3. $\sqrt{x + 1} - \sqrt x = \frac{1}{\sqrt{x + 1} + \sqrt x}$, so the integrand divided by $\frac12 x^{-3/2}$ tends to 1. The integral converges.
:::

::: solution exr:tech-euler-constant
1. $d_k - d_{k+1} = \ln(k + 1) - \ln k - \frac{1}{k + 1} = \int_k^{k+1} \frac{dx}{x} - \frac{1}{k + 1}$. Put in the definition of $t_k$. Since $d_k \to \gamma$, $\varepsilon_n = d_n - \gamma = \sum_{k \ge n} (d_k - d_{k+1})$, and the first parts telescope to $\frac{1}{2n}$.
2. The function $1/x$ is convex on $(0, \infty)$, since its second derivative $2/x^3$ is positive. So its graph lies below the chord over $[k, k + 1]$, which gives $t_k \ge 0$, and above the tangent at $m = k + \frac12$, which gives $\int_k^{k+1} \frac{dx}{x} \ge \frac1m$, since the linear part of the tangent has the integral 0. Then $t_k \le \frac{2k + 1}{2k (k + 1)} - \frac{2}{2k + 1} = \frac{1}{2k (k + 1)(2k + 1)}$.
3. The right side is $\frac{2k + 1}{8 k^2 (k + 1)^2}$. The inequality reduces to $4k (k + 1) \le (2k + 1)^2$, which is true. Sum over $k \ge n$: the right side telescopes to $\frac{1}{8n^2}$.
4. $\varepsilon_{10}$ lies between $0.05 - 0.00125$ and $0.05$, so $\gamma = d_{10} - \varepsilon_{10}$ lies between $0.57638$ and $0.57763$.
:::

::: solution exr:tech-central-binomial
1. From $n W_n = (n - 1) W_{n-2}$ we get $n W_n W_{n-1} = (n - 1) W_{n-1} W_{n-2}$. So $n W_n W_{n-1}$ is constant, equal to $1 \cdot W_1 W_0 = \frac\pi2$.
2. $1 \cdot 3 \cdots (2n - 1) = \frac{(2n)!}{2^n n!}$ and $2 \cdot 4 \cdots (2n) = 2^n n!$. So $W_{2n} = \frac\pi2 \cdot \frac{(2n)!}{4^n (n!)^2}$.
3. Let $b = \binom{2n}{n} 4^{-n}$. Then $W_{2n}^2 \ge W_{2n} W_{2n+1} = \frac{\pi}{2 (2n + 1)}$ and $W_{2n}^2 \le W_{2n} W_{2n-1} = \frac{\pi}{4n}$. With $W_{2n} = \frac\pi2 b$ these give $\frac{1}{\pi (n + 1/2)} \le b^2 \le \frac{1}{\pi n}$.
4. $182570 \le 184756 \le 187079$.
:::

::: solution exr:tech-dirichlet-test
1. Since $F(a) = 0$, $\int_a^b f g = F(b) g(b) - \int_a^b F g'$. The first term tends to 0, since $\lvert F(b) \rvert \le M$ and $g(b) \to 0$. Since $g' \le 0$, $\lvert F g' \rvert \le -M g'$, and $\int_a^b (-M g') = M (g(a) - g(b)) \le M g(a)$. So $\int_a^\infty F g'$ converges absolutely, and $\int_a^\infty f g$ converges.
2. Take $f = \sin$, with $\lvert F(x) \rvert = \lvert \cos 1 - \cos x \rvert \le 2$, and $g(x) = x^{-p}$.
3. For $p > 1$, $\lvert \sin x \rvert x^{-p} \le x^{-p}$, so it converges absolutely. For $0 < p \le 1$, $\lvert \sin x \rvert x^{-p} \ge \lvert \sin x \rvert / x$ on $[1, \infty)$, so it does not, by @exr:tech-sin-over-x.
:::

::: hint exr:tech-stirling-bounds
1. $r_n = s_n / \sqrt{2\pi}$, and $\ln s_n = 1 - \sum_{k < n} a_k$, while $\ln \sqrt{2\pi} = 1 - \sum_{k \ge 1} a_k$.
2. Let $u = \frac{1}{2k + 1}$. Then $1 + \frac1k = \frac{1 + u}{1 - u}$ and $k + \frac12 = \frac{1}{2u}$. Let $\varphi(u) = \ln \frac{1 + u}{1 - u} - 2u - \frac23 \cdot \frac{u^3}{1 - u^2}$ on $[0, 1)$. Show that $\varphi(0) = 0$ and $\varphi'(u) = -\frac43 \cdot \frac{u^4}{(1 - u^2)^2} \le 0$. Deduce $a_k \le \frac{u^2}{3 (1 - u^2)} = \frac{1}{12 k (k + 1)}$.
3. Telescope $\sum_{k \ge n} \frac{1}{k (k + 1)} = \frac1n$.
4. The two values are about $3.0363 \times 10^{64}$ and $3.0414 \times 10^{64}$.
:::
