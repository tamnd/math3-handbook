---
title: Solutions
---

## Check yourself

::: answer chk:bop-examples
1. $V x^2 = x^3/3$ and $M x^2 = x^3$. For $K x^2$, solve $-u'' = x^2$ with $u(0) = u(1) = 0$. Then $u = -x^4/12 + a x + b$ with $b = 0$ and $a = \frac1{12}$, so $K x^2 = (x - x^4)/12$.
2. $S x = (0, 1, 2, 3, 0, \ldots)$, so $S^* S x = x$. $S^* x = (2, 3, 0, \ldots)$, so $S S^* x = (0, 2, 3, 0, \ldots)$.
3. For $y < x$, $V f(x) - V f(y) = \int_y^x f = \int_0^1 \mathbb{1}_{[y, x]} f$. By the Cauchy-Schwarz inequality this is at most $\lVert \mathbb{1}_{[y, x]} \rVert \, \lVert f \rVert = \sqrt{x - y} \, \lVert f \rVert$ in absolute value. So $V f$ is uniformly continuous.
:::

::: answer chk:bop-norm
1. The diagonal matrix maps $(x_1, x_2)$ to $(3 x_1, -4 x_2)$, so its norm is at most $4$, and $e_2$ gives $4$. For the row, $|x_1 + 2 x_2 + 2 x_3| \le 3 \lVert x \rVert_2$ by the Cauchy-Schwarz inequality, with equality at $x = (1, 2, 2)/3$. So its norm is $3$, the Euclidean norm of the row.
2. $|2 - x| \le 2$ on $[0, 1]$, and $|2 - x| > 2 - c$ on $[0, c)$ for each $c > 0$, so $\lVert g \rVert_\infty = 2$. By @prop:bop-mult-norm, $\lVert M_g \rVert = 2$. For $f \ne 0$, $(2 - x)^2 f(x)^2 < 4 f(x)^2$ wherever $x > 0$ and $f(x) \ne 0$, a set of positive measure. So $\lVert M_g f \rVert < 2 \lVert f \rVert$.
3. $\lVert T_y x \rVert = |\varphi(x)| \, \lVert y \rVert$. Take the supremum over $\lVert x \rVert \le 1$.
:::

::: answer chk:bop-inverse
1. With $\lambda = 1$ and $g = e^x$, $f(x) = e^x + \int_0^x e^{x - y} e^y \, dy = (1 + x) e^x$. Check: $V f(x) = \int_0^x (1 + y) e^y \, dy = x e^x$, and $f - V f = e^x$.
2. Yes. $M + 2 I = M_g$ with $g(x) = x + 2 \ge 2$. By @exr:bop-mult-range its inverse is $M_{1/(x + 2)}$, and by @prop:bop-mult-norm its norm is $\lVert 1/(x + 2) \rVert_\infty = \frac12$.
3. $\lVert \lambda V \rVert = 2 |\lambda|/\pi$ by @ex:bop-volterra-norm, and this is less than $1$ exactly when $|\lambda| < \pi/2$. For larger $|\lambda|$ we need the bound on the powers $V^n$.
:::

::: answer chk:bop-dual
1. The functional is $\varphi_b$ with $b = (1, -2, 3, 0, \ldots)$. Its norm is $\lVert b \rVert_\infty = 3$ on $\ell^1$, $\lVert b \rVert_2 = \sqrt{14}$ on $\ell^2$ and $\lVert b \rVert_1 = 6$ on $c_0$.
2. Here $b_k = 2^{-k}$. On $\ell^1$ the norm is $\lVert b \rVert_\infty = \frac12$, attained at $e_1$. On $\ell^2$ it is $(\sum_k 4^{-k})^{1/2} = 1/\sqrt3$, attained at $x = b/\lVert b \rVert_2$. On $c_0$ it is $\lVert b \rVert_1 = 1$, and it is not attained: $\sum_k 2^{-k} x_k = 1$ with $|x_k| \le 1$ forces $x_k = 1$ for all $k$.
3. In the last step: $c_{00}$ is dense in $\ell^p$ for $p < \infty$. In $\ell^\infty$ the sequence $(1, 1, \ldots)$ has the distance $1$ from $c_{00}$.
:::

