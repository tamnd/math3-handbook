---
title: Solutions
---

## Check yourself

::: answer chk:spbd-opening
1. $A \delta_0 = 2 \delta_0 - \delta_1 - \delta_{-1}$, so $\langle \delta_0, A^2 \delta_0 \rangle = \lVert A \delta_0 \rVert^2 = 4 + 1 + 1 = 6$. The integral is $\int (2 - 2 \cos \theta)^2 \frac{d\theta}{2\pi} = 4 + 4 \cdot \frac12 = 6$, since $\cos \theta$ has mean $0$ and $\cos^2 \theta$ has mean $\frac12$.
2. $U \delta_1 = e^{i\theta}$. Since $|e^{i\theta}|^2 = 1$, $\langle \delta_1, p(A) \delta_1 \rangle = \int p(2 - 2\cos\theta) \frac{d\theta}{2\pi}$, so the measure is the same.
:::

::: answer chk:spbd-borel
1. $\langle x, p(A) x \rangle = p(3) \lVert x \rVert^2 = 4 p(3)$ for every polynomial, so $\mu_x = 4 \delta_3$. In the same way $\mu_{y, x} = \langle y, x \rangle \delta_3$ for every $y$, so $\langle y, f(A) x \rangle = f(3) \langle y, x \rangle$ and $f(A) x = f(3) x$.
2. By part 2 of @thm:spbd-borel-calculus, $\lVert (f - g)(A) x \rVert^2 = \int_N |f - g|^2 \, d\mu_x = 0$ for every $x$.
:::

