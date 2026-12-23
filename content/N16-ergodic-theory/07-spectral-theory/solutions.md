---
title: Solutions
---

## Check yourself

::: answer chk:kpm-opening
1. We have $s_{k+n}s_k = (-1)^n$, so $\gamma(n) = (-1)^n$. The measure is the point mass at $\frac12$.
2. The numbers $8, \dots, 15$ have $1, 2, 2, 3, 2, 3, 3, 4$ ones in base $2$. The terms are $-1, 1, 1, -1, 1, -1, -1, 1$.
3. No. Take blocks of equal terms whose lengths are $1, 2, 3, \dots$ and whose signs alternate. The share of the places with $s_{k+1} \ne s_k$ tends to $0$, so $\gamma(1) = 1$.
:::

::: answer chk:kpm-koopman
1. Because $\frac34 = -\frac14$ in $\mathbb{T}$. The map $\varphi(x) = -x$ is an isomorphism.
2. No. Both have the eigenvalues $1, i, -1, -i$. For the circle the eigenfunctions of the eigenvalue $1$ include all $e_{4k}$, so the space has infinite dimension. On four points it has the dimension $1$.
3. The first is, since $W U_S W^{-1}$ is unitary if $U_S$ is. For standard spaces $T$ is invertible modulo null sets exactly if $U_T$ is unitary (@prop:mps-koopman), so there the second is a spectral property too. In general it is not: the example after @prop:mps-koopman has a constant map with $U_T = 1$.
:::

::: answer chk:kpm-herglotz
1. The point mass $\delta_0$.
2. For each measure $\lvert \hat\sigma(n) \rvert \le \int 1 \, d\sigma = \hat\sigma(0)$.
3. Since $U^nf = e_{2^n} + e_{2^{n+1}}$, the coefficients are $2$ for $n = 0$, $1$ for $n = \pm 1$ and $0$ for the rest. So $\sigma_f$ has the density $2 + 2 \cos 2\pi x = \lvert 1 + e_1(x) \rvert^2$.
:::

::: answer chk:kpm-cyclic
1. Take $f = (1, 1)$. Then $f$ and $Uf = (1, -1)$ span $\mathbb{C}^2$. We have $\langle U^nf, f \rangle = 1 + (-1)^n$, so $\sigma_f = \delta_0 + \delta_{1/2}$.
2. No, $Z(f)$ is the line through $f$. In the theorem $\sigma_{f_1}$ and $\sigma_{f_2}$ have the null sets of $\delta_0$, and the other vectors are $0$.
3. In the dense sequence $d_1, d_2, \dots$, for the vectors of maximal type and for the proof that the sum fills $H$.
:::

::: answer chk:kpm-dictionary
1. It is one point mass of the mass $1$. By @thm:kpm-wiener the squares of the masses of the atoms have the sum $1$. These masses have a sum of at most $\hat\sigma(0) = 1$. If $p_j \le 1$ and $\sum p_j \le 1 = \sum p_j^2$, then one $p_j$ is $1$ and the others are $0$.
2. $P_0f$ is the mean of $f$ over the four translates by $\frac j4$, which is $\frac14$ everywhere. So $\sigma_f(\{0\}) = \frac1{16} = \big( \int f \, dm \big)^2$.
3. Question 2 shows it. The equation holds for that $f$, but the rotation by $\frac14$ is not ergodic.
:::

::: answer chk:kpm-discrete
1. The eigenfunctions of $T^{-1}$ are those of $T$, and the eigenvalues are the inverses. So $T^{-1}$ has discrete spectrum. Since $\Lambda$ is a group, both have the same eigenvalues. $T^{-1}$ is defined modulo null sets, because $T$ is isomorphic to a rotation.
2. The eigenvalues are the $q$-th roots of unity. A homomorphism is given by its value at $e^{2\pi i/q}$, which is a $q$-th root of unity. So $G_\Lambda$ is cyclic of order $q$, and $a$ is a generator.
3. For the separable space $L^2(\mu)$, for the sets $B_n$ that separate the points, and in @lem:mps-inverse.
:::

