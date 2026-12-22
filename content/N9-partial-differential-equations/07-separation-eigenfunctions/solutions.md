---
title: Solutions
---

## Check yourself

::: answer chk:psv-rod
1. $X T' = X'' T - XT$ gives $X = \sin kx$ and $T' = -(k^2 + 1) T$. So the products are $e^{-(k^2 + 1)t} \sin kx$, $k \ge 1$, up to a factor.
2. The time $4\tau$. The function $u(\frac x2, \frac t4)$ solves the equation on the longer rod.
3. In Part 2: the odd extension $G$ is continuous only for these values, and Fejér's theorem needs a continuous $G$ for uniform convergence.
4. No. The corner condition $g'' = 0$ fails, since $g'' = -2$ at both ends.
:::

::: answer chk:psv-rectangles
1. $50$, with $(m, k) = (1, 7)$, $(5, 5)$ and $(7, 1)$. No smaller number is a sum of two positive squares in three orders.
2. The eigenvalues are $\pi^2 \big( \frac{m^2}{4} + k^2 \big)$. The first three are $\frac{5\pi^2}{4} = 12.34$, $2\pi^2 = 19.74$ and $\frac{13\pi^2}{4} = 32.08$.
3. For each $p$ there is a null set of points $x_n$ to leave out. The union of countably many null sets is a null set.
:::

::: answer chk:psv-disc
1. $\frac{j_{m,k}^2}{4}$ gives $1.4458$ (simple), $3.6705$ (double) and $6.5937$ (double).
2. The equation has two independent solutions for each $\lambda$, and a combination of them is $0$ at $r = 1$. So without the condition every $\lambda$ would be allowed. The proof uses it in Step 3, to exclude $f_2$.
3. The coefficient is $\int_0^1 J_0(jr) \, r \, dr = \frac{J_1(j)}{j}$ divided by $\frac12 J_1(j)^2$. So $1 = \sum_k \frac{2}{j_{0,k} J_1(j_{0,k})} J_0(j_{0,k} r)$ in $L^2$.
4. The frequencies are proportional to $\frac1a$. So they are $50$ Hz and $1.5933 \cdot 50 = 79.7$ Hz.
:::

::: answer chk:psv-sphere
1. $1 + 3 + 5 + 7 = 16$.
2. $x_3^2 = \frac13 + \big( x_3^2 - \frac13 \big)$. On $S$ the second part is $\frac13 (2x_3^2 - x_1^2 - x_2^2)$, of degree $2$.
3. The polynomial $x_1 x_2$ is harmonic, so $u(x) = x_1 x_2$.
4. The function $g - \frac12$ is odd in the height, and $P_l$ is even for even $l$. So the integral of the product is $0$.
:::

::: answer chk:psv-general
1. No. By @eq:psv-gradient its gradient is $0$, so $D(u, u) = 0$, against @eq:psv-poincare.
2. Only the one about translates. The functions $R^{1 - n/2} v(x/R)$ all have the same $D$, and their norms grow like $R$. Shifted copies of one function have no common bound for the tails.
3. $\lambda_1 = \lambda_2 = j_{0,1}^2 = 5.7832$, one for each disc. So @prop:psv-first needs a connected set.
4. It is harmonic. So Weyl's lemma, the mean value property and the strong maximum principle apply to it.
:::

::: answer chk:psv-evolution
1. The first term with $c_k \ne 0$.
2. Yes. For $g = \varphi_1$ there is equality.
3. For $\tau = 0$ the factors $\lambda_k^{2j} e^{2\varepsilon\sqrt{\lambda_k}}$ are not bounded. The start $g$ need not be smooth.
:::

::: answer chk:psv-minmax
1. $\frac{2\pi^2}{4} = 4.93 \le \lambda_1 \le \frac{5\pi^2}{4} = 12.34$.
2. Spans of $\varphi_i$ with large $i$ have a large minimum, so the maximum over $E$ of the minimum would be $\infty$.
3. No, every quotient is at least $\lambda_1$. A lower bound comes from a larger set or from Poincaré's inequality.
:::

