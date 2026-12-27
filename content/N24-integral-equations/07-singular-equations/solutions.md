---
title: Solutions
---

## Check yourself

::: answer chk:siec-opening
1. The numerator $At + C$ must be 0 at $t = -1$, so $C = A = -2\alpha U$. The solution is $-2\alpha U \sqrt{\frac{1 + x}{1 - x}}$. Its integral is $\pi C = -2\pi\alpha U$, so the lift coefficient is $-2\pi\alpha$.
2. Only for $A = C = 0$, because both $C = -A$ and $C = A$ are necessary. This is not a solution for $\alpha U \ne 0$.
3. In the variable $\frac xh$ the kernel $\frac{dt}{x - t}$ does not change. So $\gamma$ is the same function of $\frac xh$. The circulation gets the factor $h$. The width $2h$ in the definition of $C_L$ removes it, and $C_L = 2\pi\alpha$ as before.
:::

::: answer chk:siec-constant
1. For all $a \ne \pm 1$, since $b = 1$ and the condition is $a^2 \ne 1$.
2. $S\tau = \tau$, so $\varphi = \frac{\tau}{1 + i} = \frac{1 - i}{2} \, \tau$.
3. If $aI + bS = \lambda I + K$ with a compact $K$, then $S - \frac{\lambda - a}{b} I$ is compact. But $S$ acts as 1 on one space of infinite dimension, and as $-1$ on another one. On at least one of them $S - cI$ is a multiple of the identity with a factor that is not 0, and this is not compact.
:::

::: answer chk:siec-regularizer
1. It is 0, because a number commutes with $S$.
2. Here $a^2 - b^2 = -t^2$, so $B\varphi = -\frac{1}{t^2} (-tS\varphi) = \frac1t S\varphi$. By @eq:siec-commutator-t we have $S(t\psi) = tS\psi + 2\psi_{-1}$. With $\psi = S\varphi$ and $\psi_{-1} = -\varphi_{-1}$ this gives $BA\varphi = \frac1t S(tS\varphi) = \varphi - \frac{2\varphi_{-1}}{t}$.
3. The function $e = \frac{1}{a^2 - b^2}$ must be bounded, so that $B$ is a bounded operator. It must also be continuous, so that $[e, S]$ is compact. Since $a^2 - b^2$ is continuous on the closed curve, both hold if it has no zero.
:::

::: answer chk:siec-solvability
1. $\int_\Gamma f(t) \psi(t) \, dt = 0$ for each $\psi \in L^2(\Gamma)$ with $\psi(t) + \int_\Gamma k(\tau, t) \psi(\tau) \, d\tau = 0$.
2. The first term has the powers $t^n$ with $n \ge 0$, and the second one those with $n \le -3$. So $f_{-1} = f_{-2} = 0$ is necessary, and it is also sufficient.
3. $\dim \ker A = 2 + 1 = 3$. So there are three free constants, and $f$ satisfies one condition.
:::

::: answer chk:siec-interval
1. $\varphi(x) = \frac{T_4(x) + C}{\sqrt{1 - x^2}}$ with an arbitrary $C$.
2. The condition @eq:siec-both-ends is $\int_{-1}^1 \frac{t + c}{\sqrt{1 - t^2}} \, dt = \pi c = 0$. So only for $c = 0$.
3. The function $\sqrt{1 - t^2}$ is not a multiple of $\frac{1}{\sqrt{1 - t^2}}$, so it is not in the null space. The null space only says that all solutions of $T\varphi = -x$ in $\mathcal{L}$ are $\sqrt{1 - x^2} + \frac{C}{\sqrt{1 - x^2}}$. The expansion $\sqrt{1 - t^2} = \frac{T_0 - T_2}{2\sqrt{1 - t^2}}$ gives $-\frac12 U_1 = -x$, as it should.
:::

::: answer chk:siec-logarithm
1. $\varphi(t) = \frac{3 \, T_3(t)}{\sqrt{1 - t^2}}$. The length is 2, so this is the only solution.
2. The interval has the length 4, with $c = 2$ and $h = 2$. With $x = 2 + 2u$ we get $f = 2p + q + 2pT_1(u)$. So the condition is $f_0 = 2p + q = 0$.
3. The operator $L$ maps $\frac{T_n}{\sqrt{1 - t^2}}$ to $\frac1n T_n$, and not $T_n$ to $\frac1n T_n$. The two functions are different. The formula is an equation $L(wT_n) = \frac1n T_n$ with the weight $w = \frac{1}{\sqrt{1 - t^2}}$.
:::

::: answer chk:siec-hypersingular
1. $x\sqrt{1 - x^2} = \frac12 \sqrt{1 - x^2} \, U_1(x)$, so the result is $\frac12 \cdot (-2) \, U_1(x) = -2x$.
2. No. The derivative jumps from 1 to $-1$ at 0, so it is not Hölder continuous there. For $x = 0$ we have $\int_{|t| > \varepsilon} \frac{1 - |t|}{t^2} \, dt - \frac2\varepsilon = -2 + 2\log\varepsilon$, and this has no limit.
3. By @eq:siec-hypersingular and part 1, $\delta(x) = \frac1\kappa \sqrt{1 - x^2} \, \big( p_0 + \frac{p_1}{2} x \big)$. This is never negative if and only if $|p_1| \le 2p_0$. So the pressure itself may be negative at one end, for $p_0 < |p_1| \le 2p_0$, and the crack is still open.
:::

## Exercises

