---
title: Solutions
---

## Check yourself

::: answer chk:mmax-opening
1. Let $I_j = \int x^{2j} e^{-ax^2} \, dx$, so $I_{j+1} = \frac{2j+1}{2a} I_j$. For $u = x e^{-ax^2/2}$, $\lVert u \rVert^2 = I_1$, $u' = (1 - a x^2) e^{-ax^2/2}$ gives $\lVert u' \rVert^2 = I_0 - 2a I_1 + a^2 I_2 = \frac{3a}{2} I_1$, and $\lVert x^2 u \rVert^2 = I_3 = \frac{15}{4a^2} I_1$. The derivative $\frac32 - \frac{15}{2a^3}$ of the quotient vanishes at $a^3 = 5$, where the value is $\frac32 5^{1/3} + \frac34 5^{1/3} = \frac94 \cdot 5^{1/3} \approx 3.8475$.
2. The span of the best even Gaussian and the best odd trial. The two functions are orthogonal in $L^2$, and also for $q$, since $u_1' \overline{u_2'}$ and $x^4 u_1 \overline{u_2}$ are odd. So on their span the quotient is a weighted mean of $1.0817$ and $3.8475$, at most $3.8475$, and @eq:mmax-mu with $k = 2$ gives $\mu_2 \le 3.85$.
:::

::: answer chk:mmax-principle
1. $\sigma(A) = [0, 1]$ has no isolated points, so $\sigma_{ess}(A) = [0, 1]$ and $\Sigma = 0$. There are no eigenvalues below $0$, so by part 2 of @thm:mmax-min-max every $\mu_k(A) = 0$. For $u \ne 0$, $q(u) = \int_0^1 x |u|^2 \, dx > 0$, so the supremum over any subspace $L \ne 0$ is positive, and the infimum $0$ is not attained.
2. With compact resolvent $\sigma_{ess}(A) = \emptyset$, so $\Sigma = \infty$, every $\mu_k$ is an eigenvalue, and $\mu_k \to \Sigma = \infty$ by @thm:mmax-min-max.
:::

