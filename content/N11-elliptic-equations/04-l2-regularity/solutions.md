---
title: Solutions
---

## Answers to the checks

::: answer chk:edq-opening
1. The function has no compact support. Boundary terms appear in the integrations by parts, and here they are not $0$.
2. $\Delta u = -5u$ and $\int u^2 \, dx = \pi^2$, so the right side is $25 \pi^2$. On the left the squares of $\partial_{11} u$ and $\partial_{22} u$ give $\pi^2$ and $16 \pi^2$, and the mixed derivative $2 \cos x \cos 2y$ gives $2 \cdot 4 \pi^2$. The sum is $25 \pi^2$. The function is periodic, so the boundary terms on opposite sides cancel.
3. No. $u' = \frac qA$ with a constant $q \ne 0$, and near $0$ the derivative $u''$ has the size $\frac{|q|}{2 \sqrt{|x|}}$. Its square is not integrable.
:::

::: answer chk:edq-quotients
1. $D^h u(x) = 2x + h$, and the limit is $2x$.
2. All open sets $V \subset U$, also $V = U$.
3. In the last step. For $p > 1$ we have $p' < \infty$, so test functions are dense in $L^{p'}$, and each bounded functional on $L^{p'}$ is a function in $L^p$.
4. Yes. The proof takes a limit $h \to 0$, and a sequence is enough for it.
:::

::: answer chk:edq-caccioppoli
1. $\zeta^2 (u - m)$ is in $H^1$ and has compact support in $B_R$, so it is in $H_0^1(B_R)$. The function $u - m$ need not be $0$ on $\partial B_R$.
2. The mean of $u$ over $B_R$.
3. $\int |\nabla u_k|^2 \, dx = \int_{\partial B_1} u_k \, \partial_r u_k \, dS = k \int_0^{2\pi} \cos^2 k\theta \, d\theta = \pi k$, since $u_k$ is harmonic.
:::

::: answer chk:edq-interior
1. For $n = 3$ yes: $u \in H^2$ on each ball, and $H^2 \subset C^{0,1/2}$. For $n = 4$ we are in the limit case $kp = n$ of @thm:esm-embedding. Then $u$ is in all $L^q$ with $q < \infty$ on balls, but need not be continuous.
2. In the bound $|D_k^h A| \le K$ in the second term on the right of @eq:edq-main.
3. $f$ is in $L^2$ and not in $H^1$. So we get $u \in H^2$ on each smaller disc. In each open half $f$ is smooth, so $u$ is smooth there.
4. The second function has no compact support, so it is not an allowed test function.
:::

::: answer chk:edq-boundary
1. The shift moves the flat side. The shifted function is not $0$ there, and for one sign of $h$ it is not defined near the flat side.
2. $D\Phi^{-1} = \begin{pmatrix} 1 & 0 \\ -y_1 & 1 \end{pmatrix}$, so $\tilde A = \begin{pmatrix} 1 & -y_1 \\ -y_1 & 1 + y_1^2 \end{pmatrix}$. At $y_1 = 0$ it is the unit matrix.
3. $\tilde A$ must be Lipschitz, and the chain rule for $u = w \circ \Phi^{-1}$ needs bounded second derivatives of $\Phi^{-1}$. A Lipschitz gradient of $\psi$ is enough for both.
4. For all $\gamma < 1$, because $H^2(U) \subset C^{0,\gamma}(\bar U)$ in the plane.
:::

::: answer chk:edq-classical
1. Yes: $u = \frac{1}{2\pi^2} \sin \pi x_1 \sin \pi x_2$. A corner makes trouble for most data, not for all.
2. $u = \frac14 (1 - |x|^2)$, a polynomial.
3. The proof subtracts $G$ inside $U$, and $LG$ must be smooth up to the boundary. For a smooth boundary each smooth function on $\partial U$ has such an extension.
:::

::: answer chk:edq-corners
1. The domain has the angle $\frac{3\pi}{2}$ at the corners of the hole. So the smallest exponent is $\frac23$. At the corners of the hexagon it is $\frac32$.
2. For $\alpha \ge 1$ the gradient is bounded, and all $p$ are allowed. For $\alpha < 1$ we need $p(1 - \alpha) < 2$. The second derivatives have the size $r^{\alpha - 2}$, for $\alpha \ne 1$. For $\alpha < 2$, $\alpha \ne 1$, we need $p < \frac{2}{2 - \alpha}$. For $\alpha \ge 2$ all $p$ are allowed.
3. $\Delta v = -2n$, $|D^2 v|^2 = 4n$, $\partial_\nu v = -2$ and $H = n - 1$. With $|\partial B_1| = n |B_1|$ both sides are $4n^2 |B_1|$.
4. The function $s$ does not vanish near the boundary of $S_\omega$. If we multiply it by $\eta$, the Laplacian is not $0$ any more. Moreover $\eta s \notin H^2$, and the identity needs $H_0^2$.
:::

::: answer chk:edq-fem
1. $\alpha = \frac12$. So the order is $\frac12$ in the energy norm and $1$ in $L^2$. Each $g > 2$ repairs them.
2. For $u$ in the first bound, and for $z$ in the second one.
3. $z$ still has the right side $e \in L^2(U)$. So $\lVert e \rVert \le C h \lVert \nabla e \rVert$. The error in $L^2$ is better than the energy error by one factor $h$, although the energy error itself may be of no order at all.
:::

## Solutions to the exercises

::: solution exr:edq-square-root
For $x \ge 0$ the quotient is $2x + h$, and for $x \le -h$ it is $-2x - h$. For $x = -\tau h$ with $0 < \tau < 1$ it is $h ((1 - \tau)^2 + \tau^2)$, and its difference to $2|x| = 2 \tau h$ is $h (1 - 4\tau + 2\tau^2)$. So everywhere $|D^h u - 2|x|| \le h$. The weak second derivative is $2 \operatorname{sign} x$. It is bounded, so $u \in H^2$ on each bounded interval, and $u$ is not of class $C^2$.
:::

::: solution exr:edq-angles
Each derivative of the order $k$ has the size $r^{\alpha - k}$ with the factor $\alpha (\alpha - 1) \cdots (\alpha - k + 1)$. The gradient is continuous at $0$ for $\alpha \ge 1$, that is, for $\omega \le \pi$. The square of the third derivatives is integrable if $2(\alpha - 3) > -2$, that is, for $\alpha > 2$ and $\omega < \frac\pi2$, or if the factor is $0$. The factor is $0$ for $\alpha = 1$ and $\alpha = 2$: $s = x_2$ and $s = 2 x_1 x_2$. So $s \in H^3$ for $\omega \le \frac\pi2$ and for $\omega = \pi$.
:::

::: solution exr:edq-saddle
$|\nabla u|^2 = 4 |x|^2$, so the left side is $4 \int_0^r 2\pi t^3 \, dt = 2 \pi r^4$. With $u = |x|^2 \cos 2\theta$ we get $\int_{B_{2r}} u^2 \, dx = \pi \int_0^{2r} t^5 \, dt = \frac{32}{3} \pi r^6$. For $A = I$ the constant is $17$, so the right side is $\frac{544}{3} \pi r^4$. It is larger by the factor $\frac{272}{3} \approx 91$.
:::

::: solution exr:edq-line
The weak equation $\int_0^1 u' \varphi' \, dx = \int_0^1 f \varphi \, dx$ for all test functions $\varphi$ is the definition of $(u')' = -f$. Since $u'$ and $f$ are in $L^2(0, 1)$, we have $u' \in H^1(0, 1)$.

For $f = x^{-1/4}$ two integrations give $u = -\frac{16}{21} x^{7/4} + c x$, and $u(1) = 0$ gives $u = \frac{16}{21} ( x - x^{7/4} )$. The function $u'' = -x^{-1/4}$ is not bounded, so $u \notin C^2[0, 1]$.
:::

::: solution exr:edq-fourier
The Fourier transform of $D_k^h u$ is $m_h \hat u$ with $m_h(\xi) = \frac1h ( e^{2\pi i h \xi_k} - 1 )$. We have $|m_h(\xi)| \le 2\pi |\xi_k|$ and $m_h(\xi) \to 2\pi i \xi_k$ for $h \to 0$. By Plancherel's theorem and Fatou's lemma
$$ \int |2\pi \xi_k|^2 \, |\hat u|^2 \, d\xi \le \liminf_j \int |m_{h_j}|^2 \, |\hat u|^2 \, d\xi = \liminf_j \lVert D_k^{h_j} u \rVert^2 \le K^2 . $$
So $2\pi i \xi_k \hat u \in L^2$. It is the transform of the weak derivative $\partial_k u$, and its norm is at most $K$. If $\partial_k u \in L^2$, then $|2\pi \xi_k|^2 |\hat u|^2$ is integrable and dominates $|m_h|^2 |\hat u|^2$. So $\lVert D_k^h u \rVert \to \lVert \partial_k u \rVert$ by dominated convergence.
:::

::: solution exr:edq-rectangle
*Finite sums.* Let $v = \sum c_{jk} \sin \frac{j\pi x_1}{a} \sin \frac{k\pi x_2}{b}$ be a finite sum, and put $p = \frac{j\pi}{a}$, $q = \frac{k\pi}{b}$. The products of sines are orthogonal, and so are the products of cosines in $\partial_{12} v$. All have the square of the norm $\frac{ab}{4}$. So
$$ \int_U |D^2 v|^2 \, dx = \frac{ab}{4} \sum c_{jk}^2 ( p^4 + 2 p^2 q^2 + q^4 ) = \frac{ab}{4} \sum c_{jk}^2 (p^2 + q^2)^2 = \int_U (\Delta v)^2 \, dx . $$

*The limit.* Let $f = -\Delta u \in L^2(U)$. The products of sines are a complete orthogonal system, so the partial sums $f_N$ of the sine series converge to $f$ in $L^2(U)$. Divide the coefficients of $f_N$ by $p^2 + q^2$ to get finite sums $v_N$ with $-\Delta v_N = f_N$. By the first part, applied to $v_N - v_M$, and by @eq:ewk-estimate-zero they are a Cauchy sequence in $H^2(U)$. The limit $v \in H^2(U) \cap H_0^1(U)$ satisfies $-\Delta v = f$. The weak solution is unique, so $v = u$. The identity passes to the limit.
:::

::: solution exr:edq-liouville
Let $|u| \le M$. All derivatives of $u$ are harmonic. For a harmonic function $v$ the inequality @eq:edq-caccioppoli gives $\int_{B_r} |\nabla v|^2 \, dx \le \frac{17}{r^2} \int_{B_{2r}} v^2 \, dx$. We use it $k$ times, first for the derivatives of the order $k - 1$ and last for $u$ in the largest ball:
$$ \int_{B_r} |D^k u|^2 \, dx \le \frac{C}{r^{2k}} \int_{B_{2^k r}} u^2 \, dx \le C' M^2 r^{n - 2k} . $$
Take $2k > n$ and let $r \to \infty$. Then $D^k u = 0$, so $u$ is a polynomial. A bounded polynomial is constant.
:::

::: solution exr:edq-lipschitz-wall
The flux $q = a u'$ is constant, and $1 = \int_0^1 u' \, dx = q \int_0^1 \frac{dx}{a} = 2 q \ln \frac32$. So $u' = \frac{q}{a}$ with $q = 1.233$. This is Lipschitz, so $u \in H^2(0, 1)$. We have $u'' = -\frac{q a'}{a^2}$, which is $\frac{q}{a^2}$ for $x < \frac12$ and $-\frac{q}{a^2}$ for $x > \frac12$. At $x = \frac12$ it jumps from $q$ to $-q$. So $u$ is not of class $C^2$, and $u''$ has no weak derivative in $L^2$.

The example completes @thm:edq-interior-smooth: for $u \in H^3$ a Lipschitz coefficient is not enough, although $f = 0$.
:::

::: solution exr:edq-neumann
*Part 1.* A shift along the plane maps $U$ to itself, so $v \in H^1(U)$, and @eq:edq-parts holds on $U$ for the direction $l$. With $w = D_l^h u$ the equation gives
$$ \lVert \nabla w \rVert^2 + \lVert w \rVert^2 = -\int_U f \, D_l^{-h} w \, dx \le \lVert f \rVert \, \lVert \partial_l w \rVert \le \lVert f \rVert \, \lVert \nabla w \rVert , $$
where we used @eq:edq-easy. So $\lVert D_l^h \nabla u \rVert \le \lVert f \rVert$ for all $h$. By @prop:edq-quotients $\partial_l \nabla u \in L^2(U)$. It is the weak limit of the quotients, so its norm is at most $\lVert f \rVert$.

*Part 2.* For test functions the equation says $-\Delta u + u = f$ in the weak sense. So $\partial_{nn} u = u - f - \sum_{l < n} \partial_{ll} u \in L^2(U)$, and $u \in H^2(U)$. Now let $v$ be the restriction of a function in $C_c^\infty(\mathbb{R}^n)$. By @cor:esb-green in a half-ball that contains the support of $v$, with $\nu = -e_n$ on the flat side,
$$ \int_U f v \, dx = \int_U (\nabla u \cdot \nabla v + u v) \, dx = \int_U (-\Delta u + u) v \, dx - \int_{\partial U} v \, \partial_n u \, dS . $$
So $\int_{\partial U} v \, \partial_n u \, dS = 0$ for all these $v$, and $\partial_n u = 0$ on $\partial U$.
:::

::: solution exr:edq-hole
*Part 1.* Let $Q = B_{2\rho} \setminus \bar B_\rho$. By the last sentence of @prop:edq-caccioppoli with $m = u_Q$, $\int_{B_\rho} |\nabla u|^2 \, dx \le \frac{C}{\rho^2} \int_Q |u - u_Q|^2 \, dx$. For $n \ge 2$ the ring $Q$ is a connected Lipschitz domain. By @thm:esm-poincare-wirtinger and scaling the last integral is at most $C' \rho^2 \int_Q |\nabla u|^2 \, dx$, where $C'$ depends only on $n$.

*Part 2.* Let $\varphi(\rho) = \int_{B_\rho} |\nabla u|^2 \, dx$. After the addition, $(1 + C_1) \, \varphi(\rho) \le C_1 \, \varphi(2\rho)$. So $\varphi(\rho) \le \vartheta \, \varphi(2\rho)$ with $\vartheta = \frac{C_1}{1 + C_1} < 1$. Write $\vartheta = 2^{-2\alpha}$. For $r \le R$ choose $k \ge 0$ with $2^{-k-1} R < r \le 2^{-k} R$. Then
$$ \varphi(r) \le \varphi(2^{-k} R) \le \vartheta^k \varphi(R) = 2^{-2\alpha k} \varphi(R) \le \Big( \frac{2r}{R} \Big)^{2\alpha} \varphi(R) . $$
So $C = 2^{2\alpha} = \frac1\vartheta$. The exponent $\alpha$ is small if $\frac{a_1}{a_0}$ is large.
:::

::: solution exr:edq-curvature-neumann
In the proof of @lem:edq-curvature only the boundary term changes. Let $\tau$ be the unit tangent vector. Then $\partial_\tau \nu = H \tau$: for a disc of the radius $R$ both sides are $\frac1R \tau$. Now $\nabla v = (\partial_\tau v) \, \tau$ on $\partial U$, so
$$ X \cdot \nu = \Delta v \, \partial_\nu v - (D^2 v) \nabla v \cdot \nu = -\partial_\tau v \, (D^2 v) \tau \cdot \nu . $$
Differentiate $\nabla v \cdot \nu = 0$ along the boundary: $(D^2 v) \tau \cdot \nu + \nabla v \cdot H \tau = 0$. So $(D^2 v) \tau \cdot \nu = -H \, \partial_\tau v$ and $X \cdot \nu = H (\partial_\tau v)^2$.

In a smooth convex domain $\lVert D^2 v \rVert \le \lVert \Delta v \rVert$ follows for the solutions of the Neumann problem that are of class $C^3$ on $\bar U$. As in @thm:edq-convex one can expect $H^2$ for all convex domains, and this is true.
:::

::: solution exr:edq-mixed
The function $r^\beta g(\theta)$ is harmonic if $g'' = -\beta^2 g$. With $g(0) = 0$ we get $g = \sin \beta\theta$, and $g'(\omega) = 0$ gives $\cos \beta\omega = 0$. The smallest $\beta$ is $\frac{\pi}{2\omega}$. As in @prop:edq-corner, $r^\beta \sin \beta\theta \in H^2$ if and only if $\beta \ge 1$, that is, $\omega \le \frac\pi2$.

On a straight side $\omega = \pi$ and $\beta = \frac12$. The gradient grows like $r^{-1/2}$, as at the tip of a crack, although the boundary has no corner at all. The change of the condition is as bad as a slit.
:::

::: solution exr:edq-drift
By @thm:edq-interior $u \in H^2(B_\rho)$ for $\rho < R$, and $\Delta u = b \cdot \nabla u$ almost everywhere. Let $\zeta \in C_c^\infty(B_R)$ with $\zeta = 1$ on $B_{R/2}$, $|\nabla \zeta| \le \frac CR$ and $|\Delta \zeta| \le \frac{C}{R^2}$. Let $m$ be the mean of $u$ over $B_R$, and $w = \zeta (u - m)$. This function has compact support in $B_R$, so $w \in H_0^2(B_R)$, and
$$ \Delta w = \zeta \, b \cdot \nabla u + 2 \nabla \zeta \cdot \nabla u + (u - m) \, \Delta \zeta . $$
By @cor:esm-sobolev-poincare $\lVert u - m \rVert \le C R \lVert \nabla u \rVert$. So @lem:ewk-hessian gives
$$ \lVert D^2 u \rVert_{L^2(B_{R/2})} \le \lVert D^2 w \rVert = \lVert \Delta w \rVert \le \Big( M + \frac CR \Big) \lVert \nabla u \rVert_{L^2(B_R)} . $$

*Example.* For $n = 1$ and $b = \operatorname{sign} x$ the equation is $u'' = b u'$, and $u' = e^{|x|}$ is a solution. Then $u'' = \operatorname{sign}(x) \, e^{|x|}$ jumps at $0$, so $u \notin H^3$.
:::

::: solution exr:edq-plate
The weak equation says $\int_U w \, \Delta \varphi \, dx = \int_U f \varphi \, dx$ for test functions, so $\Delta w = f$ in the sense of distributions. Let $V \Subset W \Subset U$, and let $w_\varepsilon = w * \rho_\varepsilon$. For small $\varepsilon$ this is smooth on $\bar W$ with $\Delta w_\varepsilon = f * \rho_\varepsilon$. By @eq:edq-interior on $V \Subset W$
$$ \lVert w_\varepsilon \rVert_{H^2(V)} \le C \big( \lVert f * \rho_\varepsilon \rVert_{L^2(W)} + \lVert w_\varepsilon \rVert_{L^2(W)} \big) \le C ( \lVert f \rVert + \lVert w \rVert ) . $$
A subsequence converges weakly in $H^2(V)$, and its limit is $w$. So $w \in H^2(V)$ for each $V \Subset U$. Now $u$ is a weak solution of $-\Delta u = -w$, and @thm:edq-interior-smooth with $k = 2$ gives $u \in H^4(V)$.
:::

::: solution exr:edq-nirenberg
*Part 1.* By the product rule $a(\zeta u, v) - a(u, \zeta v)$ is a sum of two kinds of terms. The first kind is $\int a_{\alpha\gamma} \, \partial^\alpha u \, \eta \, \partial^\delta v \, dx$ with $|\delta| \le m - 1$ and a derivative $\eta$ of $\zeta$. It is at most $C \lVert u \rVert_{H^m} \lVert v \rVert_{H^{m-1}}$. The second kind is $\int a_{\alpha\gamma} \, \eta \, \partial^\beta u \, \partial^\gamma v \, dx$ with $|\beta| \le m - 1$ and $|\gamma| = m$. The function $a_{\alpha\gamma} \, \eta \, \partial^\beta u$ is in $H_0^1(W)$ because $a_{\alpha\gamma}$ is Lipschitz. So we can move one derivative from $v$ to it, and the bound is the same. Finally $a(u, \zeta v) = \int f \zeta v \, dx$ is at most $C \lVert f \rVert \, \lVert v \rVert_{H^{m-1}}$.

*Part 2.* Let $z = D_k^h w$ and $v = D_k^{-h} z$. For small $h$ both have compact support in $W$. By @eq:edq-parts and rule 1 of @lem:edq-rules
$$ -a(w, v) = \sum_{\alpha, \gamma} \int a_{\alpha\gamma}^h \, \partial^\alpha z \, \partial^\gamma z \, dx + \sum_{\alpha, \gamma} \int (D_k^h a_{\alpha\gamma}) \, \partial^\alpha w \, \partial^\gamma z \, dx . $$
A shift of the variable turns the first sum into $a(z^{-h}, z^{-h})$ with the shifted function $z^{-h}(x) = z(x - h e_k)$. By Gårding's inequality it is at least $c_0 \lVert z \rVert_{H^m}^2 - C_0 \lVert z \rVert^2$. The second sum is at most $C \lVert w \rVert_{H^m} \lVert z \rVert_{H^m}$. By @eq:edq-easy, $\lVert v \rVert_{H^{m-1}} \le \lVert z \rVert_{H^m}$ and $\lVert z \rVert \le \lVert \partial_k w \rVert \le C K$. With part 1
$$ c_0 \lVert z \rVert_{H^m}^2 \le C K \lVert z \rVert_{H^m} + C K^2 , $$
and so $\lVert z \rVert_{H^m} \le C K$.

*Part 3.* Take $\zeta = 1$ on $V$. By @prop:edq-quotients, applied to $\partial^\alpha w$ with $|\alpha| = m$, all $\partial_k \partial^\alpha u$ are in $L^2(V)$.
:::

::: solution exr:edq-polygon
*Part 1.* Extend $u$ and $f$ by $0$ to $r \ge 1$. Then $-\Delta u = f$ holds in the whole infinite sector, because $u = 0$ for $r > \frac12$. The functions $\sin \beta_j \theta$ are orthogonal on $(0, \omega)$. Test the equation with $\varphi(r) \sin \beta_j \theta$ to get $(r \partial_r)^2 u_j - \beta_j^2 u_j = -r^2 f_j$. In the variable $t$ we have $r \partial_r = \partial_t$, and $\partial_t (e^t y_j) = e^t (\partial_t + 1) y_j$. Divide by $r$. Moreover $\int |f|^2 \, dx = \frac\omega2 \sum_j \int f_j^2 \, r \, dr = \frac\omega2 \sum_j \int g_j^2 \, dt$.

*Part 2.* Let $\tau$ be the variable of the Fourier transform, with $\partial_t$ turned into $i\tau$. We need $\hat{\tilde y}_j = m_j \hat g_j$ with
$$ m_j(\tau) = \frac{-1}{(1 + i\tau)^2 - \beta_j^2} , \qquad |m_j|^{-1} = |\beta_j - 1 - i\tau| \; |\beta_j + 1 + i\tau| . $$
The product is at least $|\beta_j - 1| (\beta_j + 1)$, at least $|\tau| (\beta_j + 1)$, and at least $\tau^2$. Here $\beta_1 = \alpha < 1$, and $\beta_j \ge 2\alpha > 1$ for $j \ge 2$, since $\omega < 2\pi$. So $\frac{\beta_j}{|\beta_j - 1|}$ is bounded by a constant that depends only on $\alpha$. Hence $\beta_j^2 |m_j|$, $\beta_j |\tau| |m_j|$ and $\tau^2 |m_j|$ are bounded uniformly in $j$ and $\tau$. By Plancherel's theorem the three functions have norms of at most $C \lVert g_j \rVert$.

*Part 3.* The difference $d = y_j - \tilde y_j$ solves the equation with the right side $0$, so $d = a e^{(\beta_j - 1)t} + b e^{-(\beta_j + 1)t}$. Since $\nabla u \in L^2$, the integral $\int \beta_j^2 u_j^2 \, dt = \int \beta_j^2 \frac{u_j^2}{r^2} \, r \, dr$ is finite. So $e^t y_j$ is in $L^2(-\infty, 0)$, and so is $e^t \tilde y_j$. Then $a e^{\beta_j t} + b e^{-\beta_j t}$ is in this space, and $b = 0$. For $t > 0$ we have $y_j = 0$, so $d = -\tilde y_j \in L^2(0, \infty)$. If $\beta_j > 1$, this gives $a = 0$. For $j = 1$ the exponent $\alpha - 1$ is negative, and $a$ can be any number. So $u_1 = r \tilde y_1 + a r^\alpha$, and we put $c = a$.

Now $u - cs = \sum_j r \tilde y_j \sin \beta_j \theta$ in $S_\omega$. The functions $\partial_{rr}$, $\frac1r \partial_r$, $\frac{1}{r^2} \partial_{\theta\theta}$, $\frac1r \partial_{r\theta}$ and $\frac{1}{r^2} \partial_\theta$ of it are series whose coefficients are $\frac1r$ times combinations of $\tilde y_j''$, $\beta_j \tilde y_j'$, $\beta_j^2 \tilde y_j$ and lower terms. By part 2 the sum of the squares of their norms is at most $C \sum_j \lVert g_j \rVert^2 \le C \lVert f \rVert^2$. The second derivatives in $x_1$ and $x_2$ are combinations of these five functions with bounded coefficients. So $u - cs \in H^2(S_\omega)$.
:::

::: solution exr:edq-grading
*Part 1.* The order in the energy norm is $\alpha$. The last two rows give $\log_2 \frac{0.0502}{0.0318} = 0.66$, and the sequence $0.65$, $0.65$, $0.66$ rises slowly to $\frac23$.

*Part 2.* The triangles at the corner have the size $h^g$, so their energy error is of the order $h^{g\alpha}$. For $g < \frac32$ this is $h^{2g/3}$. The integral @eq:edq-graded, taken from $r = h^g$ on, gives the same order. For $g = 1.25$ we expect $0.83$. For $g = 1.5$ we expect the order $1$, with an extra factor $\sqrt{|\log h|}$, because the integral grows like a logarithm.

| $m$ | $g = 1.25$ | order | $g = 1.5$ | order |
| --- | --- | --- | --- | --- |
| $8$ | $0.0992$ | | $0.0854$ | |
| $16$ | $0.0579$ | $0.78$ | $0.0469$ | $0.87$ |
| $32$ | $0.0335$ | $0.79$ | $0.0254$ | $0.89$ |
| $64$ | $0.0193$ | $0.80$ | $0.0136$ | $0.90$ |

The orders rise slowly to the expected values.
:::

::: solution exr:edq-lean-parts
Split the difference, shift the first sum by $1$, and put the sums together again. Each step needs that the sums have only finitely many terms, and the support of $v$ gives this.

```lean
import Mathlib

theorem sum_by_parts (u v : ℤ → ℝ) (hv : v.support.Finite) :
    ∑ᶠ x, u x * (v (x + 1) - v x) = ∑ᶠ x, v x * (u (x - 1) - u x) := by
  have h₁ : (Function.support fun x => u x * v x).Finite :=
    hv.subset fun x hx => right_ne_zero_of_mul hx
  have h₂ : (Function.support fun x => u (x - 1) * v x).Finite :=
    hv.subset fun x hx => right_ne_zero_of_mul hx
  have h₃ : (Function.support fun x => u x * v (x + 1)).Finite := by
    refine (hv.preimage (f := fun x : ℤ => x + 1) (by intro a _ b _ h; simpa using h)).subset ?_
    intro x hx
    exact right_ne_zero_of_mul hx
  have shift : ∑ᶠ x, u x * v (x + 1) = ∑ᶠ x, u (x - 1) * v x := by
    rw [← finsum_comp_equiv (Equiv.addRight (1 : ℤ)) (f := fun x => u (x - 1) * v x)]
    simp
  calc ∑ᶠ x, u x * (v (x + 1) - v x)
      = ∑ᶠ x, (u x * v (x + 1) - u x * v x) := by simp only [mul_sub]
    _ = ∑ᶠ x, u (x - 1) * v x - ∑ᶠ x, u x * v x := by
        rw [finsum_sub_distrib h₃ h₁, shift]
    _ = ∑ᶠ x, (u (x - 1) * v x - u x * v x) := (finsum_sub_distrib h₂ h₁).symm
    _ = ∑ᶠ x, v x * (u (x - 1) - u x) := by congr 1; ext x; ring
```
:::
