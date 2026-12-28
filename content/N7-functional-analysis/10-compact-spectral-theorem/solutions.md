---
title: Solutions
---

## Check yourself

::: answer chk:cst-examples
1. For $\lambda = 0$ the solutions are $u = c_0 + c_1 x$, and the conditions give $c_0 = 0$ and $c_1 = 0$. For $\lambda = -\nu^2 < 0$, $u(0) = 0$ gives $u = c \sinh(\nu x)$, and $u'(1) = c \nu \cosh\nu = 0$ gives $c = 0$. For $\lambda = \omega^2 > 0$, $u = c \sin(\omega x)$ and $u'(1) = c \omega \cos\omega = 0$. So $\omega = (n - \frac12) \pi$, and the eigenvalues are $\lambda = (n - \frac12)^2 \pi^2$ with the solutions $\sin((n - \frac12) \pi x)$, $n \ge 1$.
2. No. By @prop:cst-string, $u = \lambda K u$ with $\lambda \ne 0$ holds exactly when $-u'' = \lambda u$. Here $-u'' = \pi^2 \sin(\pi x) + 4 \pi^2 \sin(2 \pi x)$, which is not a multiple of $u$. Also $K u \ne 0$, since $-(K u)'' = u \ne 0$. So $K u$ is not a multiple of $u$.
3. $4/\pi^3 - \frac18 = 0.004006$. At $x = \frac12$, $\sin(n \pi/2)$ is $1, -1, 1, \ldots$ for $n = 1, 3, 5, \ldots$, so the series is $\frac{4}{\pi^3} (1 - \frac{1}{27} + \frac{1}{125} - \cdots)$. Its terms alternate in sign and decrease in modulus, so the sum lies between the first and the second partial sum. Thus the first term is above the sum $\frac18$.
:::

::: answer chk:cst-theorem
1. $T$ has the eigenvalues $1/n$ with the eigenvectors $\delta_n$, the unit vectors of $\ell^2$, and $\lVert T \rVert = 1$. So $\mu_n = 1/n$ and $e_n = \delta_n$, up to factors of modulus $1$. Here $\ker T = \{0\}$, and the $e_n$ are complete.
2. By @prop:cst-norm-eigenvalue, $1$ or $-1$ is an eigenvalue. Since $1$ is not, $-1$ is an eigenvalue, and $\langle x, T x \rangle$ takes the value $-1$ at a unit eigenvector.
3. $T x = 0$ exactly when $\langle u, x \rangle = \langle v, x \rangle = 0$, since $u$ and $v$ are linearly independent. So $\ker T = \{u, v\}^\perp$. Also $T u = u$ and $T v = -v$, so $\mu_1 = 1$, $\mu_2 = -1$, $e_1 = u$, $e_2 = v$ (or in the other order, since $|\mu_1| = |\mu_2|$). The expansion is the formula for $T$ itself.
:::

::: answer chk:cst-min-max
1. $K 1 = \frac12 x (1 - x)$, so $R_K(1) = \langle 1, K 1 \rangle / \langle 1, 1 \rangle = \int_0^1 \frac12 x (1 - x) \, dx = \frac{1}{12} = 0.083333$. By @prop:cst-rayleigh-bound it is a lower bound for $\mu_1 = 1/\pi^2 = 0.101321$, and it is low by $17.8$ percent. The test function $1$ does not vanish at the ends, so it is far from $\sin(\pi x)$.
2. The positive eigenvalues are $1, \frac13, \frac15, \ldots$, so $\mu_1^+ = 1$ and $\mu_2^+ = \frac13$, with $e_1^+ = \delta_1$ and $e_2^+ = \delta_3$.
3. For $j = 1$ the algorithm gives $\rho_1 = \max \{ R_T(x) : x \in E_m, \, x \ne 0 \}$. If $E_m \subseteq E_{m'}$, then the maximum over $E_{m'}$ is taken over more vectors, so it is at least as large.
:::

::: answer chk:cst-functions
1. With $f(\mu) = \mu^2$ and $\ker K = \{0\}$, $K^2 f = \sum_n \frac{1}{n^4 \pi^4} \langle e_n, f \rangle e_n$ with $e_n = \sqrt2 \sin(n \pi x)$. The eigenvalues are $1/(n^4 \pi^4)$.
2. The moduli are $1, \frac12, \frac13, \ldots$, so $s_1 = 1$, $s_2 = \frac12$ and $s_3 = \frac13$.
3. Yes: $V$ is compact, so $V V^*$ is compact by @prop:fred-ideal. Its norm is $\lVert V^* \rVert^2 = \lVert V \rVert^2 = 4/\pi^2$, by @thm:sptr-adjoint and @prop:cst-volterra-norm.
:::

::: answer chk:cst-hilbert-schmidt
1. No. For the unit vectors $\delta_n$, $\sum_n \lVert \delta_n \rVert^2 = \infty$. The identity is not compact either, since $\lVert \delta_n - \delta_m \rVert = \sqrt2$ for $n \ne m$, and so $(\delta_n)$ has no convergent subsequence.
2. $\lVert T \rVert_{\mathrm{HS}}^2 = \int_0^1 \!\! \int_0^1 x^2 y^2 \, dy \, dx = \frac19$, so $\lVert T \rVert_{\mathrm{HS}} = \frac13$. Also $T f = \langle x, f \rangle \, x$ has rank one, with the only nonzero eigenvalue $\lVert x \rVert^2 = \frac13$, so $\lVert T \rVert = \frac13$ as well. For rank one the two norms agree.
3. For a complete orthonormal system $(u_n)$, $\sum_n \lVert S T u_n \rVert^2 \le \lVert S \rVert^2 \sum_n \lVert T u_n \rVert^2 = \lVert S \rVert^2 \lVert T \rVert_{\mathrm{HS}}^2$.
:::