::: answer chk:psv-weyl
1. $\frac{\omega_3^2}{(2\pi)^3} \lambda^{3/2} = \frac{2}{9\pi} \lambda^{3/2} \approx 0.0707 \, \lambda^{3/2}$.
2. The function $u$ need not be $0$ on the sides of an outer cube. The integration by parts @eq:psv-by-parts has the sine on the side of $\nabla u$, so it has no boundary terms, and it leads to the cosine coefficients of $u$.
3. In Step 4, for $|\overline U| = |U|$.
4. First $\lambda \to \infty$. For fixed $\lambda$ and small $a$ no cube has an eigenvalue below $\lambda$, and the lower bound is $0$.
:::

::: answer chk:psv-computing
1. $0.16^s \le 10^{-6}$ holds for $s \ge 7.54$, so $8$ steps.
2. $\frac{4 \cdot 19.69866 - 19.57739}{3} = 19.73908$, against $2\pi^2 = 19.73921$.
:::

## Exercises

::: solution exr:psv-rod-two
The start is a finite sum of the waves, so $u = e^{-t} \sin x + 3 e^{-4t} \sin 2x$. The ratio of the sizes is $3e^{-3t}$. It is $0.01$ for $t = \frac13 \ln 300 = 1.901$.
:::

::: solution exr:psv-square-five
The eigenvalues are $\pi^2 (m^2 + k^2)$. The sums are $2$, $5$, $8$, $10$, $13$ with the multiplicities $1$, $2$, $1$, $2$, $2$, from $(1,1)$; $(1,2)$, $(2,1)$; $(2,2)$; $(1,3)$, $(3,1)$; $(2,3)$, $(3,2)$. The values are $19.74$, $49.35$, $78.96$, $98.70$, $128.30$. They are all, since $(1, 4)$ gives $17$ and $(3, 3)$ gives $18$.
:::

::: solution exr:psv-disc-data
We have $\cos^2\theta = \frac12 + \frac12 \cos 2\theta$, so $u = \frac12 + \frac12 r^2 \cos 2\theta = \frac12 (1 + x^2 - y^2)$.

Let $a_m = \frac1\pi \int_0^{2\pi} g \cos m\theta \, d\theta$ and $b_m = \frac1\pi \int_0^{2\pi} g \sin m\theta \, d\theta$. The solution is
$$ u = \frac{a_0}{2} + \sum_{m=1}^\infty r^m (a_m \cos m\theta + b_m \sin m\theta) . $$
The coefficients are at most $2 \max |g|$, so for $r \le \rho < 1$ the series and its derived series converge like $\sum m^j \rho^m$, and $u$ is harmonic. Put in the integrals and sum the geometric series $1 + 2 \sum r^m \cos m(\theta - \varphi) = \frac{1 - r^2}{1 - 2r\cos(\theta - \varphi) + r^2}$. This is Poisson's formula, so @thm:pgn-dirichlet-ball gives the boundary values.
:::

::: solution exr:psv-p2
From $P_2(c) = \frac12 (3c^2 - 1)$ we get $r^2 P_2 = \frac12 (3z^2 - r^2) = \frac12 (2z^2 - x^2 - y^2)$. The Laplacian is $\frac12 (4 - 2 - 2) = 0$. From $P_3(c) = \frac12 (5c^3 - 3c)$ we get $r^3 P_3 = \frac12 (5z^3 - 3z r^2) = \frac12 (2z^3 - 3zx^2 - 3zy^2)$.

On the sphere $z^2 = \frac13 + \frac23 P_2$. So $u = \frac13 + \frac23 r^2 P_2 = \frac13 + z^2 - \frac{r^2}{3}$.
:::

::: solution exr:psv-insulated
Let $G$ be the even extension of $g$ with the period $2L$. It is continuous. Let $a_k = \frac2L \int_0^L g \cos \frac{k\pi x}{L} \, dx$ and
$$ u(x, t) = \frac{a_0}{2} + \sum_{k=1}^\infty a_k e^{-(k\pi/L)^2 t} \cos \frac{k\pi x}{L} \quad (t > 0) , \qquad u(x, 0) = g(x) . $$
For $t \ge \tau > 0$ all derived series converge uniformly, as in Part 1 of @thm:psv-rod. So $u_t = u_{xx}$, and $u_x = 0$ at the ends because each sine is $0$ there.

