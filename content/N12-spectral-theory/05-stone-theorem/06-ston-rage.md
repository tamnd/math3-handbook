---
title: "Long times: Wiener and RAGE"
---

The spectral type of a vector decides how it moves for long times. Let $A$ be self-adjoint, with the spectral subspaces $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ and $\mathcal{H}_{sc}$ of @thm:spbd-spectral-subspaces, which carry over to unbounded $A$ word for word. Let $\mathcal{H}_c = \mathcal{H}_{ac} \oplus \mathcal{H}_{sc} = \mathcal{H}_{pp}^\perp$, the continuous subspace, so that $x \in \mathcal{H}_c$ exactly when $\mu_x$ has no atoms. All of these subspaces reduce $A$, so $e^{-itA}$ maps each of them into itself. The return amplitude of $x$ is
$$ \langle x, e^{-itA} x \rangle = \int e^{-it\lambda} \, d\mu_x(\lambda) , $$ {#eq:ston-return}
the Fourier transform of $\mu_x$, by @eq:spub-unbounded-norm and polarization. For an eigenvector its modulus is constant; for the normalized Gaussian of @ex:ston-free-gaussian it is $|1 + 2\pi i t|^{-1/2} \to 0$. Wiener's theorem takes the time mean.

::: theorem thm:ston-wiener (Wiener's theorem on atoms)
Let $A$ be self-adjoint and $x \in \mathcal{H}$. Then
$$ \lim_{T \to \infty} \frac1T \int_0^T |\langle x, e^{-itA} x \rangle|^2 \, dt = \sum_{\lambda \in \mathbb{R}} \mu_x(\{ \lambda \})^2 . $$ {#eq:ston-wiener}
In particular $x \in \mathcal{H}_c$ if and only if the time mean tends to $0$.
:::

This is **Wiener's theorem on atoms**: the Fourier transform finds the atoms.

::: proof
Write $\mu = \mu_x$, a finite measure. Then
$$ |\langle x, e^{-itA} x \rangle|^2 = \int e^{-it\lambda} \, d\mu(\lambda) \int e^{it\lambda'} \, d\mu(\lambda') = \iint e^{-it(\lambda - \lambda')} \, d\mu(\lambda) \, d\mu(\lambda') . $$
The integrand is bounded and continuous, and $\mu \times \mu$ is finite, so Fubini's theorem (@thm:fub-fubini) on $[0, T] \times \mathbb{R}^2$ gives
$$ \frac1T \int_0^T |\langle x, e^{-itA} x \rangle|^2 \, dt = \iint k_T(\lambda - \lambda') \, d\mu(\lambda) \, d\mu(\lambda') , \qquad k_T(u) = \frac1T \int_0^T e^{-itu} \, dt . $$
Now $|k_T| \le 1$, $k_T(0) = 1$, and for $u \ne 0$, $k_T(u) = (1 - e^{-iTu})/(iTu)$, so $|k_T(u)| \le 2/(T|u|) \to 0$. By dominated convergence (@thm:mct-dominated), the integral tends to $(\mu \times \mu)(\Delta)$, where $\Delta = \{ \lambda = \lambda' \}$ is the diagonal. By Tonelli's theorem (@thm:fub-tonelli), $(\mu \times \mu)(\Delta) = \int \mu(\{ \lambda' \}) \, d\mu(\lambda')$. The function $\mu(\{ \lambda' \})$ vanishes off the countable set of atoms, so the integral is $\sum_\lambda \mu(\{ \lambda \})^2$. This sum vanishes exactly when $\mu_x$ has no atoms.
:::

On $\mathcal{H}_{ac}$ more is true.

::: proposition prop:ston-ac-decay (Decay on the absolutely continuous subspace)
Let $x \in \mathcal{H}_{ac}$ and $y \in \mathcal{H}$. Then $\langle y, e^{-itA} x \rangle \to 0$ as $|t| \to \infty$.
:::

The proof, by the Radon-Nikodym theorem (@thm:radn-radon-nikodym) and the Riemann-Lebesgue lemma (@thm:ftr-riemann-lebesgue), is @exr:ston-ac-decay. On $\mathcal{H}_{sc}$ it can fail, as for the Cantor measure.

::: example ex:ston-oscillator-returns (The oscillator returns)
Let $\bar H$ be the oscillator of @prop:spub-oscillator, with the eigenvalues $2\pi(2n + 1)$ and the Hermite functions $e_n$, and let $x = (e_0 + e_1)/\sqrt2$. Then $\mu_x = \frac12 \delta_{2\pi} + \frac12 \delta_{6\pi}$ and
$$ |\langle x, e^{-it\bar H} x \rangle|^2 = \frac14 |e^{-2\pi i t} + e^{-6\pi i t}|^2 = \frac14 |1 + e^{-4\pi i t}|^2 = \cos^2(2\pi t) . $$
Its time mean tends to $\frac14 + \frac14$, and it returns to $1$ at every $t \in \frac12 \mathbb{Z}$. @fig:ston-wiener compares the three cases.
:::

::: figure fig:ston-wiener {fig=n12-ston-wiener width=0.95}
(a) $|\langle x, e^{-itA} x \rangle|^2$ for the oscillator vector of @ex:ston-oscillator-returns and for the normalized Gaussian under $-d^2/dx^2$. (b) Their time means, which tend to $\frac12$ and $0$, and that of the mixed vector $\frac12(e_0 + e_1) \oplus 2^{-1/4} e^{-\pi x^2}$ under $\bar H \oplus (-d^2/dx^2)$ on $L^2(\mathbb{R}) \oplus L^2(\mathbb{R})$, which tends to $\frac18$.
:::

## The RAGE theorem

For the usual Hamiltonians $\chi_R (1 + H)^{-1}$ is compact, with $\chi_R$ the indicator of the ball of radius $R$. The RAGE theorem, applied on $D(H)$ and extended by density, then says that a state in $\mathcal{H}_c$ leaves every ball in the time mean, while one in $\mathcal{H}_{pp}$ stays in a compact set.

::: theorem thm:ston-rage (The RAGE theorem)
Let $A$ be self-adjoint and $K$ compact.

1. For $x \in \mathcal{H}_c$,
$$ \lim_{T \to \infty} \frac1T \int_0^T \lVert K e^{-itA} x \rVert^2 \, dt = 0 . $$ {#eq:ston-rage}
2. For $x \in \mathcal{H}_{pp}$, the orbit $\{ e^{-itA} x : t \in \mathbb{R} \}$ has compact closure.
:::

The name **RAGE theorem** comes from Ruelle, Amrein, Georgescu and Enss.

::: proof
*Part 1.* Let $U(t) = e^{-itA}$ and let $P_c$ be the projection onto $\mathcal{H}_c$. Let $y \in \mathcal{H}$. Since $U(t) x \in \mathcal{H}_c$, the polarization identity $\langle w, B v \rangle = \frac14 \sum_{k = 0}^{3} i^k \langle v + i^k w, B (v + i^k w) \rangle$ with $w = P_c y$ and $v = x$ gives
$$ |\langle y, U(t) x \rangle|^2 \le \frac14 \sum_{k = 0}^3 |\langle v_k, U(t) v_k \rangle|^2 , \qquad v_k = x + i^k P_c y \in \mathcal{H}_c . $$
By @thm:ston-wiener each term has time mean tending to $0$. This is @eq:ston-rage for $K = \langle y, \cdot \rangle z$ of rank one, and so for finite rank $K = \sum_{j=1}^m \langle y_j, \cdot \rangle z_j$, as $\lVert K v \rVert^2 \le m \sum_j |\langle y_j, v \rangle|^2 \lVert z_j \rVert^2$. For a compact $K$, @prop:fred-finite-rank-limit gives a finite rank $F$ with $\lVert K - F \rVert \le \varepsilon$, and $\lVert K v \rVert^2 \le 2 \lVert F v \rVert^2 + 2 \varepsilon^2 \lVert v \rVert^2$ bounds the upper limit by $2 \varepsilon^2 \lVert x \rVert^2$.

*Part 2* is @exr:ston-rage-pp.
:::

For $H = -d^2/dx^2$, $\chi_R (1 + H)^{-1}$ has the kernel $\frac12 \chi_R(x) e^{-|x - y|}$, whose square has integral $\frac R2$, so it is compact (@prop:cst-hs-compact).

::: example ex:ston-sech-well (A well with one bound state)
Let $H_V = H + V$ on $L^2(\mathbb{R})$, with $H = -\frac{d^2}{dx^2}$ and $V = -2 \operatorname{sech}^2 x$. The potential is bounded and real, so $H_V$ is self-adjoint on $H^2(\mathbb{R})$: by part 3 of @prop:sadj-sum-product, $(H + V)^* = H^* + V = H + V$. Since $\operatorname{sech}'' = \operatorname{sech} - 2 \operatorname{sech}^3$, the function $\psi = \operatorname{sech}(x)/\sqrt2$, of norm $1$, satisfies $H_V \psi = -\psi$. We take two facts from Chapter 12, where $H$ is called $H_0$ and $H_V$ is called $H$: $\mathcal{H}_{pp}$ is spanned by $\psi$ (@prop:scat-sech-bound-state), and $\mathcal{H}_c = \mathcal{H}_{ac}$ (@thm:scat-agmon-kato-kuroda).

The orbit $e^{it} \psi$ keeps the mass $\tanh R$ in $[-R, R]$. For $x \in \mathcal{H}_c$ the mass $\lVert \chi_R e^{-itH_V} x \rVert^2$ tends to $0$ in the time mean: $\chi_R (H_V + 3)^{-1} = \chi_R (H + 3)^{-1} (I - V (H_V + 3)^{-1})$ is compact as above, and for $x \in D(H_V) \cap \mathcal{H}_c$, a dense set, $\chi_R e^{-itH_V} x = \chi_R (H_V + 3)^{-1} e^{-itH_V} (H_V + 3) x$, so @thm:ston-rage applies. Since $\lVert \chi_R e^{-itH_V} (x - x') \rVert \le \lVert x - x' \rVert$, uniform approximation passes the limit to every $x \in \mathcal{H}_c$. @fig:ston-rage shows both kinds of state.
:::

::: figure fig:ston-rage {fig=n12-ston-rage width=0.95}
(a) The density of the packet $e^{-x^2/2 + 2ix}$, with its component along $\psi$ removed and normalized, at $t = 0$, $2$ and $4$, and a quarter of the potential (dashed). (b) The mass in $[-5, 5]$ for $\psi$ and for the packet, computed by the split step method of @sec:ston-computing.
:::

::: check chk:ston-rage
1. Let $x = \frac{1}{\sqrt3}(e_0 + e_1 + e_2)$ for the oscillator of @ex:ston-oscillator-returns. Find the limit of the time mean in @eq:ston-wiener.
2. Show that @eq:ston-rage fails for $K = I$ and every $x \ne 0$, and explain why this does not contradict @thm:ston-rage.
:::