::: answer chk:cst-mercer
1. $x - y$ is not, since $k(y, x) = -k(x, y)$, which differs from $\overline{k(x, y)}$ for $x \ne y$. Also $k(x, x) = 0$ for each $x$. The kernel $x y$ is, since $\sum_{i, j} \overline{c_i} x_i x_j c_j = |\sum_j c_j x_j|^2 \ge 0$.
2. The kernel is $e^x e^y$, a Mercer kernel by the same argument. Its trace is $\int_0^1 e^{2x} \, dx = (e^2 - 1)/2 = 3.194528$. The operator $T f = \langle e^x, f \rangle e^x$ has rank one, so its only nonzero eigenvalue is the trace, $\lVert e^x \rVert^2 = (e^2 - 1)/2$.
3. No. Its singular values are $1/((n - \frac12) \pi)$ by @prop:cst-volterra-norm, and $\sum_n 1/((n - \frac12) \pi) = \infty$, as for the harmonic series. It is a Hilbert-Schmidt operator, with $\lVert V \rVert_{\mathrm{HS}}^2 = \frac12$.
:::

::: answer chk:cst-integral-equations
1. Here $g = e_2/\sqrt2$, so $\langle e_n, g \rangle = 0$ for $n \ne 2$. By @thm:cst-hilbert-schmidt-solution there is a solution exactly when $\lambda \ne 4 \pi^2$. It is $f = 4 \pi^2 \sin(2 \pi x) / (4 \pi^2 - \lambda)$. For $\lambda = n^2 \pi^2$ with $n \ne 2$, each multiple of $\sin(n \pi x)$ can be added.
2. $N(100) = \lfloor 10/\pi \rfloor = \lfloor 3.183 \rfloor = 3$. The eigenvalues $\pi^2$, $4 \pi^2$ and $9 \pi^2 = 88.8$ lie below $100$, and $16 \pi^2 = 157.9$ does not.
3. The coefficient $\langle e_1, x \rangle = \sqrt2/\pi$ is not $0$, and the factor $\lambda \mu_1 / (1 - \lambda \mu_1) = \lambda/(\pi^2 - \lambda)$ tends to infinity. So $\lVert f \rVert \to \infty$, and $f$ is close to a large multiple of $\sin(\pi x)$. In the closed form, $\sin\sqrt\lambda \to 0$ in the denominator.
:::

::: answer chk:cst-link-n4
1. The eigenvalues of the problem are $\lambda_n = n^2 \pi^2 / 4$, with the eigenfunctions $\sin(n \pi t / 2)$. So $T_G$ has the eigenvalues $4/(n^2 \pi^2)$, $n \ge 1$.
2. For $y = t (1 - t)$, $D(y, y) = \int_0^1 (1 - 2t)^2 + t^2 (1 - t)^2 \, dt = \frac13 + \frac{1}{30} = \frac{11}{30}$, and $\langle y, y \rangle = \frac{1}{30}$. So $R[y] = 11$, and $\lambda_1 \le 11$. This upper bound is above $1 + \pi^2 = 10.8696$ by $1.2$ percent.
:::

## Solutions

::: solution exr:cst-kernel-quadratic
1. $T f(x) = x^2 \int_0^1 f + \int_0^1 y^2 f(y) \, dy$, so the range lies in the span of $x^2$ and $1$, and it contains both. For $u = a x^2 + b$,
$$ T u = \Big( \frac{a}{3} + b \Big) x^2 + \frac{a}{5} + \frac{b}{3} . $$
In the basis $(x^2, 1)$ the matrix is $\begin{pmatrix} 1/3 & 1 \\ 1/5 & 1/3 \end{pmatrix}$, with the eigenvalues $\mu = \frac13 \pm \frac{1}{\sqrt5}$, that is, $0.780547$ and $-0.113880$. The equation $\frac{a}{3} + b = \mu a$ gives $b = \pm a/\sqrt5$, so the eigenfunctions are $x^2 \pm 1/\sqrt5$. The other eigenvectors lie in $\ker T$, which is the orthogonal complement of the range, since $T$ is self-adjoint.
2. The sum is $\frac23 = \int_0^1 2 x^2 \, dx$. The sum of the squares is $2 (\frac19 + \frac15) = \frac{28}{45}$, and
$$ \lVert k \rVert_{L^2}^2 = \int_0^1 \!\! \int_0^1 (x^4 + 2 x^2 y^2 + y^4) \, dy \, dx = \frac15 + \frac29 + \frac15 = \frac{28}{45} , $$
as @prop:cst-hs-compact and @thm:cst-hilbert-schmidt-kernel say.
3. No. A Mercer kernel gives a positive operator, and $T$ has the negative eigenvalue $\frac13 - \frac{1}{\sqrt5}$. Directly, at the points $0$ and $1$ the matrix $\begin{pmatrix} 0 & 1 \\ 1 & 2 \end{pmatrix}$ has the determinant $-1$, so it is not positive semidefinite.
:::

