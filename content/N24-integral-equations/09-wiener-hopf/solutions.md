---
title: Solutions
---

## Check yourself

::: answer chk:whop-opening
1. The particle goes on with the probability $\frac89$, so $\lambda = \frac49$, $b = \sqrt{1 - \frac89} = \frac13$, $u(0) = 3$ and $u(\infty) = 9$.
2. The condition is $\frac1b = \frac{3}{b^2}$, so $b = 3$ and $\lambda = \frac{1 - b^2}{2} = -4$.
3. We have $\int_0^x e^y (1 + y) \, dy = xe^x$ and $\int_x^\infty e^{-y} (1 + y) \, dy = (2 + x)e^{-x}$. So the right side is $\frac12 \big( x + (2 + x) \big) = 1 + x$. The differential equation shows the same: for $\lambda = \frac12$ and without the term 1 it is $u'' = 0$ with $u'(0) = u(0)$.
:::

::: answer chk:whop-symbol
1. For $\omega \ne 0$ we have $\hat k(\omega) = c \, \frac{e^{i\omega} - 1}{i\omega} = c \, e^{i\omega/2} \, \frac{\sin(\omega/2)}{\omega/2}$, and $\hat k(0) = c$. If $\hat k(\omega) = 1$ with $\omega \ne 0$, then the imaginary part $c \, \frac{\sin^2(\omega/2)}{\omega/2}$ is 0. So $\sin \frac\omega2 = 0$, and then $\hat k(\omega) = 0 \ne 1$. The only possible zero of $\sigma$ is $\omega = 0$, for $c = 1$. The equation is solvable for each $g$ exactly for $c \ne 1$.
2. $\sigma = 1 - \frac{3i}{\omega + i}$, so $k(x) = 3e^{-x}$ for $x > 0$ and $k(x) = 0$ for $x < 0$.
3. By Young's inequality $u \mapsto k * u$ has the norm at most $\lVert k \rVert_1 < 1$ on $L^p(\mathbb{R})$. So the Neumann series gives the inverse, and $r = k + k * k + k * k * k + \cdots$. This series converges in $L^1(\mathbb{R})$.
:::

::: answer chk:whop-factorization
1. The upper half-plane has the zero $3i$ and the pole $i$, so $\kappa = 0$. The factors are $\sigma_- = \frac{\omega - 3i}{\omega - i}$ and $\sigma_+ = \frac{\omega + 2i}{\omega + i}$.
2. The upper half-plane has the pole $i$ and no zero, so $\kappa = -1$. We have $\sigma = \frac{\omega + i}{\omega - i} \cdot \frac{\omega + 2i}{\omega + i}$. So $\sigma_- = 1$ and $\sigma_+ = \frac{\omega + 2i}{\omega + i}$.
3. Now $\sigma \in \mathcal{W}_+$, so $\sigma_- = \frac{\sigma}{\sigma_+} \in \mathcal{W}_+$. But also $\sigma_- \in \mathcal{W}_-$. Only the constants are in both, and the limit at $\infty$ is 1.
:::

::: answer chk:whop-krein
1. The zero $2i$ is in the upper half-plane and the pole $-i$ in the lower one, so $\kappa = 1$. From $\sigma = \frac{\omega - i}{\omega + i} \cdot \frac{\omega - 2i}{\omega - i}$ we get $\sigma_+ = 1$ and $\sigma_- = \frac{\omega - 2i}{\omega - i}$. So $\tau(\omega) = \frac{1}{\sigma_-(-\omega)} = \frac{\omega + i}{\omega + 2i}$, and $w_0 = W_\tau e^{-x}$ has the transform $\tau \cdot \frac{i}{\omega + i} = \frac{i}{\omega + 2i}$. Hence $w_0 = e^{-2x}$, and the condition is $\int_0^\infty g(x) \, e^{-2x} \, dx = 0$.
2. Here $\kappa = -2$ and $\sigma_+ = 1$. The null space is $N_2$ with the basis $e^{-x}$, $xe^{-x}$. So there are infinitely many solutions, in a space of dimension 2.
3. In both spaces the solution is $W_{1/\sigma_+} W_{1/\sigma_-} g$, and these integral formulas do not depend on $p$.
:::

::: answer chk:whop-rational
1. $b = \sqrt{1 + 8} = 3$. So $r(x, y) = -\frac43 e^{-3|x-y|} - \frac23 e^{-3(x+y)}$, and $u(x) = \frac19 + \frac29 e^{-3x}$ for $g = 1$.
2. Here $P = \omega + i$ and $Q = \omega - i$. With $\omega$ replaced by $i \frac{d}{dx}$ the equation is $u' + u = g' - g$. The number of poles in the lower half-plane is 0, so there is no boundary condition. The constant in $u = \dots + ce^{-x}$ is free, as in @ex:whop-mobius.
3. Write the exponential functions as $1 - b|x - y| + O(b^2)$ and $1 - b(x + y) + O(b^2)$. Then $r(x, y) = \frac{1}{2b} \big( 2b + b(x + y) - b|x - y| + O(b^2) \big)$. The limit is $1 + \min(x, y)$. This kernel is not bounded, so it does not give a bounded operator.
:::

::: answer chk:whop-technique
1. The problem is linear, so $u$ is twice the solution of @thm:whop-mixed-problem: $u = 2e^{-x} \operatorname{erfc} \sqrt{r - x}$. The total flux is $2\sqrt{\frac2\pi} \int_0^\infty x^{-1/2} e^{-x} \, dx = 2\sqrt{\frac2\pi} \cdot \sqrt\pi = 2\sqrt2$.
2. The left side of @eq:whop-technique-split is then at most $C(1 + |\omega|)^{1/2}$, so $E$ is still constant. But we do not know that the left side tends to 0. So the constant can be different from 0, and we get the functions $u + cv$ of @pit:whop-energy.
3. The boundary function $f$ has the transform $A = \frac Hm$ with $H$ from @eq:whop-flux-transform. By @eq:whop-energy the energy is $\frac{1}{2\pi} \int m|A|^2 \, d\omega = \frac{1}{2\pi} \int H \bar A \, d\omega$. Here $A$ is integrable, since $|A| \le C(1 + |\omega|)^{-3/2}$. We insert $H(\omega) = \int_0^\infty q(x) e^{i\omega x} \, dx$ and change the order of the integrals. The result is $\int_0^\infty q(x) \, \overline{f(x)} \, dx = \int_0^\infty q(x) \, e^{-x} \, dx$. The value is $\sqrt{\frac2\pi} \int_0^\infty x^{-1/2} e^{-2x} \, dx = \sqrt{\frac2\pi} \cdot \sqrt{\frac\pi2} = 1$.
:::