::: answer chk:bop-measures
1. The measure is $\delta_0 + \delta_{1/2} + \delta_1$, of total variation $3$. So the norm is $3$, and $u = 1$ attains it.
2. The measure is $x \, dx - \delta_1$. The two parts are mutually singular, so the norm is $\int_0^1 x \, dx + 1 = \frac32$. It is not attained: a $u$ with $|u| \le 1$ and the value $\frac32$ needs $u = 1$ almost everywhere and $u(1) = -1$, and no continuous $u$ does this.
3. From $-|u| \le u \le |u|$ and positivity, $|f(u)| \le f(|u|)$. From $|u| \le \lVert u \rVert_\infty \cdot 1$, $f(|u|) \le \lVert u \rVert_\infty f(1)$. So $\lVert f \rVert \le f(1)$, and $u = 1$ gives equality.
:::

::: answer chk:bop-kernel-range
1. $\ker S^* = \{ t e_1 : t \in \mathbb{R} \}$, and the range is $\ell^2$, since $S^* (S x) = x$. Both are closed.
2. $F = x^{1/2}$ is absolutely continuous with $F(0) = 0$, but $F'(x)^2 = 1/(4x)$ is not integrable. So $F' \notin L^2$, and $x^{1/2}$ is not in the range. For $x^{3/4}$, $F'(x)^2 = \frac{9}{16} x^{-1/2}$ is integrable, so $x^{3/4} = V(\frac34 x^{-1/4})$ is in the range.
3. $M + I = M_{x + 1}$, and $|x + 1| \ge 1$, so $\lVert (M + I) f \rVert \ge \lVert f \rVert$, with $c = 1$. $M - \frac12 I = M_{x - 1/2}$ is not bounded below: for $f_n = \sqrt{n} \, \mathbb{1}_{[1/2, 1/2 + 1/n]}$, $\lVert f_n \rVert = 1$ and $\lVert (M - \frac12 I) f_n \rVert^2 = n \int_0^{1/n} t^2 \, dt = 1/(3 n^2)$.
:::

::: answer chk:bop-isometry
1. The map $P$ is linear, it changes only the order of the terms, so it keeps the norm, and $P^2 = I$, so it is onto. By polarization it keeps inner products. So $P$ is unitary.
2. No. $S^* e_1 = 0$, while $\lVert e_1 \rVert = 1$.
3. $\langle f, u_1 \rangle = \frac12$. $\langle f, u_2 \rangle = \sqrt2 \int_0^{1/2} \cos(2\pi x) \, dx = 0$. $\langle f, u_3 \rangle = \sqrt2 \int_0^{1/2} \sin(2\pi x) \, dx = \sqrt2 \cdot 2/(2\pi) = \sqrt2/\pi$.
:::

## Exercises

::: solution exr:bop-mult-square
$\lVert g \rVert_\infty = 1$, so $\lVert M_g \rVert = 1$ by @prop:bop-mult-norm. For $f \ne 0$, $x^4 f(x)^2 < f(x)^2$ wherever $0 < x < 1$ and $f(x) \ne 0$, so $\lVert M_g f \rVert < \lVert f \rVert$. For $f = 1$, $\lVert M_g 1 \rVert^2 = \int_0^1 x^4 \, dx = \frac15$, so the ratio is $1/\sqrt5 \approx 0.447$. For $f_n$, $\lVert f_n \rVert = 1$ and
$$ \lVert M_g f_n \rVert^2 = n \int_{1 - 1/n}^1 x^4 \, dx = \frac{n}{5} \Big( 1 - \big( 1 - \tfrac1n \big)^5 \Big) \ge \big( 1 - \tfrac1n \big)^4 . $$
So the ratio is at least $(1 - 1/n)^2$, and it tends to $1$.
:::

