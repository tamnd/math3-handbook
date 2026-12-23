---
title: Solutions
---

## Check yourself

::: answer chk:krel-opening
1. In polar coordinates $\lVert \psi \rVert^2 = 4\pi \int_0^\infty r^2 e^{-r} \, dr = 8\pi$. The function $\frac1r \psi$ is in $L^2$, since $4\pi \int_0^\infty r^{-2} e^{-r} r^2 \, dr = 4\pi$. So $\Delta \psi = (\frac14 - \frac1r) \psi \in L^2$, and $(1 + 4\pi^2 |\xi|^2) \hat\psi \in L^2$ by Plancherel's theorem, which is $\psi \in H^2(\mathbb{R}^3)$. Yes, $\psi / |x| \in L^2$, with the norm $2\sqrt\pi$.
2. $\frac{2}{\sqrt\pi \, s} = \frac{3}{2s^2}$ gives $s = \frac{3\sqrt\pi}{4} \approx 1.33$. The ratio is $\frac{2}{\sqrt\pi \, s} \cdot \frac{2s^2}{3} = \frac{4s}{3\sqrt\pi}$, which tends to $0$ as $s \to 0$.
:::

::: answer chk:krel-relative
1. $B (A - i\mu)^{-1} = \lambda f(A)$ with $f(t) = t/(t - i\mu)$, so $c(\mu) = \lambda \sup_{t \in \sigma(A)} |t| / \sqrt{t^2 + \mu^2}$ by @prop:ston-calculus-rules. Since $A$ is not bounded, $\sigma(A)$ is not bounded, and the supremum is $1$. So $c(\mu) = \lambda$ for every $\mu$, and the relative bound is $\lambda$ by part 3 of @prop:krel-relative-resolvent.
2. $B (A - i\mu)^{-1}$ is the multiplication by $|t|^{1/2} / (t - i\mu)$, with the norm $\sup_t (|t| / (t^2 + \mu^2))^{1/2}$. The function $s / (s^2 + \mu^2)$ of $s = |t|$ has its maximum $1/(2|\mu|)$ at $s = |\mu|$. So $c(\mu) = (2|\mu|)^{-1/2}$, which tends to $0$.
:::

::: answer chk:krel-kato-rellich
1. $\lVert V_1 \rVert_2^2 = 4\pi \int_0^R r^{-2} r^2 \, dr = 4\pi R$, so $\lVert V_1 \rVert_2 = 2\sqrt{\pi R}$, and $\lVert V_2 \rVert_\infty = 1/R$.
2. $\lVert B x \rVert \le 0 \cdot \lVert A x \rVert + \lVert B \rVert \lVert x \rVert$, so $a = 0$ and $b = \lVert B \rVert$. Part 3 gives $A + B \ge m - \lVert B \rVert$, which is the elementary bound.
:::

::: answer chk:krel-klmn
1. For $u \in H^1(\mathbb{R})$ and $\varepsilon = 1/|\alpha|$, $q_\alpha(u) \ge \lVert u' \rVert^2 - |\alpha| \big( \varepsilon \lVert u' \rVert^2 + \frac{1}{4\varepsilon} \lVert u \rVert^2 \big) = -\frac{\alpha^2}{4} \lVert u \rVert^2$. Any $\varepsilon < 1/|\alpha|$ gives the form bound with $a = |\alpha| \varepsilon < 1$, so the KLMN theorem applies, and $\langle u, H_\alpha u \rangle = q_\alpha(u) \ge -\frac{\alpha^2}{4} \lVert u \rVert^2$ for $u \in D(H_\alpha)$. By @ex:krel-delta-bound-state the bound is attained.
2. In $\mathbb{R}^5$ the constant of @eq:krel-hardy is $\frac{4}{9}$, so $|\beta(u)| \le \frac{4|c|}{9} \lVert \nabla u \rVert^2$. The KLMN theorem applies for $|c| < \frac94$.
:::

::: answer chk:krel-riesz
1. $R(z) = \operatorname{diag}((z - 1)^{-1}, (z - 2)^{-1}, (z - 5)^{-1})$. The points $1$ and $2$ lie inside $\Gamma$ and $5$ lies outside, so $P_\Gamma = \operatorname{diag}(1, 1, 0)$.
2. $A_n$ is self-adjoint on $D(A)$ by @thm:krel-kato-rellich. For $y \in \mathcal{H}$ let $x = (A - i)^{-1} y$. Then $(A_n - i) x = y + \frac1n K x$, so $(A_n - i)^{-1} y - (A - i)^{-1} y = -\frac1n (A_n - i)^{-1} K (A - i)^{-1} y$. Both resolvents have norm at most $1$, which gives the bound.
:::