::: answer chk:kpm-kronecker
1. A system of one point: the cat map is weakly mixing, so $\mathcal{K}$ has only sets of measure $0$ or $1$.
2. The rotation. For a function $g$ on the torus with the integral $0$ the measure of $f(x, y) = e_k(x)g(y)$ has the coefficients $e^{2\pi i nk\alpha} \hat\sigma_g(n)$. It is $\sigma_g$, moved by $k\alpha$, and has no atoms. So the eigenfunctions are functions of $x$ only.
3. Each function is an eigenfunction with the eigenvalue $1$. So $H_d = L^2(\mu)$ and $\mathcal{K} = \mathcal{B}$.
:::

::: answer chk:kpm-lebesgue
1. We may take $\sigma_{f_n} = m$ for all $n$. By the uniqueness of the classes [@queffelec2010] each other choice gives measures with the same null sets as $m$.
2. Yes. The functions $f_j$ and $Uf_j$ together play the role of the $f_j$ for $U^2$.
3. The greatest common divisor is the same for $k$, $Bk$ and $B^{-1}k$. So the set is a union of orbits. The proof of @thm:kpm-lebesgue uses this.
:::

::: answer chk:kpm-morse
1. $\gamma(18) = \gamma(9) = \frac16$ and $\gamma(19) = -\frac12 \big( \gamma(9) + \gamma(10) \big) = -\frac1{12}$.
2. $I_4(x) = 4 \sin^2(\pi x) \sin^2(2\pi x)$, so $I_4(\frac12) = 0$ and $I_4(\frac13) = \frac94$.
3. The sum has $N$ terms of modulus $1$, so $I_N(x) \le \frac{N^2}{N}$. It is $N$ exactly if all terms $s_ke^{-2\pi i kx}$ are equal. For $N \ge 2$ and $s_k = \pm 1$ this means $x = 0$ with a constant sequence, or $x = \frac12$ with alternating signs.
:::

## Solutions

::: solution exr:kpm-three-points
The function $U^nf$ is the indicator of $-n$. So $\langle U^nf, f \rangle$ is $\frac13$ if $3$ divides $n$, and $0$ if not. The measure is
$$ \sigma_f = \tfrac19 \big( \delta_0 + \delta_{1/3} + \delta_{2/3} \big) , $$
because $1 + e^{2\pi i n/3} + e^{4\pi i n/3}$ is $3$ or $0$ in these cases.
:::

::: solution exr:kpm-mass
The mass is $\hat\sigma_f(0) = \langle f, f \rangle = \lVert f \rVert^2$. A measure is $0$ exactly if its mass is $0$, and this means $f = 0$ in $L^2(\mu)$.
:::

::: solution exr:kpm-half
They are $e^{2\pi i n/2} = (-1)^n$, and $\frac12(1 + (-1)^n)$, which is $1$ for even $n$ and $0$ for odd $n$.
:::

::: solution exr:kpm-geometric
The sum of the numbers is finite, so the density is $\sum_n 2^{-\lvert n \rvert} e^{-2\pi i nx}$. As in @eq:kpm-markov-density it equals
$$ \frac{1 - \frac14}{1 - \cos 2\pi x + \frac14} = \frac{3}{5 - 4\cos 2\pi x} . $$
The least value is $\frac13$ at $x = \frac12$, and the greatest is $3$ at $x = 0$.
:::

::: solution exr:kpm-two-functions
We expand $\langle U^n(f \pm g), f \pm g \rangle = \langle U^nf, f \rangle + \langle U^ng, g \rangle \pm \big( \langle U^nf, g \rangle + \langle U^ng, f \rangle \big)$. The sum of the two equations gives the first claim for all coefficients, and by @thm:kpm-herglotz for the measures. If $Z(f) \perp Z(g)$, the last bracket is $0$, which gives the second claim.

