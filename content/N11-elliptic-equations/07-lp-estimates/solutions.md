---
title: Solutions
---

## Answers to the checks

::: answer chk:ecz-opening
1. $\partial_{11} (xy \log r) = \frac{3xy}{r^2} - \frac{2x^3 y}{r^4}$ and $\partial_{22} (xy \log r) = \frac{3xy}{r^2} - \frac{2xy^3}{r^4}$. Both are bounded. Only the mixed derivative is not.
2. The sum of the two is $\frac{6xy}{r^2} - \frac{2xy}{r^2} = \frac{4xy}{r^2} = 2 \sin 2\theta$. Its absolute value is $2$ on the two diagonals.
3. By two integrations by parts $\int (\partial_{12} u)^2 = \int \partial_{11} u \, \partial_{22} u$, and $4ab \le (a + b)^2$. So $4 \int (\partial_{12} u)^2 \le \int (\Delta u)^2$.
4. No. The set where $|\partial_{12} \Phi| > t$ is contained in $\{ r^2 < \frac{1}{2\pi t} \}$, and its measure is at most $\frac{1}{2t}$. The integral over it is infinite all the same.
:::

::: answer chk:ecz-cubes
1. At both heights there is one interval, $(0, \frac12)$, with the mean $1$. The mean $\frac12$ over $(0, 1)$ is not above $\frac12$.
2. $(0, \frac18)$. The mean over $(0, 2^{-k})$ is $2 \cdot 2^{k/2}$, and $k = 3$ is the first $k$ for which it is above $4$.
3. If the mean over $Q_0$ is above $t$, the cube $Q_0$ would have to stop, and there is no larger cube to bound its mean by $2^n t$.
4. Let $Q$ stop at the height $t$. Its mean is above $s$ too. So in the chain of cubes from $Q_0$ down to $Q$ there is a first one whose mean is above $s$. It stops at the height $s$. For $\mathbb{R}^n$ use the same grid for both heights.
:::

::: answer chk:ecz-weak-bound
1. $\omega_2 = \pi$, so the formula gives $\frac{1}{2\pi} \cdot \frac{2xy}{r^4}$. The gradient is homogeneous of degree $-3$ and bounded on the unit circle.
2. In polar coordinates it is the set $r^2 < \frac{|\cos\theta \sin\theta|}{\pi t}$. Its measure is $\frac{1}{\pi t}$. This is the largest growth that the theorem permits.
3. In @lem:ecz-cancellation for each $b_k$, with the decay measured from the cube $Q_k$. If only $\int b \, dx = 0$, the functions $T b_k$ would not be integrable outside $B_k$.
4. The sum of the multipliers is $-\sum_i \xi_i^2 / |\xi|^2 = -1$.
:::

::: answer chk:ecz-inequality
1. The bracket is $6 + 12 = 18$. So $\lVert Sf \rVert_{3/2} \le 18^{2/3} \lVert f \rVert_{3/2} \approx 6.87 \, \lVert f \rVert_{3/2}$.
2. $|\Delta u| \le \sqrt n \, |D^2 u|$ at each point, by the Cauchy-Schwarz inequality. For $p = 2$ and $u \in W^{2,2}(\mathbb{R}^n)$ the constant is $1$ by @eq:ecz-l2.
3. No. $u = x_1^2 - x_2^2$ has $\Delta u = 0$, and $D^2 u$ is a constant that is not $0$. The theorem needs that $D^2 u$ is in $L^p$ from the start.
4. The odd extension jumps from $-1$ to $1$ at the plane. So it is not in $W^{1,p}$.
:::

::: answer chk:ecz-variable
1. @thm:ecz-interior needs $A$ uniformly continuous and elliptic, and $b$ and $c$ bounded and measurable. @thm:esc-interior needs all of them in $C^{0,\gamma}$.
2. $D^2 |x|^\alpha = \alpha |x|^{\alpha-2} \big( I + (\alpha - 2) \frac{x \otimes x}{|x|^2} \big)$. The product with $I$ gives $n + \alpha - 2$, and the product with $\beta \frac{x \otimes x}{|x|^2}$ gives $\beta(\alpha - 1)$.
3. $\alpha = 1 - \frac28 = \frac34$, and $p < \frac{3}{5/4} = \frac{12}{5}$.
4. In the half-cubes: @lem:ecz-small-support for functions on $\mathbb{R}^n_+$ needs trace $0$.
:::

