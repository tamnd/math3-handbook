---
title: Solutions
---

## Answers to the checks

::: answer chk:esy-opening
1. $-\mu \, \Delta u^1 - (\lambda + \mu) \, \partial_1 (\partial_1 u^1 + \partial_2 u^2) = f^1$ and $-\mu \, \Delta u^2 - (\lambda + \mu) \, \partial_2 (\partial_1 u^1 + \partial_2 u^2) = f^2$.
2. For the shift both are $0$. For $u = \varepsilon x$ we have $e(u) = \varepsilon I$ and $\sigma(u) = (3\lambda + 2\mu) \, \varepsilon I$, a pressure or a pull that is the same in all directions.
3. $-\Delta u^1 = f^1 - \operatorname{div} F^1$ and $-\Delta u^2 = f^2 - \operatorname{div} F^2$. The two are not coupled.
4. $\varphi = \psi e_\alpha$ with $\psi \in H_0^1(U)$: all other components are $0$.
:::

::: answer chk:esy-ellipticity
1. For $|t| < 4$. On $p \otimes q$ the second term is $t \, p^1 q_1 p^2 q_2$, and $|p^1 p^2| \le \frac12 |p|^2$, $|q_1 q_2| \le \frac12 |q|^2$. The Legendre condition needs $|t| < 2$. With the determinant the condition of Legendre and Hadamard holds for all $t$.
2. In $\sum_k |\nabla (\zeta_k u)|^2$ the mixed terms contain $\sum_k \zeta_k \nabla \zeta_k$, half the gradient of $\sum_k \zeta_k^2$. It is $0$.
3. Step 2. In every ball around a jump there are points $x$ and $y$ where $|A(x) - A(y)|$ is not small.
4. No. For $u = (x_1, -x_2)$ and $t = 3$ the form is $2 - 3 = -1$ at each point. The boundary values are essential.
:::

::: answer chk:esy-elasticity
1. $\nabla u = D^2 \psi$ is symmetric, so $e(u) = \nabla u$. The identity says that $\int |D^2 \psi|^2 \, dx$ is equal to $\frac12 \int |D^2 \psi|^2 \, dx + \frac12 \int (\Delta \psi)^2 \, dx$. The ratio is $1$.
2. The boundary values are not zero.
3. $\nu = \frac14$ and $E = \frac52 \mu$ for $\lambda = \mu$. For $\lambda = 0$ we get $\nu = 0$ and $E = 2\mu$: the bar does not become thinner.
4. $2\mu + 2\lambda \ge m_0 > 0$, so $\lambda > -\mu$.
:::

::: answer chk:esy-linear
1. In the case (a) nowhere, since @eq:esy-legendre holds at each point. In the case (b) for the lower bound of $\int A G : G \, dx$: @eq:esy-garding-constant holds only for functions in $H_0^1$, and $G$ is the gradient of $\zeta w$.
2. The global estimate @thm:esc-global in the form for $c \ge 0$, where $\sup |u|$ does not stand on the right side. It uses @prop:emx-bound. For systems a norm of $u$ stays on the right side, unless uniqueness is known.
3. The divergence of a constant matrix is $0$. In the weak form $\int M : \nabla \varphi \, dx = 0$ for $\varphi \in H_0^1(B_R; \mathbb{R}^N)$.
4. It has $n - 2\delta$ in place of $n$. This is enough to show in Step 2 that $\nabla u$ is bounded, and then Step 3 has the exponent $n$.
:::

::: answer chk:esy-counterexample
1. $1.1362 \cdot 1.8638 = 2.1176$, and $2.1176 \cdot 17 = 36.0 = 3^2 \cdot 2^2$.
2. Its gradient has the size $r^{-(n - \gamma)}$, and $2(n - \gamma) > n$. So the energy is infinite, and this function is not in the class @eq:esy-dg-energy.
3. No. On the ray in the direction $\omega$ the matrix $B$ is constant, and it depends on $\omega$.
4. For $p \gamma < 3$, so for $p < 2.64$. Meyers' theorem, which holds for systems by @lem:esy-meyers, gives some $p > 2$. Here we see that it cannot give each $p$.
:::