Let $T$ be the cat map, $f = e_k$ with $k \ne 0$ and $g = Uf$. Then $f \perp g$ and $\sigma_f = \sigma_g = m$. By @exr:kpm-shifted $\sigma_{f+g}$ has the density $\lvert 1 + e_1 \rvert^2 = 2 + 2\cos 2\pi x$, and this is not $2m$.
:::

::: solution exr:kpm-shifted
For $n \ge 0$ we have $\langle U^nUf, Uf \rangle = \langle UU^nf, Uf \rangle = \langle U^nf, f \rangle$. So the coefficients agree. Let $a(n) = \hat\sigma_f(n)$. As $\langle U^jf, U^kf \rangle = a(j - k)$,
$$ \langle U^n(f + Uf), f + Uf \rangle = 2a(n) + a(n + 1) + a(n - 1) = \int e_n \big( 2 + e_1 + \overline{e_1} \big) \, d\sigma_f . $$
The density is $2 + 2\cos 2\pi x = \lvert 1 + e_1(x) \rvert^2$.
:::

::: solution exr:kpm-two-atoms
We have $\lvert \hat\sigma(n) \rvert^2 = \lvert pe^{2\pi i na} + qe^{2\pi i nb} \rvert^2 = p^2 + q^2 + 2pq \cos 2\pi n(a - b)$. Let $z = e^{2\pi i(a - b)} \ne 1$. The mean of the cosines is the real part of $\frac1N \sum_{n<N} z^n = \frac{1 - z^N}{N(1 - z)}$. Since $\lvert 1 - z \rvert = 2 \lvert \sin \pi(a - b) \rvert$, the mean of $\lvert \hat\sigma(n) \rvert^2$ differs from $p^2 + q^2$ by at most
$$ \frac{2pq}{N \lvert \sin \pi(a - b) \rvert} . $$
:::

::: solution exr:kpm-two-rotations
If $\beta = \alpha$, the identity is an isomorphism, and if $\beta = -\alpha$, the map $x \mapsto -x$ is one. Now let the rotations be isomorphic modulo null sets. By @prop:kpm-spectral-properties they have the same eigenvalues, so $\{ n\alpha \bmod 1 \} = \{ n\beta \bmod 1 \}$ with $n \in \mathbb{Z}$. Hence there are integers $k$ and $l$ with $\beta = k\alpha$ and $\alpha = l\beta$ modulo $1$. Then $(kl - 1)\alpha$ is an integer. As $\alpha$ is irrational, $kl = 1$, and $k = 1$ or $k = -1$.
:::

::: solution exr:kpm-morse-limit
By @eq:kpm-morse-rules $\gamma(2^k) = \gamma(1) = -\frac13$ for each $k$. In the same way $\gamma(5 \cdot 2^k) = \gamma(5) = -\frac12 \big( \gamma(2) + \gamma(3) \big) = 0$.
:::

::: solution exr:kpm-riemann-lebesgue
1. Let $\rho$ be the density and $\varepsilon > 0$. Continuous functions are dense in $L^1(\mathbb{T})$ (@thm:rmk-cc-dense), and trigonometric polynomials are uniformly dense in $C(\mathbb{T})$ (@cor:sw-trigonometric). So there is a trigonometric polynomial $p$ with $\int \lvert \rho - p \rvert \, dm \le \varepsilon$. For large $\lvert n \rvert$ the integral of $e_np$ is $0$, so $\lvert \hat\sigma(n) \rvert \le \int \lvert \rho - p \rvert \, dm \le \varepsilon$.
2. Let $h \in L^2_0(\mu)$. Then $\sigma_h \ll \sigma_f \ll m$, because $f$ has maximal type. By @thm:radn-radon-nikodym $\sigma_h$ has a density, and by part 1 its coefficients tend to $0$. By part 4 of @prop:kpm-dictionary $T$ is mixing.
:::