::: answer chk:whop-milne
1. For $J = 1$ the right side is $\int_{-\infty}^x k(s) \, ds$, which is less than 1. The missing part is the light that leaves the star through the edge. At $x = 0$ the right side is $\frac12$.
2. *Step 1.* The function $\hat u$ exists for $\operatorname{Im} \omega > \varepsilon$, and @eq:whop-milne-strip holds for $\varepsilon < \operatorname{Im} \omega < \delta$. The bound for $h$ on $(-\infty, 0)$ has the integral $\int_0^\infty E_1(y) \, e^{\varepsilon y} \, dy$, which is finite because $\varepsilon < 1$. *Step 3.* The left side is holomorphic for $\operatorname{Im} \omega > \varepsilon$, and the right side for $\operatorname{Im} \omega < \delta$. We use the bound of the left side for $\operatorname{Im} \omega \ge \frac{\varepsilon + \delta}{2}$, where $|\hat u| \le \frac{2c}{\delta - \varepsilon}$. The bound of the right side for $\operatorname{Im} \omega \le \delta$ does not change. The rest is the same, so $u$ is a multiple of $J$.
3. The symbol is $\frac{\omega^2}{\omega^2 + 1}$, so $\sigma_1 = 1$, $\tau_+ = 1$ and $\gamma = 0$. The solutions are the multiples of $1 + x$. For $J = x + q + o(1)$ we take $J = 1 + x$, so $q = 1$.
:::

::: answer chk:whop-finite-section
1. The difference is $2 - 4 + \frac{6(1 + e^{-T/2})}{3 + e^{-T/2}} = \frac{4e^{-T/2}}{3 + e^{-T/2}} \approx \frac43 e^{-T/2}$. The rate $\frac12$ is the distance of the zeros $\pm\frac i2$ of $\sigma$ from the real line.
2. The equation $W_\sigma u = g$ is a Volterra equation. For $x < T$ it contains only the values of $u$ on $(0, T)$, so $u_T = u$ on $(0, T)$. This is true for each $\kappa \ge 0$ if there is a solution $u$ in $L^p(0, \infty)$. For $\kappa > 0$ the solution of the Volterra equation can grow, as in @ex:whop-mobius. The functions $u_T$ are still parts of it, but they are not bounded in $L^p$.
3. By @eq:whop-triangular $P_T W_{\sigma_+} = P_T W_{\sigma_+} P_T$. So $P_T W_{\sigma_+} W_{\sigma_-} P_T = P_T W_{\sigma_+} P_T \cdot P_T W_{\sigma_-} P_T$, since $P_T P_T = P_T$. In the other order the difference is $P_T W_{\sigma_-} (I - P_T) W_{\sigma_+} P_T$. For $\lambda = \frac38$ both factors have the kernel $-\frac12 e^{-|x - y|}$, each on its side. So the difference has the kernel $\frac14 \int_T^\infty e^{x - z} \, e^{y - z} \, dz = \frac18 e^{x + y - 2T}$ on $(0, T)$, and this is not 0.
:::

## Exercises

::: solution exr:whop-one-sided
1. By @eq:whop-two-transforms $\sigma(\omega) = 1 - \frac{i}{\omega + i} = \frac{\omega}{\omega + i}$. It has the zero $\omega = 0$.
2. In general $\sigma(\omega) = \frac{\omega - i(c - 1)}{\omega + i}$, with the zero $i(c - 1)$. This number has the imaginary part $\operatorname{Re} c - 1$. So there is no real zero exactly for $\operatorname{Re} c \ne 1$. For $\operatorname{Re} c > 1$ the zero is in the upper half-plane, and $\kappa = 1$. For $\operatorname{Re} c < 1$ the zero and the pole are both in the lower half-plane, and $\kappa = 0$.
:::

::: solution exr:whop-check-solution
1. The first integral is $e^{-x} \int_0^x (4e^y - 2e^{y/2}) \, dy = e^{-x} \big( 4e^x - 4e^{x/2} \big) = 4 - 4e^{-x/2}$. At the lower limit the two terms cancel. The second integral is $e^x \int_x^\infty (4e^{-y} - 2e^{-3y/2}) \, dy = e^x \big( 4e^{-x} - \frac43 e^{-3x/2} \big) = 4 - \frac43 e^{-x/2}$.
2. The sum is $8 - \frac{16}{3} e^{-x/2}$. So the right side of @eq:whop-opening is $1 + \frac38 \big( 8 - \frac{16}{3} e^{-x/2} \big) = 4 - 2e^{-x/2}$.
:::

::: solution exr:whop-winding
1. $t(\omega) = \frac{(\omega - i)^2}{\omega^2 + 1} = \frac{\omega^2 - 1}{\omega^2 + 1} - \frac{2\omega}{\omega^2 + 1} i$. The values at $-\infty, -1, 0, 1, \infty$ are $1, i, -1, -i, 1$. All values are on the unit circle. The imaginary part is positive for $\omega < 0$ and negative for $\omega > 0$, and the real part first decreases from 1 to $-1$ and then increases to 1. So the point goes once around the circle in the positive direction, and $\kappa = 1$.
2. We count zeros minus poles in the upper half-plane. The first function has the zero $2i$ there and no pole, so $\kappa = 1$. The second one has two zeros and no pole, so $\kappa = 2$. The third one has the zero $3i$ and the poles $i$ and $2i$, so $\kappa = 1 - 2 = -1$.
:::

::: solution exr:whop-read-factors
1. The zeros are $\pm 2i$ and the poles are $\pm i$. So $\sigma_+ = \frac{\omega + 2i}{\omega + i}$ and $\sigma_- = \frac{\omega - 2i}{\omega - i}$. From $\frac{1}{\sigma_+} = 1 - \frac{i}{\omega + 2i}$ we get $\gamma_+(x) = -e^{-2x}$, and $\gamma_- = \gamma_+$ because $\sigma$ is even.
2. $1 - \sigma = -\frac{3}{\omega^2 + 1}$, so $k(x) = -\frac32 e^{-|x|}$. This is $\lambda = -\frac32$ and $b = 2$.
3. By @prop:whop-exponential $u(x) = \frac14 + \frac14 e^{-2x}$. So $u(0) = \frac12$ and $u(\infty) = \frac14$. @prop:whop-constant gives $u(0) = \frac{1}{\sigma_-(0)} = \frac12$ and $u(\infty) = \frac{1}{\sigma(0)} = \frac14$. Here the value at the edge is larger than the limit, because $k < 0$.
:::

