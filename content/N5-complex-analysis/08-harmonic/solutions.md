---
title: Solutions
---

## Check yourself

::: answer chk:harm-conjugates
1. The function $e^z = e^x \cos y + i e^x \sin y$ is entire, so $v = e^x \sin y$ is a harmonic conjugate.
2. No. The [[laplacian]] of $x^2 + y^2$ is $4$, so the function is not harmonic, and the real part of a holomorphic function is harmonic.
3. Let $w = (z - 1)/(z + 1)$. A real value $w = t \le 0$ gives $z = (1 + t)/(1 - t) \in (-1, 1]$, and $z = -1$ is not in the set. So on $\mathbb{C} \setminus [-1, 1]$ the value $w$ is not in $(-\infty, 0]$, and $\operatorname{Log} w$ is holomorphic there. Its real part is the given function, and $\operatorname{Arg} w$ is a harmonic conjugate.
:::

::: answer chk:harm-mean-value
1. On the circle $u(re^{it}) = r^2 \cos 2t$, and the mean of $\cos 2t$ is $0$. So the mean is $0 = u(0)$.
2. By the mean value property $u(0) = 3$. The constant $3$ and $u$ solve the same Dirichlet problem on $D(0, 1)$, so $u = 3$ on $D(0, 1)$ by @cor:harm-uniqueness.
3. No. Such a point is a local maximum of $u$, so part 1 of @thm:harm-maximum makes $u$ constant.
:::

::: answer chk:harm-poisson
1. With $r = 0.5$ we have $1 - r^2 = 0.75$. So $P_{0.5}(0) = 0.75/0.25 = 3$, $P_{0.5}(\pi/2) = 0.75/1.25 = 0.6$ and $P_{0.5}(\pi) = 0.75/2.25 = \frac{1}{3}$.
2. The constant $u = 1$ is harmonic, and @eq:harm-poisson gives $1 = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) \, dt$. With the period $2\pi$ this is part 2.
3. By part 2 of @thm:harm-maximum the maximum and the minimum of $u$ on $\bar{\mathbb{D}}$ are taken on the circle, so they lie in $[0, 1]$. By the Poisson formula, $u(z)$ is a mean of the values $u(e^{it}) \in [0, 1]$ with the positive weight $P_r(\theta - t)$ of mean $1$. So $u(z) \in [0, 1]$.
:::

::: answer chk:harm-dirichlet
1. Write $\sin^2 \theta = \frac{1}{2} - \frac{1}{2} \cos 2\theta$. The term $\cos 2\theta$ is $\operatorname{Re} z^2$ on the circle, so $u = \frac{1}{2} - \frac{1}{2}(x^2 - y^2)$.
2. On the circle $\cos 2\theta = \operatorname{Re} z^2$ and $\sin \theta = \operatorname{Re}(-iz)$. So $f(z) = z^2 - iz$.
3. At $r = 0$ the arctangent is $0$, so $u(0) = \frac{1}{2}$. At $z = ir$ the quotient $2r/(1 - r^2)$ tends to $+\infty$, so $u(ir) \to \frac{1}{2} + \frac{1}{2} = 1$. This is the boundary value at $i$.
:::

::: answer chk:harm-harnack
1. Here $a = 0$, $R = 1$ and $r = \frac{1}{2}$, so $\frac{R - r}{R + r} = \frac{1}{3}$. Then @eq:harm-harnack gives $\frac{2}{3} \le u(1/2) \le 6$.
2. As $z \to 0$ the value $\log |z|$ tends to $-\infty$, and as $z \to \infty$ it tends to $+\infty$. The corollary needs a harmonic function on all of $\mathbb{C}$, and $\log |z|$ is not defined at $0$.
3. No. The difference $u_1 - u_0 = x/2$ is negative for $x < 0$. The sum converges locally uniformly on $\mathbb{D}$ to $\operatorname{Re} \frac{1}{1 - z/2} = \operatorname{Re} \frac{2}{2 - z}$.
:::

::: answer chk:harm-reflection
1. For $\operatorname{Im} z < 0$ we get $V(z) = -v(\bar z) = -2x(-y) = 2xy$. So $V$ is the polynomial $2xy$ on all of $\mathbb{C}$.
2. Part 2 of @thm:harm-schwarz-reflection, with $U = \mathbb{D}$, extends $f$ to a holomorphic $F$ on $\mathbb{D}$. The zeros on $[-\frac{1}{2}, \frac{1}{2}]$ have a limit point in $\mathbb{D}$, so $F = 0$ by the [[identity-theorem]]. So $f = 0$.
3. At first we do not know that $V$ has derivatives at the points of $I$. The values on the two sides are glued, and only continuity is clear. So the proof uses @thm:harm-mean-value-converse, which asks for continuity and means only.
:::

