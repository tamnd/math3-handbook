---
title: Solutions
---

## Check yourself

::: answer chk:volt-opening
1. The mean life is 2, so we guess $h = \frac12$. The right side is $\frac12 e^{-t/2} + \int_0^t \frac12 e^{-(t-s)/2} \cdot \frac12 \, ds = \frac12 e^{-t/2} + \frac12 (1 - e^{-t/2}) = \frac12$.
2. The integral in @eq:volt-lamps is not negative, so $h(t) \ge f(t)$. In words: the failure of the first bulb is one of the replacements.
3. For small $t$ the numbers $f(t)$ and $h(t)$ are about $t$. The integral is about $\int_0^t (t - s) s \, ds = \frac{t^3}{6}$, and this is much smaller.
:::

::: answer chk:volt-memory
1. Integrate from 0 to $t$: $u(t) = g(t) + \int_0^t p(s) u(s) \, ds$ with $g(t) = u_0 + \int_0^t f(s) \, ds$. The kernel is $k(t, s) = p(s)$.
2. Here $p = 1$, $q = 0$ and $f = 1$, so $k = -1$ and $g = 1$. For $v = e^{-t}$ the right side is $1 - (1 - e^{-t}) = e^{-t}$.
3. $(Ku)(0) = 0$. So an equation of the first kind with a continuous solution needs $f(0) = 0$.
:::

::: answer chk:volt-resolvent
1. $k_2(t, s) = \int_s^t b(x) b(s) \, dx = b(s) \int_s^t b(x) \, dx$, and $k_n(t, s) = b(s) \frac{1}{(n-1)!} \big( \int_s^t b(x) \, dx \big)^{n-1}$. The sum is $r(t, s) = b(s) \exp \int_s^t b(x) \, dx$.
2. $u(t) = t - \int_0^t \sin(t - s) \, s \, ds = t - (t - \sin t) = \sin t$.
3. In the composition the variable $x$ runs only from $s$ to $t$. This gives the factor $\frac{1}{(n-1)!}$ in @eq:volt-iterated-bound. For an integral over all of $[0, T]$ the bound would be $M^n T^{n-1}$, and the series can diverge.
:::

::: answer chk:volt-weak
1. The kernel $k_n$ is bounded for every $m$ if and only if $n\beta \ge 1$. So the answer is $n \ge 3$. For $m = 1$ the kernel $k_2$ is a positive constant times $(t - s)^{-1/3}$.
2. The first term of the series is $\frac{\lambda t^\beta}{\Gamma(\beta + 1)}$, so the limit is $\frac{\lambda}{\Gamma(\beta + 1)}$.
3. $k_1(t, s) = -(t - s)$ and $k_n(t, s) = (-1)^n \frac{(t - s)^{2n-1}}{(2n-1)!}$, so $r(t, s) = -\sin(t - s)$. This is part 2 of @ex:volt-resolvents.
:::

::: answer chk:volt-comparison
1. By @cor:volt-gronwall, $v(t) \le 2 E_1(3t) = 2 e^{3t}$.
2. If $k \ge 0$ and $v \ge g + Kv$, then $v \ge g + Rg$. The function $-v$ satisfies $-v \le -g + K(-v)$. So @thm:volt-comparison gives $-v \le -g - Rg$.
3. The resolvent kernel of $\tilde k$ is not negative, so $\tilde u = g + \tilde R g \ge 0$. Therefore $\tilde u = g + \tilde K \tilde u \ge g + K \tilde u$. By question 2, $\tilde u \ge g + Rg = u$.
:::

::: answer chk:volt-first-kind
1. Here $k(t, t) = 1$ and $\partial_1 k = k$. So $u + Ku = f' = 1$, and $Ku = t$ gives $u = 1 - t$. Check: $\int_0^t e^{t - s} (1 - s) \, ds = e^t \big[ s e^{-s} \big]_0^t = t$.
2. For the absolutely continuous $f$ with $f(0) = 0$, by @thm:volt-first-kind. Since $k(t, t) = 1$ and $\partial_1 k = 1$, the equation is $u(t) + \int_0^t u(s) \, ds = f'(t)$.
3. Here $k(t, t) = -t$ and $\partial_1 k = 1$, so $-t u(t) + \int_0^t u(s) \, ds = f'(t)$. After the division the kernel is $\frac1t$. It is not continuous on $\Delta$, and it is not even bounded near $t = 0$.
:::