*Continuity at $t = 0$.* Let $G_N$ be the Fejér means of $G$, which are finite sums of cosines, and let $v_N$ be the same sums with the factors $e^{-(k\pi/L)^2 t}$. By @ex:pht-gaussian, $v_N(\cdot, t) = K_t * G_N$. The kernel is positive with the integral $1$, so $|v_N - v_M| \le \max |G_N - G_M|$ for all $x$ and $t \ge 0$. By Fejér's theorem the right side tends to $0$. So $v_N$ converges uniformly to a continuous function, which is $g$ at $t = 0$ and $u$ for $t > 0$, as in the theorem.

*The limit.* Here $\frac{a_0}{2} = \frac1L \int_0^L g \, dx$ is the mean. With $\kappa = \frac\pi L$, $|a_k| \le 2 \max |g|$ and $t \ge 1$ we have
$$ \Big| u - \frac{a_0}{2} \Big| \le e^{-\kappa^2 t} \cdot 2 \max |g| \sum_{k=1}^\infty e^{-(k^2 - 1)\kappa^2} . $$
So the rate is $\big( \frac\pi L \big)^2$. The total heat $\int_0^L u \, dx$ does not change.
:::

::: solution exr:psv-rectangle-ab
By @eq:psv-box and @prop:psv-rectangle the eigenvalues are $\pi^2 \big( \frac{m^2}{a^2} + \frac{k^2}{b^2} \big)$ with $m, k \ge 1$. For $ab = 1$, $\lambda_1 = \pi^2 \big( \frac{1}{a^2} + \frac{1}{b^2} \big) \ge \frac{2\pi^2}{ab} = 2\pi^2$, with equality only for $a = b$. So the square has the smallest $\lambda_1$.

The next value comes from $(2, 1)$ or $(1, 2)$. The first gives $\frac{4}{a^2} + \frac{1}{b^2}$, which is at most $\frac{1}{a^2} + \frac{4}{b^2}$ since $a \ge b$. They are equal only for $a = b$. For $a > b$ the value $\lambda_2$ belongs to $(2, 1)$ only, since $(3, 1)$ gives more. So $\lambda_2$ is double exactly for the square.

For $a > b$ the third one is $(3, 1)$ or $(1, 2)$. We have $\frac{9}{a^2} + \frac{1}{b^2} < \frac{1}{a^2} + \frac{4}{b^2}$ exactly for $\frac{8}{a^2} < \frac{3}{b^2}$, that is for $\frac ab > \sqrt{8/3} = 1.633$. Then it is $(3, 1)$. For $\frac ab < 1.633$ it is $(1, 2)$, and at the limit $\lambda_3 = \lambda_4$ has both.
:::

::: solution exr:psv-ball
For a function of $r$, @eq:psv-axial gives $\Delta u = u_{rr} + \frac2r u_r = \frac1r (ru)_{rr}$. Here $ru = \sin \pi r$, so $\Delta u = -\pi^2 u$ for $r > 0$. The function is a power series in $r^2$, so it is smooth, and the equation holds at $0$ too. It is $0$ for $r = 1$. By @prop:psv-classical $\pi^2$ is a Dirichlet eigenvalue.

For $r < 1$ the function is positive. By @prop:psv-first an eigenfunction for any other eigenvalue than $\lambda_1$ takes both signs. So $\pi^2 = \lambda_1$.
:::

::: solution exr:psv-plucked
Two integrations by parts on each half give $a_k = \frac{8h}{k^2\pi^2} \sin \frac{k\pi}{2}$, and $b_k = 0$. So $u = \sum a_k \cos \omega_k t \, \sin \frac{k\pi x}{L}$. Since $\sum |a_k| < \infty$, it converges uniformly on $[0, L] \times \mathbb{R}$, and $\sum a_k \sin \frac{k\pi x}{L}$ is the odd extension $G$ of $g$. The formula for $2 \sin A \cos B$ gives $u = \frac12 (G(x + ct) + G(x - ct))$.

The function $G$ has corners at the points $\frac L2 + iL$, $i \in \mathbb{Z}$, and is linear between them. So $u$ is linear in $(x, t)$ except on the lines $x \pm ct = \frac L2 + iL$. There it is not differentiable. The string has the form of a polygon: the middle part is flat and moves down.

The partial sums $u_N$ are smooth solutions and converge uniformly to $u$. For $\psi \in C_c^\infty((0, L) \times \mathbb{R})$ two integrations by parts give $\iint u_N (\psi_{tt} - c^2 \psi_{xx}) \, dx \, dt = 0$, and by uniform convergence the same holds for $u$. So $u$ solves the equation in the integrated form, with the derivatives on the test function.
:::