::: answer chk:harm-physics
1. The derivative $\Phi'(z) = 1 - 1/z^2$ is $0$ at $z = \pm 1$, so these are the stagnation points. At $z = 2$ the speed is $|\Phi'(2)| = \frac{3}{4}$.
2. Here $\psi = \operatorname{Im} z^2 = 2xy$, so the streamlines are the hyperbolas $xy = c$. The velocity $\overline{2z} = 2x - 2iy$ points down near the $y$ axis and out near the $x$ axis. This is the flow into a corner, with a stagnation point at $0$.
3. The formula gives $u = \frac{1}{\pi} \int_0^\infty \frac{y \, dt}{(x - t)^2 + y^2} = \frac{1}{\pi} \big( \frac{\pi}{2} + \arctan \frac{x}{y} \big)$. So $u = \frac{1}{2} + \frac{1}{\pi} \arctan \frac{x}{y} = 1 - \frac{\arg z}{\pi}$, with $\arg z \in (0, \pi)$.
:::

## Exercises

::: solution exr:harm-conjugates
1. Since $x^2 - y^2 = \operatorname{Re} z^2$ and $2xy = \operatorname{Im} z^2 = \operatorname{Re}(-iz^2)$, take $f = (1 - \frac{3i}{2}) z^2$. Then $v = \operatorname{Im} f = 2xy - \frac{3}{2}(x^2 - y^2)$.
2. The function $e^{iz} = e^{-y}(\cos x + i \sin x)$ has the imaginary part $u$. So $u = \operatorname{Re}(-ie^{iz})$, $f = -ie^{iz}$ and $v = -e^{-y} \cos x$.
3. Since $\frac{i}{z} = \frac{i(x - iy)}{x^2 + y^2} = \frac{y + ix}{x^2 + y^2}$, take $f = i/z$ on $\mathbb{C} \setminus \{0\}$. Then $v = \frac{x}{x^2 + y^2}$.
:::

::: solution exr:harm-poisson-trig
The identity $\cos^3 t = \frac{3}{4} \cos t + \frac{1}{4} \cos 3t$ and @eq:harm-poisson-series give $P[g] = \frac{3}{4} x + \frac{1}{4}(x^3 - 3xy^2)$, since $\cos 3t$ goes to $\operatorname{Re} z^3$. The [[laplacian]] of $x^3 - 3xy^2$ is $6x - 6x = 0$. The identity $\sin t \cos t = \frac{1}{2} \sin 2t$ gives $P[g] = \frac{1}{2} \operatorname{Im} z^2 = xy$, and $xy$ is harmonic.
:::

::: solution exr:harm-mean-x2y2
On the circle $x = \alpha + r \cos t$ and $y = \beta + r \sin t$. So
$$ x^2 - y^2 = \alpha^2 - \beta^2 + 2r(\alpha \cos t - \beta \sin t) + r^2 \cos 2t . $$
The functions $\cos t$, $\sin t$ and $\cos 2t$ have the mean $0$ over $[0, 2\pi]$. So the mean is $\alpha^2 - \beta^2 = u(a)$, for each $r > 0$.
:::

::: solution exr:harm-abs-cos
By @eq:harm-poisson-series each $\cos 2kt$ becomes $r^{2k} \cos 2k\theta$, so
$$ u(re^{i\theta}) = \frac{2}{\pi} + \frac{4}{\pi} \sum_{k \ge 1} \frac{(-1)^{k + 1}}{4k^2 - 1} r^{2k} \cos 2k\theta . $$
At $0$ we get $u(0) = 2/\pi \approx 0.637$, the mean of $g$. At $z = 1/2$ the sum is $\frac{1}{12} - \frac{1}{240} + \frac{1}{2240} - \frac{1}{16128} + \cdots \approx 0.07956$. So $u(1/2) \approx 0.6366 + 1.2732 \cdot 0.07956 \approx 0.738$.
:::