::: answer chk:ecz-solvability
1. For $p < \frac32$. The solution is $u = -\log |x|$, since $\Delta \log |x| = |x|^{-2}$ in $\mathbb{R}^3$.
2. A set that stays away from $0$ and from the whole boundary has a positive distance to it. So @thm:ecz-interior applies there, and $u$ is bounded.
3. $u \in L^6(U)$, so $u^4 \in L^{3/2}(U)$ and $u \in W^{2,3/2}(U)$. This space is in $L^q(U)$ for all $q < \infty$.
:::

::: answer chk:ecz-oscillation
1. $|w - w_Q| \le |w - m| + |m - w_Q|$, and $|m - w_Q|$ is at most the mean of $|m - w|$.
2. The mean is $\frac12$, and $|w - \frac12| = \frac12$ everywhere. So it is $\frac12$. For an indicator function with the mean $\lambda$ it is $2\lambda(1 - \lambda) \le \frac12$.
3. Yes. With $x = a e^{-s}$ and $\ell = \log \frac1a$ we have $\sqrt{\ell + s} - \sqrt\ell \le \sqrt s$. So the mean of $|w - \sqrt\ell|$ is at most $\int_0^\infty \sqrt s \, e^{-s} \, ds < 1$.
4. $c_1 = \frac14 \log 2$ and $c = \frac18 \log 2 \approx 0.087$.
:::

::: answer chk:ecz-meyers
1. $\big( \frac{1}{|B|} \int_B g \, dx \big)^q \le \frac{1}{|B|} \int_B g^q \, dx$ on one ball.
2. $s = 1$ and $q = 2$ for $n = 2$, and $s = \frac65$ and $q = \frac53$ for $n = 3$.
3. $\sqrt2 \cdot \frac34 \approx 1.061$ and $4^{1/3} \cdot \frac34 \approx 1.191$.
4. $1 - \sqrt{a_0/a_1} = \frac23$, so $\frac{a_1}{a_0} = 9$.
:::

::: answer chk:ecz-computing
1. The mean is $3 \le 4$. After one cut the parts are single cells, and the cell with $9$ stops. The mean over one cell is its value. So $g = f$ and $b = 0$.
2. The integral of $\Delta u$ over a period is $0$ by integration by parts.
3. It is between $-\int f^2 \, dx$ and $0$, for every $f$ with mean $0$.
4. $6.1179 + 2 \log 2 \approx 7.504$.
:::

## Solutions to the exercises

::: solution exr:ecz-symbol
1. $|m| = |\cos\theta \sin\theta| = \frac12 |\sin 2\theta| \le \frac12$. By Plancherel's theorem $\lVert T_{12} f \rVert_2 \le \frac12 \lVert f \rVert_2$. If $\hat f$ is $0$ outside a small sector around the diagonal $\theta = \frac\pi4$ and its opposite sector, the quotient is as close to $\frac12$ as we like.
2. The multiplier is $-\frac{4\pi^2 \xi_1 \xi_2}{1 + 4\pi^2 |\xi|^2}$. Its supremum is also $\frac12$, at infinity on the diagonals. So the norm is the same. The term $u$ changes only the low frequencies.
:::

::: solution exr:ecz-circle-mean
On the sphere of radius $r$ the integral of $x_i x_j$ is $0$ for $i \ne j$, by the reflection $x_i \mapsto -x_i$. For $i = j$ the integrals of $x_1^2, \dots, x_n^2$ are equal and have the sum $r^2 \cdot |\partial B_r|$. So the integral of $\frac{n x_i^2}{r^{n+2}} - \frac{1}{r^n}$ is $|\partial B_r| \, \big( \frac{1}{r^n} - \frac{1}{r^n} \big) = 0$.
:::