::: answer chk:esy-giusti-miranda
1. $|\nabla u|^2 = \frac{1}{r^2} |I - \omega \otimes \omega|^2 = \frac{n-1}{r^2}$. The integral $\int_0^1 r^{n-3} \, dr$ is finite for $n \ge 3$.
2. $p = 1$ and $q = \frac{2}{n-2}$: both sides are $2$.
3. $|B(z)| \le \sqrt n + \frac{4}{n-2}$, since $\frac{|z \otimes z|}{1 + |z|^2} \le 1$. So $a_1 = 1 + \big( \sqrt n + \frac{4}{n-2} \big)^2$.
4. $x \mapsto A(u(x))$ is not continuous at $0$. On each closed ball without $0$ the theorem applies, and $u$ is smooth there.
:::

::: answer chk:esy-partial
1. A curve of positive length has $\mathcal{H}^1(S) > 0$, so it cannot be the set $S$. For a Cantor set of dimension $\frac12$ we have $\mathcal{H}^1(S) = 0$. The theorem does not exclude it.
2. $E(0, r) = r^{2-n} \, \omega_n r^n \, |M|^2 = \omega_n |M|^2 r^2$.
3. In Hölder's inequality for $\int \chi(g)^2 |\nabla u|^2 \, dx$. For $p = 2$ we would need the supremum of $\chi(g)$, and this is not small.
4. The coefficients are frozen at the mean $m$, and we have no bound for $m$. With one modulus for all $z$ the numbers $\varepsilon$ and $R_0$ do not depend on $m$.
:::

::: answer chk:esy-plane
1. $|u| = r^{1 - \gamma} = r^{0.4472}$, so the exponent is $0.4472$. Here $\nabla u \in L^p$ for $p < \frac2\gamma = 3.62$, and $1 - \frac2p$ goes to $1 - \gamma$ for $p \to \frac2\gamma$.
2. $\Delta u = \Delta v \, (-\sin v, \cos v) - |\nabla v|^2 \, u$, and $|\nabla u|^2 = |\nabla v|^2$. So $-\Delta u = |\nabla u|^2 u$ if and only if $\Delta v = 0$.
3. It is a multiple of $r^{2 - 2\gamma}$, so it decreases. The formula holds for minimizers of $\int |\nabla u|^2 \, dx$ with $|u| = 1$. De Giorgi's field minimizes another energy, and its coefficients depend on $x$.
4. $|\nabla u|^2 = \frac{1}{r^2}$, and $\int_{B_1} \frac{dx}{r^2} = \infty$ in the plane.
:::

::: answer chk:esy-computing
1. The derivatives of $u$ grow near $0$: each one brings a factor $\frac{1}{|x|}$. With $h = 10^{-3} |x|$ the relative error is the same for all $x$, and the points of the rule stay away from $0$.
2. For $n = 3$ the derivative of $4 (3 - 2p)^2 - p (3 - p)$ in $p$ is $-16 (3 - 2p) - (3 - 2p) = -17 \, (3 - 2p)$. At $\gamma$ this is $-17 \cdot 0.7276 = -12.37$. The table has $\frac{0.2542 + 0.2406}{0.04} = 12.37$.
3. The factor is $2^{2\gamma - 2} = 2^{0.2724} = 1.208$, and $1.208 \cdot 61.43 = 74.2$.
4. The strain is $0$ on each triangle, so all forces are $0$. The matrix is not invertible without boundary conditions.
:::

## Solutions to the exercises

::: solution exr:esy-count
*Part 1.* $3^4 = 81$. *Part 2.* A symmetric map of a space of the dimension $9$ has $\frac{9 \cdot 10}{2} = 45$ free entries. *Part 3.* The symmetric matrices have the dimension $6$, so there are $\frac{6 \cdot 7}{2} = 21$ numbers. If no direction is preferred, two are left, $\lambda$ and $\mu$.
:::

::: solution exr:esy-rotation-part
*Part 1.* From $u = (w_2 x_3 - w_3 x_2, \ w_3 x_1 - w_1 x_3, \ w_1 x_2 - w_2 x_1)$ we get
$$ \nabla u = \begin{pmatrix} 0 & -w_3 & w_2 \\ w_3 & 0 & -w_1 \\ -w_2 & w_1 & 0 \end{pmatrix} . $$
It is antisymmetric. So $e(u) = 0$, $\operatorname{div} u = 0$ and $\sigma(u) = 0$.

*Part 2.* $\nabla u = R - I$ and $e(u) = (\cos\theta - 1) I$. For $\theta = 0.01$ this is $-0.00005 \, I$, and for $\theta = \frac\pi2$ it is $-I$. A true rotation changes no length, so the strain should be $0$. The error is of the second order in $\theta$. @eq:esy-strain is made for small gradients.
:::