::: solution exr:siec-second-kind
1. $S\tau = \tau$. So $\varphi = c\tau$ gives $3c = 1$, and $\varphi = \frac\tau3$. By @thm:siec-constant this is the only solution, because $1 \ne 4$.
2. $\operatorname{Re} \tau = \frac12 \big( \tau + \frac1\tau \big)$, and $S\frac1\tau = -\frac1\tau$. On $\tau$ the operator is the factor 3, and on $\frac1\tau$ it is the factor $-1$. So $\varphi = \frac\tau6 - \frac{1}{2\tau}$.
3. For $b \ne \pm 1$. The functions $\tau^n$ are orthogonal in $L^2(\Gamma)$. The operator $I + bS$ multiplies them by $1 + b$ for $n \ge 0$ and by $1 - b$ for $n < 0$. So the inverse has the norm $\max \big( \frac{1}{|1 + b|}, \frac{1}{|1 - b|} \big)$.
:::

::: solution exr:siec-excluded
1. This is part 2 of @thm:siec-constant with $a = b = 1$. Since $S\tau = \tau$, there are solutions: $\varphi = \frac\tau2 + \psi$ with $S\psi = -\psi$. In terms of the Fourier series, $\psi = \sum_{n < 0} \psi_n \tau^n$ with $\sum |\psi_n|^2 < \infty$. The solution has infinitely many free constants.
2. $S\frac1\tau = -\frac1\tau \neq \frac1\tau$, so the condition $Sf = f$ is violated. We also see it directly: $\varphi + S\varphi = 2P_+\varphi$ has no powers $\tau^n$ with $n < 0$.
3. The operator $(1 + \delta)I + S$ multiplies $\tau$ by $2 + \delta$ and $\frac1\tau$ by $\delta$. So $\varphi = \frac{\tau}{2 + \delta} + \frac{\varepsilon}{\delta\tau}$. For $\delta \to 0$ the second term grows without a bound. If $\frac\varepsilon\tau$ is an error in the data $f = \tau$, the solution is useless when $\delta$ is much smaller than $\varepsilon$.
:::

::: solution exr:siec-first-density
1. By @eq:siec-two-integrals the first way gives $\frac1\pi \int_{-1}^1 \frac{dt}{\sqrt{1 - t^2}} + x \cdot 0 = 1$. The second way gives $T \big( \frac{T_1}{\sqrt{1 - t^2}} \big) = U_0 = 1$.
2. $t^2 = \frac12 (T_0 + T_2)$, so the transform is $\frac12 U_1 = x$. And $t^3 = \frac14 (3T_1 + T_3)$, so the transform is $\frac14 (3U_0 + U_2) = \frac14 (3 + 4x^2 - 1) = x^2 + \frac12$.
3. By part 2 and part 1, $T \big( \frac{t^3 - t/2}{\sqrt{1 - t^2}} \big) = x^2$. By part 1 of @thm:siec-finite-hilbert all solutions in $\mathcal{L}$ are
$$ \varphi(x) = \frac{x^3 - \frac12 x + C}{\sqrt{1 - x^2}} , \qquad C \in \mathbb{C} . $$
:::

::: solution exr:siec-constant-density
1. For small $\varepsilon$
$$ \int_{-1}^{x - \varepsilon} \frac{dt}{t - x} + \int_{x + \varepsilon}^1 \frac{dt}{t - x} = \log\frac{\varepsilon}{1 + x} + \log\frac{1 - x}{\varepsilon} = \log\frac{1 - x}{1 + x} . $$
So $(T1)(x) = \frac1\pi \log\frac{1 - x}{1 + x}$. It tends to $+\infty$ for $x \to -1$ and to $-\infty$ for $x \to 1$, like a logarithm. The density 1 does not tend to 0 at the ends, and this is the logarithm of part 2 of @prop:plem-ends.
2. We have $\lVert 1 \rVert_{\mathcal{L}}^2 = \int_{-1}^1 \sqrt{1 - t^2} \, dt = \frac\pi2$ and $\int_{-1}^1 1 \, dt = 2$. So @eq:siec-hilbert-norm says $\lVert T1 \rVert_{\mathcal{L}}^2 = \frac\pi2 - \frac4\pi$. After multiplication by $\pi^2$
$$ \int_{-1}^1 \Big( \log\frac{1 - x}{1 + x} \Big)^2 \sqrt{1 - x^2} \, dx = \frac{\pi^3}{2} - 4\pi = 2.936768 . $$
A quadrature rule gives the same number.
:::

::: solution exr:siec-hilbert-kernel
1. The mean of $\sin 2s$ is 0. By @eq:siec-hilbert-fourier $\mathcal{H}\cos 2s = -\sin 2s$. So $\varphi(s) = -\cos 2s + c$ with an arbitrary constant $c$, and by @ex:siec-hilbert-equation there are no other solutions in $L^2(-\pi, \pi)$.
2. $\sin^2 s = \frac12 - \frac12 \cos 2s$ has the mean $\frac12 \ne 0$. So there is no solution. The function $\sin^2 s - \frac12 = -\frac12 \cos 2s$ has the mean 0. From $\mathcal{H}\sin 2s = \cos 2s$ we get $\varphi(s) = -\frac12 \sin 2s + c$.
3. Put $\varphi = p\cos 2s + q\sin 2s$. Then $\varphi + \mathcal{H}\varphi = (p + q)\cos 2s + (q - p)\sin 2s$. So $q = \frac12$, $p = -\frac12$, and $\varphi(s) = \frac12 (\sin 2s - \cos 2s)$. On the functions $e^{ins}$ the operator $I + \mathcal{H}$ is the multiplication by $1 \pm i$ for $n \ne 0$ and by 1 for $n = 0$. None of these numbers is 0, so there is only this one solution.
:::