::: answer chk:volt-convolution
1. $(1 * 1)(t) = t$ and $(1 * 1 * 1)(t) = \frac{t^2}{2}$. The transform of $a = 1$ is $\frac1z$, so $\hat r(z) = \frac{1/z}{1 - 1/z} = \frac{1}{z - 1}$ and $r(t) = e^t$.
2. For each $c$ the function $e^{-ct} e^{t^2}$ tends to $\infty$, and its integral is infinite. But $a \in L^1_{\mathrm{loc}}$, so it has a resolvent by part 1.
3. By the proof of @prop:volt-convolution-resolvent, $r = \sum_{n \ge 0} A^n a = a + a * a + a * a * a + \cdots$ in $L^1(0, T)$ for each $T$. All terms are $\ge 0$, so $r \ge a$ almost everywhere.
:::

::: answer chk:volt-paley-wiener
1. $\hat a(z) = \frac{\lambda}{(1 + z)^2}$ is 1 if $(1 + z)^2 = \lambda$. For $\lambda > 0$ the zeros are $-1 \pm \sqrt\lambda$, and both have a negative real part if and only if $\lambda < 1$. For $\lambda < 0$ they are $-1 \pm i \sqrt{|\lambda|}$, with the real part $-1$. For $\lambda = 0$ there is no zero. So the kernel is stable if and only if $\lambda < 1$.
2. On $[0, \infty)$ the function $\hat a$ is real and continuous. It is larger than 1 at 0, and it tends to 0. So it is 1 at some $z > 0$.
3. Now all shifts $f_h$ with $h \in \mathbb{R}$ are allowed. So $|\chi(h)| \le 1$ and $|\chi(-h)| \le 1$, and $\chi(h) \chi(-h) = 1$ gives $|\chi(h)| = 1$. The number $z$ is purely imaginary. The characters are $\varphi_\infty$ and the values of $\alpha + \hat f$ on the line $\operatorname{Re} z = 0$, so the values of the Fourier transform.
:::

::: answer chk:volt-renewal
1. For $\lambda = 1$: $G = e^{-t}$, $c = 0$, $q = 0$ and $p = e^{-t}$. So $h = e^{-t} + 1 - e^{-t} = 1$. For each $\lambda$ the constant $h = \lambda$ solves the equation, since $\lambda e^{-\lambda t} + \int_0^t \lambda e^{-\lambda(t - s)} \lambda \, ds = \lambda$.
2. The set of all $t > 0$ with $e^{-zt} = 1$ is countable for $z \ne 0$. A law with a density gives this set the probability 0. For a life that is always 2 the equation $e^{-2z} = 1$ has the solutions $z = \pi i m$ with $m \in \mathbb{Z}$. So there are infinitely many zeros on the line $\operatorname{Re} z = 0$.
3. The mean is 2, and $f$ is bounded and tends to 0. So the limit is $\frac12$.
:::

## Exercises

::: solution exr:volt-golden
1. Here $a(t) = 1 + t$, so $\hat a(z) = \frac1z + \frac{1}{z^2}$ and $\hat r(z) = \frac{z + 1}{z^2 - z - 1}$. The zeros of the denominator are $\varphi = \frac{1 + \sqrt5}{2}$ and $\psi = \frac{1 - \sqrt5}{2}$. They satisfy $\varphi + 1 = \varphi^2$ and $\psi + 1 = \psi^2$. Partial fractions give
$$ r(t, s) = \frac{1}{\sqrt5} \Big( \varphi^2 e^{\varphi(t - s)} - \psi^2 e^{\psi(t - s)} \Big) . $$
On the diagonal this is $\frac{\varphi^2 - \psi^2}{\sqrt5} = \varphi + \psi = 1$, and $k(t, t) = 1$ too.
2. The transform of $u = 1 + 1 * r$ is $\frac1z (1 + \hat r(z)) = \frac{z}{z^2 - z - 1}$. So $u(t) = \frac{1}{\sqrt5} \big( \varphi e^{\varphi t} - \psi e^{\psi t} \big)$, and $u(0) = 1$. The derivatives of $u$ at 0 are the Fibonacci numbers $1, 1, 2, 3, 5, \dots$.
:::