::: answer chk:mmax-consequences
1. $N(\lambda, A)$ is the number of $k \ge 1$ with $\pi k < \sqrt\lambda$ for $\lambda > 0$, and $0$ for $\lambda \le 0$. Since $\sqrt{100}/\pi \approx 3.18$, $N(100, A) = 3$.
2. Let $L \subset Q(A')$ have $q'(u) < \lambda \lVert u \rVert^2$ for $u \in L$, $u \ne 0$. Then $L \subset Q(A)$ and $q(u) \le q'(u) < \lambda \lVert u \rVert^2$. So every subspace counted for $A'$ in @lem:mmax-glazman is counted for $A$, and $N(\lambda, A') \le N(\lambda, A)$.
:::

::: answer chk:mmax-bracketing
1. The Dirichlet eigenvalues of each piece are $\pi^2 k^2$, $k \ge 1$, and the Neumann ones $\pi^2 k^2$, $k \ge 0$. So $N_D(\lambda) = 2 \# \{ k \ge 1 : \pi^2 k^2 < \lambda \}$ and $N_N(\lambda) = 2 \# \{ k \ge 0 : \pi^2 k^2 < \lambda \}$. For $(0, 2)$ the eigenvalues are $\pi^2 k^2 / 4$. At $\lambda = 50$, $\lambda / \pi^2 \approx 5.07$, so $N_D = 4$, $N(\lambda, -\Delta_{(0,2)}) = 4$ ($k = 1, \ldots, 4$), the Neumann count of $(0, 2)$ is $5$ ($k = 0, \ldots, 4$) and $N_N = 6$: $4 \le 4 \le 5 \le 6$.
2. Each Neumann piece has the eigenvalue $0$, so $N_N(\lambda) \ge m$ for every $\lambda > 0$. A lower bound $\mu_1 \ge \lambda$ would need $N(\lambda) = 0$, and $N(\lambda) \le N_N(\lambda)$ never gives that.
:::

::: answer chk:mmax-ritz
1. $e^{-x^2/2}$ and $x^2 e^{-x^2/2}$ span the same space as the Hermite functions $g_0$ and $g_2$, which are eigenvectors with the eigenvalues $1$ and $5$. In the orthonormal basis $g_0, g_2$ the compression is $\operatorname{diag}(1, 5)$, so the Ritz values are $1$ and $5$, both exact.
2. $e = \frac{1 + 3}{2} = 2$, $\lVert A u \rVert^2 = \frac{1 + 9}{2} = 5$, and the formula gives $2 - \frac{1}{3} = \frac53 > 1 = \mu_1$. The hypothesis $\nu \le \inf(\sigma(A) \setminus \{ \mu_1 \}) = 3$ fails: $u$ has a component along $g_1$, and $\nu = 5$ is allowed only on the even functions.
:::

::: answer chk:mmax-bound-states
1. With overlapping supports the cross terms $\langle \varphi_{R_j}, H \varphi_{R_k} \rangle$ do not vanish, and they can be positive. The quotient on the span is then not controlled by the quotients of the single functions, and the functions need not even be independent.
2. $c = 2$, so $E(0.01) \approx -\frac{10^{-4}}{4} \cdot 4 = -10^{-4}$. From $k \tan k = \kappa$ with $k^2 + \kappa^2 = 0.01$ the exact value is about $-0.99 \cdot 10^{-4}$.
:::

::: answer chk:mmax-computing
1. With $k = 3$, @eq:mmax-quartic-lower gives $\mu_4 \ge \frac34 \cdot 7^{4/3} \approx 10.04 > 10$, so at most $\mu_1, \mu_2, \mu_3$ lie below $10$.
2. For $n = 2$ the Ritz vector is $g_0$, since $g_1$ is odd. Then $e = \frac54$ and $\lVert A g_0 \rVert^2 - e^2 = \frac72$, a large residual compared with the gap $\nu - e \approx 2.00$, so the bound is $1.25 - 1.75 = -0.50$.
:::

::: answer chk:mmax-link-n11
1. For $c \ge 0$, $a(u, u) \ge 0$, and $\langle u, u \rangle_\rho \le \langle u, u \rangle_{\tilde \rho}$, so the quotient with $\rho$ is at least the quotient with $\tilde \rho$ for every $u$. Take the maximum over $E$ and then the minimum over $E$.
2. With compact resolvent the minimum is attained at the span of the first $k$ eigenfunctions, and on a subspace of finite dimension the quotient attains its maximum on the compact unit sphere. In @eq:mmax-mu, when $\mu_k = \Sigma$ the infimum need not be attained (@chk:mmax-principle).
:::

::: solution exr:mmax-interval-trial
For $u = x(1 - x) \in H_0^1(0, 1)$, $\lVert u' \rVert^2 = \int_0^1 (1 - 2x)^2 \, dx = \frac13$ and $\lVert u \rVert^2 = \frac{1}{30}$, so the quotient is $10$. For $u = \sin \pi x + b \sin 3\pi x$ the two terms are orthogonal in $L^2$ and for $q$, so the quotient is $\pi^2 \frac{1 + 9 b^2}{1 + b^2}$. Both functions lie in $Q(A)$, so by @eq:mmax-mu with $k = 1$ their quotients are at least $\mu_1 = \pi^2$; the second equals $\pi^2$ only for $b = 0$.
:::

::: solution exr:mmax-two-dimensional
$L$ is one of the subspaces in @eq:mmax-mu with $k = 2$, so $\mu_2 \le \sup_L q(u)/\lVert u \rVert^2$. Let $u = x(1 - x)$ and $v = x(1 - x)(1 - 2x)$. About $x = \frac12$, $u$ is even and $v$ odd, so $\langle u, v \rangle = 0$ and $\langle u', v' \rangle = 0$. With $t = x - \frac12$, $v = -2t(\frac14 - t^2)$, and $\lVert v \rVert^2 = \frac{1}{210}$, $\lVert v' \rVert^2 = \frac15$, so $v$ has the quotient $42$. For $w = \alpha u + \beta v$,
$$ \frac{q(w)}{\lVert w \rVert^2} = \frac{\frac13 |\alpha|^2 + \frac15 |\beta|^2}{\frac1{30} |\alpha|^2 + \frac1{210} |\beta|^2} $$
is a weighted mean of $10$ and $42$, with the largest value $42$. So $\mu_2 \le 42$, against $4\pi^2 \approx 39.48$.
:::

::: solution exr:mmax-intervals
For $u \in C_c^\infty(a, b)$ the extension by $0$ lies in $C_c^\infty(c, d)$ with the same $L^2$ norms of $u$ and $u'$. Both spaces are closures in the norm of $H^1$, so the extension maps $H_0^1(a, b)$ isometrically into $H_0^1(c, d)$ and keeps $\lVert u' \rVert^2$. Part 2 of @cor:mmax-monotone gives $\mu_k(c, d) \le \mu_k(a, b)$, that is, $\frac{\pi^2 k^2}{(d - c)^2} \le \frac{\pi^2 k^2}{(b - a)^2}$, which holds since $d - c \ge b - a$.
:::

::: solution exr:mmax-square-count
By @ex:qfrm-box the functions $2 \sin \pi j x \sin \pi k y$, $j, k \ge 1$, form an orthonormal basis of eigenvectors with the eigenvalues $\pi^2 (j^2 + k^2)$. So $\operatorname{ran} E((-\infty, \lambda))$ is spanned by those with $\pi^2(j^2 + k^2) < \lambda$, and $N(\lambda)$ counts the pairs. For $\lambda = 100$, $j^2 + k^2 < 10.13$ gives $(1,1), (1,2), (2,1), (2,2), (1,3), (3,1)$, so $N(100) = 6$. For $\lambda = 200$, $j^2 + k^2 < 20.26$ adds $(2,3), (3,2), (1,4), (4,1), (3,3), (2,4), (4,2)$, so $N(200) = 13$. The values $\lambda / (4\pi)$ are $7.96$ and $15.92$. The counts are lower, by an amount of the order of the boundary term $\sqrt\lambda / \pi$ of @eq:eei-weyl-two.
:::

::: solution exr:mmax-core
1. $C$ lies in $H_0^1(0, 1)$, the form domain of the Dirichlet Laplacian, where the Neumann form is the Dirichlet form. $C$ is a form core of the Dirichlet form, so by @prop:mmax-core for the Dirichlet Laplacian the right side is its $k$-th eigenvalue $\pi^2 k^2$, while $\mu_k(A) = \pi^2 (k - 1)^2$.
2. The proof approximates an orthonormal basis of any finite-dimensional $L \subset Q(A)$ in the form norm by elements of $C$. This fails for $L$ spanned by $1$. Here the form norm is the norm of $H^1(0, 1)$. The closure of $C$ in it is $H_0^1(0, 1)$, whose elements are continuous with the value $0$ at the ends, so $1$ is not a limit. Hence $C$ is not a form core of $A$.
:::

::: solution exr:mmax-monotone
1. Let $C \subset Q(A)$ be a form core of $q'$ with $q \le q'$ on $C$. By @prop:mmax-core for $A'$, $\mu_k(A')$ is the infimum over the subspaces $L \subset C$ of dimension $k$ of $\sup_L q'(u)/\lVert u \rVert^2$. Each such $L$ lies in $Q(A)$, so by @eq:mmax-mu $\mu_k(A) \le \sup_L q(u) / \lVert u \rVert^2 \le \sup_L q'(u)/\lVert u \rVert^2$. Take the infimum over $L$. If $A \le A'$, take $C = Q(A')$.
2. By @prop:qfrm-domain-inclusion, extension by $0$ is an injective linear map $Q_U \to Q_V$ that keeps the norm and the form. It maps every subspace $L \subset Q_U$ of dimension $k$ to a subspace of $Q_V$ of dimension $k$ with the same quotients, so $\mu_k(-\Delta_V) \le \sup_L q_U(u)/\lVert u \rVert^2$. Take the infimum over $L$.
:::