::: solution exr:esy-rank-one
*Part 1.* $\det(p \otimes q) = p^1 q_1 \, p^2 q_2 - p^1 q_2 \, p^2 q_1 = 0$.

*Part 2.* If the determinant is $0$, then the rows are linearly dependent. So both are multiples of one vector $q$, with factors $p^1$ and $p^2$.

*Part 3.* The form does not depend on $t$ exactly for the matrices with determinant $0$, and these are the matrices $p \otimes q$. There its value is $|p|^2 |q|^2$. So the Legendre-Hadamard condition cannot see $t$.
:::

::: solution exr:esy-hedgehog-power
As in @chk:esy-giusti-miranda $|\nabla u|^2 = \frac{n-1}{s^2}$ on the sphere of radius $s$, whose area is $n \omega_n s^{n-1}$. So
$$ \int_{B_r} |\nabla u|^2 \, dx = (n - 1) \, n \omega_n \int_0^r s^{n-3} \, ds = \frac{(n-1) n \omega_n}{n - 2} \, r^{n-2} , \qquad E(0, r) = \frac{(n-1) n \omega_n}{n - 2} . $$
For $n = 3$ this is $2 \cdot 3 \cdot \frac{4\pi}{3} \, r = 8\pi r$. For $n = 4$ it is $\frac{3 \cdot 4}{2} \cdot \frac{\pi^2}{2} \, r^2 = 3\pi^2 r^2$.
:::

::: solution exr:esy-separate-proof
*Part 1.* We have $\pm 2 \det \xi = \pm 2 (\xi_1^1 \xi_2^2 - \xi_2^1 \xi_1^2) \le |\xi|^2$, because the difference is
$$ |\xi|^2 \mp 2 \det \xi = (\xi_1^1 \mp \xi_2^2)^2 + (\xi_2^1 \pm \xi_1^2)^2 \ge 0 . $$
Equality with the upper sign holds for $\xi_1^1 = \xi_2^2$, $\xi_2^1 = -\xi_1^2$, the multiples of rotations. With the lower sign we get the multiples of reflections.

*Part 2.* By part 1 the least value of $|\xi|^2 + t \det \xi$ for $|\xi| = 1$ is $1 - \frac{|t|}{2}$, and it is taken. This is the first claim. On $p \otimes q$ the form is $|p \otimes q|^2 = |p|^2 |q|^2$ by @exr:esy-rank-one, and this is the second claim. For the third let $u \in C_c^\infty(U; \mathbb{R}^2)$. Then
$$ \det \nabla u = \partial_1 u^1 \, \partial_2 u^2 - \partial_2 u^1 \, \partial_1 u^2 = \partial_1 (u^1 \, \partial_2 u^2) - \partial_2 (u^1 \, \partial_1 u^2) , $$
and the integral of a derivative of a function with compact support is $0$. Both sides are continuous in $H^1$, because $|\det \xi - \det \eta| \le |\xi - \eta| (|\xi| + |\eta|)$. So the claim holds in $H_0^1(U; \mathbb{R}^2)$.
:::

::: solution exr:esy-rigid
*Part 1.* $\nabla u = W$ and $W + W^T = 0$.

*Part 2.* The right side is $\frac12 (\partial_i \partial_j u^k + \partial_i \partial_k u^j) + \frac12 (\partial_j \partial_i u^k + \partial_j \partial_k u^i) - \frac12 (\partial_k \partial_i u^j + \partial_k \partial_j u^i)$. Four terms cancel.

*Part 3.* On a ball $B \Subset U$ let $u_\delta$ be a mollification of $u$. Then $e(u_\delta) = 0$, and by part 2 all second derivatives of $u_\delta$ are $0$ on $B$. So $\nabla u_\delta$ is constant on $B$, and for $\delta \to 0$ so is $\nabla u$. Hence each $\partial_i u^k$ has the weak gradient $0$ in $U$. By @prop:esb-constant $\nabla u = W$ is constant in $U$. From $e(u) = 0$ the matrix $W$ is antisymmetric, and $u - Wx$ has the gradient $0$, so it is a constant $b$.

*Part 4.* $n + \frac{n(n-1)}{2} = \frac{n(n+1)}{2}$. This is $3$ in the plane and $6$ in space.
:::

::: solution exr:esy-korn-sharp
*Part 1.* Let $\psi \in C_c^\infty(U)$ be a function that is not $0$. The field $w = (\partial_2 \psi, -\partial_1 \psi, 0, \dots, 0)$ has $\operatorname{div} w = 0$. It is not $0$: otherwise $\psi$ would not depend on $x_1$, and it has compact support.