::: answer chk:spbd-pvm
1. $\mathbb{R}$ is the disjoint union of $\Omega$ and $\mathbb{R} \setminus \Omega$, so $I = E(\Omega) + E(\mathbb{R} \setminus \Omega)$. If $\Omega \subseteq \Omega'$, then $E(\Omega') = E(\Omega) + E(\Omega' \setminus \Omega)$, and $\langle x, E(\Omega' \setminus \Omega) x \rangle = \lVert E(\Omega' \setminus \Omega) x \rVert^2 \ge 0$.
2. $E((-\infty, \lambda])$ is $0$ for $\lambda < 0$, the projection onto $\mathbb{C} e_1$ for $0 \le \lambda < 1$, and $I$ for $\lambda \ge 1$. So the value is $0$, $1$ and $3$ on these three ranges.
:::

::: answer chk:spbd-theorem
1. $\frac1n \in (\frac13, 1]$ for $n = 1, 2$, so $E((\frac13, 1]) = P_1 + P_2$. $\frac1n < \frac1{10}$ for $n \ge 11$, and $0$ adds nothing, so $E([0, \frac1{10}))$ is the projection onto the closed span of the $e_n$ with $n \ge 11$.
2. $E(\mathbb{Q}) = M_{\chi_{\mathbb{Q}}} = 0$, since $\mathbb{Q}$ has Lebesgue measure $0$.
:::

::: answer chk:spbd-multiplication
1. $p(A) x = (p(1), p(2), p(3))$, and by interpolation with polynomials of degree $2$ (the Vandermonde matrix is invertible) every vector of $\mathbb{C}^3$ has this form. $\mu_x = \delta_1 + \delta_2 + \delta_3$.
2. If $A x = \lambda x$, then $p(A) x = p(\lambda) x$, so the cyclic subspace is $\mathbb{C} x$. The vector $e_1 + e_2$ is an eigenvector for the eigenvalue $1$, so its cyclic subspace is $\mathbb{C} (e_1 + e_2)$.
:::

::: answer chk:spbd-types
1. If $A x = \lambda x$, then $\mu_x = \lVert x \rVert^2 \delta_\lambda$, as in @chk:spbd-borel, and this measure is pure point.
2. For $(v, u)$ the spectral measure is $|v_1|^2 \delta_1 + |v_2|^2 \delta_2 + |u(t)|^2 \, dt$. So $\mathcal{H}_{pp} = \mathbb{C}^2 \oplus 0$, $\mathcal{H}_{ac} = 0 \oplus L^2[0, 1]$ and $\mathcal{H}_{sc} = 0$.
:::

::: answer chk:spbd-normal
1. $E(\{i\})$ is the projection onto the span of $e_2$ and $e_3$, and the spectral measure of $(1, 1, 1)$ is $\delta_1 + 2 \delta_i$.
2. $\mathcal{F}^m e_1 = (-i)^m e_1$, so $P_1 e_1 = \frac14 \sum_m i^m (-i)^m e_1 = e_1$. $\mathcal{F}^m e_2 = (-1)^m e_2$, so $P_1 e_2 = \frac14 \sum_m (-i)^m e_2 = 0$.
:::

::: answer chk:spbd-computing
1. $\alpha_1 = \langle x, A x \rangle = \frac13 (1 + 2 + 3) = 2$. Then $A x - 2 x = \frac{1}{\sqrt 3} (-1, 0, 1)$, so $\beta_1 = \sqrt{2/3}$.
2. The cyclic subspace of $(1, 1, 1)$ is spanned by $(1, 1, 0)$ and $(0, 0, 1)$ and has dimension $2$. So $q_1$ and $q_2$ exist and $\beta_2 = 0$: the process breaks down at step $2$.
:::

::: solution exr:spbd-diagonal-matrix
$p(D) x$ has the entries $p(d_j) x_j$, so $\langle x, p(D) x \rangle = \sum_j |x_j|^2 p(d_j)$, and by the uniqueness principle of @sec:spbd-borel, $\mu_x = \sum_j |x_j|^2 \delta_{d_j}$. For $D = \operatorname{diag}(0, 1, 1, 3)$ this is $|x_1|^2 \delta_0 + (|x_2|^2 + |x_3|^2) \delta_1 + |x_4|^2 \delta_3$. So $\mu_x = \frac12 (\delta_1 + \delta_3)$ exactly when $x_1 = 0$, $|x_2|^2 + |x_3|^2 = \frac12$ and $|x_4|^2 = \frac12$. Then $E([1, 2]) = \chi_{[1, 2]}(D) = \operatorname{diag}(0, 1, 1, 0)$ and $E([1, 2]) x = (0, x_2, x_3, 0)$.
:::

::: solution exr:spbd-reflection
For $\lambda \ne \pm 1$, $(R - \lambda)(R + \lambda) = (1 - \lambda^2) I$, so $R - \lambda$ is invertible. If $1 \notin \sigma(R)$, then $R - I$ is invertible and $(R - I)(R + I) = 0$ gives $R = -I$. So $1 \in \sigma(R)$, and in the same way $-1 \in \sigma(R)$. On $\{-1, 1\}$ the indicator of $\{1\}$ equals $\frac12 (1 + t)$, so $E(\{1\}) = \frac12 (I + R)$ and $E(\{-1\}) = \frac12 (I - R)$. For $u = \chi_{[0, 1]}$, $E(\{1\}) u = \frac12 \chi_{[-1, 1]}$ and $E(\{-1\}) u = \frac12 (\chi_{[0, 1]} - \chi_{[-1, 0]})$, both of norm square $\frac12$. So $\mu_u = \frac12 (\delta_1 + \delta_{-1})$.
:::

::: solution exr:spbd-square-root
For $\lambda < 0$, $\lVert (A - \lambda) x \rVert \lVert x \rVert \ge \langle x, (A - \lambda) x \rangle \ge |\lambda| \lVert x \rVert^2$, so $A - \lambda$ is bounded below. Its range is closed, and its orthogonal complement is $\ker (A - \lambda) = 0$. So $\sigma(A) \subseteq [0, \infty)$, and $f(t) = \sqrt t$ is a real bounded Borel function there. By part 1 of @thm:spbd-borel-calculus, $f(A)^* = \overline{f}(A) = f(A)$ and $f(A)^2 = (f^2)(A) = A$, and $\langle x, f(A) x \rangle = \int \sqrt t \, d\mu_x \ge 0$. Since $f$ is continuous, $f(A)$ is the operator of @thm:gelf-functional-calculus, the square root of @prop:gelf-square-root.

For a polynomial $p$, $p(\sqrt A) = (p \circ f)(A)$ by part 1, so the spectral measure $\nu_x$ of $x$ for $\sqrt A$ satisfies $\int p \, d\nu_x = \int p(\sqrt t) \, d\mu_x(t)$. Hence $\nu_x(\Omega) = \mu_x(\{ t : \sqrt t \in \Omega \})$, the image of $\mu_x$ under $t \mapsto \sqrt t$.
:::

::: solution exr:spbd-multiplication-measure
$\langle u, p(M_g) u \rangle = \int_0^1 p(t^2) |u(t)|^2 \, dt$. Put $\lambda = t^2$, $dt = d\lambda / (2 \sqrt \lambda)$. For $u = 1$ the spectral measure has the density $\frac{1}{2 \sqrt \lambda}$ on $(0, 1]$, and for $u(t) = t$ it has the density $\lambda \cdot \frac{1}{2 \sqrt \lambda} = \frac{\sqrt \lambda}{2}$. The map $\Omega \mapsto M_{\chi_\Omega \circ g}$ is a projection-valued measure with $\int \lambda \, dE = M_g$, so by the uniqueness in @thm:spbd-spectral it is the one of $M_g$. So $E([0, \frac14]) = M_{\chi_{[0, 1/4]} \circ g} = M_{\chi_{[0, 1/2]}}$.
:::

::: solution exr:spbd-pvm-integral
Write $\mu^E_{x, y}(\Omega) = \langle x, E(\Omega) y \rangle$, a complex measure. Two representations of a simple function $s$ have a common refinement, a finite partition into Borel sets $\Omega_i$ on each of which $s$ is constant. By finite additivity of $E$, both sums equal $\sum_i s(\Omega_i) E(\Omega_i)$, so $\int s \, dE$ is well defined, and it is linear. With a common partition, $s = \sum a_i \chi_{\Omega_i}$ and $r = \sum b_i \chi_{\Omega_i}$, and $E(\Omega_i) E(\Omega_k) = E(\Omega_i \cap \Omega_k)$ is $0$ for $i \ne k$. So $(\int s \, dE)(\int r \, dE) = \sum a_i b_i E(\Omega_i) = \int s r \, dE$, and $(\int s \, dE)^* = \int \overline{s} \, dE$ since each $E(\Omega_i)$ is self-adjoint. The vectors $E(\Omega_i) x$ are orthogonal, so
$$ \Big\lVert \sum_i a_i E(\Omega_i) x \Big\rVert^2 = \sum_i |a_i|^2 \lVert E(\Omega_i) x \rVert^2 = \int |s|^2 \, d\mu^E_x , $$
and $\lVert \int s \, dE \rVert \le \sup |s|$. Also $\langle x, (\int s \, dE) y \rangle = \sum_i a_i \mu^E_{x, y}(\Omega_i) = \int s \, d\mu^E_{x, y}$.

A bounded Borel $f$ is a uniform limit of simple $s_n$: cut the range of $f$ into squares of side $\frac1n$. Then $\lVert \int s_n \, dE - \int s_m \, dE \rVert \le \sup |s_n - s_m| \to 0$, so the operators converge in norm, and the limit does not depend on the sequence, since two sequences can be interleaved. Every identity above passes to the limit, because both sides are continuous under uniform convergence. The operator is unique, since $\langle x, T y \rangle$ for all $x, y$ determines $T$.
:::

::: solution exr:spbd-support
Part 1. Let $\lambda$ be outside the support, so $E(I) = 0$ for an interval $I = (\lambda - \varepsilon, \lambda + \varepsilon)$. Let $h(t) = (\lambda - t)^{-1}$ off $I$ and $h = 0$ on $I$, so $|h| \le \frac1\varepsilon$. By @prop:spbd-pvm-integral, $(\int h \, dE)(\lambda - A) = \int h(t) (\lambda - t) \, dE = E(\mathbb{R} \setminus I) = I$, and the same on the other side. So $\lambda \notin \sigma(A)$. Conversely, let $\lambda$ be in the support and $I_n = (\lambda - \frac1n, \lambda + \frac1n)$. Then $E(I_n) \ne 0$; pick a unit vector $x_n$ in its range. Then $\mu^E_{x_n}(\mathbb{R} \setminus I_n) = \lVert E(\mathbb{R} \setminus I_n) E(I_n) x_n \rVert^2 = 0$, and by @eq:spbd-pvm-norm
$$ \lVert (A - \lambda) x_n \rVert^2 = \int_{I_n} |t - \lambda|^2 \, d\mu^E_{x_n} \le \frac{1}{n^2} . $$
So $\lambda$ is an approximate eigenvalue and lies in $\sigma(A)$.

Part 2. $\lVert (A - \lambda) x \rVert^2 = \int |t - \lambda|^2 \, d\mu^E_x$ is $0$ exactly when $\mu^E_x(\mathbb{R} \setminus \{\lambda\}) = 0$, that is, when $E(\{\lambda\}) x = x$. So $\ker(A - \lambda)$ is the range of $E(\{\lambda\})$.
:::

::: solution exr:spbd-semicircle
$\int_0^\pi 2 \sin n\theta \sin m\theta \, \frac{d\theta}{\pi} = \delta_{nm}$, so the functions $\sqrt 2 \sin n\theta$ are orthonormal. They are complete: extend $f \in L^2(0, \pi)$ to an odd function on $(-\pi, \pi)$; its Fourier series (@thm:hilb-parseval) has only the terms $\sin n\theta$, $n \ge 1$. So $U$ is unitary. Shifting the index and using $u(0) = 0$,
$$ \sum_n \big( u(n + 1) + u(n - 1) \big) \sin n\theta = \sum_m u(m) \big( \sin (m - 1)\theta + \sin (m + 1)\theta \big) = 2 \cos \theta \sum_m u(m) \sin m\theta , $$
which gives $U A U^{-1} = M_{2 - 2\cos\theta}$. Since $U \delta_1 = \sqrt 2 \sin \theta$,
$$ \langle \delta_1, p(A) \delta_1 \rangle = \int_0^\pi p(2 - 2 \cos \theta) \, \frac{2 \sin^2 \theta \, d\theta}{\pi} = \int_0^4 p(\lambda) \frac{\sqrt{\lambda (4 - \lambda)}}{2\pi} \, d\lambda , $$
with $\lambda = 2 - 2 \cos \theta$, $d\lambda = 2 \sin \theta \, d\theta$ and $\sin \theta = \frac12 \sqrt{\lambda (4 - \lambda)}$. On the side of $A$: $A \delta_1 = 2 \delta_1 - \delta_2$ and $A^2 \delta_1 = 5 \delta_1 - 4 \delta_2 + \delta_3$, so the moments are $1$, $\langle \delta_1, A \delta_1 \rangle = 2$, $\lVert A \delta_1 \rVert^2 = 5$ and $\langle A \delta_1, A^2 \delta_1 \rangle = 10 + 4 = 14$. On the side of the measure, write $\lambda = 2 + s$ with $s = -2 \cos \theta$. Under $2 \sin^2 \theta \, d\theta / \pi$ the moments of $s$ of orders $1, 2, 3$ are $0, 1, 0$, so the moments of $\lambda$ are $1$, $2$, $4 + 1 = 5$ and $8 + 3 \cdot 2 = 14$.
:::

::: solution exr:spbd-arcsine-moments
With $\lambda = 4 \sin^2 \varphi$, $\varphi \in (0, \frac\pi2)$, we get $d\lambda = 8 \sin \varphi \cos \varphi \, d\varphi$ and $\sqrt{\lambda (4 - \lambda)} = 4 \sin \varphi \cos \varphi$, so the density becomes $\frac{2}{\pi} \, d\varphi$. Hence
$$ \int_0^4 \lambda^k \frac{d\lambda}{\pi \sqrt{\lambda (4 - \lambda)}} = \frac{2}{\pi} 4^k \int_0^{\pi/2} \sin^{2k} \varphi \, d\varphi = \frac2\pi 4^k \cdot \frac\pi2 \binom{2k}{k} 4^{-k} = \binom{2k}{k} . $$
For $k = 0$ this says that the total mass is $1$.
:::

::: solution exr:spbd-multiplicity
$p(M_x) 1 = p$, and the polynomials are dense in $C[0, 1]$ in the uniform norm, hence in $L^2[0, 1]$. So $1$ is cyclic. For $A = M_x \oplus M_x$, $p(A)(f, g) = (p f, p g)$ and
$$ \langle (\overline{g}, -\overline{f}), (p f, p g) \rangle = \int_0^1 g p f \, dt - \int_0^1 f p g \, dt = 0 . $$
If $(f, g) \ne 0$, then $(\overline{g}, -\overline{f}) \ne 0$, so the cyclic subspace of $(f, g)$ is not the whole space. Both operators have spectrum $[0, 1]$, and both are purely absolutely continuous, since the spectral measure of $(f, g)$ is $(|f|^2 + |g|^2) \, dt$. A unitary $V$ with $V M_x V^{-1} = A$ would satisfy $p(A) V 1 = V p(M_x) 1$, so $V 1$ would be cyclic for $A$.
:::

::: solution exr:spbd-spectrum-supports
Let $S$ be the closure of the union of the supports. If $E(U) = 0$ for an open $U$, then $\mu_x(U) = \lVert E(U) x \rVert^2 = 0$, so by @prop:spbd-support each support lies in $\sigma(A)$, and $S \subseteq \sigma(A)$. Conversely, let $\lambda \in \sigma(A)$ and $I$ an open interval about $\lambda$. Then $E(I) \ne 0$, so $\mu_x(I) > 0$ for some $x$, and the support of $\mu_x$ meets $I$. So $\lambda \in S$.

Let $\mathcal{H}$ be separable, and take $x = \sum_n x_n$ with the $x_n$ of @lem:spbd-cyclic-decomposition, $\lVert x_n \rVert = 2^{-n}$. The subspaces $\mathcal{H}_{x_n}$ are orthogonal and reduce $A$, so $\mu_x = \sum_n \mu_{x_n}$. If $\mu_x(I) = 0$ for an open $I$, then $E(I) x_n = 0$ for every $n$. Since $E(I)$ commutes with $A$, $E(I) p(A) x_n = p(A) E(I) x_n = 0$, so $E(I)$ vanishes on every $\mathcal{H}_{x_n}$ and $E(I) = 0$. Hence the support of $\mu_x$ is the support of $E$, which is $\sigma(A)$. For the identity on $\mathbb{C}^2$, $p(I) x = p(1) x$, so no vector is cyclic.
:::

::: solution exr:spbd-cantor-singular
$\mu_c(\{a\}) = F(a) - F(a^-) = 0$ since $F$ is continuous. $F$ is constant on each open interval $J$ removed in the construction of the Cantor set $C$, so $\mu_c(J) = 0$, and $\mu_c([0, 1] \setminus C) = 0$ by countable additivity. Since $\mu_c([0, 1]) = F(1) - F(0) = 1$, $\mu_c(C) = 1$. The removed intervals have total length $\sum_{k \ge 1} 2^{k-1} 3^{-k} = 1$, so $C$ has Lebesgue measure $0$. Thus $\mu_c$ is continuous and singular.

For the multiplication by $x$ on $L^2(\mu_c)$, the spectral measure of $u$ is $|u|^2 \mu_c$. It has no atoms and is concentrated on the Lebesgue null set $C$, so every vector lies in $\mathcal{H}_{sc}$. The vector $1$ is cyclic, since the polynomials are dense in $C[0, 1]$ and $C[0, 1]$ is dense in $L^2(\mu_c)$. The argument of @exr:spbd-spectrum-supports then shows that the spectrum is the support of $\mu_1 = \mu_c$. This support is $C$: each point of $C$ lies, for every $k$, in one of the $2^k$ intervals of length $3^{-k}$ of the $k$-th stage, which has mass $2^{-k}$.
:::

::: solution exr:spbd-rank-one
$\langle v, B_c u \rangle = \langle v, x u \rangle + c \langle 1, u \rangle \langle v, 1 \rangle = \langle B_c v, u \rangle$, since $c$ is real; $B_c$ is bounded since $c \langle 1, \cdot \rangle 1$ has rank one. If $B_c u = \lambda u$, then
$$ (\lambda - x) u(x) = c \langle 1, u \rangle . $$
For $\lambda \in [0, 1]$ and $\langle 1, u \rangle \ne 0$ this gives $u = c \langle 1, u \rangle / (\lambda - x)$, which is not in $L^2[0, 1]$. So $\langle 1, u \rangle = 0$, then $(\lambda - x) u = 0$ almost everywhere, and $u = 0$.

For $\lambda \notin [0, 1]$ the same equation shows that every eigenvector is a multiple of $u = 1/(\lambda - x)$, and $u$ is one exactly when $c \langle 1, u \rangle = 1$, that is, $c \log \frac{\lambda}{\lambda - 1} = 1$, which gives $\lambda = 1/(1 - e^{-1/c})$. The function $h(\lambda) = \log \frac{\lambda}{\lambda - 1}$ decreases from $+\infty$ to $0$ on $(1, \infty)$ and from $0$ to $-\infty$ on $(-\infty, 0)$. So for $c > 0$ there is exactly one solution, in $(1, \infty)$, and for $c < 0$ exactly one, in $(-\infty, 0)$.

By @prop:spbd-support, $E(\{\lambda\})$ is the projection onto $\mathbb{C} u$, so $\mu_1(\{\lambda\}) = |\langle u, 1 \rangle|^2 / \lVert u \rVert^2$. Here $\langle u, 1 \rangle = \frac1c$, and $\lVert u \rVert^2 = \int_0^1 \frac{dx}{(\lambda - x)^2} = \frac{1}{\lambda - 1} - \frac{1}{\lambda} = \frac{1}{\lambda (\lambda - 1)}$. So the atom has mass $\lambda (\lambda - 1) / c^2$.
:::

::: solution exr:spbd-normal-parts
$T^* T - T T^* = 2 i (B C - C B)$, so $B C = C B$. Let $K = \sigma(B) \times \sigma(C) \subseteq \mathbb{C}$.

*Commuting projections.* $C$ commutes with $B$, so by part 4 of @thm:spbd-borel-calculus it commutes with each $E_B(\Omega)$. Applied to $C$, the same part shows that $E_B(\Omega)$ commutes with each $E_C(\Omega')$.

*A continuous calculus on $K$.* The products $P_{ij} = E_B(\Omega_i) E_C(\Omega'_j)$ are orthogonal projections, $P_{ij} P_{kl} = 0$ for $(i, j) \ne (k, l)$, and $\sum_{i, j} P_{ij} = I$. So $\lVert \sum_{i, j} c_{ij} P_{ij} \rVert \le \max_{i, j} |c_{ij}|$, since $\lVert \sum c_{ij} P_{ij} x \rVert^2 = \sum |c_{ij}|^2 \lVert P_{ij} x \rVert^2$. For $f \in C(K)$ and mesh $\delta$ let $S_\delta(f) = \sum_{i, j} f(s_i, t_j) P_{ij}$. Two such sums differ from a sum over a common refinement by at most the oscillation of $f$ on sets of diameter $2\delta$, which tends to $0$ by uniform continuity. So $S_\delta(f)$ has a norm limit $\Phi(f)$ as $\delta \to 0$, independent of the choices. On a common partition the sums are added and multiplied entrywise, so $\Phi$ is linear and multiplicative with $\Phi(\overline{f}) = \Phi(f)^*$, $\Phi(1) = I$ and $\lVert \Phi(f) \rVert \le \lVert f \rVert_\infty$. For $f(z) = \operatorname{Re} z$, $S_\delta(f) = \sum_i s_i E_B(\Omega_i) \to B$ by @eq:spbd-riemann, and similarly $\Phi(\operatorname{Im} z) = C$, so $\Phi(z) = T$.

*The measure.* By the remark after @thm:spbd-borel-calculus, $\Phi$ extends to $B_b(K)$ with parts 1 to 3. As in the proof of @thm:spbd-spectral, $E(\Omega) = \Phi(\chi_{\Omega \cap K})$ is a projection-valued measure on $\mathbb{C}$, and $T = \int z \, dE$.

*The support.* Let $z_0 \notin \sigma(T)$, let $r \lVert (T - z_0)^{-1} \rVert < 1$, and let $D$ be the open disc of radius $r$ about $z_0$. For $x$ in the range of $E(D)$, @eq:spbd-pvm-norm gives $\lVert (T - z_0) x \rVert^2 = \int_D |z - z_0|^2 \, d\mu^E_x \le r^2 \lVert x \rVert^2$, so $\lVert x \rVert \le \lVert (T - z_0)^{-1} \rVert \, r \lVert x \rVert$, and $x = 0$. So $E(D) = 0$. Countably many such discs cover $\mathbb{C} \setminus \sigma(T)$, so $E(\mathbb{C} \setminus \sigma(T)) = 0$. The rest of the support and the uniqueness follow as in the proof in @sec:spbd-normal, which uses only the measure $E$.
:::

::: solution exr:spbd-powers
$f_n(t) = t^n$ tends to $\chi_{\{1\}}$ pointwise on $[0, 1]$ with $|f_n| \le 1$, so by part 3 of @thm:spbd-borel-calculus $A^n x \to E(\{1\}) x$ for every $x$. If $1$ is not a limit point of $\sigma(A)$, then $\sigma(A) \setminus \{1\} \subseteq [0, r]$ with $r < 1$, and @eq:spbd-pvm-norm gives $\lVert A^n - E(\{1\}) \rVert \le r^n$. If $1$ is a limit point, then for each $n$ there is $\lambda \in \sigma(A)$, $\lambda \ne 1$, with $\lambda^n > \frac12$, and an open interval $I \ni \lambda$ not containing $1$ with $t^n > \frac12$ on $I$. Since $E(I) \ne 0$ (@prop:spbd-support), a unit vector $x$ in its range has $\lVert (A^n - E(\{1\})) x \rVert^2 = \int_I t^{2n} \, d\mu_x \ge \frac14$. So the convergence is not in norm. For $M_x$, $E(\{1\}) = 0$: $M_x^n \to 0$ strongly, while $\lVert M_x^n \rVert = 1$. For a projection $P$, $P^n = P = E(\{1\})$.
:::

::: solution exr:spbd-von-neumann
$F(\{1\})$ is the projection onto $\ker(V - 1)$, by the argument of part 2 of @prop:spbd-support for the normal operator $V$, and this kernel is $0$ because $1 - V$ is injective. For $z = e^{i\theta}$, $0 < \theta < 2\pi$, $h(z) = i (1 + z)/(1 - z) = -\cot \frac\theta2$, so $h$ is a homeomorphism of $\mathbb{T} \setminus \{1\}$ onto $\mathbb{R}$. Preimages of disjoint Borel sets under $h$ are disjoint Borel sets, so $E$ inherits @eq:spbd-pvm from $F$, and $E(\mathbb{R}) = F(\mathbb{T} \setminus \{1\}) = I - F(\{1\}) = I$.

Let $x \in D(A)$, so $x = (1 - V) y$ and $A x = i (1 + V) y$. By @prop:spbd-pvm-integral,
$$ \langle x, A x \rangle = \int \overline{(1 - z)} \, i (1 + z) \, d\mu^F_y = \int |1 - z|^2 h(z) \, d\mu^F_y , $$
and $d\mu^F_x = |1 - z|^2 \, d\mu^F_y$ by @eq:spbd-pvm-norm applied to $\chi_\Omega (1 - z)$. So $\langle x, A x \rangle = \int h \, d\mu^F_x = \int \lambda \, d\mu^E_x$, since $\mu^E_x$ is the image of $\mu^F_x$ under $h$. The integral converges absolutely, since $|1 - z|^2 |h(z)| = |1 - z| |1 + z| \le 2$.
:::

::: solution exr:spbd-riesz-monotone
For each $x$, $\langle x, S_n x \rangle$ decreases and is $\ge 0$, so it converges. For $m \ge n$ let $D = S_n - S_m$, so $0 \le D \le S_1$. The Cauchy-Schwarz inequality for the form $\langle u, D v \rangle$ gives
$$ \lVert D x \rVert^4 = \langle D x, D x \rangle^2 \le \langle x, D x \rangle \langle D x, D^2 x \rangle \le \langle x, D x \rangle \lVert S_1 \rVert^3 \lVert x \rVert^2 , $$
which tends to $0$. So $S_n x$ is a Cauchy sequence and $S_n$ converges strongly.

The polynomials $p_n$ decrease on $\sigma(A)$ and are $\ge 0$ there, so $p_n(A)$ decreases and is $\ge 0$ by @thm:gelf-functional-calculus, and $E(t)$ exists. By part 3 of @thm:spbd-borel-calculus, $p_n(A) \to \chi_{(-\infty, t]}(A)$ strongly. So $E(t) = E((-\infty, t])$ for the projection-valued measure $E$ of $A$: it is a projection and does not depend on the choice. It increases in $t$, and it is continuous from the right since $E((t, t_k]) x \to 0$ for $t_k \downarrow t$, by @eq:spbd-pvm. For a partition $t_0 < \dots < t_m$ with $t_0 < \min \sigma(A)$, $t_m \ge \max \sigma(A)$ and $\lambda_j \in [t_{j-1}, t_j]$, put $s = \sum_j \lambda_j \chi_{(t_{j-1}, t_j]}$. Then $\sum_j \lambda_j (E(t_j) - E(t_{j-1})) = \int s \, dE$, and by @eq:spbd-pvm-norm
$$ \Big\lVert A - \int s \, dE \Big\rVert \le \sup_{\sigma(A)} |\lambda - s(\lambda)| \le \max_j (t_j - t_{j-1}) . $$
Riesz avoided measures: if $p_n \downarrow f$ and $q_m \downarrow g$ on $\sigma(A)$ with $f \le g$, then by Dini's theorem $p_n \le q_m + \varepsilon$ on $\sigma(A)$ for large $n$, so $\lim p_n(A) \le \lim q_m(A)$. This gives independence and monotonicity directly, and $E(t)^2 = E(t)$ from $p_n^2 \downarrow \chi_{(-\infty, t]}$.
:::

::: solution exr:spbd-moments-compute
Expanding $A^k = (-1)^k S^{-k} (1 - S)^{2k}$ as in @sec:spbd-computing gives $v_k(j) = (-1)^j \binom{2k}{k + j}$, so $v_k(0) = \binom{2k}{k}$. The vector $v_k$ vanishes for $|j| > k$, so the window $\{-31, \dots, 31\}$ changes nothing for $k \le 30$, and the largest entry $\binom{60}{30} \approx 1.18 \cdot 10^{17}$ fits in 64-bit integers. The integer computation is the one of @alg:spbd-moments.

The floating point vector is first wrong at $k = 29$, at the sites $\pm 3$ and $\pm 5$. For $k \le 28$ the inputs $v_{k-1}(j)$ are integers of absolute value at most $\binom{54}{27} < 2^{51}$. In whatever order the step forms $2 v(j) - v(j - 1) - v(j + 1)$, every partial result is an integer of absolute value at most $4 \cdot 2^{51} = 2^{53}$, and such integers are doubles, so each operation is exact. At $k = 29$ the inputs are still exact, but $\binom{58}{26}$ is odd with $55$ bits and $\binom{58}{24}$ is odd with $54$ bits. No double equals them, so every order of the additions gives a wrong value. The center $\binom{58}{29}$ has $51$ significant bits and stays right; at $k = 30$ the center depends on the order, because a partial sum can exceed $2^{53}$ and be rounded. In the order $(2 v(0) - v(-1)) - v(1)$ it comes out $16$ too small.
:::

::: solution exr:spbd-lean-real-spectrum
`H →L[ℂ] H` is a C*-algebra in Mathlib, by an instance in the file `Mathlib.Analysis.CStarAlgebra.ContinuousLinearMap`, so the lemma applies to it directly. Taking imaginary parts of $z = \operatorname{Re} z$ gives $\operatorname{Im} z = 0$.

```lean
import Mathlib.Analysis.CStarAlgebra.Spectrum
import Mathlib.Analysis.CStarAlgebra.ContinuousLinearMap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- A point of the spectrum of a self-adjoint operator equals its real part. -/
theorem spectrum_eq_re_of_selfAdjoint {A : H →L[ℂ] H} (hA : IsSelfAdjoint A) {z : ℂ}
    (hz : z ∈ spectrum ℂ A) : z = (z.re : ℂ) :=
  hA.mem_spectrum_eq_re hz

/-- So its imaginary part is zero. -/
theorem spectrum_im_eq_zero_of_selfAdjoint {A : H →L[ℂ] H} (hA : IsSelfAdjoint A) {z : ℂ}
    (hz : z ∈ spectrum ℂ A) : z.im = 0 := by
  have h := congrArg Complex.im (hA.mem_spectrum_eq_re hz)
  simpa using h
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