::: solution exr:bop-volterra-small
$V^2 1 = x^2/2$, $V^3 1 = x^3/6$ and $V^2 x = V(x^2/2) = x^3/6$. Then $\lVert V^3 1 \rVert^2 = \int_0^1 x^6/36 \, dx = \frac1{252}$, so $\lVert V^3 1 \rVert = 1/\sqrt{252} \approx 0.0630$. Since $\lVert 1 \rVert = 1$, this is below the bound $1/3! \approx 0.167$. The sharper bound $1/(2! \sqrt{30}) \approx 0.0913$ of @prop:bop-volterra-powers is closer.
:::

::: solution exr:bop-functional-norm
The measure is $\nu = \delta_0 + \delta_1 - 2 m$, with $m$ Lebesgue measure. The three parts are mutually singular, so $\lVert f \rVert = |\nu|([0, 1]) = 1 + 1 + 2 = 4$. The norm is not attained: the value $4$ with $|u| \le 1$ needs $u(0) = u(1) = 1$ and $u = -1$ almost everywhere, and no continuous $u$ does this. Let $u = -1$ on $[\delta, 1 - \delta]$, $u(0) = u(1) = 1$, and $u$ linear on $[0, \delta]$ and on $[1 - \delta, 1]$. The two linear pieces have the integral $0$, so $\int_0^1 u = -(1 - 2\delta)$, and $f(u) = 2 + 2 (1 - 2\delta) = 4 - 4\delta$. For $\delta = 0.02$ this is $3.92$.
:::

::: solution exr:bop-matrix-norm
$A^{\mathsf{T}} A$ has the rows $(1, 2)$ and $(2, 5)$, with the eigenvalues $3 \pm 2\sqrt2 = (1 \pm \sqrt2)^2$. So $\lVert A \rVert = 1 + \sqrt2 \approx 2.414$. With the max norm, $\lVert A x \rVert_\infty \le \max(|x_1| + 2|x_2|, |x_2|) \le 3 \lVert x \rVert_\infty$, and $x = (1, 1)$ gives $3$: the norm is the largest row sum $3$. With $\lVert \cdot \rVert_1$, $\lVert A x \rVert_1 \le |x_1| + 3 |x_2| \le 3 \lVert x \rVert_1$, and $x = e_2$ gives $3$: the norm is the largest column sum $3$.
:::

::: solution exr:bop-dual-c
1. $|f_a(x)| \le |a_0| \, |\lim x| + \sum_{k \ge 1} |a_k| |x_k| \le \lVert a \rVert_1 \lVert x \rVert_\infty$. For the lower bound fix $n$, and let $x = (\operatorname{sgn} a_1, \dots, \operatorname{sgn} a_n, \operatorname{sgn} a_0, \operatorname{sgn} a_0, \ldots)$. Then $\lim x = \operatorname{sgn} a_0$ and $f_a(x) \ge |a_0| + \sum_{k \le n} |a_k| - \sum_{k > n} |a_k|$, which tends to $\lVert a \rVert_1$.
2. The restriction of $f$ to $c_0$ is $\varphi_b$ for some $b \in \ell^1$, with $b_k = f(e_k)$ (@thm:bop-dual-ell1, @exr:nsp-dual-c0). Let $a_k = b_k$ for $k \ge 1$ and $a_0 = f(\mathbf{1}) - \sum_{k \ge 1} b_k$. For $x = L \mathbf{1} + y$ with $L = \lim x$,
$$ f(x) = L f(\mathbf{1}) + \sum_{k \ge 1} b_k (x_k - L) = L a_0 + \sum_{k \ge 1} a_k x_k = f_a(x) . $$
If $f = f_a$, then $a_k = f(e_k)$ for $k \ge 1$ and $a_0 = f(\mathbf{1}) - \sum_{k \ge 1} a_k$, so $a$ is unique.
3. Two spaces that are not isometrically isomorphic can have isometrically isomorphic duals. So the dual does not determine the space.
:::