::: solution exr:harm-unbounded
1. The function $\operatorname{Im} z = y$ is harmonic and $0$ on $\mathbb{R}$. Also $-1/z = -\bar z/|z|^2$, so $\operatorname{Im}(-1/z) = y/(x^2 + y^2)$. It is the imaginary part of a holomorphic function on $\mathbb{H}$, continuous on $\bar{\mathbb{H}} \setminus \{0\}$ and $0$ on $\mathbb{R} \setminus \{0\}$. With $u = 0$ these are three solutions for the boundary values $0$.
2. Take $U = \mathbb{C}$, so $U^+ = \mathbb{H}$ and $I = \mathbb{R}$. Part 1 of @thm:harm-schwarz-reflection gives a harmonic $V$ on $\mathbb{C}$ with $V(z) = -u(\bar z)$ below the axis. It is bounded, so @cor:harm-liouville makes it constant. It is $0$ on $\mathbb{R}$, so $u = 0$.
:::

::: solution exr:harm-half-plane
For $z \in \mathbb{H}$ we have $|z + i| \ge 1$, so $f = \frac{i}{z + i}$ is holomorphic on a neighbourhood of $\bar{\mathbb{H}}$ and $|f| \le 1$. With $z = x + iy$,
$$ \operatorname{Re} \frac{i}{z + i} = \frac{y + 1}{x^2 + (y + 1)^2} , $$
and at $y = 0$ this is $g(x)$. The function of @prop:harm-half-plane and $\operatorname{Re} f$ are both bounded, harmonic on $\mathbb{H}$ and continuous up to $\mathbb{R}$ with the values $g$. Part 2 of @exr:harm-unbounded makes their difference $0$. So $u = \frac{y + 1}{x^2 + (y + 1)^2}$.
:::

::: solution exr:harm-source-vortex
1. Here $\Phi'(z) = 1/z$, so $v = \overline{1/z} = 1/\bar z = z/|z|^2$, and this formula holds on $\mathbb{C} \setminus \{0\}$. The stream function $\psi = \operatorname{Arg} z$ is constant on the rays from $0$, so the streamlines are rays. On $|z| = r$ the unit normal is $z/r$, and $v \cdot (z/r) = |z|^2/(r^2 \cdot r) = 1/r$. The flux is $2\pi r \cdot \frac{1}{r} = 2\pi$.
2. Here $\Phi'(z) = -i/z$, so $v = \overline{-i/z} = i/\bar z = iz/|z|^2$. The stream function $\psi = -\log |z|$ is constant on the circles $|z| = r$. The unit tangent of the circle, in the positive sense, is $T = iz/r$, and $v \cdot T = 1/r$. The circulation is $2\pi r \cdot \frac{1}{r} = 2\pi$.
:::

::: solution exr:harm-step
In @eq:harm-poisson-series each $\sin kt$ becomes $r^k \sin k\theta = \operatorname{Im} z^k$. So
$$ P[g](z) = \frac{1}{2} + \frac{2}{\pi} \operatorname{Im} \sum_{k \text{ odd}} \frac{z^k}{k} = \frac{1}{2} + \frac{1}{\pi} \operatorname{Im} \operatorname{Log} \frac{1 + z}{1 - z} . $$
The series of the logarithm is the difference of $\operatorname{Log}(1 + z) = \sum_k (-1)^{k + 1} z^k/k$ and $\operatorname{Log}(1 - z) = -\sum_k z^k/k$. The quotient is
$$ \frac{1 + z}{1 - z} = \frac{(1 + z)(1 - \bar z)}{|1 - z|^2} = \frac{1 - r^2 + 2ir \sin\theta}{|1 - z|^2} . $$
Its real part is positive, so its argument is $\arctan \frac{2r \sin\theta}{1 - r^2}$. This gives @eq:harm-step.
:::

::: solution exr:harm-schwarz-example
From @eq:harm-kernel, $P_{1/2}(t) = \frac{3/4}{5/4 - \cos t} = \frac{3}{5 - 4\cos t}$, so $g = \frac{1}{3} P_{1/2}$. Its Fourier series is $g(t) = \frac{1}{3} \sum_n 2^{-|n|} e^{int}$. With $\frac{e^{it} + z}{e^{it} - z} = 1 + 2 \sum_{n \ge 1} z^n e^{-int}$, the integral of @prop:harm-schwarz-formula is
$$ f(z) = \frac{1}{3} \Big( 1 + 2 \sum_{n \ge 1} \frac{z^n}{2^n} \Big) = \frac{1}{3} \Big( 1 + \frac{2z}{2 - z} \Big) = \frac{2 + z}{3(2 - z)} . $$
For the second way, the computation behind @eq:harm-kernel-complex gives $\operatorname{Re} \frac{A + B}{A - B} = \frac{|A|^2 - |B|^2}{|A - B|^2}$. With $A = 2$ and $B = e^{it}$ this is $\frac{3}{5 - 4\cos t}$. So $\operatorname{Re} \frac{2 + z}{2 - z} = 3g$ on the circle, and we find the same $f$. It is holomorphic on $D(0, 2)$, and $f(0) = \frac{1}{3}$ is real.
:::