::: solution exr:siec-commutator-powers
1. By @eq:siec-commutator-kernel the kernel is $\frac{t - \tau}{\pi i(\tau - t)} = -\frac{1}{\pi i}$. So
$$ [\tau, S]\varphi = -\frac{1}{\pi i} \int_\Gamma \varphi(\tau) \, d\tau . $$
This is a constant. On the unit circle $\int_\Gamma \varphi \, d\tau = 2\pi i\varphi_{-1}$, so the constant is $-2\varphi_{-1}$ as in @eq:siec-commutator-t.
2. We have $\frac{t^m - \tau^m}{\tau - t} = -\sum_{j=0}^{m-1} t^j \tau^{m-1-j}$. So
$$ [a, S]\varphi = -\frac{1}{\pi i} \sum_{j=0}^{m-1} t^j \int_\Gamma \tau^{m-1-j} \varphi(\tau) \, d\tau . $$
The result is a polynomial in $t$ of degree less than $m$, so the dimension is at most $m$. On the unit circle the integral is $2\pi i\varphi_{j-m}$, and $[a, S]\varphi = -2\sum_{j=0}^{m-1} \varphi_{j-m} t^j$. The numbers $\varphi_{-m}, \ldots, \varphi_{-1}$ are arbitrary. So the range is the space of all polynomials of degree less than $m$, and its dimension is $m$.
3. $\frac1t - \frac1\tau = \frac{\tau - t}{t\tau}$, so the kernel is $\frac{1}{\pi i \, t\tau}$. Hence $[a, S]\varphi = \frac{1}{\pi i t} \int_\Gamma \frac{\varphi(\tau)}{\tau} \, d\tau$. This is a multiple of $\frac1t$, and on the unit circle it is $\frac{2\varphi_0}{t}$.
:::

::: solution exr:siec-two-regularizers
1. Let $B_1$ and $B_2$ be regularizers. Then
$$ B_1 - B_2 = B_1(I - AB_2) + (B_1A - I)B_2 . $$
Both terms are products of a bounded and a compact operator, so they are compact (@prop:fred-ideal).
2. $(B + K)A - I = (BA - I) + KA$ and $A(B + K) - I = (AB - I) + AK$ are compact.
3. The formula in part 1 with $B_1 = B'$ and $B_2 = B$ uses only that $I - AB$ and $B'A - I$ are compact. So $B' - B$ is compact, and $B'$ is a regularizer by part 2.
4. The definition is symmetric in $A$ and $B$, so $A$ is a regularizer of $B$, and $B$ is a Fredholm operator. By @thm:fred-index-stable $BA = I + (BA - I)$ has the index of $I$, which is 0. So $\operatorname{ind} B + \operatorname{ind} A = 0$. For the first operator of the example $\operatorname{ind} A = 1$ and $B = \frac{1}{4t} \big( (1 + t)I - (1 - t)S \big)$. The multiplication by $\frac{1}{4t}$ is invertible, so $B$ has the same index as $(1 + t)I - (1 - t)S$. This is the second operator, and its index is $-1$.
:::

::: solution exr:siec-one-end
1. For $f = 1$ we need $T \big( \sqrt{\frac{1 + t}{1 - t}} \big) = T \big( \frac{1 + t}{\sqrt{1 - t^2}} \big) = U_{-1} + U_0 = 1$. So $\varphi_1(x) = -\sqrt{\frac{1 - x}{1 + x}}$.
2. In the same way $T \big( \sqrt{\frac{1 - t}{1 + t}} \big) = -1$, and @eq:siec-bounded-left gives $\varphi_2(x) = \sqrt{\frac{1 + x}{1 - x}}$. All solutions are $\frac{x + C}{\sqrt{1 - x^2}}$, with $C = -1$ and $C = 1$ in the two cases. The integral is $\pi C$, so the solution with the integral 0 is $\frac{x}{\sqrt{1 - x^2}}$.
3. By part 3 of @exr:siec-first-density the solutions are $\frac{x^3 - \frac12 x + C}{\sqrt{1 - x^2}}$, and the numerator must be 0 at $x = 1$. So $C = -\frac12$, and $x^3 - \frac12 x - \frac12 = (x - 1) \big( x^2 + x + \frac12 \big)$. Hence
$$ \varphi_1(x) = -\sqrt{\frac{1 - x}{1 + x}} \, \Big( x^2 + x + \frac12 \Big) . $$
4. The condition @eq:siec-both-ends is $\int_{-1}^1 \frac{t^2 + c}{\sqrt{1 - t^2}} \, dt = \pi \big( \frac12 + c \big) = 0$, so $c = -\frac12$. The solutions for this $c$ are $\frac{x^3 - x + C}{\sqrt{1 - x^2}}$. With $C = 0$ we get $\varphi(x) = -x\sqrt{1 - x^2}$. This agrees with the second formula of @eq:siec-chebyshev for $n = 2$, since $x^2 - \frac12 = \frac12 T_2$ and $x = \frac12 U_1$.
:::

::: solution exr:siec-lift
1. In @eq:siec-wing-lift put $t = \cos\theta$. Then $\sqrt{\frac{1 + t}{1 - t}} \, dt$ becomes $(1 + \cos\theta) \, d\theta$ on $(0, \pi)$, and
$$ C_L = 2\int_0^\pi (1 + \cos\theta) \Big( \alpha - \sum_{n \ge 0} c_n \cos n\theta \Big) d\theta = 2\pi \Big( \alpha - c_0 - \frac{c_1}{2} \Big) . $$
2. $w'(x) = \beta(1 - 3x^2) = \beta \big( {-\frac12} - \frac32 T_2(x) \big)$. So $c_0 = -\frac\beta2$, $c_1 = 0$, and $C_L = 2\pi \big( \alpha + \frac\beta2 \big)$. The solution is bounded at both edges if @eq:siec-both-ends holds for $f = -2U(\alpha - w')$. This is $\alpha - c_0 = 0$, so $\alpha = -\frac\beta2$. For this angle the lift is 0. The right side of @eq:siec-wing is then $-3\beta U \, T_2$, so $\gamma(x) = 6\beta U x \sqrt{1 - x^2}$. For $\beta > 0$ the rear half of the wing pushes up, and the front half pushes down.
3. For $\gamma_1 = 2\alpha U \frac{1 - x}{\sqrt{1 - x^2}}$ we have $\int x\gamma_1 \, dx = 2\alpha U \int_0^\pi (\cos\theta - \cos^2\theta) \, d\theta = -\pi\alpha U$. The circulation is $2\pi\alpha U$. So $x_* = -\frac12$.
4. The solution of @eq:siec-wing with the condition at the rear edge is linear in the right side. So $\gamma = \gamma_1 + \gamma_w$, where $\gamma_1$ is the solution for the flat plate with the angle $\alpha$, and $\gamma_w$ belongs to $\alpha = 0$ and does not depend on $\alpha$. By part 3 $\int \big( x + \frac12 \big) \gamma_1 \, dx = 0$, and only $\int \big( x + \frac12 \big) \gamma_w \, dx$ is left.
:::