::: solution exr:whop-exponential-source
1. We have $W_{1/\sigma_-} g(x) = e^{-ax} + \int_x^\infty \gamma_-(y - x) \, e^{-ay} \, dy = e^{-ax} \Big( 1 + \int_0^\infty \gamma_-(s) \, e^{-as} \, ds \Big)$. By @eq:whop-gamma the bracket is the value of $\frac{1}{\sigma_-}$ at $\omega = -ia$. By @thm:whop-krein $u = W_{1/\sigma_+} W_{1/\sigma_-} g$. For functions on $(0, \infty)$ the operator $W_{1/\sigma_+}$ multiplies the transform by $\frac{1}{\sigma_+}$, and $\hat g(\omega) = \frac{i}{\omega + ia}$. This is the formula for $\hat u$.
2. Here $\sigma_-(-i) = \frac{-i - i/2}{-2i} = \frac34$ and $\sigma_+ = \frac{\omega + i/2}{\omega + i}$. So $\hat u(\omega) = \frac43 \cdot \frac{i}{\omega + i/2}$ and $u(x) = \frac43 e^{-x/2}$. Check: $-u'' + \frac14 u = 0 = g - g''$. At the edge $u'(0) - g'(0) = -\frac23 + 1 = \frac13$ and $u(0) - g(0) = \frac43 - 1 = \frac13$.
3. Now $\sigma_-(-\frac i2) = \frac{-i}{-3i/2} = \frac23$, and
$$ \hat u(\omega) = \frac32 \cdot \frac{i(\omega + i)}{(\omega + i/2)^2} = \frac32 \Big( \frac{i}{\omega + i/2} - \frac{1/2}{(\omega + i/2)^2} \Big) . $$
The function $x e^{-ax}$ has the transform $-\frac{d}{da} \frac{i}{\omega + ia} = -\frac{1}{(\omega + ia)^2}$. So $u(x) = \big( \frac32 + \frac34 x \big) e^{-x/2}$. The source has the same exponent as the null function of the differential equation, and this gives the factor $x$.
:::

::: solution exr:whop-product
1. For $x > 0$
$$ W_\sigma W_\tau u(x) = \alpha\beta \, u(x) + \int_0^\infty \big( \beta f(x - y) + \alpha g(x - y) \big) u(y) \, dy + \int_0^\infty f(x - z) \int_0^\infty g(z - y) \, u(y) \, dy \, dz . $$
In the last term we change the order (Fubini). The factor of $u(y)$ is $\int_0^\infty f(x - z) \, g(z - y) \, dz$. If $f = 0$ on $(0, \infty)$, then $f(x - z) = 0$ for $z < x$. Since $x > 0$, the integral over $z > 0$ is the integral over all $z \in \mathbb{R}$, and this is $(f * g)(x - y)$. The symbol $\sigma\tau$ is $\alpha\beta$ plus the transform of $\beta f + \alpha g + f * g$. So the right side is $W_{\sigma\tau} u(x)$.
2. Let $v = S'u$, so $v(z) = u(z) - 2\int_z^\infty e^{z - y} u(y) \, dy$. Then
$$ \begin{aligned} S S' u(x) &= u(x) - 2\int_x^\infty e^{x-y} u(y) \, dy - 2\int_0^x e^{-(x-y)} u(y) \, dy \\ & \qquad + 4 \int_0^\infty u(y) \, e^{-x-y} \int_0^{\min(x, y)} e^{2z} \, dz \, dy . \end{aligned} $$
The inner integral is $\frac12 \big( e^{2\min(x, y)} - 1 \big)$, and $e^{-x - y + 2\min(x, y)} = e^{-|x - y|}$. So the terms with $e^{-|x-y|}$ cancel, and
$$ S S' u(x) = u(x) - 2e^{-x} \int_0^\infty e^{-y} \, u(y) \, dy . $$
Let $Pu = 2e^{-x} \int_0^\infty e^{-y} u(y) \, dy$. Then $P e^{-x} = 2e^{-x} \cdot \frac12 = e^{-x}$, so $P^2 = P$, and the range of $P$ is the set of the multiples of $e^{-x}$. So $S'S = I$, but $SS' = I - P$. The product rule fails for $W_t W_{1/t}$, because $t$ is not in $\mathcal{W}_-$ and $\frac1t$ is not in $\mathcal{W}_+$.
:::

::: solution exr:whop-one-sided-kernel
1. For $y > x$ we have $k(x - y) = 0$, so the equation is $u(x) - \int_0^x k(x - y) \, u(y) \, dy = g(x)$. By @prop:volt-convolution-resolvent it has exactly one solution that is integrable on each bounded interval. So $W_\sigma$ is injective on $L^p(0, \infty)$. For $\kappa < 0$ it is not injective by @thm:whop-krein. Hence $\kappa \ge 0$.
2. Here $\sigma \in \mathcal{W}_+$. If $\kappa = 0$, then $\sigma = \sigma_+$ by part 3 of the check questions of @sec:whop-factorization. So $\sigma$ has no zero for $\operatorname{Im} \omega \ge 0$. Conversely, let $\sigma$ have no zero there. As a function of $t$ it is continuous without zeros on the closed disc, and $\kappa = 0$ as in Step 5 of the proof of @thm:whop-factorization. With $z = -i\omega$ this is the condition of @thm:volt-paley-wiener, $1 - \hat a(z) \ne 0$ for $\operatorname{Re} z \ge 0$ with $a = k$. That theorem has a stronger claim at one point: it does not assume in advance that $\sigma$ has no real zero.
3. Exactly if $g$ satisfies the $\kappa$ conditions @eq:whop-conditions. If they hold, Krein's theorem gives a solution in $L^p(0, \infty)$, and by uniqueness it is the solution of the Volterra equation. If they do not hold, there is no solution in $L^p(0, \infty)$.
:::