::: solution exr:mmax-ritz
For $u = \sum_j c_j \varphi_j$, $q(u) = \langle c, h c \rangle$ and $\lVert u \rVert = |c|$. Let $c^{(1)}, \ldots, c^{(k)}$ be orthonormal eigenvectors of $h$ for $\nu_1, \ldots, \nu_k$, and let $M \subset L$ be the span of the corresponding $u$. It has dimension $k$, and $\langle c, h c \rangle \le \nu_k |c|^2$ on it, so @eq:mmax-mu gives $\mu_k(A) \le \nu_k$. For $L \subset L'$, extend the basis of $L$ to an orthonormal basis of $L'$. Then $h$ is the upper left $n \times n$ block of the matrix $h'$ of $L'$. By @thm:man-courant-fischer, $\nu'_k$ is the minimum over the subspaces of $\mathbb{C}^{n'}$ of dimension $k$ of the largest Rayleigh quotient of $h'$. The subspaces of $\mathbb{C}^n \times \{ 0 \}$ give the values for $h$, so $\nu'_k \le \nu_k$.
:::

::: solution exr:mmax-hydrogen
1. By @thm:cvar-polar, $\int_{\mathbb{R}^3} f(|x|) \, dx = 4\pi \int_0^\infty r^2 f(r) \, dr$. So $\lVert u_a \rVert^2 = 4\pi \int_0^\infty r^2 e^{-ar^2} \, dr = (\pi/a)^{3/2}$. Since $\nabla u_a = -a x u_a$ and each coordinate contributes $\frac{1}{2a} \lVert u_a \rVert^2$, $\lVert \nabla u_a \rVert^2 = a^2 \cdot \frac{3}{2a} \lVert u_a \rVert^2 = \frac{3a}{2} \lVert u_a \rVert^2$. Finally $\int |u_a|^2 / |x| \, dx = 4\pi \int_0^\infty r e^{-ar^2} \, dr = 2\pi/a$.
2. For $u = e^{-b|x|}$, $\lVert u \rVert^2 = 4\pi \int_0^\infty r^2 e^{-2br} \, dr = \pi / b^3$, $|\nabla u| = b u$ gives $\lVert \nabla u \rVert^2 = \pi / b$, and $\int u^2 / |x| \, dx = 4\pi \int_0^\infty r e^{-2br} \, dr = \pi / b^2$. So the quotient is $b^2 - b$, least at $b = \frac12$ with the value $-\frac14$. For $r > 0$, $\Delta u = u'' + \frac2r u' = (b^2 - \frac{2b}{r}) u$, so $-\Delta u - u/|x| = (-b^2 + \frac{2b - 1}{r}) u = -\frac14 u$ for $b = \frac12$. The function is Lipschitz with a bounded gradient, so this is also the distributional Laplacian on $\mathbb{R}^3$, and it lies in $L^2$ since $1/r^2$ is integrable near $0$. So $u \in H^2(\mathbb{R}^3) = D(H)$ and $H u = -\frac14 u$.
:::