::: solution exr:volt-oscillator
1. By part 2 of @prop:volt-from-ode with $q = 1$ and $u_0 = u_1 = 0$, $u(t) = g(t) - \int_0^t (t - s) u(s) \, ds$ with $g(t) = \int_0^t (t - s) f(s) \, ds$.
2. Let $a(t) = -t$, with the resolvent $r = -\sin t$. In the notation of convolutions $g = -a * f$. So $u = g + r * g = -(a + r * a) * f = -r * f$, since $r = a + a * r$. This is $\int_0^t \sin(t - s) f(s) \, ds$.
:::

::: solution exr:volt-product-kernel
$k_2(t, s) = \int_s^t t x \cdot x s \, dx = t s \, \frac{t^3 - s^3}{3}$. Let $k_n(t, s) = t s \frac{1}{(n-1)!} \big( \frac{t^3 - s^3}{3} \big)^{n-1}$. Then $k_{n+1}(t, s) = t s \int_s^t \frac{x^2}{(n-1)!} \big( \frac{x^3 - s^3}{3} \big)^{n-1} \, dx = t s \frac{1}{n!} \big( \frac{t^3 - s^3}{3} \big)^n$, so the formula holds for all $n$. The sum is $r(t, s) = t s \, e^{(t^3 - s^3)/3}$. The solution is
$$ u(t) = t + t \int_0^t s^2 e^{(t^3 - s^3)/3} \, ds = t + t \, (e^{t^3/3} - 1) = t \, e^{t^3/3} . $$
:::

::: solution exr:volt-hyperbolic
*With a differential equation.* By part 2 of @prop:volt-from-ode with $q = -1$, $f = 0$, $u_0 = 0$ and $u_1 = 1$, the equation means $u'' = u$, $u(0) = 0$ and $u'(0) = 1$. So $u = \sinh t$.

*With the iterated kernels.* As in @ex:volt-resolvents, $k_n(t, s) = \frac{(t - s)^{2n-1}}{(2n-1)!}$ and $r(t, s) = \sinh(t - s)$. So $u(t) = t + \int_0^t \sinh(t - s) \, s \, ds = t + (\sinh t - t) = \sinh t$.
:::

::: solution exr:volt-mittag-integers
1. $E_2(z^2) = \sum_n \frac{z^{2n}}{\Gamma(2n + 1)} = \sum_n \frac{z^{2n}}{(2n)!} = \cosh z$. For $z = it$ this is $E_2(-t^2) = \cos t$.
2. The kernel $\lambda (t - s)$ is continuous. By induction with @eq:volt-beta-integral, $k_n(t, s) = \frac{\lambda^n (t - s)^{2n-1}}{(2n-1)!}$. By @thm:volt-resolvent the solution is $1 + \sum_{n \ge 1} \lambda^n \int_0^t \frac{(t - s)^{2n-1}}{(2n-1)!} \, ds = \sum_{n \ge 0} \frac{\lambda^n t^{2n}}{(2n)!} = E_2(\lambda t^2)$.
3. $E_2(-t) = \cos \sqrt t$, so the zeros are $t = \pi^2 (m + \frac12)^2$ for $m = 0, 1, 2, \dots$. The first one is $\frac{\pi^2}{4} = 2.467$.
:::