::: answer chk:krel-analytic
1. Here $\lambda_0 = 0$, $\psi_0 = e_1$, $\lambda_1 = 1$, $\psi_1 = e_2$ and $B e_1 = e_2$. So $E_1 = \langle e_1, B e_1 \rangle = 0$ and $E_2 = -|\langle e_2, B e_1 \rangle|^2 / 1 = -1$. The exact eigenvalue is $\frac12 (1 - \sqrt{1 + 4\beta^2}) = \frac12 (1 - 1 - 2\beta^2 + 2\beta^4 - \cdots) = -\beta^2 + \beta^4 - \cdots$, with the same first terms.
2. The radius is $\gamma$, so the series converges for real $|\beta| < \gamma$ and diverges for $|\beta| > \gamma$. At $\beta = \pm\gamma$ it still converges, since the binomial series of $(1 + x)^{1/2}$ converges for $|x| = 1$.
:::

::: answer chk:krel-anharmonic
1. $\langle g_0, H_{osc} g_0 \rangle = \lVert g_0' \rVert^2 + \lVert x g_0 \rVert^2 = \frac12 + \frac12 = 1$, so the energy is $1 + \beta \langle g_0, x^4 g_0 \rangle = 1 + \frac34 \beta$. It is the partial sum of order $1$, and it is an upper bound for $E(\beta)$, in agreement with $E_2 < 0$.
2. The terms are $0.075$, $0.0131$, $0.00520$, $0.00302$ and $0.00224$, so the smallest for $k \le 5$ is the last, at $k = 5$. The ratio of two terms is about $\frac32 k \beta$, which is larger than $1$ for $k > 2/(3\beta) \approx 6.7$. With @alg:krel-bender-wu the terms are $0.00200$ at $k = 6$ and $0.00208$ at $k = 7$, and they grow from there.
:::

::: answer chk:krel-convergence
1. $R_n(i) = (i - n)^{-1} I$ has the norm $(1 + n^2)^{-1/2} \to 0$. A resolvent $(i - A)^{-1}$ is injective, as the inverse of $i - A$, so it is not $0$ on $\mathcal{H} \ne \{ 0 \}$.
2. For $L \ge 1$ the support of $\varphi$ is a compact subset of $(-L, L)$, so $\varphi \in D(H_L)$ and $H_L \varphi = -\varphi'' = A \varphi$. For smaller $L$ this holds only if the support of $\varphi$ already lies in $(-L, L)$.
:::

::: solution exr:krel-bounded
$D(A) \subset \mathcal{H} = D(B)$ and $\lVert B x \rVert \le 0 \cdot \lVert A x \rVert + \lVert B \rVert \lVert x \rVert$, so every $a > 0$, and $a = 0$ itself, works, and the relative bound is $0$. If $A$ is bounded with $D(A) = \mathcal{H}$, then @eq:krel-relative gives $\lVert B x \rVert \le (a \lVert A \rVert + b) \lVert x \rVert$ on $\mathcal{H}$, so $B$ is bounded.
:::

::: solution exr:krel-derivative
For $u \in H^2(\mathbb{R})$, $\widehat{u'} = 2\pi i \xi \hat u$ and $\widehat{u''} = -4\pi^2 \xi^2 \hat u$. For $t \ge 0$, $t \le \varepsilon t^2 + \frac{1}{4\varepsilon}$, since the difference is $(\sqrt\varepsilon \, t - \frac{1}{2\sqrt\varepsilon})^2$. With $t = 2\pi |\xi|$ this gives $|2\pi \xi \hat u| \le \varepsilon \, 4\pi^2 \xi^2 |\hat u| + \frac{1}{4\varepsilon} |\hat u|$ pointwise. Take $L^2$ norms, use the triangle inequality and Plancherel's theorem: $\lVert u' \rVert \le \varepsilon \lVert u'' \rVert + \frac{1}{4\varepsilon} \lVert u \rVert$. Since $\varepsilon$ is arbitrary, the relative bound is $0$.

For $u_\lambda(x) = u(\lambda x)$, $\lVert u_\lambda^{(j)} \rVert = \lambda^{j - 1/2} \lVert u^{(j)} \rVert$. If $\lVert u' \rVert \le a \lVert u'' \rVert$ held for all $u \in H^2$, then $\lambda^{1/2} \lVert u' \rVert \le a \lambda^{3/2} \lVert u'' \rVert$, that is $\lVert u' \rVert \le a \lambda \lVert u'' \rVert$ for all $\lambda > 0$. As $\lambda \to 0$ this gives $u' = 0$ for every $u \in H^2$, which is false.
:::

::: solution exr:krel-riesz-matrix
$$ R(z) = (z - A)^{-1} = \begin{pmatrix} \frac{1}{z - 1} & \frac{1}{(z - 1)(z - 2)} \\ 0 & \frac{1}{z - 2} \end{pmatrix} . $$
Inside $|z - 1| = \frac12$ the only pole is $z = 1$. The residues there are $1$, $\frac{1}{1 - 2} = -1$ and $0$, so
$$ P_\Gamma = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix} . $$
A direct product gives $P_\Gamma^2 = P_\Gamma$. $P_\Gamma^* = \begin{pmatrix} 1 & 0 \\ -1 & 0 \end{pmatrix} \ne P_\Gamma$, so the projection is not orthogonal. Its range is spanned by $e_1$, and $A e_1 = e_1$. Its kernel is spanned by $(1, 1)$, and $A (1, 1) = (2, 2)$. These are the eigenspaces of $1$ and $2$, and they are not orthogonal.
:::