::: solution exr:cst-hs-volterra
By @prop:cst-volterra-norm and @thm:cst-hilbert-schmidt-kernel,
$$ \lVert V^* V \rVert_{\mathrm{HS}}^2 = \int_0^1 \!\! \int_0^1 \big( 1 - \max(x, y) \big)^2 \, dy \, dx = 2 \int_0^1 x (1 - x)^2 \, dx = 2 \cdot \frac{1}{12} = \frac16 , $$
since the integrand is $(1 - x)^2$ for $y \le x$. The eigenvalues of $V^* V$ are $4/((2n - 1)^2 \pi^2)$, so @prop:cst-hs-compact gives $\sum_n 16/((2n - 1)^4 \pi^4) = \frac16$, and $\sum_n (2n - 1)^{-4} = \pi^4/96$.
:::

::: solution exr:cst-rayleigh-second
1. Let $s = x - \frac12$. Then $x (1 - x) = \frac14 - s^2$ and $1 - 2x = -2s$, so $f$ is an odd function of $s$. For odd $n$, $\sin(n \pi x) = \sin(n \pi/2 + n \pi s) = \pm \cos(n \pi s)$ is an even function of $s$. So the product is odd in $s$, and its integral over $-\frac12 \le s \le \frac12$ is $0$.
2. $K f$ solves $-u'' = f$ with $u(0) = u(1) = 0$, which gives
$$ K f(x) = \frac{x}{60} - \frac{x^3}{6} + \frac{x^4}{4} - \frac{x^5}{10} , \qquad \langle f, K f \rangle = \frac{1}{8400} , \qquad \langle f, f \rangle = \frac{1}{210} . $$
So $R_K(f) = \frac{1}{40} = 0.025$. By part 1 and @eq:cst-string-expansion, $\langle f, K f \rangle = \sum_{n \text{ even}} \mu_n |\langle e_n, f \rangle|^2 \le \mu_2 \lVert f \rVert^2$. So $R_K(f) \le \mu_2 = 1/(4 \pi^2) = 0.0253303$, and the bound is low by $1.3$ percent. The function $f$ has the shape of $\sin(2 \pi x)$: it is positive on $(0, \frac12)$ and negative on $(\frac12, 1)$.
:::

::: solution exr:cst-volterra-square
1. $T^* = (V^*)^2$ by @thm:sptr-adjoint. Let $w = V^2 u$ and $z = (V^*)^2 w = T^* T u$. Then $w'' = u$ and $w(0) = w'(0) = 0$. Since $V^* g(x) = \int_x^1 g$, $(V^* g)' = -g$ and $V^* g(1) = 0$, so $z'' = w$ and $z(1) = z'(1) = 0$. Now let $T^* T u = \mu u$ with $u \ne 0$. Then $\mu \lVert u \rVert^2 = \lVert T u \rVert^2 > 0$, since $V$ is one to one (@prop:bop-volterra-range). So $u = z/\mu$ is continuous, and then of class $C^4$. From $\mu u = z$: $\mu u'''' = w'' = u$, $u(1) = u'(1) = 0$, $\mu u''(0) = w(0) = 0$ and $\mu u'''(0) = w'(0) = 0$.
2. Let $\kappa = \mu^{-1/4}$. The solutions of $u'''' = \kappa^4 u$ are $u = A \cos\kappa x + B \sin\kappa x + C \cosh\kappa x + D \sinh\kappa x$. The conditions at $0$ give $C = A$ and $D = B$. The conditions at $1$ are
$$ A (\cos\kappa + \cosh\kappa) + B (\sin\kappa + \sinh\kappa) = 0 , \qquad A (\sinh\kappa - \sin\kappa) + B (\cos\kappa + \cosh\kappa) = 0 . $$
The determinant is $(\cos\kappa + \cosh\kappa)^2 - (\sinh^2\kappa - \sin^2\kappa) = 2 + 2 \cos\kappa \cosh\kappa$. So a solution $u \ne 0$ exists exactly when $1 + \cos\kappa \cosh\kappa = 0$, and then it is unique up to a factor. Conversely, for such $u$ let $d = \mu u - T^* T u$. Then $d'''' = 0$ with the same four conditions, so $d$ is a cubic with $d''(0) = d'''(0) = 0$, a linear function with $d(1) = d'(1) = 0$, and $d = 0$. So the eigenvalues of $T^* T$ are $\kappa_n^{-4}$, each simple, and $s_n(T) = \kappa_n^{-2}$.
3. Bisection gives $\kappa_1 = 1.875104$ and $\kappa_2 = 4.694091$, so $s_1(T) = 0.284413$ and $s_2(T) = 0.045383$. Thus $\lVert V^2 \rVert = 0.284413$, less than $\lVert V \rVert^2 = 4/\pi^2 = 0.405285$.
:::

