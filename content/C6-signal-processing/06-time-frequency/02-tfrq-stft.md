---
title: The short-time Fourier transform
---

N8 defined the [[short-time-fourier-transform|short-time Fourier transform]] of $f$ with the window $g$, both in $L^2(\mathbb{R})$:
$$ V_g f(x, \xi) = \int_{\mathbb{R}} f(t) \, \overline{g(t - x)} \, e^{-2\pi i t \xi} \, dt = \langle g_{x, \xi}, f \rangle , \qquad g_{x, \xi}(t) = e^{2\pi i t \xi} g(t - x) . $$ {#eq:tfrq-stft}
The atom $g_{x, \xi}$ is the window moved to the time $x$ and the frequency $\xi$.

::: definition def:tfrq-spectrogram (Spectrogram)
Let $f, g \in L^2(\mathbb{R})$ with $\lVert g \rVert = 1$. The **spectrogram** of $f$ with the window $g$ is the function $|V_g f|^2$ on $\mathbb{R}^2$.
:::

::: lean def:tfrq-spectrogram
:::

N8 worked with a Gaussian window, and proved the inversion only for Schwartz functions (@prop:uncp-stft-inversion). Any window in $L^2(\mathbb{R})$ will do, and we can even rebuild with a second window.

::: theorem thm:tfrq-orthogonality (Energy and inversion with two windows) {lean="none: Mathlib has the Plancherel theorem on L^2, but not the short-time Fourier transform as a map into L^2 of the plane with Fubini for the double integral, which the relations need"}
Let $f, u, g, h \in L^2(\mathbb{R})$.

1. $V_g f$ and $V_h u$ are in $L^2(\mathbb{R}^2)$, and
$$ \iint \overline{V_h u} \; V_g f \, dx \, d\xi = \langle u, f \rangle \, \langle g, h \rangle . $$ {#eq:tfrq-orthogonality}
2. If $\lVert g \rVert = 1$, then $f \mapsto V_g f$ is an isometry from $L^2(\mathbb{R})$ into $L^2(\mathbb{R}^2)$.
3. Let $\langle g, h \rangle \ne 0$ and $K_R = [-R, R]^2$. The integrals
$$ f_R = \frac{1}{\langle g, h \rangle} \iint_{K_R} V_g f(x, \xi) \, h_{x, \xi} \, dx \, d\xi $$ {#eq:tfrq-inversion}
converge to $f$ in $L^2(\mathbb{R})$ as $R \to \infty$.
:::

::: proof
For fixed $x$, $\xi \mapsto V_g f(x, \xi)$ is the transform of $k_x(t) = f(t) \overline{g(t - x)}$, and $V_h u(x, \cdot)$ is the transform of $l_x(t) = u(t) \overline{h(t - x)}$. By Tonelli's theorem (@thm:fub-tonelli), $\iint |k_x(t)|^2 \, dt \, dx = \lVert f \rVert^2 \lVert g \rVert^2$. So $k_x \in L^1 \cap L^2$ for almost every $x$, and the same holds for $l_x$. Plancherel's theorem (@thm:plch-plancherel) in $\xi$ gives $\int |V_g f(x, \xi)|^2 \, d\xi = \int |k_x(t)|^2 \, dt$, so $V_g f \in L^2(\mathbb{R}^2)$. It also gives
$$ \iint \overline{V_h u} \; V_g f \, d\xi \, dx = \int_{\mathbb{R}} \int_{\mathbb{R}} \overline{u(t)} f(t) \, h(t - x) \overline{g(t - x)} \, dt \, dx . $$
The function under the last integral is integrable on the plane. By Fubini's theorem (@thm:fub-fubini) we can integrate over $x$ first. The result is $\langle g, h \rangle \int \overline{u} f \, dt$. This is part 1. Part 2 is the case $u = f$, $h = g$.

In part 3 the integral is a vector defined by its inner products: $\langle u, f_R \rangle = \frac{1}{\langle g, h \rangle} \iint_{K_R} V_g f \, \langle u, h_{x, \xi} \rangle \, dx \, d\xi$ for $u \in L^2(\mathbb{R})$. By the Cauchy-Schwarz inequality and part 1 the right side is bounded by a multiple of $\lVert u \rVert$, so $f_R$ exists by @thm:hilb-riesz-frechet. Now $\langle u, h_{x, \xi} \rangle = \overline{V_h u(x, \xi)}$, so by @eq:tfrq-orthogonality
$$ |\langle u, f - f_R \rangle| = \frac{1}{|\langle g, h \rangle|} \, \Big| \iint_{\mathbb{R}^2 \setminus K_R} \overline{V_h u} \, V_g f \Big| \le \frac{\lVert u \rVert \lVert h \rVert}{|\langle g, h \rangle|} \Big( \iint_{\mathbb{R}^2 \setminus K_R} |V_g f|^2 \Big)^{1/2} . $$
With $u = f - f_R$ this bounds $\lVert f - f_R \rVert$ by a constant times the last root, which tends to $0$.
:::

So the spectrogram spreads the energy $\lVert f \rVert^2$ over the plane of time and frequency.

## The box of a window

::: proposition prop:tfrq-box (What one value sees) {lean="none: the time and frequency spread of one value needs the short-time Fourier transform of the Fourier transform and the spreads Delta of g and its transform, which Mathlib does not have"}
Let $f, g \in L^2(\mathbb{R})$ with $\lVert g \rVert = 1$, with $\Delta(g)$ and $\Delta(\hat g)$ finite, and with $\mu(g) = \mu(\hat g) = 0$.

1. $V_g f(x, \xi) = e^{-2\pi i x \xi} \, V_{\hat g} \hat f(\xi, -x)$.
2. The atom $g_{x, \xi}$ has the mean $x$ and the spread $\Delta(g)$. Its transform has the mean $\xi$ and the spread $\Delta(\hat g)$. The box with this centre and these half-sides has the area $4 \Delta(g) \Delta(\hat g) \ge \frac1\pi$, with equality only for the Gaussians $c \, e^{-\pi a t^2}$, $a > 0$.
3. Let $r > 0$. If $f(t) = 0$ for $|t - x| < r$, then $|V_g f(x, \xi)| \le \frac{\Delta(g)}{r} \lVert f \rVert$. If $\hat f(\eta) = 0$ for $|\eta - \xi| < r$, then $|V_g f(x, \xi)| \le \frac{\Delta(\hat g)}{r} \lVert f \rVert$.
:::

::: proof
By @prop:ftr-rules, extended to $L^2(\mathbb{R})$ by continuity, the transform of $g_{x, \xi}$ is $\eta \mapsto e^{-2\pi i x (\eta - \xi)} \hat g(\eta - \xi)$. So Plancherel's theorem gives
$$ V_g f(x, \xi) = \int_{\mathbb{R}} \hat f(\eta) \, \overline{\hat g(\eta - \xi)} \, e^{2\pi i x (\eta - \xi)} \, d\eta , $$
which is part 1. The means and spreads in part 2 follow, since $|g_{x, \xi}(t)| = |g(t - x)|$ and $|\hat g_{x, \xi}(\eta)| = |\hat g(\eta - \xi)|$. The bound of the area is @eq:uncp-heisenberg-spread, and @prop:uncp-equality gives the case of equality. For part 3, the Cauchy-Schwarz inequality gives
$$ |V_g f(x, \xi)|^2 \le \lVert f \rVert^2 \int_{|s| \ge r} |g(s)|^2 \, ds \le \lVert f \rVert^2 \int_{|s| \ge r} \frac{s^2}{r^2} |g(s)|^2 \, ds \le \lVert f \rVert^2 \, \frac{\Delta(g)^2}{r^2} . $$
The second bound follows in the same way from part 1.
:::

So the spectrogram at $(x, \xi)$ shows $f$ through a box around $(x, \xi)$. We can choose the shape of the box but not make its area smaller than $\frac1\pi$.

It is convenient to give the Gaussian window by its spread. For $\sigma > 0$ let
$$ g_\sigma(t) = (2\pi\sigma^2)^{-1/4} \, e^{-t^2/(4\sigma^2)} , \qquad \Delta(g_\sigma) = \sigma , \qquad \Delta(\hat g_\sigma) = \frac{1}{4\pi\sigma} . $$ {#eq:tfrq-gauss}
Here $|g_\sigma|^2$ is the normal density with the mean $0$ and the standard deviation $\sigma$, and $|\hat g_\sigma|^2$ is the normal density with the standard deviation $\frac{1}{4\pi\sigma}$.

::: example ex:tfrq-tones-clicks (Two tones and two clicks)
Let $f(t) = e^{2\pi i \nu_1 t} + e^{2\pi i \nu_2 t}$ with $\nu_1 < \nu_2$. It is not in $L^2(\mathbb{R})$, but the integral @eq:tfrq-stft converges, and
$$ |V_{g_\sigma} f(x, \xi)|^2 = \big| \hat g_\sigma(\xi - \nu_1) + e^{2\pi i x (\nu_2 - \nu_1)} \hat g_\sigma(\xi - \nu_2) \big|^2 . $$
The mean over one period of $x$ is $|\hat g_\sigma(\xi - \nu_1)|^2 + |\hat g_\sigma(\xi - \nu_2)|^2$, a sum of two normal densities with the standard deviation $s = \frac{1}{4\pi\sigma}$ and the distance $d = \nu_2 - \nu_1$. At the middle the second derivative of the sum has the sign of $\frac{d^2}{4 s^2} - 1$. So there is a dip between the two tones when $d > 2s$, that is
$$ \sigma > \frac{1}{2\pi d} . $$ {#eq:tfrq-tones}
A click at the time $t_1$ is a pulse so short that the window is constant on it. Two clicks of equal size at the distance $\tau$ give, after the mean over the frequencies, a sum of two normal densities with the standard deviation $\sigma$. There is a dip between them when $\sigma < \frac\tau2$.

For $d = 20$ Hz we need $\sigma > 7.96$ ms, and for $\tau = 10$ ms we need $\sigma < 5$ ms. No Gaussian window does both. In general one Gaussian window can separate both pairs only if $\tau d > \frac1\pi$. This is Heisenberg's bound for the area of a box in another form. @fig:tfrq-windows shows the spectrogram for $\sigma = 24$ ms and for $\sigma = 2$ ms.
:::

::: figure fig:tfrq-windows {fig=c6-tfrq-windows width=0.95}
A sum of two tones at $100$ and $120$ Hz and two clicks at $\pm 5$ ms, seen with two windows. Left: with $\sigma = 24$ ms the tones are two lines and the clicks are one blur, which fades and returns with the period $100$ Hz. Right: with $\sigma = 2$ ms the clicks are two lines, and the two tones melt into one band that beats with the period $50$ ms. The box in each corner is the box of the window.
:::

On the right the band of the tones grows and fades. The short window shows two near tones as one tone of changing strength.

::: check chk:tfrq-stft
1. Let $\lVert f \rVert = 2$ and let $g$ be a window of norm $1$. Find $\iint |V_g f|^2 \, dx \, d\xi$.
2. Which two windows $g$, $h$ of norm $1$ cannot be used together in @eq:tfrq-inversion?
3. A Gaussian window has the spread $5$ ms. What is the spread of its transform in hertz?
:::