::: solution exr:mmax-triangle
1. $T \subset S$, so part 2 of @cor:mmax-monotone applies.
2. Call the function $w$. Each term vanishes on $x = 0$, $y = 0$, $x = 1$ and $y = 1$, and $w(x, x) = 0$, so $w$ vanishes on $\partial T$, which lies on $y = 0$, $x = 1$ and $y = x$. Both terms satisfy $-\Delta w = \pi^2 (j^2 + k^2) w$. The function is smooth on $\bar T$ and vanishes on the boundary of the convex set $T$, so $w \in Q_T$. Integration by parts gives $q_T(v, w) = \langle v, -\Delta w \rangle$ for $v \in C_c^\infty(T)$, and by density for $v \in Q_T$, so part 4 of @thm:qfrm-representation gives $w \in D(-\Delta_T)$ with the eigenvalue $\pi^2(j^2 + k^2)$. The least one is $5\pi^2$, for $j = 2$, $k = 1$.
3. For $u \in C_c^\infty(T)$ the extension $\tilde u$ lies in $C_c^\infty(S)$, since the support of $u$ stays away from the diagonal, and $\lVert \tilde u \rVert^2 = 2 \lVert u \rVert^2$, $q_S(\tilde u) = 2 q_T(u)$. By density the extension maps $Q_T$ into the antisymmetric functions of $Q_S$ with the same quotients. Expand $\tilde u = \sum 2 c_{jk} \sin \pi j x \sin \pi k y$ as in @ex:qfrm-box. Antisymmetry gives $c_{kj} = -c_{jk}$, so $c_{jj} = 0$, and by @eq:mmax-form-measure
$$ q_S(\tilde u) = \sum_{j, k} \pi^2 (j^2 + k^2) |c_{jk}|^2 \ge 5\pi^2 \sum_{j, k} |c_{jk}|^2 = 5\pi^2 \lVert \tilde u \rVert^2 . $$
So $q_T(u) \ge 5\pi^2 \lVert u \rVert^2$ on $Q_T$, and $\mu_1(-\Delta_T) \ge 5\pi^2$. With part 2, $\mu_1(-\Delta_T) = 5\pi^2$.
:::