::: solution exr:cst-exp-kernel
1. Write $u = A + B$ with $A(x) = e^{-x} \int_0^x e^y f(y) \, dy$ and $B(x) = e^x \int_x^1 e^{-y} f(y) \, dy$. Then $A' = -A + f$ and $B' = B - f$, so $u' = B - A$ and $u'' = B - f + A - f = u - 2 f$. Also $A(0) = 0$ and $B(1) = 0$, so $u'(0) = B(0) = u(0)$ and $u'(1) = -A(1) = -u(1)$.
2. Let $T u = \mu u$ with $u \ne 0$. Then $\mu \ne 0$, since $T u = 0$ gives $u = \frac12 (-(T u)'' + T u) = 0$ for continuous $u$, and eigenfunctions are continuous. So $u = T u/\mu$ is of class $C^2$, with $\mu (-u'' + u) = 2 u$ and the two conditions. Thus $u'' = (1 - 2/\mu) u$. If $1 - 2/\mu = \nu^2 \ge 0$, then $u = a \cosh\nu x + b \sinh\nu x$ (or $a + b x$ for $\nu = 0$). The condition at $0$ gives $a = \nu b$ (or $b = a$), and then $u'(1) + u(1)$ is $b$ times a positive number, so $u = 0$. So $1 - 2/\mu = -\omega^2$ with $\omega > 0$, and $\mu = 2/(1 + \omega^2)$. Then $u = a \cos\omega x + b \sin\omega x$ with $a = \omega b$, and $u'(1) = -u(1)$ gives
$$ b \big( (1 - \omega^2) \sin\omega + 2 \omega \cos\omega \big) = 0 , \qquad \tan\omega = \frac{2 \omega}{\omega^2 - 1} . $$
The eigenfunctions are $\omega \cos\omega x + \sin\omega x$. Conversely, for such $\omega$ let $d = T u - \mu u$. Then $-d'' + d = 0$ with $d'(0) = d(0)$ and $d'(1) = -d(1)$, and the case $\nu = 1$ above gives $d = 0$.
3. The first five roots are $\omega = 1.306542$, $3.673194$, $6.584620$, $9.631685$, $12.723241$, with $\mu = 0.738811$, $0.138004$, $0.045088$, $0.021329$, $0.012279$. Their sum is $0.955511$. All eigenvalues are positive, so $T$ is positive, and $k$ is a Mercer kernel by @exr:cst-mercer-positive. By @eq:cst-trace, the sum of all eigenvalues is $\int_0^1 1 \, dx = 1$. The rest, $0.044489$, lies in the tail: the roots are close to $(n - 1) \pi$, and $\mu_n$ decays like $2/((n - 1)^2 \pi^2)$.
:::

::: solution exr:cst-periodic-kernel
1. For $n \ge 1$, $\int_0^1 t^2 \cos(2 \pi n t) \, dt = \frac{1}{2 \pi^2 n^2}$, while $t$ and $1$ give $0$. So $\int_0^1 g(t) \cos(2 \pi n t) \, dt = \frac{1}{4 \pi^2 n^2}$. Also $\int_0^1 g = 0$, and $g(1 - t) = g(t)$ gives the sine coefficients $0$. By @thm:hilb-trig-complete, after the change of variable $x = 2 \pi t - \pi$, $g$ is the sum of its Fourier series in $L^2$. The series $\sum_n \cos(2 \pi n t)/(2 \pi^2 n^2)$ converges uniformly to a continuous function, and $g$ is continuous with $g(0) = g(1)$. So the two agree at each point.
2. With $\cos(2 \pi n (x - y)) = \cos 2 \pi n x \cos 2 \pi n y + \sin 2 \pi n x \sin 2 \pi n y$,
$$ k(x, y) = \sum_{n \ge 1} \frac{1}{4 \pi^2 n^2} \big( c_n(x) c_n(y) + s_n(x) s_n(y) \big) , \qquad c_n = \sqrt2 \cos 2 \pi n x , \quad s_n = \sqrt2 \sin 2 \pi n x , $$
uniformly on $[0, 1]^2$. So $T_k c_n = c_n/(4 \pi^2 n^2)$, $T_k s_n = s_n/(4 \pi^2 n^2)$ and $T_k 1 = 0$. The system $1, c_n, s_n$ is complete by @thm:hilb-trig-complete. So the eigenvalues are $1/(4 \pi^2 n^2)$, each of multiplicity $2$, and $\ker T_k$ is the span of $1$.
3. By periodicity, $\lVert k \rVert_{L^2}^2 = \int_0^1 \int_0^1 g(x - y)^2 \, dy \, dx = \int_0^1 g(t)^2 \, dt = \frac{1}{720}$. By @prop:cst-hs-compact, $\frac{1}{720} = 2 \sum_n \frac{1}{16 \pi^4 n^4}$, so $\sum_n 1/n^4 = 8 \pi^4/720 = \pi^4/90$.
:::

::: solution exr:cst-sqrt-k
1. By @prop:cst-square-root, $\sqrt{K}$ has the eigenvalues $1/(n \pi)$ with the eigenfunctions $\sqrt2 \sin(n \pi x)$, and $\ker \sqrt{K} = \ker K = \{0\}$.
2. In the basis of eigenfunctions, $\lVert \sqrt K \rVert_{\mathrm{HS}}^2 = \sum_n 1/(n^2 \pi^2) = \frac16$. But $\sum_n 1/(n \pi) = \infty$, so $\sqrt K$ is not of trace class.
3. By @thm:cst-hilbert-schmidt-kernel, $\sqrt K = T_h$ with $h = \sum_n \frac{2}{n \pi} \sin(n \pi x) \sin(n \pi y)$ in $L^2([0, 1]^2)$, as in @eq:cst-kernel-expansion. Now $2 \sin a \sin b = \cos(a - b) - \cos(a + b)$, so
$$ \begin{aligned} h(x, y) &= \frac1\pi \sum_n \frac{\cos(n \pi (x - y)) - \cos(n \pi (x + y))}{n} \\ &= \frac1\pi \Big( -\log \Big| 2 \sin \frac{\pi (x - y)}{2} \Big| + \log \Big| 2 \sin \frac{\pi (x + y)}{2} \Big| \Big) . \end{aligned} $$
The series in $\theta$ converge in $L^2[-\pi, \pi]$, and they are $2\pi$-periodic. A function $F(\pi (x \pm y))$ on $[0, 1]^2$ has $\int \!\! \int |F(\pi (x \pm y))|^2 \le \frac{1}{\pi} \int_{-\pi}^{\pi} |F|^2$, so the substitution keeps the convergence in $L^2([0, 1]^2)$. The factors $2$ cancel in the quotient.
:::

