---
title: "Long times: Wiener and RAGE"
---

The spectral type of a vector decides how it moves for long times. Let $A$ be self-adjoint, with the spectral subspaces $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ and $\mathcal{H}_{sc}$ of @thm:spbd-spectral-subspaces, which carry over to unbounded $A$ word for word. Let $\mathcal{H}_c = \mathcal{H}_{ac} \oplus \mathcal{H}_{sc} = \mathcal{H}_{pp}^\perp$, the continuous subspace, so that $x \in \mathcal{H}_c$ exactly when $\mu_x$ has no atoms. All of these subspaces reduce $A$, so $e^{-itA}$ maps each of them into itself. The return amplitude of $x$ is
$$ \langle x, e^{-itA} x \rangle = \int e^{-it\lambda} \, d\mu_x(\lambda) , $$ {#eq:ston-return}
the Fourier transform of $\mu_x$, by @eq:spub-unbounded-norm and polarization. For an eigenvector with $A x = \lambda x$ it is $e^{-it\lambda} \lVert x \rVert^2$, whose modulus never decays. For the Gaussian of @ex:ston-free-gaussian, normalized, it is $(1 + 2\pi i t)^{-1/2}$, whose modulus tends to $0$. In general neither happens, and Wiener's theorem takes the time mean.

::: theorem thm:ston-wiener (Wiener's theorem on atoms)
Let $A$ be self-adjoint and $x \in \mathcal{H}$. Then
$$ \lim_{T \to \infty} \frac1T \int_0^T |\langle x, e^{-itA} x \rangle|^2 \, dt = \sum_{\lambda \in \mathbb{R}} \mu_x(\{ \lambda \})^2 . $$ {#eq:ston-wiener}
In particular $x \in \mathcal{H}_c$ if and only if the time mean tends to $0$.
:::

The sum is over the atoms of $\mu_x$, of which there are at most countably many. The theorem is called **Wiener's theorem on atoms**: it finds the atoms of a measure from its Fourier transform.

::: proof
Write $\mu = \mu_x$, a finite measure. Then
$$ |\langle x, e^{-itA} x \rangle|^2 = \int e^{-it\lambda} \, d\mu(\lambda) \int e^{it\lambda'} \, d\mu(\lambda') = \iint e^{-it(\lambda - \lambda')} \, d\mu(\lambda) \, d\mu(\lambda') . $$
The integrand is bounded and continuous, and $\mu \times \mu$ is finite, so Fubini's theorem (@thm:fub-fubini) on $[0, T] \times \mathbb{R}^2$ gives
$$ \frac1T \int_0^T |\langle x, e^{-itA} x \rangle|^2 \, dt = \iint k_T(\lambda - \lambda') \, d\mu(\lambda) \, d\mu(\lambda') , \qquad k_T(u) = \frac1T \int_0^T e^{-itu} \, dt . $$
Now $|k_T| \le 1$, $k_T(0) = 1$, and for $u \ne 0$, $k_T(u) = (1 - e^{-iTu})/(iTu)$, so $|k_T(u)| \le 2/(T|u|) \to 0$. By dominated convergence (@thm:mct-dominated), the integral tends to $(\mu \times \mu)(\Delta)$, where $\Delta = \{ \lambda = \lambda' \}$ is the diagonal. By Tonelli's theorem (@thm:fub-tonelli), $(\mu \times \mu)(\Delta) = \int \mu(\{ \lambda' \}) \, d\mu(\lambda')$. The function $\mu(\{ \lambda' \})$ vanishes off the countable set of atoms, so the integral is $\sum_\lambda \mu(\{ \lambda \})^2$. This sum vanishes exactly when $\mu_x$ has no atoms.
:::

On $\mathcal{H}_c$ the theorem says that the amplitude is small most of the time. On $\mathcal{H}_{ac}$ more is true.

::: proposition prop:ston-ac-decay (Decay on the absolutely continuous subspace)
Let $x \in \mathcal{H}_{ac}$ and $y \in \mathcal{H}$. Then $\langle y, e^{-itA} x \rangle \to 0$ as $|t| \to \infty$.
:::

The proof, by the Radon-Nikodym theorem (@thm:radn-radon-nikodym) and the Riemann-Lebesgue lemma (@thm:ftr-riemann-lebesgue), is @exr:ston-ac-decay. On $\mathcal{H}_{sc}$ the amplitude itself need not tend to $0$: the Fourier transform of the Cantor measure does not, and only its time mean does.

::: example ex:ston-oscillator-returns (The oscillator returns)
Let $\bar H$ be the oscillator of @prop:spub-oscillator, with the eigenvalues $2\pi(2n + 1)$ and the Hermite functions $e_n$, and let $x = (e_0 + e_1)/\sqrt2$. Then $\mu_x = \frac12 \delta_{2\pi} + \frac12 \delta_{6\pi}$ and
$$ |\langle x, e^{-it\bar H} x \rangle|^2 = \frac14 |e^{-2\pi i t} + e^{-6\pi i t}|^2 = \frac14 |1 + e^{-4\pi i t}|^2 = \cos^2(2\pi t) . $$
Its time mean tends to $\frac12$, which is $\mu_x(\{2\pi\})^2 + \mu_x(\{6\pi\})^2 = \frac14 + \frac14$. The amplitude returns to $1$ at every $t \in \frac12 \mathbb{Z}$, and @exr:ston-oscillator-period shows that every orbit of the oscillator returns at $t = \frac12$, up to the sign. @fig:ston-wiener compares the three cases.
:::

::: figure fig:ston-wiener {fig=n12-ston-wiener width=0.95}
(a) The squared amplitudes $|\langle x, e^{-itA} x \rangle|^2$ on $[0, 3]$: $\cos^2(2\pi t)$ for the oscillator vector of @ex:ston-oscillator-returns, and $(1 + 4\pi^2 t^2)^{-1/2}$ for the normalized Gaussian $2^{1/4} e^{-\pi x^2}$ under $-d^2/dx^2$. (b) Their time means over $[0, T]$ for $0 < T \le 20$, which tend to $\frac12$ and $0$, and the mean for the mixed vector $\frac12(e_0 + e_1) \oplus 2^{-1/4} e^{-\pi x^2}$ for $\bar H \oplus (-d^2/dx^2)$, which tends to $\frac18$.
:::

## The RAGE theorem

A compact operator sees only a finite-dimensional part of the space, up to a small error. In quantum mechanics $\chi_R (1 + H)^{-1}$ is compact for the usual Hamiltonians, where $\chi_R$ is the indicator of the ball of radius $R$, and the RAGE theorem says that a state in $\mathcal{H}_c$ leaves every ball in the time mean, while a state in $\mathcal{H}_{pp}$ stays in a compact set.

::: theorem thm:ston-rage (The RAGE theorem)
Let $A$ be self-adjoint and $K$ compact.

1. For $x \in \mathcal{H}_c$,
$$ \lim_{T \to \infty} \frac1T \int_0^T \lVert K e^{-itA} x \rVert^2 \, dt = 0 . $$ {#eq:ston-rage}
2. For $x \in \mathcal{H}_{pp}$, the orbit $\{ e^{-itA} x : t \in \mathbb{R} \}$ has compact closure.
:::

The theorem is called the **RAGE theorem**, from the initials of Ruelle, Amrein, Georgescu and Enss.

::: proof
*Part 1.* Let $U(t) = e^{-itA}$ and let $P_c$ be the projection onto $\mathcal{H}_c$. First let $y \in \mathcal{H}$. Since $U(t) x \in \mathcal{H}_c$, $\langle y, U(t) x \rangle = \langle P_c y, U(t) x \rangle$. For $v, w \in \mathcal{H}$ and a bounded $B$, the polarization identity
$$ \langle w, B v \rangle = \frac14 \sum_{k = 0}^{3} i^k \langle v + i^k w, B (v + i^k w) \rangle $$
holds, as expanding the right side shows. With $w = P_c y$, $v = x$ and $B = U(t)$, each vector $v_k = x + i^k P_c y$ lies in $\mathcal{H}_c$, and $(\sum_{k} a_k)^2 \le 4 \sum_k a_k^2$ gives
$$ |\langle y, U(t) x \rangle|^2 \le \frac14 \sum_{k = 0}^3 |\langle v_k, U(t) v_k \rangle|^2 . $$
By @thm:ston-wiener each term has time mean tending to $0$, so the time mean of $|\langle y, U(t) x \rangle|^2$ tends to $0$. This is @eq:ston-rage for the operator $K v = \langle y, v \rangle z$ of rank one.

If $K = \sum_{j=1}^m \langle y_j, \cdot \rangle z_j$ has finite rank, then $\lVert K v \rVert^2 \le m \sum_j |\langle y_j, v \rangle|^2 \lVert z_j \rVert^2$, and the case of rank one gives @eq:ston-rage. For a compact $K$ and $\varepsilon > 0$, @prop:fred-finite-rank-limit gives a finite rank $F$ with $\lVert K - F \rVert \le \varepsilon$. Then $\lVert K v \rVert^2 \le 2 \lVert F v \rVert^2 + 2 \varepsilon^2 \lVert v \rVert^2$, so the upper limit of the time mean for $K$ is at most $2 \varepsilon^2 \lVert x \rVert^2$. Since $\varepsilon$ is arbitrary, the limit is $0$.

*Part 2* is @exr:ston-rage-pp.
:::

For the free Laplacian on the line, $(1 + H)^{-1}$ is the multiplier $(1 + 4\pi^2 \xi^2)^{-1}$, the convolution with $\frac12 e^{-|x|}$. So $\chi_R (1 + H)^{-1}$ has the kernel $\frac12 \chi_R(x) e^{-|x - y|}$, with $\iint \frac14 \chi_R(x) e^{-2|x - y|} \, dx \, dy = \frac R2$, and it is a Hilbert-Schmidt operator, hence compact (@prop:cst-hs-compact). This is what makes the theorem apply to particles.

::: example ex:ston-sech-well (A well with one bound state)
Let $H_V = -\frac{d^2}{dx^2} - 2 \operatorname{sech}^2 x$ on $L^2(\mathbb{R})$. The potential is bounded and real, so $H_V$ is self-adjoint on $H^2(\mathbb{R})$ by @prop:sadj-sum-product. Since $\operatorname{sech}'' = \operatorname{sech} - 2 \operatorname{sech}^3$, the function $\psi = \operatorname{sech}(x)/\sqrt2$, of norm $1$, satisfies $H_V \psi = -\psi$. We take as known, from the scattering theory of Chapter 12, that $\mathcal{H}_{pp}$ is spanned by $\psi$ and that $\mathcal{H}_c = \mathcal{H}_{ac}$.

The orbit of $\psi$ is $e^{it} \psi$, so its mass in $[-R, R]$ is the constant $\int_{-R}^R \psi^2 = \tanh R$. For $x \in \mathcal{H}_c$ the mass $\lVert \chi_R e^{-itH_V} x \rVert^2$ tends to $0$ in the time mean. Indeed $H_V + 3 \ge 1$, and the resolvent identity gives $\chi_R (H_V + 3)^{-1} = \chi_R (H + 3)^{-1} (I - V (H_V + 3)^{-1})$ with $H = -\frac{d^2}{dx^2}$, which is compact by the computation above with $e^{-\sqrt3 |x - y|}/(2\sqrt3)$. For $x \in D(H_V) \cap \mathcal{H}_c$, $\chi_R e^{-itH_V} x = \chi_R (H_V + 3)^{-1} e^{-itH_V} (H_V + 3) x$ with $(H_V + 3) x \in \mathcal{H}_c$, so @thm:ston-rage applies, and such $x$ are dense in $\mathcal{H}_c$. @fig:ston-rage shows both kinds of state.
:::

::: figure fig:ston-rage {fig=n12-ston-rage width=0.95}
(a) The density of a scattering state of the well of @ex:ston-sech-well, the packet $e^{-x^2/2 + 2ix}$ with its component along $\psi$ removed, at $t = 0$, $2$ and $4$, and the potential (dashed). (b) The mass in $[-5, 5]$ against $t$: the constant $\tanh 5$ for the bound state $\psi$, and a decay to $0$ for the scattering state, computed by the split step method of @sec:ston-computing.
:::

::: check chk:ston-rage
1. Let $x = \frac{1}{\sqrt3}(e_0 + e_1 + e_2)$ for the oscillator of @ex:ston-oscillator-returns. Find the limit of the time mean in @eq:ston-wiener.
2. Show that @eq:ston-rage fails for $K = I$ and every $x \ne 0$, and explain why this does not contradict @thm:ston-rage.
:::