::: solution exr:kpm-multiplicative
Let the systems be $(X, \mathcal{B}, \mu, T)$ and $(Y, \mathcal{C}, \nu, S)$.

*Sets.* The function $u = W1$ satisfies $u \cdot Wg = Wg$ for all bounded $g$. The functions $Wg$ are all bounded functions, so $u = 1$. For $C \in \mathcal{C}$ the function $h = W1_C$ satisfies $h^2 = h$, so $h = 1_{\Phi(C)}$ for a set $\Phi(C) \in \mathcal{B}$. Also $\mu(\Phi(C)) = \langle W1_C, W1 \rangle = \nu(C)$. The rule for products gives $\Phi(C \cap C') = \Phi(C) \cap \Phi(C')$ up to null sets.

*A map of points.* Let $C_1, C_2, \dots$ be Borel sets that separate the points of $Y$. Let $\kappa(y) = (1_{C_i}(y))_i$ and $\psi(x) = (1_{\Phi(C_i)}(x))_i$, with values in $\{0, 1\}^{\mathbb{N}}$. The measures $\kappa_*\nu$ and $\psi_*\mu$ agree on the sets $\{ z : z_i = 1 \text{ for } i \in F \}$ with finite $F$, by the first step. These sets form a π-system that generates the Borel sets, so $\kappa_*\nu = \psi_*\mu$. The map $\kappa$ is one-to-one. By @lem:mps-inverse there is a Borel set $Y_1$ of measure $1$ such that $\kappa(Y_1)$ is a Borel set and $\kappa^{-1}$ is measurable on it. Let $\varphi = \kappa^{-1} \circ \psi$ on $\psi^{-1}(\kappa(Y_1))$, a set of measure $1$. Then $\varphi_*\mu = \nu$, and $1_{C_i} \circ \varphi = W1_{C_i}$ almost everywhere for each $i$.

*$Wg = g \circ \varphi$ for all $g \in L^2(\nu)$.* This holds for products of the $1_{C_i}$, so for the indicators of the finite intersections of the $C_i$. These sets form a π-system. The sets whose indicators satisfy the equation form a λ-system, by linearity and limits. So the equation holds for all sets of the σ-algebra that the $C_i$ generate (@thm:salg-pi-lambda). On $Y_1$ this σ-algebra has all Borel sets, because $\kappa^{-1}$ is measurable. So the equation holds for all indicators, and by linearity and continuity for all $g$.

*The maps commute.* We have $1_{C_i} \circ \varphi \circ T = U_TW1_{C_i} = WU_S1_{C_i} = 1_{C_i} \circ S \circ \varphi$ almost everywhere for all $i$. The $C_i$ separate points, so $\varphi \circ T = S \circ \varphi$ almost everywhere.

*One-to-one.* The same construction for $W^{-1}$ gives $\varphi'$ with $W^{-1}f = f \circ \varphi'$. Then $f = WW^{-1}f = f \circ \varphi' \circ \varphi$ almost everywhere for each $f \in L^2(\mu)$. With indicators of sets that separate the points of $X$ this gives $\varphi'(\varphi(x)) = x$ for almost every $x$.

*The end.* Let $X_0$ be the set of the $x$ such that for all $n \ge 0$ both equations $\varphi(T^{n+1}x) = S\varphi(T^nx)$ and $\varphi'(\varphi(T^nx)) = T^nx$ hold. It has a Borel subset $X_0'$ of measure $1$, and $\varphi$ is one-to-one on it. Choose $X_1 \subseteq X_0'$ by @lem:mps-inverse and let $X_2 = \bigcap_{n \ge 0} T^{-n}X_1$. As in the proof of @thm:kpm-halmos-von-neumann, $\varphi : X_2 \to \varphi(X_2)$ is an isomorphism modulo null sets.
:::