*Part 2.* By @eq:esy-korn-identity the quotient is at most $2$, and it is at least $1$ because $|\operatorname{sym} \xi| \le |\xi|$. Take $w$ as in part 1 with its support in a small ball, and $v = \nabla \chi$ with $\chi \in C_c^\infty$, $\chi \ne 0$, in another ball. The fields $u_s = (1 - s) v + s w$, $0 \le s \le 1$, are not $0$. The quotient is continuous in $s$. It is $1$ for $s = 0$ by @chk:esy-elasticity, and $2$ for $s = 1$.
:::

::: solution exr:esy-triangular
*Part 1.* By @cor:esy-existence with $N = 1$ the first equation has exactly one solution $u^1 \in H_0^1(U)$. Then $F = -c \nabla u^1$ is in $L^2$, and $-\operatorname{div}(b \nabla u^2) = f^2 - \operatorname{div} F$ has exactly one solution $u^2$.

*Part 2.* Let $c_1$ be a bound of $|c|$ with $c_1 \ge a_0$, and let $w = \frac1K u^2$. Divide the second equation by $K$. The form of the new system is
$$ a \xi^1 \cdot \xi^1 + b \xi^2 \cdot \xi^2 + \tfrac1K c \xi^1 \cdot \xi^2 \ge a_0 |\xi|^2 - \frac{c_1}{K} |\xi^1| |\xi^2| \ge \Big( a_0 - \frac{c_1}{2K} \Big) |\xi|^2 . $$
$K = \frac{c_1}{a_0}$ gives the constant $\frac{a_0}{2}$. So the condition depends on the units in which we measure the unknowns.

*Part 3.* For $u^1$ this is @thm:edg-holder. If $a$ is Hölder continuous, then by @thm:esc-divergence, used in small balls, $\nabla u^1$ is bounded on compact subsets. So on each ball $B \Subset U$ we have $F = -c \nabla u^1 \in L^\infty(B)$, and @thm:edg-holder applies to $-\operatorname{div}(b \nabla u^2) = -\operatorname{div} F$ in $B$.
:::

::: solution exr:esy-density-curve
*Part 1.* For $x \ne 0$ the function $g$ is bounded near $x$, and the integral is at most $C r^n$. So $x \notin S$ for all $s < n$. At $0$ we have $r^{-s} \int_{B_r} g \, dy = \frac{n \omega_n}{n - a} \, r^{n - a - s}$. So $S = \{0\}$ for $n - a \le s < n$, and $S$ is empty for smaller $s$. Here $s > 0$, so $\mathcal{H}^s(\{0\}) = 0$, as the lemma says.

*Part 2.* Points outside of the segment are not in $S$, as in part 1. At a point $x$ of the segment the ball contains a square with the side $\sqrt2 \, r$ and lies in a square with the side $2r$. So $\int_{B_r(x)} g \, dy$ lies between two multiples of $r \int_0^r t^{-a} \, dt = \frac{r^{2-a}}{1 - a}$. Hence $S$ is the segment for $2 - a \le s < 2$. These $s$ are larger than $1$, and then $\mathcal{H}^s$ of a segment is $0$.

*Part 3.* By the lemma with $s = 1 < n$ the set $S$ has $\mathcal{H}^1(S) = 0$. A curve of positive length has $\mathcal{H}^1(\Gamma) > 0$, so it is not a subset of $S$.
:::

::: solution exr:esy-giusti-miranda-proof
*Part 1.* We have $\nabla u = \frac1r (I - \omega \otimes \omega)$. The product of this matrix with $\omega \otimes \omega$ is $0$, and with $I$ it is $\frac{n-1}{r}$. So $B : \nabla u = \frac{(n-1) p}{r}$, and the flux is $r^{-1} (a I + b \, \omega \otimes \omega)$ with
$$ a = 1 + (n - 1) p^2 , \qquad b = (n - 1) pq - 1 . $$
By @eq:esy-dg-divergence with $\gamma = 1$ the divergence is $r^{-2} \big( -a + (n - 2) b \big) \omega$, and
$$ -a + (n - 2) b = (n - 1) \big( (n - 2) pq - p^2 - 1 \big) . $$
It is $0$ if and only if @eq:esy-gm-condition holds.