::: solution exr:volt-rank-one
1. Let $w(t, s) = \int_s^t p(x) q(x) \, dx$. Then $k_2(t, s) = \int_s^t p(t) q(x) p(x) q(s) \, dx = p(t) q(s) \, w(t, s)$. By induction $k_n = p(t) q(s) \frac{w(t, s)^{n-1}}{(n-1)!}$, since the derivative of $\frac{w(x, s)^n}{n!}$ in $x$ is $p(x) q(x) \frac{w(x, s)^{n-1}}{(n-1)!}$. So $r(t, s) = p(t) q(s) \, e^{w(t, s)}$.
2. Here $p(t) = \frac{1}{1 + t}$ and $q(s) = 1 + s$, so $r(t, s) = \frac{1 + s}{1 + t} e^{t - s}$. Since $\int_0^t (1 + s) e^{-s} \, ds = 2 - (2 + t) e^{-t}$,
$$ u(t) = 1 + \frac{2 e^t - 2 - t}{1 + t} = \frac{2 e^t - 1}{1 + t} . $$
Check: $(1 + s) u(s) = 2 e^s - 1$ has the integral $2 e^t - 2 - t$ over $(0, t)$.
:::

::: solution exr:volt-bounded-data
1. If $w$ is bounded and Borel measurable, then so is $k(t, s) w(s)$ on $\Delta$, and $Kw$ is bounded and Borel measurable by Fubini's theorem. If $|w(s)| \le C \frac{s^n}{n!}$, then $|(Kw)(t)| \le M C \frac{t^{n+1}}{(n+1)!}$. So $|(K^n w)(t)| \le \frac{(Mt)^n}{n!} \sup |w|$ for all $n \ge 0$. The series $u = \sum_{n \ge 0} K^n g$ converges uniformly, and its sum is Borel measurable with $|u(t)| \le G e^{Mt}$. We may apply $K$ term by term, so $Ku = u - g$. If $w$ is the difference of two bounded solutions, then $w = Kw = K^n w$ for all $n$. The bound tends to 0, so $w = 0$.
2. Let $T = 2$, $g = 1$, and $k(t, s) = 0$ for $t < 1$, $k(t, s) = 1$ for $t \ge 1$. Then $u = 1$ on $[0, 1)$, and $u(1) = 1 + \int_0^1 u(s) \, ds = 2$.
:::

::: solution exr:volt-integro-differential
1. Integrate from 0 to $t$. By Fubini's theorem $\int_0^t \int_0^x e^{-(x - s)} u(s) \, ds \, dx = \int_0^t (1 - e^{-(t - s)}) u(s) \, ds$. So $u(t) = 1 + \int_0^t \big( -1 + 1 - e^{-(t - s)} \big) u(s) \, ds$, and $a(t) = -e^{-t}$. By @ex:volt-exponential-kernel with $\lambda = -1$, $r(t) = -e^{-2t}$. So $u(t) = 1 - \int_0^t e^{-2s} \, ds = \frac12 (1 + e^{-2t})$. In the other direction, the integral equation shows that $u$ is in $C^1$, and its derivative is the given equation.
2. The limit is $\frac12$, and $\frac{1}{1 - \int_0^\infty a} = \frac{1}{1 + 1} = \frac12$. @exr:volt-limit shows that this is a general rule.
:::

::: solution exr:volt-third-derivative
1. Let $u \in C[0, T]$ and $w(t) = \int_0^t \frac{(t - s)^2}{2} u(s) \, ds$. This is the function that we get from $u$ by three integrations from 0, by @eq:volt-beta-integral. So $w \in C^3[0, T]$, $w''' = u$ and $w(0) = w'(0) = w''(0) = 0$. Conversely, a function $f \in C^3[0, T]$ with $f(0) = f'(0) = f''(0) = 0$ is determined by $f'''$, and so $f = w$ for $u = f'''$. These are the right conditions, and the solution is $u = f'''$.
2. For $f(t) = \sin t - t$ we have $f(0) = f'(0) = f''(0) = 0$, and $u(t) = -\cos t$. For $f(t) = t^2$ we have $f''(0) = 2$, so there is no solution in $C[0, T]$, though $f$ has all derivatives.
3. Let $u_n(t) = n \cos nt$. Three integrations from 0 give $\sin nt$, then $\frac{1 - \cos nt}{n}$, and then $f_n(t) = \frac{t}{n} - \frac{\sin nt}{n^2}$. So $|f_n| \le \frac{T + 1}{n}$, and $\max |u_n| = n$.
:::