::: solution exr:krel-linear-series
Here $\lambda_k = 2k + 1$ and $\psi_k = g_k$. Since $\langle g_{n-1}, x g_n \rangle = \sqrt{n/2}$ and $x$ is tridiagonal, $x g_0 = \frac{1}{\sqrt2} g_1$. So $E_1 = \langle g_0, x g_0 \rangle = 0$, and only $k = 1$ contributes to @eq:krel-second-order:
$$ E_2 = - \frac{|\langle g_1, x g_0 \rangle|^2}{\lambda_1 - \lambda_0} = - \frac{1/2}{2} = - \frac14 . $$
:::

::: solution exr:krel-relative-resolvent
Let $|\mu'| \ge |\mu| > 0$. The operator $(A - i\mu)(A - i\mu')^{-1}$ is $f(A)$ with $f(t) = (t - i\mu)/(t - i\mu')$, and $|f(t)|^2 = (t^2 + \mu^2)/(t^2 + \mu'^2) \le 1$. So its norm is at most $1$ by @prop:ston-calculus-rules. Since
$$ B (A - i\mu')^{-1} = B (A - i\mu)^{-1} \cdot (A - i\mu)(A - i\mu')^{-1} , $$
$c(\mu') \le c(\mu)$. For $\mu' = -\mu$, $|f| = 1$, so $c(\mu) = c(-\mu)$, and $c$ is a nonincreasing function of $|\mu|$.

Let $c_\infty = \lim_{|\mu| \to \infty} c(\mu)$, which exists since $c$ does not increase, and let $a_0$ be the relative bound. If $B$ is not $A$-bounded, then $c(\mu) = \infty$ for all $\mu$ by part 2, and both sides are $\infty$. Otherwise, part 1 gives $c(\mu) \le a + b/|\mu|$ for every admissible pair $(a, b)$, so $c_\infty \le a$, and $c_\infty \le a_0$. Part 2 shows that each $c(\mu)$ is an admissible $a$, so $a_0 \le c(\mu)$ for all $\mu$, and $a_0 \le c_\infty$.
:::

::: solution exr:krel-sobolev-infinity
In polar coordinates (@thm:cvar-polar), with $r = \gamma s / 2\pi$,
$$ \int_{\mathbb{R}^3} \frac{d\xi}{(4\pi^2 |\xi|^2 + \gamma^2)^2} = 4\pi \int_0^\infty \frac{r^2 \, dr}{(4\pi^2 r^2 + \gamma^2)^2} = \frac{4\pi}{8\pi^3 \gamma} \int_0^\infty \frac{s^2 \, ds}{(1 + s^2)^2} = \frac{1}{2\pi^2 \gamma} \cdot \frac{\pi}{4} = \frac{1}{8\pi\gamma} . $$
The last integral is $\frac{\pi}{4}$, by $s = \tan\theta$. For $u \in H^2(\mathbb{R}^3)$, the Cauchy-Schwarz inequality and Plancherel's theorem give
$$ \lVert \hat u \rVert_1 = \int \frac{(4\pi^2 |\xi|^2 + \gamma^2) |\hat u|}{4\pi^2 |\xi|^2 + \gamma^2} \, d\xi \le \frac{\lVert \Delta u \rVert + \gamma^2 \lVert u \rVert}{\sqrt{8\pi\gamma}} . $$
So $\hat u \in L^1$, and by @thm:ftr-inversion $u$ is equal almost everywhere to the bounded continuous function $\int \hat u(\xi) e^{2\pi i x \xi} \, d\xi$, with $\lVert u \rVert_\infty \le \lVert \hat u \rVert_1$. Choose $\gamma = 1/(8\pi a^2)$, so that $(8\pi\gamma)^{-1/2} = a$. Then $\gamma^{3/2} (8\pi)^{-1/2} = (8\pi)^{-2} a^{-3} = \frac{1}{64\pi^2 a^3}$, which is @eq:krel-sobolev-infinity.
:::

::: solution exr:krel-delta
*The form.* By the bound before @prop:krel-delta, $\beta(u) = \alpha |u(0)|^2$ satisfies @eq:krel-form-bound with $a = |\alpha| \varepsilon$ and $b = |\alpha| / 4\varepsilon$, for every $\varepsilon > 0$. Take $\varepsilon < 1/|\alpha|$. The form $\lVert u' \rVert^2$ on $H^1(\mathbb{R})$ is the closed form of $-\frac{d^2}{dx^2}$, as shown after @thm:krel-klmn for $n = 1$. So $q_\alpha$ is closed and bounded below by @thm:krel-klmn.

*The operator.* Let $u \in D(H_\alpha)$ and $f = H_\alpha u$, so that $\int \bar v' u' + \alpha \bar v(0) u(0) = \int \bar v f$ for all $v \in H^1(\mathbb{R})$. For $v \in C_c^\infty(0, \infty)$ this says $u'' = -f$ weakly on $(0, \infty)$, so $u|_{(0, \infty)} \in H^2(0, \infty)$, and the same holds on $(-\infty, 0)$. For general $v \in H^1(\mathbb{R})$, integrate by parts on each half line. The functions $v$ and $u'$ tend to $0$ at $\pm\infty$, since they lie in $H^1$ of the half lines, so
$$ \int_{\mathbb{R}} \bar v' u' = -\bar v(0) \big( u'(0+) - u'(0-) \big) - \int_{\mathbb{R} \setminus \{0\}} \bar v u'' . $$
With $u'' = -f$ off $0$, the identity becomes $\bar v(0) \big( \alpha u(0) - u'(0+) + u'(0-) \big) = 0$ for all $v$, which is the jump condition. Conversely, if $u$ has these properties, the same computation gives $q_\alpha(v, u) = \langle v, -u'' \rangle$ for all $v \in H^1$, so $u \in D(H_\alpha)$ and $H_\alpha u = -u''$ off $0$, by @thm:qfrm-representation.

*Negative eigenvalues.* Let $H_\alpha u = -\kappa^2 u$ with $\kappa > 0$ and $u \ne 0$. Off $0$, $u'' = \kappa^2 u$, and the solutions in $L^2$ are $c_+ e^{-\kappa x}$ for $x > 0$ and $c_- e^{\kappa x}$ for $x < 0$. Since $u \in H^1$ is continuous, $c_+ = c_- = c \ne 0$, and the jump condition gives $-2\kappa c = \alpha c$. So $\alpha < 0$ and $\kappa = -\alpha/2$: the only negative eigenvalue is $-\frac{\alpha^2}{4}$, with the eigenfunction of @ex:krel-delta-bound-state, and it is simple. For $\alpha \ge 0$, $\langle u, H_\alpha u \rangle = q_\alpha(u) \ge 0$, so $H_\alpha \ge 0$.
:::

::: solution exr:krel-hellmann-feynman
Let $\beta, \beta_0 \in U$ be real, and write $\psi = \psi(\beta)$ and $\psi_0 = \psi(\beta_0)$. Both lie in $D(A)$. Since $A + \beta_0 B$ is self-adjoint and $E(\beta_0)$ is real,
$$ E(\beta) \langle \psi_0, \psi \rangle = \langle \psi_0, (A + \beta_0 B) \psi \rangle + (\beta - \beta_0) \langle \psi_0, B \psi \rangle = E(\beta_0) \langle \psi_0, \psi \rangle + (\beta - \beta_0) \langle \psi_0, B \psi \rangle . $$
Divide by $\beta - \beta_0$:
$$ \frac{E(\beta) - E(\beta_0)}{\beta - \beta_0} \langle \psi_0, \psi \rangle = \langle \psi_0, B \psi \rangle . $$
As $\beta \to \beta_0$, $\psi \to \psi_0$ in $\mathcal{H}$. By the remark after @thm:krel-rellich, $\psi \to \psi_0$ in the graph norm of $A + \beta_0 B$, which is equivalent to that of $A$, so $B \psi \to B \psi_0$ by @eq:krel-relative. The limit is $E'(\beta_0) \lVert \psi_0 \rVert^2 = \langle \psi_0, B \psi_0 \rangle$.
:::

::: solution exr:krel-strong-functions
Let $\dot{\mathbb{R}} = \mathbb{R} \cup \{ \infty \}$, and let $\mathcal{A}$ be the set of $f \in C(\dot{\mathbb{R}})$, that is, continuous $f$ on $\mathbb{R}$ with one common limit at $\pm\infty$, such that $f(A_n) x \to f(A) x$ for every $x$. We use $\lVert f(A) \rVert \le \sup |f|$ and $(fg)(A) = f(A) g(A)$ for bounded Borel $f, g$ (@prop:ston-calculus-rules and @prop:spub-integral).

$\mathcal{A}$ contains the constants and $f_z(t) = (z - t)^{-1}$ for $z \notin \mathbb{R}$, since $f_z(A_n) = R_n(z)$. It is a linear space, and $\overline{f_z} = f_{\bar z}$. For $f, g \in \mathcal{A}$,
$$ (fg)(A_n) x - (fg)(A) x = f(A_n) \big( g(A_n) x - g(A) x \big) + \big( f(A_n) - f(A) \big) g(A) x \to 0 , $$
since $\lVert f(A_n) \rVert \le \sup |f|$. So $\mathcal{A}$ is an algebra closed under conjugation. It is closed in the supremum norm: if $\sup |f_k - f| \to 0$ with $f_k \in \mathcal{A}$, then $\lVert f(A_n) x - f(A) x \rVert \le 2 \sup |f - f_k| \lVert x \rVert + \lVert f_k(A_n) x - f_k(A) x \rVert$. The function $f_i$ separates the points of $\dot{\mathbb{R}}$, since it is injective on $\mathbb{R}$, never $0$ there, and $0$ at $\infty$. $\mathcal{A}$ vanishes at no point, since it contains the constants. By the complex Stone-Weierstrass theorem (@thm:sw-complex), $\mathcal{A} = C(\dot{\mathbb{R}})$. This contains the continuous functions that vanish at infinity.

Let $f$ be bounded and continuous, and $g_k(t) = g(t/k)$ with $0 \le g \le 1$. Then $f g_k$ and $1 - g_k$ lie in $C(\dot{\mathbb{R}})$, and
$$ f(A_n) x - f(A) x = \big( (f g_k)(A_n) x - (f g_k)(A) x \big) + f(A_n) (1 - g_k)(A_n) x - f(A) (1 - g_k)(A) x . $$
By dominated convergence $\lVert (1 - g_k)(A) x \rVert^2 = \int |1 - g_k|^2 \, d\mu_x \to 0$. Given $\varepsilon > 0$, fix $k$ with $\lVert (1 - g_k)(A) x \rVert < \varepsilon$. For large $n$, $\lVert (1 - g_k)(A_n) x \rVert < 2\varepsilon$ and the first bracket is below $\varepsilon$. So $\lVert f(A_n) x - f(A) x \rVert \le \varepsilon + 3 \sup |f| \, \varepsilon$ for large $n$.
:::

::: solution exr:krel-bender-wu
For $\psi = e^{-x^2/2} P$, $\psi'' = e^{-x^2/2} (P'' - 2x P' + (x^2 - 1) P)$, so $(-\frac{d^2}{dx^2} + x^2 + \beta x^4) \psi = e^{-x^2/2} (L P + P + \beta x^4 P)$. Put $P = \sum_k \beta^k P_k$ and $E(\beta) = \sum_j E_j \beta^j$ with $E_0 = 1$ into $H(\beta) \psi = E(\beta) \psi$. The terms of order $\beta^k$ give $L P_k + P_k + x^4 P_{k-1} = \sum_{j=0}^{k} E_j P_{k-j}$, and the term $j = 0$ cancels $P_k$. This is @eq:krel-bender-wu-recursion, and $L x^{2m} = -2m(2m - 1) x^{2m-2} + 2x \cdot 2m x^{2m-1}$.

*Order 1.* $L P_1 = E_1 - x^4$ with $P_1 = c_1 x^2 + c_2 x^4$, and $L P_1 = 8 c_2 x^4 + (4 c_1 - 12 c_2) x^2 - 2 c_1$. So $c_2 = -\frac18$, $c_1 = 3 c_2 = -\frac38$, and $E_1 = -2 c_1 = \frac34$:
$$ P_1 = -\frac38 x^2 - \frac18 x^4 . $$

*Order 2.* The right side is $E_1 P_1 - x^4 P_1 + E_2 = -\frac{9}{32} x^2 - \frac{3}{32} x^4 + \frac38 x^6 + \frac18 x^8 + E_2$. From $m = 4$ down, $16 c_4 = \frac18$, $12 c_3 - 56 c_4 = \frac38$, $8 c_2 - 30 c_3 = -\frac{3}{32}$ and $4 c_1 - 12 c_2 = -\frac{9}{32}$ give $c_4 = \frac{1}{128}$, $c_3 = \frac{13}{192}$, $c_2 = \frac{31}{128}$ and $c_1 = \frac{21}{32}$. So $E_2 = -2 c_1 = -\frac{21}{16}$.

*Order 3.* The right side $E_1 P_2 + E_2 P_1 - x^4 P_2 + E_3$ has $r_0 = 0$ and
$$ r_1 = \tfrac{63}{64} , \quad r_2 = \tfrac{177}{512} , \quad r_3 = -\tfrac{155}{256} , \quad r_4 = -\tfrac{121}{512} , \quad r_5 = -\tfrac{13}{192} , \quad r_6 = -\tfrac{1}{128} . $$
The recursion $c_m = (r_m + (2m + 2)(2m + 1) c_{m+1})/(4m)$ gives $c_6 = -\frac{1}{3072}$, $c_5 = -\frac{17}{3072}$, $c_4 = -\frac{47}{1024}$, $c_3 = -\frac{271}{1024}$, $c_2 = -\frac{243}{256}$ and $c_1 = -\frac{333}{128}$. So $E_3 = -2 c_1 = \frac{333}{64}$, as in @eq:krel-anharmonic-series.
:::

::: solution exr:krel-linear-exact
$x^2 + \beta x = (x + \frac\beta2)^2 - \frac{\beta^2}{4}$. Let $(W f)(x) = f(x + \frac\beta2)$, a unitary operator that maps $C_c^\infty(\mathbb{R})$ onto itself and commutes with $\frac{d}{dx}$. On $C_c^\infty$, $W H_{osc} W^{-1} = -\frac{d^2}{dx^2} + (x + \frac\beta2)^2 = H_{osc} + \beta x + \frac{\beta^2}{4}$. Both sides are essentially self-adjoint on $C_c^\infty$: the left side since $W$ carries the core $C_c^\infty$ of $H_{osc}$ to itself, the right side by part 2 of @thm:krel-kato-rellich and @ex:krel-oscillator-x. So their closures agree, and $H_{osc} + \beta x = W H_{osc} W^{-1} - \frac{\beta^2}{4}$. The eigenvalues are $2n + 1 - \frac{\beta^2}{4}$, with the eigenvectors $W g_n = g_n(\cdot + \frac\beta2)$. For $n = 0$, $E(\beta) = 1 - \frac{\beta^2}{4}$: $E_1 = 0$ and $E_2 = -\frac14$ as in @exr:krel-linear-series, and $E_k = 0$ for $k \ge 3$.
:::

::: solution exr:krel-power
Let $V = |x|^{-p}$, $V_1 = V \chi_{\{|x| < 1\}}$ and $V_2 = V - V_1$, which is bounded by $1$. By polar coordinates $\lVert V_1 \rVert_2^2 = 4\pi \int_0^1 r^{2 - 2p} \, dr$, which is finite exactly for $p < \frac32$. For $p \ge \frac32$ there is no split: if $V = W_1 + W_2$ with $\lVert W_2 \rVert_\infty = M$, then $|W_1| \ge V - M \ge \frac12 V$ on the ball where $V \ge 2M$, and $\int V^2$ diverges on every ball around $0$. So $|x|^{-p} \in L^2 + L^\infty$ exactly for $0 < p < \frac32$.

For these $p$ and every real $c$, @thm:krel-kato says that $-\Delta + c |x|^{-p}$ is self-adjoint on $H^2(\mathbb{R}^3)$, essentially self-adjoint on $C_c^\infty(\mathbb{R}^3)$ and bounded below, for both signs of $c$. The case $p = 2$ is outside this range. @ex:krel-inverse-square treats it with forms: for $c < \frac14$ the attractive potential $-c/|x|^2$ gives a form sum, and for $c > \frac14$ the form is not bounded below. The relative bound and the condition of KLMN see only the size of the potential. Its sign enters through the lower bound of the form: a repulsive potential $c/|x|^2$ with $c > 0$ has a positive form, which can be added to that of $-\Delta$ for every $c$ by @exr:qfrm-form-sum.
:::

::: solution exr:krel-half-line
For $u \in C_c^\infty(0, \infty)$, $\int_0^\infty x^{-1} (|u|^2)' \, dx = \int_0^\infty x^{-2} |u|^2 \, dx$ by parts, with no boundary terms. So
$$ 0 \le \int_0^\infty \Big| u' - \frac{u}{2x} \Big|^2 dx = \int_0^\infty |u'|^2 + \frac14 \int_0^\infty \frac{|u|^2}{x^2} - \frac12 \int_0^\infty \frac{|u|^2}{x^2} , $$
which is the inequality. For $c \le \frac14$ it gives $\langle u, (-\frac{d^2}{dx^2} - \frac{c}{x^2}) u \rangle = \lVert u' \rVert^2 - c \int |u|^2 x^{-2} \ge \min(1, 1 - 4c) \lVert u' \rVert^2 \ge 0$.

For $c > \frac14$, take $\varphi(x) = x^{1/2 + \varepsilon} (1 - x)$ on $(0, 1)$ and $\varphi = 0$ elsewhere. As in the proof of @thm:krel-hardy, $\int \varphi^2 x^{-2} = 1/(\varepsilon (2\varepsilon + 1)(2\varepsilon + 2))$ and $\int \varphi'^2 = (\frac12 + \varepsilon)^2 / 2\varepsilon$ plus a bounded term, so the ratio tends to $\frac14$. For small $\varepsilon$, $\lVert \varphi' \rVert^2 < c \int \varphi^2 x^{-2}$. Cutting $\varphi$ off near $0$ and $1$ and smoothing it changes both integrals little, by the inequality proved above, so some $u \in C_c^\infty(0, \infty)$ has $\lVert u' \rVert^2 - c \int |u|^2 x^{-2} < 0$. For $u_\lambda(x) = u(\lambda x)$ both integrals scale by $\lambda$ and $\lVert u_\lambda \rVert^2$ by $\lambda^{-1}$, so the quotient by $\lVert u_\lambda \rVert^2$ scales by $\lambda^2$ and tends to $-\infty$.

With $q = -c/x^2$, @eq:sadj-inverse-square-exponents becomes $a_\pm = \frac12 \pm \sqrt{\frac14 - c}$, the exponents of the solutions $x^a$ of $-u'' - c u / x^2 = 0$. They are real exactly for $c \le \frac14$. For $c > \frac14$ the solutions are $x^{1/2} \cos(\kappa \log x)$ and $x^{1/2} \sin(\kappa \log x)$ with $\kappa = \sqrt{c - \frac14}$, which oscillate infinitely often near $0$. This is the same threshold.
:::

::: solution exr:krel-strong-not-spectrum
$R_n(z)$ is the multiplication by $(z - x/n)^{-1}$, which tends to $z^{-1}$ for each $x$ and is bounded by $1/|\operatorname{Im} z|$. By dominated convergence $R_n(z) f \to z^{-1} f = R(z) f$ for every $f \in L^2$, so $A_n \to 0$ in the strong resolvent sense. The essential range of $x/n$ is $\mathbb{R}$, so $\sigma(A_n) = \mathbb{R}$, while $\sigma(0) = \{ 0 \}$. Part 1 holds: $0 \in \sigma(A_n)$. Part 2 fails: $1 \notin \sigma(A)$, but $1 \in \sigma(A_n)$ for all $n$. Indeed the convergence is not in norm: $\lVert R_n(i) - R(i) \rVert = \sup_x |(i - x/n)^{-1} + i| = \sup_s |s| / \sqrt{1 + s^2} = 1$.
:::

::: solution exr:krel-atoms
*One nucleus term.* By @thm:krel-kato, for every $a > 0$ there is a $b$ with $\lVert V u \rVert \le a \lVert \Delta u \rVert + b \lVert u \rVert$ for $V = -Z/|x|$ and $u \in H^2(\mathbb{R}^3)$. Let $u \in C_c^\infty(\mathbb{R}^{3N})$, and write $x'$ for the variables other than $x_j$. Applying the bound to $u(\cdot, x')$ and taking the $L^2$ norm in $x'$, with Minkowski's inequality, gives
$$ \lVert V(x_j) u \rVert \le a \lVert \Delta_j u \rVert + b \lVert u \rVert \le a \lVert \Delta u \rVert + b \lVert u \rVert , $$
since $\Delta_j$ and $\Delta$ are the multipliers $4\pi^2 |\xi_j|^2 \le 4\pi^2 |\xi|^2$.

*One interaction term.* The orthogonal change of variables $y = (x_j - x_k)/\sqrt2$, $w = (x_j + x_k)/\sqrt2$, with the other variables fixed, preserves the $L^2$ norm and commutes with $\Delta$. In the new variables $|x_j - x_k|^{-1} = (\sqrt2 |y|)^{-1}$, a potential of the first kind in the variable $y$. So it also has relative bound $0$.

*The sum.* The finite sum $V$ of these terms satisfies @eq:krel-relative with every $a > 0$, by the triangle inequality. By the closure argument of @sec:krel-relative, with the core $C_c^\infty(\mathbb{R}^{3N})$ of $-\Delta$ on $H^2(\mathbb{R}^{3N})$ (@prop:ubd-laplacian-core), the bound holds on $H^2(\mathbb{R}^{3N})$. $V$ is real, so $M_V$ is symmetric. @thm:krel-kato-rellich gives that $H$ is self-adjoint on $H^2(\mathbb{R}^{3N})$, essentially self-adjoint on $C_c^\infty(\mathbb{R}^{3N})$ and bounded below.
:::

::: solution exr:krel-divergence
1. The ratios $E_{k+1}/E_k$ are $-1.75$, $-3.96$, $-5.80$, $-7.42$ for $k = 1, \ldots, 4$, against $-2.25$, $-3.75$, $-5.25$, $-6.75$. The quotient of the two is $1.024$ at $k = 10$, $1.0041$ at $k = 20$ and $1.0018$ at $k = 29$, and it tends to $1$. The ratio of the right sides of @eq:krel-bender-wu for $k + 1$ and $k$ is exactly $-\frac32 (k + \frac12)$, by $\Gamma(k + \frac32) = (k + \frac12) \Gamma(k + \frac12)$.
2. By @eq:krel-bender-wu, $|E_{k+1} \beta^{k+1}| / |E_k \beta^k| \approx \frac32 (k + \frac12) |\beta| \to \infty$ for every $\beta \ne 0$. So the terms do not tend to $0$, and the series diverges for every $\beta \ne 0$.
3. With $y = x - t$, $\lVert u_t' \rVert^2 = \lVert g_0' \rVert^2 = \frac12$ and $\lVert x u_t \rVert^2 = \int (y + t)^2 g_0^2 \, dy = \frac12 + t^2$, since the odd moments of $g_0^2$ vanish. Also $\lVert x^2 u_t \rVert^2 = \int (y + t)^4 g_0^2 \, dy = \frac34 + 6 t^2 \cdot \frac12 + t^4$. This gives the formula. For $\beta < 0$ the term $\beta t^4$ wins as $t \to \infty$, and $\lVert u_t \rVert = 1$, so the form is not bounded below.
:::

::: solution exr:krel-ground-states
With $60$ functions, the values of $E(\beta)$ on the grid agree with those for $80$ functions to $9 \cdot 10^{-15}$. For example $E(0.1) = 1.0652855095437$, $E(0.2) = 1.1182926543670$, $E(0.5) = 1.2418540596515$ and $E(1) = 1.3923516415303$. The partial sums of orders $1$, $2$ and $3$ stay within $10^{-3}$ of $E(\beta)$ up to $\beta = 0.02$, $0.06$ and $0.08$, and they fail first at $\beta = 0.04$, $0.08$ and $0.10$. At $\beta = 0.1$ the errors are $9.7 \cdot 10^{-3}$, $3.4 \cdot 10^{-3}$ and $1.8 \cdot 10^{-3}$. Each higher order gains a little range, but at $\beta = 1$ the errors are $0.36$, $0.95$ and $4.2$, and they grow with the order.
:::

::: solution exr:krel-lean-step
`Real.le_sqrt` turns $x \le \sqrt{s}$ into $x^2 \le s$ for $x \ge 0$ and $s \ge 0$. The two bounds $x \le S$ and $\mu y \le S$, with $S = \sqrt{x^2 + \mu^2 y^2}$, follow by `nlinarith`. Then $a x + b y = a x + \frac{b}{\mu} (\mu y) \le a S + \frac{b}{\mu} S$.

```lean
import Mathlib

/-- The real step of part 1: `a x + b y ≤ (a + b / μ) √(x² + μ² y²)`. -/
theorem relative_step (a b x y μ : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hx : 0 ≤ x)
    (hy : 0 ≤ y) (hμ : 0 < μ) :
    a * x + b * y ≤ (a + b / μ) * Real.sqrt (x ^ 2 + μ ^ 2 * y ^ 2) := by
  have hs : 0 ≤ x ^ 2 + μ ^ 2 * y ^ 2 := by positivity
  have h1 : x ≤ Real.sqrt (x ^ 2 + μ ^ 2 * y ^ 2) :=
    (Real.le_sqrt hx hs).2 (by nlinarith [sq_nonneg (μ * y)])
  have h2 : μ * y ≤ Real.sqrt (x ^ 2 + μ ^ 2 * y ^ 2) :=
    (Real.le_sqrt (mul_nonneg hμ.le hy) hs).2 (by nlinarith [sq_nonneg x])
  have h3 : b / μ * (μ * y) = b * y := by
    rw [div_mul_eq_mul_div, mul_comm μ y, ← mul_assoc, mul_div_assoc, div_self hμ.ne', mul_one]
  have hbm : 0 ≤ b / μ := div_nonneg hb hμ.le
  rw [← h3, add_mul]
  nlinarith [mul_le_mul_of_nonneg_left h1 ha, mul_le_mul_of_nonneg_left h2 hbm]
```

For $u \in D(A)$ put $x = \lVert A u \rVert$ and $y = \lVert u \rVert$. Then @eq:krel-relative and the theorem give $\lVert B u \rVert \le a x + b y \le (a + b/\mu) \sqrt{x^2 + \mu^2 y^2}$, and the square root is $\lVert (A - i\mu) u \rVert$ by @eq:krel-pythagoras.

The code was checked with Lean 4.36.0 and Mathlib.
:::