*Part 2.* The entries of $\frac{z \otimes z}{1 + |z|^2}$ are smooth and at most $1$ in absolute value, so the coefficients are smooth and bounded. The form is $|\xi|^2 + (B(z) : \xi)^2 \ge |\xi|^2$. At $z = u(x)$ we have $p = 1$ and $q = \frac{2}{n-2}$, and part 1 gives $\operatorname{div}(A(u) \nabla u) = 0$ for $x \ne 0$. By @exr:esy-hedgehog-power and @prop:esb-powers $u$ is in $H^1(B_1; \mathbb{R}^n)$. The point $0$ is treated as in the proof of @thm:esy-de-giorgi: test functions that are $0$ near $0$ are dense in $H_0^1(B_1; \mathbb{R}^n)$.

*Part 3.* $|B|^2 = n p^2 + 2pq + q^2$. For $n = 3$ the condition is $q = \frac{1 + p^2}{p}$, and so $|B|^2 = 6 p^2 + 4 + \frac{1}{p^2}$. The least value is $4 + 2\sqrt6 = 8.899$, for $p^2 = \frac{1}{\sqrt6}$. Along the solution $a_1 = 1 + |B|^2 = 5 + 2\sqrt6 = 9.899$. The choice $p = 1$, $q = 2$ has $a_1 = 12$.
:::

::: solution exr:esy-plancherel
*Part 1.* Let $\zeta \in C_c^\infty(U)$, $\zeta \ne 0$, and let $u$ be the function in the exercise. Then
$$ \nabla u = -k \, \zeta \sin(k q \cdot x) \, p \otimes q + \cos(k q \cdot x) \, p \otimes \nabla \zeta . $$
Insert this into @eq:esy-garding-constant, divide by $k^2$ and let $k \to \infty$. All terms with $\nabla \zeta$ go to $0$. With $I_k = \int \zeta^2 \sin^2 (k q \cdot x) \, dx$ the rest is $I_k \, A(p \otimes q) : (p \otimes q) \ge a_0 I_k |p|^2 |q|^2 - \frac{C}{k}$. For $q \ne 0$ we have $\sin^2 s = \frac12 - \frac12 \cos 2s$, and two integrations by parts show $\int \zeta^2 \cos(2k q \cdot x) \, dx \to 0$. So $I_k \to \frac12 \int \zeta^2 \, dx > 0$.

*Part 2.* From $\widehat{\partial_j u^\beta} = 2\pi i \xi_j \hat u^\beta$ and $A \nabla u : \nabla u = \lambda (\operatorname{div} u)^2 + 2\mu |e(u)|^2$ we get
$$ \int A \nabla u : \nabla u \, dx = 4\pi^2 \int \big( \mu |\xi|^2 |\hat u|^2 + (\lambda + \mu) |\xi \cdot \hat u|^2 \big) \, d\xi , $$
since $2 |\operatorname{sym}(\hat u \otimes \xi)|^2 = |\hat u|^2 |\xi|^2 + |\xi \cdot \hat u|^2$, also for complex $\hat u$. By the inequality of Cauchy and Schwarz $|\xi \cdot \hat u|^2 \le |\xi|^2 |\hat u|^2$. So the bracket is at least $\min(\mu, \lambda + 2\mu) \, |\xi|^2 |\hat u|^2$, and $4\pi^2 \int |\xi|^2 |\hat u|^2 \, d\xi = \int |\nabla u|^2 \, dx$.

*Part 3.* With $M(\xi)$ from the proof of @thm:esy-garding the transform of $\operatorname{div}(A \nabla u)$ is $-4\pi^2 M(\xi) \hat u(\xi)$. For $z \in \mathbb{C}^N$ we saw $\operatorname{Re} (M z \cdot \bar z) \ge a_0 |\xi|^2 |z|^2$, and so $|Mz| \ge a_0 |\xi|^2 |z|$. By Plancherel's theorem
$$ \lVert \operatorname{div}(A \nabla u) \rVert^2 \ge 16 \pi^4 a_0^2 \int |\xi|^4 |\hat u|^2 \, d\xi = a_0^2 \, \lVert D^2 u \rVert^2 . $$
:::

::: solution exr:esy-no-maximum
*Part 1.* The functions $x_1 x_j$, $j \ge 2$, are harmonic, so $\Delta u = -2n \, e_1$. Moreover $\operatorname{div} u = -2x_1 + k (n - 1) x_1$. The equation is $2n\mu - (\lambda + \mu) \big( k (n - 1) - 2 \big) = 0$, so
$$ k = \frac{d}{n - 1} , \qquad d = 2 + \frac{2n\mu}{\lambda + \mu} = \frac{2 \big( (n + 1) \mu + \lambda \big)}{\lambda + \mu} . $$