::: solution exr:mmax-temple
By @prop:spub-integral, $\int t \, d\mu_u = e$ and $\int t^2 \, d\mu_u = \lVert A u \rVert^2 = \delta^2 + e^2$.

1. $\int (t - \alpha)(t - \beta) \, d\mu_u = \delta^2 + e^2 - (\alpha + \beta) e + \alpha\beta = \delta^2 - (e - \alpha)(\beta - e)$. The integrand is $\ge 0$ outside $(\alpha, \beta)$. If $\mu_u((\alpha, \beta)) = 0$, the integral is $\ge 0$ and $\delta^2 \ge (e - \alpha)(\beta - e)$.
2. On $\sigma(A) \subset (-\infty, \alpha] \cup \{ \mu \} \cup [\beta, \infty)$ both $(t - \mu)(t - \beta)$ and $(t - \mu)(t - \alpha)$ are $\ge 0$. Integration gives $\delta^2 + e^2 - (\mu + \beta) e + \mu\beta \ge 0$, that is, $\mu(\beta - e) \ge \beta e - e^2 - \delta^2$, so $\mu \ge e - \frac{\delta^2}{\beta - e}$. In the same way $\mu (e - \alpha) \le e^2 + \delta^2 - \alpha e$, so $\mu \le e + \frac{\delta^2}{e - \alpha}$.
3. If $\alpha < \inf \sigma(A)$, the condition says that $\mu = \mu_1 = \inf \sigma(A)$ and $\beta \le \inf(\sigma(A) \setminus \{ \mu_1 \})$, and $e > \alpha$ holds always. With $\beta = \nu$ the left inequality is @eq:mmax-temple.
:::

::: solution exr:mmax-square-well
1. $\varphi_j$ is continuous, piecewise smooth and vanishes outside $(-1, 1)$, so $\varphi_j \in H^1(\mathbb{R}) = Q(H_\lambda)$. On $(-1, 1)$ these are the Dirichlet eigenfunctions with the eigenvalues $(j\pi/2)^2$, orthogonal in $L^2$ and for $\int u' \bar v'$. For $u = \sum c_j \varphi_j$ over the $j$ with $j\pi/2 < \sqrt\lambda$, $q(u) = \sum |c_j|^2 ((j\pi/2)^2 - \lambda) \lVert \varphi_j \rVert^2 < 0$ if $u \ne 0$, and @lem:mmax-glazman with the level $0$ gives the bound.
2. $H_\lambda$ commutes with $u(x) \mapsto u(-x)$, so each eigenspace contains an even or an odd eigenfunction $u \in H^2 \subset C^1$. Outside $[-1, 1]$, $u'' = \kappa^2 u$ and $u \in L^2$ force $u = B e^{-\kappa |x|}$ up to the sign on the left, so $u'(1) = -\kappa u(1)$. Inside, $u'' = -(\lambda - \kappa^2) u$. If $\lambda - \kappa^2 \le 0$, then $(u^2)'' = 2u'^2 + 2 u u'' \ge 0$ on $\mathbb{R}$, $u^2$ is convex and tends to $0$, so $u = 0$. So $k^2 = \lambda - \kappa^2 \in (0, \lambda)$, and $u = \cos kx$ or $u = \sin kx$ on $(-1, 1)$. The condition at $1$ is $-k \sin k = -\kappa \cos k$, that is $k \tan k = \kappa$, or $k \cos k = -\kappa \sin k$, that is $-k \cot k = \kappa$.
3. On $(0, \sqrt\lambda)$, $\kappa(k) = \sqrt{\lambda - k^2}$ decreases. $k \tan k$ is positive and increasing only on the intervals $(m\pi, m\pi + \frac\pi2)$, from $0$ to $\infty$, so $k \tan k - \kappa(k)$ has exactly one zero on each such interval with $m\pi < \sqrt\lambda$ (at $k = \sqrt\lambda$, $\kappa = 0$). In the same way $-k \cot k = \kappa$ has one solution on each $((m + \frac12)\pi, (m+1)\pi)$ with $(m + \frac12)\pi < \sqrt\lambda$. The two equations cannot hold at the same $k$, since $\tan^2 k = -1$ is impossible, so each solution is a simple eigenvalue. The count is the number of $j \ge 0$ with $j\pi/2 < \sqrt\lambda$: even $j = 2m$ for $\cos$ and odd $j = 2m + 1$ for $\sin$. Part 1 finds all of them except one.
:::