::: solution exr:ecz-scaling
1. $D^2 v(x) = \lambda^2 D^2 u(\lambda x)$, and the change of variables $y = \lambda x$ gives the factor $\lambda^{-n/p}$. The same holds for $\Delta v$.
2. For $v$ the inequality is $\lambda^{2 - n/p} \lVert D^2 u \rVert_p \le C \lambda^{2 - n/q} \lVert \Delta u \rVert_q$. If $p \ne q$, let $\lambda \to 0$ or $\lambda \to \infty$ such that $\lambda^{n/p - n/q} \to 0$. This gives $D^2 u = 0$ for all $u$, which is false.
:::

::: solution exr:ecz-indicator
The means over $(0, 1)$, $(0, \frac12)$, $(0, \frac14)$, $(0, \frac18)$ are $\frac18, \frac14, \frac12, 1$.

For $t = \frac12$ the interval $(0, \frac18)$ stops, and no other one. So $g = f$ and $b = 0$. For $t = \frac25$ the interval $(0, \frac14)$ stops. Then $g = \frac12$ on it and $0$ outside, and $b = \frac12$ on $(0, \frac18)$, $b = -\frac12$ on $(\frac18, \frac14)$.
:::

::: solution exr:ecz-weak-not-strong
1. By @eq:ecz-off-support $Tf(x) - K(x) = \int_{(0,1)^2} (K(x - y) - K(x)) \, dy$. For $|y| \le \sqrt2$ and $|x| \ge 4$ the segment from $x - y$ to $x$ stays outside $B_{|x|/2}$. So the difference is at most $C|x|^{-3}$, which is integrable for $|x| \ge 4$. But $\int_{|x| > 4} |K| \, dx = \frac2\pi \int_4^\infty \frac{dr}{r} = \infty$.
2. The measure of $\{ |K| > t \}$ is $\frac{1}{2\pi t} \int_0^{2\pi} |\cos\theta \sin\theta| \, d\theta = \frac{1}{\pi t}$. Let $0 < \delta < 1$. For $|x| \ge R = \big( \frac{C}{\delta t} \big)^{1/3}$ we have $|Tf - K| \le \delta t$. So outside $B_R$ the set $\{ |Tf| > t \}$ lies between $\{ |K| > (1 + \delta) t \}$ and $\{ |K| > (1 - \delta) t \}$. Since $t \, |B_R|$ is a multiple of $t^{1/3}$, it goes to $0$, and the limits of $t \, |\{ |Tf| > t \}|$ are between $\frac{1}{\pi (1 + \delta)}$ and $\frac{1}{\pi (1 - \delta)}$.
:::

::: solution exr:ecz-cubes-maximal
1. Let $x \in Q_k$, and let $s$ be the side. The ball $B$ around $x$ with the radius $s \sqrt n$ contains $Q_k$. So $Mf(x) \ge \frac{|Q_k|}{|B|} \, |f|_{Q_k} > \frac{t}{\omega_n n^{n/2}}$.
2. Let $x$ be outside all $3Q_k$, and let $B = B_r(x)$. If $Q_k$ meets $B$, its side is at most $r$, because $x$ has at least this distance from $Q_k$. So $Q_k$ lies in the ball with the radius $(1 + \sqrt n) r$. Outside the cubes $|f| \le t$, so
$$ \int_B |f| \, dx \le t |B| + \sum_{Q_k \cap B \ne \emptyset} 2^n t \, |Q_k| \le \big( 1 + 2^n (1 + \sqrt n)^n \big) \, t \, |B| . $$
3. $|\{ Mf > Ct \}| \le \sum_k 3^n |Q_k| \le \frac{3^n}{t} \lVert f \rVert_1$ by @eq:ecz-stop-volume.
:::