*Part 2.* $u^1 = 1 - |x|^2$ is $0$ on $\partial B_1$ and $1$ at $0$.

*Part 3.* On $\partial B_1$ we have $|u|^2 = k^2 x_1^2 (1 - x_1^2)$. The maximum is $\frac{k^2}{4}$, at $x_1^2 = \frac12$. Under the hypothesis $\lambda > 0$, so $d > 0$. Then $\frac k2 < 1$ means $d < 2 (n - 1)$, that is $(n + 1) \mu + \lambda < (n - 1)(\lambda + \mu)$, and this is $2\mu < (n - 2) \lambda$. So $\max_{\partial B_1} |u| < 1 = |u(0)|$. For $n = 3$ and $\lambda = 8\mu$ we have $d = \frac83$ and a maximum of $\frac23$ on the sphere.

*Part 4.* Then the system is $-\mu \, \Delta u = 0$. Each component is harmonic and has a maximum principle, and by @exr:esy-diagonal so has $|u|$.
:::

::: solution exr:esy-diagonal
*Part 1.* Let $t^\alpha = \frac{u^\alpha}{v}$, so $\sum_\alpha (t^\alpha)^2 \le 1$. The function $s \mapsto \sqrt{\varepsilon^2 + |s|^2}$ is smooth with bounded derivatives. As in @prop:esb-chain, for a function of $N$ variables, $v \in H^1(U)$ and $\nabla v = \sum_\alpha t^\alpha \nabla u^\alpha$. In the same way $t^\alpha$ is bounded and in $H^1(U)$, with $\nabla t^\alpha = \frac1v (\nabla u^\alpha - t^\alpha \nabla v)$. Let $\varphi \in C_c^\infty(U)$, $\varphi \ge 0$. Test the equation $\alpha$ with $\varphi t^\alpha$ and add:
$$ 0 = \int a \nabla v \cdot \nabla \varphi \, dx + \int \frac{\varphi}{v} \Big( \sum_\alpha a \nabla u^\alpha \cdot \nabla u^\alpha - a \nabla v \cdot \nabla v \Big) \, dx . $$
The form $|w|_a^2 = a w \cdot w$ is the square of a norm. So $|\nabla v|_a \le \sum_\alpha |t^\alpha| \, |\nabla u^\alpha|_a \le \big( \sum_\alpha |\nabla u^\alpha|_a^2 \big)^{1/2}$, and the last bracket is not negative. Hence $\int a \nabla v \cdot \nabla \varphi \, dx \le 0$.

*Part 2.* For $\varepsilon \to 0$ we have $v \to |u|$ in $L^2$, and $|\nabla v|$ is bounded in $L^2$. So $\nabla v \to \nabla |u|$ weakly along a sequence, and the inequality stays true in the limit. The bound is @thm:edg-bounded for the subsolution $|u|$. It is a statement about one function, so $C$ depends only on $n$, $a_0$ and $a_1$.

*Part 3.* This is @thm:emx-weak-solutions for the subsolution $|u|$ and $k_0 = K$. The values of $u$ cannot leave the ball of radius $K$, although each equation alone gives only $|u^\alpha| \le K$.

*Part 4.* In the sum: $\sum_\alpha t^\alpha a \nabla u^\alpha = a \nabla v$. With different matrices $a^\alpha$ the first integral does not depend on $\nabla v$ alone. Each component is still bounded, by @thm:edg-bounded, but $|u|$ need not have a maximum principle.
:::

::: solution exr:esy-harmonic-map
*Part 1.* For small $|t|$ we have $|u + t\varphi|^2 = 1 + 2t \, u \cdot \varphi + t^2 |\varphi|^2 \ge \frac14$, and $u_t$ is a smooth function of $u$, $\varphi$ and $t$. So $\nabla u_t$ is a polynomial of degree $2$ in $t$ divided by powers of $|u + t\varphi|$, with coefficients that are at most $C (1 + |\nabla u|)$. We can take the derivative under the integral. At $t = 0$ the derivative of $u_t$ is $\psi = \varphi - (u \cdot \varphi) u$, so the derivative of $|\nabla u_t|^2$ is $2 \, \nabla u : \nabla \psi$. From $|u|^2 = 1$ we have $\sum_\alpha u^\alpha \nabla u^\alpha = 0$, and therefore
$$ \nabla u : \nabla \big( (u \cdot \varphi) u \big) = (u \cdot \varphi) |\nabla u|^2 + \sum_\alpha u^\alpha \, \nabla u^\alpha \cdot \nabla (u \cdot \varphi) = |\nabla u|^2 \, u \cdot \varphi . $$
So $\int \nabla u : \nabla \psi \, dx = 0$ is @eq:esy-harmonic-map.