::: solution exr:cst-weyl-square
1. $-\Delta$ applied to $\sin(m \pi x) \sin(n \pi y)$ gives $\pi^2 (m^2 + n^2)$ times it. So the eigenvalues are $\pi^2 (m^2 + n^2)$, and $\pi^2 (m^2 + n^2) \le t$ exactly when $m^2 + n^2 \le r^2$ with $r = \sqrt t/\pi$.
2. Give each counted point $(m, n)$ the unit square $[m - 1, m] \times [n - 1, n]$. These squares do not overlap, and they lie in the quarter disc $Q_r = \{ u, v \ge 0, \, u^2 + v^2 \le r^2 \}$. So $N(t) \le \pi r^2/4$. Each point of $Q_{r - \sqrt2}$ lies in a square of a point with $m^2 + n^2 \le r^2$, so $N(t) \ge \pi (r - \sqrt2)^2/4$ for $r > \sqrt2$. Both bounds are $\pi r^2/4 = t/(4 \pi)$ up to a factor that tends to $1$.
3. $m^2 + n^2 = 5$ only for $(1, 2)$ and $(2, 1)$, so $5 \pi^2$ is double. $50 = 1 + 49 = 25 + 25 = 49 + 1$, so $50 \pi^2$ has the multiplicity $3$, with $(1, 7)$, $(5, 5)$ and $(7, 1)$. Also $65 = 1 + 64 = 16 + 49$ gives the multiplicity $4$.
:::

::: solution exr:cst-resonance
1. A solution $f$ is continuous, since $f = 1 + \lambda K f$. So $f$ is of class $C^2$ with $-f'' = \lambda f$ and $f(0) = f(1) = 1$. The given $f$ solves $-f'' = \lambda f$, and $f(0) = f(1) = \cos(\sqrt\lambda/2)/\cos(\sqrt\lambda/2) = 1$. By the proof of @prop:cst-string, $f - 1 = \lambda K f$, so it is a solution. It is the only one when $\lambda \ne n^2 \pi^2$ for all $n$, by @thm:cst-hilbert-schmidt-solution.
2. $\langle e_n, 1 \rangle = 2 \sqrt2/(n \pi)$ for odd $n$ and $0$ for even $n$. For $\lambda = 5$, @eq:cst-solution gives
$$ f(x) = 1 + \sum_{n \text{ odd}} \frac{20 \sin(n \pi x)}{n \pi (n^2 \pi^2 - 5)} . $$
At $x = \frac12$, $f(\frac12) = 1/\cos(\sqrt5/2) = 2.285969$. The partial sums with $n \le 1, 3, 5, 7$ are $2.307334$, $2.282019$, $2.287286$ and $2.285385$.
3. For $\lambda = n^2 \pi^2$ the equation is solvable exactly when $\langle e_n, 1 \rangle = 0$, that is, for even $n$. For $\lambda = 4 \pi^2$ the formula of part 1 gives $f = \cos(2 \pi x - \pi)/\cos\pi = \cos(2 \pi x)$, and all solutions are $\cos(2 \pi x) + c \sin(2 \pi x)$, $c \in \mathbb{C}$.
:::

::: solution exr:cst-normal
$T^*$ is compact by @thm:fred-schauder, so $A$ and $B$ are compact. They are self-adjoint, and $T = A + i B$. Also
$$ 4 i (A B - B A) = (T + T^*)(T - T^*) - (T - T^*)(T + T^*) = 2 (T^* T - T T^*) = 0 . $$
Apply @thm:cst-spectral to $A$. Then $H$ is the orthogonal sum of $\ker A$ and the eigenspaces $E_j$ of the nonzero eigenvalues $\alpha_j$ of $A$, countably many and each of finite dimension. Since $A B = B A$, $B$ maps each $E_j$ and $\ker A$ into itself. On $E_j$, $B$ is a self-adjoint operator on a space of finite dimension, so $E_j$ has an orthonormal basis of eigenvectors of $B$ (@thm:spectral-real, @thm:spec-complex). On $\ker A$, $B$ is compact and self-adjoint by @prop:cst-invariant, so @thm:cst-spectral gives $\ker A = (\ker A \cap \ker B) \oplus F$, with $F$ spanned by eigenvectors of $B$ with eigenvalues $\beta \ne 0$.

