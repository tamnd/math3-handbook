---
title: Solutions
---

## Check yourself

::: answer chk:hcz-opening
1. $|\xi_i \xi_j| \le \frac12 (\xi_i^2 + \xi_j^2) \le \frac12 |\xi|^2$ for $i \ne j$. So the multiplier is at most $\frac12$.
2. Let $u(x) = v(x_1) w(s x_2)$ with $v, w \ne 0$ and $s \to 0$. Then $\Delta u = \partial_1^2 u + s^2 v(x_1) w''(s x_2)$. The norm of $\partial_1^2 u$ is $s^{-1/2} \lVert v'' \rVert_2 \lVert w \rVert_2$, and the norm of the last term is smaller by a factor of order $s^2$. So the quotient of the norms tends to $1$.
3. Only $a = n$. The power is integrable near $0$ for $a < n$, and far from $0$ for $a > n$. So $a = n$ fails at both ends.
:::

::: answer chk:hcz-decomposition
1. For $\alpha = 3$ the only stopping cube is $[0, \frac14)$ with the mean $4$. So $g = 4$ there, and $b$ is $4$ on $[0, \frac18)$ and $-4$ on $[\frac18, \frac14)$. For $\alpha = 9$ there is no stopping cube, so $g = f$ and $b = 0$.
2. No mean is above $\alpha$, so $g = f$ and $b = 0$.
3. Yes, $g$ has the values of $f$ and of means of $f$. No: where $f = 0$ on $Q_k$, $b = -m_k$. But $|b| \le \max(f, m_k)$ on $Q_k$.
:::

::: answer chk:hcz-weak
1. In @eq:hcz-bad-part, where $K(x, z_k) \int b_k \, dy = 0$ is subtracted. Without it we could only use $|K(x, y)| \le A |x - y|^{-n}$, which is not integrable far from $Q_k$. No sum over $k$ could be made.
2. $K = 0$. The claim is $|\{|af| > \alpha\}| \le \frac{C}{\alpha} \lVert f \rVert_1$ with $C = \sup |a|$, which is Markov's inequality.
3. At the start $T$ is defined only on $L^2$. For $f \in L^1 \cap L^2$ all $b_k$ and $g$ are in $L^2$, and $\sum_k Tb_k$ converges in $L^2$ to $Tb$. For other $f \in L^1$ the symbol $Tf$ has no meaning before @lem:hcz-extension.
:::

::: answer chk:hcz-main
1. For $|x|^{-n}$ @eq:hcz-cancel fails. For $|x|^{-n} \sin |x|$ the integrals $n\omega_n \int_r^R \frac{\sin t}{t} dt$ are bounded, but @eq:hcz-smooth fails. If $|y| = 1$, the change of the sine does not become small for large $|x|$, so the integral diverges like $\int \frac{dt}{t}$.
2. $|K_t(x)| \le A t^{-n} |x/t|^{-n} = A |x|^{-n}$. In the two integrals put $x = tx'$ and $y = ty'$.
3. The map $x \mapsto -x$ changes the sign of $\int_{r < |x| < R} K \, dx$, so this integral is $0$ for all $r < R$.
:::

::: answer chk:hcz-homogeneous
1. $\theta = \pm 1$ gives $-\frac{i\pi}{2} \big( \frac1\pi \operatorname{sgn} \omega + \frac1\pi \operatorname{sgn} \omega \big) = -i \operatorname{sgn} \xi$, since $\log 1 = 0$.
2. $\int m(\omega) \, d\sigma(\omega) = \int \Omega(\theta) c \, d\sigma(\theta) = 0$, because the integral $c$ of the bracket over $\omega$ does not depend on $\theta$. The identity has the symbol $1$. It is not the singular integral of such a kernel.
3. In the second form of $T_\varepsilon f$, where $\Omega(-\theta) = -\Omega(\theta)$ gives the minus sign.
:::