*Part 2.* $\Delta (x_\alpha r^{-1}) = x_\alpha \Delta r^{-1} + 2 \, \partial_\alpha r^{-1} = (3 - n) x_\alpha r^{-3} - 2 x_\alpha r^{-3} = -(n - 1) \, r^{-2} \, \frac{x_\alpha}{r}$, and $|\nabla u|^2 = (n - 1) r^{-2}$.

*Part 3.* By @exr:esy-hedgehog-power the energy is finite, and $u \in H^1(B_1; \mathbb{R}^3)$. For $\varphi \in C_c^\infty(B_1; \mathbb{R}^3)$ that is $0$ near $0$, part 2 and one integration by parts give @eq:esy-harmonic-map. For a general $\varphi$ take functions $\xi_k$ with $0 \le \xi_k \le 1$, $\xi_k = 1$ near $0$, $\lVert \nabla \xi_k \rVert \to 0$ and $\xi_k \to 0$ almost everywhere, as in @exr:esb-point-capacity. Use the equation for $(1 - \xi_k) \varphi$, after a mollification. The left side converges since $\nabla(\xi_k \varphi) \to 0$ in $L^2$, and the right side by dominated convergence with the bound $|\nabla u|^2 \sup |\varphi|$.
:::

::: solution exr:esy-degiorgi
*Part 1.* As in @eq:esy-dg-gradient $B : \nabla u = c \, r^{-\gamma}$ with $c = p (n - \gamma) + q (1 - \gamma)$. The flux has $a = 1 + cp$ and $b = cq - \gamma$. By @eq:esy-dg-divergence the divergence is $0$ if and only if
$$ \big( p (n - \gamma) + q (1 - \gamma) \big) \, \big( (n - 1 - \gamma) q - \gamma p \big) = \gamma (n - \gamma) . $$
For $\gamma < \frac n2$ the energy is finite, and the point $0$ is passed as in the proof of @thm:esy-de-giorgi. For $\gamma = 1$ this is @eq:esy-gm-condition.

*Part 2.* For this $B$ both factors are $K (n - 1)(n - 2\gamma)$. So
$$ K^2 = \frac{\gamma (n - \gamma)}{(n - 1)^2 (n - 2\gamma)^2} . $$
The right side increases from $0$ to $\infty$ on $(0, \frac n2)$, so $\gamma$ and $K$ determine each other. The solution is unbounded for $\gamma > 1$, and this is $K > \frac{1}{(n - 2) \sqrt{n - 1}}$. De Giorgi's system has $K = 1$. In the plane this bound is infinite, in accordance with @cor:esy-plane.

*Part 3.* Here $a_0 = 1$ and $a_1 = 1 + K^2 n^2 (n - 1)$. For unbounded solutions $\frac{a_1}{a_0} > 1 + \frac{n^2}{(n - 2)^2}$, and every such number occurs. The limit is $10$ for $n = 3$, and it goes to $2$ for $n \to \infty$. By @rem:esy-close there must be a number above $1$ below which this cannot happen.

*Part 4.* The integrand is a quadratic form of the gradient with coefficients that depend on $x$, as in @eq:esy-dg-energy. The theorem for comparison is the continuity of the extremals for one function [@degiorgi1957]. Compare the exponent in the paper with @eq:esy-dg-exponent, and note that the paper has three pages.
:::

::: solution exr:esy-giusti-miranda-paper
*Part 1.* With $A_k(y) = A \big( x_k + R_k y, \, m_k + \varepsilon_k v_k(y) \big)$ we have $\operatorname{div}(A_k \nabla v_k) = 0$ in $B_1$. The integral is $\frac{R_k^2}{\varepsilon_k^2} R_k^{-n} \int_{B_{R_k}(x_k)} |\nabla u_k|^2 \, dx = 1$.