::: solution exr:psv-trial-square
Let $p(x) = x(1 - x)$. Then $\int_0^1 p^2 = \frac{1}{30}$ and $\int_0^1 p'^2 = \int_0^1 (1 - 2x)^2 = \frac13$. For $u = p(x)p(y)$ we get $D(u, u) = 2 \cdot \frac13 \cdot \frac{1}{30}$ and $\lVert u \rVert^2 = \frac{1}{30^2}$. The quotient is $20$, against $2\pi^2 = 19.739$. It is $1.3$ percent too large. From $2\pi^2 \le 20$ follows $\pi \le \sqrt{10} = 3.1623$.
:::

::: solution exr:psv-poincare
Turn and shift the coordinates such that $0 < x_1 < d$ on $U$. Let $v \in C_c^\infty(U)$, extended by $0$. Fix $x_2, \dots, x_n$ and let $w(s) = v(s, x_2, \dots, x_n)$ on $[0, d]$. This function is smooth and $0$ near both ends. Let $b_k$ be its sine coefficients. Integration by parts shows that $w'$ has the cosine coefficients $\frac{k\pi}{d} b_k$, and its mean is $0$. Parseval's identity for both systems of @prop:psv-rectangle with $n = 1$ gives
$$ \int_0^d w'^2 \, ds = \frac d2 \sum_{k=1}^\infty \Big( \frac{k\pi}{d} \Big)^2 b_k^2 \ge \Big( \frac\pi d \Big)^2 \frac d2 \sum_{k=1}^\infty b_k^2 = \Big( \frac\pi d \Big)^2 \int_0^d w^2 \, ds . $$
Integrate over the other variables. This gives $\int v^2 \le \big( \frac d\pi \big)^2 \int (\partial_1 v)^2 \le \big( \frac d\pi \big)^2 D(v, v)$. For $u \in V(U)$ take $v_j \to u$ as in @def:psv-energy. Both sides converge, so @eq:psv-poincare holds.

*Hilbert space.* The set $V(U)$ is a vector space, $D$ is bilinear and symmetric, and $D(u, u) = 0$ gives $u = 0$ by the inequality. Let $(u_j)$ be a Cauchy sequence for $D$. By the inequality it is a Cauchy sequence in $L^2(U)$. So $u_j \to u$ and $\nabla u_j \to F$ in $L^2(U)$, for some $u$ and $F$. For each $j$ choose a test function $v_j$ with $\lVert v_j - u_j \rVert + \lVert \nabla v_j - \nabla u_j \rVert \le \frac1j$. Then $v_j \to u$ and $\nabla v_j \to F$. So $u \in V(U)$, $\nabla u = F$, and $D(u_j - u, u_j - u) \to 0$.
:::

::: solution exr:psv-dimension
*Part 1.* For monomials of degree $l$, $[x^\alpha, x^\beta]$ is $\alpha_1! \, \alpha_2! \, \alpha_3!$ if $\alpha = \beta$, and $0$ if not. So $[p, q]$ is an inner product on $\mathcal{P}_l$ with the monomials as an orthogonal basis. The operator that belongs to $r^2 s$ is $s(\partial) \Delta$, so $[r^2 s, q] = [s, \Delta q]$ for $s \in \mathcal{P}_{l-2}$ and $q \in \mathcal{P}_l$. Hence $q$ is orthogonal to $r^2 \mathcal{P}_{l-2}$ if and only if $\Delta q \in \mathcal{P}_{l-2}$ is orthogonal to all of $\mathcal{P}_{l-2}$, that is, $\Delta q = 0$. So $\mathcal{H}_l$ is the orthogonal complement of $r^2 \mathcal{P}_{l-2}$, and each $p$ has exactly one form $q + r^2 s$.

The space $\mathcal{P}_l$ has the dimension $\frac{(l+1)(l+2)}{2}$, and $s \mapsto r^2 s$ is injective. So $\dim \mathcal{H}_l = \frac{(l+1)(l+2)}{2} - \frac{(l-1)l}{2} = 2l + 1$. This is right for $l = 0$ and $l = 1$ too.