::: solution exr:harm-poisson-proof
1. Here $|z^*| = 1/|z| > 1$. The function $\zeta \mapsto f(\zeta)/(\zeta - z^*)$ is holomorphic on the disc $D(0, \min(R, |z^*|))$, which contains the closed unit disc. So the integral is $0$ by @thm:cint-cauchy-disc.
2. We have $z - z^* = (|z|^2 - 1)/\bar z$ and $\zeta - z^* = (\zeta \bar z - 1)/\bar z$. So the difference is
$$ \frac{z - z^*}{(\zeta - z)(\zeta - z^*)} = \frac{1 - |z|^2}{(\zeta - z)(1 - \zeta \bar z)} . $$
For $|\zeta| = 1$ we have $1 - \zeta \bar z = \zeta (\bar\zeta - \bar z)$, so the denominator is $\zeta |\zeta - z|^2$.
3. By the [[cauchy-integral-formula]] and part 1, $f(z) = \frac{1}{2\pi i} \oint f(\zeta) \big( \frac{1}{\zeta - z} - \frac{1}{\zeta - z^*} \big) d\zeta$. Put $\zeta = e^{it}$, so $d\zeta = i\zeta \, dt$, and use part 2. This gives the formula for $f$; at $z = 0$ it is the mean value property. The kernel is real, so the real parts give @eq:harm-poisson for $u = \operatorname{Re} f$. A harmonic $u$ on a neighbourhood of $\bar{\mathbb{D}}$ is $\operatorname{Re} f$ on a disc $D(0, R)$ by @thm:harm-conjugate-exists.
:::

::: solution exr:harm-dirichlet-proof
1. Let $|g| \le M$, and let $c_n$ be the Fourier coefficients of $g$, so $|c_n| \le M$. For $|z| \le \rho < 1$ the series $\frac{e^{it} + z}{e^{it} - z} = 1 + 2 \sum_{n \ge 1} z^n e^{-int}$ converges uniformly in $t$. We integrate term by term and get $H[g](z) = c_0 + 2 \sum_{n \ge 1} c_n z^n$. This power series converges on $\mathbb{D}$, so $H[g]$ is holomorphic and $P[g] = \operatorname{Re} H[g]$ is harmonic.
2. The proof of @thm:harm-dirichlet-disc uses continuity of $g$ only near $\theta_0$ and boundedness of $g$ elsewhere. Write $P[g](z) - g(\theta_0) = \frac{1}{2\pi} \int P_r(\theta - t)(g(t) - g(\theta_0)) \, dt$. Choose $\delta$ with $|g(t) - g(\theta_0)| < \varepsilon$ for $|t - \theta_0| < \delta$. That part of the integral is less than $\varepsilon$. For $|\theta - \theta_0| < \delta/2$ the rest is at most $2M \max_{\delta/2 \le |s| \le \pi} P_r(s)$, which tends to $0$ by @prop:harm-kernel-properties.
3. Turn the disc so that $\theta_0 = 0$. Let $s$ be the step function of @eq:harm-step, with $s = 0$ on $(-\pi, 0)$ and $s = 1$ on $(0, \pi)$. Put $d = g(0^+) - g(0^-)$ and $h = g - ds$. Both one-sided limits of $h$ at $0$ are $g(0^-)$, so $h$ is continuous at $0$ after we change one value. By part 2, $P[h](r) \to g(0^-)$. By @eq:harm-step, $P[s](r) = \frac{1}{2}$ for each $r$. So $P[g](r) = P[h](r) + \frac{d}{2} \to \frac{1}{2}(g(0^-) + g(0^+))$.
:::