::: solution exr:bop-resolvent-lambda
By @prop:bop-volterra-powers, $\lambda^n V^n$ has the kernel $\lambda^n (x - y)^{n-1}/(n - 1)!$ on $y < x$. A sum of integral operators has the sum of the kernels as its kernel, and induction on $N$ gives the claim. For $f - 2 V f = x$, @thm:bop-volterra-inverse with $\lambda = 2$ gives
$$ f(x) = x + 2 \int_0^x e^{2(x - y)} y \, dy = x + \Big( \frac{e^{2x} - 1}{2} - x \Big) = \frac{e^{2x} - 1}{2} . $$
Check: $F = V f = (e^{2x} - 1)/4 - x/2$ has $F(0) = 0$, and $F' = f$ and $x + 2 F = (e^{2x} - 1)/2$ agree.
:::

::: solution exr:bop-schur-hilbert-kernel
The kernel $1/(x + y)$ is positive and symmetric. By the given integral, $\int_0^\infty y^{-1/2}/(x + y) \, dy = \pi x^{-1/2}$, so both conditions of @prop:bop-schur hold with $\alpha = \beta = \pi$. So $\lVert T \rVert \le \pi$. This is the continuous form of Hilbert's inequality, and $\pi$ is again the best constant.
:::

::: solution exr:bop-mult-range
1. If $|g| \ge c$, then $1/g \in L^\infty$, and $M_{1/g} M_g = M_g M_{1/g} = I$. Conversely, let $R = M_g^{-1}$. Then $\lVert f \rVert = \lVert R M_g f \rVert \le \lVert R \rVert \, \lVert M_g f \rVert$. Let $0 < c < 1/\lVert R \rVert$ and $A = \{ |g| < c \}$. If $m(A) > 0$, then $f = \mathbb{1}_A$ gives $\lVert M_g f \rVert \le c \lVert f \rVert < \lVert f \rVert / \lVert R \rVert$, which is false. So $|g| \ge c$ almost everywhere.
2. If $g \ne 0$ almost everywhere, $g f = 0$ forces $f = 0$ almost everywhere. If $Z = \{ g = 0 \}$ has positive measure, then $M_g \mathbb{1}_Z = 0$. For the density, let $A_n = \{ |g| \ge 1/n \}$ and $u \in L^2[0, 1]$. Then $u \mathbb{1}_{A_n} = M_g (u \mathbb{1}_{A_n}/g)$, and $|u \mathbb{1}_{A_n}/g| \le n |u|$. The sets $A_n$ increase to a set of full measure, so $\lVert u - u \mathbb{1}_{A_n} \rVert \to 0$ by monotone convergence.
3. The range is $\{ u : u/(x - \frac12) \in L^2[0, 1] \}$. It is dense by part 2. It does not contain $1$, since $1/(x - \frac12)^2$ is not integrable near $\frac12$. A dense subspace that is not the whole space is not closed.
:::

::: solution exr:bop-weighted-shift
1. $\lVert T x \rVert_2^2 = \sum_k w_k^2 x_k^2 \le \sup_k w_k^2 \lVert x \rVert_2^2$, and $T e_k = w_k e_{k+1}$ gives $\lVert T \rVert \ge |w_k|$. Also $T^n e_k = w_k w_{k+1} \cdots w_{k+n-1} e_{k+n}$. So $T^n$ is again a weighted shift, by $n$ places, with these products as weights, and the same argument gives its norm.
2. For $w_k = 1/k$ the product is $1/(k (k + 1) \cdots (k + n - 1))$, largest at $k = 1$, where it is $1/n!$. So $\sum_n \lVert \lambda^n T^n \rVert \le e^{|\lambda|}$, and @prop:cmap-neumann makes $I - \lambda T$ invertible.
3. $(I - \lambda T)^{-1} e_1 = \sum_n \lambda^n T^n e_1 = \sum_{n \ge 0} (\lambda^n/n!) e_{n+1}$, the sequence $(1, \lambda, \lambda^2/2!, \lambda^3/3!, \ldots)$. Check: if $y_{n+1} = \lambda^n/n!$, then $\lambda (T y)_{n+1} = \lambda \cdot \frac1n \cdot \lambda^{n-1}/(n - 1)! = y_{n+1}$ for $n \ge 1$, so $y - \lambda T y = e_1$.
:::