*Part 2.* Here $Y = r^{-l} p$. We have $\Delta r^{-l} = l(l-1) r^{-l-2}$ and $\nabla r^{-l} = -l r^{-l-2} x$, and $x \cdot \nabla p = lp$ by Euler's identity. With $\Delta p = 0$ this gives
$$ \Delta Y = \big( l(l-1) - 2l^2 \big) r^{-l-2} p = -l(l+1) \, r^{-2} Y . $$
On $S$ we have $r = 1$.

*Part 3.* Let $p \in \mathcal{H}_l$ and $q \in \mathcal{H}_k$. On $S$ the derivative along the normal is $x \cdot \nabla p = lp$, and $kq$ for $q$. By @eq:pgn-green-second on the unit ball, $0 = \int_S (p \cdot kq - q \cdot lp) \, dS = (k - l) \int_S pq \, dS$. So the integral is $0$ for $k \ne l$.
:::

::: solution exr:psv-addition
*The case $l = 1$.* By symmetry $\int_S x_i x_j \, dS = 0$ for $i \ne j$, and $\int_S x_i^2 \, dS = \frac13 \int_S 1 \, dS = \frac{4\pi}{3}$. So the functions $\sqrt{3/(4\pi)} \, x_i$ are an orthonormal basis. The sum is $\frac{3}{4\pi} \, \omega \cdot y$, and $P_1(c) = c$. Another orthonormal basis comes from this one by an orthogonal matrix, which does not change the sum.

*All $l$.* Fix $\omega \in S$. For each continuous $g$ on $S$ the projection of $g$ to the harmonics of degree $l$ has at $\omega$ the value
$$ \int_S \Big( \sum_j Y_j(\omega) Y_j(y) \Big) g(y) \, dS(y) = \int_S \frac{2l+1}{4\pi} P_l(\omega \cdot y) \, g(y) \, dS(y) . $$
The left side is the expansion in the orthonormal basis, and the right side is @eq:psv-laplace-series. Let $g$ be the difference of the two kernels, which is continuous in $y$. Then $\int_S g^2 \, dS = 0$, so $g = 0$.
:::

::: solution exr:psv-monotone
*Part 1.* A test function on $U$, extended by $0$, is a test function on $U'$. Let $v_j \to u$ as in @def:psv-energy. The extended $v_j$ and their gradients converge in $L^2(U')$ to the extended $u$ and $\nabla u$. So $u \in V(U')$, with the same $D(u, u)$ and $\lVert u \rVert$. Hence each subspace $E$ of $V(U)$ is also one of $V(U')$, and the minimum in @eq:psv-minmax for $U'$ is over a larger family.

*Part 2.* Let $E_i$ be the span of the eigenfunctions of $U_i$ with eigenvalues $\le \lambda$, extended by $0$. Its dimension is $N_{U_i}(\lambda)$. The functions of different $E_i$ are not $0$ only on disjoint sets. So the sum $E = E_1 + \dots + E_p$ is direct, and for $u = \sum u_i$
$$ D(u, u) = \sum_{i=1}^p D(u_i, u_i) \le \lambda \sum_{i=1}^p \lVert u_i \rVert^2 = \lambda \lVert u \rVert^2 . $$
So $V(U)$ has a subspace of the dimension $\sum N_{U_i}(\lambda)$ on which $D(u, u) \le \lambda \lVert u \rVert^2$. By @thm:psv-minmax, $N_U(\lambda)$ is at least this number.

*Insulated sides.* The square has the second eigenvalue $\pi^2$. Take a rectangle of length $1.3$ and width $0.1$ along the diagonal, with the same center. It fits, since $1.3 + 0.1 < \sqrt2$. Its eigenvalues are $\pi^2 \big( \frac{m^2}{1.69} + 100 k^2 \big)$ with $m, k \ge 0$. The second one is $\frac{\pi^2}{1.69} = 5.84 < \pi^2 = 9.87$. The proof of Part 1 fails here, because a function that is not $0$ at the sides jumps when it is extended by $0$.
:::