Together these give an orthonormal sequence $(e_n)$ with $A e_n = \alpha_n e_n$, $B e_n = \beta_n e_n$ and $(\alpha_n, \beta_n) \ne (0, 0)$. Let $\lambda_n = \alpha_n + i \beta_n \ne 0$, so $T e_n = \lambda_n e_n$. $H$ is the orthogonal sum of $\ker A \cap \ker B$ and the closed span of the $e_n$, and $T = 0$ on $\ker A \cap \ker B$. So $T x = \sum_n \lambda_n \langle e_n, x \rangle e_n$ by continuity. If $|\lambda_n| \ge \varepsilon > 0$ for infinitely many $n$, then $\lVert T e_n - T e_m \rVert^2 = |\lambda_n|^2 + |\lambda_m|^2 \ge 2 \varepsilon^2$ for these, and $(T e_n)$ has no convergent subsequence. This contradicts compactness, so $|\lambda_n| \to 0$.
:::

::: solution exr:cst-min-max-proof
Take the $e_j^+$ among the $e_m$ of @thm:cst-spectral. For each $x$, @eq:cst-expansion gives $\langle x, T x \rangle = \sum_m \mu_m |\langle e_m, x \rangle|^2$.

1. The linear map $x \mapsto (\langle e_1^+, x \rangle, \dots, \langle e_{n-1}^+, x \rangle)$ from $E$ to $\mathbb{K}^{n-1}$ has a kernel other than $\{0\}$, since $\dim E = n$. Take a unit vector $x$ in it. In $\langle x, T x \rangle$, drop the terms with $\mu_m < 0$. The terms of $e_j^+$ with $j < n$ are $0$, and the others have $\mu_j^+ \le \mu_n^+$, so $\langle x, T x \rangle \le \mu_n^+ \sum_m |\langle e_m, x \rangle|^2 \le \mu_n^+$ by Bessel's inequality. So the minimum of $R_T$ on $E$ is at most $\mu_n^+$.
2. For $x = \sum_{j \le n} c_j e_j^+ \ne 0$, $\langle x, T x \rangle = \sum_{j \le n} \mu_j^+ |c_j|^2 \ge \mu_n^+ \sum_j |c_j|^2 = \mu_n^+ \lVert x \rVert^2$. So on this space the minimum of $R_T$ is $\mu_n^+$, taken at $e_n^+$. With part 1, the maximum in @eq:cst-min-max exists and equals $\mu_n^+$.
3. Let $T$ have $p < n$ positive eigenvalues. As in part 1, $E$ contains $x \ne 0$ orthogonal to $e_1^+, \dots, e_p^+$. Then only the terms with $\mu_m < 0$ remain in $\langle x, T x \rangle$, so $R_T(x) \le 0$. Thus the right side of @eq:cst-min-max is at most $0$, and the theorem needs its hypothesis.
:::

::: solution exr:cst-mercer-proof
The operator $T_k$ is positive, so all $\mu_n$ are positive.

1. The $e_n$ are continuous, so $k_N$ is continuous, and $k_N(y, x) = \overline{k_N(x, y)}$. The kernel $\mu_n e_n(x) \overline{e_n(y)}$ gives the operator $f \mapsto \mu_n \langle e_n, f \rangle e_n$. So by @eq:cst-expansion, $\langle f, T_{k_N} f \rangle = \sum_{n > N} \mu_n |\langle e_n, f \rangle|^2 \ge 0$.
2. $k_N(x, x)$ is real. Suppose that $k_N(x_0, x_0) < 0$. By continuity there is $\varepsilon > 0$ with $\operatorname{Re} k_N(x, y) < 0$ for $|x - x_0|, |y - x_0| < \varepsilon$. Let $f \ge 0$ be continuous, not $0$, and $0$ outside this interval. Then $\langle f, T_{k_N} f \rangle = \int \!\! \int f(x) \operatorname{Re} k_N(x, y) f(y) \, dy \, dx < 0$, against part 1.
3. By part 2, $\sum_{n \le N} \mu_n |e_n(x)|^2 \le k(x, x) \le C = \max_x k(x, x)$ for each $N$. By the Cauchy-Schwarz inequality, for $N < P$,
$$ \sum_{n = N+1}^{P} \mu_n |e_n(x)| \, |e_n(y)| \le \Big( \sum_{n > N} \mu_n |e_n(x)|^2 \Big)^{1/2} C^{1/2} . $$
4. For fixed $x$ the right side tends to $0$ as $N \to \infty$, uniformly in $y$. So the series converges absolutely and uniformly in $y$, to a continuous function $h_x$. For $f \in L^2[a, b]$, integrate term by term: $\int h_x(y) f(y) \, dy = \sum_n \mu_n \langle e_n, f \rangle e_n(x) = T_k f(x)$, by part 1 of @thm:cst-hilbert-schmidt-solution. So $\int (h_x(y) - k(x, y)) f(y) \, dy = 0$ for each $f$, and $h_x = k(x, \cdot)$, since both are continuous.
5. By part 4 at $y = x$, $\sum_n \mu_n |e_n(x)|^2 = k(x, x)$. The partial sums are continuous and increase to the continuous $k(x, x)$, so by @prop:nsp-dini the convergence is uniform on $[a, b]$. So $\sup_x \sum_{n > N} \mu_n |e_n(x)|^2 \to 0$, and part 3 makes @eq:cst-mercer absolute and uniform on $[a, b]^2$. Integrate the diagonal series term by term, with $\int |e_n|^2 = 1$, to get @eq:cst-trace.
:::