::: solution exr:bop-unbounded-functional
1. $|f(x_n)| = n$ while $\lVert x_n \rVert = 1$, so no $C$ has $|f(x)| \le C \lVert x \rVert$ for all $x$.
2. Let $z \in X$, and let $v_n = x_n/n$. Then $f(v_n) = 1$ and $\lVert v_n \rVert = 1/n$. The vectors $z - f(z) v_n$ lie in $\ker f$ and tend to $z$. So $\ker f$ is dense. It is not all of $X$, since $f(x_1) = 1$, so it is not closed.
:::

::: solution exr:bop-k-norm
The function $u = \sin(\pi x)/\pi^2$ solves $-u'' = \sin(\pi x)$ with $u(0) = u(1) = 0$. The difference of two solutions of this problem is linear and $0$ at both ends, so it is $0$. Since $K f$ solves the problem for $f = \sin(\pi x)$ (Section 3.1), $K \sin(\pi x) = \sin(\pi x)/\pi^2$. The kernel of $K$ is positive and symmetric, so @prop:bop-schur applies with $p = q = \sin(\pi x)$ and $\alpha = \beta = 1/\pi^2$. So $\lVert K \rVert \le 1/\pi^2$, and $f = \sin(\pi x)$ gives equality. The bound $1/\sqrt{90} \approx 0.1054$ is $4\%$ above $1/\pi^2 \approx 0.1013$.
:::

::: solution exr:bop-hardy
1. The kernel is $1/x$ for $y < x$ and $0$ otherwise. Then $\int_0^x x^{-1} y^{-1/2} \, dy = 2 x^{-1/2}$ and $\int_y^\infty x^{-1} x^{-1/2} \, dx = 2 y^{-1/2}$. So $\alpha = \beta = 2$, and $\lVert P \rVert \le 2$.
2. $\lVert f_\varepsilon \rVert^2 = \int_1^\infty x^{-1-2\varepsilon} \, dx = 1/(2\varepsilon)$. For $x \ge 1$,
$$ P f_\varepsilon(x) = \frac1x \int_1^x y^{-1/2-\varepsilon} \, dy = \frac{x^{-1/2-\varepsilon} - x^{-1}}{\frac12 - \varepsilon} . $$
The function $x^{-1}$ on $[1, \infty)$ has the norm $1$. By the triangle inequality, $\lVert P f_\varepsilon \rVert \ge (1/\sqrt{2\varepsilon} - 1)/(\frac12 - \varepsilon)$. So $\lVert P f_\varepsilon \rVert / \lVert f_\varepsilon \rVert \ge (1 - \sqrt{2\varepsilon})/(\frac12 - \varepsilon)$, which tends to $2$ as $\varepsilon \to 0$. So $\lVert P \rVert = 2$.
:::

::: solution exr:bop-bounded-below-open
1. $\lVert A x \rVert \ge \lVert T x \rVert - \lVert (T - A) x \rVert \ge (c - \lVert A - T \rVert) \lVert x \rVert$. So the ball of radius $c$ about $T$ consists of operators bounded below.
2. $\lVert (S - \lambda I) x \rVert \ge \lVert S x \rVert - |\lambda| \, \lVert x \rVert = (1 - |\lambda|) \lVert x \rVert$. Since $|\lambda| < 1$, $v \in \ell^2$ and $v \ne 0$. Let $y = (S - \lambda I) x$, so $y_1 = -\lambda x_1$ and $y_{k + 1} = x_k - \lambda x_{k + 1}$. The sum $\sum_k y_k \lambda^{k - 1}$ converges absolutely, and it telescopes to $-\lambda x_1 + \sum_{k \ge 1} (x_k \lambda^k - x_{k + 1} \lambda^{k + 1}) = 0$. Since $v_k = \overline{\lambda}^{k - 1}$, this sum is the inner product of $y$ and $v$, so $y$ is orthogonal to $v$. By @thm:bop-closed-range the range is closed. It does not contain $v$, since $\langle v, v \rangle \ne 0$.
3. $S - \lambda I = -\lambda (I - S/\lambda)$ and $\lVert S/\lambda \rVert = 1/|\lambda| < 1$. So @prop:cmap-neumann makes it invertible.
:::

