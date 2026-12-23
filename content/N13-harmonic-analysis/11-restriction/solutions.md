---
title: Solutions
---

## Check your understanding

::: answer chk:hrs-opening
1. $\hat f$ is a function in $L^{p'}$. It is defined only almost everywhere, and $S^{n-1}$ has measure $0$.
2. Only for $p = 1$. For $f(x) = e^{2\pi i x \cdot \xi_0} e^{-\pi|x|^2/N^2}$ we have $\hat f(\xi_0) = N^n$, but $\lVert f \rVert_p = c N^{n/p}$.
3. For all $1 \le p \le 2$. Hölder's inequality on the support of $\mu$ bounds $\lVert \hat f \rVert_{L^2(\mu)}$ by $C \lVert \hat f \rVert_{p'}$, because $p' \ge 2$.
:::

::: answer chk:hrs-tt-star
1. $Eg(x) = \sum_j g(\xi_j) e^{2\pi i x \cdot \xi_j}$. In @fig:hrs-opening the points are in the other space: $\hat f(\xi)$ is $e^{-\pi|\xi|^2}$ times such a sum of waves with the points $-x_j$.
2. $|Eg(x)| \le \int |g| \, d\mu \le \mu(\mathbb{R}^n)^{1/2} \lVert g \rVert_{L^2(\mu)}$. The best constant is $A = \mu(\mathbb{R}^n)^{1/2}$, because equality holds for $g = 1$ and $x = 0$.
3. In the first step: the function $\overline{Rf}$, which we test against $\hat f$, is $\hat f$ itself up to the bar.
:::