::: solution exr:volt-uniform-life
1. For $0 < t < 1$ the equation is $h(t) = 1 + \int_0^t h(s) \, ds$, so $h(t) = e^t$. For $1 < t < 2$ it is
$$ h(t) = \int_{t - 1}^t h(s) \, ds = \int_{t-1}^1 e^s \, ds + \int_1^t h(s) \, ds . $$
On $[1, 2]$ this is an equation of the second kind with a continuous right side, so it has only one integrable solution. The function $e^t - t e^{t-1}$ solves it. The first integral is $e - e^{t-1}$. Since $\big( (s - 1) e^{s-1} \big)' = s e^{s-1}$, the second one is $e^t - e - (t - 1) e^{t-1}$. The sum is $e^t - t e^{t-1}$.
2. The value is $e$ on the left side of 1 and $e - 1$ on the right side. So $h$ jumps down by 1. This is the jump of $f$: the first bulb cannot fail after the time 1. The rate of the later replacements has no jump.
3. The mean is $\mu = \frac12$, and $f$ is bounded and tends to 0. By @thm:volt-renewal the limit is 2. At $t = 2$ the value $e^2 - 2e = 1.9525$ is already near.
:::

::: solution exr:volt-erfc-lambda
1. Let $K$ be the operator of the equation. By @eq:volt-beta-integral the kernel of $K^2$ is $\frac{\lambda^2}{\pi} \cdot \Gamma(\frac12)^2 = \lambda^2$, and $(K1)(t) = \lambda \int_0^t \frac{ds}{\sqrt{\pi (t - s)}} = 2 \lambda \sqrt{t/\pi}$. So $u = 1 + K(1 + Ku)$ says
$$ u(t) = 1 + 2 \lambda \sqrt{\frac t\pi} + \lambda^2 \int_0^t u(s) \, ds . $$
For $t > 0$ we may differentiate: $u'(t) = \lambda^2 u(t) + \frac{\lambda}{\sqrt{\pi t}}$.
2. So $(e^{-\lambda^2 t} u(t))' = \frac{\lambda}{\sqrt{\pi t}} e^{-\lambda^2 t}$. The function $u$ is continuous with $u(0) = 1$, and the right side is integrable. With $w = \lambda \sqrt s$,
$$ e^{-\lambda^2 t} u(t) = 1 + \int_0^t \frac{\lambda}{\sqrt{\pi s}} e^{-\lambda^2 s} \, ds = 1 + \frac{2}{\sqrt\pi} \int_0^{\lambda \sqrt t} e^{-w^2} \, dw = \operatorname{erfc}(-\lambda \sqrt t) . $$
The equation has a solution by @thm:volt-weak-resolvent, and we have shown that the solution must be this function.
3. For $\lambda > 0$, $\operatorname{erfc}(-\lambda \sqrt t) \to 2$. So $u(t) e^{-\lambda^2 t} \to 2$, and the growth is exponential.
:::

::: solution exr:volt-nonlinear
1. The set $D$ is compact. Let $M$ be a positive number with $|k| \le M$ on $D$, and let $L > 0$. Put $\tau = \min \big( T, \frac bM, \frac{1}{2L} \big)$. Let $X$ be the set of all real $u \in C[0, \tau]$ with $|u - g| \le b$. It is closed in $C[0, \tau]$ and not empty, so it is a complete metric space with the distance $\max |u - v|$. For $u \in X$ let $(Nu)(t) = g(t) + \int_0^t k(t, s, u(s)) \, ds$. With $s = t\sigma$ the integral is $t \int_0^1 k(t, t\sigma, u(t\sigma)) \, d\sigma$, and this is continuous in $t$. Also $|Nu - g| \le \tau M \le b$, so $Nu \in X$. For $u, v \in X$ we have $|(Nu)(t) - (Nv)(t)| \le \tau L \max |u - v| \le \frac12 \max |u - v|$. By @thm:cmap-banach, $N$ has exactly one fixed point in $X$.
2. On $C[0, T]$ take the norm $\lVert u \rVert = \max_t e^{-2Lt} |u(t)|$. It is equivalent to the usual one, so the space is complete. Now
$$ e^{-2Lt} |(Nu)(t) - (Nv)(t)| \le \int_0^t L \, e^{-2L(t - s)} \, e^{-2Ls} |u(s) - v(s)| \, ds \le \frac12 \lVert u - v \rVert , $$
and @thm:cmap-banach applies on all of $C[0, T]$.
3. A solution $u \in C[0, 1]$ is in $C^1[0, 1]$ with $u' = u^2$ and $u(0) = 1$. So $u \ge 1$, and $(1/u)' = -1$. This gives $\frac{1}{u(t)} = 1 - t$, and at $t = 1$ this is 0. That is impossible. The function $x^2$ has no bound $L$ for all $x$.
:::