::: solution exr:mmax-weak-existence
As in @sec:mmax-bound-states, $V \in L^2$, so $H_\lambda$ is self-adjoint on $H^2$ with $\sigma_{ess} = [0, \infty)$ and the form $\lVert u' \rVert^2 + \lambda \int V |u|^2$ on $H^1$. For $u = e^{-\varepsilon |x|}$, $\lVert u \rVert^2 = 1/\varepsilon$ and $\lVert u' \rVert^2 = \varepsilon$, so
$$ \frac{q_\lambda(u)}{\lVert u \rVert^2} = \varepsilon^2 + \lambda \varepsilon \, I(\varepsilon) , \qquad I(\varepsilon) = \int V e^{-2\varepsilon |x|} \, dx . $$
Since $|V e^{-2\varepsilon|x|}| \le |V|$, dominated convergence (@thm:mct-dominated) gives $I(\varepsilon) \to -c$ as $\varepsilon \to 0$. Fix $\lambda$ and take $\varepsilon < \lambda c/2$ so small that $I(\varepsilon) < -c/2$. The quotient is then $< \varepsilon(\varepsilon - \lambda c/2) < 0$, so $\mu_1(H_\lambda) < 0$ is an eigenvalue by @thm:mmax-min-max. With $\varepsilon = \lambda c/2$, the quotient is $\frac{\lambda^2 c^2}{4} + \frac{\lambda^2 c}{2} I(\lambda c/2) = -\frac{\lambda^2 c^2}{4} + o(\lambda^2)$.
:::

::: solution exr:mmax-two-dimensions
1. $V$ is bounded with compact support, so $V \in L^2(\mathbb{R}^2)$, and @thm:essp-schrodinger with $n = 2$ applies. As in @sec:mmax-bound-states, the form is $\lVert \nabla u \rVert^2 + \lambda \int V |u|^2$ on $H^1(\mathbb{R}^2)$.
2. $\varphi$ is Lipschitz with compact support, so $\varphi \in H^1$, and $\nabla \varphi = -x / (|x|^2 \log R)$ on $1 < |x| < R$. So $\lVert \nabla \varphi \rVert^2 = \int_1^R \frac{2\pi r}{r^2 \log^2 R} \, dr = \frac{2\pi}{\log R}$. Since $0 \le \varphi \le 1$ with support in the disc of radius $R$, $\lVert \varphi \rVert^2 \le \pi R^2$.
3. $\varphi = 1$ on the support of $V$, so $q(\varphi) = \frac{2\pi}{\log R} - \lambda c$. With $\log R = \frac{4\pi}{\lambda c}$, $q(\varphi) = -\frac{\lambda c}{2}$, and $\mu_1(H) \le q(\varphi)/\lVert \varphi \rVert^2 \le -\frac{\lambda c}{2\pi R^2} = -\frac{\lambda c}{2\pi} e^{-8\pi/(\lambda c)}$. Since $\sigma_{ess}(H) = [0, \infty)$, this is a negative eigenvalue. Simon [@simon1976] shows that $\log(-E) \sim -4\pi/(\lambda c)$ as $\lambda \to 0$, so the exponent $8\pi$ is not sharp. The choice $\log R = 2\pi(1 + \theta)/(\lambda c)$ gives $E \le -\frac{\lambda c \theta}{\pi (1 + \theta)} e^{-4\pi(1 + \theta)/(\lambda c)}$ for every $\theta > 0$.
4. In two dimensions $\lVert \nabla u \rVert^2$ is invariant under $u(x) \mapsto u(x/R)$. For $u = e^{-\varepsilon |x|}$, $\lVert \nabla u \rVert^2 = \frac\pi2$ for every $\varepsilon$, so $q(u) \to \frac\pi2 - \lambda c$, which is negative only for $\lambda c > \frac\pi2$. The logarithm makes the kinetic energy small.
:::