::: solution exr:whop-null-functions
1. $\sigma = 1 + \frac{2i}{\omega - i}$, so $W_\sigma u(x) = u(x) - 2\int_x^\infty e^{x-y} u(y) \, dy$, which is $S'$. Let $W_\sigma u = 0$, that is, $u(x) = 2e^x \int_x^\infty e^{-y} u(y) \, dy$. The right side is continuous, so $u$ is continuous, and then the right side has a derivative. We get $u' = u - 2u = -u$, so $u = ce^{-x}$. Check: $2e^x \int_x^\infty e^{-2y} \, dy = e^{-x}$. The null space has the dimension 1 for each $p$.
2. One solution is $S e^{-2x}$ by @lem:whop-shifts:
$$ S e^{-2x} = e^{-2x} - 2e^{-x} \int_0^x e^{-y} \, dy = 3e^{-2x} - 2e^{-x} . $$
All solutions are $u = 3e^{-2x} + ce^{-x}$ with a constant $c$. Check: $S'(3e^{-2x}) = 3e^{-2x} - 6e^x \cdot \frac13 e^{-3x} = e^{-2x}$.
3. We have $\kappa = -1$ and $\sigma = t^{-1} \sigma_+$ with $\sigma_+ = \frac{\omega + 2i}{\omega + i}$. The null space is $W_{1/\sigma_+} N_1$. The function $W_{1/\sigma_+} e^{-x}$ has the transform $\frac{\omega + i}{\omega + 2i} \cdot \frac{i}{\omega + i} = \frac{i}{\omega + 2i}$. So the null space is the set of the multiples of $e^{-2x}$. The exponent comes from the zero $-2i$ of the symbol.
:::

::: solution exr:whop-line-zero
1. If $u \in L^2$ and $C_\sigma u = 0$, then $\sigma \hat u = 0$ almost everywhere. Since $\sigma \ne 0$ except at one point, $\hat u = 0$ and $u = 0$. In $L^\infty$ the constant 1 satisfies $1 - \int \frac12 e^{-|x-y|} \, dy = 0$.
2. Now $\hat g$ is continuous, and $\hat u(\omega) = \frac{\omega^2 + 1}{\omega^2} \hat g(\omega)$ almost everywhere. If $\hat g(0) \ne 0$, then $|\hat u(\omega)| \ge \frac{c}{\omega^2}$ near 0 with some $c > 0$. This function is not in $L^2$. So $\int g \, dx = \hat g(0) = 0$.
3. Let $w(x) = -\frac12 \int |x - y| \, g(y) \, dy$. Then $w'' = -g$. Let $g = 0$ outside $[-R, R]$, and $m = \int y \, g(y) \, dy$. For $x > R$ we get $w(x) = -\frac12 \int (x - y) \, g(y) \, dy = \frac m2$, and for $x < -R$ we get $w(x) = -\frac m2$. So $w$ is bounded, and $u = g + w$ too.

   Next we show $k * u = w$. The function $v = k * u$ is bounded and satisfies $v - v'' = u$, because $k(x) = \frac12 e^{-|x|}$ (as in @sec:whop-opening). Also $w - w'' = w + g = u$. So $z = v - w$ satisfies $z'' = z$. A bounded solution of this equation on $\mathbb{R}$ is 0. Hence $u - k * u = g + w - w = g$.

   The solution is in $L^2(\mathbb{R})$ if and only if $m = 0$. For $m = 0$ it has compact support. For $m \ne 0$ it has the limits $\pm\frac m2$. Then there is no solution in $L^2(\mathbb{R})$ at all: $\hat g(\omega) = im\omega + O(\omega^2)$ near 0, so $\frac{\omega^2 + 1}{\omega^2} \hat g$ is not in $L^2$.
:::