::: solution exr:harm-harnack-proof
1. By @eq:harm-harnack with $r = h$,
$$ -\frac{2h}{R + h} u(a) \le u(a + he) - u(a) \le \frac{2h}{R - h} u(a) . $$
Divide by $h$ and let $h \to 0$. Then $|\nabla u(a) \cdot e| \le \frac{2}{R} u(a)$. Take $e$ in the direction of $\nabla u(a)$.
2. The function $u = \operatorname{Re} \frac{1 + z}{1 - z} = \frac{1 - |z|^2}{|1 - z|^2}$ is positive on $\mathbb{D}$, and $u(0) = 1$. From $\frac{1 + z}{1 - z} = 1 + 2z + 2z^2 + \cdots$ we get $u = 1 + 2x + \cdots$, so $|\nabla u(0)| = 2 = \frac{2}{R} u(0)$ with $R = 1$.
3. For a positive harmonic $u$ on $\mathbb{C}$, part 1 holds on each disc $D(a, R)$. So $|\nabla u(a)| \le 2u(a)/R$ for all $R > 0$, and $\nabla u(a) = 0$. A function with gradient $0$ on $\mathbb{C}$ is constant.
:::

::: solution exr:harm-reflection-proof
1. Put $g(z) = \overline{f(\bar z)}$. For $z$ and $z + h$ in $W^*$,
$$ \frac{g(z + h) - g(z)}{h} = \overline{\Big( \frac{f(\bar z + \bar h) - f(\bar z)}{\bar h} \Big)} \to \overline{f'(\bar z)} $$
as $h \to 0$. So $g$ is holomorphic on $W^*$ and $g'(z) = \overline{f'(\bar z)}$.
2. By part 1, $F$ is holomorphic on $U^+$ and on $U^-$. It is continuous on $U$, because $f$ is real on $I$ and so $\overline{f(x)} = f(x)$ there. Take a disc $D \subseteq U$ about a point of $I$. By [[morera-theorem]] it is enough to show $\oint_{\partial T} F \, dz = 0$ for each triangle $T \subseteq D$. Cut $T$ with the real axis into triangles that lie on one side and have a side or a vertex on $I$. Let $T$ be such a triangle above the axis, and let $T_\varepsilon$ be its part with $\operatorname{Im} z \ge \varepsilon$. Then $\oint_{\partial T_\varepsilon} F \, dz = 0$ by @thm:cint-cauchy-disc in the convex set $D \cap \mathbb{H}$. As $\varepsilon \to 0$ the paths $\partial T_\varepsilon$ tend to $\partial T$. $F$ is uniformly continuous on $T$, so the integrals tend to $\oint_{\partial T} F \, dz$, which is therefore $0$.
:::

::: solution exr:harm-perron
We give the steps of the proof. Each step uses only the tools of this chapter.

1. Let $v$ have its maximum $M$ over $U$ at a point. The set $\{v = M\}$ is closed in $U$. At a point $b$ of it the mean of $v$ over small circles is at least $M$, and $v \le M$, so $v = M$ on these circles. So the set is also open, and it is $U$. In the same way, a subharmonic $v$ with $\limsup v \le 0$ at each boundary point has $v \le 0$ on $U$. For $w = \max(v_1, v_2)$ with $w(a) = v_1(a)$, the mean of $v_1$ is at least $v_1(a)$, and the mean of $w$ is at least the mean of $v_1$.
2. Call the new function $V$. It is continuous by @thm:harm-dirichlet-disc. On $D(a, r)$ the function $v - V$ is subharmonic with boundary values $0$, so $v \le V$ by part 1. At points of $D(a, r)$ the mean value property of $V$ holds with equality. Near points outside $\bar D(a, r)$, $V = v$. At a point $b$ of the circle, $V(b) = v(b)$ is at most the mean of $v$, which is at most the mean of $V$.
3. The constant $\min g$ is in $\mathcal{P}$, and part 1 gives $v \le \max g$ for each $v \in \mathcal{P}$. So $u$ is finite. Fix $\bar D(a, r) \subseteq U$ and $b \in D(a, r)$. Take $v_n \in \mathcal{P}$ with $v_n(b) \to u(b)$. Replace $v_n$ by $\max(v_1, \dots, v_n)$ and then by the function of part 2. This gives an increasing sequence in $\mathcal{P}$ of functions that are harmonic on $D(a, r)$ and bounded above. @thm:harm-harnack-principle gives a harmonic limit $W \le u$ on $D(a, r)$ with $W(b) = u(b)$. For a second point $c$, do the same with a sequence that also takes the values $\max(v_n, w_n)$, where $w_n(c) \to u(c)$. The new limit $W'$ satisfies $W \le W' \le u$ and $W'(b) = W(b)$. So $W - W' \le 0$ has the maximum $0$ at $b$, and part 1 of @thm:harm-maximum gives $W' = W$. So $u(c) = W(c)$, and $u = W$ is harmonic on $D(a, r)$.
4. Let $v \in \mathcal{P}$ and $\varepsilon > 0$. The function $v + \varepsilon \log |z|$ is subharmonic on $D'(0, 1)$. Its upper limit is at most $0$ at the circle and $-\infty$ at $0$, because $v$ is bounded above near $0$. By part 1 it is at most $0$, so $v \le -\varepsilon \log |z|$. Let $\varepsilon \to 0$. Then $v \le 0$, and since $0 \in \mathcal{P}$ we get $u = 0$. A solution of the Dirichlet problem would be in $\mathcal{P}$, so it would be at most $0$ and could not tend to $1$ at $0$.
:::