::: solution exr:bop-dual-c0-attain
1. If only $a_1, \dots, a_n$ can be nonzero, the signs of $a_1, \dots, a_n$ followed by zeros give $\lVert a \rVert_1$. Conversely, let $\lVert x \rVert_\infty \le 1$ and $\varphi_a(x) = \lVert a \rVert_1$. Then $\sum_k (|a_k| - a_k x_k) = 0$ with each term at least $0$, so $|x_k| = 1$ wherever $a_k \ne 0$. Since $x_k \to 0$, only finitely many $a_k$ are nonzero.
2. If $|b_k| = \lVert b \rVert_\infty$, then $x = (\operatorname{sgn} b_k) e_k$ attains the norm. Conversely, let $b \ne 0$, $\lVert x \rVert_1 \le 1$ and $\varphi_b(x) = \lVert b \rVert_\infty$. Then $\lVert b \rVert_\infty \le \sum_k |b_k| |x_k| \le \lVert b \rVert_\infty \sum_k |x_k| \le \lVert b \rVert_\infty$. So $|b_k| = \lVert b \rVert_\infty$ wherever $x_k \ne 0$, and some $x_k \ne 0$.
3. For $b \ne 0$, let $x_k = \operatorname{sgn}(b_k) |b_k|^{q-1}/\lVert b \rVert_q^{q-1}$, the test vector of the proof of @thm:bop-dual-ellp. Since $(q - 1) p = q$, $\lVert x \rVert_p = \lVert b \rVert_q^{q/p - q + 1} = 1$, and $\varphi_b(x) = \lVert b \rVert_q^q/\lVert b \rVert_q^{q-1} = \lVert b \rVert_q$.
:::

::: solution exr:bop-riesz-1909
1. In a Riemann-Stieltjes sum $\sum_i u(t_i) (\alpha(x_i) - \alpha(x_{i-1}))$ only the intervals with the end point $\frac12$ give terms that are not $0$. If $\frac12 = x_j$, these terms add to $u(t_j) - u(t_{j+1})$. The tags $t_j$ and $t_{j+1}$ lie within the mesh of $\frac12$, so this tends to $0$ by the continuity of $u$. If $\frac12$ is not a point of the partition, the sum is $0$. So the integral is $0$. The partition $0 < \frac12 < 1$ gives the variation $2$, and no partition gives more. So $\alpha$ is not determined by the functional, and the equality $V_a^b(\alpha) = \lVert f \rVert$ needs the normalization of Section 3.5.
2. By @prop:bv-smooth-integrator, $\int_0^1 u \, d\alpha = \int_0^1 u \, \alpha' = \int_0^1 u w$. By @prop:bv-lipschitz, $V_0^1(\alpha) = \int_0^1 |w|$. The functional has the density $w$, so its norm is $\int_0^1 |w|$ (@prop:radn-density-parts).
3. By linearity the moments determine $\Lambda$ on the polynomials. These are dense in $C[0, 1]$ by Weierstrass's theorem (@thm:sw-weierstrass), and $\Lambda$ is continuous. So two functionals with the same moments are equal. For $\Lambda(u) = \int_0^1 u - u(\frac12)$, the moments are $\Lambda(x^k) = 1/(k + 1) - 2^{-k}$. The moment of order $0$ is $0$.
:::

