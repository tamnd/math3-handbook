---
title: Stationary phase
---

## No stationary point

Let $\varphi$ be real, and consider $\int_a^b g \, e^{ix\varphi} \, dt$ for a large $x > 0$. For $\varphi(t) = t$ the Riemann-Lebesgue lemma (@thm:ftr-riemann-lebesgue) says that the integral tends to 0. How fast? If $\varphi'$ has no zero, then integration by parts answers this, and only the end points count.

::: proposition prop:sdpt-endpoints (No stationary point) {lean="none: Mathlib has integration by parts, not this expansion"}
1. Let $a < b$ be real, let $\varphi$ be real and smooth and $g$ complex and smooth on $[a, b]$, and let $\varphi' \ne 0$ on $[a, b]$. Put $g_0 = g$ and $g_{k+1} = - \big( \frac{g_k}{\varphi'} \big)'$. Then for each $N \ge 1$ and each $x > 0$
$$ \int_a^b g \, e^{ix\varphi} \, dt = \sum_{k=0}^{N-1} \frac{1}{(ix)^{k+1}} \Big[ \frac{g_k}{\varphi'} \, e^{ix\varphi} \Big]_a^b + \frac{1}{(ix)^N} \int_a^b g_N \, e^{ix\varphi} \, dt . $$ {#eq:sdpt-endpoints}
2. Let $\varphi$ be real and smooth on $\mathbb{R}$, let $g$ be smooth with compact support, and let $\varphi' \ne 0$ on the support of $g$. Then $\int g \, e^{ix\varphi} \, dt = O(x^{-N})$ as $x \to \infty$ for each $N$.
:::

::: proof
1. Since $e^{ix\varphi} = \frac{1}{ix\varphi'} \big( e^{ix\varphi} \big)'$, integration by parts gives
$$ \int_a^b g_k \, e^{ix\varphi} \, dt = \frac{1}{ix} \Big[ \frac{g_k}{\varphi'} \, e^{ix\varphi} \Big]_a^b + \frac{1}{ix} \int_a^b g_{k+1} \, e^{ix\varphi} \, dt . $$
We use this for $k = 0, 1, \dots, N - 1$ in turn.
2. The function $\frac{g}{\varphi'}$, set to 0 outside the support of $g$, is smooth on $\mathbb{R}$ with compact support. So each $g_k$ is smooth with compact support. The same integration by parts has no terms at the ends, and the integral is $(ix)^{-N} \int g_N \, e^{ix\varphi} \, dt$.
:::

The rest in @eq:sdpt-endpoints is at most $x^{-N} \int_a^b |g_N| \, dt$. So the sum is an expansion in powers of $\frac1x$ whose coefficients oscillate with $x$. For instance $\int_0^1 e^{ixt} \, dt = \frac{e^{ix} - 1}{ix}$ has no other term.

## A stationary point

A point $c$ with $\varphi'(c) = 0$ is a stationary point of the phase $\varphi$. Near it the wave $e^{ix\varphi}$ does not oscillate on an interval with a length of order $\frac{1}{\sqrt x}$, as @fig:sdpt-fresnel shows. So we expect a term of order $\frac{1}{\sqrt x}$, larger than the terms of the end points.

::: figure fig:sdpt-fresnel {fig=n23-sdpt-fresnel width=0.95}
Left: $\cos(100 t^2)$ on $[0, 1]$. Right: the integral $\int_0^u \cos(100 t^2) \, dt$ as a function of $u$. It gets its value on the first arch, and then it oscillates around the dashed level $\frac12 \sqrt{\frac{\pi}{200}} = 0.0627$.
:::

We begin with the phase $\pm \frac{y^2}2$.

::: lemma lem:sdpt-quadratic (A quadratic phase) {lean="none: Mathlib has the transform of the Gaussian for complex parameters but no expansion of this kind"}
Let $h \colon \mathbb{R} \to \mathbb{C}$ be smooth with compact support, and let $\sigma = 1$ or $\sigma = -1$. Then for each $N \ge 1$ and $x > 0$
$$ \int_{-\infty}^\infty h(y) \, e^{i\sigma x y^2/2} \, dy = e^{i\sigma\pi/4} \sqrt{\frac{2\pi}{x}} \; \Big( \sum_{k=0}^{N-1} \frac{1}{k!} \Big( \frac{i\sigma}{2x} \Big)^k h^{(2k)}(0) + R_N \Big) , $$ {#eq:sdpt-quadratic}
where $|R_N| \le \frac{1}{N!} \big( \frac{2\pi^2}{x} \big)^N \int_{-\infty}^{\infty} \xi^{2N} |\hat h(\xi)| \, d\xi$ with the Fourier transform $\hat h(\xi) = \int h(y) \, e^{-2\pi i y \xi} \, dy$.
:::

The integral of $e^{ixy^2/2}$ over $\mathbb{R}$ does not converge absolutely. So we prove a formula for $e^{-sy^2/2}$ with $s > 0$ and go to $s = -i\sigma x$ at the end.

::: proof
*A formula for* $\operatorname{Re} s > 0$. Let $s > 0$. By @thm:ftr-gaussian with $\delta = \frac{s}{2\pi}$ the function $e^{-sy^2/2}$ has the Fourier transform $\sqrt{\frac{2\pi}{s}} \, e^{-2\pi^2 \xi^2/s}$, an even function. Since $h$ is the transform of $\xi \mapsto \hat h(-\xi)$ (@thm:ftr-inversion), the multiplication formula @thm:ftr-multiplication gives
$$ \int_{-\infty}^\infty h(y) \, e^{-sy^2/2} \, dy = \sqrt{\frac{2\pi}{s}} \int_{-\infty}^\infty \hat h(\xi) \, e^{-2\pi^2 \xi^2/s} \, d\xi . $$ {#eq:sdpt-quadratic-s}
For $\operatorname{Re} s > 0$ also $\operatorname{Re} \frac1s > 0$, and the integrands are at most $|h|$ and $|\hat h|$. Both functions are integrable, since $h$ and $\hat h$ are Schwartz functions (@thm:ftr-schwartz-invariant). By @lem:gmfn-parameter, used on both half-lines, both sides are holomorphic for $\operatorname{Re} s > 0$ with the principal root. By the [[identity-theorem]] they are equal there.

*The limit.* The two bounds hold for $\operatorname{Re} s \ge 0$, $s \ne 0$ too. By dominated convergence both sides of @eq:sdpt-quadratic-s are continuous on this set, so they are equal at $s = -i\sigma x$. There $\frac1s = \frac{i\sigma}{x}$ and $\sqrt{\frac{2\pi}s} = e^{i\sigma\pi/4} \sqrt{\frac{2\pi}{x}}$.

*The expansion.* For real $v$ we have $\big| e^{iv} - \sum_{k<N} \frac{(iv)^k}{k!} \big| \le \frac{|v|^N}{N!}$. We use this with $v = -\frac{2\pi^2 \sigma \xi^2}x$ under the integral with $\hat h$. The error is at most the bound for $R_N$. By @thm:ftr-inversion and differentiation under the integral, $h^{(2k)}(0) = \int (2\pi i \xi)^{2k} \, \hat h(\xi) \, d\xi = (-4\pi^2)^k \int \xi^{2k} \hat h(\xi) \, d\xi$. So the term with the number $k$ is
$$ \frac{1}{k!} \Big( \frac{-2\pi^2 i \sigma}{x} \Big)^k \int \xi^{2k} \, \hat h(\xi) \, d\xi = \frac{1}{k!} \Big( \frac{i\sigma}{2x} \Big)^k h^{(2k)}(0) . $$
:::

A general phase becomes quadratic in a new variable. The result is the **stationary phase expansion**.

::: theorem thm:sdpt-stationary (Stationary phase) {lean="none: rests on lem:sdpt-quadratic"}
Let $\varphi \colon \mathbb{R} \to \mathbb{R}$ be smooth, and let $g \colon \mathbb{R} \to \mathbb{C}$ be smooth with compact support. Let $c$ be the only zero of $\varphi'$ in the support of $g$. Let $\varphi''(c) \ne 0$, and let $\sigma = \pm 1$ be the sign of $\varphi''(c)$. Then there are numbers $a_k$ such that as $x \to +\infty$
$$ \int_{-\infty}^\infty g(t) \, e^{ix\varphi(t)} \, dt \sim e^{ix\varphi(c) + i\sigma\pi/4} \sqrt{\frac{2\pi}{x \, |\varphi''(c)|}} \; \sum_{k=0}^\infty a_k x^{-k} , \qquad a_0 = g(c) , \quad a_1 = iA . $$ {#eq:sdpt-stationary}
Here $A$ is the number of @eq:sdpt-correction.
:::

::: proof
*The new variable.* By Taylor's formula with the integral remainder
$$ \varphi(t) - \varphi(c) = \frac{\sigma}{2} (t - c)^2 \, \psi(t) , \qquad \psi(t) = 2\sigma \int_0^1 (1 - s) \, \varphi'' \big( c + s(t - c) \big) \, ds . $$
The function $\psi$ is smooth, and $\psi(c) = |\varphi''(c)| > 0$. So $y(t) = (t - c) \sqrt{\psi(t)}$ is smooth near $c$ with $\varphi = \varphi(c) + \frac{\sigma y^2}2$ and $y'(c) = \sqrt{|\varphi''(c)|} > 0$. Let $J$ be a compact interval with $c$ in its interior on which $y$ is defined and $y' > 0$.

*Two parts.* Let $\chi$ be a smooth function with $0 \le \chi \le 1$ that is 1 near $c$ and 0 outside a compact subset of the interior of $J$ (@exr:tay-bump). Then $g = \chi g + (1 - \chi) g$. On the support of $(1 - \chi) g$ the function $\varphi'$ has no zero. So by part 2 of @prop:sdpt-endpoints this part of the integral is $O(x^{-N})$ for each $N$. In the other part we substitute $y = y(t)$. With
$$ h(y) = \frac{\chi(t) g(t)}{y'(t)} , \qquad \text{and } h(y) = 0 \text{ for } y \notin y(J) , $$ {#eq:sdpt-h}
the function $h$ is smooth with compact support (@thm:inverse-function, @rem:inv-ck), and
$$ \int \chi g \, e^{ix\varphi} \, dt = e^{ix\varphi(c)} \int_{-\infty}^\infty h(y) \, e^{i\sigma x y^2/2} \, dy . $$
@lem:sdpt-quadratic gives the expansion with $a_k = \sqrt{|\varphi''(c)|} \, \frac{1}{k!} \big( \frac{i\sigma}2 \big)^k h^{(2k)}(0)$. Since $h(0) = g(c)/\sqrt{|\varphi''(c)|}$, we get $a_0 = g(c)$.

*The number $a_1$.* We have $a_1 = i\sigma A'$ with $A' = \frac12 \sqrt{|\varphi''(c)|} \, h''(0)$. Let $\sigma = 1$. On $J$ the function $\varphi$ is smallest at $c$, and the same substitution in a real integral gives
$$ \int_J \chi g \, e^{-x\varphi} \, dt = e^{-x\varphi(c)} \int_{-\infty}^\infty h(y) \, e^{-xy^2/2} \, dy = e^{-x\varphi(c)} \sqrt{\frac{2\pi}{x}} \Big( h(0) + \frac{h''(0)}{2x} + O \Big( \frac1{x^2} \Big) \Big) , $$
by @cor:sdpt-interior for the function $\frac{y^2}2$. We use the corollary for the left side too. The coefficients of an expansion are unique (@prop:asxp-unique), so $A' = A$. If $\sigma = -1$, then $-\varphi$ has the same $y$ and the same $h$. So $A' = A(-\varphi) = -A(\varphi)$, and $a_1 = i\sigma A' = iA$ again.
:::

The formula agrees with a formal rule: put $-ix$ in place of $x$ in @eq:sdpt-interior. Then $\frac Ax$ becomes $\frac{iA}{x}$, and $(-i\varphi_2)^{-1/2}$ becomes $e^{i\sigma\pi/4} |\varphi_2|^{-1/2}$. The number of terms depends on the smoothness. For an error $O(x^{-N})$ in the bracket it is enough that $g$ has $2N + 2$ and $\varphi$ has $2N + 5$ continuous derivatives. If $\varphi'$ has several simple zeros in the support of $g$, we split $g$ into parts with one zero each, and the terms add.

## A stationary point at an end point

::: corollary cor:sdpt-half (Half a stationary point) {lean="none: rests on the Fresnel integrals, which are not in Mathlib"}
Let $\varphi$ be real and smooth and $g$ complex and smooth on $[c, b]$. Let $\varphi'(c) = 0$, $\varphi''(c) \ne 0$ with the sign $\sigma$, and $\varphi' \ne 0$ on $(c, b]$. Then as $x \to +\infty$
$$ \int_c^b g \, e^{ix\varphi} \, dt = \frac12 \, e^{ix\varphi(c) + i\sigma\pi/4} \sqrt{\frac{2\pi}{x \, |\varphi''(c)|}} \; g(c) + O \Big( \frac1x \Big) . $$ {#eq:sdpt-half}
The same holds for $\int_b^c$ with $b < c$ if $\varphi' \ne 0$ on $[b, c)$.
:::

::: proof
The substitution $t \mapsto 2c - t$ turns the second case into the first one. Near $c$ the sign of $\varphi'(t)$ is $\sigma$ for $t > c$, so $\sigma\varphi' > 0$ on $(c, b]$. So the function $\psi$ of the last proof is positive on $[c, b]$, and $y = (t - c) \sqrt{\psi(t)} = \sqrt{2\sigma(\varphi - \varphi(c))}$ is smooth on $[c, b]$ with $y'(c) > 0$ and $y' = \frac{\sigma\varphi'}{y} > 0$ on $(c, b]$. Let $Y = y(b)$ and $h(y) = \frac{g(t)}{y'(t)}$ on $[0, Y]$. Then $h(y) = h(0) + y \, k(y)$ with a smooth function $k$, and
$$ \int_c^b g \, e^{ix(\varphi - \varphi(c))} \, dt = h(0) \int_0^Y e^{i\sigma x y^2/2} \, dy + \int_0^Y k(y) \, y \, e^{i\sigma x y^2/2} \, dy . $$
Since $y \, e^{i\sigma xy^2/2} = \frac{1}{i\sigma x} \big( e^{i\sigma xy^2/2} \big)'$, the last integral is at most $\frac1x \big( |k(0)| + |k(Y)| + \int_0^Y |k'| \, dy \big)$. In the first one we go to $\infty$. Integration by parts gives
$$ \Big| \int_Y^\infty e^{i\sigma xy^2/2} \, dy \Big| = \Big| \Big[ \frac{e^{i\sigma x y^2/2}}{i\sigma xy} \Big]_Y^\infty + \int_Y^\infty \frac{e^{i\sigma x y^2/2}}{i\sigma xy^2} \, dy \Big| \le \frac{2}{xY} . $$
By the Fresnel integrals (@prop:res-fresnel) and the substitution $y = r \sqrt{2/x}$, $\int_0^\infty e^{i\sigma xy^2/2} \, dy = \frac12 \sqrt{\frac{2\pi}{x}} \, e^{i\sigma\pi/4}$. With $h(0) = g(c)/\sqrt{|\varphi''(c)|}$ this is @eq:sdpt-half.
:::

::: example ex:sdpt-fresnel (A Fresnel integral)
For $\int_0^1 \cos(100 t^2) \, dt$ we take $x = 100$, $\varphi(t) = t^2$ and $g = 1$, and then the real part. @cor:sdpt-half gives $\frac12 \sqrt{\frac{2\pi}{200}} \cos\frac\pi4 = 0.0626657$. The integral is $0.0601125$. The error is of the order $\frac1x$ and comes from the end point 1. Here $\int_0^1 = \int_0^\infty - \int_1^\infty$, and one integration by parts gives
$$ -\int_1^\infty e^{ixt^2} \, dt = \frac{e^{ix}}{2ix} + O \Big( \frac{1}{x^2} \Big) \qquad \text{with the real part } \frac{\sin x}{2x} + O \Big( \frac{1}{x^2} \Big) . $$
For $x = 100$ the added term is $\frac{\sin 100}{200} = -0.0025318$, and the sum is $0.0601339$.
:::

::: pitfall pit:sdpt-order (The end points can be larger than a correction)
In @thm:sdpt-stationary the corrections have the relative size $\frac1x$. This needs a function $g$ that vanishes near the end points. On an interval where $g$ is not 0 at the ends, the end points give terms of the relative size $\frac{1}{\sqrt x}$. They are larger than the correction $\frac{iA}x$. So add the terms of @eq:sdpt-endpoints first.
:::

::: check chk:sdpt-stationary
1. What is the order of $\int_0^1 e^{ixt} \, dt$, and what is the order of $\int_{-1}^1 e^{ixt^2} \, dt$?
2. Find the leading term of $\int_{-\infty}^\infty g(t) \, e^{ix \cos t} \, dt$ if $g$ is smooth with support in $(-1, 1)$.
3. Where does the proof of @lem:sdpt-quadratic use that $h$ is smooth?
:::