::: solution exr:mmax-weyl-box
1. The Dirichlet eigenvalues of $R$ are $\pi^2 (j^2/a^2 + k^2/b^2)$ with $j, k \ge 1$, and the Neumann ones the same with $j, k \ge 0$ (@ex:qfrm-box, @prop:qfrm-neumann-box). Let $Z = \{ (x, y) : x, y > 0, \ x^2/a^2 + y^2/b^2 < \lambda/\pi^2 \}$, of area $\frac{ab}{4\pi} \lambda$. A point $(j, k)$ with $j, k \ge 1$ in $Z$ is the upper right corner of a unit square inside $Z$, so the Dirichlet count is at most the area. The unit squares with lower left corners $(j, k)$, $j, k \ge 0$, $j^2/a^2 + k^2/b^2 < \lambda/\pi^2$, cover $Z$, so the Neumann count is at least the area. The two counts differ by the points with $j = 0$ or $k = 0$, at most $(a + b)\sqrt\lambda/\pi + 1$. So both are $\frac{ab}{4\pi}\lambda + O(\sqrt\lambda)$.
2. Let $U$ be made of $m$ squares $R_1, \ldots, R_m$ of side $s$, so $|U| = m s^2$, and $W = U$. Part 1 of @thm:mmax-bracketing gives $N_D(\lambda) \le N(\lambda, -\Delta_U)$ and part 2 gives $N(\lambda, -\Delta_U) \le N_N(\lambda)$. By part 1 of this exercise both $N_D$ and $N_N$ are $m (\frac{s^2}{4\pi}\lambda + O(\sqrt\lambda)) = \frac{|U|}{4\pi}\lambda + O(\sqrt\lambda)$. Divide by $\lambda$.
3. Let $U_j^-$ be the interior of the union of the closed grid squares inside $U$, and $U_j^+$ that of the closed grid squares that meet $\bar U$. Then $U_j^- \subset U \subset U_j^+$, and domain monotonicity in the form $N(\lambda, -\Delta_U) \le N(\lambda, -\Delta_V)$ for $U \subset V$ gives $N(\lambda, -\Delta_{U_j^-}) \le N(\lambda, -\Delta_U) \le N(\lambda, -\Delta_{U_j^+})$. By part 2, the lower and upper limits of $N(\lambda, -\Delta_U)/\lambda$ lie between $|U_j^-|/(4\pi)$ and $|U_j^+|/(4\pi)$. A closed square that meets $\bar U$ and does not lie in $U$ is connected and contains points of $\bar U$ and of the complement of $U$, so it meets $\partial U$. So $|U_j^+| - |U_j^-| \to 0$, and both tend to $|U|$.
:::

::: solution exr:mmax-fischer1905
1. Write $\rho(u) = q(u)/\lVert u \rVert^2$. Fix $y_1, \ldots, y_{k-1}$ and a subspace $L \subset Q(A)$ of dimension $k$. The conditions $u \perp y_j$ cut out a subspace of $L$ of dimension $\ge 1$, so the infimum on the right is at most $\rho(u) \le \sup_L \rho$ for some $u \in L$. Taking the infimum over $L$ and then the supremum over the $y_j$ gives "$\ge$". For "$\le$", let $\varepsilon > 0$ and $P = E((-\infty, \mu_k - \varepsilon))$. By @eq:mmax-counting-mu, $\dim \operatorname{ran} P = N(\mu_k - \varepsilon, A) \le k - 1$, so we can choose $y_1, \ldots, y_{k-1}$ spanning $\operatorname{ran} P$. If $u \in Q(A)$ is orthogonal to them, then $\mu_u$ is carried by $[\mu_k - \varepsilon, \infty)$ and by @eq:mmax-form-measure $\rho(u) \ge \mu_k - \varepsilon$. Let $\varepsilon \to 0$.
2. The first inequality holds since there are fewer trial subspaces than in @eq:mmax-mu. For the second, let $L \subset Q(A)$ have dimension $k + m$. The $m$ conditions $u \perp z_j$ cut out a subspace of $L$ of dimension at least $k$, and any $k$-dimensional subspace $L'$ of it has $\sup_{L'} \rho \le \sup_L \rho$. So $\mu_k(A; z_1, \ldots, z_m) \le \sup_L \rho$. Take the infimum over $L$.
:::

