---
title: Solutions
---

## Check yourself

::: answer chk:qfrm-forms
1. With $m = -C$ as a lower bound, $\lVert u \rVert^2 \le \lVert u \rVert_q^2 = q(u) + (1 + C) \lVert u \rVert^2 \le (1 + 2C) \lVert u \rVert^2$. So the form norm is equivalent to the norm of $\mathcal{H}$, and $Q(q) = \mathcal{H}$ is complete in it.
2. $u_n - u = \frac1n \sin n\pi x$, so $\lVert u_n - u \rVert^2 = \frac{1}{2n^2}$ and $\lVert u_n - u \rVert = \frac{1}{\sqrt 2 \, n} \to 0$. But $q(u_n - u) = \frac{1}{n^2} \int_0^1 n^2 \pi^2 \cos^2 n\pi x \, dx = \frac{\pi^2}{2}$ for every $n$, so $u_n$ does not converge to $u$ in the form norm.
:::

::: answer chk:qfrm-representation
1. $\langle u, A u \rangle = \sum_k (k\pi)^2 |u_k|^2$, and by part 3 of @thm:qfrm-representation the closed form is $q(u) = \sum_k (k\pi)^2 |u_k|^2$ on $Q(q) = D(A^{1/2}) = \{ u \in \ell^2 : \sum_k k^2 |u_k|^2 < \infty \}$. The lower bound is $\pi^2$.
2. With $m = \pi^2$ the shifted form is $q(u) + (1 - \pi^2) \lVert u \rVert^2$, whose operator is $A + 1 - \pi^2$. So $G = (A + 1 - \pi^2)^{-1}$ is the multiplication by $\big( (k^2 - 1)\pi^2 + 1 \big)^{-1}$ on the $k$-th coordinate. Its norm is $1$, attained at $k = 1$.
:::

::: answer chk:qfrm-friedrichs
1. $A_F$ is a closed extension of $S$, so it extends $\bar S$. A self-adjoint operator that extends the self-adjoint operator $\bar S$ equals it by @prop:sadj-maximal.
2. $D(A_F) \subset Q(\bar q_S) = H_0^1(0, 1)$, so every $u \in D(A_F)$ has $u(0) = 0$. The function $u = 1 + h x (1 - x)$ has $u'(0) = h = h u(0)$ and $u'(1) = -h = -h u(1)$, so it lies in the domain of the Robin operator, and $u(0) = 1$.
:::

::: answer chk:qfrm-dirichlet
1. $w$ is continuous on the closed sector and $0$ on its two edges, and $\chi$ vanishes for $|x| \ge \frac12$, so the closed set $\{ |w| \ge \varepsilon \} \cap \operatorname{supp} \chi$ is a compact subset of $U$. Hence $\chi G_\varepsilon(w)$ is $C^1$ with compact support in $U$, and it lies in $Q_U$ by part 2 of @lem:qfrm-lattice. Its gradient $G_\varepsilon(w) \nabla \chi + \chi G_\varepsilon'(w) \nabla w$ tends to $w \nabla \chi + \chi \nabla w$ in $L^2$ by dominated convergence, since $|G_\varepsilon(w)| \le |w|$, $0 \le G_\varepsilon' \le 1$, $G_\varepsilon'(w) \to 1$ where $w > 0$, and $|\nabla w| = \frac23 r^{-1/3}$ is square integrable. So $\chi G_\varepsilon(w) \to v$ in the form norm and $v \in Q_U$. Since $\Delta v$ is bounded, $v \in D(-\Delta_U)$ by @eq:qfrm-dirichlet-domain.
2. The rectangle $(-1, 1) \times (0, 1)$ lies in $U$ and has the first eigenvalue $\pi^2 (\frac14 + 1) = \frac{5\pi^2}{4}$ by @ex:qfrm-box. The square $(-1, 1)^2$ contains $U$ and has $\pi^2 (\frac14 + \frac14) = \frac{\pi^2}{2}$. By @prop:qfrm-domain-inclusion, $4.93 \approx \frac{\pi^2}{2} \le \lambda_1 \le \frac{5\pi^2}{4} \approx 12.34$, and $9.6397$ lies between.
:::

::: answer chk:qfrm-positivity
1. $\langle u, T u \rangle$ is real since $T$ is self-adjoint, and $|T u| \le T |u|$, so $\langle u, T u \rangle \le \int |u| \, |T u| \, d\mu \le \langle |u|, T |u| \rangle$. Since $\lVert |u| \rVert = \lVert u \rVert$, subtracting from $\lVert u \rVert^2$ gives the inequality.
2. Let $z_1 < \cdots < z_r$ be the zeros. On each interval between them $|u| = \pm u$ is $C^1$ with $|u|' = \pm u'$. So $|u|$ is continuous and piecewise $C^1$, hence absolutely continuous with the derivative $\operatorname{sign}(u) u'$ almost everywhere. This lies in $L^2$, and $|(|u|)'| = |u'|$ almost everywhere, so the integrals agree.
:::

::: answer chk:qfrm-extensions
1. For $u \in D(A_K)$ let $b = u'(0) = u'(1) = u(1) - u(0)$. Integration by parts gives $\langle u, A_K u \rangle = -\int_0^1 \bar u u'' = \int_0^1 |u'|^2 - \big( \overline{u(1)} - \overline{u(0)} \big) b = \int_0^1 |u'|^2 - |u(1) - u(0)|^2$. By the Cauchy-Schwarz inequality $|u(1) - u(0)|^2 = |\int_0^1 u'|^2 \le \int_0^1 |u'|^2$, with equality only for constant $u'$, that is, on $\ker A_K$.
2. The value $u(0)$ is continuous on $H^1(0, 1)$ by @eq:qfrm-trace-bound, so $u(0) = 0$ defines a closed subspace, and the condition stays in the closure. The derivative $u'(0)$ is not continuous for the form norm: the $C^1$ functions with $u'(0) = u'(1) = 0$ are dense in $H^1(0, 1)$, so putting the Neumann condition into the domain gives a form whose closure is $q_N$ again. The condition can only come out of the operator.
:::