::: solution exr:cst-weak-compactness
1. Let $s$ be the supremum, and let $\lVert x_n \rVert \le 1$ with $\langle x_n, T x_n \rangle \to s$. By @prop:wtop-sequential and @thm:hilb-riesz-frechet, a subsequence converges weakly to some $x$, with $\lVert x \rVert \le 1$. Keep it. By @prop:fred-weak-to-norm, $T x_n \to T x$ in norm. Then
$$ \langle x_n, T x_n \rangle - \langle x, T x \rangle = \langle x_n, T x_n - T x \rangle + \langle x_n - x, T x \rangle \to 0 , $$
since the first term is at most $\lVert T x_n - T x \rVert$, and the second tends to $0$ by weak convergence. So $\langle x, T x \rangle = s$.
2. Let $s > 0$. Then $x \ne 0$, and $\langle x/\lVert x \rVert, T x / \lVert x \rVert \rangle = s/\lVert x \rVert^2 \le s$, so $\lVert x \rVert = 1$. For each $y$ and real $t$, $\varphi(t) = \langle x + t y, T(x + t y) \rangle - s \lVert x + t y \rVert^2 \le 0$, with $\varphi(0) = 0$. So $\varphi'(0) = 2 \operatorname{Re} \langle y, T x - s x \rangle = 0$. With $y = T x - s x$ this gives $T x = s x$.
3. By part 2, $\langle x, T x \rangle \le 0$ on the ball, and the same for $-T$. So $\langle x, T x \rangle = 0$ for each $x$, and $\lVert T \rVert = 0$ by @prop:sptr-numerical-norm. For $M$, $\langle f, M f \rangle = \int_0^1 x |f|^2 \le \lVert f \rVert^2 \le 1$. For $f = \sqrt{n}$ on $[1 - 1/n, 1]$ and $0$ elsewhere, $\langle f, M f \rangle = 1 - 1/(2n)$, so the supremum is $1$. If $\langle f, M f \rangle = 1$ with $\lVert f \rVert \le 1$, then $\int_0^1 (1 - x) |f|^2 \le \lVert f \rVert^2 - 1 \le 0$, so $f = 0$ almost everywhere, a contradiction. So the supremum is not attained, and part 1 fails since $M$ is not compact.
:::

::: solution exr:cst-trace-basis
1. Let $R = \sqrt T$ (@prop:cst-square-root). Then $\langle u_n, T u_n \rangle = \langle R u_n, R u_n \rangle = \lVert R u_n \rVert^2$. In a complete system of eigenvectors (@cor:cst-eigenbasis), the sum is $\sum_n \mu_n = \operatorname{tr} T < \infty$, so $R$ is a Hilbert-Schmidt operator. The sum $\sum_n \lVert R u_n \rVert^2$ does not depend on the system, so it is $\operatorname{tr} T$ for each $(u_n)$.
2. $\langle 1, K 1 \rangle = \frac{1}{12}$. For $u_n = \sqrt2 \cos(n \pi x)$, $K u_n$ solves $-w'' = u_n$ with $w(0) = w(1) = 0$, so
$$ K u_n = \frac{\sqrt2}{n^2 \pi^2} \big( \cos(n \pi x) - 1 + (1 - (-1)^n) \, x \big) . $$
With $\int_0^1 x \cos(n \pi x) \, dx = ((-1)^n - 1)/(n^2 \pi^2)$, this gives $\langle u_n, K u_n \rangle = 1/(n^2 \pi^2)$ for even $n$ and $1/(n^2 \pi^2) - 8/(n^4 \pi^4)$ for odd $n$. The sum is $\frac{1}{12} + \frac16 - \frac{8}{\pi^4} \cdot \frac{\pi^4}{96} = \frac16$, by @prop:cst-basel and @exr:cst-hs-volterra.
3. As in part 1, $\sum_n \lVert R u_n \rVert^2 < \infty$, so $R$ is a Hilbert-Schmidt operator. In a system of eigenvectors the same sum is $\sum_n \mu_n$, so $\sum_n s_n(T) = \sum_n \mu_n < \infty$.
:::

::: solution exr:cst-schmidt-best
1. The restriction of $F$ to the span of $e_1, \dots, e_{N+1}$ maps a space of dimension $N + 1$ into one of dimension at most $N$, so it has a kernel other than $\{0\}$. Let $x = \sum_{n \le N+1} c_n e_n$ be a unit vector in it. Then $\lVert (T - F) x \rVert^2 = \lVert T x \rVert^2 = \sum_{n \le N+1} s_n^2 |c_n|^2 \ge s_{N+1}^2$. If $T$ has at most $N$ singular values, put $s_{N+1} = 0$.
2. By @thm:cst-schmidt, the first $N$ terms give an operator of rank $N$ at the distance $s_{N+1}$ from $T$. So $s_{N+1}(T)$ is the least distance from $T$ to an operator of rank at most $N$.
3. Let $A_{m-1}$ and $B_{n-1}$ be the best approximations of rank $m - 1$ and $n - 1$ from part 2. Their sum has rank at most $m + n - 2$, so
$$ s_{m+n-1}(A + B) \le \lVert A - A_{m-1} \rVert + \lVert B - B_{n-1} \rVert = s_m(A) + s_n(B) . $$
Now take $A = T - F$ and $B = F$, with $m = j$ and $n = N + 1$. Since $s_{N+1}(F) = 0$, $s_{j+N}(T) \le s_j(T - F)$ for each $j$. The operator $T - F$ is a Hilbert-Schmidt operator, since $F$ has finite rank, and @prop:cst-hs-compact gives $\lVert T - F \rVert_{\mathrm{HS}}^2 = \sum_j s_j(T - F)^2 \ge \sum_{n > N} s_n(T)^2$.
4. The kernel $\sum_{j \le N} a_j(x) b_j(y)$ belongs to the operator $f \mapsto \sum_j \langle \overline{b_j}, f \rangle a_j$ of rank at most $N$. By @thm:cst-hilbert-schmidt-kernel and part 3, its distance from $k$ in $L^2$ is at least $(\sum_{n > N} s_n^2)^{1/2}$. The first $N$ terms of @eq:cst-schmidt for $T_k$ have the kernel $\sum_{n \le N} s_n \tilde e_n(x) \overline{e_n(y)}$, and the rest has the Hilbert-Schmidt norm $(\sum_{n > N} s_n^2)^{1/2}$. So they attain the bound.
:::

