---
title: The Paley-Wiener theorem
---

By @prop:uncp-compact-support a compact support on one side gives an entire function on the other, with a bound on its growth. Paley and Wiener proved the converse for $L^2(\mathbb{R})$: the growth of the entire function determines the support.

::: definition def:uncp-exponential-type (Exponential type)
Let $\tau \ge 0$. An **entire function of exponential type** $\tau$ is an entire function $F$ such that for every $\varepsilon > 0$ there is a constant $K_\varepsilon$ with
$$ |F(z)| \le K_\varepsilon \, e^{(\tau + \varepsilon)|z|} \qquad (z \in \mathbb{C}) . $$ {#eq:uncp-type}
:::

::: lean def:uncp-exponential-type
:::

So type $\tau$ means type at most $\tau$. The functions $e^{i\tau z}$, $\sin \tau z$ and $\cos \tau z$ have type $\tau$, polynomials have type $0$, and $e^{z^2}$ has no type.

::: theorem thm:uncp-paley-wiener (Paley-Wiener theorem) {lean="none: Mathlib has no Paley-Wiener theorem"}
Let $f \in L^2(\mathbb{R})$ and $M \ge 0$. The following are equivalent.

1. $\hat f(\xi) = 0$ for almost every $\xi$ with $|\xi| > M$.
2. There is an entire function $F$ of exponential type $2\pi M$ with $f(x) = F(x)$ for almost every $x \in \mathbb{R}$.

In this case $|F(x + iy)| \le \sqrt{2M} \, \lVert f \rVert \, e^{2\pi M |y|}$ for all real $x, y$.
:::

This is the **Paley-Wiener theorem**. In the words of Section 7.6 (@def:psum-band-limited), the functions band-limited to $[-M, M]$, $M > 0$, are the square integrable functions on the line that extend to type $2\pi M$. The bound at the end is stronger than @eq:uncp-type: it has no $\varepsilon$, and it has $|y|$ in place of $|z|$.

::: proof
From 1 to 2 we write $F$ as an integral. From 2 to 1 we compute $\hat f$ by integrals along the imaginary axis, on which $e^{-2\pi i x \xi}$ decays.

From 1 to 2. The function $\hat f$ is in $L^2(\mathbb{R})$ and $0$ outside $[-M, M]$, so it is integrable. By @eq:psum-band-inverse, $f$ agrees almost everywhere with
$$ F(z) = \int_{-M}^{M} \hat f(\xi) \, e^{2\pi i z \xi} \, d\xi . $$ {#eq:uncp-pw-integral}
By @prop:uncp-compact-support, applied to $\hat f(-\xi)$, $F$ is entire. The Cauchy-Schwarz inequality gives the bound $|F(x + iy)| \le e^{2\pi M |y|} \int_{-M}^M |\hat f| \le \sqrt{2M} \, \lVert f \rVert \, e^{2\pi M |y|}$, so $F$ has type $2\pi M$.

From 2 to 1. Let $\alpha > 2\pi M$, and let $|F(z)| \le K e^{\alpha |z|}$. We show that $\hat f(\xi) = 0$ for almost every $\xi > \frac{\alpha}{2\pi}$. For $w \in \mathbb{C}$ define
$$ \Phi(w) = \int_0^\infty F(x) \, e^{-wx} \, dx \ \ (\operatorname{Re} w > 0) , \qquad \Psi(w) = -i \int_0^\infty F(-is) \, e^{iws} \, ds \ \ (\operatorname{Im} w > \alpha) . $$ {#eq:uncp-pw-rays}
The first integral converges because $F \in L^2(\mathbb{R})$, and the second because $|F(-is) e^{iws}| \le K e^{(\alpha - \operatorname{Im} w) s}$. Both functions are holomorphic: the integrals over $[0, n]$ are holomorphic (@prop:cif-integral-holomorphic) and converge locally uniformly (@thm:cif-weierstrass).

Let $\operatorname{Re} w \ge \beta$ and $\operatorname{Im} w \ge \beta$ with $\beta > \alpha$. The integral of $F(z) e^{-wz}$ around the quarter disc with the corners $0$, $R$ and $-iR$ is $0$, by Cauchy's theorem. On its arc $z = R e^{-i\varphi}$, $0 \le \varphi \le \frac\pi2$, and
$$ \operatorname{Re}(wz) = R ( \operatorname{Re} w \cos\varphi + \operatorname{Im} w \sin\varphi ) \ge \beta R . $$
So the arc contributes at most $\frac{\pi R}{2} K e^{(\alpha - \beta) R} \to 0$. The two radii give $\Phi(w) = \Psi(w)$. By the identity theorem, $\Phi = \Psi$ for $\operatorname{Re} w > 0$ and $\operatorname{Im} w > \alpha$. The quarter disc with the corners $0$, $-R$ and $-iR$ gives in the same way $\int_{-\infty}^0 F(x) \, e^{-wx} \, dx = -\Psi(w)$ for $\operatorname{Re} w < 0$ and $\operatorname{Im} w > \alpha$.

Let $t > \alpha$ and $\varepsilon > 0$, and take $w = \varepsilon + it$ and $w = -\varepsilon + it$. Then
$$ \int_{\mathbb{R}} f(x) \, e^{-\varepsilon |x|} e^{-itx} \, dx = \Psi(\varepsilon + it) - \Psi(-\varepsilon + it) = 2 \int_0^\infty F(-is) \, e^{-ts} \sin(\varepsilon s) \, ds . $$ {#eq:uncp-pw-jump}
Since $|\sin \varepsilon s| \le \varepsilon s$, the right side is at most $2 \varepsilon K \int_0^\infty s \, e^{-(t - \alpha)s} \, ds = \frac{2 \varepsilon K}{(t - \alpha)^2}$. So for $f_\varepsilon(x) = f(x) e^{-\varepsilon|x|}$ we have $\hat f_\varepsilon(\xi) \to 0$ as $\varepsilon \to 0$, for each $\xi > \frac{\alpha}{2\pi}$. On the other hand $f_\varepsilon \to f$ in $L^2(\mathbb{R})$ by dominated convergence, so $\hat f_\varepsilon \to \hat f$ in $L^2(\mathbb{R})$. Convergence in $L^2$ implies convergence in measure (@prop:lsp-modes), so a sequence of them converges almost everywhere (@prop:lsp-riesz-subsequence), so $\hat f = 0$ almost everywhere on $(\frac{\alpha}{2\pi}, \infty)$.

As $\alpha > 2\pi M$ was arbitrary, $\hat f = 0$ almost everywhere on $(M, \infty)$. The same argument for $F(-z)$ covers $(-\infty, -M)$.
:::

By inversion the theorem also holds with the two sides exchanged: $f \in L^2(\mathbb{R})$ is $0$ almost everywhere outside $[-R, R]$ if and only if $\hat f$ extends to an entire function of exponential type $2\pi R$. This is the converse of @prop:uncp-compact-support for $L^2(\mathbb{R})$.

::: example ex:uncp-sinc (The growth of a band-limited function)
The function $f(x) = \frac{\sin \pi x}{\pi x}$ has the transform $\mathbf{1}_{[-1/2, 1/2]}$, so $M = \frac12$ and the type is $\pi$. On the imaginary axis $F(iy) = \frac{\sinh \pi y}{\pi y}$, and
$$ \ln F(iy) = \pi y - \ln(2\pi y) + \ln(1 - e^{-2\pi y}) \qquad (y > 0) . $$
The slope tends to $\pi = 2\pi M$. The function $\frac{\sin 2\pi x}{2\pi x}$ has $M = 1$ and the slope $2\pi$ (@fig:uncp-paley-wiener).
:::

::: figure fig:uncp-paley-wiener {fig=n8-uncp-paley-wiener width=0.95}
Left: $\frac{\sin \pi x}{\pi x}$ and $\frac{\sin 2\pi x}{2\pi x}$ (dashed), with the highest frequencies $M = \frac12$ and $M = 1$. Right: $\ln F(iy)$ for both, with dotted lines of the slopes $2\pi M$ through $0$. At $y = 2$ the values are $3.752$ and $9.342$, below $2\pi$ and $4\pi$.
:::

There is a version for distributions, due to Schwartz. Let $R \ge 0$. A tempered distribution $T$ on $\mathbb{R}$ has its support (@sec:lcvx-distributions) in $[-R, R]$ if and only if $\hat T$ extends to an entire function $F$ with $|F(z)| \le K (1 + |z|)^N e^{2\pi R |\operatorname{Im} z|}$ for some $K$ and $N$. We do not prove it; see [@hormander1983, Theorem 7.3.1].

::: check chk:uncp-paley-wiener
1. Find the smallest type of $\cos^2 \pi z$.
2. Let $f(x) = e^{-\pi x^2}$. Why does it have no band limit?
3. The function $\cos 2\pi x$ extends to an entire function of type $2\pi$. Why does @thm:uncp-paley-wiener not apply to it?
:::
