---
title: Frames of moved windows
---

The continuous transform uses the atom $g_{x, \xi}$ at every point of the plane. We keep only the points of a lattice.

::: definition def:tfrq-gabor (Gabor system)
Let $g \in L^2(\mathbb{R})$ and $a, b > 0$. The **Gabor system** of $g$ with the steps $a$ and $b$ is the family
$$ g_{na, mb}(t) = e^{2\pi i m b t} \, g(t - na) , \qquad n, m \in \mathbb{Z} . $$ {#eq:tfrq-gabor}
If it is a frame of $L^2(\mathbb{R})$, it is a **Gabor frame**.
:::

::: lean def:tfrq-gabor
:::

There is one atom for each cell of area $ab$ in the plane of time and frequency (@fig:tfrq-lattice). For $ab < 1$ the atoms are dense, and we expect a surplus. Gabor's own choice was $ab = 1$.

::: figure fig:tfrq-lattice {fig=c6-tfrq-lattice width=0.95}
The lattice of a Gabor system with the Gaussian window $g_\sigma$, $\sigma = \frac{1}{2\sqrt\pi}$, and the box of each atom. Left: $ab = \frac12$, with overlapping boxes. Middle: $ab = 1$. Right: $ab = 2$. Here the atoms do not form a frame.
:::

For windows with bounded support we can compute the frame operator exactly.

::: theorem thm:tfrq-painless (Windows with short support) {lean="none: the painless Gabor expansion needs the Fourier series of a function on an interval of length 1/b and Parseval on L^2 of the line, which Mathlib does not combine"}
Let $a, b > 0$, let $g$ be bounded and measurable, and let $g = 0$ outside an interval of length $\frac1b$. Put $G(t) = \sum_{n \in \mathbb{Z}} |g(t - na)|^2$. Then for all $f \in L^2(\mathbb{R})$
$$ \sum_{n, m \in \mathbb{Z}} |\langle g_{na, mb}, f \rangle|^2 = \frac1b \int_{\mathbb{R}} G(t) \, |f(t)|^2 \, dt . $$ {#eq:tfrq-painless}
So the Gabor system is a frame with the bounds $A$, $B$ if and only if $bA \le G \le bB$ almost everywhere. In this case $\Phi^* \Phi$ is the multiplication by $\frac1b G$, and the dual frame is the Gabor system of $\tilde g = b \, \frac gG$ with the same steps.
:::

::: proof
Let $g = 0$ outside the interval $J$ of length $\frac1b$, and fix $n$. The function $k_n(t) = \overline{g(t - na)} f(t)$ is in $L^2(\mathbb{R})$ and is $0$ outside $J + na$. By @thm:hilb-trig-complete, after a change of variable, the functions $\sqrt b \, e^{2\pi i m b t}$, $m \in \mathbb{Z}$, form a complete orthonormal system of $L^2(J + na)$. Since $\langle g_{na, mb}, f \rangle = \int e^{-2\pi i m b t} k_n(t) \, dt$, Parseval's identity (@thm:hilb-parseval) gives
$$ \sum_{m \in \mathbb{Z}} |\langle g_{na, mb}, f \rangle|^2 = \frac1b \int_{\mathbb{R}} |g(t - na)|^2 \, |f(t)|^2 \, dt . $$
The sum over $n$ is @eq:tfrq-painless.

If $bA \le G \le bB$ almost everywhere, the frame inequality follows. Conversely, let the system be a frame, and let $E$ be a bounded set on which $G < bA$. For $f = \mathbf{1}_E$ the frame inequality gives $\int_E (G - bA) \, dt \ge 0$, so $E$ has measure $0$. The upper bound is the same.

By @eq:tfrq-painless $\langle f, \Phi^* \Phi f \rangle = \langle f, \frac1b G f \rangle$ for all $f$. Two bounded operators on a complex Hilbert space with this property are equal, by the polarization identity. So $(\Phi^* \Phi)^{-1}$ is the multiplication by $\frac bG$. Since $G$ has the period $a$, it sends $g_{na, mb}$ to $e^{2\pi i m b t} \, b \, \frac{g(t - na)}{G(t - na)} = \tilde g_{na, mb}(t)$.
:::

So a frame of this kind is tight exactly when $G$ is constant. This is the overlap-add condition @eq:tfrq-cola of @sec:tfrq-discrete with $v = w$. If $\inf G > 0$, we can force it: the window $g_0 = \sqrt{\frac bG} \, g$ has $\sum_n |g_0(t - na)|^2 = b$, so its Gabor system is a tight frame with $A = 1$.

::: example ex:tfrq-cosine-bump (A tight frame from a cosine bump)
Let $g(t) = \cos \pi t$ for $|t| \le \frac12$ and $g(t) = 0$ otherwise. The support has length $1$, so we take $b = 1$. With $a = \frac12$, two moved windows overlap at almost every place, and
$$ G(t) = \cos^2 \pi t + \cos^2 \pi \big( t - \tfrac12 \big) = \cos^2 \pi t + \sin^2 \pi t = 1 \quad \text{for } 0 \le t \le \tfrac12 . $$
So the functions $e^{2\pi i m t} g(t - \frac n2)$ form a tight frame with $A = 1$. Each has the squared norm $\int \cos^2 \pi t \, dt = \frac12$. The window is continuous, $\hat g(\xi) = \frac{2 \cos \pi \xi}{\pi (1 - 4\xi^2)}$, and both spreads are finite: $\Delta(g) = 0.1808$ and $\Delta(\hat g) = \frac12$. Their product $0.0904$ is near the bound $\frac{1}{4\pi} = 0.0796$. The price is a surplus: $ab = \frac12$, so there are two atoms for each cell of area $1$.
:::

::: proposition prop:tfrq-smooth-tight (Smooth tight frames) {lean="none: the existence of a smooth window with compact support and a tight Gabor frame needs smooth partitions of unity for the sum of squares, which has no short proof from Mathlib"}
Let $a, b > 0$ with $ab < 1$. There is an infinitely differentiable window $g$ with compact support whose Gabor system with the steps $a$, $b$ is a tight frame.
:::

::: proof
Take an infinitely differentiable function $h \ge 0$ that is positive exactly on the open interval $(0, \frac1b)$ (@exr:tay-bump). Since $\frac1b > a$, each $t$ lies in some interval $(na, na + \frac1b)$. So $G(t) = \sum_n h(t - na)^2$ is positive, and near each point it is a finite sum of smooth functions. It is continuous with the period $a$, so $\inf G > 0$. The window $g = h/\sqrt G$ is smooth, and $\sum_n g(t - na)^2 = 1$. By @thm:tfrq-painless its Gabor system is a tight frame with $A = \frac1b$.
:::

Such a window is in $\mathcal{S}(\mathbb{R})$, so both of its spreads are finite. For $ab > 1$ no window helps: no Gabor system with $ab > 1$ is a frame of $L^2(\mathbb{R})$. For the windows of @thm:tfrq-painless we can see this at once, since the moved supports of length $\frac1b < a$ leave gaps where $G = 0$. For a general window we state it without proof; see [@grochenig2001, Chapter 7]. The border case is $ab = 1$.

::: check chk:tfrq-gabor
1. In @thm:tfrq-painless, let $g = \mathbf{1}_{[0, 1/b)}$ and $a = \frac{1}{3b}$. Find $G$ and the frame bounds.
2. How many atoms $g_{na, mb}$ have their centre in a box of $2$ s times $100$ Hz, for $a = 0.01$ s and $b = 50$ Hz? How large is $ab$?
3. Why does @thm:tfrq-painless not apply to a Gaussian window?
:::