::: answer chk:hrs-necessary
1. For no $n \ge 2$. The equation $\frac{n+3}{2(n+1)} = \frac{n+1}{2n}$ gives $n^2 + 3n = n^2 + 2n + 1$, so $n = 1$.
2. The thickness is $\delta^4$, so the tube has the sides $\delta^{-1}$ and $\delta^{-4}$. The condition $\delta \cdot \delta^{-5/p'} \le C \delta^{1/2}$ gives $p' \ge 10$.
3. We replace $g = 1_{S_\delta}$ by $e^{-2\pi i x_0 \cdot \xi} 1_{S_\delta}(\xi)$.
:::

::: answer chk:hrs-stein-tomas
1. For $p = 2$ we have $a = 0$, and the bound of the slices does not fall with $|t - s|$. The integral over $s$ would be $\int \varphi(s) \, ds$, which $\lVert \varphi \rVert_2$ does not bound.
2. The second bound in @eq:hrs-slice-bounds. For a hyperplane $\check\mu$ does not fall in the normal direction. The first bound is still true.
3. $\lVert f \rVert_{4/3} \ge c > 0$, because $\lVert \hat f \rVert_{L^2(\sigma)} = (4\pi)^{1/2}$.
:::

::: answer chk:hrs-paraboloid
1. $a = \frac12$, $q = 4$ and $q' = \frac43$.
2. The solution does not exist for $t < 0$, and the operators for $t > 0$ are not unitary. For $t > 0$ the bound is still true: @eq:hrs-one-time holds with the same constant, and the square in @eq:hrs-square contains the operator for the time $t + s \ge |t - s|$.
3. Only for $f = 0$. Otherwise the integral over all $t$ is infinite.
:::

::: answer chk:hrs-plane
1. $p' = 5$, so $q = \frac53$.
2. For $\theta' = \theta$ and $\theta' = \theta + \pi$. Opposite points have the sum $0$, so $\Phi$ is not one-to-one near them. Small arcs contain no opposite points.
3. For $p' = 4$ we have $r = 2$, and the kernel $|s - t|^{-1}$ in @eq:hrs-plane-energy is not integrable.
:::

::: answer chk:hrs-bochner-riesz
1. For $1 < p < \infty$. The indicator function of an interval is a combination of two shifted signs, so the bound follows from the one for the Hilbert transform. It fails for $p = 1$ and $p = \infty$.
2. It is $\sup m_a = 1$, by Plancherel's theorem.
3. Only in the bound of the inner integral in @eq:hrs-polar by @thm:hrs-stein-tomas.
:::

::: answer chk:hrs-torus
1. For the $12$ points $m = 2k$. The two circles touch at $k$, so $k + k$ is the only sum with the value $m$.
2. The number of pairs with the sum $m$ is $1, 2, \dots, N, \dots, 2, 1$. The sum of the squares is $\frac{N(2N^2 + 1)}{3}$, which is much larger than $N^2$. So no bound with a fixed constant holds for lines.
3. When it says that $k$ lies on the reflected circle. This is the condition $l = m - k \in \Lambda$.
:::

::: answer chk:hrs-computing
1. The extension operator of the measure with the mass $\frac{2\pi}{M}$ at each $\omega_j$.
2. More than $2\pi \cdot 50$, so at least $315$.
3. $b_{2k} = 4$, so $16$.
:::

## Exercises

::: solution exr:hrs-end-points
For $n = 5$: $p = \frac{12}{8} = \frac32$ and $p' = 3$. For $n = 7$: $p = \frac{16}{10} = \frac85$ and $p' = \frac83$.
:::

::: solution exr:hrs-cap
On the sphere $|\xi - e_3|^2 = 2 - 2\xi_3$. So $|\xi - e_3| \le \delta$ is the condition $1 - \xi_3 \le \frac{\delta^2}{2}$. The part of the sphere between two planes $\xi_3 = s$ and $\xi_3 = t$ has the area $2\pi(t - s)$, so $\sigma(S_\delta) = 2\pi \cdot \frac{\delta^2}{2} = \pi\delta^2$. The volume of the tube is $\pi \big( \frac{1}{12\delta} \big)^2 \cdot \frac{1}{3\delta^2} = \frac{\pi}{432 \, \delta^4}$.
:::

::: solution exr:hrs-radius
We have $\int |\hat f|^q \, d\sigma_r = r^{n-1} \int |\hat f(r\omega)|^q \, d\sigma(\omega)$. The function $\hat f(r\omega)$ is the transform of $f_r(x) = r^{-n} f(\frac xr)$ at $\omega$, and $\lVert f_r \rVert_p = r^{-n + n/p} \lVert f \rVert_p = r^{-n/p'} \lVert f \rVert_p$. The map $f \mapsto f_r$ is a bijection of $\mathcal{S}(\mathbb{R}^n)$. So the best constant is $r^{(n-1)/q - n/p'} C$. For $q = 2$ it does not depend on $r$ if $p' = \frac{2n}{n-1}$. But then $C = \infty$ by Section 11.3. In contrast, the constant of @eq:hrs-zygmund-dual on the torus is the same for all radii with $p' = 4 = \frac{2n}{n-1}$.
:::

::: solution exr:hrs-antipodes
There are six pairs: $\pm(5, 0)$, $\pm(0, 5)$, $\pm(3, 4)$, $\pm(3, -4)$, $\pm(4, 3)$ and $\pm(4, -3)$. We have $(8, 4) = (5, 0) + (3, 4)$ in two orders, so $b_{(8, 4)} = 2$. The proof of @thm:hrs-zygmund shows that there are no other pairs. For $(8, 6) = 2 \cdot (4, 3)$ we get $b_{(8, 6)} = 1$.
:::

::: solution exr:hrs-hyperplane
Let $h \in \mathcal{S}(\mathbb{R})$ with $\int h = 1$, and let $g \in \mathcal{S}(\mathbb{R}^{n-1})$ with $\hat g = 1$ on the support of $\psi$. For $f_N(x', x_n) = g(x') \, h(\frac{x_n}{N})$ we have $\lVert f_N \rVert_p = N^{1/p} \lVert g \rVert_p \lVert h \rVert_p$ and $\hat f_N(\xi', 0) = N \hat g(\xi') \hat h(0) = N$ on the support of $\psi$. So @eq:hrs-restriction gives $N \, \mu(S)^{1/q} \le C N^{1/p}$ for all $N \ge 1$, with a constant $C$ that does not depend on $N$. Since $\mu(S) > 0$, this forces $\frac1p \ge 1$.
:::

::: solution exr:hrs-tt-star
*1 implies 2.* This is @eq:hrs-dual-bounds for $q = 2$.

*2 implies 1 and 3.* Let $f \in \mathcal{S}(\mathbb{R}^n)$. The function $Rf$ is bounded, so it is in $L^2(\mu)$. We put $g = Rf$ in @eq:hrs-duality:
$$ \lVert Rf \rVert_{L^2(\mu)}^2 = \int f \, \overline{E(Rf)} \, dx \le \lVert f \rVert_p \, \lVert E(Rf) \rVert_{p'} \le A \, \lVert f \rVert_p \, \lVert Rf \rVert_{L^2(\mu)} . $$
We divide and get 1. Then $\lVert f * \check\mu \rVert_{p'} = \lVert E(Rf) \rVert_{p'} \le A \lVert Rf \rVert_{L^2(\mu)} \le A^2 \lVert f \rVert_p$, and this is 3.

*3 implies 1.* This is @eq:hrs-tt-star.
:::

::: solution exr:hrs-constant
By symmetry $E1 = \hat\sigma$. It is bounded and radial. For large $r = |x|$ @eq:hos-sphere gives $|E1(x)| \le C r^{-(n-1)/2}$. So $\int |E1|^q \, dx$ is finite if $\int_1^\infty r^{n-1-q(n-1)/2} \, dr$ is, and this holds for $q > \frac{2n}{n-1}$.

Now let $q \le \frac{2n}{n-1}$. In each interval of length $\frac12$ the set where $|{\cos(2\pi r - \frac{\pi(n-1)}{4})}| \ge \frac{\sqrt3}{2}$ has the measure $\frac16$. For $r \ge r_0$ the error term is at most $\frac12 r^{-(n-1)/2}$, so $|E1| \ge r^{-(n-1)/2}$ on these sets. Hence the integral is at least $c \sum_{j \ge j_0} j^{n-1-q(n-1)/2}$, and this sum diverges because the exponent is at least $-1$.
:::

::: solution exr:hrs-knapp
Let $\psi(\xi_0) > 0$. A translation of $\hat f$ multiplies $f$ by a function of modulus $1$, and a rotation does not change the norms. So let $\xi_0 = 0$, and let $S$ near $0$ be the graph of $h$ with $h(0) = 0$ and $\nabla h(0) = 0$. Then $|h(y)| \le C_0 |y|^2$ for $|y| \le \delta_0$, and we can take $\psi \ge c$ on this part. Let $\chi_1 \in C_c^\infty(\mathbb{R}^{n-1})$ be $1$ on the unit ball, let $\chi_2 \in C_c^\infty(\mathbb{R})$ be $1$ on $[-C_0, C_0]$, and let
$$ \hat f(\xi) = \chi_1\Big( \frac{\xi'}{\delta} \Big) \, \chi_2\Big( \frac{\xi_n}{\delta^2} \Big) \qquad (0 < \delta \le \delta_0) . $$
Then $\hat f = 1$ on the points $(y, h(y))$ with $|y| \le \delta$, so $\lVert \hat f \rVert_{L^q(\mu)} \ge c \, \delta^{(n-1)/q}$. With the function $F$ for $\delta = 1$ we have $f(x) = \delta^{n+1} F(\delta x', \delta^2 x_n)$, so $\lVert f \rVert_p = \delta^{(n+1)(1 - 1/p)} \lVert F \rVert_p = \delta^{(n+1)/p'} \lVert F \rVert_p$. The bound @eq:hrs-restriction gives $\delta^{(n-1)/q} \le C \delta^{(n+1)/p'}$ for all small $\delta$, and this is @eq:hrs-knapp-condition.
:::

::: solution exr:hrs-scaling
Take $f \ne 0$ and $f_\lambda(x) = f(\lambda x)$ for $\lambda > 0$. The solution for $f_\lambda$ is $u_\lambda(x, t) = u(\lambda x, \lambda^2 t)$. So $\lVert u_\lambda \rVert_q = \lambda^{-(n+2)/q} \lVert u \rVert_q$ and $\lVert f_\lambda \rVert_2 = \lambda^{-n/2} \lVert f \rVert_2$. The bound for $f_\lambda$ is $\lambda^{n/2 - (n+2)/q} \lVert u \rVert_q \le C \lVert f \rVert_2$, and $\lVert u \rVert_q > 0$. If the exponent of $\lambda$ is not $0$, then $\lambda \to \infty$ or $\lambda \to 0$ gives a contradiction. So $\frac{n+2}{q} = \frac n2$.
:::

::: solution exr:hrs-gaussian
Let $\beta = \operatorname{Re} \alpha > 0$, $\gamma = \operatorname{Im} \alpha$, and $z(t) = 1 + 4i\alpha t = 1 - 4\gamma t + 4i\beta t$. For $t \ne 0$ the imaginary part of $z(t)$ is not $0$, and $z(0) = 1$. So the main branch of the square root is smooth along $z(t)$. By @thm:ftr-gaussian and analytic continuation in $\alpha$, $\hat f(\xi) = (\frac\pi\alpha)^{1/2} e^{-\pi^2\xi^2/\alpha}$. We multiply by $e^{-4\pi^2 it\xi^2}$ and get $(\frac\pi\alpha)^{1/2} e^{-\pi^2\xi^2 z(t)/\alpha}$. This is the transform of
$$ u(x, t) = z(t)^{-1/2} \, e^{-\alpha x^2/z(t)} . $$
We have $\operatorname{Re} \frac{\alpha}{z} = \frac{1}{|z|^2} \operatorname{Re}(\alpha - 4i|\alpha|^2 t) = \frac{\beta}{|z|^2}$. So with $D(t) = |z(t)|^2 = 16|\alpha|^2 t^2 - 8\gamma t + 1$
$$ \int_{\mathbb{R}} |u|^6 \, dx = D^{-3/2} \int_{\mathbb{R}} e^{-6\beta x^2/D} \, dx = \Big( \frac{\pi}{6\beta} \Big)^{1/2} \frac{1}{D(t)} , \qquad \int_{\mathbb{R}} \frac{dt}{D(t)} = \frac{2\pi}{\sqrt{64|\alpha|^2 - 64\gamma^2}} = \frac{\pi}{4\beta} . $$
Since $\lVert f \rVert_2^6 = (\frac{\pi}{2\beta})^{3/2}$, the sixth power of the ratio is
$$ \Big( \frac{\pi}{6\beta} \Big)^{1/2} \cdot \frac{\pi}{4\beta} \cdot \Big( \frac{2\beta}{\pi} \Big)^{3/2} = \frac{2\sqrt2}{4\sqrt6} = \frac{1}{2\sqrt3} = 12^{-1/2} . $$
:::

::: solution exr:hrs-paraboloid
Let $\chi \in C_c^\infty(\mathbb{R}^n)$ with $\chi \ge 0$ and $\chi = 1$ for $|\xi| \le 1$, and let $\mu$ be the measure on $S$ with $\int G \, d\mu = \int G(\xi, -2\pi|\xi|^2) \, \chi(\xi) \, d\xi$. It has a smooth density with respect to $\sigma$. The Hessian of $-2\pi|\xi|^2$ is $-4\pi$ times the identity, so $S$ has nonzero Gauss curvature. In dimension $n + 1$ the dual exponent is $q = \frac{2(n+2)}{n}$. By @thm:hrs-stein-tomas and @lem:hrs-tt-star $\lVert Eg \rVert_q \le C \lVert g \rVert_{L^2(\mu)}$.

*Frequencies in the unit ball.* Let $f \in \mathcal{S}(\mathbb{R}^n)$ with $\hat f(\xi) = 0$ for $|\xi| > 1$. By @eq:hrs-schrodinger $u = Eg$ with $g(\xi, -2\pi|\xi|^2) = \hat f(\xi)$. So $\lVert u \rVert_q \le C \lVert \hat f \rVert_2 = C \lVert f \rVert_2$.

*Frequencies in a ball of radius $R$.* Let $\hat f(\xi) = 0$ for $|\xi| > R$, and $f_R(x) = f(\frac xR)$. The transform $R^n \hat f(R\xi)$ of $f_R$ is $0$ for $|\xi| > 1$, and the solution for $f_R$ is $u(\frac xR, \frac{t}{R^2})$. The first case gives
$$ R^{(n+2)/q} \, \lVert u \rVert_q \le C \, R^{n/2} \, \lVert f \rVert_2 . $$
The two powers of $R$ cancel, because $\frac{n+2}{q} = \frac n2$. So the constant does not depend on $R$.

*All $f$.* The functions of the second case for all $R$ are dense in $L^2(\mathbb{R}^n)$, and we conclude with Fatou's lemma as in the first proof.
:::

::: solution exr:hrs-cone
We use the coordinates $\xi = (r\cos\theta, r\sin\theta, r)$, in which $d\sigma = \sqrt2 \, r \, dr \, d\theta$. Let $x = (x', x_3)$ with $x' = |x'| (\cos\alpha, \sin\alpha)$. Then
$$ \hat\mu(x) = \int_1^2 e^{-2\pi i r x_3} \Big( \int_0^{2\pi} e^{-2\pi i r|x'| \cos(\theta - \alpha)} \, \psi \, d\theta \Big) \sqrt2 \, r \, dr . $$
For each $\theta$ one of $|{\sin(\theta - \alpha)}|$ and $|{\cos(\theta - \alpha)}|$ is at least $\frac{1}{\sqrt2}$. So we can cut $[0, 2\pi]$ into at most $10$ intervals. On each of them the second derivative of the phase is at least $\frac{1}{\sqrt2}$ in modulus, or the first one is, and is monotone. By @prop:hos-amplitude the inner integral is at most $C|x'|^{-1/2}$ for $|x'| \ge 1$, with $C$ independent of $r$ and $\alpha$. This proves the claim for $|x_3| \le 2|x'|$. The normals of the cone are the multiples of $(\cos\theta, \sin\theta, -1)$. So no unit vector with $|x_3| \ge 2|x'|$ is normal to $S$, and there part 2 of @thm:hos-surface-decay gives a bound by each power of $|x|$.

*The method.* The cone is a graph over the first two variables. The slices $x_3 = t$ have the norms $C$ on $L^2(\mathbb{R}^2)$ and $C|t|^{-1/2}$ from $L^1$ to $L^\infty$. With $\frac1p = \frac{1 + a}{2}$ the norm from $L^p$ to $L^{p'}$ is $C|t|^{-a/2}$, and @thm:hip-hls needs $1 - \frac a2 = \frac1p - \frac{1}{p'} = a$. So $a = \frac23$, $p = \frac65$ and $p' = 6$, as for the circle in the plane. Also $p < \frac{1}{a} = \frac32$. So the bound holds for $1 \le p \le \frac65$. The cone is flat along its lines, and a box with the sides $1$, $\delta$ and $\delta^2$ around a line shows as in @exr:hrs-knapp that no larger $p$ is possible.
:::

::: solution exr:hrs-equal
The set $\Lambda$ is symmetric, so all $b_m$ can be counted. There are $N$ ordered pairs with $k = l$. Each $m = 2k$ has $b_m = 1$, and together they give $N$. There are $N$ ordered pairs with $l = -k$, so $b_0 = N$, which gives $N^2$. The other $N(N - 2)$ ordered pairs have $k \ne \pm l$. By the proof of @thm:hrs-zygmund two of them with the same sum differ only in the order. So they give $\frac{N(N-2)}{2}$ values $m$ with $b_m = 2$, and these contribute $2N(N - 2)$. The sum is $N + N^2 + 2N^2 - 4N = 3N^2 - 3N$.

Now let $\Lambda$ be the integer points on a circle with $2z \notin \mathbb{Z}^2$. No sum $k + l$ is equal to $2z$. All $N(N-1)$ ordered pairs with $k \ne l$ give $b_m = 2$, so $\lVert P \rVert_4^4 = N + 2N(N - 1) = 2N^2 - N$.
:::

::: solution exr:hrs-critical
*The kernel is in $L^p$.* Let $g \in \mathcal{S}(\mathbb{R}^n)$ with $\hat g = 1$ on the unit ball. Then $B_1^a g = K_a$, so $K_a \in L^p$.

*A bound for the mass of the tail in $L^2$.* Let $e$ be a unit vector, $R \ge 1$, $h = \frac eR$, and let $M > a + \frac12$ be an integer. The function $(e^{2\pi i h \cdot x} - 1)^M K_a(x)$ has the transform $D(\xi) = \sum_{j=0}^M (-1)^{M-j} \binom Mj m_a(\xi - jh)$. Consider the points $\xi$ with $\frac{\xi}{|\xi|} \cdot e \le -\frac12$ and $0 < 1 - |\xi| < \frac{1}{4R}$. For $j \ge 1$
$$ |\xi - jh| \ge \Big( \xi - jh \Big) \cdot \frac{\xi}{|\xi|} \ge 1 - \frac{1}{4R} + \frac{1}{2R} > 1 , $$
so $|D(\xi)| = m_a(\xi) \ge (1 - |\xi|)^a$. We integrate over these $\xi$ and get $\lVert D \rVert_2^2 \ge c R^{-1-2a}$. By Plancherel's theorem
$$ c R^{-1-2a} \le \int_{\mathbb{R}^n} |e^{2\pi i h \cdot x} - 1|^{2M} |K_a(x)|^2 \, dx . $$
We cut the integral at $|x| = \varepsilon R$. For smaller $|x|$ the first factor is at most $(\frac{2\pi|x|}{R})^{2M}$. With @lem:hrs-kernel this part is at most
$$ C R^{-2M} \int_0^{\varepsilon R} \rho^{2M} (1 + \rho)^{-n-1-2a} \rho^{n-1} \, d\rho \le C \big( R^{-2M} + \varepsilon^{2M-1-2a} R^{-1-2a} \big) , $$
because $2M > 1 + 2a$. For a small fixed $\varepsilon$ and all large $R$ it is at most $\frac c2 R^{-1-2a}$. In the other part the first factor is at most $4^M$. So $\int_{|x| > \varepsilon R} |K_a|^2 \, dx \ge c' R^{-1-2a}$.

*From $L^2$ to $L^p$.* For $|x| > \varepsilon R$ we have $|K_a|^2 \le |K_a|^p \, (C R^{-(n+1)/2-a})^{2-p}$ by @lem:hrs-kernel. Hence
$$ \int_{|x| > \varepsilon R} |K_a|^p \, dx \ge c'' R^{-1-2a} \, R^{(2-p)(\frac{n+1}{2} + a)} = c'' R^{\, n - p(\frac{n+1}{2} + a)} . $$
Since $K_a \in L^p$, the left side tends to $0$ for $R \to \infty$. So the exponent is negative, which is $a > \frac np - \frac{n+1}{2}$.
:::

::: solution exr:hrs-foschi
By density and Fatou's lemma it is enough to take $f \in \mathcal{S}(\mathbb{R}^n)$. The Gaussians in @ex:hrs-gaussian and @exr:hrs-gaussian show that the constants cannot be smaller. We show that they are large enough.

*The case $n = 2$.* By @eq:hrs-schrodinger and @prop:plch-product the transform of $u(\cdot, t)^2$ at $\eta$ is $\int \hat f(\xi) \hat f(\eta - \xi) e^{-4\pi^2 it(|\xi|^2 + |\eta - \xi|^2)} \, d\xi$. Let $\xi = \frac\eta2 + w$. Then $|\xi|^2 + |\eta - \xi|^2 = \frac12|\eta|^2 + 2|w|^2$. We write $w$ in polar coordinates with $\lambda = |w|^2$, so $dw = \frac12 \, d\lambda \, d\theta$. Up to a factor of modulus $1$ the transform is
$$ \frac12 \int_0^\infty e^{-8\pi^2 it\lambda} \, H(\eta, \lambda) \, d\lambda , \qquad H(\eta, \lambda) = \int_0^{2\pi} \hat f(\tfrac\eta2 + w) \, \hat f(\tfrac\eta2 - w) \, d\theta . $$
We use Plancherel's theorem in $x$, and then in $t$, where $\lambda$ has the frequency $4\pi\lambda$. The Cauchy-Schwarz inequality gives $|H|^2 \le 2\pi \int_0^{2\pi} |\hat f(\frac\eta2 + w)|^2 |\hat f(\frac\eta2 - w)|^2 \, d\theta$. So
$$ \lVert u \rVert_4^4 = \frac14 \cdot \frac{1}{4\pi} \int_{\mathbb{R}^2} \int_0^\infty |H|^2 \, d\lambda \, d\eta \le \frac{2\pi}{16\pi} \cdot 2 \int_{\mathbb{R}^2} \int_{\mathbb{R}^2} |\hat f(\tfrac\eta2 + w)|^2 \, |\hat f(\tfrac\eta2 - w)|^2 \, dw \, d\eta = \frac14 \, \lVert f \rVert_2^4 . $$

*The case $n = 1$.* Let $F(\xi) = \hat f(\xi_1) \hat f(\xi_2) \hat f(\xi_3)$ for $\xi \in \mathbb{R}^3$. The transform of $u(\cdot, t)^3$ at $\eta$ is the integral of $F(\xi) \, e^{-4\pi^2 it|\xi|^2}$ over the plane $\xi_1 + \xi_2 + \xi_3 = \eta$ with respect to $d\xi_1 \, d\xi_2$. This is $\frac{1}{\sqrt3}$ times the area. Let $w \in \mathbb{R}^2$ be Cartesian coordinates of the plane with the origin at $\frac\eta3 (1, 1, 1)$. Then $|\xi|^2 = \frac{\eta^2}{3} + |w|^2$. With $\lambda = |w|^2$ and $H(\eta, \lambda) = \int_0^{2\pi} F \, d\theta$ we find in the same way, now with the frequency $2\pi\lambda$ in $t$,
$$ \lVert u \rVert_6^6 = \frac13 \cdot \frac14 \cdot \frac{1}{2\pi} \int_{\mathbb{R}} \int_0^\infty |H|^2 \, d\lambda \, d\eta \le \frac{1}{24\pi} \cdot 2\pi \cdot 2 \int_{\mathbb{R}} \int_{\mathbb{R}^2} |F|^2 \, dw \, d\eta = \frac16 \cdot \sqrt3 \, \lVert f \rVert_2^6 = 12^{-1/2} \, \lVert f \rVert_2^6 . $$
In the last step we used that two planes with the sums $\eta$ and $\eta + d\eta$ have the distance $\frac{d\eta}{\sqrt3}$.

Equality needs that $F$ does not depend on $\theta$. [@foschi2007] proves that only the functions $e^{-a|x|^2 + b \cdot x + c}$ have this property.
:::

::: solution exr:hrs-carleson-sjolin
We cite the bound on $L^4(\mathbb{R}^2)$ for all $a > 0$, and prove the rest. The index $a$ depends on $p$, so we interpolate shell by shell. Let $\varphi_k$ be the shells of @eq:hrs-shells, for the given $a$. We write $\lVert \varphi_k \rVert_{p \to p}$ for the norm on $L^p$ of the operator with the multiplier $\varphi_k$.

*A shell on $L^4$.* We claim that $\lVert \varphi_k \rVert_{4 \to 4} \le C_\varepsilon 2^{\varepsilon k}$ for $0 < \varepsilon < 1$. Let $\Psi(s) = \tilde\varphi(2^k(1 - s))$ and $\Theta(t) = \int_t^\infty (\tau - t)^{-\varepsilon} \, \Psi''(\tau) \, d\tau$. The integral $\int_s^\tau (t - s)^\varepsilon (\tau - t)^{-\varepsilon} \, dt$ is $c_\varepsilon (\tau - s)$ with a number $c_\varepsilon > 0$. So
$$ \Psi(s) = \int_s^\infty (\tau - s) \, \Psi''(\tau) \, d\tau = \frac{1}{c_\varepsilon} \int_s^\infty (t - s)^\varepsilon \, \Theta(t) \, dt , \qquad \varphi_k(\xi) = \frac{1}{c_\varepsilon} \int_0^1 (t - |\xi|^2)_+^\varepsilon \, \Theta(t) \, dt . $$
Here $y_+ = \max(y, 0)$, and $\Theta(t) = 0$ for $t > 1$. The multiplier $(t - |\xi|^2)_+^\varepsilon$ is $t^\varepsilon$ times the one of the mean of order $\varepsilon$ with the radius $\sqrt t$. By the cited bound its norm on $L^4$ is at most $C_\varepsilon$ for $0 < t \le 1$. So $\lVert \varphi_k \rVert_{4 \to 4} \le C_\varepsilon \int_0^1 |\Theta| \, dt$. The substitution $v = 2^k(1 - t)$ gives $\Theta(t) = 2^{k(1 + \varepsilon)} \theta(v)$ with $\theta(v) = \int_{-\infty}^v (v - u)^{-\varepsilon} \, \tilde\varphi''(u) \, du$. This function is $0$ for $v < \frac12$. It is locally integrable, and it is $O(v^{-2-\varepsilon})$ for large $v$, because $\int \tilde\varphi'' \, du = \int u \, \tilde\varphi'' \, du = 0$. Hence $\int_0^1 |\Theta| \, dt \le 2^{k\varepsilon} \int |\theta| \, dv$.

*A shell on $L^\infty$.* The norm is at most $\lVert \check\varphi_k \rVert_1$. For $k \ge 2$ and $n = 2$ we integrate @eq:hrs-shell-kernel with $N = 1$ over $|x| \ge 1$, and use $|\check\varphi_k| \le C2^{-k}$ for $|x| \le 1$. This gives
$$ \lVert \check\varphi_k \rVert_1 \le C \, 2^{-k} \Big( 1 + \int_{1 \le |x| \le 2^k} |x|^{-1/2} \, dx + 2^{2k} \int_{|x| > 2^k} |x|^{-5/2} \, dx \Big) \le C \, 2^{k/2} . $$

*Interpolation and sum.* Let $4 \le p \le \infty$. The Riesz-Thorin theorem gives $\lVert \varphi_k \rVert_{p \to p} \le C_\varepsilon 2^{\varepsilon k} 2^{k(\frac12 - \frac2p)}$, and $\frac12 - \frac2p = a(p)$ for $n = 2$. For $2 \le p \le 4$ we interpolate between $L^4$ and $L^2$, where the norm is at most $\max |\tilde\varphi|$, and get $C_\varepsilon 2^{\varepsilon k}$. So for $2 \le p \le \infty$
$$ \lVert B_1^a \rVert_{p \to p} \le C + \sum_{k \ge 2} 2^{-ka} \, \lVert \varphi_k \rVert_{p \to p} \le C + C_\varepsilon \sum_{k \ge 2} 2^{k(\max(a(p), 0) + \varepsilon - a)} . $$
This is finite if $\varepsilon < a - \max(a(p), 0)$. The bounds for $p \le 2$ follow by duality.
:::

::: solution exr:hrs-compute
The program `examples/N13/restriction` lists the points $k$ by $|k|^2$ and applies @alg:hrs-energy. For each $M$ with $N(M) > 0$ the result is equal to $3 - \frac{3}{N(M)}$, as @exr:hrs-equal says. The largest number of points is $48$. It occurs for $M = 5525 = 5^2 \cdot 13 \cdot 17$ and for $M = 9425 = 5^2 \cdot 13 \cdot 29$. The largest value is $3 - \frac{3}{48} = 2.9375$.

No other coefficients give more on a circle around $0$ with $N$ points. Let $A = \sum_k |c_k|^2$. For each of the $\frac N2$ pairs $\{k, -k\}$ let $s = |c_k|^2 + |c_{-k}|^2$ and $g = |c_k| |c_{-k}|$, so $g \le \frac s2$. The sum of $s$ over the pairs is $A$. In the proof of @thm:hrs-zygmund the sums $m \ne 0$ give at most $2A^2 - \sum_k |c_k|^4 - 4 \sum g^2 = 2A^2 - \sum s^2 - 2 \sum g^2$, and $|b_0| \le 2 \sum g$. So
$$ \lVert P \rVert_4^4 \le 2A^2 - \sum s^2 - 2 \sum g^2 + 4 \Big( \sum g \Big)^2 . $$
The right side grows with each $g$. We put $g = \frac s2$ and use $\sum s^2 \ge \frac2N A^2$. This gives $\lVert P \rVert_4^4 \le 3A^2 - \frac32 \sum s^2 \le (3 - \frac3N) A^2$. For all circles together the number $3$ is still the best one, because $3 - \frac3N$ tends to $3$.
:::

::: solution exr:hrs-lean
In Mathlib the first part is a theorem of plane geometry. The set `L` of the $12$ points and the count are finite, so `decide` proves the rest.

```lean
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Geometry.Euclidean.Basic
import Mathlib.Tactic.NormNum

open EuclideanGeometry

/-- Two different circles in the plane have at most two common points. -/
theorem common_point {z w k l p : EuclideanSpace ℝ (Fin 2)} {r : ℝ}
    (hzw : z ≠ w) (hkl : k ≠ l)
    (hk : dist k z = r) (hl : dist l z = r) (hp : dist p z = r)
    (hk' : dist k w = r) (hl' : dist l w = r) (hp' : dist p w = r) :
    p = k ∨ p = l :=
  eq_of_dist_eq_of_dist_eq_of_finrank_eq_two (by simp) hzw hkl
    hk hl hp hk' hl' hp'

/-- The integer points on the circle with radius 5 around 0. -/
def L : Finset (ℤ × ℤ) :=
  (Finset.Icc (-5) 5 ×ˢ Finset.Icc (-5) 5).filter fun k => k.1 ^ 2 + k.2 ^ 2 = 25

example : L.card = 12 := by decide +kernel

theorem count :
    ∑ m ∈ (L ×ˢ L).image (fun p => p.1 + p.2),
      ((L ×ˢ L).filter fun p => p.1 + p.2 = m).card ^ 2 = 396 := by
  decide +kernel
```

The code was checked with Lean 4.36.0 and Mathlib. The option `+kernel` leaves the evaluation to the kernel.
:::