*Part 2.* The mean of $v_k$ is $0$, so by @eq:esy-poincare the sequence is bounded in $H^1(B_1; \mathbb{R}^N)$. By @thm:esm-rellich-kondrachov a subsequence converges to $v$ in $L^2$ and almost everywhere, and $\nabla v_k \to \nabla v$ weakly in $L^2$. The maps $A(x_k, m_k)$ are bounded by $a_1$, so for a subsequence they converge to a constant map $A_0$ with the same constants. By @eq:esy-modulus $|A_k(y) - A(x_k, m_k)| \le \chi(R_k^2 + \varepsilon_k^2 |v_k(y)|^2) \to 0$ almost everywhere. For a test function $\varphi$ the functions $A_k^T \nabla \varphi$ converge in $L^2$ by dominated convergence, and $\nabla v_k$ converges weakly. So $\int A_0 \nabla v : \nabla \varphi \, dy = 0$.

*Part 3.* All balls have the center $0$, and $m$ is the mean of $v$ over $B_{2\tau}$. By @lem:esy-caccioppoli (a)
$$ \int_{B_\tau} |\nabla v_k|^2 \, dy \le \frac{C}{\tau^2} \int_{B_{2\tau}} |v_k - m|^2 \, dy \to \frac{C}{\tau^2} \int_{B_{2\tau}} |v - m|^2 \, dy \le C \int_{B_{2\tau}} |\nabla v|^2 \, dy \le C \tau^n . $$
The last step is @eq:esy-decay, with $\int_{B_1} |\nabla v|^2 \, dy \le 1$. The assumption says $\tau^{2-n} \int_{B_\tau} |\nabla v_k|^2 \, dy > K \tau^2$. For $k \to \infty$ we get $K \le C$. So for $K > C$ it is impossible: if $R$ and $E(x_0, R)$ are small enough, then $E(x_0, \tau R) \le K \tau^2 E(x_0, R)$, and this is the step that the proof of @lem:esy-small-energy repeats.

*Part 4.* Write down their hypotheses on the coefficients first, and compare them with those of @thm:esy-partial. Then look for the quantity that is small on a ball at the start of the iteration, and for the lemma that measures the set where it is not small. [@giaquinta1983, Chapters IV and VI] has the indirect method of this exercise and the direct method of @sec:esy-partial.
:::

::: solution exr:esy-residual-compute
*Part 1.* The values for $p = \gamma \pm 0.02$ and $\gamma \pm 0.05$ are in @ex:esy-residual-table. The sign of the factor in @eq:esy-dg-polynomial is positive for $p < \gamma$, and there the residual points away from $0$. For $p > \gamma$ it points to $0$.

*Part 2.* Begin with the interval $[0.1, \frac n2]$ and one point $x$, and halve the interval by the sign of the product of the residual with $x$. The results are in the row for $B$.

*Part 3.* By @exr:esy-degiorgi with $K = \frac12$, $1$ and $2$ the exact values are $\frac n2 \Big( 1 - \frac{1}{\sqrt{4K^2 (n-1)^2 + 1}} \Big)$. The program finds the same numbers:

| coupling | $n = 3$ | $n = 4$ | $n = 5$ |
| --- | --- | --- | --- |
| $\frac12 B$ | $0.8292$ | $1.3675$ | $1.8937$ |
| $B$ | $1.1362$ | $1.6712$ | $2.1899$ |
| $2B$ | $1.3140$ | $1.8339$ | $2.3441$ |

All solutions are unbounded except the one for $n = 3$ and $\frac12 B$. There $|u| = |x|^{0.1708}$, and the solution is Hölder continuous.
:::

::: solution exr:esy-lean-exponent
With $\frac1s$ in place of the root we have $\gamma (n - \gamma) = \frac{n^2}{4} \big( 1 - \frac{1}{s^2} \big)$. Multiply by $s^2$ and insert $s^2 - 1 = (2n - 2)^2$.

```lean
import Mathlib

/-- The exponent of De Giorgi's example. -/
theorem de_giorgi_exponent (n s γ : ℝ) (hs : 0 < s) (h : s ^ 2 = (2 * n - 2) ^ 2 + 1)
    (hγ : γ = n / 2 * (1 - 1 / s)) :
    γ * (n - γ) * ((2 * n - 2) ^ 2 + 1) = n ^ 2 * (n - 1) ^ 2 := by
  have h1 : γ * (n - γ) * s ^ 2 = n ^ 2 / 4 * (s ^ 2 - 1) := by
    rw [hγ]
    field_simp
    ring
  rw [← h, h1, h]
  ring

/-- The number s of the text is a square root. -/
example (n : ℝ) : √((2 * n - 2) ^ 2 + 1) ^ 2 = (2 * n - 2) ^ 2 + 1 :=
  Real.sq_sqrt (by positivity)
```
:::