::: solution exr:kpm-odometer
For $k \ge 0$ and $0 \le j < 2^k$ let $u_{j,k}(x) = e^{2\pi i j r_k(x)/2^k}$, where $r_k(x) = x_0 + 2x_1 + \dots + 2^{k-1}x_{k-1}$. Since $r_k(\tau(x)) \equiv r_k(x) + 1$ modulo $2^k$, we have $u_{j,k} \circ \tau = e^{2\pi i j/2^k}u_{j,k}$. So each root of unity of an order $2^k$ is an eigenvalue. For fixed $k$ the $2^k$ functions have different eigenvalues, so they are independent. They span the space of all functions of the first $k$ digits, which has the dimension $2^k$. These spaces together are dense in $L^2(m)$, so $\tau$ has discrete spectrum. An eigenfunction with another eigenvalue would be orthogonal to all $u_{j,k}$, so there is none.
:::

::: solution exr:kpm-factor
Let $\varphi : X \to Y$ be a factor map from $T$ to $S$, and let $T$ have discrete spectrum. The map $Vg = g \circ \varphi$ is an isometry of $L^2(\nu)$ onto a closed subspace $M$ of $L^2(\mu)$ with $U_TV = VU_S$. Let $f = Vg$. By @thm:bkh-von-neumann $P_af$ is the limit of $\frac1N \sum_{n<N} e^{-2\pi i na}U_T^nf$, and all these means lie in $M$. So $P_af \in M$, and $P_af = Vg_a$ with $U_Sg_a = e^{2\pi i a}g_a$.

Since $T$ has discrete spectrum, $f$ is the sum of the $P_af$ over the countably many $a$ with $P_af \ne 0$. We apply $V^{-1}$ and see that $g$ is the sum of the $g_a$. So the eigenfunctions of $S$ span a dense subspace. We did not use that $T$ is ergodic.
:::

::: solution exr:kpm-splitting
We use $\sigma_f(\{a\}) = \lVert P_af \rVert^2$ from @prop:kpm-dictionary.

*1 gives 2.* Let $f \in H_c$. Then $P_af \in H_d$, so $\lVert P_af \rVert^2 = \langle P_af, f \rangle = 0$ for each $a$.

*2 gives 1.* Let $h$ be an eigenfunction with the eigenvalue $e^{2\pi i a}$. Then $\langle f, h \rangle = \langle P_af, h \rangle = 0$, because $P_af = 0$. So $f$ is orthogonal to $H_d$.

*3 gives 2.* With $g = f$ we get $\hat\sigma_f(n) \to 0$ in density. The numbers are bounded, so by @lem:wmx-density-one the means of $\lvert \hat\sigma_f(n) \rvert^2$ tend to $0$. By @thm:kpm-wiener there are no atoms.

*2 gives 3.* Let $M$ be the set of the $g$ with $\frac1N \sum_{n<N} \lvert \langle U^nf, g \rangle \rvert \to 0$. By @lem:wmx-density-one this is the same as convergence to $0$ in density. $M$ is a linear subspace, and it is closed because $\lvert \langle U^nf, g - g' \rangle \rvert \le \lVert f \rVert \lVert g - g' \rVert$. By @thm:kpm-wiener and the lemma $f \in M$. For $k \ge 0$ and $n \ge k$ we have $\langle U^nf, U^kf \rangle = \langle U^{n-k}f, f \rangle$, so $U^kf \in M$. If $g$ is orthogonal to all $U^nf$ with $n \ge 0$, then $g \in M$ too. So $M$ contains the closed span of the $U^kf$ and its orthogonal complement, and $M = L^2(\mu)$.
:::