::: solution exr:whop-oscillation
1. For $\lambda = 1$ the formula @eq:whop-opening-wave has $\beta = 1$. Direct check: $\int_0^x e^y (\sin y + \cos y) \, dy = e^x \sin x$ and $\int_x^\infty e^{-y} (\sin y + \cos y) \, dy = e^{-x} \cos x$. So the integral over $(0, \infty)$ is $\sin x + \cos x$.
2. By @eq:whop-opening-ode the bounded solutions are the bounded functions with $u'' = -u - 1$ and $u'(0) = u(0) - 1$. So $u = -1 + A\cos x + B\sin x$ with $B = A - 2$. These are $u(x) = -1 - 2\sin x + A(\sin x + \cos x)$ with any constant $A$.
3. Let $u \in L^p(0, \infty)$ with $p < \infty$ be a solution. The kernel $e^{-|x|}$ is in $L^{p'}$ for the conjugate exponent $p'$. By Hölder's inequality $u = \int_0^\infty e^{-|x-y|} u(y) \, dy$ is bounded, and it is continuous. So it is a multiple of $\sin x + \cos x$ by @sec:whop-opening. This function is periodic, so only the multiple 0 is in $L^p(0, \infty)$.
4. We have $c \sin(\beta x + \beta x_0) = c\cos(\beta x_0) \sin \beta x + c\sin(\beta x_0) \cos \beta x$. So $c \cos \beta x_0 = 1$ and $c \sin \beta x_0 = \beta$. This gives $x_0 = \frac{\arctan \beta}{\beta}$ and $c = \sqrt{1 + \beta^2}$. For $\lambda \to \frac12$ we have $\beta \to 0$ and $x_0 \to 1$. This fits the solution $1 + x$ for $\lambda = \frac12$, which is 0 at $-1$. For Milne's equation the corresponding number is $q$.
:::

::: solution exr:whop-milne-loss
1. By Tonelli's theorem $\int E_1(|x|) \, dx = \int_1^\infty \frac2s \, \frac{ds}{s} = 2$, so $k$ is integrable with $\int k \, dx = c$. This allows Fubini's theorem: $\hat k(\omega) = \frac c2 \int_1^\infty \frac{2s}{s^2 + \omega^2} \, \frac{ds}{s} = c \int_1^\infty \frac{ds}{s^2 + \omega^2}$. For $\omega > 0$ this is $\frac c\omega \big( \frac\pi2 - \arctan \frac1\omega \big) = c \, \frac{\arctan \omega}{\omega}$.
2. $|\hat k(\omega)| \le c < 1$, so $\sigma$ is positive and $\kappa = 0$. By @prop:whop-constant $u(0) = \frac{1}{\sqrt{1 - c}}$ and $u(\infty) = \frac{1}{1 - c}$. For $c = 0.9$ these are 3.1623 and 10.
3. For $|\operatorname{Im} \omega| < 1$ the formula for $\hat k$ as an integral holds too. At $\omega = -i\eta$ it is
$$ \hat k(-i\eta) = c \int_1^\infty \frac{ds}{s^2 - \eta^2} = \frac{c}{2\eta} \log \frac{1 + \eta}{1 - \eta} = c \Big( 1 + \frac{\eta^2}{3} + \frac{\eta^4}{5} + \cdots \Big) . $$
This increases from $c$ to $\infty$ for $0 < \eta < 1$, so it is 1 at exactly one point. For $c = 0.9$ a bisection gives $\eta = 0.5254$. The point $-i\eta$ is a zero of $\sigma_+$. As in @sec:whop-rational we expect that the edge is felt over the length $\frac1\eta = 1.9032$.
:::

::: solution exr:whop-milne-edge
1. By @eq:whop-milne-solution $J$ is the integral of an integrable function on each bounded interval, with
$$ J'(x) = \frac{1}{\sqrt3} \Big( 1 + \int_0^x \gamma \, dt + \gamma(x) \Big) = 1 + \varepsilon(x) , \qquad \varepsilon(x) = \frac{1}{\sqrt3} \Big( \gamma(x) - \int_x^\infty \gamma \, dt \Big) , $$
because $1 + \int_0^\infty \gamma \, dt = \sqrt3$. Now write $J(y) = J(0) + \int_0^y J'(z) \, dz$ in Milne's equation. With Fubini's theorem
$$ J(x) = J(0) \int_{-\infty}^x k(s) \, ds + \int_0^\infty J'(z) \int_{-\infty}^{x - z} k(s) \, ds \, dz . $$
The right side is a constant plus the integral of $J(0) \, k(s) + \int_0^\infty J'(z) \, k(s - z) \, dz$ over $s$ from 0 to $x$. So this function is $J'(x)$ for almost all $x$.
2. We multiply by $J(x)$ and integrate over $(0, X)$. Since $k$ is even, the last term is $\int_0^\infty J'(y) \int_0^X k(y - x) \, J(x) \, dx \, dy$. For $y < X$ the inner integral is $J(y) - \int_X^\infty k(x - y) \, J(x) \, dx$ by Milne's equation. So
$$ \begin{aligned} \int_0^X J' J \, dx &= J(0) \int_0^X k J \, dx + \int_0^X J' J \, dy \\ & \qquad - \int_0^X J'(y) \int_X^\infty k(x - y) J(x) \, dx \, dy + \int_X^\infty J'(y) \int_0^X k(x - y) J(x) \, dx \, dy . \end{aligned} $$
In the last term we exchange the names of $x$ and $y$. The last two terms together are $-D(X)$, and the claim follows.
3. With $J = x + q$ and $J' = 1$ the bracket in $D(X)$ is $x - y$. Put $s = x - y$. For $s < X$ the points $y$ with $y < X < y + s$ fill an interval of length $s$. So $D(X) \to \int_0^\infty s \cdot s \, k(s) \, ds = \frac12 \int_1^\infty \int_0^\infty s^2 e^{-sv} \, ds \, \frac{dv}{v} = \int_1^\infty \frac{dv}{v^4} = \frac13$. On the other side $J(0) \int_0^X kJ \, dx$ tends to $J(0) \int_0^\infty k(y) \, J(y) \, dy = J(0)^2$, by Milne's equation at $x = 0$. Hence $J(0) = \frac{1}{\sqrt3}$.
4. Write $J(x) = x + q + \varrho(x)$, where $\varrho$ is bounded and tends to 0 at $\infty$, and $J' = 1 + \varepsilon$. The bracket in $D(X)$ is
$$ (x - y) + (\varrho(x) - \varrho(y)) + \varepsilon(y) \, J(x) - \varepsilon(x) \, J(y) . $$
The first term gives the limit $\frac13$. For the second one we split at $y = \frac X2$. For $y > \frac X2$ it gives at most $2 \sup_{x > X/2} |\varrho| \cdot \int_0^\infty s \, k(s) \, ds$. For $y < \frac X2$ we have $s > \frac X2$, and the part is at most $C \int_{X/2}^\infty s \, k(s) \, ds$. Both tend to 0.

   For the last two terms we use $|J(x)| \le c(1 + x)$ and $1 + x \le (1 + y)(1 + |x - y|)$. Let $e(y) = (1 + y) \, |\varepsilon(y)|$ and $K(s) = \int_s^\infty (1 + v) \, k(v) \, dv$. Then the two terms together are at most $c \int_0^\infty K(|X - y|) \, e(y) \, dy$, and $K$ is integrable on $(0, \infty)$. We have $e \le e_1 + e_2$ with $e_1(y) = (1 + y) \, |\gamma(y)|$ and $e_2(y) = \int_y^\infty (1 + t) \, |\gamma(t)| \, dt$. By @lem:whop-milne-symbol $e_1$ is integrable, and $e_2$ is bounded and tends to 0. So the part with $e_2$ tends to 0. The part with $e_1$ is the convolution of two integrable functions, so it is an integrable function of $X$. Its mean over $(Y, Y + 1)$ tends to 0 as $Y \to \infty$.

   So the mean of $D(X)$ over $(Y, Y + 1)$ tends to $\frac13$. By part 2 $D(X)$ has the limit $J(0)^2$, and the means have the same limit.
:::

::: solution exr:whop-small-kernel
1. $|1 - \sigma(\omega)| = |\hat k(\omega)| \le \lVert k \rVert_1 < 1$. So the curve is in the disc with the center 1 and the radius $\lVert k \rVert_1$, and this disc does not contain 0. The principal logarithm is continuous on the disc. So $\log \sigma$ is continuous with the same value at both ends, and $\kappa = 0$.
2. The symbol has no zero, as in part 1. On $L^2(0, \infty)$ we have $W_\sigma = I - K$ with $\lVert K \rVert \le \lVert k \rVert_1 < 1$. The Neumann series gives an inverse. So the null space is $\{0\}$ and the range is the whole space. By @thm:whop-krein the first excludes $\kappa < 0$ and the second excludes $\kappa > 0$.
3. The series $\log \sigma = -\sum_{n \ge 1} \frac1n \hat k^n$ converges in $\mathcal{W}$. So $\log \sigma$ is the transform of $-\sum_{n \ge 1} \frac1n k^{*n}$, where $k^{*n}$ is the convolution of $n$ factors $k$. As in the proof of @thm:whop-factorization
$$ \log \sigma_+(\omega) = -\sum_{n=1}^\infty \frac1n \int_0^\infty k^{*n}(x) \, e^{i\omega x} \, dx . $$
4. Take $\sigma(\omega) = \frac{\omega - i\varepsilon}{\omega + i} = 1 - \frac{i(1 + \varepsilon)}{\omega + i}$. The kernel is $(1 + \varepsilon)e^{-x}$ on $(0, \infty)$ and 0 on $(-\infty, 0)$, with the norm $1 + \varepsilon$. The zero $i\varepsilon$ is in the upper half-plane and the pole is not, so $\kappa = 1$.
5. $\sigma(0) = 0$. If $\sigma(\omega) = 0$, the real part gives $\int k(x) \, (1 - \cos \omega x) \, dx = 0$. The integrand is $\ge 0$, so it is 0 almost everywhere. For $\omega \ne 0$ the factor $1 - \cos \omega x$ is 0 only at the points of a sequence. Then $k = 0$ almost everywhere, but $\int k \, dx = 1$.
:::

::: solution exr:whop-even-index
1. For a real even kernel $\sigma(\omega) = 1 - \int k(x) \cos \omega x \, dx$ is real. It is continuous and has the limit 1 at $\pm\infty$. If it were negative somewhere, it would have a zero. So $\sigma > 0$. The curve stays on the positive real axis, and $\kappa = 0$.
2. Now $\sigma(-\omega) = \sigma(\omega)$. Since $t(-\omega) = \frac{1}{t(\omega)}$, the function $G(t) = \sigma(\omega)$ satisfies $G(\frac1t) = G(t)$. When $t$ goes around the circle once, $\frac1t$ goes around it in the other direction. So $G(\frac1t)$ has the index $-\kappa$. Hence $\kappa = -\kappa$ and $\kappa = 0$.
3. For $k(x) = 2e^{-x}$ on $(0, \infty)$ and $k = 0$ on $(-\infty, 0)$ the symbol is $\frac{\omega - i}{\omega + i}$, with $\kappa = 1$.
4. For real $k$ we have $\sigma(-\omega) = \overline{\sigma(\omega)}$, so the curve is symmetric. Let $\psi(\omega)$ be a continuous argument of $\sigma(\omega)$ on $[0, \infty]$ with $\psi(\infty) = 0$. Then $-\psi(-\omega)$ is a continuous argument on $[-\infty, 0]$. On $[-\infty, 0]$ the argument changes from 0 to $-\psi(0)$, and on $[0, \infty]$ it changes from $\psi(0)$ to 0. The total change is $-2\psi(0) = 2\pi\kappa$, so $\kappa = -\frac{\psi(0)}{\pi}$. If $\sigma(0) > 0$, then $\psi(0)$ is an even multiple of $\pi$. If $\sigma(0) < 0$, it is an odd multiple.
:::

::: solution exr:whop-square-root
1. The function $\zeta \mapsto \zeta^2$ is holomorphic and maps the quadrant onto the half-plane $y > 0$. So $U$ is harmonic. The half-line $x > 0$, $y = 0$ comes from $\eta = 0$ with $x = \xi^2$, and there $U = \frac{1}{1 + \xi^2}$. The half-line $x < 0$ comes from $\xi = 0$ with $x = -\eta^2$. Since $x = \xi^2 - \eta^2$ and $y = 2\xi\eta$, we have $\partial_\xi U = 2\eta \, \partial_y u$ for $\xi = 0$. So $\partial_\xi U = 0$ there.
2. We extend $U$ to $\xi < 0$ as an even function of $\xi$. Then we look for a harmonic function in $\eta > 0$ with the boundary value $\frac{1}{1 + \xi^2}$. The function
$$ U = \operatorname{Re} \frac{i}{\zeta + i} = \frac{\eta + 1}{\xi^2 + (\eta + 1)^2} $$
has these properties, and it is even in $\xi$, so $\partial_\xi U = 0$ for $\xi = 0$. Hence $u(x, y) = \operatorname{Re} \frac{i}{\sqrt z + i}$ with $z = x + iy$ and the principal root.
3. For $x < 0$ we put $\xi = 0$ and $\eta = \sqrt{|x|}$, so $u(x, 0) = \frac{1}{1 + \sqrt{|x|}}$. For $\eta = 0$ we have $\partial_\eta U = \frac{\xi^2 - 1}{(\xi^2 + 1)^2}$ and $\partial_\eta U = 2\xi \, \partial_y u$. So the flux is
$$ -\partial_y u(x, 0) = \frac{1 - x}{2\sqrt x \, (1 + x)^2} , \qquad x > 0 . $$
It is infinite like $\frac12 x^{-1/2}$ at 0. For $x > 1$ it is negative. With $x = \xi^2$ the total flux is $\int_0^\infty \frac{1 - \xi^2}{(1 + \xi^2)^2} \, d\xi = \big[ \frac{\xi}{1 + \xi^2} \big]_0^\infty = 0$. The heat that comes in near 0 goes out again far away.
4. Let $D$ be the difference of two such solutions, as a function of $\zeta$ in the quadrant. It is bounded and harmonic, continuous up to the edges, 0 for $\eta = 0$, and $\partial_\xi D = 0$ for $\xi = 0$. The function $f = \partial_\xi D - i \, \partial_\eta D$ is holomorphic, and its real part is 0 for $\xi = 0$. By the reflection principle (@thm:harm-schwarz-reflection, after a rotation) $f$ extends across this edge with $f(-\bar\zeta) = -\overline{f(\zeta)}$. These are the derivatives of the even extension of $D$. So the even extension is harmonic in $\eta > 0$. It is continuous for $\eta \ge 0$ and 0 for $\eta = 0$. By the same theorem its odd extension to $\eta < 0$ is harmonic on $\mathbb{C}$. It is bounded, so it is constant (@cor:harm-liouville), and the constant is 0.

   A solution that is not bounded is $u + \operatorname{Im} \sqrt z$. In the quadrant the second term is $\eta$, which is 0 for $\eta = 0$ and has $\partial_\xi \eta = 0$.
:::

::: solution exr:whop-milne-source
1. The function $u$ is bounded, because $\gamma$ is integrable. The function 1 on $(0, \infty)$ has the transform $\frac i\omega$ for $\operatorname{Im} \omega > 0$. So $\hat u(\omega) = \frac{iA}{\omega \, \tau_+(\omega)}$. Extend $u$ by 0, and let $h = k * u - u$. By @eq:whop-milne-strip, which holds for each $u$ with $|u| \le c(1 + x)$, and with $\sigma_1 = \tau_- \tau_+$
$$ \hat h(\omega) = -iA \, \frac{\omega \, \tau_-(\omega)}{\omega^2 + 1} = -\frac A2 \, \tau_-(\omega) \cdot \frac{i}{\omega + i} - \frac{iA}{2} \cdot \frac{\tau_-(\omega)}{\omega - i} , \qquad 0 < \operatorname{Im} \omega < \delta . $$
In the strip $|\hat h| \le \frac{C}{1 + |\omega|}$. As in Step 4 of the proof of @thm:whop-milne, $h$ is the function whose transform on $\mathbb{R}$ is the right side. The last term is the transform of a function that is 0 on $(0, \infty)$. The first term is the transform of $-\frac A2$ times the function $C_{\tau_-} g$, where $g(x) = e^{-x}$ for $x > 0$ and $g(x) = 0$ for $x < 0$. For $x > 0$ this is $-\frac A2 \, W_{\tau_-} e^{-x}$. As in @exr:whop-exponential-source $W_{\tau_-} e^{-x} = \tau_-(-i) \, e^{-x}$, and $\tau_-(-i) = \tau_+(i) = \frac2A$. So $h(x) = -e^{-x}$ for $x > 0$, that is, $u = e^{-x} + k * u$ there.
2. The difference of two solutions is a solution of Milne's equation in the same class, so it is a multiple of $J$ by @thm:whop-milne. All solutions are $A \big( 1 + \int_0^x \gamma \, dt \big) + cJ(x)$ with a constant $c$. Only the one with $c = 0$ is bounded.
3. $u(0) = A = \frac{2}{\tau_+(i)} = H(1)$, and $u(\infty) = A \big( 1 + \int_0^\infty \gamma \, dt \big) = \sqrt3 \, H(1)$. The function `H` gives $u(0) = 2.9078$ and $u(\infty) = 5.0365$. A check with the function `Bounded` for the right side $e^{-x}$, $L = 20$ and $n = 400$ gives 2.90765 and 5.03593.
:::

::: solution exr:whop-closed-range
1. Let $f = C_\sigma u$ and $h = C_{\tilde\sigma} v$, both in $L^2(\mathbb{R})$. Since $W_\sigma u = 0$, we have $f = 0$ on $(0, \infty)$, and in the same way $h = 0$ on $(0, \infty)$. The transforms satisfy $\hat f = \sigma \hat u$ and $\hat h(\omega) = \sigma(-\omega) \, \hat v(\omega)$. So
$$ F(\omega) = \sigma(\omega) \, \hat u(\omega) \, \hat v(-\omega) = \hat f(\omega) \, \hat v(-\omega) = \hat u(\omega) \, \hat h(-\omega) . $$
This is an integrable function. The functions $v(-x)$ and $h(-x)$ have the transforms $\hat v(-\omega)$ and $\hat h(-\omega)$. So $F$ is the transform of the continuous function $f * v(-\cdot)$, and also of $u * h(-\cdot)$. The first one is 0 on $(0, \infty)$, because $f$ and $v(-x)$ are 0 there. The second one is 0 on $(-\infty, 0)$. The two are equal, so they are 0, and $F = 0$ almost everywhere.
2. Since $\sigma(\omega) \to 1$, there is an $R$ with $\sigma(\omega) \ne 0$ for $|\omega| > R$. So $\hat u(\omega) \, \hat v(-\omega) = 0$ for almost all $|\omega| > R$. The function $\bar v$ has the transform $\overline{\hat v(-\omega)}$. So $w = u * \bar v$ has the transform $\hat u(\omega) \, \overline{\hat v(-\omega)}$, an integrable function that is 0 for $|\omega| > R$. The formula $w(x) = \frac{1}{2\pi} \int_{-R}^R \hat w(\omega) \, e^{-i\omega x} \, d\omega$ defines an entire function of $x$. But $w = 0$ on $(-\infty, 0)$, because $u$ and $\bar v$ are 0 there. So $w = 0$.

   For $\operatorname{Im} \omega > 0$ the transforms of $u$ and $\bar v$ are holomorphic, and their product is the transform of $w$, which is 0. By the identity theorem (@thm:cif-identity) one of them is 0 in the whole half-plane. So $u = 0$ or $v = 0$ (@cor:ftr-injective, for $u(x) e^{-\eta x}$ with $\eta > 0$).
3. Suppose that $W_\sigma$ is injective and has a closed range. Then it is a bijection onto a Banach space. By @thm:omap-open-mapping there is a constant $c$ with $\lVert u \rVert_2 \le c \lVert W_\sigma u \rVert_2$ for all $u$. In @lem:whop-almost-null we take a $\varphi \ne 0$ with support in $[1, 2]$. Then $v_n \in L^2(0, \infty)$ has a fixed norm, and $\lVert W_\sigma v_n \rVert_2 \le \lVert C_\sigma v_n \rVert_2 \to 0$. This is a contradiction.
4. Let $W_{\tilde\sigma}$ be injective, and let $w \in L^2(0, \infty)$ satisfy $\int (W_\sigma u) \, w \, dx = 0$ for all $u$. By @eq:whop-transpose $\int u \, (W_{\tilde\sigma} w) \, dx = 0$ for all $u$. So $W_{\tilde\sigma} w = 0$ and $w = 0$. Hence the range is dense. Suppose that it is the whole space. Then there is a $c$ such that each $g$ is $W_\sigma u$ with $\lVert u \rVert_2 \le c \lVert g \rVert_2$. As in the proof of @prop:whop-line this gives $\lVert v \rVert_2 \le c \lVert W_{\tilde\sigma} v \rVert_2$ for all $v \in L^2(0, \infty)$. But $\tilde\sigma(-\omega_0) = 0$, and the functions of @lem:whop-almost-null for $\tilde\sigma$ and $-\omega_0$ contradict this. So the range is dense and not the whole space, and it is not closed.

By part 2 at least one of the two operators is injective. So part 3 or part 4 applies.
:::

::: solution exr:whop-gauss
1. The normal density has the transform $e^{-\omega^2/2}$ (@thm:ftr-gaussian with the change of variable in @rem:whop-transform). So $\sigma(\omega) = 1 - \frac12 e^{-\omega^2/2}$. It is between $\frac12$ and 1, so $\kappa = 0$.
2. The function `Factor` gives

   | $n$ | $\sigma_+(0)$ | $\sigma_+(i)$ | $\sigma_+(1)$ |
   | --- | --- | --- | --- |
   | 64 | 0.70710678 | 0.84407623 | $0.81796524 - 0.16633560i$ |
   | 256 | 0.70710678 | 0.84407602 | $0.81796520 - 0.16633582i$ |
   | 1024 | 0.70710678 | 0.84407602 | $0.81796520 - 0.16633582i$ |

   By @cor:whop-even $\sigma_+(0) = \sqrt{\sigma(0)} = \frac{1}{\sqrt2}$. For real $\omega$ we have $\sigma_-(\omega) = \overline{\sigma_+(\omega)}$, so $|\sigma_+(1)|^2 = \sigma(1)$ and $|\sigma_+(1)| = \sqrt{1 - \frac12 e^{-1/2}} = 0.83470634$. The program agrees with both in all digits.
3. As in @sec:whop-opening $u(x) = 1 + \int_0^\infty k(x - y) \, u(y) \, dy$. By @prop:whop-constant $u(0) = \frac{1}{\sqrt{\sigma(0)}} = \sqrt2$ and $u(\infty) = 2$. The value at the edge does not depend on the law of the steps, if it is symmetric. The function `Cut` on $(0, 20)$ gives $u(1) = 1.740849$, 1.740787, 1.740771 and 1.740767 for $n = 250$, 500, 1000 and 2000. So $u(1) = 1.7408$.
:::

::: solution exr:whop-lean
For parts 1 and 2 we give antiderivatives in $y$. They are $4e^{y - x} - 4e^{y/2 - x}$ and $\frac43 e^{x - 3y/2} - 4e^{x - y}$. The second one tends to 0 at $\infty$, and its derivative is $\ge 0$, so Mathlib gives the integrability on $(x, \infty)$ and the value of the integral. For part 3 we cut $(0, \infty)$ at $x$ and remove the absolute value on each part.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

open Real MeasureTheory Set Filter Topology

/-- The solution of @sec:whop-opening. -/
noncomputable def u (x : ℝ) : ℝ := 4 - 2 * exp (-x / 2)

/-- Part 1, with an antiderivative. -/
theorem left_part (x : ℝ) :
    ∫ y in (0 : ℝ)..x, exp (-(x - y)) * u y = 4 - 4 * exp (-x / 2) := by
  have h (y : ℝ) : HasDerivAt
      (fun y => 4 * exp (y - x) - 4 * exp (y / 2 - x))
      (exp (-(x - y)) * u y) y := by
    have h1 := (((hasDerivAt_id y).sub_const x).exp).const_mul 4
    have h2 := ((((hasDerivAt_id y).div_const 2).sub_const x).exp).const_mul 4
    refine (h1.sub h2).congr_deriv ?_
    have e : exp (y / 2 - x) = exp (y - x) * exp (-y / 2) := by
      rw [← exp_add]; ring_nf
    simp only [id, u, neg_sub]
    rw [e]; ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun y _ => h y)
    (by unfold u; exact (by fun_prop : Continuous _).intervalIntegrable _ _)]
  have e : x / 2 - x = -x / 2 := by ring
  simp [e]