::: solution exr:psv-neumann-cube
1. Divide @eq:psv-cube by $\lambda^{n/2}$ and let $\lambda \to \infty$. Since $R = \frac{a\sqrt\lambda}{\pi}$, both quotients tend to $\frac{\omega_n}{2^n} \cdot \frac{a^n}{\pi^n} = \frac{\omega_n a^n}{(2\pi)^n}$.
2. $N_1$ counts in addition the points with $m_1 = 0$ or $m_2 = 0$. These are $(0, 0)$ and $\lfloor R \rfloor$ points on each half axis, so $N_1 - N_0 = 2\lfloor R \rfloor + 1$. The full disc has four open quarters with $N_0$ points each, four half axes and the center. So $L(R) = 4N_0 + 4\lfloor R \rfloor + 1$.
3. $N_0 = \frac{L(R) - 4\lfloor R \rfloor - 1}{4} = \frac{\pi R^2}{4} - R + o(R)$, and $N_1 = \frac{\pi R^2}{4} + R + o(R)$. With $R = \frac{a\sqrt\lambda}{\pi}$ and the perimeter $4a$ this is
$$ N = \frac{a^2 \lambda}{4\pi} \mp \frac{4a\sqrt\lambda}{4\pi} + o(\sqrt\lambda) , $$
with minus for zero values and plus for insulated sides. A zero on the boundary makes waves shorter and removes some of them.
:::

::: solution exr:psv-weyl-courant
*Part 1.* If $\mu = \mu_{i+j-1}(T_1 + T_2) = 0$, the right side is at least as large. Let $\mu > 0$, and let $E$ be the span of the first $i + j - 1$ eigenvectors of $T_1 + T_2$. On $E$ we have $\langle (T_1 + T_2) u, u \rangle \ge \mu \lVert u \rVert^2$. By the spectral theorem $\langle T_1 u, u \rangle \le \mu_i(T_1) \lVert u \rVert^2$ if $u$ is orthogonal to the first $i - 1$ eigenvectors of $T_1$ with positive eigenvalues, or to all of them if there are fewer. The same holds for $T_2$ with $j - 1$ vectors. These are at most $i + j - 2$ linear conditions on $E$, so a unit vector $u \in E$ satisfies all of them. For this $u$, $\mu \le \langle T_1 u, u \rangle + \langle T_2 u, u \rangle \le \mu_i(T_1) + \mu_j(T_2)$.

*Part 2.* Let $0 < \delta < 1$. For large $k$ let $i = \lceil (1 - \delta) k \rceil$ and $j = \lfloor \delta k \rfloor$. Then $i + j - 1 \le k$, so
$$ k \mu_k(T_1 + T_2) \le \frac ki \, i \mu_i(T_1) + \frac kj \, j \mu_j(T_2) \to \frac{A}{1 - \delta} . $$
Conversely $T_1 = (T_1 + T_2) + (-T_2)$. With $j = \lceil \delta i \rceil$ this gives
$$ i \mu_i(T_1 + T_2) \ge i \mu_{i+j-1}(T_1) - i \mu_j(-T_2) \to \frac{A}{1 + \delta} . $$
Let $\delta \to 0$.

*Part 3, the squares.* In this part $C$ stands for constants that depend only on $U$. The area of the points at a distance of at most $\rho$ from $\partial U$ is at most $C\rho$ for $\rho \le 3$ too. Let $2^J \le \sqrt\lambda < 2^{J+1}$. For $0 \le i \le J$ consider the closed squares of side $2^{-i}$ with corners in $2^{-i}\mathbb{Z}^2$. Take all unit squares that lie in $U$, and then for $i = 1, \dots, J$ all squares of side $2^{-i}$ that lie in $U$ but in no larger square taken before. Let $m_i$ be their number.

For $i \ge 1$ the square of side $2^{1-i}$ around a taken one meets $U$ and does not lie in $U$. So it contains a point of $\partial U$, and the small square lies within the distance $2\sqrt2 \cdot 2^{-i}$ of $\partial U$. By areas $m_i 4^{-i} \le C 2^{-i}$, so $m_i \le C 2^i$. Let $m_*$ be the number of the squares of side $2^{-J}$ that meet $U$ and do not lie in $U$. In the same way $m_* \le C 2^J$. All these squares together cover $U$, with disjoint interiors, and the $m_*$ squares have a total area of at most $C 2^{-J}$.