::: solution exr:volt-small-kernel
1. Part 3 of @prop:volt-convolution-resolvent with $c = 0$ says that $r \in L^1(0, \infty)$. From $r = a + a * r$ and @prop:fub-convolution-l1, $\lVert r \rVert_1 \le q + q \lVert r \rVert_1$. Since $\lVert r \rVert_1$ is finite, $\lVert r \rVert_1 \le \frac{q}{1 - q}$.
2. $u = g + r * g$, so $|u(t)| \le \big( 1 + \lVert r \rVert_1 \big) \sup |g| \le \big( 1 + \frac{q}{1 - q} \big) \sup |g| = \frac{1}{1 - q} \sup |g|$.
3. Let $a(t) = q e^{-t}$. By @ex:volt-exponential-kernel, $r(t) = q e^{(q - 1) t}$ and $\lVert r \rVert_1 = \frac{q}{1 - q}$. For $g = 1$ we have $u(t) = 1 + \int_0^t r(s) \, ds \to \frac{1}{1 - q}$.
:::

::: solution exr:volt-mass-one
1. By question 3 of @chk:volt-convolution, $r \ge 0$. If $r$ is integrable, then we integrate $r = a + a * r$ over $(0, \infty)$ with Tonelli's theorem. This gives $\int r = 1 + 1 \cdot \int r$, which is false.
2. $u(t) = 1 + \int_0^t r(s) \, ds$ is increasing since $r \ge 0$. By part 1 it tends to $\infty$.
3. Let $\varphi(c) = \int_0^\infty e^{-ct} a(t) \, dt$ for $c \ge 0$. By dominated convergence $\varphi$ is continuous, and $\varphi(c) \to 0$ as $c \to \infty$. It is strictly decreasing, since $a$ is not 0 almost everywhere. Since $\varphi(0) > 1$, there is exactly one $c > 0$ with $\varphi(c) = 1$. Multiply $r = a + a * r$ by $e^{-ct}$. This gives $e^{-ct} r = e^{-ct} a + (e^{-ct} a) * (e^{-ct} r)$. So $e^{-ct} r$ is the resolvent of $e^{-ct} a$, a kernel with the integral 1. By part 1 it is not integrable.
:::

::: solution exr:volt-mittag-positive
1. Let $a(t) = -\frac{t^{\beta-1}}{\Gamma(\beta)}$. For real $z > 0$ we have $\hat a(z) = -z^{-\beta}$. Both sides are holomorphic for $\operatorname{Re} z > 0$, by @lem:volt-half-plane for the functions $e^{-ct} a$ with $c > 0$. So they are equal there by @thm:cif-identity. For $c > 1$ we have $\int_0^\infty e^{-ct} |a| \, dt = c^{-\beta} < 1$, and @prop:volt-convolution-resolvent gives $\hat r = \hat a / (1 - \hat a)$ for $\operatorname{Re} z > 1$. By @prop:volt-mittag-leffler, $F = 1 + 1 * r$. So
$$ \hat F(z) = \frac1z \big( 1 + \hat r(z) \big) = \frac{1}{z (1 - \hat a(z))} = \frac{1}{z (1 + z^{-\beta})} = \Phi(z) . $$
2. For $\zeta$ in the slit plane the argument of $\zeta^\beta$ is in $(-\pi\beta, \pi\beta)$, so $\zeta^\beta \ne -1$, and $\Phi$ is holomorphic. On each side of the slit $\Phi$ extends continuously to the slit. Let $z > 0$. Take the contour that runs once around the circle $|\zeta| = R$ from the lower to the upper side of the slit, and then along the upper side to $-\varepsilon$. It goes around the circle $|\zeta| = \varepsilon$ in the negative direction and back along the lower side. For small $\varepsilon$ and large $R$, the formula of Cauchy says that $\Phi(z)$ is $\frac{1}{2\pi i}$ times the integral of $\frac{\Phi(\zeta)}{\zeta - z}$. To see this, take the two sides first on the rays with the angles $\pm(\pi - \delta)$, where $\Phi$ is holomorphic, and let $\delta \to 0$. On the large circle $|\Phi(\zeta)| \le \frac{R^{\beta - 1}}{R^\beta - 1}$, and this part of the integral tends to 0. On the small circle the integrand is at most a constant times $\varepsilon^{\beta - 1}$, and the length is $2\pi\varepsilon$. So this part tends to 0 as well.

   Let $\Phi_\pm(x)$ be the values of $\Phi$ at $-x = x e^{\pm i\pi}$ for $x > 0$. The two sides of the slit give $\Phi(z) = -\frac{1}{2\pi i} \int_0^\infty \frac{\Phi_+(x) - \Phi_-(x)}{x + z} \, dx$. Here