/-- An antiderivative for part 2. -/
theorem right_deriv (x y : ℝ) : HasDerivAt
    (fun y => 4 / 3 * exp (x - 3 * y / 2) - 4 * exp (x - y))
    (exp (-(y - x)) * u y) y := by
  have h1 := (((((hasDerivAt_id y).const_mul 3).div_const 2).const_sub x).exp).const_mul (4 / 3)
  have h2 := (((hasDerivAt_id y).const_sub x).exp).const_mul 4
  refine (h1.sub h2).congr_deriv ?_
  have e : exp (x - 3 * y / 2) = exp (x - y) * exp (-y / 2) := by
    rw [← exp_add]; ring_nf
  simp only [id, u, neg_sub]
  rw [e]; ring

theorem right_tendsto (x : ℝ) : Tendsto
    (fun y => 4 / 3 * exp (x - 3 * y / 2) - 4 * exp (x - y)) atTop (𝓝 0) := by
  have h1 : Tendsto (fun y : ℝ => x - 3 * y / 2) atTop atBot :=
    tendsto_const_nhds.add_atBot (tendsto_neg_atTop_atBot.comp
      ((tendsto_id.const_mul_atTop (by norm_num : (0 : ℝ) < 3)).atTop_div_const two_pos))
  have h2 : Tendsto (fun y : ℝ => x - y) atTop atBot :=
    tendsto_const_nhds.add_atBot tendsto_neg_atTop_atBot
  simpa using ((tendsto_exp_atBot.comp h1).const_mul (4 / 3)).sub
    ((tendsto_exp_atBot.comp h2).const_mul 4)