::: solution exr:siec-log-outside
1. Both sides are even in $x$, so let $x > 1$. We can differentiate under the integral. By @eq:plem-inverse-root the integral $\int_{-1}^1 \frac{1}{\sqrt{1 - t^2}} \frac{dt}{t - x}$ is $2\pi i \cdot \frac{i}{2\sqrt{x^2 - 1}} = -\frac{\pi}{\sqrt{x^2 - 1}}$. So the derivative of the left side is $-\frac{1}{\sqrt{x^2 - 1}}$, and this is the derivative of $-\log \big( x + \sqrt{x^2 - 1} \big)$. Hence the two sides differ by a constant. For $x \to \infty$ we have $\log|x - t| = \log x + O(\frac1x)$, so the left side is $-\log x + O(\frac1x)$. The right side is $\log 2 - \log(2x) + o(1) = -\log x + o(1)$. So the constant is 0.
2. For $x = 1 + d$ we have $x + \sqrt{x^2 - 1} = 1 + \sqrt{2d} + O(d)$. So the potential is $\log 2 - \sqrt{2d} + O(d)$. On the strip it is constant. Outside it falls with an infinite slope at the end, and there the electric field is infinite.
3. $x + \sqrt{x^2 - 1} = 2$ gives $x^2 - 1 = (2 - x)^2$, so $x = \frac54$. The ellipse has the half axes $a = \frac54$ and $b = \sqrt{a^2 - 1} = \frac34$. By @eq:layr-ellipse-capacity its capacity is $\frac{a + b}{2} = 1$. For complex $z$ the potential is $\log 2 - \log|z + \sqrt{z^2 - 1}|$, and the set $|z + \sqrt{z^2 - 1}| = R$ is the ellipse with the foci $\pm 1$ and $a + b = R$. So the ellipse is the set where the potential is 0. If we move the charge from the strip to this ellipse, with the same potential outside, then the ellipse carries its equilibrium density and has the constant 0. By @eq:layr-capacity this means that the capacity is 1.
:::

::: solution exr:siec-capacity
1. The capacity tends to $\frac h2$. The length is $\ell = 2h$, so this is $\frac\ell4$, as in @eq:siec-interval-capacity. The capacity is 1 for $\ell = 4$.
2. The element of length is $ds = \sqrt{a^2\sin^2 t + b^2\cos^2 t} \, dt$. So the charge $\psi_0 \, ds$ is $\frac{dt}{2\pi}$, on the upper half ($0 < t < \pi$) and on the lower half. With $|dx| = a\sin t \, dt = \sqrt{a^2 - x^2} \, dt$ the two halves together give the density
$$ 2 \cdot \frac{1}{2\pi\sqrt{a^2 - x^2}} = \frac{1}{\pi\sqrt{a^2 - x^2}} . $$
It does not depend on $b$, and it is the equilibrium density of the interval $[-a, a]$.
3. Here $a = 2$, and the capacity is $\frac{2 + b}{2} = 1 + \frac b2 \ne 1$. So $S_0\psi = 1$ has exactly one solution, for each $b > 0$. With $V = -\frac{1}{2\pi} \log \big( 1 + \frac b2 \big)$ it is $\psi = \frac{\psi_0}{V}$. Its total charge is $\frac1V = -\frac{2\pi}{\log(1 + b/2)}$, which is about $-\frac{4\pi}{b}$ for a small $b$. The equation of the thin strip is uniquely solvable but close to one that is not, and its solution is large.
:::

::: solution exr:siec-finite-end
1. Write $\varphi(t) = \varphi(0) + \varphi'(0) t + g(t)$ with $|g(t)| \le Mt^{1 + \alpha}$. Then
$$ \int_\varepsilon^1 \frac{\varphi(t)}{t^2} \, dt = \varphi(0) \Big( \frac1\varepsilon - 1 \Big) - \varphi'(0) \log\varepsilon + \int_\varepsilon^1 \frac{g(t)}{t^2} \, dt . $$
The last integral converges. So the finite part is $-\varphi(0) + \int_0^1 \frac{g(t)}{t^2} \, dt$. For $\varphi = 1$ and for $\varphi = 1 + t$ we have $g = 0$, and both finite parts are $-1$.
2. For $\varphi = 1$ the new integral is $\frac12 \int_0^{1/2} \frac{du}{u^2}$. We have $\frac12 \int_\varepsilon^{1/2} \frac{du}{u^2} = \frac{1}{2\varepsilon} - 1$, and its finite part is $-1$ as before. For $\varphi(t) = t$ the old value is the finite part of $\int_0^1 \frac{dt}{t}$, which is 0. The new integral is $\int_0^{1/2} \frac{du}{u}$ with $\int_\varepsilon^{1/2} \frac{du}{u} = -\log 2 - \log\varepsilon$, so its finite part is $-\log 2$. The logarithm depends on the unit of length, and the usual rule for the substitution is false.
3. The two finite parts have the terms $-\frac{\varphi(0)}{\varepsilon} + \varphi'(0) \log\varepsilon$ and $-\frac{\varphi(0)}{\varepsilon} - \varphi'(0) \log\varepsilon$, since the derivative of $\varphi(-t)$ at 0 is $-\varphi'(0)$. In the sum the logarithms cancel, and $-\frac{2\varphi(0)}{\varepsilon}$ is left. This is @eq:siec-finite-part. So at an inner point the unit of length has no effect.
:::