::: solution exr:ecz-best-l2
1. The transform of $\partial_{ij} u$ is $-4\pi^2 \xi_i \xi_j \hat u$. The sum of the squares is $16\pi^4 |\xi|^4 |\hat u|^2$, the square of the transform of $\Delta u$.
2. The multiplier $\frac{\xi_1^2}{|\xi|^2}$ is at most $1$. If $\hat u$ is real, even and $0$ outside a small cone around the $\xi_1$ axis, the quotient is close to $1$. Equality needs $\big( 1 - \frac{\xi_1^4}{|\xi|^4} \big) |\xi|^4 |\hat u|^2 = 0$ almost everywhere. The bracket is $0$ only on the axis, which is a null set. So $\hat u = 0$.
:::

::: solution exr:ecz-gradient-product
Cut $\mathbb{R}^n$ into cubes of side $2\varepsilon$ and use @lem:ecz-tiling with $r = \varepsilon$ on each. The sum of the $p$-th powers and Minkowski's inequality give $\lVert \nabla u \rVert_p \le \varepsilon \lVert D^2 u \rVert_p + \frac C\varepsilon \lVert u \rVert_p$ for every $\varepsilon > 0$. If $D^2 u = 0$, let $\varepsilon \to \infty$. If not, take $\varepsilon^2 = \lVert u \rVert_p / \lVert D^2 u \rVert_p$. This gives $\lVert \nabla u \rVert_p^2 \le (1 + C)^2 \lVert u \rVert_p \lVert D^2 u \rVert_p$. Now use @thm:ecz-inequality.

For $p = 2$: $\int |\nabla u|^2 \, dx = -\int u \, \Delta u \, dx \le \lVert u \rVert_2 \lVert \Delta u \rVert_2$.
:::

::: solution exr:ecz-reverse-power
*$|y| \ge 2r$.* On $B$ we have $\frac12 |y| \le |x| \le \frac32 |y|$. So the largest value of $g$ on $B$ is at most $3^a$ times the least one, and $M = 3^{aq}$ is enough.

*$|y| < 2r$.* Then $B \subset B_{3r}(0)$. So the mean of $g^q$ over $B$ is at most $3^n$ times its mean over $B_{3r}(0)$, which is $\frac{n}{n - aq} (3r)^{-aq}$. The mean of $g$ over $B$ is at least $(3r)^{-a}$. So $M = \frac{3^n n}{n - aq}$ is enough.

For $aq \ge n$ the left side is infinite for each ball that contains $0$. For $a < n$ the right side is finite, so there is no $M$.
:::

::: solution exr:ecz-helmholtz
1. Let $w = -\Phi * \operatorname{div} F$. It is smooth, and $\Delta w = \operatorname{div} F$. By Part 2 of @prop:ecz-operator $\partial_i w = -\sum_j \partial_{ij} (\Phi * F_j) = -\sum_j T_{ij} F_j = G_i$. So $\operatorname{div} H = \operatorname{div} F - \Delta w = 0$. The bound is @eq:ecz-operator-lp.
2. $h = \nabla w_1 - G = H - H_1$ is the gradient of $w_1 - w$ and has the divergence $0$. So $w_1 - w$ is harmonic by Weyl's lemma, and the components of $h$ are harmonic functions in $L^p$. By the mean value property and Hölder's inequality $|h(x)| \le |B_r|^{-1/p} \lVert h \rVert_p \to 0$ as $r \to \infty$.
3. The map $F \mapsto G$ is continuous in $L^p$ on a dense set, so it extends. A limit of gradients in $L^p$ is a gradient of a function in $W^{1,p}_{\mathrm{loc}}$: subtract the means over $B_1$ and use @cor:esm-sobolev-poincare on large balls. The equation $\operatorname{div} H = 0$ holds in the weak sense. For $p = 2$ the matrix of the multipliers $\frac{\xi_i \xi_j}{|\xi|^2}$ is an orthogonal projection for every $\xi$. So $\int G \cdot H \, dx = 0$, and $F \mapsto G$ has the norm $1$.
:::

