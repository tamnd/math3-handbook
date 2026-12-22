---
title: Solutions
---

## Check yourself

::: answer chk:spub-opening
1. $\lVert A u_a \rVert^2 = \int 16\pi^4 \xi^4 a^{-2} e^{-2\pi \xi^2/a^2} \, d\xi$ and $\lVert u_a \rVert^2 = \int a^{-2} e^{-2\pi \xi^2/a^2} \, d\xi$. The ratio is $16\pi^4$ times the fourth moment of a centered normal law of variance $\sigma^2 = a^2/4\pi$, which is $3\sigma^4 = 3a^4/16\pi^2$. So the ratio is $3\pi^2 a^4$, and it is unbounded in $a$.
2. The range consists of the $u \in L^2(\mathbb{R})$ with $\hat u = 0$ almost everywhere outside $\{ 4\pi^2 \xi^2 \le 4\pi^2 \} = [-1, 1]$. The transform $e^{-\pi \xi^2}$ of $e^{-\pi x^2}$ is positive outside $[-1, 1]$, so $e^{-\pi x^2}$ is not in the range.
:::

::: answer chk:spub-integrals
1. Here $\mu_x = \sum_n |x_n|^2 \delta_n$, so $D_f = \{ x : \sum_n n^4 |x_n|^2 < \infty \}$ and $I(f) x = \sum_n n^2 x_n \delta_n$.
2. If $|f| \le M$, then $\int |f|^2 \, d\mu_x \le M^2 \lVert x \rVert^2$, so $D_f = \mathcal{H}$. For $n \ge M$, $f_n = f$, so $I(f) = I(f_n)$ is the bounded integral of @prop:spbd-pvm-integral.
:::

::: answer chk:spub-theorem
1. $\varphi(\sqrt 3) = (\sqrt 3 - i)^2 / 4 = (1 - \sqrt 3 i)/2 = e^{-i\pi/3}$. For $w = e^{i\theta}$, $\frac{1 + w}{1 - w} = \frac{e^{-i\theta/2} + e^{i\theta/2}}{e^{-i\theta/2} - e^{i\theta/2}} = \frac{2 \cos(\theta/2)}{-2i \sin(\theta/2)}$, so $\psi(e^{i\theta}) = -\cot(\theta/2)$, which is real.
2. $A$ is bounded with $\sigma(A) = \{ -1, 1 \}$, and $\varphi(1) = (1 - i)/(1 + i) = -i$, $\varphi(-1) = i$. So $F(\{ -i \})$ is the projection $\frac12 (I + A)$ onto $\ker(A - 1)$, $F(\{ i \}) = \frac12 (I - A)$, and $E(\{ 1 \}) = \frac12 (I + A)$, $E(\{ -1 \}) = \frac12 (I - A)$.
:::

::: answer chk:spub-multiplication
1. By @ex:spub-multiplication-pvm and @eq:spub-unitary-invariance, $E_P(\Omega)$ is the multiplier $\chi_\Omega(2\pi\xi)$, so $E_P([0, 2\pi])$ is the multiplier $\chi_{[0, 1]}(\xi)$. The operator $e^{isP}$ is the multiplier $e^{2\pi i s \xi}$, and since the transform of $u(\cdot + s)$ is $e^{2\pi i s \xi} \hat u(\xi)$, $(e^{isP} u)(x) = u(x + s)$.
2. The support of $E$ is $\{ 0 \}$, so $\mu_x$ is carried by $\{ 0 \}$ for every $x$. Then $\int \lambda^2 \, d\mu_x = 0$, so $D(A) = \mathcal{H}$ and $A x = 0$.
:::