::: solution exr:siec-not-onto
1. For $\varphi \in L^2(-1, 1)$ let $\tilde\varphi$ be the function on $\mathbb{R}$ that is 0 outside $(-1, 1)$. For Lipschitz functions $\varphi$ that are 0 near $\pm 1$ the function $T\varphi$ is the restriction of $iS\tilde\varphi$ to $(-1, 1)$. By part 2 of @prop:plem-line $S$ is unitary on $L^2(\mathbb{R})$, so $\lVert T\varphi \rVert \le \lVert \varphi \rVert$. These functions are dense in $L^2(-1, 1)$, and $T$ is continuous from $\mathcal{L}$ to $\mathcal{L}$. Hence the bound holds for all $\varphi \in L^2(-1, 1)$.
2. By @thm:siec-finite-hilbert the null space in $\mathcal{L}$ is spanned by $\frac{1}{\sqrt{1 - t^2}}$. This function is not in $L^2(-1, 1)$, because $\int_{-1}^1 \frac{dt}{1 - t^2}$ diverges. So $T$ is one to one on $L^2(-1, 1)$. The solutions of $T\varphi = 1$ in $\mathcal{L}$ are $\frac{t + C}{\sqrt{1 - t^2}}$. The square $\frac{|t + C|^2}{1 - t^2}$ is integrable near 1 only for $C = -1$, and near $-1$ only for $C = 1$. So no solution is in $L^2(-1, 1)$.
3. By part 4 of @thm:siec-finite-hilbert there is a solution that is bounded near both ends. It is locally Hölder continuous, so it is bounded and in $L^2(-1, 1)$.
4. Let $\lambda(f) = \int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt$, and let $g \in L^2(-1, 1)$ satisfy $\int_{-1}^1 fg \, dt = 0$ for each polynomial $f$ with $\lambda(f) = 0$. For each polynomial $p$ the polynomial $p - \frac{\lambda(p)}{\pi}$ has this property, since $\lambda(1) = \pi$. So with $\kappa = \frac1\pi \int_{-1}^1 g \, dt$
$$ \int_{-1}^1 p \, g \, dt = \kappa \, \lambda(p) , \qquad \int_{-1}^1 p(t) \Big( g(t) - \frac{\kappa}{\sqrt{1 - t^2}} \Big) dt = 0 \quad \text{for all } p . $$
The function in the bracket is integrable, and each continuous function on $[-1, 1]$ is a uniform limit of polynomials. So the bracket is 0 almost everywhere, and $g = \frac{\kappa}{\sqrt{1 - t^2}}$. This is in $L^2(-1, 1)$ only for $\kappa = 0$. So $g = 0$, and the polynomials are dense by @prop:hilb-perp-perp. The range of $T$ contains them, and it does not contain 1. So it is dense and not closed. The range of a Fredholm operator is closed.
:::