::: solution exr:cst-mercer-positive
The $\varphi_{\varepsilon, i}$ are real, and $\langle f, T_k f \rangle \ge 0$ gives
$$ \sum_{i, j} \overline{c_i} c_j \int \!\! \int \varphi_{\varepsilon, i}(x) \, k(x, y) \, \varphi_{\varepsilon, j}(y) \, dy \, dx \ge 0 . $$
Since $\varphi_{\varepsilon, i} \ge 0$ with the integral $1$, the double integral differs from $k(x_i, x_j)$ by at most the largest value of $|k(x, y) - k(x_i, x_j)|$ for $|x - x_i| \le \varepsilon$ and $|y - x_j| \le \varepsilon$. This tends to $0$ as $\varepsilon \to 0$, since $k$ is uniformly continuous. In the limit, $\sum_{i, j} \overline{c_i} k(x_i, x_j) c_j \ge 0$. Points that repeat can be merged by adding their coefficients, so the condition holds for all points.
:::

::: solution exr:cst-compute
1. The program of @alg:cst-kernel gives these values. For $n = 1000$ they come from the closed form of part 3, which agrees with the program for $n = 10$ and $100$.

| $n$ | $\nu_1$ | $\nu_2$ | $\nu_3$ | sum |
|---|---|---|---|---|
| 10 | 0.10215865 | 0.02618034 | 0.01212960 | 0.165 |
| 100 | 0.10132952 | 0.02533863 | 0.01126625 | 0.16665 |
| 1000 | 0.10132127 | 0.02533038 | 0.01125799 | 0.1666665 |
| exact | 0.10132118 | 0.02533030 | 0.01125791 | 0.1666667 |

The errors are positive, and $n^2$ times the error is $0.08375$, $0.08334$ and $0.08333$ for $j = 1$. So the error is close to $1/(12 n^2)$.

2. The sum of all eigenvalues is the trace of the matrix, $\frac1n \sum_{i=1}^{n-1} x_i (1 - x_i) = \frac16 - \frac{1}{6 n^2}$. This is the trapezoid rule for $\int_0^1 x (1 - x) \, dx$, with its error $-\frac{1}{6 n^2}$.
3. At the end nodes the kernel is $0$. For the interior nodes, $a_{ij} = \frac1n k(x_i, x_j) = \frac{1}{n^3} \min(i, j) (n - \max(i, j))$. The second difference matrix $D$ of size $n - 1$, with $2$ on the diagonal and $-1$ beside it, has the inverse $\min(i, j)(n - \max(i, j))/n$. So $a = (n^2 D)^{-1}$. $D$ has the eigenvalues $4 \sin^2(j \pi/(2 n))$, so
$$ \nu_j = \frac{1}{4 n^2 \sin^2(j \pi / (2 n))} = \frac{1}{j^2 \pi^2} + \frac{1}{12 n^2} + O\Big( \frac{j^2}{n^4} \Big) . $$
This explains part 1: each low eigenvalue is too large by about $1/(12 n^2)$. The largest eigenvalues of $D$ are near $4$, so the high $\nu_j$ are near $1/(4 n^2)$, far below $1/(j^2 \pi^2)$. These make the sum come out lower than $\frac16$.
:::

::: solution exr:cst-lean
A solution, checked with Mathlib, is

```lean
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (T : E →L[ℂ] E) (hT : IsCompactOperator T) (hs : (T : E →ₗ[ℂ] E).IsSymmetric) :
    (⨆ μ, Module.End.eigenspace (T : Module.End ℂ E) μ).topologicalClosure = ⊤ :=
  Submodule.topologicalClosure_eq_top_iff.mpr
    (ContinuousLinearMap.orthogonalComplement_iSup_eigenspaces_eq_bot hT hs)

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (T : E →L[ℂ] E) (hT : IsCompactOperator T) (hs : (T : E →ₗ[ℂ] E).IsSymmetric)
    (h : ∀ μ, Module.End.HasEigenvalue (T : Module.End ℂ E) μ → μ = 0) : T = 0 :=
  (ContinuousLinearMap.eq_zero_of_forall_hasEigenvalue_eq_zero hT hs).mp h
```

The first statement is part 3 of @thm:cst-spectral: $\ker T$ is the eigenspace of $0$, so $H$ is the closure of the sum of all eigenspaces. The second is the case of Step 3 where the process stops at once: if $\mu_1 = 0$, then $\lVert T \rVert = |\mu_1| = 0$.
:::