$$ \Phi_+(x) = \frac{-x^{\beta-1} e^{i\pi\beta}}{1 + x^\beta e^{i\pi\beta}} = \frac{-x^{\beta - 1} (e^{i\pi\beta} + x^\beta)}{|1 + x^\beta e^{i\pi\beta}|^2} , \qquad \Phi_- = \overline{\Phi_+} . $$
   So $\Phi_+ - \Phi_- = 2i \operatorname{Im} \Phi_+ = -2i \, \frac{x^{\beta-1} \sin \pi\beta}{x^{2\beta} + 2 x^\beta \cos \pi\beta + 1}$. This is the formula.
3. Let $\varrho(x) = \frac{\sin \pi\beta}{\pi} \cdot \frac{x^{\beta - 1}}{x^{2\beta} + 2 x^\beta \cos \pi\beta + 1}$. The denominator is $|1 + x^\beta e^{i\pi\beta}|^2 > 0$. Near 0 the function $\varrho$ is like $x^{\beta - 1}$, and for large $x$ it is like $x^{-\beta - 1}$. So $\varrho > 0$ is integrable. The function $w(t) = \int_0^\infty e^{-xt} \varrho(x) \, dx$ is bounded and continuous for $t \ge 0$. By Tonelli's theorem and part 2, $\hat w(z) = \int_0^\infty \frac{\varrho(x)}{x + z} \, dx = \Phi(z)$ for $z > 0$. So $\hat w = \hat F$ for real $z > 1$, and then for $\operatorname{Re} z > 1$ by @thm:cif-identity. The transform determines the function, so $F = w$ almost everywhere. Both are continuous, so $F = w$ on $(0, \infty)$. This is @eq:volt-mittag-integral. The integrand is positive, it decreases in $t$, and $w(t) \to 0$ as $t \to \infty$ by dominated convergence. Since $E_\beta(-t) = F(t^{1/\beta})$, the claims follow.
:::