::: solution exr:siec-power
1. For $z \notin [-1, 1]$ the number $\frac{z - 1}{z + 1}$ is not in $(-\infty, 0]$. So with the principal power $F$ is holomorphic off $[-1, 1]$, and $F(z) \to 1$ as $|z| \to \infty$. Since $\frac{z - 1}{z + 1} = 1 - \frac{2}{z + 1}$, the imaginary part has the sign of $\operatorname{Im} z$. So the limits from above (this is the left side) and from below are $F^\pm = e^{\pm \pi i\mu} \rho$. Hence $F^+ - F^- = 2i\sin(\pi\mu) \, \rho$. Let $\Phi$ be the Cauchy integral of $\rho$. The function $F - 1 - 2i\sin(\pi\mu) \, \Phi$ has no jump on $(-1, 1)$, and as in @ex:plem-root it is holomorphic in the plane without $\pm 1$. Near $\pm 1$ it is at most of the order $|z \mp 1|^{-|\mu|}$ up to a constant, by @prop:plem-ends. Since $|\mu| < 1$, the singularities are removable. It tends to 0 at infinity, so it is 0. Therefore
$$ S\rho = \Phi^+ + \Phi^- = \frac{F^+ + F^- - 2}{2i\sin\pi\mu} = \frac{\cos(\pi\mu) \, \rho - 1}{i\sin\pi\mu} , $$
and $T = iS$ gives @eq:siec-power. For $\mu = \frac14$ and $x = 0.3$ the formula gives $-0.557593$, and a quadrature rule for the principal value gives the same number.
2. For $\varphi = C\rho$ we get $\varphi + \lambda T\varphi = C\rho \, \big( 1 + \lambda\cot\pi\mu \big) - \frac{C\lambda}{\sin\pi\mu}$. So we need $\lambda = -\tan\pi\mu$, that is, $\mu = -\frac1\pi \arctan\lambda$, and this is in $(-\frac12, \frac12)$. Then $C = -\frac{\sin\pi\mu}{\lambda} = \cos\pi\mu$. The solution is
$$ \varphi(t) = \cos(\pi\mu) \, \Big( \frac{1 - t}{1 + t} \Big)^\mu , \qquad \lambda = -\tan\pi\mu . $$
3. The tangent has the period $\pi$. So with $\mu' = \mu - 1$ for $\mu > 0$ and $\mu' = \mu + 1$ for $\mu < 0$ we have $0 < |\mu'| < 1$, and $\cos(\pi\mu') \, \rho_{\mu'} = -\cos(\pi\mu) \, \rho_{\mu'}$ is a solution too, where $\rho_{\mu'} = \big( \frac{1 - t}{1 + t} \big)^{\mu'}$. The difference of the two solutions is $\cos(\pi\mu) \, (\rho + \rho_{\mu'})$. For $\mu > 0$ we have $\rho_{\mu'} = \rho \, \frac{1 + t}{1 - t}$, so $\rho + \rho_{\mu'} = \frac{2\rho}{1 - t}$. For $\mu < 0$ it is $\frac{2\rho}{1 + t}$. These functions solve $\varphi + \lambda T\varphi = 0$.
4. Near the ends the functions are powers of the distance. The first solution has the exponents $\pm\mu$ with $|\mu| < \frac12$, so it is in $L^2(-1, 1)$. The second solution and the solution of the homogeneous equation have the exponent $-|\mu'| = |\mu| - 1 < -\frac12$ at one end, so they are not in $L^2(-1, 1)$. At one end the solution of part 2 tends to 0 like $d^{|\mu|}$ for the distance $d$, and at the other end it grows like $d^{-|\mu|}$. The exponent depends on $\lambda$. So the ends are not always described by a square root: this is special to the equation of the first kind, which is the limit $|\lambda| \to \infty$.
:::

::: solution exr:siec-two-intervals
1. The two intervals have the centers $\pm\frac{a + b}{2}$ and the half length $h = \frac{b - a}{2}$. We require the equation at the zeros of $T_n$ on both intervals. For the interval with the point $x$ @prop:siec-log-chebyshev gives the integrals. For the other one we use the rule $\int_{-1}^1 \frac{g(v)}{\sqrt{1 - v^2}} \, dv \approx \frac\pi n \sum_j g(v_j)$ with the zeros $v_j$ of $T_n$. This is a linear system with $2n$ unknowns. The function `Pieces` of the package `examples/N24/singular` does this. With $n = 16$ it gives

| $a$ | $b$ | $Q$ | $e^{-\pi/Q}$ | $\frac12 \sqrt{b^2 - a^2}$ |
|---|---|---|---|---|
| 1 | 2 | 21.84072596 | 0.8660254038 | 0.8660254038 |
| 0.5 | 1 | 3.75344908 | 0.4330127019 | 0.4330127019 |
| 1 | 3 | $-9.06472028$ | 1.4142135624 | 1.4142135624 |

For one interval of the length $\ell$ we have $Q = \frac{\pi}{\log(4/\ell)}$, and $e^{-\pi/Q} = \frac\ell4$ is the capacity.

2. The squares of the capacities are $\frac34$, $\frac{3}{16}$ and 2. The guess is $c = \frac12 \sqrt{b^2 - a^2}$.
3. Let $\varphi$ be even. The two points $t$ and $-t$ together give $\log|x - t| + \log|x + t| = \log|x^2 - t^2|$. With $s = t^2$ and $\chi(s) = \frac{\varphi(\sqrt s)}{2\sqrt s}$ the equation for $f = 1$ becomes
$$ -\frac1\pi \int_{a^2}^{b^2} \log|x^2 - s| \, \chi(s) \, ds = 1 \qquad (a^2 \le x^2 \le b^2) . $$
Since $a > 0$, the substitution is smooth, and $\chi$ may again grow like an inverse square root. This is Symm's equation on one interval of the length $\ell = b^2 - a^2$. By @thm:siec-symm its solution has the integral $\frac{\pi}{\log(4/\ell)}$, and $Q$ is twice this number. So $c = e^{-\pi/Q} = \big( \frac\ell4 \big)^{1/2} = \frac12 \sqrt{b^2 - a^2}$.
4. If $\varphi(x)$ solves the equation for $f(x)$, then $\varphi(-x)$ solves it for $f(-x)$. So the even part of $\varphi$ belongs to the even part of $f$, and the odd part to the odd part.

*Even densities.* By part 3 they are the solutions of Symm's equation on an interval of the length $b^2 - a^2$. For $b^2 - a^2 \ne 4$ there is exactly one for each even $f$ in question, and for $f = 0$ it is 0. For $b^2 - a^2 = 4$ the null space has the dimension 1, and for $f = 1$ there is no solution.

*Odd densities.* The equation is
$$ \frac1\pi \int_a^b \log\frac{x + t}{|x - t|} \, \varphi(t) \, dt = f(x) \qquad (a \le x \le b) . $$
The derivative of the kernel with respect to $x$ is $\frac{1}{x + t} + \frac{1}{t - x} = \frac{2t}{t^2 - x^2}$. With $s = t^2$ and $\omega(s) = \varphi(\sqrt s)$, @eq:siec-log-derivative shows that the derivative of the left side at $x$ is $\frac1\pi \operatorname{PV} \int_{a^2}^{b^2} \frac{\omega(s)}{s - x^2} \, ds$. So for $f = 0$ @thm:siec-finite-hilbert on the interval $[a^2, b^2]$ gives $\omega(s) = C\omega_0(s)$ with $\omega_0(s) = \frac{1}{\sqrt{(s - a^2)(b^2 - s)}}$. For this density the left side of the equation is a constant. It is $C$ times a positive number, since $\frac{x + t}{|x - t|} > 1$. So $C = 0$, and there is at most one odd solution for each size. For $f(x) = x$ the derivative is 1, and $\omega(s) = \big( s - \frac{a^2 + b^2}{2} + C \big) \omega_0(s)$ gives it for each $C$. The left side is then $x$ plus a constant, and one $C$ makes the constant 0. So there is an odd solution for each size.

Together: for $b^2 - a^2 \ne 4$ both equations have exactly one solution. For $b^2 - a^2 = 4$ the equation with $f = 1$ has none. The equation with $f(x) = x$ still has solutions, and we can add each multiple of the even density in the null space. For $a = q$ and $b = q\sqrt5$ the program gives the total charge for $f = 1$:

| $q$ | 0.90 | 0.99 | 1.01 | 1.10 |
|---|---|---|---|---|
| $Q$ | 29.8176 | 312.5858 | $-315.7275$ | $-32.9618$ |

For $f(x) = x$ and $q = 1.0001$ the charges on the two intervals are $-2.1166$ and $2.1166$, so nothing special happens. At $q = 1$ itself the matrix of the linear system is singular up to rounding errors.
:::

::: solution exr:siec-hilbert-schmidt
1. By @lem:siec-commutator $[a, S]$ is an integral operator with a bounded kernel, also with respect to the arc length. The curve has finite length, so the kernel is in $L^2(\Gamma \times \Gamma)$. By @thm:cst-hilbert-schmidt-kernel the operator is a Hilbert-Schmidt operator.
2. Let $\sigma_n = 1$ for $n \ge 0$ and $\sigma_n = -1$ for $n < 0$, so $St^n = \sigma_n t^n$. The functions $e_n = \frac{t^n}{\sqrt{2\pi}}$ form an orthonormal basis of $L^2(\Gamma)$. Since $\sum_k |a_k| < \infty$, the sum for $a$ converges uniformly, and
$$ [a, S]e_n = \sum_{k \in \mathbb{Z}} a_k (\sigma_n - \sigma_{n+k}) \, e_{n+k} , \qquad \lVert [a, S]e_n \rVert^2 = \sum_{k \in \mathbb{Z}} |a_k|^2 \, |\sigma_n - \sigma_{n+k}|^2 . $$
The number $|\sigma_n - \sigma_{n+k}|^2$ is 4 if $n$ and $n + k$ are on different sides of the gap between $-1$ and 0, and 0 otherwise. For a fixed $k$ this is so for exactly $|k|$ numbers $n$. All terms are at least 0, so we can sum over $n$ first, and we get @eq:siec-hs-norm.
3. Let $a(t) = \sum_{j \ge 1} 2^{-j} t^{4^j}$. The sum converges uniformly, so $a$ is continuous, and $[a, S]$ is compact by @lem:siec-commutator. But $\sum_k |k| \, |a_k|^2 = \sum_{j \ge 1} 4^j \cdot 4^{-j} = \infty$.
:::

::: solution exr:siec-one-zero
We write $v_n \rightharpoonup 0$ if $\langle v_n, w \rangle \to 0$ for each $w \in L^2(\Gamma)$. Let $a(t_0)^2 = b(t_0)^2$. Then $a + b$ or $a - b$ is 0 at $t_0$.

1. The set $E$ where $|a + b| < \varepsilon$ is open and contains $t_0$. Let $\eta$ be the number $|E|^{-1/2}$ on $E$, where $|E|$ is the total length, and 0 elsewhere. The coefficients of $v_n = t^n\eta$ are the ones of $\eta$, moved by $n$. By @eq:plem-circle $Sv_n - v_n$ is $-2$ times the part of $v_n$ with negative powers. So
$$ \lVert Sv_n - v_n \rVert^2 = 4 \cdot 2\pi \sum_{k < -n} |\eta_k|^2 \to 0 \qquad (n \to \infty) . $$
Now $Av_n = (a + b)v_n + b(Sv_n - v_n)$. The first term has at most the norm $\varepsilon\lVert v_n \rVert = \varepsilon$, and the second one tends to 0. Also $v_n \rightharpoonup 0$, because $\langle v_n, w \rangle$ is a Fourier coefficient of the integrable function $\eta\bar w$, up to a factor, and these tend to 0.
2. Let $M$ be the null space of $A$. The operator $A$ is one to one from $M^\perp$ onto the range. The range is closed, so it is a Banach space, and the inverse is bounded by @thm:omap-bounded-inverse. This gives $\lVert Au \rVert \ge c\lVert u \rVert$ for $u \in M^\perp$ with some $c > 0$. Take $v_n$ for $\varepsilon = \frac c2$. Let $Q$ be the orthogonal projection onto $M$. Since $M$ has finite dimension, $v_n \rightharpoonup 0$ gives $Qv_n \to 0$. So $u_n = v_n - Qv_n \in M^\perp$ has $\lVert u_n \rVert \to 1$, and $Au_n = Av_n$. Hence $c \le \limsup \lVert Av_n \rVert \le \frac c2$, a contradiction. So if the range is closed, $M$ has infinite dimension.
3. Now $\eta$ is 0 where $|a - b| \ge \varepsilon$. Let $v_n = t^{-n}\eta$. Then $Sv_n + v_n$ is twice the part of $v_n$ with the powers $n \ge 0$, and it tends to 0. From $Av_n = (a - b)v_n + b(Sv_n + v_n)$ we get the same bound, and the rest does not change.
4. On the unit circle $S$ has the real factors $\pm 1$ in an orthogonal basis, so $S^* = S$. Hence $A^* = \bar a I + S\bar b = \bar a I + \bar b S - [\bar b, S]$, and the last operator is compact by @lem:siec-commutator. The function $\bar a + \bar b$ or $\bar a - \bar b$ is 0 at $t_0$. A compact operator $K$ maps $v_n \rightharpoonup 0$ to $Kv_n \to 0$ (@prop:fred-weak-to-norm). So parts 1 and 3 also hold for $A^*$: $\limsup \lVert A^*v_n \rVert \le \varepsilon$.

*The end of the proof.* Let the range $R$ of $A$ be closed. By parts 2 and 3 $\ker A$ has infinite dimension. Suppose that $R^\perp = \ker A^*$ has finite dimension. For $g \in R$ choose $u \in M^\perp$ with $Au = g$. Then $\lVert u \rVert \le \frac1c \lVert g \rVert$ and
$$ \lVert g \rVert^2 = \langle Au, g \rangle = \langle u, A^*g \rangle \le \frac1c \, \lVert g \rVert \, \lVert A^*g \rVert . $$
So $\lVert A^*g \rVert \ge c\lVert g \rVert$ for all $g \in R = (\ker A^*)^\perp$. This is the bound of part 2 for $A^*$, and the same argument with $v_n$ gives a contradiction. So $R^\perp$ has infinite dimension too. In each case $A$ is not a Fredholm operator.
:::

::: solution exr:siec-flap
1. The slope has a jump at $c$ and is constant near the rear edge. So @eq:siec-wing-lift holds, as we saw after the proof of @thm:siec-finite-hilbert. The angle $\alpha$ gives $2\pi\alpha$. The flap gives
$$ 2\delta \int_c^1 \sqrt{\frac{1 + t}{1 - t}} \, dt = 2\delta \int_0^{\theta_c} (1 + \cos\theta) \, d\theta = 2\delta(\theta_c + \sin\theta_c) . $$
2. The width is 2, so $c = 1 - 0.4 = 0.6$ and $\theta_c = 0.9273$. The ratio of the two lifts is $\frac{\theta_c + \sin\theta_c}{\pi} = 0.5498$. The flap takes 20 percent of the width, and it gives 55 percent of the lift.
3. The right side is $f(x) = 0$ for $x < c$ and $f(x) = -2$ for $x > c$, with $f(c) = -1$. The exact value is $2 \big( \frac\pi3 + \frac{\sqrt3}{2} \big) = 3.826446$. The program gives

| $n$ | lift | error |
|---|---|---|
| 8 | 3.755519 | $-7.1 \cdot 10^{-2}$ |
| 16 | 4.018152 | $1.9 \cdot 10^{-1}$ |
| 32 | 3.821210 | $-5.2 \cdot 10^{-3}$ |
| 64 | 3.875233 | $4.9 \cdot 10^{-2}$ |
| 128 | 3.826103 | $-3.4 \cdot 10^{-4}$ |
| 256 | 3.838699 | $1.2 \cdot 10^{-2}$ |

For $f(x) = e^x$ ten coefficients give an error of $10^{-9}$. Here 256 coefficients give two digits. The function $f$ has a jump at $c$, so its coefficients $b_k$ fall only like $\frac1k$. The sums in the program are also a quadrature rule for a function with a jump. For $n = 16$, 64 and 256 the point $c$ lies between two nodes, and the error falls like $\frac1n$. For $n = 8$, 32 and 128 the number $n + 1$ is a multiple of 3, and $c = \cos\frac\pi3$ is a node. There the mean value makes the error much smaller, and it falls like $\frac{1}{n^2}$. So the error depends on how the nodes lie near $c$. With $f(c) = 0$ in place of $-1$ the program gives 4.802717 for $n = 8$. A rounding error in $\cos\frac\pi3$ decides on which side of $c$ this node lies, so a program must treat it with care. It is better to compute the integrals for $b_k$ exactly, or to use the formula of part 1.
:::

::: solution exr:siec-algebra-lean
The proof of @eq:siec-product uses that $a$ and $b$ commute with $S$ and that $S^2 = 1$. So $(a + bS)(a - bS) = a^2 - b^2 = (a - bS)(a + bS)$. If $u$ is the image of $a^2 - b^2$ in $\mathcal{A}$, then $(a - bS)u^{-1}$ is an inverse from the right, and $u^{-1}(a - bS)$ is an inverse from the left. In a ring that need not be commutative we have to show both. The lemma `Algebra.commutes` says that the elements of $R$ commute with everything in $\mathcal{A}$.

```lean
import Mathlib.Algebra.Algebra.Basic
import Mathlib.Tactic.Abel

theorem isUnit_add_mul {R A : Type*} [CommRing R] [Ring A] [Algebra R A]
    (a b : R) (S : A) (hS : S * S = 1) (h : IsUnit (a ^ 2 - b ^ 2)) :
    IsUnit (algebraMap R A a + algebraMap R A b * S) := by
  have key (c : R) : (algebraMap R A a + algebraMap R A c * S) *
      (algebraMap R A a - algebraMap R A c * S) = algebraMap R A (a ^ 2 - c ^ 2) := by
    have h1 : algebraMap R A c * S * algebraMap R A a =
        algebraMap R A a * (algebraMap R A c * S) := by
      rw [← Algebra.commutes]
    have h2 : algebraMap R A c * S * (algebraMap R A c * S) = algebraMap R A c ^ 2 := by
      rw [mul_assoc, ← mul_assoc S, ← Algebra.commutes c S, mul_assoc _ S S, hS, mul_one, sq]
    rw [add_mul, mul_sub, mul_sub, h1, h2, map_sub, map_pow, map_pow, sq (algebraMap R A a)]
    abel
  have key' := key (-b)
  rw [map_neg, neg_mul, sub_neg_eq_add, ← sub_eq_add_neg, neg_sq] at key'
  obtain ⟨u, hu⟩ := h.map (algebraMap R A)
  rw [isUnit_iff_exists_and_exists]
  refine ⟨⟨(algebraMap R A a - algebraMap R A b * S) * ↑u⁻¹, ?_⟩,
    ⟨↑u⁻¹ * (algebraMap R A a - algebraMap R A b * S), ?_⟩⟩
  · rw [← mul_assoc, key, ← hu, u.mul_inv]
  · rw [mul_assoc, key', ← hu, u.inv_mul]
```
:::