::: solution exr:kpm-wiener-wintner
1. We write $1 + a_j\cos 2\pi n_jx = 1 + \frac{a_j}2(e_{n_j} + e_{-n_j})$ and multiply. The density is the sum of the terms $\prod_{j \le J} (\frac{a_j}2)^{\lvert \varepsilon_j \rvert} \, e_n$ over all $\varepsilon \in \{-1, 0, 1\}^J$, with $n = \sum \varepsilon_j3^j$. Different $\varepsilon$ give different $n$: let $j$ be the first place at which two of them differ. Then the two sums differ modulo $3^{j+1}$. So $\hat\sigma_J(n) = \prod_j (\frac{a_j}2)^{\lvert \varepsilon_j \rvert}$ if $n = \sum_{j \le J} \varepsilon_j3^j$, and it is $0$ for all other $n$. In particular the mass is $1$. For fixed $n$ the coefficient does not change from some $J$ on. The limits form a positive definite list, so they are the coefficients of a measure $\sigma$ by @thm:kpm-herglotz. As in @prop:kpm-periodogram the measures $\sigma_J$ converge weakly to $\sigma$.
2. If $\hat\sigma(n) \ne 0$ and $J$ is the last place with $\varepsilon_J \ne 0$, then $\lvert \hat\sigma(n) \rvert \le \frac{\lvert a_J \rvert}2$ and $\lvert n \rvert \le 3^{J+1}$. For $\lvert n \rvert \to \infty$ we have $J \to \infty$, so $\hat\sigma(n) \to 0$. By @thm:kpm-wiener $\sigma$ has no atoms.
3. Let $u_j(x) = \cos 2\pi n_jx$. For $j \ne k$ part 1 gives $\int u_j \, d\sigma = \frac{a_j}2$ and $\int u_ju_k \, d\sigma = \frac{a_ja_k}4$. So the functions $v_j = u_j - \frac{a_j}2$ are pairwise orthogonal in $L^2(\sigma)$, with norms at most $1$. The $u_j$ are pairwise orthogonal in $L^2(m)$, with norms at most $1$.

   We may assume $a_1 \ne 0$: else start all sums at the first $j$ with $a_j \ne 0$. Let $A_j = a_1^2 + \dots + a_j^2$ and $c_j = \frac{a_j}{A_j}$. Then $\sum c_j^2 < \infty$, because $c_j^2 \le \frac1{A_{j-1}} - \frac1{A_j}$ for $j \ge 2$. But $\sum c_ja_j = \infty$: for each $i$ the terms $\frac{a_j^2}{A_j}$ with $i < j \le J$ have at least the sum $\frac{A_J - A_i}{A_J}$, which tends to $1$.

   So $\sum c_ju_j$ converges in $L^2(m)$ and $\sum c_jv_j$ converges in $L^2(\sigma)$. There are $J_1 < J_2 < \cdots$ such that the partial sums up to $J_i$ of the first series converge almost everywhere for $m$, and those of the second almost everywhere for $\sigma$. Let $B$ be the set of the points where the first partial sums converge, so $m(\mathbb{T} \setminus B) = 0$. The difference of the two partial sums is $\frac12 \sum_{j \le J_i} c_ja_j \to \infty$. So the second ones converge at no point of $B$, and $\sigma(B) = 0$. Hence $\sigma \perp m$.
4. Take $a_j = j^{-1/2}$. Let $U$ be the multiplication by $e_1$ on $L^2(\mathbb{T}, \sigma)$. We have $\langle U^n\varphi, \psi \rangle = \int e_n\varphi\overline{\psi} \, d\sigma$. For $\varphi = e_j$ and $\psi = e_k$ it is $\hat\sigma(n + j - k) \to 0$. These functions span a dense subspace, so $\langle U^n\varphi, \psi \rangle \to 0$ for all $\varphi$ and $\psi$. But $\sigma_\varphi$ has the density $\lvert \varphi \rvert^2$ with respect to $\sigma$, so it is singular to $m$ for each $\varphi$.
:::

::: solution exr:kpm-every-group
Let $G_\Lambda$ be the group of the homomorphisms $\Lambda \to \mathbb{S}^1$ as in @sec:kpm-discrete, and let $a \in G_\Lambda$ be the inclusion. By @lem:uqe-closure the closure $G$ of $\{ a^n : n \ge 1 \}$ is a compact abelian metric group that contains $a$. By @thm:uqe-group-rotation the rotation $R_a$ of $G$ is ergodic for the Haar measure of $G$.