::: answer chk:hcz-riesz
1. The multiplier satisfies $\overline{-i \xi_j / |\xi|} = i \xi_j / |\xi|$, so Plancherel's theorem gives the identity. The kernel is real, so the truncations of a real $f$ are real.
2. The multiplier of $\partial_j$ is $2\pi i \xi_j = -(-i \xi_j / |\xi|) \, 2\pi |\xi|$. Also $\sum_j (-i \xi_j / |\xi|) (2\pi i \xi_j) = 2\pi |\xi|$.
3. By Plancherel's theorem it is $\int \sum_j \frac{\xi_j^2}{|\xi|^2} |\hat f|^2 \, d\xi = \lVert f \rVert_2^2$.
:::

::: answer chk:hcz-truncations
1. $K = 0$, so $T_\varepsilon = 0$ for all $\varepsilon$, and $T^* f = 0$, while $Tf = f$.
2. Kolmogorov's inequality, whose constant $\frac{1}{1 - r}$ becomes infinite. A function in weak $L^1$ need not be integrable over $B$.
3. $|Tf(x)| = \lim |T_\varepsilon f(x)| \le \sup_\varepsilon |T_\varepsilon f(x)|$ for almost every $x$.
:::

::: answer chk:hcz-vector
1. By part 3 of @chk:hcz-riesz it is $1$. The kernel is the vector $c_n x |x|^{-n-1}$ of length $c_n |x|^{-n}$, so $\big\lVert (\sum_j |R_j f|^2)^{1/2} \big\rVert_p \le C_n \max(p, p') \lVert f \rVert_p$.
2. The left side is at most $\sum_j \lVert T f_j \rVert_p \le C \sum_j \lVert f_j \rVert_p$, which is at most $CN$ times the norm on the right. So the constant would grow with $N$.
3. $\partial_1 \partial_2 (x_1 x_2 u) = u + x_1 \partial_1 u + x_2 \partial_2 u + x_1 x_2 \partial_1 \partial_2 u$. At $0$ this is $u_\varepsilon(0) = \log \varepsilon^2$.
:::

::: answer chk:hcz-computing
1. The mean of $|a_j|$ over all is $1$. Over the first two it is $2 > \frac32$, so they form a stopping cube with $g = 1$. Over the last two it is $0$. So $g = (1, 1, 0, 0)$ and $b = (2, -2, 0, 0)$.
2. The means over $1$, $4$ and $16$ numbers are $1$, $\frac14$ and $\frac{1}{16}$. So the table gets $16$ numbers, and the stopping cube is the square $[0, 2)^2$.
3. Here $k = \pm(3, 4)$ and $|k| = 5$, so $R_1 f = \frac35 \sin 2\pi (3x_1 + 4x_2)$.
:::

## Solutions

::: solution exr:hcz-block
The means over $[0, 1)$, $[0, 2)$, $[0, 4)$, $[0, 8)$ are $1$, $\frac12$, $\frac14$, $\frac18$. The last is not above $\alpha$, so the only stopping cube is $[0, 4)$. There $g = \frac14 = 2\alpha$, and $b$ is $\frac34$ on $[0, 1)$ and $-\frac14$ on $[1, 4)$.
:::

::: solution exr:hcz-mean-zero
The first and the third are odd, so they have mean $0$. The fourth is $\frac{x_1^2 - x_2^2}{|x|^4}$, since $x_1^4 - x_2^4 = (x_1^2 - x_2^2)|x|^2$, and it has mean $0$ too. On the circle the second is $\cos^2 \varphi$ with mean $\frac12$. So $\frac{x_1^2}{|x|^4} - \frac{1}{2|x|^2}$ has mean $0$.
:::

::: solution exr:hcz-r1r2
The symbol is $(-i)^2 \frac{\xi_1 \xi_2}{|\xi|^2} = -\frac{\xi_1 \xi_2}{|\xi|^2}$. By @ex:hcz-symbol the kernel in the plane is $\frac{x_1 x_2}{\pi |x|^4}$.
:::

::: solution exr:hcz-scaling
The substitution $y = \frac{y'}{r}$ in $T_\varepsilon$ gives $T(f_r) = (Tf)_r$ for $f_r(x) = f(rx)$. Since $\lVert f_r \rVert_p = r^{-n/p} \lVert f \rVert_p$, the bound for $f_r$ says $\lVert Tf \rVert_q \le C r^{n/q - n/p} \lVert f \rVert_p$ for all $r > 0$. If $p \ne q$, let $r \to 0$ or $r \to \infty$ so that the right side tends to $0$. Then $Tf = 0$ for all these $f$, and they are dense in $L^2$.
:::

::: solution exr:hcz-gradient
Let $|x - z| > 2|y - z|$. The segment from $x - z$ to $x - y$ has the length $|y - z| < \frac12 |x - z|$, so its points have a distance of at least $\frac12 |x - z|$ from $0$. The integral of $\nabla k$ along the segment gives
$$ |k(x - y) - k(x - z)| \le |y - z| \, A \Big( \frac{|x - z|}{2} \Big)^{-n-1} = 2^{n+1} A \, \frac{|y - z|}{|x - z|^{n+1}} . $$
This is condition 2, and condition 3 is the same bound for $k(x - y) - k(w - y)$. Now use @eq:hcz-kernel-hormander.
:::

::: solution exr:hcz-riesz-lower
By @eq:hcz-riesz-squares $f = -\sum_j R_j (R_j f)$. So $\lVert f \rVert_p \le \lVert H \rVert_p \sum_j \lVert R_j f \rVert_p$ by @cor:hcz-riesz-norm.
:::

::: solution exr:hcz-ball
Let $x = (1 + h, 0)$ with $0 < h < \frac1{10}$. This point is outside the closed ball, so $R_1 1_B(x) = \frac{1}{2\pi} \int_B \frac{x_1 - y_1}{|x - y|^3} dy$, and the integrand is positive. Let $y = x - r(\cos \varphi, \sin \varphi)$ with $|\varphi| \le \frac\pi4$ and $5h \le r \le \frac45$. Then $2(1 + h) r \cos \varphi \ge 1.4 \, r \ge 3h + r^2$, so $|y|^2 = (1 + h)^2 - 2(1 + h) r \cos \varphi + r^2 \le 1$. Hence $y \in B$, and
$$ R_1 1_B(x) \ge \frac{1}{2\pi} \int_{-\pi/4}^{\pi/4} \cos \varphi \, d\varphi \int_{5h}^{4/5} \frac{dr}{r} = \frac{\sqrt2}{2\pi} \log \frac{4}{25h} . $$
This tends to $\infty$ for $h \to 0$. Outside the closed ball $R_1 1_B$ is continuous, so it is unbounded on sets of positive measure.
:::

::: solution exr:hcz-not-l1
Let $m = \int f \, dx$ and $s > 0$. Choose $\rho$ such that $f_2 = f 1_{\{|x| > \rho\}}$ has $\lVert f_2 \rVert_1 \le \min(s, \frac m2)$, and let $f_1 = f - f_2$. For $R \ge 4\rho$ let $E_R$ be the set where $R < |x| < 2R$ and $x_1 \ge \frac12 |x|$. Its measure is $\kappa R^n$ with $\kappa > 0$. For $x \in E_R$ and $|y| \le \rho$ we have $x_1 - y_1 \ge \frac14 |x|$ and $|x - y| \le 2|x|$. So by @prop:hcz-kernel-formula almost everywhere on $E_R$
$$ R_1 f_1(x) \ge c_n \frac{|x| / 4}{(2|x|)^{n+1}} \int f_1 \, dy \ge 2 c' m R^{-n} $$
with $c' > 0$ that depends only on $n$. By the weak bound, $|R_1 f_2| > c' m R^{-n}$ holds on a set of measure at most $\frac{C s}{c' m} R^n$. Choose $s$ so small that this is at most $\frac\kappa2 R^n$. Then $R_1 f \ge c' m R^{-n}$ on a part of $E_R$ of measure at least $\frac\kappa2 R^n$, so $\int_{E_R} |R_1 f| \, dx \ge \frac12 \kappa c' m$. The sets $E_R$ for $R = 4\rho, 8\rho, 16\rho, \dots$ are disjoint, so the integral of $|R_1 f|$ is infinite.
:::

::: solution exr:hcz-cauchy-riemann
Let $f = \partial_1 u + i \partial_2 u$, so $\hat f = 2\pi i (\xi_1 + i \xi_2) \hat u$. Then
$$ \widehat{\partial_j u} = \frac{\xi_j}{\xi_1 + i\xi_2} \hat f = \frac{\xi_j (\xi_1 - i \xi_2)}{|\xi|^2} \hat f , \qquad \partial_j u = -R_j (R_1 - i R_2) f . $$
So $C_p = 2 \lVert H \rVert_p^2$ is a possible constant.
:::

::: solution exr:hcz-l2
For $\xi = 0$ use @eq:hcz-cancel. Let $\xi \ne 0$ and $\rho = \frac{1}{|\xi|}$.

*Small $|x|$.* The part of the integral over $\varepsilon < |x| < \min(\rho, R)$ is $0$ or at most
$$ \Big| \int K(x) \, dx \Big| + \int_{|x| < \rho} \frac{A}{|x|^n} \, 2\pi |x| |\xi| \, dx \le A + 2\pi n \omega_n A , $$
because $|e^{-2\pi i x \cdot \xi} - 1| \le 2\pi |x| |\xi|$.

*Large $|x|$.* Let $a = \max(\varepsilon, \rho)$. If $a \ge R$, nothing is left. Else let $\kappa = K 1_{\{a < |x| < R\}}$ and $I = \int \kappa(x) e^{-2\pi i x \cdot \xi} dx$. Let $z = \frac{\xi}{2|\xi|^2}$, so $|z| = \frac\rho2$ and $z \cdot \xi = \frac12$. If we replace $x$ by $x - z$, we get $I = -\int \kappa(x - z) e^{-2\pi i x \cdot \xi} dx$. The mean of both forms gives
$$ 2|I| \le \int_{|x| > 2|z|} |\kappa(x) - \kappa(x - z)| \, dx + \int_{|x| \le \rho} |\kappa(x - z)| \, dx , $$
since $\kappa(x) = 0$ for $|x| \le \rho \le a$. The first integral is at most $(1 + 2n\omega_n \log 3) A$ by @lem:hcz-truncated. In the second one $\rho \le a < |x - z| \le \frac32 \rho$ where the integrand is not $0$, so it is at most $A n\omega_n \log \frac32$.

The sum of the bounds is $C_n A$. By Young's inequality and the convolution theorem $T_{\varepsilon,R}$ has the multiplier @eq:hcz-l2, and Plancherel's theorem gives the claim.
:::

::: solution exr:hcz-riesz-rotation
*Multipliers.* Let $m_j$ be the multiplier of $T_j$. The transform of $f_\rho$ is $\hat f(\rho\xi)$. So the transforms of the two sides of @eq:hcz-covariance are $m_j(\xi) \hat f(\rho\xi)$ and $\sum_k \rho_{kj} m_k(\rho\xi) \hat f(\rho\xi)$. For a Gaussian $f$ this gives $m(\rho\xi) = \rho \, m(\xi)$ for almost every $\xi$. In the same way $m(r\xi) = m(\xi)$ for each $r > 0$ and almost every $\xi$. For $m(\xi) = -i \xi / |\xi|$ both hold, so the $R_j$ satisfy the conditions.

*Direction.* The null sets depend on $\rho$, so we smooth $m$. Let $m^t = m * \varphi_t$ with a radial $\varphi \in C_c^\infty(\mathbb{R}^n)$ of integral $1$ and $\varphi_t(x) = t^{-n} \varphi(x/t)$. Then $m^t$ is continuous, and $m^t(\rho\xi) = \rho \, m^t(\xi)$ for all $\xi$ and $\rho$. Let $\xi \ne 0$ and let $e$ be a unit vector orthogonal to $\xi$. The reflection $x \mapsto x - 2(x \cdot e)e$ fixes $\xi$, so it fixes $m^t(\xi)$, and $m^t(\xi) \cdot e = 0$. Hence $m^t(\xi) = c_t(\xi) \, \xi / |\xi|$. If $|\xi'| = |\xi|$, there is a $\rho$ with $\rho\xi = \xi'$, so $c_t(\xi') = c_t(\xi)$. Now let $t \to 0$. At almost every $\xi$ we have $m^t(\xi) \to m(\xi)$ (@thm:ldiff-lebesgue-differentiation). So $m(\xi) = c(|\xi|) \, \xi / |\xi|$ almost everywhere, with a bounded Borel function $c$ on $(0, \infty)$.

*Length.* For each $r > 0$ we have $c(rs) = c(s)$ for almost every $s$, by polar coordinates. By Tonelli's theorem there is an $s$ such that $c(rs) = c(s)$ for almost every $r$. So $c$ is constant almost everywhere, and $m_j(\xi) = c \, \xi_j / |\xi|$. This is the multiplier of $ic R_j$.
:::

::: solution exr:hcz-sequence
1. The numbers $\int_{\varepsilon < |x| < 1} K \, dx$ are bounded by $A$, so for some sequence $\varepsilon_k \to 0$ they converge. In the proof of part 2 of @thm:hcz-main the limit is used only in @eq:hcz-three-parts. So the proof holds for this sequence.
2. By @eq:hcz-imaginary the last term in @eq:hcz-three-parts is $\frac{n\omega_n}{is}(1 - \varepsilon^{is}) f(x)$. For $\varepsilon_k$ we have $\varepsilon_k^{is} = e^{-2\pi i k} = 1$, so this term is $0$. For $\varepsilon_k'$ it is $\frac{n\omega_n}{is}(1 - e^{-i\psi}) f(x)$. The other terms have the same limits. So the second limit is the first plus $\frac{n\omega_n}{is}(1 - e^{-i\psi})$ times the identity.
:::

::: solution exr:hcz-holder
Let $h = |x - w| > 0$. For $R$ so large that $f = 0$ outside $B_{R/2}(x)$ and $B_{R/2}(w)$,
$$ Tf(x) = \int_{|x - y| < R} K(x - y) \big( f(y) - f(x) \big) \, dy + f(x) L_R , \qquad L_R = \lim_{\varepsilon \to 0} \int_{\varepsilon < |y| < R} K \, dy . $$
The integral converges because $|y|^{a-n}$ is integrable near $0$. So the truncations converge at each $x$, and we take this limit as $Tf(x)$. By @eq:hcz-cancel, $|f(x) - f(w)| |L_R| \le A h^a$. We compare the two integrals.

*Near $x$.* The parts over $|x - y| < 3h$ are at most $A \int_{|y| < 4h} |y|^{a-n} dy = C h^a$ for $x$ and for $w$.

*Far from $x$.* Let $3h \le |x - y| < R$. The difference of the integrands is
$$ \big( K(x - y) - K(w - y) \big) \big( f(y) - f(x) \big) + K(w - y) \big( f(w) - f(x) \big) . $$
By condition 3 of @def:hcz-kernel the first term is at most $A h^\delta |x - y|^{a - n - \delta}$, and its integral is at most $C h^a$ because $a < \delta$. In the second term the integral of $K(w - y)$ over $3h \le |x - y| < R$ differs from the one over $3h \le |w - y| < R$ only in the shells where $|w - y|$ is between $2h$ and $4h$ or between $R - h$ and $R + h$. So it is at most $CA$, and the second term gives at most $C h^a$. If we also change the domain $|w - y| < R$ of the integral for $w$ to $|x - y| < R$, the error is at most $|f(w)|$ times the integral of $A |w - y|^{-n}$ over the last shell. It tends to $0$ for $R \to \infty$.
:::

::: solution exr:hcz-doubling
*The cubes.* If $\mu(Q) = 0$ for one cube, then $\mu(2^k Q) = 0$ for all $k$ and $\mu = 0$. So $\mu(Q) > 0$ for all cubes. Let $Q \in \mathcal{D}$ have the parent $\widehat{Q}$. Since $\widehat{Q} \subseteq 4Q$, $\mu(\widehat{Q}) \le A^2 \mu(Q)$. Let $Q' \ne Q$ be another child of $\widehat{Q}$. In the same way $\mu(Q) \le A^2 \mu(Q')$, so $\mu(\widehat{Q}) \ge (1 + A^{-2}) \mu(Q)$. Hence $\mu \to \infty$ along each growing chain of dyadic cubes, and the means of $|f|$ over them tend to $0$. So each dyadic cube with a mean of $|f|$ above $\alpha$ lies in a largest one. Let $Q_1, Q_2, \dots$ be these largest cubes. They are disjoint.

*The parts.* Let $g$ be the mean $m_k$ of $f$ for $\mu$ on $Q_k$, and $g = f$ outside, and $b_k = (f - m_k) 1_{Q_k}$. The parent of $Q_k$ has a mean of at most $\alpha$, so $|m_k| \le \frac{\mu(\widehat{Q_k})}{\mu(Q_k)} \alpha \le A^2 \alpha$. Let $x$ be outside all $Q_k$. A dyadic cube $Q \ni x$ of side $\ell$ lies in the ball $B$ around $x$ of radius $\sqrt n \, \ell$, and $B$ lies in a cube $2^i Q$, where $i$ depends only on $n$. So the mean of $|f - f(x)|$ over $Q$ is at most $A^i$ times the mean over $B$, and by @cor:hmx-differentiation it tends to $0$ for $\ell \to 0$ at $\mu$-almost every $x$. The means of $|f|$ over $Q$ are at most $\alpha$, so $|f(x)| \le \alpha$.

The rest is as for Lebesgue measure: $\int b_k \, d\mu = 0$, $\int |b_k| \, d\mu \le 2 \int_{Q_k} |f| \, d\mu$, $\sum_k \mu(Q_k) \le \frac1\alpha \lVert f \rVert_1$, $\lVert g \rVert_1 \le \lVert f \rVert_1$ and $\lVert g \rVert_2^2 \le A^2 \alpha \lVert f \rVert_1$. So $A^2$ takes the place of $2^n$.
:::

::: solution exr:hcz-dini
We check the conditions of @thm:hcz-main. Let $M = \sup |\Omega|$. Then @eq:hcz-size holds with $M$, and the integral in @eq:hcz-cancel is $0$. Let $|x| > 2|y|$ and $z = x - y$, so $|z| \ge \frac12 |x|$. Then
$$ \bigg| \frac{x}{|x|} - \frac{z}{|z|} \bigg| \le \frac{|x - z|}{|x|} + |z| \, \bigg| \frac{1}{|x|} - \frac{1}{|z|} \bigg| \le \frac{2|y|}{|x|} . $$
By the mean value theorem for $t^{-n}$ on $t \ge \frac12 |x|$,
$$ |K(z) - K(x)| \le w\Big( \frac{2|y|}{|x|} \Big) \frac{1}{|z|^n} + M \, \bigg| \frac{1}{|z|^n} - \frac{1}{|x|^n} \bigg| \le 2^n w\Big( \frac{2|y|}{|x|} \Big) \frac{1}{|x|^n} + 2^{n+1} n M \frac{|y|}{|x|^{n+1}} . $$
In polar coordinates the integral over $|x| > 2|y|$ of the first term is $2^n n\omega_n \int_{2|y|}^\infty w\big( \frac{2|y|}{r} \big) \frac{dr}{r} = 2^n n \omega_n \int_0^1 w(t) \frac{dt}{t}$, and that of the second is $2^n n^2 \omega_n M$. Both are finite and do not depend on $y$. So @eq:hcz-smooth holds, and @thm:hcz-main gives the two bounds. For the convergence almost everywhere we refer to the paper.
:::

::: solution exr:hcz-llogl
*Part 1.* By the proof of @prop:hcz-symbol the truncated integrals are at most $\int |\Omega(\theta)| \big( 2 \log \frac{1}{|\omega \cdot \theta|} + C \big) d\sigma$. For $a \ge 0$ and $b \ge 0$ we have $ab \le a \log(1 + a) + e^b$. To see this, note that for fixed $a > 0$ the maximum of $ab - e^b$ over $b$ is at $b = \log a$, and it is $a \log a - a$. With $a = 4|\Omega|$ and $b = \frac12 \log \frac{1}{|\omega \cdot \theta|}$ the integral is at most
$$ \int 4|\Omega| \log(1 + 4|\Omega|) \, d\sigma + \int |\omega \cdot \theta|^{-1/2} \, d\sigma + C \int |\Omega| \, d\sigma . $$
The second integral does not depend on $\omega$. It is finite, because $|x_1|^{-1/2}$ is integrable on the unit ball. So the truncated integrals have a bound that does not depend on $\varepsilon$, $R$ and $\xi$. The limit and the convergence on $L^2$ follow by dominated convergence, as in the proposition.

*Part 2.* Let $1 < p < \infty$ and $f \in L^2 \cap L^p$. By @thm:hcz-rotations $\lVert R_j T f \rVert_p \le \frac\pi2 \lVert H \rVert_p \lVert \Omega_j \rVert_1 \lVert f \rVert_p$. On $L^2$ we have $T = -\sum_j R_j (R_j T)$. So by @cor:hcz-riesz-norm and by density
$$ \lVert Tf \rVert_p \le \frac\pi2 \, \lVert H \rVert_p^2 \sum_{j=1}^n \lVert \Omega_j \rVert_1 \, \lVert f \rVert_p . $$
:::

::: solution exr:hcz-compute
The function `Ratios` of the package computes $\partial_1 \partial_2 u = -R_1 R_2 \Delta u$ on a grid of $256^2$ points. A grid of $128^2$ points gives the same numbers to $0.003$.

| $\varepsilon$ | $f_\varepsilon$: $p = 1.1$ | $p = 2$ | $p = 8$ | $h_\varepsilon$: $p = 1.1$ | $p = 2$ | $p = 8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0.4$ | $0.406$ | $0.310$ | $0.158$ | $0.486$ | $0.487$ | $0.625$ |
| $0.2$ | $0.567$ | $0.342$ | $0.157$ | $0.477$ | $0.481$ | $0.732$ |
| $0.1$ | $0.728$ | $0.351$ | $0.157$ | $0.470$ | $0.477$ | $0.838$ |

For $p = 2$ each ratio is at most $\frac12$, because $|\xi_1 \xi_2| \le \frac12 |\xi|^2$. Near $0$ the function $f_\varepsilon$ is like $\Delta u_\varepsilon$ in @ex:hcz-endpoints, a high peak, and its ratio grows for $p$ near $1$. The function $h_\varepsilon$ is like $\Delta v_\varepsilon$, a bounded function with a corner, and its ratio grows for large $p$. For each fixed $p$ with $1 < p < \infty$ the ratios stay bounded. Chapter 6 carries such bounds from $\mathbb{R}^n$ to the torus.
:::

::: solution exr:hcz-lean
The block with the number $k$ and the length $2^m$ holds the $a_j$ with $2^m k \le j < 2^m (k + 1)$. We compare sums and not means. The bound $2\alpha$ goes down the tree: if the sum over a block is at most $\alpha 2^{m+1}$ and all $a_j \ge 0$, the sum over each half is at most $2\alpha \cdot 2^m$.

```lean
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

variable (a : ℕ → ℚ) (α : ℚ)

/-- The sum of `a` over the `k`-th block of length `2 ^ m`. -/
def S : ℕ → ℕ → ℚ
  | 0, k => a k
  | m + 1, k => S m (2 * k) + S m (2 * k + 1)

/-- The largest blocks in the `k`-th block of length `2 ^ m` with a mean above `α`. -/
def cut : ℕ → ℕ → List (ℕ × ℕ)
  | 0, k => if α < a k then [(0, k)] else []
  | m + 1, k => if α * 2 ^ (m + 1) < S a (m + 1) k then [(m + 1, k)]
      else cut m (2 * k) ++ cut m (2 * k + 1)

theorem lt_of_mem {m k : ℕ} {q : ℕ × ℕ} (h : q ∈ cut a α m k) : α * 2 ^ q.1 < S a q.1 q.2 := by
  induction m generalizing k with
  | zero => by_cases c : α < a k <;> simp_all [cut, S]
  | succ m ih =>
    by_cases c : α * 2 ^ (m + 1) < S a (m + 1) k
    · simp only [cut, ite_eq_left c, List.mem_singleton] at h; subst h; exact c
    · simp only [cut, ite_eq_right c, List.mem_append] at h
      exact h.elim ih ih

theorem S_nonneg (ha : ∀ j, 0 ≤ a j) (m k : ℕ) : 0 ≤ S a m k := by
  induction m generalizing k with
  | zero => exact ha k
  | succ m ih => exact add_nonneg (ih _) (ih _)

theorem le_of_mem (ha : ∀ j, 0 ≤ a j) {m k : ℕ} {q : ℕ × ℕ} (h : q ∈ cut a α m k)
    (hr : S a m k ≤ α * 2 ^ m) : S a q.1 q.2 ≤ 2 * α * 2 ^ q.1 := by
  suffices H : ∀ m k, q ∈ cut a α m k → S a m k ≤ 2 * α * 2 ^ m → S a q.1 q.2 ≤ 2 * α * 2 ^ q.1 by
    refine H m k h (hr.trans ?_)
    have := (S_nonneg a ha m k).trans hr
    linarith
  intro m
  induction m with
  | zero =>
    intro k h hk
    by_cases c : α < a k
    · simp only [cut, ite_eq_left c, List.mem_singleton] at h; subst h; exact hk
    · simp [cut, ite_eq_right c] at h
  | succ m ih =>
    intro k h hk
    by_cases c : α * 2 ^ (m + 1) < S a (m + 1) k
    · simp only [cut, ite_eq_left c, List.mem_singleton] at h; subst h; exact hk
    · simp only [cut, ite_eq_right c, List.mem_append] at h
      have h1 := S_nonneg a ha m (2 * k)
      have h2 := S_nonneg a ha m (2 * k + 1)
      have h3 : S a m (2 * k) + S a m (2 * k + 1) ≤ α * 2 ^ (m + 1) := not_lt.mp c
      rw [pow_succ] at h3
      exact h.elim (fun h => ih _ h (by linarith)) (fun h => ih _ h (by linarith))

theorem le_or_mem {m k j : ℕ} (hj : j / 2 ^ m = k) :
    a j ≤ α ∨ ∃ q ∈ cut a α m k, j / 2 ^ q.1 = q.2 := by
  induction m generalizing k with
  | zero =>
    simp only [pow_zero, Nat.div_one] at hj; subst hj
    by_cases c : α < a j
    · exact Or.inr ⟨(0, j), by simp [cut, c], by simp⟩
    · exact Or.inl (not_lt.mp c)
  | succ m ih =>
    by_cases c : α * 2 ^ (m + 1) < S a (m + 1) k
    · exact Or.inr ⟨(m + 1, k), by simp [cut, c], hj⟩
    · rw [pow_succ, ← Nat.div_div_eq_div_mul] at hj
      have h : j / 2 ^ m = 2 * k ∨ j / 2 ^ m = 2 * k + 1 := by omega
      simp only [cut, ite_eq_right c, List.mem_append]
      rcases h with h | h
      · exact (ih h).imp_right fun ⟨q, hq, e⟩ => ⟨q, Or.inl hq, e⟩
      · exact (ih h).imp_right fun ⟨q, hq, e⟩ => ⟨q, Or.inr hq, e⟩

example : cut (fun j => if j = 0 then 8 else 0) 1 3 0 = [(2, 0)] := by decide +kernel
```

The last line is @ex:hcz-one-cube with cells of length $\frac18$: the largest block has $2^2$ cells, so it is $[0, \frac12)$.
:::