*Part 3, the count.* For a square of side $s = 2^{-i}$ and $R = \frac{s\sqrt\lambda}{\pi}$ the inequality @eq:psv-cube gives, since $s\sqrt\lambda \ge 1$,
$$ N_0 \ge \frac\pi4 R^2 - \frac{\pi}{\sqrt2} R \ge \frac{s^2\lambda}{4\pi} - C s\sqrt\lambda , \qquad N_1 \le \frac\pi4 (R + \sqrt2)^2 \le \frac{s^2\lambda}{4\pi} + C s\sqrt\lambda . $$
By part 2 of @cor:psv-monotone $N(\lambda)$ is at least the sum of $N_0$ over the squares in $U$. Step 3 of the proof of @thm:psv-weyl works for any finite cover by closed squares with disjoint interiors. So $N(\lambda)$ is at most the sum of $N_1$ over all squares. The areas give $\frac{|U|\lambda}{4\pi}$ up to $C 2^{-J} \lambda \le 2C\sqrt\lambda$. The other terms are at most
$$ C\sqrt\lambda \Big( \sum_{i=0}^J m_i 2^{-i} + m_* 2^{-J} \Big) \le C\sqrt\lambda \, (J + 2) \le C\sqrt\lambda \log\lambda \qquad (\lambda \ge 2) , $$
because $J \le \log_2 \sqrt\lambda$. The constants $C$ in one line may differ.
:::

::: solution exr:psv-isospectral
*Part 1.* By @thm:psv-weyl the function $N(\lambda)$ determines $|U|$.

