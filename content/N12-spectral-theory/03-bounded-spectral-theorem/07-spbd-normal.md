---
title: Normal and unitary operators
---

A normal $T \in B(\mathcal{H})$ already has the continuous calculus of @thm:gelf-functional-calculus on $C(\sigma(T))$, where $\sigma(T)$ is a compact subset of $\mathbb{C}$. The remark after @thm:spbd-borel-calculus extends it to bounded Borel functions, and its values on indicators form a projection-valued measure on $\mathbb{C}$.

::: theorem thm:spbd-normal (Spectral theorem for bounded normal operators)
Let $T \in B(\mathcal{H})$ be normal. There is exactly one projection-valued measure $E$ on $\mathbb{C}$ with bounded support such that $T = \int z \, dE(z)$. Its support is $\sigma(T)$, and on $C(\sigma(T))$ the map $f \mapsto \int f \, dE$ is the calculus of @thm:gelf-functional-calculus.
:::

::: proof
*The measure.* Let $K = \sigma(T)$, a compact subset of $\mathbb{C}$. By @thm:gelf-functional-calculus, $f \mapsto f(T)$ is a linear and multiplicative map from $C(K)$ to $B(\mathcal{H})$ with $\overline{f}(T) = f(T)^*$, $1(T) = I$, $\lVert f(T) \rVert = \lVert f \rVert_\infty$ and $u(T) = T$ for $u(z) = z$. By the remark after @thm:spbd-borel-calculus, it extends to $B_b(K)$ with parts 1 to 3. As in the proof of @thm:spbd-spectral, $E(\Omega) = \chi_{\Omega \cap K}(T)$ is a projection-valued measure on $\mathbb{C}$ with $E(\mathbb{C} \setminus K) = 0$, and $\int f \, dE = f(T)$ for every $f \in B_b(K)$. With $f = u$ this gives $T = \int z \, dE$, and for continuous $f$ it shows that $f \mapsto \int f \, dE$ is the calculus of @thm:gelf-functional-calculus on $C(\sigma(T))$.

*The support.* The support of $E$ lies in $K$, since $E(\mathbb{C} \setminus K) = 0$. Let $z_0 \in K$, and suppose that $E(D) = 0$ for an open disc $D$ about $z_0$ of radius $r$. Then $g(z) = (z - z_0)^{-1} \chi_{K \setminus D}(z)$ is a bounded Borel function on $K$, and $(z - z_0) g(z) = \chi_{K \setminus D}(z)$. By part 1, $(T - z_0) g(T) = g(T) (T - z_0) = E(K \setminus D) = I$, so $z_0 \notin \sigma(T)$, a contradiction. So the support is $K$.

*Uniqueness.* If $F$ is another such measure, then $\int p \, dF = p(T, T^*)$ for every polynomial $p$ in $z$ and $\overline{z}$, by @prop:spbd-pvm-integral. These polynomials are dense in $C(L)$ for every compact $L \subseteq \mathbb{C}$, since their real parts include all real polynomials in $\operatorname{Re} z$ and $\operatorname{Im} z$ (@thm:sw-stone-weierstrass). So $\mu^F_x = \mu^E_x$, and $F = E$ as in the proof of @thm:spbd-spectral.
:::

A unitary $U$ is normal with $\sigma(U) \subseteq \mathbb{T}$, since $\lVert U \rVert = \lVert U^{-1} \rVert = 1$. Its measure lives on the circle, and $U^n = \int z^n \, dE$ for all $n \in \mathbb{Z}$, since $U^{-1} = U^* = \int \overline{z} \, dE$. The numbers $c_n = \langle x, U^n x \rangle$ form a positive definite sequence: since $(U^k)^* U^j = U^{j-k}$,
$$ \sum_{j, k = 0}^{N} c_{j-k} z_j \overline{z_k} = \Big\lVert \sum_{j=0}^{N} z_j U^j x \Big\rVert^2 \ge 0 . $$
Writing $z = e^{i\theta}$, $c_n = \int e^{in\theta} \, d\mu_x(\theta)$. So the measure of @thm:ltwo-herglotz for $(c_n)$, with the coefficients $\int e^{-in\theta} \, d\nu$, is the reflection $\nu(\Omega) = \mu_x(-\Omega)$, by the uniqueness in that theorem. For the bilateral shift $(U u)(n) = u(n - 1)$ on $\ell^2(\mathbb{Z})$, $c_n = \langle \delta_0, \delta_n \rangle$ is $1$ for $n = 0$ and $0$ otherwise, so $\mu_{\delta_0}$ is the normalized Lebesgue measure $d\theta / 2\pi$.

::: example ex:spbd-fourier
The Fourier transform $\mathcal{F}$ of N8 is unitary on $L^2(\mathbb{R})$, and $\mathcal{F} e_n = (-i)^n e_n$ for the Hermite basis (@thm:plch-hermite-basis, @cor:plch-eigenvalues). So $\sigma(\mathcal{F}) = \{1, -i, -1, i\}$, and its projection-valued measure has four atoms. The projection $P_k = E(\{(-i)^k\})$ is onto the closed span of the $e_n$ with $n \equiv k \pmod 4$. On $\sigma(\mathcal{F})$, the indicator of $(-i)^k$ is the polynomial $\frac14 \sum_{m=0}^{3} (i^k z)^m$, so
$$ P_k = \frac14 \sum_{m=0}^{3} i^{km} \mathcal{F}^m , \qquad k = 0, 1, 2, 3 . $$ {#eq:spbd-fourier-projections}
For instance $P_0 + P_2 = \frac12 (I + \mathcal{F}^2)$ takes $f$ to its even part, since $\mathcal{F}^2 f(x) = f(-x)$. The spectral measure of $f$ is $\sum_k \lVert P_k f \rVert^2 \delta_{(-i)^k}$, and for the Gaussian $e_0$ it is $\delta_1$ (@fig:spbd-hermite).
:::

::: figure fig:spbd-hermite {fig=n12-spbd-hermite width=0.8}
The four eigenvalues $1, -i, -1, i$ of the Fourier transform on the unit circle, each with the Hermite function $e_0, e_1, e_2, e_3$ in its eigenspace.
:::

::: pitfall
The theorem needs normality. Every operator $\int f \, dE$ is normal, since it commutes with its adjoint $\int \overline{f} \, dE$ by @prop:spbd-pvm-integral. If $B$ and $C$ are self-adjoint, then $T = B + i C$ has $T^* T - T T^* = 2 i (B C - C B)$. So when $B C \ne C B$, $T$ is not normal, and no projection-valued measure gives $T = \int z \, dE$.
:::

::: check chk:spbd-normal
1. For $T = \operatorname{diag}(1, i, i)$ on $\mathbb{C}^3$, find $E(\{i\})$ and the spectral measure of $(1, 1, 1)$.
2. Apply @eq:spbd-fourier-projections with $k = 1$ to $e_1$ and to $e_2$.
:::