::: answer chk:spub-commuting
1. By @lem:spub-image, $f(A) = \int t \, d(f_* E_A)(t)$, so by uniqueness in @thm:spub-spectral the projections of $f(A)$ are $E_A(f^{-1}(\Omega))$. They commute with all $E_A(\Omega')$, since $E_A(\Omega_1) E_A(\Omega_2) = E_A(\Omega_1 \cap \Omega_2)$.
2. $e^{isA} = \int e^{is\lambda} \, dE_A$ is a norm limit of combinations of projections $E_A(\Omega)$, since $e^{is\lambda}$ is a uniform limit of simple functions, and the same holds for $e^{itB}$. Products of the projections commute, so the limits commute.
:::

::: answer chk:spub-examples
1. For $u \in L^1 \cap L^2(0, \infty)$, Fubini gives $e^{-tA_D^{+}} u(x) = \int_0^\infty p_t(x, y) u(y) \, dy$ with
$$ p_t(x, y) = \frac2\pi \int_0^\infty e^{-tk^2} \sin kx \sin ky \, dk = \frac{1}{\sqrt{4\pi t}} \Big( e^{-(x - y)^2/4t} - e^{-(x + y)^2/4t} \Big) , $$
and the formula extends to all of $L^2(0, \infty)$ by continuity. It is the kernel of the line minus its mirror image, the method of images.
2. $e^{-t\bar H} u = \sum_n e^{-2\pi(2n + 1)t} \langle e_n, u \rangle e_n$, with norm $e^{-2\pi t}$, attained at $u = e_0$. Then $e^{2\pi t} e^{-t\bar H} u = \langle e_0, u \rangle e_0 + \sum_{n \ge 1} e^{-4\pi n t} \langle e_n, u \rangle e_n$, which tends to $\langle e_0, u \rangle e_0$ in norm.
:::

::: answer chk:spub-compact-resolvent
1. If $A$ is bounded and $R(z)$ is compact, then $I = (z - A) R(z)$ is compact. In an infinite-dimensional space the identity is not compact, since an orthonormal sequence has no convergent subsequence.
2. With $e_k = e^{2\pi i k x}$, $e^{t\Delta_{\mathrm{per}}} u = \sum_{k \in \mathbb{Z}} e^{-4\pi^2 k^2 t} \langle e_k, u \rangle e_k$. As $t \to \infty$ it tends in norm to $\langle e_0, u \rangle e_0$, the constant function $\int_0^1 u$.
:::

::: answer chk:spub-computing
1. $u_j = \frac12 (e^{2\pi i \cdot 3 x_j/L} + e^{-2\pi i \cdot 3 x_j/L})$ has its transform at $k = 3$ and $k = N - 3$, which stand for the frequencies $\pm 3/L$ since $3 < \frac N2$. The algorithm returns $e^{-36\pi^2 t/L^2} \cos(6\pi x_j/L)$, exact up to rounding.
2. On the grid, $e^{2\pi i j k/N}$ and $e^{2\pi i j (k - N)/N}$ agree, so the index $k \ge \frac N2$ is the frequency $(k - N)/L$, the one closest to $0$. For $u_j = \cos(2\pi x_j/L)$ the transform lives at $k = 1$ and $k = N - 1$. With $k/L$ for every $k$, the index $N - 1$ gets $f(4\pi^2 (N-1)^2/L^2)$, for the heat operator practically $0$, and the result is about $\frac12 e^{-4\pi^2 t/L^2} e^{2\pi i x_j/L}$: complex, and with half the right real part.
:::

::: solution exr:spub-abs-momentum-domain
By @eq:spub-unitary-invariance and @ex:spub-multiplication-pvm, $|P| = \mathcal{F}^{-1} M_{2\pi|\xi|} \mathcal{F}$ on $\{ u : \int |2\pi\xi|^2 |\hat u|^2 < \infty \} = D(P) = H^1(\mathbb{R})$, and $\lVert |P| u \rVert^2 = \int 4\pi^2 \xi^2 |\hat u|^2 = \lVert P u \rVert^2$. Then $|P|^2$ and $P^2$ are both the multiplier $4\pi^2 \xi^2$ on $H^2(\mathbb{R})$, which is $-\frac{d^2}{dx^2}$ by @prop:spub-laplacian. If $\hat u$ vanishes on $(0, \infty)$ and $u \ne 0$, then $|P| u = -P u \ne P u$.

$|P|$ is not local. Let $u \ne 0$ be smooth with support in $(0, 1)$, and suppose $|P| u = 0$ outside $[0, 1]$. Then $u$ and $|P| u$ have compact support, so $\hat u$ and $g = 2\pi|\xi| \hat u$ extend to entire functions. On $(0, \infty)$, $g = 2\pi \xi \hat u$, and two entire functions that agree on a half-line agree everywhere, so $g(\xi) = 2\pi \xi \hat u(\xi)$ for all $\xi$. In the same way $g(\xi) = -2\pi \xi \hat u(\xi)$ for all $\xi$. So $\xi \hat u = 0$, $\hat u = 0$ and $u = 0$, a contradiction. In fact $|P| u = \mathcal{H}(u')$ with the Hilbert transform $\mathcal{H}$, and for $x \notin [0, 1]$ integration by parts gives $|P| u(x) = -\frac1\pi \int u(y) (x - y)^{-2} \, dy$, which is negative when $u \ge 0$.
:::

::: solution exr:spub-zero-projection
By @prop:spub-laplacian, $f(-\Delta) = \mathcal{F}^{-1} M_{\chi_{\{0\}}(4\pi^2|\xi|^2)} \mathcal{F}$, and $\chi_{\{0\}}(4\pi^2|\xi|^2)$ is the indicator of $\{ \xi = 0 \}$, a null set, so $f(-\Delta) = 0$. For $-\Delta_{\mathrm{per}}$, by @thm:spub-compact-resolvent, $f(-\Delta_{\mathrm{per}}) u = \sum_k \chi_{\{0\}}(4\pi^2 k^2) \langle e_k, u \rangle e_k = \langle e_0, u \rangle e_0 = \int_0^1 u$. By part 2 of @prop:spub-spectrum-support, $f(A) = E(\{0\})$ is the projection onto $\ker A$. The kernel of $-\Delta$ is $\{0\}$, since $-\Delta$ has no eigenvalues, and the kernel of $\Delta_{\mathrm{per}}$ is the constants.
:::

::: solution exr:spub-hermite-measure
By part 2 of @prop:spub-spectrum-support, $E(\{\lambda_n\}) e_n = e_n$, so $\mu_{e_n} = \delta_{\lambda_n}$ with $\lambda_n = 2\pi(2n + 1)$. For $u = e_0 + 2 e_1$, $\mu_u = \delta_{2\pi} + 4 \delta_{6\pi}$. So $\lVert e^{-t\bar H} u \rVert^2 = \int e^{-2t\lambda} \, d\mu_u = e^{-4\pi t} + 4 e^{-12\pi t}$ and $\langle u, \bar H u \rangle = 2\pi + 24\pi = 26\pi$. By @lem:spub-image, the measure of $e_n$ for $\bar H^2 - 1$ is the image of $\delta_{\lambda_n}$ under $\lambda \mapsto \lambda^2 - 1$, the atom $\delta_{4\pi^2 (2n + 1)^2 - 1}$.
:::

::: solution exr:spub-resolvent
Let $g(\lambda) = (\lambda - z)^{-1}$ on $\sigma(A)$ and $g = 0$ elsewhere. The complement of $\sigma(A)$ is $E$-null by @prop:spub-spectrum-support, and $|g| \le d^{-1}$ with $d = \operatorname{dist}(z, \sigma(A)) > 0$, so $I(g)$ is bounded. By part 3 of @prop:spub-integral, $(A - z) I(g) = I((\lambda - z) g) = I$ and $I(g) (A - z) \subset I$, so $I(g) = (A - z)^{-1}$, and $\lVert (A - z)^{-1} \rVert \le d^{-1}$. Since $\sigma(A)$ is closed, some $\lambda_0 \in \sigma(A)$ has $|\lambda_0 - z| = d$. For $\varepsilon > 0$, a unit vector $x$ in the range of $E((\lambda_0 - \varepsilon, \lambda_0 + \varepsilon))$, which is not $0$, has $\lVert I(g) x \rVert^2 = \int |g|^2 \, d\mu_x \ge (d + \varepsilon)^{-2}$. So the norm is $d^{-1}$. For nonreal $z$, $d \ge |\operatorname{Im} z|$, since $\sigma(A) \subset \mathbb{R}$.
:::

::: solution exr:spub-integral-rules
For $x \in D_g$ and Borel $\Omega$, part 3 of @prop:spub-integral with the bounded $\chi_\Omega$ gives $E(\Omega) I(g) x = I(\chi_\Omega g) x$, so $\mu_{I(g) x}(\Omega) = \lVert I(\chi_\Omega g) x \rVert^2 = \int_\Omega |g|^2 \, d\mu_x$ by @eq:spub-unbounded-norm. Hence $I(g) x \in D_f$ exactly when $\int |f g|^2 \, d\mu_x < \infty$, and $D(I(f) I(g)) = D_g \cap D_{fg}$. For such $x$, $I(f_n) I(g) x = I(f_n g) x$ by part 3, since $f_n$ is bounded, and $I(f_n g) x \to I(f g) x$ by dominated convergence as in the proof of part 3. So $I(f) I(g) \subset I(f g)$.

For sums, let $x \in D_f \cap D_g$ and $\Omega_n = \{ |f| \le n, |g| \le n \}$. Then $I(f \chi_{\Omega_n}) x + I(g \chi_{\Omega_n}) x = I((f + g) \chi_{\Omega_n}) x$, and the three terms converge to $I(f) x$, $I(g) x$ and $I(f + g) x$ by dominated convergence, since $|f + g|^2 \le 2|f|^2 + 2|g|^2$ puts $x$ in $D_{f + g}$. For the inner products, $\langle y, I(f_n) x \rangle = \int f_n \, d\mu_{y, x}$ by @prop:spbd-pvm-integral. The total variation of $\mu_{y, x}$ satisfies $|\mu_{y, x}|(\Omega) \le \mu_y(\Omega)^{1/2} \mu_x(\Omega)^{1/2}$, so $\int |f| \, d|\mu_{y, x}| \le \lVert y \rVert (\int |f|^2 \, d\mu_x)^{1/2}$ by Cauchy-Schwarz, and dominated convergence on both sides gives $\langle y, I(f) x \rangle = \int f \, d\mu_{y, x}$.

For the examples take $E(\Omega) = M_{\chi_\Omega}$ on $L^2(\mathbb{R})$, so that $I(f) = M_f$. With $f(\lambda) = \lambda$ and $g(\lambda) = 1/\lambda$ for $\lambda \ne 0$, $f(0) = g(0) = 1$, $f g = 1$ and $I(f g) = I$, but $D(I(f) I(g)) = D_g = \{ u : \int |u|^2 / x^2 < \infty \} \ne L^2(\mathbb{R})$. With $g = -f$, $I(f + g) = 0$ on $L^2(\mathbb{R})$, while $I(f) + I(g)$ is $0$ on $D_f \ne L^2(\mathbb{R})$.
:::

::: solution exr:spub-spectrum-support
If $\lambda$ is not in the support, some $\varepsilon > 0$ has $E((\lambda - \varepsilon, \lambda + \varepsilon)) = 0$. Let $g(t) = (\lambda - t)^{-1}$ for $|t - \lambda| \ge \varepsilon$ and $g = 0$ otherwise, so $|g| \le \varepsilon^{-1}$. By part 3 of @prop:spub-integral, $(\lambda - A) I(g) = I(\chi_{\{ |t - \lambda| \ge \varepsilon \}}) = I$ and $I(g) (\lambda - A) \subset I$, so $\lambda \in \rho(A)$.

If $\lambda$ is in the support, let $x_n$ be a unit vector in the range of $E(\Omega_n)$, $\Omega_n = (\lambda - \frac1n, \lambda + \frac1n)$. Then $\mu_{x_n}$ is carried by $\Omega_n$, so $x_n \in D(A)$ and $\lVert (A - \lambda) x_n \rVert^2 = \int (t - \lambda)^2 \, d\mu_{x_n} \le n^{-2}$. If $\lambda \in \rho(A)$, then $1 = \lVert x_n \rVert \le \lVert R(\lambda) \rVert \, \lVert (\lambda - A) x_n \rVert \to 0$, which is false. So $\sigma(A) = \operatorname{supp} E$.
:::

::: solution exr:spub-bounded-support
Let $\operatorname{supp} E \subset [-r, r]$. Its complement is a countable union of open $E$-null intervals, so every $\mu_x$ is carried by $[-r, r]$, $\int \lambda^2 \, d\mu_x \le r^2 \lVert x \rVert^2$, $D(A) = \mathcal{H}$ and $\lVert A \rVert \le r$. Conversely, let $A$ be bounded. A self-adjoint operator is closed, so $D(A)$ is closed and dense, $D(A) = \mathcal{H}$, and $\sigma(A)$ is bounded by $\lVert A \rVert$. By @prop:spub-spectrum-support, the support of $E$ is $\sigma(A)$. For the norm, let $r_0 = \max \{ |\lambda| : \lambda \in \operatorname{supp} E \}$, attained at $\lambda_0$. A unit vector $x$ in the range of $E((\lambda_0 - \varepsilon, \lambda_0 + \varepsilon))$ has $\lVert A x \rVert \ge r_0 - \varepsilon$, so $\lVert A \rVert = r_0$.

If $A$ is unbounded, then $\sigma(A)$ is unbounded, so there are $\lambda_n \in \sigma(A)$ with $|\lambda_n| \to \infty$, and $\varphi(\lambda_n) \to 1$. The points $\varphi(\lambda_n)$ lie in $\sigma(V)$ by @thm:spub-spectral and @prop:spub-spectrum-support, and $\sigma(V)$ is closed, so $1 \in \sigma(V)$. It is not an eigenvalue, since $1 - V$ is injective by @prop:sadj-cayley.
:::

::: solution exr:spub-eigenvalue-sequence
Let $(A x)_n = \lambda_n x_n$ on $D(A) = \{ x : \sum_n \lambda_n^2 |x_n|^2 < \infty \}$. It is self-adjoint (@ex:spub-diagonal), $A \delta_n = \lambda_n \delta_n$, and each value occurs for finitely many $n$ because $|\lambda_n| \to \infty$. By @thm:spub-compact-resolvent, $A$ has compact resolvent. It is unbounded, since $\lVert A \delta_n \rVert = |\lambda_n| \to \infty$. Choose $n_1 < n_2 < \cdots$ with $|\lambda_{n_j}| \ge j$, and let $x_{n_j} = j^{-1/2} |\lambda_{n_j}|^{-1}$ and $x_n = 0$ otherwise. Then $\sum |x_n|^2 \le \sum j^{-3} < \infty$, while $\sum \lambda_n^2 |x_n|^2 = \sum j^{-1} = \infty$, so $x \notin D(A)$. For $\lambda_n = n$, $A^{1/2}$ multiplies by $\sqrt n$, and $x_n = n^{-6/5}$ has $\sum n \cdot n^{-12/5} < \infty$ and $\sum n^2 \cdot n^{-12/5} = \infty$.
:::

::: solution exr:spub-gaussian-rn
By @thm:ftr-gaussian, $\hat u(\xi) = e^{-\pi|\xi|^2}$, and by @prop:spub-laplacian, $\mu_u(\Omega) = \int \chi_\Omega(4\pi^2 |\xi|^2) e^{-2\pi|\xi|^2} \, d\xi$. In polar coordinates (@thm:cvar-polar) this is $|S^{n-1}| \int_0^\infty \chi_\Omega(4\pi^2 r^2) e^{-2\pi r^2} r^{n-1} \, dr$, and the substitution $r = \sqrt\lambda / 2\pi$, $dr = d\lambda / (4\pi \sqrt\lambda)$, gives the density. The mass is $\int e^{-2\pi|\xi|^2} \, d\xi = (\int e^{-2\pi t^2} \, dt)^n = 2^{-n/2}$. For $n = 1$, $|S^0| = 2$ and the density is $e^{-\lambda/2\pi}/(2\pi\sqrt\lambda)$. Finally $\int \lambda \, d\mu_u = \int 4\pi^2 |\xi|^2 e^{-2\pi|\xi|^2} \, d\xi = n \cdot 4\pi^2 \cdot \frac{1}{4\pi\sqrt 2} \cdot 2^{-(n-1)/2} = n \pi \, 2^{-n/2}$, and $\lVert \nabla u \rVert^2 = \sum_j \int 4\pi^2 x_j^2 e^{-2\pi|x|^2} \, dx$ is the same number.
:::

::: solution exr:spub-positive
If $\sigma(A) \subset [0, \infty)$, then every $\mu_x$ is carried by $[0, \infty)$ and $\langle x, A x \rangle = \int \lambda \, d\mu_x \ge 0$ for $x \in D(A)$. If $\sigma(A)$ meets $(-\infty, 0)$, then $E((-\infty, 0)) \ne 0$, and since $(-\infty, 0)$ is the union of the intervals $[-n, -\frac1n]$, some $E([-b, -a]) \ne 0$ with $0 < a < b$. A unit vector $x$ in its range lies in $D(A)$ and has $\langle x, A x \rangle \le -a < 0$.

Let $A \ge 0$ and $B = \int \sqrt\lambda \, dE$, with $\sqrt\lambda = 0$ for $\lambda < 0$. It is self-adjoint and positive. By part 4 of @prop:spub-integral, $B^2 \subset A$ with $D(B^2) = D_{\sqrt\lambda} \cap D_\lambda = D_\lambda$, since $\sqrt\lambda \le 1 + \lambda$ on $[0, \infty)$; so $B^2 = A$. If $C \ge 0$ is self-adjoint with $C^2 = A$, let $q(t) = t^2$. As for $B$, $C^2 = \int t^2 \, dE_C = \int s \, d(q_* E_C)$ by @lem:spub-image, so $q_* E_C = E$ by uniqueness in @thm:spub-spectral. Since $E_C$ lives on $[0, \infty)$, where $q$ has the Borel inverse $\sqrt{\cdot}$, $E_C = (\sqrt{\cdot})_* E$ and $C = \int \sqrt s \, dE = B$.

For $-\frac{d^2}{dx^2}$, $B = \mathcal{F}^{-1} M_{2\pi|\xi|} \mathcal{F} = |P|$, by @exr:spub-abs-momentum-domain. For $A = T^* T$ and $x \in D(A)$, $\lVert B x \rVert^2 = \langle x, A x \rangle = \langle T x, T x \rangle$. The set $D(A)$ is a core for $B$, since $E([0, n]) x \to x$ and $B E([0, n]) x = E([0, n]) B x \to B x$ for $x \in D(B)$, and it is a core for $T$ by assumption. The graph norms of $B$ and $T$ agree on $D(A)$, so the closures agree: $D(B) = D(T)$ and $\lVert B x \rVert = \lVert T x \rVert$.
:::

::: solution exr:spub-joint-two
Bounded Borel functions of $A_1$ and of $A_2$ commute, since each is a norm limit of combinations of spectral projections, so $B_1 B_2 = B_2 B_1$. The $B_k$ are self-adjoint with norm at most $1$, and $N^* N = B_1^2 + B_2^2 = N N^*$. By @thm:spbd-normal, $N = \int z \, dG(z)$ for a projection-valued measure $G$ on $\mathbb{C} = \mathbb{R}^2$. Then $B_1 = \int \operatorname{Re} z \, dG$ and $B_2 = \int \operatorname{Im} z \, dG$, so by @lem:spub-image and uniqueness in @thm:spbd-spectral, the marginals $(\operatorname{Re})_* G$ and $(\operatorname{Im})_* G$ are $E_{B_1}$ and $E_{B_2}$. By the proof of @thm:spub-multiplication-form, $E_{B_k} = h_* E_{A_k}$, which lives on $(-1, 1)$. So $G$ of the complement of $(-1, 1)^2$ is at most $E_{B_1}(\mathbb{R} \setminus (-1, 1)) + E_{B_2}(\mathbb{R} \setminus (-1, 1)) = 0$. Let $H(z) = (\tilde h(\operatorname{Re} z), \tilde h(\operatorname{Im} z))$ and $E = H_* G$. Then the $k$-th marginal of $E$ is $\tilde h_* E_{B_k} = (\tilde h \circ h)_* E_{A_k} = E_{A_k}$, so $E$ is the joint projection-valued measure. Its uniqueness follows as in the proof of @thm:spub-joint, since $E(\Omega_1 \times \Omega_2) = E_{A_1}(\Omega_1) E_{A_2}(\Omega_2)$ determines $E$ on the rectangles.
:::

::: solution exr:spub-heat-limit
$e^{-tA} = \int e^{-t\lambda} \, dE$, and $\lVert e^{-tA} x - E(\{0\}) x \rVert^2 = \int_{(0, \infty)} e^{-2t\lambda} \, d\mu_x \to 0$ by dominated convergence. By part 2 of @prop:spub-spectrum-support, $E(\{0\})$ is the projection onto $\ker A$. In norm, $\lVert e^{-tA} - E(\{0\}) \rVert = \sup \{ e^{-t\lambda} : \lambda \in \sigma(A) \setminus \{0\} \} = e^{-t\delta}$ with $\delta = \inf (\sigma(A) \setminus \{0\})$, by the argument of @exr:spub-resolvent. It tends to $0$ if and only if $\delta > 0$, that is, if $0$ is not a limit point of $\sigma(A)$. For $-\Delta$ the kernel is $\{0\}$, so $e^{t\Delta} u \to 0$, and $\lVert e^{t\Delta} \rVert = \sup_{\lambda \ge 0} e^{-t\lambda} = 1$. For the Gaussian, $\lVert e^{t\Delta} u \rVert^2 = \int e^{-2\pi(1 + 4\pi t)|\xi|^2} \, d\xi = (2 (1 + 4\pi t))^{-n/2}$, so $\lVert e^{t\Delta} u \rVert$ decays like $t^{-n/4}$.
:::

::: solution exr:spub-neumann
$\lVert J_+ u \rVert^2 = 2 \cdot \frac12 \int_0^\infty |u|^2$, and every even function is $J_+$ of its restriction, so $J_+$ is unitary onto the even functions. The multiplier $4\pi^2 \xi^2$ is even, so $-\frac{d^2}{dx^2}$ maps even functions in $H^2(\mathbb{R})$ to even functions, and its part there is self-adjoint, as for $A_D^{+}$. For even $v \in H^2(\mathbb{R})$, $v'$ is continuous and odd, so $v'(0) = 0$. Conversely, the even extension of $u \in H^2(0, \infty)$ with $u'(0) = 0$ has a continuous derivative across $0$ and lies in $H^2(\mathbb{R})$. So $A_N$ is $-u''$ with $u'(0) = 0$.

For even $v = J_+ u$, $\hat v(\xi) = 2^{1/2} \int_0^\infty u(x) \cos(2\pi x \xi) \, dx$, and Plancherel's theorem gives $\lVert u \rVert^2 = \lVert \hat v \rVert^2 = 4 \int_0^\infty |\int_0^\infty u \cos(2\pi x \xi) \, dx|^2 \, d\xi = \lVert C u \rVert^2$ with $k = 2\pi\xi$. The transform of an even function is even, and every even function in $L^2$ is such a transform, so $C$ is onto. Then @eq:spub-unitary-invariance gives $A_N = C^{-1} M_{k^2} C$. The heat kernel is
$$ \frac2\pi \int_0^\infty e^{-tk^2} \cos kx \cos ky \, dk = \frac{1}{\sqrt{4\pi t}} \Big( e^{-(x - y)^2/4t} + e^{-(x + y)^2/4t} \Big) , $$
the kernel of the line plus its mirror image. Its integral over $y \in (0, \infty)$ is $1$: heat is kept with the Neumann condition, while with the Dirichlet condition it leaves through $0$.
:::

::: solution exr:spub-compact-resolvent-proof
Let $g(\lambda) = (i - \lambda) \chi_{(-r, r)}(\lambda)$, a bounded function. By part 3 of @prop:spub-integral, $R(i) g(A) = I(\chi_{(-r, r)}) = E((-r, r))$. If $R(i)$ is compact, so is this projection, and a compact projection has finite rank, since it is the identity on its range. Conversely, $R(i) E((-r, r))$ has finite rank if $E((-r, r))$ has, and
$$ \lVert R(i) - R(i) E((-r, r)) \rVert = \sup_{|\lambda| \ge r} |i - \lambda|^{-1} \le (1 + r^2)^{-1/2} \to 0 $$
by the argument of @exr:spub-resolvent, so $R(i)$ is a norm limit of operators of finite rank and is compact.

Now the theorem. If $A$ has compact resolvent, the ranges of $E(\Omega_r)$, $\Omega_r = (-r, -r + 1] \cup [r - 1, r)$ for $r = 1, 2, \dots$, are finite-dimensional, orthogonal, invariant under $A$ and contained in $D(A)$, and their sum is dense since $E((-r, r)) x \to x$. On each, $A$ is a self-adjoint matrix with an orthonormal basis of eigenvectors. Together these form a complete orthonormal sequence, and only finitely many eigenvalues, with multiplicity, lie in $(-r, r)$, so $|\lambda_n| \to \infty$. Conversely, under 2, $E((-r, r))$ is the projection onto the span of the $e_n$ with $|\lambda_n| < r$, which is finite-dimensional.
:::

::: solution exr:spub-nelson
For $u \in D$ and small $s$, $(e^{isA} u - u)/s - i \partial_x u$ tends to $0$ uniformly with supports in a fixed compact set, hence in $L^2(X)$. So $u \in D(A)$ with $A u = -i \partial_x u$ by the definition of the generator through the transform on each line, and the same holds for $B$. Derivatives of functions in $D$ are in $D$, and $\partial_x \partial_y u = \partial_y \partial_x u$, so $D$ is invariant and $A B u = B A u$ on $D$.

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Let $p = (-1, -\frac12)$ on sheet 1 and $q = (1, \frac12)$. Since $(e^{isA} v)(p) = v(p + s e_x)$, $(e^{2iA} e^{iB} u)(p)$ is the value of $u$ at the end of the path from $p$ right by $2$ and then up by $1$. That path crosses the real axis at $x = 1 > 0$, away from the slit, and ends at $q$ on sheet 1. For $(e^{iB} e^{2iA} u)(p)$ the path goes up by $1$ first, crosses the slit at $x = -1$, and ends at $q$ on sheet 2. The same holds for all points near $p$. If $u$ is supported near $q$ on sheet 1 and $u(q) \ne 0$, the first vector is $u(\cdot + (2, 1))$ near $p$ and the second is $0$ there, so they differ. If $A$ and $B$ commuted strongly, $e^{2iA}$ and $e^{iB}$ would commute by @chk:spub-commuting. So they do not. Nelson also shows that $A$ and $B$ are essentially self-adjoint on $D$, so that commutation on a common invariant core is not enough [@nelson1959].
:::

::: solution exr:spub-stieltjes
1. The resolvent identity gives $\frac{d}{dz} (A - z)^{-1} = (A - z)^{-2}$ in norm, so $F_x$ is holomorphic. With $y = (A - z)^{-1} x$, $F_x(z) = \langle (A - z) y, y \rangle = \langle A y, y \rangle - \bar z \lVert y \rVert^2$, and $\langle A y, y \rangle$ is real, so $\operatorname{Im} F_x(z) = \operatorname{Im} z \lVert y \rVert^2$. Since $\lVert (A - z) y \rVert^2 = \lVert (A - \operatorname{Re} z) y \rVert^2 + (\operatorname{Im} z)^2 \lVert y \rVert^2$, $\lVert y \rVert \le \lVert x \rVert / \operatorname{Im} z$, which gives the bound. For $x \in D(A)$, $-iy (A - iy)^{-1} x = x - (A - iy)^{-1} A x \to x$, and the operators $-iy (A - iy)^{-1}$ have norm at most $1$, so the limit holds for all $x$ and $-iy F_x(iy) \to \lVert x \rVert^2$.
2. The Herglotz representation is $F_x(z) = a + b z + \int \big( (t - z)^{-1} - t (1 + t^2)^{-1} \big) \, d\nu(t)$ with $a$ real, $b \ge 0$ and $\int (1 + t^2)^{-1} \, d\nu < \infty$. The bound $|F_x(iy)| \le \lVert x \rVert^2 / y$ forces $b = 0$, and with part 1 it shows that $\nu$ is finite and $F_x = \int (t - z)^{-1} \, d\mu_x$ with $\mu_x = \nu$ of mass $\lVert x \rVert^2$. Now $\frac1\pi \operatorname{Im} F_x(\lambda + i\varepsilon) = \int \frac1\pi \frac{\varepsilon}{(t - \lambda)^2 + \varepsilon^2} \, d\mu_x(t)$. Integrating over $[a, b]$ and using Fubini gives $\int P_\varepsilon \, d\mu_x$ with $P_\varepsilon(t) = \frac1\pi \big( \arctan \frac{b - t}{\varepsilon} - \arctan \frac{a - t}{\varepsilon} \big)$. These lie in $[0, 1]$ and tend to $1$ on $(a, b)$, to $\frac12$ at $a$ and $b$, and to $0$ elsewhere, so dominated convergence gives the formula.
3. Polarization turns $\langle y, (A - z)^{-1} x \rangle$ into $\int (t - z)^{-1} \, d\mu_{y, x}$ with complex measures $\mu_{y, x}$, which by part 2 are determined by the function and so depend sesquilinearly on $(y, x)$, with $|\mu_{y, x}(\Omega)| \le \lVert y \rVert \lVert x \rVert$. This defines bounded self-adjoint $E(\Omega)$ with $0 \le E(\Omega) \le I$ and $E(\mathbb{R}) = I$. The resolvent identity $(A - z)^{-1} (A - w)^{-1} = \big( (A - z)^{-1} - (A - w)^{-1} \big)/(z - w)$ and partial fractions give $d\mu_{y, (A - w)^{-1} x} = (t - w)^{-1} \, d\mu_{y, x}$. Hence $\langle y, E(\Omega) (A - w)^{-1} x \rangle = \int_\Omega (t - w)^{-1} \, d\mu_{y, x}$, and since the functions $(t - w)^{-1}$ span a dense set in $C_0(\mathbb{R})$ by @thm:sw-stone-weierstrass, $d\mu_{y, E(\Omega') x} = \chi_{\Omega'} \, d\mu_{y, x}$, which is $E(\Omega) E(\Omega') = E(\Omega \cap \Omega')$. So $E$ is a projection-valued measure, $(A - z)^{-1} = \int (t - z)^{-1} \, dE$, and $A$ and $\int \lambda \, dE$ have the same resolvent, so they are equal.

Stone's formula follows from the same Poisson kernel. Since $(\lambda - i\varepsilon - t)^{-1} - (\lambda + i\varepsilon - t)^{-1} = 2i\varepsilon / ((\lambda - t)^2 + \varepsilon^2)$, the operator $\frac{1}{2\pi i} \int_a^b (R(\lambda - i\varepsilon) - R(\lambda + i\varepsilon)) \, d\lambda$ is $\int P_\varepsilon \, dE$, and $\lVert \int P_\varepsilon \, dE \, x - \int P \, dE \, x \rVert^2 = \int |P_\varepsilon - P|^2 \, d\mu_x \to 0$ with $P = \chi_{(a, b)} + \frac12 \chi_{\{a, b\}}$. And $\int P \, dE = \frac12 (E([a, b]) + E((a, b)))$.
:::

::: solution exr:spub-compute-density
The test `TestSpectralMeasureOfGaussian` in `examples/N12/functionalcalculus` does this computation. Since $\pm k$ give the same atom and $\lambda_{k + 1/2} - \lambda_{k - 1/2} = 8\pi^2 k/L^2$, the estimate is $2 w_k L^2 / (8\pi^2 k) = |\hat u_k|^2 L / (4\pi^2 k)$, and the formula at $\lambda_k$ is $e^{-2\pi \xi_k^2} / (2\pi \cdot 2\pi k/L)$, the same expression with $e^{-2\pi \xi_k^2}$ for $|\hat u_k|^2$. So the estimate is as good as $|\hat u_k|$: for $k \le 40$ the relative error is about $3 \times 10^{-15}$. For larger $k$ the weights are tiny, about $e^{-2\pi \xi_k^2}$ with $\xi_k = k/40$, and the rounding error of the transform, about $10^{-16}$ in absolute terms, makes the relative error grow: the Go test logs $3.1 \times 10^{-7}$ at $k = 100$. The distribution function at $\lambda_{K + 1/2}$ is the midpoint rule for $\int_{-r}^{r} e^{-2\pi \xi^2} \, d\xi$ with $r = (K + \frac12)/L$, and its error is of order $L^{-2}$, here about $10^{-4}$. Near $\lambda$ the atoms are $4\pi\sqrt\lambda / L$ apart, more than $0.1$ once $\lambda > 1/\pi^2 \approx 0.1$, so most bins of width $0.1$ hold no atom or one, and the histogram jumps between $0$ and several times the density.
:::

::: solution exr:spub-lean-cayley
For real $t$, the numerator and the denominator both have `normSq` equal to $t^2 + 1 > 0$, so the quotient has `normSq` $1$, and the norm is its square root.

```lean
import Mathlib

example (t : ℝ) : ‖((t : ℂ) - Complex.I) / ((t : ℂ) + Complex.I)‖ = 1 := by
  have h1 : Complex.normSq ((t : ℂ) - Complex.I) = t ^ 2 + 1 := by
    rw [Complex.normSq_apply]; simp; ring
  have h2 : Complex.normSq ((t : ℂ) + Complex.I) = t ^ 2 + 1 := by
    rw [Complex.normSq_apply]; simp; ring
  have hpos : (0 : ℝ) < t ^ 2 + 1 := by positivity
  have hsq : Complex.normSq (((t : ℂ) - Complex.I) / ((t : ℂ) + Complex.I)) = 1 := by
    rw [Complex.normSq_div, h1, h2]; field_simp
  rw [← Real.sqrt_one, ← hsq, Complex.norm_def]
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