*Part 2, the map.* Write $f_i$ for the function on the triangle $i$, folded to $T$ by the reflections. Let $f'$ be the function on $U'$ with
$$ \begin{aligned} f_0' &= f_1 + f_2 + f_4 , & f_1' &= f_0 + f_5 - f_4 , & f_2' &= f_0 + f_3 - f_1 , & f_4' &= f_0 + f_6 - f_2 , \\ f_6' &= f_2 - f_5 - f_3 , & f_5' &= f_4 - f_3 - f_6 , & f_3' &= f_1 - f_6 - f_5 . \end{aligned} $$
Let $f$ be a test function on $U$. Two functions $f_i$ and $f_j$ agree on a side where the triangles $i$ and $j$ are glued, and $f_i = 0$ on each side of $i$ that lies on $\partial U$. So on the sides of $T$
$$ \begin{aligned} a&: & f_0 &= f_1 , & f_2 &= f_5 , & f_3 &= f_4 = f_6 = 0 , \\ b&: & f_0 &= f_2 , & f_4 &= f_3 , & f_1 &= f_5 = f_6 = 0 , \\ c&: & f_0 &= f_4 , & f_1 &= f_6 , & f_2 &= f_3 = f_5 = 0 . \end{aligned} $$
We check the side $a$ of $U'$. The triangles $0'$ and $1'$ are glued there, and $f_0' = f_0 + f_2 = f_0 + f_5 = f_1'$. Also $4'$ and $3'$ are glued, and $f_4' = f_0 - f_2 = f_1 - f_5 = f_3'$. The other three lie on $\partial U'$, and $f_2' = f_0 - f_1 = 0$, $f_6' = f_2 - f_5 = 0$, $f_5' = 0$. On $b$ and $c$ the check is the same, since the change $a \to b \to c \to a$, $1 \to 2 \to 4 \to 1$, $5 \to 3 \to 6 \to 5$, also with primes, maps all rules to themselves. So $f'$ is continuous, smooth on each closed triangle, and $0$ on $\partial U'$. Hence $f' \in V(U')$, as in the proof of @prop:psv-classical, where the mollified gradients now converge in $L^2$. By limits $f \mapsto f'$ is a bounded map $M$ from $V(U)$ to $V(U')$.

*Part 2, the way back.* For $v \in V(U')$ let $M^* v$ be the function on $U$ with the transposed matrix:
$$ \begin{aligned} & v_1' + v_2' + v_4' , \quad v_0' - v_2' + v_3' , \quad v_0' - v_4' + v_6' , \quad v_2' - v_6' - v_5' , \\ & v_0' - v_1' + v_5' , \quad v_1' - v_6' - v_3' , \quad v_4' - v_5' - v_3' \end{aligned} $$
on the triangles $0, 1, \dots, 6$. The same check shows that $M^* v \in V(U)$. For example, on $a$ the triangles $0$ and $1$ are glued, and $v_1' + v_4' = v_0' + v_3'$ holds there. The reflections preserve the integrals of $uv$ and of $\nabla u \cdot \nabla v$. So the rule for the transposed matrix gives $\langle Mf, v \rangle = \langle f, M^* v \rangle$ and $D(Mf, v) = D(f, M^* v)$. If $f$ is an eigenfunction of $U$ for $\lambda$, then for all $v \in V(U')$
$$ D(Mf, v) = D(f, M^* v) = \lambda \langle f, M^* v \rangle = \lambda \langle Mf, v \rangle . $$

*Part 2, no eigenfunction is lost.* Let $Mf = 0$. Put $s = f_3 + f_5 + f_6$. The equation $f_0' = 0$ and the sum of $f_1' = f_2' = f_4' = 0$ give $3f_0 + s = 0$. The sum of the last three equations gives $-2s = 0$. So $s = 0$ and $f_0 = 0$, and then $f_5 = f_4$, $f_3 = f_1$, $f_6 = f_2$. Now $f_6' = f_2 - f_4 - f_1 = 2f_2$, and in the same way $f_4 = f_1 = 0$. So $M$ is injective, and so is the transposed matrix. Hence the eigenspaces for $\lambda$ in $U$ and $U'$ have the same dimension.

*Part 3.* Let $\alpha$, $\beta$, $\gamma$ be the angles of $T$ opposite to $a$, $b$, $c$, all close to $60$ degrees. In both regions four triangles meet at each corner of the triangle $0$ or $0'$. So the only angles above $180$ degrees are $4\alpha$, $4\beta$ and $4\gamma$, and they are different. A congruence would map the corner with $4\beta$ to the corner with $4\beta$. In $U$ the triangles there are $6, 1, 0, 4$, and both boundary sides that end there have the length $a$. In $U'$ they are $1', 0', 4', 3'$, and both sides have the length $c$. Since $a \ne c$, there is no congruence.
:::

::: solution exr:psv-count-disc
The function `CountDisc` in `examples/N9/eigen` adds the numbers of zeros of $J_m$ in $(0, \sqrt\lambda]$, once for $m = 0$ and twice for $m \ge 1$.

| $\lambda$ | $N(\lambda)$ | $\frac\lambda4$ | $\frac\lambda4 - \frac{\sqrt\lambda}{2}$ |
|---|---|---|---|
| $100$ | $21$ | $25$ | $20$ |
| $400$ | $92$ | $100$ | $90$ |
| $1000$ | $232$ | $250$ | $234.2$ |
| $2500$ | $604$ | $625$ | $600$ |
| $10000$ | $2456$ | $2500$ | $2450$ |

The quotient of $N$ and $\frac\lambda4$ goes from $0.84$ to $0.98$. With the second term, $\frac{2\pi\sqrt\lambda}{4\pi} = \frac{\sqrt\lambda}{2}$, the error is at most $6$ in the whole table. One may stop at the first $m$ without a zero, because $j_{m,1}$ grows with $m$ (@ex:frob-interlace).
:::

::: solution exr:psv-lean
The derivative of the wave in $x$ is found first as a function, and then once more at the point.

```lean
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

open Real

theorem rod_mode (n : ℕ) (x t : ℝ) :
    deriv (fun s => exp (-(n : ℝ) ^ 2 * s) * sin (n * x)) t =
      deriv (deriv fun y => exp (-(n : ℝ) ^ 2 * t) * sin (n * y)) x ∧
    exp (-(n : ℝ) ^ 2 * t) * sin (n * 0) = 0 ∧
    exp (-(n : ℝ) ^ 2 * t) * sin (n * π) = 0 := by
  have h1 : deriv (fun y : ℝ => exp (-(n : ℝ) ^ 2 * t) * sin (n * y)) =
      fun y => exp (-(n : ℝ) ^ 2 * t) * (cos (n * y) * n) := by
    funext y
    have h := ((hasDerivAt_id y).const_mul (n : ℝ)).sin.const_mul (exp (-(n : ℝ) ^ 2 * t))
    simpa using h.deriv
  have h2 := ((hasDerivAt_id x).const_mul (n : ℝ)).cos.mul_const (n : ℝ)
  have h3 := h2.const_mul (exp (-(n : ℝ) ^ 2 * t))
  have h4 := ((hasDerivAt_id t).const_mul (-(n : ℝ) ^ 2)).exp.mul_const (sin (n * x))
  refine ⟨?_, by simp, by simp⟩
  rw [h1]
  have h3' := h3.deriv
  have h4' := h4.deriv
  simp only [id, mul_one] at h3' h4'
  rw [h3', h4']
  ring
```
:::
