---
title: Normal and unitary operators
---

A normal $T \in B(\mathcal{H})$ is $T = B + i C$ with the self-adjoint parts $B = \frac12 (T + T^*)$ and $C = \frac{1}{2i} (T - T^*)$, and $T^* T = T T^*$ says exactly that $B C = C B$. Their projection-valued measures combine to one on $\mathbb{C}$.

::: theorem thm:spbd-normal (Spectral theorem for bounded normal operators)
Let $T \in B(\mathcal{H})$ be normal. There is exactly one projection-valued measure $E$ on $\mathbb{C}$ with bounded support such that $T = \int z \, dE(z)$. Its support is $\sigma(T)$, and on $C(\sigma(T))$ the map $f \mapsto \int f \, dE$ is the calculus of @thm:gelf-functional-calculus.
:::

::: proof
Let $E_B$ and $E_C$ be the projection-valued measures of $B$ and $C$, and $K = \sigma(B) \times \sigma(C) \subseteq \mathbb{C}$.

*Commuting projections.* $C$ commutes with $B$, so by part 4 of @thm:spbd-borel-calculus it commutes with each $E_B(\Omega)$. Applied to $C$, the same part shows that $E_B(\Omega)$ commutes with each $E_C(\Omega')$.

*A continuous calculus on $K$.* Partition $\sigma(B)$ and $\sigma(C)$ into Borel sets $\Omega_i$ and $\Omega'_j$ of diameter less than $\delta$, and pick $(s_i, t_j) \in \Omega_i \times \Omega'_j$. The products $P_{ij} = E_B(\Omega_i) E_C(\Omega'_j)$ are orthogonal projections, $P_{ij} P_{kl} = 0$ for $(i, j) \ne (k, l)$, and $\sum_{i, j} P_{ij} = I$. So
$$ \Big\lVert \sum_{i, j} c_{ij} P_{ij} \Big\rVert \le \max_{i, j} |c_{ij}| , $$
since $\lVert \sum c_{ij} P_{ij} x \rVert^2 = \sum |c_{ij}|^2 \lVert P_{ij} x \rVert^2$. For $f \in C(K)$ let $S_\delta(f) = \sum_{i, j} f(s_i, t_j) P_{ij}$. Two such sums for mesh $\delta$ differ from a sum over a common refinement by at most the oscillation of $f$ on sets of diameter $2\delta$, which tends to $0$ by uniform continuity. So $S_\delta(f)$ has a norm limit $\Phi(f)$ as $\delta \to 0$, independent of the choices. On a common partition the sums are added and multiplied entrywise, so $\Phi$ is linear and multiplicative with $\Phi(\overline{f}) = \Phi(f)^*$, $\Phi(1) = I$ and $\lVert \Phi(f) \rVert \le \lVert f \rVert_\infty$. For $f(z) = \operatorname{Re} z$, $S_\delta(f) = \sum_i s_i E_B(\Omega_i) \to B$ by @eq:spbd-riemann, and similarly $\Phi(\operatorname{Im} z) = C$, so $\Phi(z) = T$.

*The measure.* By the remark after @thm:spbd-borel-calculus, $\Phi$ extends to $B_b(K)$ with parts 1 to 3. As in the proof of @thm:spbd-spectral, $E(\Omega) = \Phi(\chi_{\Omega \cap K})$ is a projection-valued measure on $\mathbb{C}$, and $T = \int z \, dE$.

*The support.* Let $z_0 \notin \sigma(T)$, let $r \lVert (T - z_0)^{-1} \rVert < 1$, and let $D$ be the open disc of radius $r$ about $z_0$. For $x$ in the range of $E(D)$, @eq:spbd-pvm-norm gives
$$ \lVert (T - z_0) x \rVert^2 = \int_D |z - z_0|^2 \, d\mu^E_x \le r^2 \lVert x \rVert^2 , $$
so $\lVert x \rVert \le \lVert (T - z_0)^{-1} \rVert \, r \lVert x \rVert$, and $x = 0$. So $E(D) = 0$. Countably many such discs cover the open set $\mathbb{C} \setminus \sigma(T)$, so $E(\mathbb{C} \setminus \sigma(T)) = 0$. That every point of $\sigma(T)$ is in the support follows as in @exr:spbd-support.

*Uniqueness and the continuous calculus.* If $F$ is another such measure, then $\int p \, dF = p(T, T^*)$ for every polynomial $p$ in $z$ and $\overline{z}$, by @prop:spbd-pvm-integral. These polynomials are dense in $C(L)$ for every compact $L \subseteq \mathbb{C}$, since their real parts include all real polynomials in $\operatorname{Re} z$ and $\operatorname{Im} z$ (@thm:sw-stone-weierstrass). So $\mu^F_x = \mu^E_x$ and $F = E$ as in the proof of @thm:spbd-spectral. The same density shows that $f \mapsto \int f \, dE$ and the calculus of @thm:gelf-functional-calculus, which agree on these polynomials and are both bounded, agree on $C(\sigma(T))$.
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
The proof needs $B C = C B$. Two self-adjoint operators that do not commute have projection-valued measures whose values do not commute, the products $P_{ij}$ are not projections, and $B + i C$ is not normal.
:::

::: check chk:spbd-normal
1. For $T = \operatorname{diag}(1, i, i)$ on $\mathbb{C}^3$, find $E(\{i\})$ and the spectral measure of $(1, 1, 1)$.
2. Apply @eq:spbd-fourier-projections with $k = 1$ to $e_1$ and to $e_2$.
:::