For $\lambda \in \Lambda$ let $\chi_\lambda(y) = y(\lambda)$ on $G$. Then $\chi_\lambda(ay) = a(\lambda)y(\lambda) = \lambda\chi_\lambda(y)$, so $\lambda$ is an eigenvalue. The span of the $\chi_\lambda$ contains $1$, is closed under products and conjugates, and separates the points of $G$. By @thm:sw-complex it is dense in $C(G)$, so in $L^2$. So the system has discrete spectrum. An eigenfunction with an eigenvalue outside $\Lambda$ would be orthogonal to all $\chi_\lambda$, so $\Lambda$ contains all eigenvalues.
:::

::: solution exr:kpm-rudin-shapiro
The largest value of the periodogram is $2.00$, and the largest one percent of the values have $2.0$ percent of the sum. So the curve is flat. For the Thue-Morse sequence the two numbers are $279$ and $45$ percent (`RudinShapiro` and `ThueMorse` in `examples/N16/spectral`).

*Proof of the bound.* Let $z$ be a complex number with $\lvert z \rvert = 1$ and $P_m = \sum_{k<2^m} r_kz^k$. Let $Q_m$ be the same sum in which the terms with $k \ge 2^{m-1}$ have the opposite sign, and $Q_0 = 1$. For $j < 2^m$ the number $2^m + j$ has one more occurrence of $11$ than $j$ exactly if $j \ge 2^{m-1}$. So $\sum_{j<2^m} r_{2^m+j}z^j = Q_m$, and
$$ P_{m+1} = P_m + z^{2^m}Q_m , \qquad Q_{m+1} = P_m - z^{2^m}Q_m . $$
By the parallelogram rule $\lvert P_{m+1} \rvert^2 + \lvert Q_{m+1} \rvert^2 = 2 \lvert P_m \rvert^2 + 2 \lvert Q_m \rvert^2$. Since $\lvert P_0 \rvert^2 + \lvert Q_0 \rvert^2 = 2$, the sum is $2^{m+1}$ for each $m$. So $I_N = \frac{\lvert P_m \rvert^2}{2^m} \le 2$ for $N = 2^m$.

Rudin proved in 1959 a bound of the form $c\sqrt N$ for the sums of all lengths $N$ [@rudin1959].
:::

::: solution exr:kpm-lean
The inner product of Mathlib is linear in the second slot. So $a(n)$ is `inner ℂ f ((U ^ n) f)`.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.LinearMap

open scoped ComplexConjugate

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem correlation_shift (U : H ≃ₗᵢ[ℂ] H) (f : H) (i j : ℤ) :
    inner ℂ f ((U ^ (i - j)) f) = inner ℂ ((U ^ j) f) ((U ^ i) f) := by
  have h : (U ^ i) f = (U ^ j) ((U ^ (i - j)) f) := by
    have e : U ^ i = U ^ j * U ^ (i - j) := by
      rw [← zpow_add, add_sub_cancel]
    rw [e]
    rfl
  rw [h, LinearIsometryEquiv.inner_map_map]

theorem positive_definite (U : H ≃ₗᵢ[ℂ] H) (f : H) (s : Finset ℤ)
    (c : ℤ → ℂ) :
    ∑ i ∈ s, ∑ j ∈ s, c i * conj (c j) * inner ℂ f ((U ^ (i - j)) f)
      = (‖∑ i ∈ s, c i • (U ^ i) f‖ : ℂ) ^ 2 := by
  rw [← Complex.coe_algebraMap, ← inner_self_eq_norm_sq_to_K (𝕜 := ℂ),
    inner_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [sum_inner]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [correlation_shift, inner_smul_left, inner_smul_right]
  ring
```

The first theorem moves $U^j$ from one slot to the other. The second expands the square of the norm of $\sum_i c_i U^i f$. The code was checked with Lean 4.36.0 and Mathlib.
:::