theorem u_nonneg {y : ℝ} (hy : 0 ≤ y) : 0 ≤ u y := by
  have : exp (-y / 2) ≤ 1 := exp_le_one_iff.2 (by linarith)
  unfold u; linarith

theorem right_integrable {x : ℝ} (hx : 0 ≤ x) :
    IntegrableOn (fun y => exp (-(y - x)) * u y) (Ioi x) :=
  integrableOn_Ioi_deriv_of_nonneg' (fun y _ => right_deriv x y)
    (fun _ hy => mul_nonneg (exp_pos _).le (u_nonneg (hx.trans (le_of_lt hy))))
    (right_tendsto x)

/-- Part 2. -/
theorem right_part {x : ℝ} (hx : 0 ≤ x) :
    ∫ y in Ioi x, exp (-(y - x)) * u y = 4 - 4 / 3 * exp (-x / 2) := by
  rw [integral_Ioi_of_hasDerivAt_of_tendsto' (fun y _ => right_deriv x y)
    (right_integrable hx) (right_tendsto x)]
  have e : x - 3 * x / 2 = -x / 2 := by ring
  simp [e]

/-- Part 3: the equation. -/
theorem edge_equation {x : ℝ} (hx : 0 ≤ x) :
    1 + 3 / 8 * ∫ y in Ioi (0 : ℝ), exp (-|x - y|) * u y = u x := by
  have hl : ∫ y in Ioc 0 x, exp (-|x - y|) * u y = 4 - 4 * exp (-x / 2) := by
    rw [← left_part, intervalIntegral.integral_of_le hx]
    refine setIntegral_congr_fun measurableSet_Ioc fun y hy => ?_
    simp only [abs_of_nonneg (sub_nonneg.2 hy.2)]
  have hc : EqOn (fun y => exp (-(y - x)) * u y)
      (fun y => exp (-|x - y|) * u y) (Ioi x) := fun y (hy : x < y) => by
    simp only [abs_of_nonpos (sub_nonpos.2 hy.le), neg_sub]
  have hr := right_part hx
  rw [setIntegral_congr_fun measurableSet_Ioi hc] at hr
  have hi : IntegrableOn (fun y => exp (-|x - y|) * u y) (Ioc 0 x) := by
    unfold u
    exact ((by fun_prop : Continuous _).integrableOn_Icc).mono_set Ioc_subset_Icc_self
  rw [← Ioc_union_Ioi_eq_Ioi hx, setIntegral_union (Ioc_disjoint_Ioi le_rfl)
    measurableSet_Ioi hi ((right_integrable hx).congr_fun hc measurableSet_Ioi), hl, hr]
  unfold u; ring
```
:::