::: solution exr:mmax-temple1928
1. If $u = \alpha \varphi_1 + \beta \varphi_\nu$ with eigenvectors for $\mu_1$ and $\nu$, then $\mu_u = |\alpha|^2 \delta_{\mu_1} + |\beta|^2 \delta_\nu$, the integral in the proof of @thm:mmax-temple is $0$, and every step is an equality.
2. If such a measure exists, the proof of @thm:mmax-temple gives the inequality. Its support lies in $[\mu_1, \infty)$, so $\mu_1 \le e$, and $\mu_1 = e$ would make it $\delta_e$ with $s = e^2$. Conversely, let $e - (s - e^2)/(\nu - e) \le \mu_1 < e$, let $t = e + (s - e^2)/(e - \mu_1)$ and $p = (t - e)/(t - \mu_1) \in (0, 1)$. Then $p \delta_{\mu_1} + (1 - p) \delta_t$ has the mean $e$ and the variance $p(1 - p)(t - \mu_1)^2 = (t - e)(e - \mu_1) = s - e^2$, and $t \ge \nu$ is the assumed inequality.
3. Let $m$ be the Temple value $e - (s - e^2)/(\nu - e)$, and take $t$ and $p$ of part 2 with $\mu_1 = m$, so $t = \nu$. On $\mathbb{C}^2$ let $A = \operatorname{diag}(m, \nu)$ and $u = (\sqrt p, \sqrt{1 - p})$. Then $\langle u, A u \rangle = e$, $\lVert A u \rVert^2 = s$, $\nu \le \inf(\sigma(A) \setminus \{ m \})$, and $\mu_1 = m$. A valid lower bound that depends only on $e$, $s$ and $\nu$ must be $\le m$ here, so it is not better than Temple's.
:::

::: solution exr:mmax-compute-quartic
With $\nu = \frac34 \cdot 3^{4/3} \approx 3.2450615332$, `Quartic` gives the bounds $1.25$ and $-0.504$ for $n = 2$ and $1.071091654200$ and $0.904398942895$ for $n = 4$, so $n = 4$ is the least even $n$ with a positive lower bound (and $n = 3$ the least of all). The gap between the bounds is $1.5 \cdot 10^{-5}$ at $n = 24$ and $3.8 \cdot 10^{-6}$ at $n = 26$, where the bounds are $1.060362156663$ and $1.060358352786$, so $n = 26$ is the least even $n$ with agreement to $10^{-5}$. At $n = 30$ the gap is $6.1 \cdot 10^{-6}$: the lower bounds do not increase steadily, and agreement to $10^{-6}$ first comes at $n = 34$.

The true $\mu_2$ changes only the denominator of @eq:mmax-temple. The distance from $e$ to the lower bound is multiplied by $(\nu - e)/(\mu_2 - e)$, which is $0.797$ for $n = 4$ and $0.7975$ for large $n$. So the lower bound rises from $0.9044$ to $0.9383$ at $n = 4$ and from $1.0603468962$ to $1.0603499884$ at $n = 24$: one fifth of the error goes away, and the order of magnitude stays. The residual, not $\nu$, decides the accuracy.
:::

::: solution exr:mmax-lean-top
Over $\mathbb{R}$, `RCLike.re` is the identity, so the statement of Mathlib becomes the one we want after `simp`.

```lean
import Mathlib

open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [Nontrivial E]

/-- The largest Rayleigh quotient of a symmetric operator is an eigenvalue. -/
theorem iSup_rayleigh_hasEigenvalue (T : E →ₗ[ℝ] E) (hT : T.IsSymmetric) :
    Module.End.HasEigenvalue T (⨆ x : { x : E // x ≠ 0 }, ⟪T x, x⟫ / ‖(x : E)‖ ^ 2) := by
  simpa using hT.hasEigenvalue_iSup_of_finiteDimensional
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