::: solution exr:volt-limit
1. By @thm:volt-paley-wiener, $r \in L^1(0, \infty)$ and $\int_0^\infty r = \hat r(0) = \frac{\hat a(0)}{1 - \hat a(0)}$. Write $g = g_\infty + g_0$. Then $g_0$ is bounded and tends to 0, and
$$ g(t) + (r * g)(t) = g_\infty \Big( 1 + \int_0^t r(s) \, ds \Big) + g_0(t) + (r * g_0)(t) . $$
By @cor:volt-bounded the last two terms tend to 0. The first one tends to $g_\infty (1 + \hat r(0)) = \frac{g_\infty}{1 - \hat a(0)}$, and $\hat a(0) = \int_0^\infty a(t) \, dt$.
2. Let $V$ be the Banach space of all bounded continuous functions $g$ on $[0, \infty)$ with the norm $\sup |g|$. For $t > 0$ let $T_t g = (r * g)(t) = \int_0^t r(s) g(t - s) \, ds$. This is a bounded linear map $V \to \mathbb{C}$. We show that $\lVert T_t \rVert = \int_0^t |r(s)| \, ds$. The bound $\le$ is clear. For the other one, let $\sigma(s) = \overline{r(s)} / |r(s)|$ on $(0, t)$ where $r(s) \ne 0$, and $\sigma(s) = 0$ elsewhere. By @thm:lsp-dense there are continuous functions $c_n$ that tend to $\sigma$ in $L^1(\mathbb{R})$. A subsequence converges almost everywhere. Replace $c_n$ by $c_n / \max(1, |c_n|)$. Then $|c_n| \le 1$, and the subsequence still tends to $\sigma$ almost everywhere, since $|\sigma| \le 1$. Let $g_n(x) = c_n(t - x)$ for $x \ge 0$. Then $|g_n| \le 1$, and $T_t g_n = \int_0^t r(s) c_n(s) \, ds$ tends to $\int_0^t |r|$ along the subsequence, by dominated convergence.

   For $g \in V$ the solution is $u = g + r * g$. It is continuous, and it is bounded by the hypothesis. So $\sup_t |T_t g| < \infty$ for each $g \in V$. By @thm:baire-uniform-boundedness, $\sup_t \lVert T_t \rVert < \infty$. So $\int_0^\infty |r| < \infty$, and @thm:volt-paley-wiener gives @eq:volt-pw-condition.
:::

::: solution exr:volt-normal-life
1. The probability that the normal law gives a positive number is $\frac12 \operatorname{erfc} \big( -\frac{2}{\sigma \sqrt2} \big)$, and $c \sigma \sqrt{2\pi}$ is its reciprocal. This is $1.000032$ for $\sigma = \frac12$ and $1.023280$ for $\sigma = 1$. Since $\int_0^\infty (t - 2) f(t) \, dt = c \sigma^2 e^{-2/\sigma^2}$, the means are $\mu = 2.000067$ and $\mu = 2.055248$.
2. The function `RenewalDensity` in `examples/N24/volterra` gives these values. The steps $0.01$ and $0.005$ give the same four digits.

| $t$ | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h$, $\sigma = \frac12$ | 0.1080 | 0.8082 | 0.3167 | 0.5966 | 0.5256 | 0.5046 | 0.4998 | 0.5000 |
| $h$, $\sigma = 1$ | 0.2643 | 0.5071 | 0.5101 | 0.4737 | 0.4878 | 0.4867 | 0.4865 | 0.4866 |

3. The numbers $\frac1\mu$ are $0.49998$ and $0.48656$, and the values at $t = 20$ agree with them to four digits. For $\sigma = 1$ the rate settles first. The time of replacement number $n$ has a standard deviation of about $\sigma \sqrt n$. For the larger $\sigma$ the times of different replacements overlap sooner, and the waves disappear.
:::

::: solution exr:volt-lean
The bounds have the sum $M \sum_n \frac{(MT)^n}{n!} = M e^{MT}$. In Mathlib the exponential series is `NormedSpace.expSeries_div_hasSum_exp`. The comparison test is `Summable.of_norm_bounded`, and `tsum_of_norm_bounded` gives the bound for the sum.

```lean
import Mathlib.Analysis.SpecialFunctions.Exponential

open Nat

theorem resolvent_series (a : ℕ → ℝ) (M T : ℝ)
    (h : ∀ n : ℕ, |a n| ≤ M ^ (n + 1) * T ^ n / n !) :
    Summable a ∧ |∑' n, a n| ≤ M * Real.exp (M * T) := by
  have hs : HasSum (fun n : ℕ => M ^ (n + 1) * T ^ n / n !)
      (M * Real.exp (M * T)) := by
    have h1 := (NormedSpace.expSeries_div_hasSum_exp (M * T)).mul_left M
    rw [← Real.exp_eq_exp_ℝ] at h1
    refine h1.congr_fun ?_
    intro n
    ring
  have hb : ∀ n, ‖a n‖ ≤ M ^ (n + 1) * T ^ n / n ! := h
  exact ⟨.of_norm_bounded hs.summable hb, tsum_of_norm_bounded hs hb⟩
```
:::