::: answer chk:qfrm-computing
1. $V_\ell \subset Q_U$, so the minimum of $q_U(u) / \lVert u \rVert^2$ over $V_\ell$ is at least its infimum $\lambda_1$ over $Q_U$. Halving $\ell$ gives $V_\ell \subset V_{\ell/2}$, and a minimum over a larger space is smaller.
2. With the gradients $g_1 = (-1, 0)/\ell$, $g_2 = (1, -1)/\ell$, $g_3 = (0, 1)/\ell$ and the area $\ell^2/2$, the entries $\frac{\ell^2}{2} g_i \cdot g_j$ form the matrix $\frac12 \begin{pmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{pmatrix}$. The entry for $(0, 0)$ and $(\ell, \ell)$, the ends of the diagonal, is $0$. In the other triangle $(0, 0), (\ell, \ell), (0, \ell)$ the hat functions at the ends of the diagonal are $1 - y/\ell$ and $x/\ell$, with orthogonal gradients, so the entry is $0$ there as well.
:::

::: answer chk:qfrm-link-n11
1. For $\varphi \in C_c^\infty(U)$ the integrals of $|\varphi|^2$ and $|\nabla \varphi|^2$ over $U$ and over $\mathbb{R}^n$ agree, so extension by $0$ is an isometry from $C_c^\infty(U)$ with the norm of $H^1(U)$ into $H^1(\mathbb{R}^n)$. It extends to an isometry of the closures. The limit in $H^1(\mathbb{R}^n)$ of the extensions is $0$ outside $U$ and equals the limit in $H^1(U)$ on $U$, so the extended map is extension by $0$, and its image is the closure $Q_U$.
2. All of them with $\Delta u \in L^2$, and these are exactly the $u \in H_0^1 \cap H^2$ of the square. If $u \in H_0^1$ and $f = -\Delta u \in L^2$, then $u$ is the weak solution for $f$, and @thm:edq-convex gives $u \in H^2$. So $D(-\Delta_U) = H^2 \cap H_0^1$ for the square.
:::

## Exercises

::: solution exr:qfrm-multiplication
The form norm with $m = 0$ is $\lVert u \rVert_q^2 = \int (1 + g) |u|^2 \, d\mu$, so $Q(q)$ is the space $L^2((1 + g) \mu)$, which is complete. For $u \in L^2$ let $u_n = u \chi_{\{ g \le n \}} \in C$. By dominated convergence $u_n \to u$ in $L^2$, so $C$ is dense, and for $u \in Q(q)$ also in $L^2((1 + g)\mu)$, so $C$ is a form core. If $g v \in L^2$, then $q(u, v) = \langle u, g v \rangle$ for $u \in Q(q)$, and part 4 of @thm:qfrm-representation puts $v$ in $D(A)$ with $A v = g v$. Conversely, if $q(u, v) = \langle u, f \rangle$ for all $u \in Q(q)$, take $u = \chi_E h$ with $E \subset \{ g \le n \}$ of finite measure and $h$ bounded. Then $\int_E \bar h (g v - f) \, d\mu = 0$ for all such $E$ and $h$, so $g v = f$ almost everywhere on $\{ g \le n \}$ for every $n$, and $g v = f \in L^2$.
:::

::: solution exr:qfrm-c1-closure
The form norm with $m = 0$ is the norm of $H^1(0, 1)$. If $u_n \in C^1[0, 1]$ is Cauchy for it and $u_n \to 0$ in $L^2$, then $u_n$ converges in the complete space $H^1(0, 1)$, the limit is $0$, and $q(u_n) \to 0$. So @eq:qfrm-closable holds. The closure has the domain $\overline{C^1[0, 1]}$ in $H^1(0, 1)$. This is all of $H^1(0, 1)$: for $u \in H^1(0, 1)$ choose continuous $g_n \to u'$ in $L^2$ and let $u_n(x) = u(0) + \int_0^x g_n$. Then $u_n \in C^1[0, 1]$, $u_n' \to u'$ in $L^2$, and $\sup |u_n - u| \le \lVert g_n - u' \rVert \to 0$. So the closure is $q_N$, whose operator is the Neumann operator by @ex:qfrm-interval-forms.

For the restriction, the closure of $\{ u \in C^1[0, 1] : u(0) = u(1) = 0 \}$ in $H^1(0, 1)$ contains $C_c^\infty(0, 1)$, hence $H_0^1(0, 1)$, and it lies in $H_0^1(0, 1)$, which is closed since $u \mapsto u(0)$ and $u \mapsto u(1)$ are continuous by @eq:ubd-sup-bound. So the closure is $q_D$.
:::

::: solution exr:qfrm-half-line-friedrichs
For $u \in C_c^\infty(0, \infty)$, $\langle u, S u \rangle = \int_0^\infty |u'|^2 \ge 0$, and the form norm is the norm of $H^1(0, \infty)$. Let $Q_0 = \{ u \in H^1(0, \infty) : u(0) = 0 \}$, closed since $u \mapsto u(0)$ is continuous. The closure of $C_c^\infty(0, \infty)$ lies in $Q_0$. Conversely let $u \in Q_0$. With $\theta$ smooth, $1$ on $[0, 1]$ and $0$ on $[2, \infty)$, $\theta(x/R) u \to u$ in $H^1$ as $R \to \infty$ by dominated convergence, since the derivative of $\theta(x/R)$ is at most $\lVert \theta' \rVert_\infty / R$. A function in $Q_0$ that vanishes on $[b, \infty)$ lies in $H_0^1(0, b)$, and by @exr:ubd-closure-cc, scaled to $(0, b)$, it is a limit of functions in $C_c^\infty(0, b)$. So $Q(\bar q_S) = Q_0$.

$A_D^{+}$ is self-adjoint, it extends $S$, since the odd extension of $\varphi \in C_c^\infty(0, \infty)$ is smooth, and its domain consists of restrictions of odd functions in $H^2(\mathbb{R})$, which lie in $H^1(0, \infty)$ and vanish at $0$. So $D(A_D^{+}) \subset Q(\bar q_S)$, and $A_D^{+} = A_F$ by part 4 of @thm:qfrm-friedrichs. The Neumann operator on the half-line, built from the even extension as in Chapter 4, is another nonnegative extension. Its form is $\int_0^\infty |u'|^2$ on all of $H^1(0, \infty)$, as for $q_N$ in @ex:qfrm-interval-forms.
:::

::: solution exr:qfrm-robin-large
For $0 \le h \le h'$, $q_h \le q_{h'}$ on $H^1(0, 1)$, and by part 1 of @thm:qfrm-representation $\lambda_1(h) \le \lambda_1(h')$. On $H_0^1(0, 1)$, $q_h = q_D$, so $\lambda_1(h) \le \inf q_D(u) = \pi^2$ over unit vectors. The function $u = \cos k (x - \frac12)$ has $u(0) = \cos \frac k2$ and $u'(0) = k \sin \frac k2$, so $u'(0) = h u(0)$ is $k \tan \frac k2 = h$, and $u'(1) = -h u(1)$ follows by symmetry. On $(0, \pi)$ the function $k \tan \frac k2$ increases from $0$ to $\infty$, so for $h > 0$ there is exactly one root there. The odd functions $\sin k (x - \frac12)$ need $k \cot \frac k2 = -h < 0$, so $k > \pi$, and an eigenvalue below $\pi^2$ comes from the even root. So $\lambda_1(h) = k^2$ with this root.

Put $k = \pi - \delta$. Then $\tan \frac k2 = \cot \frac\delta2 = \frac2\delta - \frac\delta6 + O(\delta^3)$, and the equation becomes $\frac{2\pi}{\delta} - 2 + O(\delta) = h$. So $\delta = \frac{2\pi}{h + 2} + O(h^{-3}) = \frac{2\pi}{h} + O(h^{-2})$, and
$$ \lambda_1(h) = (\pi - \delta)^2 = \pi^2 - 2\pi\delta + \delta^2 = \pi^2 - \frac{4\pi^2}{h} + O(h^{-2}) . $$
For $h = 100$ the two terms give $9.4748$, against $9.4865$. For $h = 10$ they give $5.92$, against $6.9047$: the term $O(h^{-2})$ is still large. The form $\delta = 2\pi/(h + 2)$ gives $9.4864$ and $6.854$.
:::

::: solution exr:qfrm-lsc-weak
Let $q(u_n) \to c$ along a subsequence. Then $\lVert u_n \rVert_q^2 = q(u_n) + (1 - m) \lVert u_n \rVert^2$ is bounded. $Q(q)$ is a Hilbert space, hence reflexive, and by part 2 of @thm:wtop-reflexive-ball a further subsequence converges weakly in $Q(q)$ to some $v$. For $h \in \mathcal{H}$ the map $w \mapsto \langle h, w \rangle$ is a bounded linear functional on $Q(q)$, since $\lVert w \rVert \le \lVert w \rVert_q$. So $\langle h, u_n \rangle \to \langle h, v \rangle$, and also $\langle h, u_n \rangle \to \langle h, u \rangle$. Hence $u = v \in Q(q)$. The norm of $Q(q)$ is convex and continuous, so @cor:wtop-lower-semicontinuous gives $\lVert u \rVert_q^2 \le \liminf \lVert u_n \rVert_q^2 = c + (1 - m) \lVert u \rVert^2$, since $\lVert u_n \rVert \to \lVert u \rVert$. So $q(u) \le c$.

Conversely, assume the property and let $(u_n)$ be Cauchy in the form norm. It converges in $\mathcal{H}$ to some $u$. For fixed $n$, $u_k - u_n \to u - u_n$ in $\mathcal{H}$ and $\liminf_k q(u_k - u_n) \le \varepsilon_n$ with $\varepsilon_n \to 0$, so $u - u_n \in Q(q)$ with $q(u - u_n) \le \varepsilon_n$. After the shift that makes $q \ge \lVert \cdot \rVert^2$, this says $u_n \to u$ in the form norm, so $Q(q)$ is complete.
:::

::: solution exr:qfrm-domain-inclusion
A function $\varphi \in C_c^\infty(U)$, extended by $0$, lies in $C_c^\infty(V)$, and as a function on $\mathbb{R}^n$ it is the same function, with the same norm in $H^1(\mathbb{R}^n)$. So the closure $Q_U$ of $C_c^\infty(U)$ in $H^1(\mathbb{R}^n)$ lies in the closure $Q_V$ of $C_c^\infty(V)$, and both forms are $\int |\nabla u|^2$, so $q_V = q_U$ on $Q_U$. By part 1 of @thm:qfrm-representation, $\inf \sigma(-\Delta_V)$ is the infimum of $q_V(u)$ over unit vectors of $Q_V$, a larger set than the unit vectors of $Q_U$, so it is at most $\inf \sigma(-\Delta_U)$. Equality can hold for $U \ne V$: for $V = \mathbb{R}^n$ and $U = \mathbb{R}^n \setminus \{0\}$ with $n \ge 2$, @ex:qfrm-punctured gives $-\Delta_U = -\Delta_V$, and both lower bounds are $0$.
:::

::: solution exr:qfrm-neumann-box
*Part 1.* On one interval $(0, a)$, let $f \in L^2(0, a)$ be orthogonal to all $\cos(k\pi x/a)$, $k \ge 0$. Its even extension $F$ to $(-a, a)$ is orthogonal to the cosines, since $\int_{-a}^a F \cos = 2 \int_0^a f \cos$, and to the sines, since $F$ is even. These form the Fourier basis of $L^2(-a, a)$, so $F = 0$ and $f = 0$. The norms give the factors $\nu_k$. For the box, the products of the bases in the separate variables are orthonormal, and completeness follows by Fubini's theorem and induction on $n$, as in @ex:qfrm-box. The same argument with the odd extension shows that the sines $\sin(k\pi x/a)$, $k \ge 1$, are complete in $L^2(0, a)$, so the $s_{k,j}$ with $k_j \ge 1$ form an orthonormal basis.

*Part 2.* Fix $j$ and $k$ with $k_j \ge 1$. Then $s_{k,j} = \sigma(x_j) \tau(x')$, where $\sigma$ is the sine factor, which lies in $H_0^1(0, a_j)$, and $\tau$ is the product of the other factors, smooth on the closed face. Choose $\sigma_m \in C_c^\infty(0, a_j)$ with $\sigma_m \to \sigma$ in $H^1$, and $\tau_m$ in $C_c^\infty$ of the open face with $\tau_m \to \tau$ in $L^2$. By the definition of the weak derivative, $\langle \sigma_m \tau_m, \partial_j u \rangle = -\langle \sigma_m' \tau_m, u \rangle$, and in the limit
$$ \langle s_{k,j}, \partial_j u \rangle = -\langle \partial_j s_{k,j}, u \rangle = -\frac{k_j \pi}{a_j} \langle c_k, u \rangle , $$
since $\partial_j s_{k,j} = \frac{k_j \pi}{a_j} c_k$ and the factors $\nu$ for the sine and the cosine agree when $k_j \ge 1$. Parseval's identity in the basis $(s_{k,j})$ gives $\lVert \partial_j u \rVert^2 = \sum_{k_j \ge 1} (k_j \pi / a_j)^2 |\langle c_k, u \rangle|^2$, and the sum over $j$ is $\sum_k \mu_k |\langle c_k, u \rangle|^2$. Conversely, if this sum is finite, put $g_j = -\sum_{k_j \ge 1} (k_j\pi/a_j) \langle c_k, u \rangle s_{k,j} \in L^2(R)$. For $\varphi \in C_c^\infty(R)$, $\langle \partial_j \varphi, c_k \rangle = -\langle \varphi, \partial_j c_k \rangle = \frac{k_j\pi}{a_j} \langle \varphi, s_{k,j} \rangle$, so $-\langle \partial_j \varphi, u \rangle = -\sum_k \langle \partial_j \varphi, c_k \rangle \langle c_k, u \rangle = \langle \varphi, g_j \rangle$. So $\partial_j u = g_j$ in the sense of distributions, and $u \in H^1(R)$.

*Part 3.* The unitary map $u \mapsto (\langle c_k, u \rangle)_k$ onto $\ell^2$ carries the form to $\sum_k \mu_k |x_k|^2$ on its domain, which is closed with the operator of multiplication by $\mu_k$ by @exr:qfrm-multiplication. So $-\Delta_R^N c_k = \mu_k c_k$, the lower bound is $\mu_0 = 0$, and since only finitely many $k$ have $\mu_k \le C$ for each $C$, the eigenvalues have finite multiplicity and tend to $\infty$, which is compact resolvent by @thm:spub-compact-resolvent.
:::

::: solution exr:qfrm-half-line-robin
For $u \in H^1(0, \infty)$ the function $|u|^2$ has the derivative $2 \operatorname{Re}(\bar u u') \in L^1$, so it has a limit at $\infty$, which is $0$ since $|u|^2$ is integrable. So $|u(0)|^2 = -2 \operatorname{Re} \int_0^\infty \bar u u' \le 2 \lVert u \rVert \lVert u' \rVert \le \varepsilon \lVert u' \rVert^2 + \varepsilon^{-1} \lVert u \rVert^2$. With $\varepsilon = 1/(2|\alpha|)$ this gives $q(u) \ge \frac12 \lVert u' \rVert^2 - 2\alpha^2 \lVert u \rVert^2$, and also $q(u) \le \frac32 \lVert u' \rVert^2 + 2\alpha^2 \lVert u \rVert^2$. So $q$ is bounded below and its form norm is equivalent to the norm of $H^1(0, \infty)$: $q$ is closed.

Let $v$ be in the domain of the operator, with $q(u, v) = \langle u, f \rangle$ for $u \in H^1(0, \infty)$. Test functions give $-v'' = f$ in the sense of distributions, so $v' \in H^1$ on each bounded interval by @lem:sadj-weak-derivative, and $v \in H^2(0, \infty)$. For $u \in H^1$ with bounded support, $\int_0^\infty \bar u' v' = -\overline{u(0)} v'(0) - \int_0^\infty \bar u v''$, so $q(u, v) - \langle u, f \rangle = \overline{u(0)} (\alpha v(0) - v'(0)) = 0$, and $v'(0) = \alpha v(0)$. Conversely every $v \in H^2(0, \infty)$ with this condition has $q(u, v) = \langle u, -v'' \rangle$, so by part 4 of @thm:qfrm-representation the operator is $-v''$ on these $v$.

For $\alpha < 0$, $v = e^{\alpha x}$ lies in $H^2(0, \infty)$, $v'(0) = \alpha = \alpha v(0)$, and $-v'' = -\alpha^2 v$. With $\varepsilon = 1/|\alpha|$, $\alpha |u(0)|^2 \ge -\lVert u' \rVert^2 - \alpha^2 \lVert u \rVert^2$, so $q(u) \ge -\alpha^2 \lVert u \rVert^2$, and the eigenvalue $-\alpha^2$ is the bottom of the spectrum.
:::

::: solution exr:qfrm-form-sum
$q(u) \ge (m_1 + m_2) \lVert u \rVert^2$. With this lower bound, $\lVert u \rVert_q^2 = \lVert u \rVert_{q_1}^2 + \lVert u \rVert_{q_2}^2 - \lVert u \rVert^2$, which lies between $\frac12 (\lVert u \rVert_{q_1}^2 + \lVert u \rVert_{q_2}^2)$ and $\lVert u \rVert_{q_1}^2 + \lVert u \rVert_{q_2}^2$, since $\lVert u \rVert \le \lVert u \rVert_{q_i}$. A Cauchy sequence for $q$ is Cauchy for $q_1$ and $q_2$, so it converges in $Q(q_1)$ and in $Q(q_2)$, and both limits are its limit $u$ in $\mathcal{H}$. So $u \in Q(q)$ and the sequence converges to $u$ in the form norm of $q$.

If $v \in D(A_1) \cap D(A_2)$ and $u \in Q(q_1) \cap Q(q_2)$, then $q(u, v) = \langle u, A_1 v \rangle + \langle u, A_2 v \rangle$, and part 4 of @thm:qfrm-representation gives $v \in D(A_1 \dotplus A_2)$ with $(A_1 \dotplus A_2) v = A_1 v + A_2 v$.

The form of $M_V$ is $\int V |u|^2$ on $\{ V^{1/2} u \in L^2 \}$ by @exr:qfrm-multiplication, and the form of $-\Delta$ is $\int |\nabla u|^2$ on $H^1(\mathbb{R}^n)$. For $\varphi \in C_c^\infty(\mathbb{R}^n)$, $\int V |\varphi|^2 \le \lVert \varphi \rVert_\infty^2 \int_{\operatorname{supp} \varphi} V < \infty$, so the intersection contains $C_c^\infty(\mathbb{R}^n)$ and is dense. For $n = 1$ let $(r_k)$ enumerate the rationals and $V(x) = \sum_k 2^{-k} |x - r_k|^{-1/2}$. On an interval $I$, $\int_I |x - r|^{-1/2} \, dx \le 2 \sqrt{2|I|}$ for every $r$, so $V$ is integrable on bounded sets. If $u \in H^2(\mathbb{R})$ and $V u \in L^2$, then $u$ is continuous, and $u(r_k) \ne 0$ would give $|V u|^2 \ge c |x - r_k|^{-1}$ near $r_k$, which is not integrable. So $u = 0$ on the rationals and $u = 0$: $D(-\Delta) \cap D(M_V) = \{0\}$.
:::

::: solution exr:qfrm-ball
The cube $(-1/\sqrt n, 1/\sqrt n)^n$ of side $2/\sqrt n$ lies in $B$, since its corners have norm $1$, and its first eigenvalue is $n \pi^2 / (2/\sqrt n)^2 = n^2 \pi^2 / 4$. The cube $(-1, 1)^n$ contains $B$ and has $n \pi^2 / 4$. @prop:qfrm-domain-inclusion gives the two bounds. For $n = 2$ they are $4.93 \le 5.7832 \le 9.87$, and the lower bound is much closer. The outer square has the area $4$, near the area $\pi$ of the disk, while the inner square has the area $2$, and an eigenvalue scales like the inverse of the area: $\lambda_1(t U) = t^{-2} \lambda_1(U)$.
:::

::: solution exr:qfrm-punctured-disk
$Q_U \subset Q_D$ by @prop:qfrm-domain-inclusion. Since $C_c^\infty(D)$ is a form core of $q_D$ and $Q_U$ is closed in $H^1(\mathbb{R}^2)$, it is enough to show $\varphi \in Q_U$ for $\varphi \in C_c^\infty(D)$. Let $\eta_\varepsilon$ be the cutoff of @ex:qfrm-punctured for $n = 2$. Then $(1 - \eta_\varepsilon) \varphi \to \varphi$ in $H^1$ as $\varepsilon \to 0$, so it is enough to show $\psi = (1 - \eta_\varepsilon) \varphi \in Q_U$. The function $\psi$ vanishes for $|x| \le \varepsilon^2$, so its support contains only the finitely many $p_k$ with $2^{-k} \ge \varepsilon^2$. Let $\delta$ be less than half the distance between any two of these points and less than their distance to $\{0\}$, and put $\psi_\delta = \psi \prod_k (1 - \eta_\delta(x - p_k))$ over these $k$. The supports of the factors $\eta_\delta(\cdot - p_k)$ are disjoint, so $\psi - \psi_\delta = \sum_k \eta_\delta(x - p_k) \psi$, and each term tends to $0$ in $H^1$ by the estimate of @ex:qfrm-punctured. The function $\psi_\delta$ lies in $C_c^\infty(U)$. So $\psi \in Q_U$, and $Q_U = Q_D$ with the same form. By the uniqueness in @thm:qfrm-representation, $-\Delta_U = -\Delta_D$.
:::

::: solution exr:qfrm-krein-zero
For $u, v \in D(A_K)$ put $b_u = u(1) - u(0) = u'(0) = u'(1)$ and $b_v$ in the same way. Integration by parts gives
$$ \langle u, A_K v \rangle = \int_0^1 \bar u' v' - \big[ \bar u v' \big]_0^1 = \int_0^1 \bar u' v' - \overline{b_u} \, b_v , $$
which is symmetric in $u$ and $v$ up to conjugation, so $A_K$ is symmetric. It is densely defined since $C_c^\infty(0, 1) \subset D(A_K)$. With $u = v$ it is $\int |u'|^2 - |\int u'|^2 \ge 0$. If $A_K u = 0$, then $u'' = 0$, so $u = a + b x$, and these satisfy the conditions. For $z = -1$ and $f \in L^2$, let $u_p \in H^2(0, 1)$ be a solution of $-u'' + u = f$. The general solution is $u_p + \alpha e^x + \beta e^{-x}$, and the two conditions $u'(0) = u(1) - u(0)$ and $u'(1) = u(1) - u(0)$ are two linear equations for $(\alpha, \beta)$. If $f = 0$ and $u$ satisfies them, then $0 = \langle u, (A_K + 1) u \rangle \ge \lVert u \rVert^2$, so the homogeneous system has only the zero solution, the system is invertible, and $A_K + 1$ is onto. By @prop:sadj-real-point, $A_K$ is self-adjoint.

The map $u(x) \mapsto u(1 - x)$ preserves $D(A_K)$ and commutes with $A_K$, so the eigenfunctions split into even and odd ones about $\frac12$. For $\lambda = k^2 > 0$, $u = \cos k(x - \frac12)$ has $u'(0) = k \sin \frac k2 = -u'(1)$, so $\sin \frac k2 = 0$, $k = 2\pi j$, and then $u(1) - u(0) = 0 = u'(0)$: the eigenvalues $4\pi^2 j^2$. For $u = \sin k(x - \frac12)$, $u'(0) = u'(1) = k \cos \frac k2$ and $u(1) - u(0) = 2 \sin \frac k2$, so the condition is $\tan \frac k2 = \frac k2$. With $s = k/2$, bisection for $\sin s - s \cos s$ on $(\pi, \frac{3\pi}{2})$ gives $s \approx 4.49341$, so $k \approx 8.98682$ and $\lambda \approx 80.763$. The next roots give $\lambda \approx 238.72$ and so on, and with $0$ of multiplicity $2$ the spectrum begins $0, 0, 39.478, 80.763, 157.914$.
:::

::: solution exr:qfrm-interval-positivity
For $U = (0, 1)$, $Q_U = H_0^1(0, 1)$ and $q_U = q_D$ by @ex:qfrm-friedrichs-interval and the discussion after @def:qfrm-dirichlet-laplacian. Part 1 of @lem:qfrm-lattice gives $|u| \in H_0^1(0, 1)$ with $q_D(|u|) \le q_D(u)$, so $e^{-tA_D}$ is positivity preserving by @thm:qfrm-beurling-deny. The eigenfunctions $\sqrt 2 \sin k\pi x$ with the eigenvalues $k^2 \pi^2$ give the kernel $2 \sum_{k \ge 1} e^{-k^2\pi^2 t} \sin k\pi x \sin k\pi y$. For small $t$ about $t^{-1/2}$ terms have sizes near their maximum, with signs that change with $k$, and the positivity comes from cancellation that the series does not show. For large $t$, $|\sin k\theta| \le k |\sin \theta|$ gives
$$ p_t(x, y) \ge 2 \sin \pi x \sin \pi y \Big( e^{-\pi^2 t} - \sum_{k \ge 2} k^2 e^{-k^2 \pi^2 t} \Big) , $$
which is positive once $\sum_{k \ge 2} k^2 e^{-(k^2 - 1)\pi^2 t} < 1$, for example for $t \ge 0.2$, where the sum is about $0.011$.
:::

::: solution exr:qfrm-half-square
On $y = 0$ and on $x = \pi$ both terms vanish, and on $y = x$ the two terms are equal. Each term is a product of sines with $-\Delta = 1 + 4 = 5$. With $\sin 2y = 2 \sin y \cos y$, $u = 2 \sin x \sin y (\cos y - \cos x)$, which is positive on $T$, since $0 < y < x < \pi$ gives $\cos y > \cos x$. So $u|_T$ is real, continuous, in $H^1$ when extended by $0$, and $0$ outside $T$, so it lies in $Q_T$ by part 2 of @lem:qfrm-lattice, and in $D(-\Delta_T)$ by @eq:qfrm-dirichlet-domain. So $5$ is an eigenvalue of $-\Delta_T$ and $\lambda_1(T) \le 5$.

Let $\sigma(x, y) = (y, x)$. If $\varphi_m \in C_c^\infty(T)$ tend to $v$ in the form norm, then $\varphi_m - \varphi_m \circ \sigma \in C_c^\infty(W)$, with the norm $\sqrt 2$ times that of $\varphi_m$, so these functions converge in $H^1$ to the extension $\tilde v$, and $\tilde v \in Q_W$. Let $-\Delta_T v = \lambda v$ and let $w \in C_c^\infty(W)$ be real. Write $w = w_s + w_a$ with $w_s = \frac12 (w + w \circ \sigma)$ and $w_a = \frac12 (w - w \circ \sigma)$. Since $\sigma$ preserves the measure and the dot product of gradients, and $\tilde v \circ \sigma = -\tilde v$, the integrals of $\nabla w_s \cdot \nabla \tilde v$ and of $w_s \tilde v$ are $0$. The function $w_a$ vanishes on the diagonal and near the other sides of $T$, so $w_a$ restricted to $T$ lies in $Q_T$ by part 2 of @lem:qfrm-lattice. So
$$ q_W(w, \tilde v) = 2 \int_T \nabla w_a \cdot \nabla v = 2 \lambda \int_T w_a v = \lambda \langle w, \tilde v \rangle . $$
This holds for complex $w$ too, and by continuity for $w \in Q_W$. Part 4 of @thm:qfrm-representation gives $-\Delta_W \tilde v = \lambda \tilde v$. By @ex:qfrm-box with $a = \pi$, the eigenvalues of $W$ are $j^2 + k^2$. The eigenvalue $2$ has the eigenspace spanned by $\sin x \sin y$, which is symmetric, while $\tilde v$ is antisymmetric and not $0$. So $\lambda \ne 2$, hence $\lambda \ge 5$, and $\lambda_1(T) = 5$.
:::

::: solution exr:qfrm-friedrichs1934
1. $[u, v]$ is linear in $v$, and $\overline{[v, u]} = \overline{\langle v, S u \rangle} = \langle S u, v \rangle = \langle u, S v \rangle = [u, v]$ by symmetry. $[u, u] \ge \lVert u \rVert^2$ is $S \ge 1$, so the form is an inner product.
2. The inclusion has norm at most $1$, so it extends to $J : \mathcal{K} \to \mathcal{H}$ with $\lVert J \rVert \le 1$. Let $x \in \mathcal{K}$ with $J x = 0$, the limit of a Cauchy sequence $(u_n)$ in $D(S)$ with $u_n \to 0$ in $\mathcal{H}$. Then $[u_n, u_n] \le C$. Given $\varepsilon > 0$, take $N$ with $[u_n - u_m, u_n - u_m] \le \varepsilon^2$ for $n, m \ge N$. In $[u_n, u_n] = [u_n, u_n - u_m] + \langle S u_n, u_m \rangle$ the first term is at most $C^{1/2} \varepsilon$ by the Cauchy-Schwarz inequality, and the second tends to $0$ as $m \to \infty$. So $[u_n, u_n] \le C^{1/2} \varepsilon$ for $n \ge N$, and $x = \lim u_n = 0$.
3. For $f \in \mathcal{H}$, $w \mapsto \langle f, J w \rangle$ is a bounded linear functional on $\mathcal{K}$, of norm at most $\lVert f \rVert$. By @thm:hilb-riesz-frechet there is one $G f \in \mathcal{K}$ with $[G f, w] = \langle f, J w \rangle$, that is, $[w, G f] = \langle J w, f \rangle$. As in the proof of @thm:qfrm-representation, $[G f, G f] = \langle J G f, f \rangle \le \lVert G f \rVert_{\mathcal{K}} \lVert f \rVert$, so $JG$ is bounded on $\mathcal{H}$ with norm at most $1$. Since $\langle J G g, f \rangle = [G g, G f] = \overline{[G f, G g]} = \langle g, J G f \rangle$, $JG$ is self-adjoint. If $J G f = 0$, then $G f = 0$, since $J$ is injective by part 2, so $\langle J w, f \rangle = [w, G f] = 0$ for $w \in D(S)$, and $f = 0$ since $D(S)$ is dense in $\mathcal{H}$. So $JG$ is injective, and its range is dense, since $(\operatorname{ran} JG)^\perp = \ker JG = 0$ for the self-adjoint $JG$. The inverse $A$ of $JG$ is therefore densely defined and symmetric with range $\mathcal{H}$, so it is self-adjoint by @prop:sadj-real-point. For $v, w \in D(S)$, $[w, v] = \langle w, S v \rangle = [w, G S v]$, and since $D(S)$ is dense in $\mathcal{K}$, $v = G S v$. So $v \in D(A)$ and $A v = S v$.
4. $J(\mathcal{K})$ with the norm of $\mathcal{K}$ is the completion of $D(S)$ in the form norm, which is $Q(\bar q_S)$ by the construction after @eq:qfrm-closable. So $D(A) = \operatorname{ran} JG \subset Q(\bar q_S)$, $A$ is a self-adjoint extension of $S$, and $A = A_F$ by part 4 of @thm:qfrm-friedrichs.
:::

::: solution exr:qfrm-beurlingdeny1958
1. Let $p = q + \lambda \lVert \cdot \rVert^2$, a closed form with the operator $\lambda + A$. Since $(\lambda + A) u = \lambda f$, $p(w, u) = \lambda \langle w, f \rangle$ for $w \in Q(q)$, and
$$ J(w) = p(w) - 2 \lambda \operatorname{Re} \langle f, w \rangle + \lambda \lVert f \rVert^2 = p(w - u) - p(u) + \lambda \lVert f \rVert^2 . $$
Since $p(w - u) \ge \lambda \lVert w - u \rVert^2$, $u$ is the only minimizer. Since $f$ is real, $J(\bar u) = J(u)$, so $\bar u = u$ and $u$ is real.
2. $q(\min(u, 1)) \le q(u)$ by the hypothesis. Where $u \le 1$, $\min(u, 1) - f = u - f$. Where $u > 1$, $|\min(u, 1) - f| = 1 - f < u - f$, since $f \le 1$. So $\lVert \min(u, 1) - f \rVert \le \lVert u - f \rVert$ and $J(\min(u, 1)) \le J(u)$. By uniqueness $\min(u, 1) = u$, that is, $u \le 1$.
3. By part 2 the operator $T = \frac nt (\frac nt + A)^{-1}$ maps real functions $f \le 1$ to real functions $\le 1$, and so does $T^n = (1 + \frac tn A)^{-n}$. By @prop:ston-euler, $T^n f \to e^{-tA} f$ in $L^2$, a subsequence converges almost everywhere, and $e^{-tA} f \le 1$. If also $q(|u|) \le q(u)$, then $e^{-tA}$ is positivity preserving by @thm:qfrm-beurling-deny, and $0 \le f \le 1$ gives $0 \le e^{-tA} f \le 1$.

For $q_U$, conjugation preserves $C_c^\infty(U)$ and the form, so it preserves $Q_U$ and $q_U$. The condition on $|u|$ is part 1 of @lem:qfrm-lattice. For $\min(u, 1)$ with $u$ real in $Q_U$, let $F_\varepsilon$ be $C^1$ with $F_\varepsilon(s) = s$ for $s \le 1$, $0 \le F_\varepsilon' \le 1$ and $|F_\varepsilon(s) - \min(s, 1)| \le \varepsilon$. The proof of the chain rule in part 2 of @lem:qfrm-lattice applies to $F_\varepsilon$, so $F_\varepsilon(u^+) \in H^1(\mathbb{R}^n)$ with $|\nabla F_\varepsilon(u^+)| \le |\nabla u^+|$, and $0 \le F_\varepsilon(u^+) \le |u|$, so $F_\varepsilon(u^+) \in Q_U$ by part 3. Also $u^- = \frac12 (|u| - u) \in Q_U$. So $F_\varepsilon(u) = F_\varepsilon(u^+) - u^-$ lies in $Q_U$, with $\nabla F_\varepsilon(u) = F_\varepsilon'(u) \nabla u$ and $q_U(F_\varepsilon(u)) \le q_U(u)$. As $\varepsilon \to 0$, $F_\varepsilon(u) \to \min(u, 1)$ in $L^2$, since the difference is at most $\varepsilon$ and vanishes where $u \le 1$, a set whose complement has finite measure. @prop:qfrm-lower-semicontinuous gives $\min(u, 1) \in Q_U$ and $q_U(\min(u, 1)) \le q_U(u)$. The form $q_D$ is the case $U = (0, 1)$.
:::

::: solution exr:qfrm-lshape-compute
`go test -run TestTable -v` in `examples/N12/forms` prints the values. For the L-shape they are $9.916549$, $9.728373$, $9.669817$ and $9.650416$. The rates at $\ell = \frac1{32}$ and $\frac1{64}$ are $\log_2 (0.188176 / 0.058556) = 1.684$ and $\log_2 (0.058556 / 0.019401) = 1.594$, above $\frac43$ and decreasing. If $\lambda_\ell = \lambda + c \ell^p$, then $\lambda_{2\ell} - \lambda_\ell = c \ell^p (2^p - 1)$, so $c \ell^p = (\lambda_{2\ell} - \lambda_\ell)/(2^p - 1)$ and $\lambda = \lambda_\ell - (\lambda_{2\ell} - \lambda_\ell)/(2^p - 1)$. At $\ell = \frac1{64}$, $p = \frac43$ gives $9.637651$, with the error $-0.0021$, and the measured $p = 1.594$ gives $9.640803$, with the error $+0.0011$. They are about five and ten times better than $\lambda_{1/64}$ itself, whose error is $0.0107$. The exact $p$ is not reached at these widths, so the extrapolation is only partly successful.

For the square the values are $20.505545$, $19.929790$, $19.786792$ and $19.751101$, with the rates $2.010$ and $2.002$. With $p = 2$, $\lambda \approx 19.751101 - 0.035691/3 = 19.739204$, against $2\pi^2 = 19.739209$: the error falls from $0.0119$ to $5 \cdot 10^{-6}$. The smooth eigenfunction makes the expansion $\lambda + c \ell^2 + O(\ell^4)$ accurate, and the corner of the L-shape spoils it.
:::

::: solution exr:qfrm-lax-milgram
`IsCoercive.continuousLinearEquivOfBilin` is the map $u \mapsto f$ with $B u v = \langle f, v \rangle$, as a continuous linear equivalence of $V$ with itself; its existence is the bounded case of the representation theorem. The solution is its inverse applied to $f$. For uniqueness, apply the equivalence to $u$ and compare inner products with every $v$.

```lean
import Mathlib

open scoped RealInnerProductSpace

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [CompleteSpace V]

/-- Lax-Milgram: a coercive bounded bilinear form has a solution operator. -/
theorem laxMilgram_existsUnique (B : V →L[ℝ] V →L[ℝ] ℝ) (hB : IsCoercive B) (f : V) :
    ∃! u : V, ∀ v : V, B u v = ⟪f, v⟫ := by
  refine ⟨hB.continuousLinearEquivOfBilin.symm f, ?_, ?_⟩
  · intro v
    rw [← hB.continuousLinearEquivOfBilin_apply,
      ContinuousLinearEquiv.apply_symm_apply]
  · intro u hu
    apply hB.continuousLinearEquivOfBilin.injective
    rw [ContinuousLinearEquiv.apply_symm_apply]
    apply ext_inner_right ℝ
    intro v
    rw [hB.continuousLinearEquivOfBilin_apply, hu]
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