::: solution exr:bop-schur-1911
1. $\lVert a \rVert_2^2 = \sum_k k^{-1-\varepsilon} \le 1 + \int_1^\infty x^{-1-\varepsilon} \, dx = 1 + 1/\varepsilon$.
2. For $x \in [i, i + 1]$ and $y \in [j, j + 1]$, $x^{-s} \le i^{-s}$, $y^{-s} \le j^{-s}$ and $x + y \ge i + j - 1$. So each term $a_i a_j/(i + j - 1)$ is at least the integral of $x^{-s} y^{-s} (x + y)^{-1}$ over the unit square $[i, i + 1] \times [j, j + 1]$. These squares cover $[1, \infty)^2$.
3. With $y = x t$ the inner integral is $x^{-s} \int_{1/x}^\infty t^{-s}/(1 + t) \, dt$. Since $\int_0^{1/x} t^{-s}/(1 + t) \, dt \le \int_0^{1/x} t^{-s} \, dt = x^{s-1}/(1 - s)$, the double integral is at least
$$ I(s) \int_1^\infty x^{-2s} \, dx - \frac{1}{1 - s} \int_1^\infty x^{-1-s} \, dx = \frac{I(s)}{\varepsilon} - \frac{1}{s (1 - s)} . $$
4. By parts 1 to 3,
$$ \lVert H \rVert \ge \frac{\langle H a, a \rangle}{\lVert a \rVert_2^2} \ge \frac{I(s)/\varepsilon - 1/(s (1 - s))}{1 + 1/\varepsilon} = \frac{I(s) - \varepsilon/(s (1 - s))}{1 + \varepsilon} . $$
For $\frac14 \le s \le \frac34$ the integrand of $I$ is at most $(t^{-1/4} + t^{-3/4})/(1 + t)$, which is integrable, so $I$ is continuous at $\frac12$ by dominated convergence. With $t = r^2$, $I(\frac12) = 2 \int_0^\infty dr/(1 + r^2) = \pi$. As $s \to \frac12$, $\varepsilon \to 0$ and the bound tends to $\pi$. With @thm:bop-hilbert-inequality, $\lVert H \rVert = \pi$.
:::

::: solution exr:bop-compute
`Norm` with $\tau = 10^{-12}$ on the sections of `Hilbert` gave these values.

| $n$ | $\lVert H_n \rVert$ | $\pi - \lVert H_n \rVert$ | $(\pi - \lVert H_n \rVert) \log n$ |
|---|---|---|---|
| 10 | $1.7519197$ | $1.38967$ | $3.200$ |
| 100 | $2.1826961$ | $0.95890$ | $4.416$ |
| 1000 | $2.4431516$ | $0.69844$ | $4.825$ |
| 2000 | $2.5013338$ | $0.64026$ | $4.867$ |

The gap falls more slowly than any power of $n$. In this range it is close to $5/\log n$. If this trend went on, a gap of $0.1$ would need $n$ near $e^{50}$. The power method still converges fast, since the ratio $(\sigma_2/\sigma_1)^2$ is $0.04$ at $n = 10$ and $0.26$ at $n = 1000$.

For the matrices of @alg:bop-discretize the values are these.

| $n$ | $V$ | $K$ |
|---|---|---|
| 10 | $0.6353102$ | $0.1021586$ |
| 100 | $0.6366067$ | $0.1013295$ |
| 1000 | $0.6366196$ | $0.1013213$ |
| limit | $2/\pi = 0.6366198$ | $1/\pi^2 = 0.1013212$ |

The values for $V$ rise to $2/\pi$ from below, as the bound $\lVert P V P \rVert \le \lVert V \rVert$ requires. The values for $K$ fall to $1/\pi^2$ from above, with the errors $8.4 \cdot 10^{-4}$, $8.3 \cdot 10^{-6}$ and $8.3 \cdot 10^{-8}$. Each error is about $1/100$ of the error before, so it is of the order $h^2$.
:::

::: solution exr:bop-lean
In Mathlib, `E →L[ℝ] F` is the space of bounded linear maps, with the operator norm `ContinuousLinearMap.opNorm`. The lemma `le_opNorm` is its defining bound. A functional `f : StrongDual ℝ E` is a map `E →L[ℝ] ℝ`, so the same lemma applies.

```lean
import Mathlib.Analysis.Normed.Operator.Basic

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

example (T : E →L[ℝ] F) (x : E) : ‖T x‖ ≤ ‖T‖ * ‖x‖ :=
  T.le_opNorm x

example (f : StrongDual ℝ E) (x : E) : ‖f x‖ ≤ ‖f‖ * ‖x‖ :=
  f.le_opNorm x
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