::: solution exr:ecz-neumann
1. Let $\tilde u$ be the even extension of $u$. As in the proof of @lem:ecz-half-space it is in $W^{1,p}(\mathbb{R}^n)$. Its derivative $\partial_i \tilde u$ is the even extension of $\partial_i u$ for $i < n$, and $\partial_n \tilde u$ is the odd extension of $\partial_n u$. The even extensions are in $W^{1,p}$ always, and the odd one is, because $\partial_n u$ has trace $0$. So $\tilde u \in W^{2,p}(\mathbb{R}^n)$, and $\Delta \tilde u$ is the even extension of $\Delta u$. Use @eq:ecz-inequality.
2. The condition is $A_0 \nabla u \cdot e_n = 0$. Let $u(x) = v(Sx)$ with $S A_0 S^T = I$. Then $A_0 \nabla u(x) = A_0 S^T \nabla v(Sx) = S^{-1} \nabla v(Sx)$. Since $S$ maps the plane $\{ x_n = 0 \}$ to itself, $S^{-T} e_n$ is a multiple of $e_n$. So the condition becomes $\partial_n v = 0$. This is the natural condition of the weak form. For $\partial_n u = 0$ the reflection does not work if $A_0 e_n$ is not a multiple of $e_n$.
:::

::: solution exr:ecz-gradient-continuous
1. By @thm:esm-embedding with $k = 2$ we have $W^{2,p}(U) \subset C^{1,\gamma}(\bar U)$ with $\gamma = 1 - \frac np$, and the norm is at most $C \lVert u \rVert_{W^{2,p}(U)} \le C \lVert f \rVert_{L^p(U)}$ by @eq:ecz-solvability.
2. Let $s = -\log r$ and $g = s^\beta$. By @exr:esc-product-laplacian with $H = x_1$ we have $\Delta u = x_1 \big( g'' + \frac{n+1}{r} g' \big)$. Since $|g'| \le C r^{-1} s^{\beta-1}$ and $|g''| \le C r^{-2} s^{\beta-1}$ near $0$, all second derivatives of $u$ are at most $C r^{-1} s^{\beta - 1}$. The integral of the $n$-th power is a multiple of $\int s^{-n(1-\beta)} \frac{dr}{r} = \int s^{-n(1 - \beta)} \, ds$, which is finite because $n(1 - \beta) > 1$. But $\partial_1 u = s^\beta + O(1)$. With a cutoff function $\zeta u$ is the solution for $f = -\Delta(\zeta u) \in L^n(U)$, if $0 \in U$.
:::

::: solution exr:ecz-corner-coefficients
1. At $\theta = \frac\pi2$ the values are $\cos \frac{\alpha\pi}{4}$ and $c \sin \frac{\alpha\pi}{4}$. The products of $A$ and $\varphi'$ are $-a \alpha \sin \frac{\alpha\pi}{4}$ and $-b c \alpha \cos \frac{\alpha\pi}{4}$. So $c = \cot \frac{\alpha\pi}{4}$ and
$$ \tan^2 \frac{\alpha\pi}{4} = \frac ba , \qquad \alpha = \frac4\pi \arctan \sqrt{b/a} . $$
At $\theta = \pi$ we get the same two equations, because $\varphi(\pi) = -\varphi(0)$.
2. In each quadrant $\varphi'' = -\alpha^2 \varphi$, so $u$ is harmonic there. For $\eta \in C_c^\infty(B_1)$ integrate by parts in the four sectors outside $B_\varepsilon$. On the axes the terms $A \, \partial_\nu u \, \eta$ cancel, since the product of $A$ and $\varphi'$ is continuous. The circle $\partial B_\varepsilon$ gives at most $C \varepsilon^{\alpha - 1} \cdot \varepsilon \to 0$. Since $|\nabla u| \le C r^{\alpha-1}$ is in $L^2$, the limit is $\int A \nabla u \cdot \nabla \eta \, dx = 0$. In the same way the pointwise gradient is the weak gradient, so $u \in H^1(B_1)$.
3. For $(1 - \alpha) p < 2$. For $a = 4$ and $b = 1$ we have $\alpha = 0.5903$ and the limit $4.88$. In @eq:ecz-meyers-limit the same ratio gives $4$. This fits: $\arctan x \ge \frac\pi4 x$ on $[0, 1]$, so $\alpha \ge \sqrt{b/a}$.
4. If $u \in W^{2,p}(B_1)$, then $\nabla u \in W^{1,p}$ has one trace on each segment of the $x_2$ axis. But the values of $\frac1r \partial_\theta u = r^{\alpha-1} \varphi'$ from both sides have the quotient $\frac ba \ne 1$, and they are not $0$.
:::

::: solution exr:ecz-meyers-limit
1. Let $v(x_1, x_2)$ be the function of @ex:ecz-radial and $u(x) = v(x_1, x_2)$. Take the matrix of the example for the first two variables and $a_0$ on the diagonal for the others. Then $u$ is a weak solution in $B_1$ with $f = 0$, and $\nabla u$ is not in $L^p(B_{1/2})$ for $p \ge 2 / (1 - \sqrt{a_0/a_1})$. So $2 < p_0 < 2 / (1 - \sqrt{a_0/a_1})$, and the right side goes to $2$.
2. The eigenvalues of $\frac{1}{a_1} A$ are between $\frac{a_0}{a_1}$ and $1$. So $|E\xi| \le \big( 1 - \frac{a_0}{a_1} \big) |\xi|$. The map $G \mapsto P(EG) + \frac{1}{a_1} PF$ is a contraction in $L^2$, because $C_2 = 1$, and in $L^p$ by the hypothesis. The iterates that start at $0$ converge in both spaces. So the limits are the same function $G \in L^2 \cap L^p$. It is a gradient, $G = \nabla w$. For $\varphi \in C_c^\infty$ we have $\int P(V) \cdot \nabla \varphi \, dx = \int V \cdot \nabla \varphi \, dx$. So $\int (G - EG) \cdot \nabla \varphi \, dx = \frac{1}{a_1} \int F \cdot \nabla \varphi \, dx$, which is the weak form of $\operatorname{div}(A \nabla w) = \operatorname{div} F$. The gradient of $w$ is in $L^p$ if $F$ is, for $p$ near $2$. The gain depends only on $\frac{a_0}{a_1}$ and on $C_p$.
:::

::: solution exr:ecz-principal-value
1. We have $|K(x)| \le C|x|^{-n}$ and $|\nabla K(x)| \le C |x|^{-n-1}$. For $\xi = 0$ the transform is $0$. Let $\xi \ne 0$ and $\rho = \frac{1}{|\xi|}$. The part with $|x| < \rho$ is
$$ \Big| \int_{\varepsilon < |x| < \min(\rho, R)} K(x) \big( e^{-2\pi i x \cdot \xi} - 1 \big) \, dx \Big| \le \int_{|x| < \rho} C |x|^{-n} \, 2\pi |x| |\xi| \, dx = C \rho |\xi| = C . $$
For the part $D = \{ \varepsilon' < |x| < R \}$ with $\varepsilon' = \max(\varepsilon, \rho)$ let $z = \frac{\xi}{2|\xi|^2}$. Then $e^{-2\pi i (x - z) \cdot \xi} = -e^{-2\pi i x \cdot \xi}$, so the integral $I$ over $D$ satisfies
$$ 2I = \int_D K(x) \, e^{-2\pi i x \cdot \xi} \, dx - \int_{D + z} K(x - z) \, e^{-2\pi i x \cdot \xi} \, dx . $$
On $D \cap (D + z)$ the difference of the kernels is at most $C |z| |x|^{-n-1}$, since $|z| = \frac\rho2 \le \frac12 |x|$, and its integral is at most $\frac{C|z|}{\rho} = C$. The rest lies in shells of thickness $|z|$ at the radii $\varepsilon'$ and $R$, both at least $\rho$. There $|K| \le C r^{-n}$, and a shell has at most the volume $C r^{n-1} |z|$. So it contributes at most $C$.
2. Let $f \in C_c^\infty$. For $\varepsilon' < \varepsilon$ the mean $0$ gives $\big| \int_{\varepsilon' < |y| < \varepsilon} K(y) (f(x - y) - f(x)) \, dy \big| \le C \varepsilon \sup |\nabla f|$, and this is $0$ outside a fixed ball. For $R' > R$ the part of $K$ in $R < |y| < R'$ has the supremum $C R^{-n}$ and a norm in $L^2$ of at most $C R^{-n/2}$. So its convolution with $f$ is small uniformly and in $L^2$. Hence the convolutions converge uniformly and in $L^2$. By Part 1 their operators on $L^2$ have norms below one constant. An approximation of $f \in L^2$ by functions in $C_c^\infty$ gives the claim.
3. The limit $T$ is bounded on $L^2$. If $f \in L^2$ is $0$ on an open set $V$, then for $x \in V$ the integrals $K_{\varepsilon,R} * f(x)$ converge to $\int K(x - y) f(y) \, dy$. So @eq:ecz-off-support holds. And @eq:ecz-kernel-difference follows from the bound of $\nabla K$. So the proof of @thm:ecz-weak-bound works. @lem:ecz-interpolation gives $1 < p < 2$. For $p > 2$ use duality: the adjoint has the kernel $K(-x)$, which satisfies the same hypotheses.
:::

::: solution exr:ecz-quasiconformal
1. Let $s_1 \ge s_2$ be the singular values of $Df$ at a point with $J > 0$. Then $J = s_1 s_2$, and the eigenvalues of $A$ are $\frac{s_1 s_2}{s_1^2} = \frac{s_2}{s_1}$ and $\frac{s_1}{s_2}$. The hypothesis is $s_1^2 \le \kappa s_1 s_2$, so $\frac{s_1}{s_2} \le \kappa$.
2. The columns of $Df^T$ are $\nabla u$ and $\nabla v$. So $A \nabla u = J \, Df^{-1} Df^{-T} Df^T e_1 = J \, Df^{-1} e_1 = (\partial_2 v, -\partial_1 v)$. In the same way $A \nabla v = (-\partial_2 u, \partial_1 u)$. Where $J = 0$ the hypothesis gives $Df = 0$, and both sides are $0$. For $\varphi \in C_c^\infty(B_1)$ we get $\int A \nabla u \cdot \nabla \varphi \, dx = \int (\partial_2 v \, \partial_1 \varphi - \partial_1 v \, \partial_2 \varphi) \, dx = \int v \, (\partial_{12} \varphi - \partial_{12} \varphi) \, dx = 0$.
3. Use @thm:ecz-meyers for $u$ and $v$ with $a_0 = \frac1\kappa$ and $a_1 = \kappa$. By Hölder's inequality $\int_E J \, dx \le \int_E |Df|^2 \, dx \le \lVert Df \rVert_{L^p(B_{1/2})}^2 \, |E|^{1 - 2/p}$. The integral of $J$ over $E$ is the area of $f(E)$ if $f$ is a smooth injective map. So $f$ distorts areas at most by a power.
4. The singular values are $r^{\alpha-1}$ and $\alpha r^{\alpha-1}$. So $\kappa = \frac1\alpha$. And $r^{\alpha - 1} \in L^p(B_1)$ exactly for $(1 - \alpha) p < 2$, that is $p < \frac{2\kappa}{\kappa - 1}$. The conjecture was that this is the limit for all such maps. Astala proved it [@astala1994].
:::

::: solution exr:ecz-power-bound
1. Let $g = r^{-\beta}$ with $0 < \beta < \frac2p$. By @eq:esc-product-laplacian $\Delta (xy \, g) = xy \big( g'' + \frac5r g' \big) = -\frac12 \beta (4 - \beta) r^{-\beta} \sin 2\theta$. A computation gives $\partial_{12} (xy \, g) = r^{-\beta} \big( 1 - \beta + \beta(\beta + 2) \frac{x^2 y^2}{r^4} \big)$, and $\frac{x^2y^2}{r^4} = \frac14 \sin^2 2\theta$. Let $\zeta \in C_c^\infty(\mathbb{R}^2)$ with $\zeta = 1$ on $B_1$, and $v = \zeta \, xy \, g$. Since $\beta p < 2$, $v \in W^{2,p}(\mathbb{R}^2)$ and $T_{12}(\Delta v) = -\partial_{12} v$. The integrals of the $p$-th powers over $B_1$ are the integrals over the angle times $\int_0^1 r^{1 - \beta p} \, dr = \frac{1}{2 - \beta p}$. The parts outside $B_1$ stay bounded as $\beta \to \frac2p$. So the quotient of the norms goes to the right side of @eq:ecz-power-bound.
2. For $u = r^{2-\beta}$ we have $\Delta u = (2 - \beta)^2 r^{-\beta}$ and $\partial_{12} u = -\frac12 \beta (2 - \beta) r^{-\beta} \sin 2\theta$. The quotient goes to $\frac{\beta}{2(2 - \beta)} \, \mu_p$ with $\beta = \frac2p$, and $\frac{\beta}{2 - \beta} = \frac{1}{p-1}$.
3. The values are:

| $p$ | $1.1$ | $2$ | $4$ | $16$ |
| --- | --- | --- | --- | --- |
| Part 1 | $0.438$ | $0.433$ | $0.997$ | $4.172$ |
| Part 2 | $3.228$ | $0.354$ | $0.130$ | $0.030$ |
| norm | $5$ | $0.5$ | $1.5$ | $7.5$ |

For $p$ near $1$ the exponent $\beta$ is near $2$. In Part 2 the Laplacian is positive and close to a point mass, and $\partial_{12} u$ is close to a multiple of $\partial_{12} \Phi$. This is the bad case of @prop:ecz-endpoint for $p = 1$. In Part 1 with $p$ large we are near $xy \log r$, the bad case for $p = \infty$. For $p < 2$ the bound of Part 2 is the norm times $\mu_p$, and $\frac2\pi < \mu_p < \frac{1}{\sqrt2}$.
:::

::: solution exr:ecz-lean-cubes
Half of the mean of a part is at most the mean of the whole, because the other part has a nonnegative mean. This gives $m \le 2t$, and the rest is induction over the tree.

```lean
import Mathlib

namespace Stopping

inductive Tree where
  | leaf : ℚ → Tree
  | node : Tree → Tree → Tree

def mean : Tree → ℚ
  | .leaf v => v
  | .node l r => (mean l + mean r) / 2

def Nonneg : Tree → Prop
  | .leaf v => 0 ≤ v
  | .node l r => Nonneg l ∧ Nonneg r

def stops (t : ℚ) : Tree → List ℚ
  | .leaf _ => []
  | .node l r =>
      (if t < mean l then [mean l] else stops t l) ++
      (if t < mean r then [mean r] else stops t r)

theorem mean_nonneg : ∀ s, Nonneg s → 0 ≤ mean s
  | .leaf _, h => h
  | .node l r, h => by
      have hl := mean_nonneg l h.1
      have hr := mean_nonneg r h.2
      simp only [mean]
      linarith

theorem stops_bound (t : ℚ) : ∀ s, Nonneg s → mean s ≤ t →
    ∀ m ∈ stops t s, t < m ∧ m ≤ 2 * t
  | .leaf _, _, _, m, hm => by simp [stops] at hm
  | .node l r, h, hs, m, hm => by
      have hl := mean_nonneg l h.1
      have hr := mean_nonneg r h.2
      simp only [mean] at hs
      rw [stops, List.mem_append] at hm
      rcases hm with hm | hm
      · split_ifs at hm with c
        · rw [List.mem_singleton] at hm
          subst hm
          exact ⟨c, by linarith⟩
        · exact stops_bound t l h.1 (not_lt.mp c) m hm
      · split_ifs at hm with c
        · rw [List.mem_singleton] at hm
          subst hm
          exact ⟨c, by linarith⟩
        · exact stops_bound t r h.2 (not_lt.mp c) m hm

example : stops 2 (.node (.node (.leaf 5) (.leaf 1)) (.node (.leaf 0) (.leaf 1))) = [3] := by
  norm_num [stops, mean]

end Stopping
```
:::