::: solution exr:harm-harnack-removable
1. Let $|u| \le M$. Then $|w| \le M$ by @thm:harm-maximum, so $|h| \le 2M$, and $h = 0$ on $|z| = \frac{1}{2}$. The function $\phi = h + \varepsilon \log(2|z|)$ is harmonic on $\delta < |z| < \frac{1}{2}$. It is $0$ on the outer circle. On the inner circle it is at most $2M + \varepsilon \log(2\delta)$, which is negative for small $\delta$. By @thm:harm-maximum, $\phi \le 0$ on the annulus. Each $z$ with $0 < |z| < \frac{1}{2}$ lies in such an annulus.
2. As $\varepsilon \to 0$ we get $h \le 0$. The same argument for $-h$ gives $h \ge 0$. So $u = w$ on $0 < |z| < \frac{1}{2}$. Put $u(0) = w(0)$. Then $u$ is harmonic near $0$, and so on $D(0, 1)$.
3. A harmonic extension would be continuous at $0$, so bounded near $0$. But $\log |z| \to -\infty$ as $z \to 0$. The hypothesis that fails is boundedness.
:::

::: solution exr:harm-compute
1. The exact value is $0.7379180882$. The program gives $0.7330827781$ with $N = 16$, $0.7376114319$ with $N = 64$ and $0.7378989140$ with $N = 256$. The errors are $4.8 \cdot 10^{-3}$, $3.1 \cdot 10^{-4}$ and $1.9 \cdot 10^{-5}$. Each step multiplies $N$ by $4$ and divides the error by $16$, so the error falls like $N^{-2}$. The trapezoid rule on $N$ points adds the Fourier coefficients of the integrand at the multiples of $N$ to its mean. For $|\cos t|$ these coefficients are of the size $1/N^2$. For a trigonometric polynomial of degree $d$ they are of the size $r^{N - d}$, so the error falls geometrically.
2. The value at the node $(0.5, 0)$ is $0.731818$ with $m = 20$ (1377 sweeps), $0.734475$ with $m = 40$ (4971 sweeps) and $0.736057$ with $m = 80$ (18062 sweeps). The errors are $6.1 \cdot 10^{-3}$, $3.4 \cdot 10^{-3}$ and $1.9 \cdot 10^{-3}$, so they fall like $h$. The boundary values sit at grid nodes near the circle, not on it, and this costs an error of the size $h$. The Poisson integral with $N = 256$ is more accurate than the finest grid, and it costs $256$ terms instead of millions of updates.
:::

::: solution exr:harm-lean
The two hypotheses give a harmonic difference by `HarmonicOnNhd.sub`. The mean value property for it turns the average into $(u - w)(c)$, and this is $u(c) - w(c)$ by definition.

```lean
import Mathlib

open InnerProductSpace Metric

/-- The mean value property for one harmonic function. -/
example (u : ℂ → ℝ) (c : ℂ) (R : ℝ) (hu : HarmonicOnNhd u (closedBall c |R|)) :
    Real.circleAverage u c R = u c :=
  hu.circleAverage_eq

/-- The mean of a difference of two harmonic functions. -/
example (u w : ℂ → ℝ) (c : ℂ) (R : ℝ) (hu : HarmonicOnNhd u (closedBall c |R|))
    (hw : HarmonicOnNhd w (closedBall c |R|)) :
    Real.circleAverage (u - w) c R = u c - w c := by
  rw [(hu.sub hw).circleAverage_eq]
  rfl
```
:::
