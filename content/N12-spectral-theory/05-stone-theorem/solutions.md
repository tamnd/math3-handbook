---
title: Solutions
---

## Check yourself

::: answer chk:ston-opening
1. By @eq:ston-free-gaussian, $|U(t) u (0)|^2 = (1 + 16\pi^2 t^2)^{-1/2}$, which is $1$ at $t = 0$. It is $\frac12$ when $1 + 16\pi^2 t^2 = 4$, that is at $t = \sqrt3 / 4\pi \approx 0.138$.
2. The transform of $e^{-tH} u$ is $e^{-\pi (1 + 4\pi t) \xi^2}$, so by Plancherel's theorem $\lVert e^{-tH} u \rVert^2 = \int e^{-2\pi (1 + 4\pi t) \xi^2} \, d\xi = (2 + 8\pi t)^{-1/2}$, while $\lVert u \rVert^2 = 2^{-1/2}$. So $\lVert e^{-tH} u \rVert = (1 + 4\pi t)^{-1/4} \lVert u \rVert < \lVert u \rVert$ for $t > 0$, and $e^{-tH}$ is not an isometry.
:::

::: answer chk:ston-calculus
1. Both functions are continuous, so @prop:ston-spectral-mapping gives the closures of the images of $[0, \infty)$: $\sigma(e^{-A})$ is the closure of $(0, 1]$, which is $[0, 1]$, and $\sigma(A^{1/2}) = [0, \infty)$.
2. The spectrum is closed and lies in $[0, \infty)$, so $a$ exists. By part 1, $\lVert e^{-A} \rVert = \lVert e^{-\lambda} \rVert_{E, \infty}$. Since $\mathbb{R} \setminus \sigma(A)$ is $E$-null (@prop:spub-spectrum-support) and $e^{-\lambda} \le e^{-a}$ on $\sigma(A)$, the norm is at most $e^{-a}$. For $\varepsilon > 0$, $E((a - \varepsilon, a + \varepsilon)) \ne 0$ since $a$ lies in the support $\sigma(A)$ of $E$, and $e^{-\lambda} > e^{-a - \varepsilon}$ there, so the norm is at least $e^{-a - \varepsilon}$.
:::

::: answer chk:ston-groups
1. $\lVert (A - \lambda) x \rVert^2 = \int |s - \lambda|^2 \, d\mu_x(s) = 0$, so $\mu_x$ lives on $\{ \lambda \}$ and $\lVert x - E(\{ \lambda \}) x \rVert^2 = \mu_x(\mathbb{R} \setminus \{ \lambda \}) = 0$. So $x = E(\{ \lambda \}) x$, and part 3 of @prop:spub-integral gives $e^{itA} x = (e^{its} \chi_{\{\lambda\}})(A) x = e^{it\lambda} E(\{ \lambda \}) x = e^{it\lambda} x$.
2. $(e^{iat} x - x)/t \to i a x$ for every $x$, so the generator is $a I$ with domain $\mathcal{H}$.
:::

::: answer chk:ston-stone
1. $(V(t) x - x)/t = c \, (U(ct) x - x)/(ct)$. Since $c \ne 0$, $ct \to 0$ exactly when $t \to 0$, so the left side has a limit exactly when $x \in D(A)$, and the limit is $c \, i A x = i (cA) x$.
2. The integral is $(1 - e^{-(1 - i\lambda) T})/(1 - i\lambda)$. Its difference from $1/(1 - i\lambda)$ is $e^{-(1 - i\lambda) T}/(1 - i\lambda)$, of modulus $e^{-T}/\sqrt{1 + \lambda^2}$.
:::

::: answer chk:ston-cores
1. $\langle f, D f \rangle = -i \int f (x f' + \frac12 f) \, dx$. An integration by parts gives $\int x f f' \, dx = \frac12 \int x (f^2)' \, dx = -\frac12 \int f^2 \, dx$, so the integral vanishes.
2. If $f$ has support in $[a, b]$ with $a > 0$, then $U(\theta) f$ is smooth with support in $[e^{-\theta} a, e^{-\theta} b] \subset (0, \infty)$. The translate $f(x + s)$ has support in $[a - s, b - s]$, which meets $(-\infty, 0)$ for $s > a$, so it is not in the subspace when $f \ne 0$.
:::

::: answer chk:ston-rage
1. $\mu_x = \frac13 (\delta_{2\pi} + \delta_{6\pi} + \delta_{10\pi})$, so the limit is $3 \cdot \frac19 = \frac13$.
2. For $K = I$ the time mean is $\lVert x \rVert^2$ for every $T$. In infinite dimensions $I$ is not compact, and in finite dimensions every spectral measure is a finite sum of atoms, so $\mathcal{H}_c = \{ 0 \}$. In neither case does the theorem apply to $K = I$ and $x \ne 0$.
:::

::: answer chk:ston-trotter
1. Diagonal matrices commute, and $e^{itA/n}$, $e^{itB/n}$ are diagonal with the entries $e^{ita_j/n}$, $e^{itb_j/n}$. Their product has the entries $e^{it(a_j + b_j)/n}$, and its $n$-th power has the entries $e^{it(a_j + b_j)}$, which are those of $e^{it(A + B)}$.
2. Up to terms of order $\tau^3$, $e^{i\tau A} e^{i\tau B} = (1 + i\tau A - \frac{\tau^2}{2} A^2)(1 + i\tau B - \frac{\tau^2}{2} B^2) = 1 + i\tau (A + B) - \frac{\tau^2}{2} (A^2 + 2AB + B^2)$, and $e^{i\tau(A + B)} = 1 + i\tau (A + B) - \frac{\tau^2}{2} (A^2 + AB + BA + B^2)$. The difference is $-\frac{\tau^2}{2} (AB - BA)$. With $M = \lVert A \rVert + \lVert B \rVert$, the neglected terms of either side are at most $\sum_{k \ge 3} (|\tau| M)^k / k! \le (|\tau| M)^3 e^{|\tau| M}$ in norm.
:::

::: answer chk:ston-computing
1. The matrix $F_{jk} = e^{-2\pi i jk/N}/\sqrt N$ has orthonormal columns, since $\frac1N \sum_j e^{2\pi i j (k - l)/N} = \delta_{kl}$, so it is unitary. The transform is $\sqrt N F$ and the inverse transform divided by $N$ is $F^* / \sqrt N$, so a split step is a product of $F$, $F^*$ and diagonal matrices with entries of modulus $1$. So it is unitary, and it keeps $h \sum_j |u_j|^2$.
2. The mean is $\frac14 + \frac14 + 2 \cdot \frac14 \operatorname{sinc}(T\delta) = \frac12 + \frac{\sin(T\delta)}{2T\delta}$. Its limit is $\frac12$, and the difference is at most $1/(2T\delta) \le \frac{1}{100}$ for $T \ge 50/\delta$.
:::

::: solution exr:ston-multiplication-generator
Since $|e^{itg}| = 1$, $U(t)$ is an isometry with inverse $U(-t)$, so it is unitary, and $U(s) U(t) = U(s + t)$ pointwise. $\lVert U(t) u - u \rVert^2 = \int |e^{itg} - 1|^2 |u|^2 \, d\mu$, where the integrand tends to $0$ and is at most $4 |u|^2$, so dominated convergence gives continuity at $0$, which is enough.

Let $A$ be the generator. If $g u \in L^2$, then $(e^{itg} - 1)/t \to i g$ pointwise, and $|(e^{itg} - 1)/t| \le |g|$ since $|e^{iy} - 1| \le |y|$. So $|(e^{itg} - 1) u / t - i g u|^2 \le 4 |g u|^2$, and dominated convergence gives $(U(t) u - u)/t \to i g u$. So $M_g \subset A$. Conversely let $u \in D(A)$, so $(U(t) u - u)/t \to w$ in $L^2$. For a sequence $t_k \to 0$ a subsequence converges to $w$ almost everywhere. Pointwise the quotients tend to $i g u$, so $w = i g u$ almost everywhere. Then $g u = -i w \in L^2$, and $A u = g u$. So $A = M_g$.
:::

::: solution exr:ston-weyl-relations
By @ex:spub-multiplication-pvm, $e^{itQ}$ is multiplication by $e^{itx}$. By @ex:ston-translations, $(e^{isP} u)(x) = u(x + s)$. Then
$$ (e^{isP} e^{itQ} u)(x) = e^{it(x + s)} u(x + s) = e^{ist} (e^{itQ} e^{isP} u)(x) . $$
Let $u \in \mathcal{S}(\mathbb{R})$. For each $t$, $e^{itQ} u \in \mathcal{S} \subset D(P)$, and differentiating the relation in $s$ at $s = 0$ with part 2 of @prop:ston-exp gives $i P e^{itQ} u = it e^{itQ} u + e^{itQ} i P u$, that is
$$ P \, \frac{e^{itQ} u - u}{t} = e^{itQ} u + \frac{e^{itQ} P u - P u}{t} . $$
As $t \to 0$, the quotient on the left tends to $i Q u$ by @exr:ston-multiplication-generator, and the right side tends to $u + i Q P u$, since $P u \in \mathcal{S} \subset D(Q)$. Since $P$ is closed, $i Q u \in D(P)$ and $i P Q u = u + i Q P u$. Multiplying by $-i$ gives $(P Q - Q P) u = -i u$.
:::

::: solution exr:ston-oscillator-period
By @prop:plch-hermite-transform and the text before it, $e_n$ is a multiple of $H_n(\sqrt{2\pi} x) e^{-\pi x^2}$ with $H_n(-y) = (-1)^n H_n(y)$, so $\Pi e_n = (-1)^n e_n$. By @prop:spub-oscillator, $e^{-it\bar H} e_n = e^{-2\pi i t (2n + 1)} e_n$. At $t = \frac14$ the factor is $e^{-i\pi/2} e^{-i\pi n} = -i (-1)^n$, so $e^{-i\bar H/4}$ and $-i\Pi$ agree on the basis $e_n$. Both are bounded, so they are equal. At $t = \frac12$ the factor is $e^{-i\pi(2n + 1)} = -1$, so $e^{-i\bar H/2} = -I$, and squaring gives $e^{-i\bar H} = I$. So the group has period $1$, and $e^{-i(t + 1/2)\bar H} = -e^{-it\bar H}$. Finally $e^{-i\bar H/4} u = -i \Pi u = -i e^{-\pi(x + a)^2}$: after a quarter period the Gaussian sits at the mirror point.
:::

::: solution exr:ston-dilation-unitary
With $y = e^\theta x$, $dy = e^{n\theta} dx$, so $\int |e^{n\theta/2} f(e^\theta x)|^2 \, dx = \int |f(y)|^2 \, dy$, and $U(\theta)$ is an isometry. Next $(U(\theta) U(\varphi) f)(x) = e^{n\theta/2} e^{n\varphi/2} f(e^\varphi e^\theta x) = (U(\theta + \varphi) f)(x)$. Since $U(0) = I$, $U(-\theta)$ is a two-sided inverse of $U(\theta)$, so $U(\theta)$ is onto and unitary. For the Gaussian,
$$ \langle g, U(\theta) g \rangle = e^{n\theta/2} \int e^{-\pi (1 + e^{2\theta}) |x|^2} \, dx = e^{n\theta/2} (1 + e^{2\theta})^{-n/2} , $$
and $\lVert g \rVert^2 = 2^{-n/2}$, so the ratio is $(2 e^\theta / (1 + e^{2\theta}))^{n/2} = (\cosh \theta)^{-n/2}$.
:::

::: solution exr:ston-exp-multiplication
Let $W$, $(X, \mu)$ and $g$ be as in @thm:spub-multiplication-form. Then $W^{-1} e^{itA} W = M_{e^{itg}}$, and $W^{-1} D(A) = D(M_g)$. A unitary $W$ carries strong continuity, the group law, unitarity and limits of quotients from one space to the other: $(e^{itA} x - x)/t = W (M_{e^{itg}} W^{-1} x - W^{-1} x)/t$, which converges exactly when the quotient inside does. So parts 1 and 2 for $A$ are parts 1 and 2 for $M_g$, which are @exr:ston-multiplication-generator. For part 3, $|e^{itg} g u| = |g u|$, so $M_{e^{itg}}$ maps $D(M_g)$ onto itself and commutes there with $M_g$, pointwise. Conjugating back gives $U(t) D(A) = D(A)$ and $A U(t) x = U(t) A x$. Then $(U(t + h) x - U(t) x)/h = U(t) (U(h) x - x)/h \to U(t) i A x = i A U(t) x$.
:::

::: solution exr:ston-spectral-mapping
Let $\Omega_\varepsilon = \{ \lambda : |f(\lambda) - z| < \varepsilon \}$. If $z$ is not in the $E$-essential range, then $E(\Omega_\varepsilon) = 0$ for some $\varepsilon > 0$. Let $h = (f - z)^{-1}$ off $\Omega_\varepsilon$ and $h = 0$ on it. Then $|h| \le 1/\varepsilon$, so $h(A)$ is bounded, and $(f - z) h = 1$ off the $E$-null set $\Omega_\varepsilon$. By part 3 of @prop:spub-integral, $(f(A) - z) h(A) = ((f - z) h)(A) = I$ and $h(A) (f(A) - z) \subset I$, using $f(A) - z = (f - z)(A)$. So $f(A) - z$ has the bounded inverse $h(A)$, and $z \notin \sigma(f(A))$.

If $z$ is in the $E$-essential range, let $\varepsilon > 0$ and take a unit vector $x$ in the range of $E(\Omega_\varepsilon)$. Then $\mu_x$ lives on $\Omega_\varepsilon$, where $|f| < |z| + \varepsilon$, so $x \in D(f(A))$ and $\lVert (f(A) - z) x \rVert^2 = \int_{\Omega_\varepsilon} |f - z|^2 \, d\mu_x \le \varepsilon^2$. A bounded inverse $R$ would give $1 = \lVert R (f(A) - z) x \rVert \le \lVert R \rVert \varepsilon$ for every $\varepsilon$, which is impossible. So $z \in \sigma(f(A))$.

Let $f$ be continuous. If $z = f(\lambda_0)$ with $\lambda_0 \in \sigma(A) = \operatorname{supp} E$ (@prop:spub-spectrum-support), then $\Omega_\varepsilon$ is an open set containing $\lambda_0$, so $E(\Omega_\varepsilon) \ne 0$. So $f(\sigma(A))$ lies in the essential range, which is closed, since its complement is open by the definition. Conversely, if $z$ is not in the closure of $f(\sigma(A))$, then $|f - z| \ge \varepsilon$ on $\sigma(A)$ for some $\varepsilon > 0$, so $\Omega_\varepsilon \subset \mathbb{R} \setminus \sigma(A)$ is $E$-null.

For $A = M_x$ on $L^2(\mathbb{R})$, $E(\mathbb{Q})$ is multiplication by $\chi_{\mathbb{Q}}$, which is $0$ since $\mathbb{Q}$ is a null set. So $\chi_{\mathbb{Q}} = 0$ off an $E$-null set, $\chi_{\mathbb{Q}}(A) = 0$, and $\sigma(\chi_{\mathbb{Q}}(A)) = \{ 0 \}$, although $\chi_{\mathbb{Q}}$ takes the values $0$ and $1$ on $\sigma(A) = \mathbb{R}$.
:::

::: solution exr:ston-fractional
For $\lambda > 0$ the substitution $u = t\lambda$ gives $\int_0^\infty (1 - e^{-t\lambda}) t^{-1-s} \, dt = \lambda^s \int_0^\infty (1 - e^{-u}) u^{-1-s} \, du$. An integration by parts, with the boundary terms $(1 - e^{-u}) u^{-s}/s$ tending to $0$ at $0$ and at $\infty$, turns the last integral into $\frac1s \int_0^\infty e^{-u} u^{-s} \, du = \Gamma(1 - s)/s$. For $\lambda = 0$ both sides of @eq:ston-subordination vanish.

Since $0 \le 1 - e^{-t\lambda} \le \min(1, t\lambda)$ for $\lambda \ge 0$, @eq:spub-unbounded-norm gives $\lVert x - e^{-tA} x \rVert \le \min(\lVert x \rVert, t \lVert A x \rVert)$. The map $t \mapsto e^{-tA} x$ is continuous by part 3 of @prop:ston-calculus-rules, and the norm of the integrand is at most $\lVert A x \rVert t^{-s}$ near $0$ and $\lVert x \rVert t^{-1-s}$ near $\infty$, so the integral converges in norm.

Let $0 < a < b$ and $h_{a, b}(\lambda) = \int_a^b (1 - e^{-t\lambda}) t^{-1-s} \, dt$, a bounded function on $[0, \infty)$. A Riemann sum $\sum_k (x - e^{-t_k A} x) t_k^{-1-s} \Delta t_k$ is $r(A) x$ for the function $r(\lambda) = \sum_k (1 - e^{-t_k \lambda}) t_k^{-1-s} \Delta t_k$. These functions are bounded by $\sum_k t_k^{-1-s} \Delta t_k$, uniformly for fine partitions, and tend to $h_{a, b}$ pointwise, so by part 3 of @prop:ston-calculus-rules the Riemann sums tend to $h_{a, b}(A) x$. So the integral over $[a, b]$ is $h_{a, b}(A) x$. As $a \to 0$ and $b \to \infty$, $h_{a, b}(\lambda)$ increases to $\Gamma(1 - s) \lambda^s / s$ by @eq:ston-subordination, and $\lambda^s \le 1 + \lambda$, which is in $L^2(\mu_x)$ for $x \in D(A)$. Part 3 of @prop:ston-calculus-rules, with $F = \Gamma(1 - s)(1 + \lambda)/s$, gives $h_{a, b}(A) x \to \frac{\Gamma(1 - s)}{s} A^s x$, which is @eq:ston-fractional.

For $A = -\Delta$, @prop:ston-multiplier with $m(\lambda) = \lambda^s$ gives the multiplier $(4\pi^2 |\xi|^2)^s = (2\pi |\xi|)^{2s}$ on the domain of the $u$ with $|\xi|^{2s} \hat u \in L^2$. Since $(1 + r)^p \ge \max(1, r^p) \ge \frac12 (1 + r^p)$ for $r \ge 0$ and $p > 0$, $(1 + |\xi|^2)^{2s}$ lies between $\frac12 (1 + |\xi|^{4s})$ and $2^{2s} (1 + |\xi|^{4s})$, this domain is $H^{2s}(\mathbb{R}^n)$.
:::

::: solution exr:ston-weak-continuity
Since $U(t)$ is an isometry, $\lVert U(t) x - x \rVert^2 = \lVert U(t) x \rVert^2 + \lVert x \rVert^2 - 2 \operatorname{Re} \langle x, U(t) x \rangle = 2 \lVert x \rVert^2 - 2 \operatorname{Re} \langle x, U(t) x \rangle$. As $t \to 0$, $\langle x, U(t) x \rangle \to \langle x, x \rangle$, so the right side tends to $0$, and continuity at $0$ gives continuity everywhere.

For contractions the identity becomes an inequality, $\lVert T x - x \rVert^2 \le 2 \lVert x \rVert^2 - 2 \operatorname{Re} \langle x, T x \rangle$, so weak continuity at $0$ still gives $T(t) x \to x$. For a semigroup $T(t)$, $t \ge 0$, of contractions this gives continuity on $[0, \infty)$, since $\lVert T(t + h) x - T(t) x \rVert \le \lVert T(h) x - x \rVert$ and $\lVert T(t - h) x - T(t) x \rVert \le \lVert x - T(h) x \rVert$ for $0 < h \le t$. A group of contractions is already unitary: $T(t)$ and its inverse $T(-t)$ both have norm at most $1$, so $T(t)$ is an invertible isometry.
:::

::: solution exr:ston-ac-decay
Let $y = x \in \mathcal{H}_{ac}$. Then $\mu_x \ll \lambda$, and @thm:radn-radon-nikodym gives $\mu_x = \rho \, d\lambda$ with $0 \le \rho \in L^1(\mathbb{R})$. By @eq:ston-return, $\langle x, e^{-itA} x \rangle = \int e^{-it\lambda} \rho(\lambda) \, d\lambda = \hat \rho(t/2\pi)$, which tends to $0$ as $|t| \to \infty$ by @thm:ftr-riemann-lebesgue. For $y \in \mathcal{H}_{ac}$, the polarization identity of the proof of @thm:ston-rage writes $\langle y, e^{-itA} x \rangle$ as $\frac14 \sum_k i^k \langle v_k, e^{-itA} v_k \rangle$ with $v_k = x + i^k y \in \mathcal{H}_{ac}$, and each term tends to $0$. For general $y$, $e^{-itA} x \in \mathcal{H}_{ac}$, so $\langle y, e^{-itA} x \rangle = \langle P_{ac} y, e^{-itA} x \rangle \to 0$, where $P_{ac}$ is the projection onto $\mathcal{H}_{ac}$.

For $u = 2^{1/4} e^{-\pi x^2}$, $|\hat u|^2 = \sqrt2 e^{-2\pi \xi^2}$ and the multiplier of $e^{-itH}$ is $e^{-4\pi^2 i t \xi^2}$, so $\langle u, e^{-itH} u \rangle = \sqrt2 \int e^{-\pi (2 + 4\pi i t) \xi^2} \, d\xi = (1 + 2\pi i t)^{-1/2}$. Its modulus is $(1 + 4\pi^2 t^2)^{-1/4} \sim |2\pi t|^{-1/2}$.
:::

::: solution exr:ston-half-line
$\int_t^\infty |u(x - t)|^2 \, dx = \lVert u \rVert^2$, so $S(t)$ is an isometry, and its range lies in the functions that vanish on $(0, t)$, so it is not onto for $t > 0$. The semigroup law holds pointwise. For $u \in C_c(0, \infty)$, $S(t) u \to u$ uniformly with supports in a fixed bounded set, so in $L^2$; since the $S(t)$ are isometries this extends to all $u$, and continuity at $t > 0$ follows as in @exr:ston-weak-continuity. From $\langle v, S(t) u \rangle = \int_t^\infty \overline{v(x)} u(x - t) \, dx = \int_0^\infty \overline{v(y + t)} u(y) \, dy$, $(S(t)^* v)(x) = v(x + t)$.

For $u \in D(B)$, the extension $\tilde u$ of $u$ by $0$ lies in $H^1(\mathbb{R})$, since $u(0) = 0$, and $S(t) u$ is the restriction of $\tilde u(\cdot - t)$. By @ex:ston-translations, $(\tilde u(\cdot - t) - \tilde u)/t \to -\tilde u'$ in $L^2(\mathbb{R})$, and restriction gives $(S(t) u - u)/t \to -u'$. The graph norm of $B$ is the $H^1$ norm, and $|u(0)|^2 \le 2 \lVert u \rVert \lVert u' \rVert$, from $|u(0)|^2 = -\int_0^\infty (|u|^2)' \, dx$, so $D(B)$ is closed in $H^1(0, \infty)$ and $B$ is closed. An integration by parts with $u(0) = v(0) = 0$ shows that $B$ is symmetric. Testing $\langle v, B u \rangle = \langle w, u \rangle$ with $u \in C_c^\infty(0, \infty)$ shows that $v \in D(B^*)$ has the weak derivative $i w$, so $B^* = -i \frac{d}{dx}$ on all of $H^1(0, \infty)$, with no boundary condition. Then $\ker(B^* - i)$ is spanned by $e^{-x}$, and $\ker(B^* + i)$ would be spanned by $e^x \notin L^2$, so $(n_+, n_-) = (1, 0)$. If a unitary group had $U(t) = S(t)$ for $t \ge 0$, then $S(t)$ would be unitary, which it is not.

Let $T$ be self-adjoint with $B \subset T$. Since $n_- = 0$, $\operatorname{ran}(B - i)$ is dense, and it is closed since $B$ is closed and $\lVert (B - i) u \rVert \ge \lVert u \rVert$. So $\operatorname{ran}(B - i) = L^2(0, \infty)$. For $x \in D(T)$ pick $y \in D(B)$ with $(B - i) y = (T - i) x$. Then $(T - i)(x - y) = 0$, and $T - i$ is injective, so $x = y$. Hence $T = B$. But $\operatorname{ran}(B + i) = K_+^\perp \ne L^2(0, \infty)$, so $B$ is not self-adjoint, a contradiction.
:::

::: solution exr:ston-rage-pp
If $A x = \lambda x$, then $\mu_x = \lVert x \rVert^2 \delta_\lambda$ by @chk:ston-groups, so the eigenvectors lie in the closed subspace $\mathcal{H}_{pp}$, and so does their closed span. Conversely let $x \in \mathcal{H}_{pp}$, so $\mu_x$ lives on a countable set $\{ \lambda_k \}$. Then $\lVert x - \sum_{k \le m} E(\{ \lambda_k \}) x \rVert^2 = \mu_x(\mathbb{R} \setminus \{ \lambda_1, \dots, \lambda_m \}) \to 0$, and each $E(\{ \lambda_k \}) x$ is an eigenvector with eigenvalue $\lambda_k$, by part 3 of @prop:spub-integral. These are orthogonal, so $x = \sum_k c_k \varphi_k$ with orthonormal eigenvectors.

Then $e^{-itA} x = \sum_k c_k e^{-it\lambda_k} \varphi_k$ lies in $K = \{ \sum_k a_k \varphi_k : |a_k| = |c_k| \}$. $K$ is closed: if $\sum_k a_k^{(j)} \varphi_k \to v$, then the coefficients converge and $v \in K$. $K$ is totally bounded: given $\varepsilon > 0$ choose $m$ with $\sum_{k > m} |c_k|^2 \le \varepsilon^2$; the vectors $\sum_{k \le m} a_k \varphi_k$ form a compact set in a space of dimension $m$, covered by finitely many $\varepsilon$-balls, and every point of $K$ is within $2\varepsilon$ of their centres. So $K$ is compact, and the orbit has compact closure.

Let $A = H$, $f_R(v) = \lVert \chi_{\{|x| > R\}} v \rVert$, and $K'$ the closure of the orbit. Each $f_R$ is continuous, $f_R$ decreases as $R$ increases, and $f_R(v) \to 0$ for each $v$ by dominated convergence. By Dini's theorem on the compact set $K'$, $\sup_{K'} f_R \to 0$, which is the claim.
:::

::: solution exr:ston-oscillator-core
The $\Phi_k$ lie in $\mathcal{S}(\mathbb{R}^n)$, and $H_n \Phi_k = \sum_j (-\partial_j^2 + 4\pi^2 x_j^2) \Phi_k = 2\pi (2|k| + n) \Phi_k$ by the one-dimensional equations $H e_m = 2\pi(2m + 1) e_m$. Let $\lambda_k = 2\pi(2|k| + n)$. For $u \in \mathcal{S}(\mathbb{R}^n)$, integration by parts gives $\langle \Phi_k, H_n u \rangle = \lambda_k \langle \Phi_k, u \rangle$, so $\sum_k \lambda_k^2 |\langle \Phi_k, u \rangle|^2 = \lVert H_n u \rVert^2 < \infty$. So $u \in D(\bar H_n)$ and $\bar H_n u = H_n u$, and $\bar H_n$ extends $H_n$.

The span $D_0$ of the $\Phi_k$ is dense, lies in $D(\bar H_n)$, and $e^{-it\bar H_n}$ multiplies each $\Phi_k$ by $e^{-it\lambda_k}$, so $D_0$ is invariant. By @thm:ston-core, with $t$ replaced by $-t$, $D_0$ is a core for $\bar H_n$. Since $D_0 \subset \mathcal{S} \subset D(\bar H_n)$, the closure of $H_n$ contains the closure of $\bar H_n$ restricted to $D_0$, which is $\bar H_n$, and it is contained in the closed operator $\bar H_n$. So $\mathcal{S}$ is a core, and $\bar H_n$ is the closure of $H_n$.

The dilations map $\mathcal{S}$ onto itself, and by @prop:ston-dilation, with $V = |x|^2$ and $\beta = -2$, $U(\theta) H_n U(\theta)^{-1} = e^{-2\theta} (-\Delta) + 4\pi^2 e^{2\theta} |x|^2$ on $\mathcal{S}$. For $e^{2\theta} = 1/2\pi$ this is $2\pi (-\Delta + |x|^2)$. So $-\Delta + |x|^2$ on $\mathcal{S}$ is $\frac{1}{2\pi} U(\theta) H_n U(\theta)^{-1}$, its closure is $\frac{1}{2\pi} U(\theta) \bar H_n U(\theta)^{-1}$, which is self-adjoint with $\mathcal{S}$ as a core, and its eigenvectors $U(\theta) \Phi_k$ have the eigenvalues $\lambda_k / 2\pi = 2|k| + n$.
:::

::: solution exr:ston-euler-rate
Let $a = n \log(1 + \frac sn)$ and $b = s$, so $0 \le b - a \le \frac{s^2}{2n}$ and the difference in $\delta_n$ is $e^{-a} - e^{-b} \in [0, e^{-a} (b - a)]$. For $s \le \sqrt n$, $a \ge s - \frac{s^2}{2n} \ge s - \frac12$, so the difference is at most $e^{1/2} \frac{s^2 e^{-s}}{2n} \le \frac{2 e^{-3/2}}{n} < \frac1n$, since $s^2 e^{-s} \le 4 e^{-2}$. For $s \ge \sqrt n$, the difference is at most $(1 + \frac sn)^{-n} \le (1 + \frac{1}{\sqrt n})^{-n}$, and $n \log(1 + \frac{1}{\sqrt n}) \ge \sqrt n - \frac12$. Finally $e^{1/2 - \sqrt n} \le \frac1n$ means $r - \frac12 \ge 2 \log r$ for $r = \sqrt n \ge 1$; the function $r - \frac12 - 2 \log r$ has its minimum $\frac32 - 2 \log 2 > 0$ at $r = 2$. So $\delta_n \le \frac1n$, and @prop:ston-euler gives the operator bound.

For a fixed $s$, $a = s - \frac{s^2}{2n} + O(n^{-2})$, so $n (e^{-a} - e^{-s}) \to \frac{s^2}{2} e^{-s}$, whose maximum is $2 e^{-2}$ at $s = 2$. So $\liminf n \delta_n \ge 2 e^{-2}$. For $s \le n^{1/3}$, $n (e^{-a} - e^{-b}) \le e^{s^2/2n} \frac{s^2}{2} e^{-s} \le e^{n^{-1/3}/2} \, 2 e^{-2}$, and for $s \ge n^{1/3}$ it is at most $n (1 + n^{-2/3})^{-n} \le n e^{-n^{1/3} + n^{-1/3}/2} \to 0$. So $\limsup n \delta_n \le 2 e^{-2}$.
:::

::: solution exr:ston-strang-order
Up to the terms of order $\tau^3$, the product $S(\tau)$ of the three series is $1 + i\tau (A + B) + (i\tau)^2 c_2$ with
$$ c_2 = \frac{A^2}{8} + \frac{B^2}{2} + \frac{A^2}{8} + \frac{A B}{2} + \frac{A^2}{4} + \frac{B A}{2} = \frac{(A + B)^2}{2} , $$
which is the coefficient of $(i\tau)^2$ in $V(\tau)$. With $M = \lVert A \rVert + \lVert B \rVert$, the terms of degree at least $3$ in each of $S(\tau)$ and $V(\tau)$ have norm at most $\sum_{k \ge 3} (|\tau| M)^k / k! \le (|\tau| M)^3 e^{|\tau| M}$, so $\lVert S(\tau) - V(\tau) \rVert \le 2 (|\tau| M)^3 e^{|\tau| M}$. The telescoping sum of step 2 of the proof of @thm:ston-trotter, with unitary factors, gives $\lVert S(t/n)^n - V(t) \rVert \le n \lVert S(t/n) - V(t/n) \rVert \le 2 M^3 e^M |t|^3 / n^2$ for $|t| \le 1$.

$S(-\tau) = e^{-i\tau A/2} e^{-i\tau B} e^{-i\tau A/2}$ is the inverse of $S(\tau)$, as the factors cancel from the middle. For small $|\tau|$, $\lVert S(\tau) - I \rVert < 1$, and $L(\tau) = \log S(\tau)$, defined by the power series of the logarithm, is an analytic function of $\tau$ with $e^{L(\tau)} = S(\tau)$. The logarithm of the inverse of an operator near $I$ is minus its logarithm, so $L(-\tau) = -L(\tau)$, and the power series of $L$ has only odd terms: $L(\tau) = i\tau (A + B) + \tau^3 L_3 + \tau^5 L_5 + \dots$. So $S(\tau) = e^{i\tau (A + B) + \tau^3 L_3 + O(\tau^5)}$, with no terms of order $\tau^2$ or $\tau^4$ in the exponent.
:::

::: solution exr:ston-stone-announcement
1. $\varphi_x$ is continuous, and since $U(t_k - t_j) = U(t_j)^* U(t_k)$, $\sum_{j, k} \overline{c_j} c_k \varphi_x(t_k - t_j) = \lVert \sum_k c_k U(t_k) x \rVert^2 \ge 0$. Bochner's theorem gives $\mu_x$, and $\mu_x(\mathbb{R}) = \varphi_x(0) = \lVert x \rVert^2$.
2. Let $\mu_{y, x} = \frac14 \sum_k i^k \mu_{x + i^k y}$. By the polarization identity of the proof of @thm:ston-rage, $\langle y, U(t) x \rangle = \int e^{it\lambda} \, d\mu_{y, x}$. A finite complex measure is determined by its transform: the transform of $\overline \nu$ is $\overline{\hat\nu(-t)}$, so the real and imaginary parts of $\nu$ have zero transform when $\nu$ does, and a real measure $\nu^+ - \nu^-$ with zero transform has $\nu^+ = \nu^-$ by the uniqueness in Bochner's theorem. So $\mu_{y, x}$ is sesquilinear in $(y, x)$, and $|\mu_{y, x}(\Omega)| \le \frac14 \sum_k \lVert x + i^k y \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2$. Replacing $x$, $y$ by $s x$, $y/s$ gives $|\mu_{y, x}(\Omega)| \le 2 \lVert x \rVert \lVert y \rVert$, so $E(\Omega)$ is bounded. From $\langle x, U(t) y \rangle = \overline{\langle y, U(-t) x \rangle}$ and uniqueness, $\mu_{x, y} = \overline{\mu_{y, x}}$, so $E(\Omega)$ is self-adjoint.
3. $\langle y, U(t) U(s) x \rangle = \langle y, U(t + s) x \rangle = \int e^{it\lambda} e^{is\lambda} \, d\mu_{y, x}$, so $\mu_{y, U(s) x} = e^{is\lambda} \mu_{y, x}$. In the same way, $\mu_{U(-s) y, x} = \overline{\mu_{x, U(-s) y}} = e^{is\lambda} \mu_{y, x}$, so $\langle y, E(\Omega) U(s) x \rangle = \langle y, U(s) E(\Omega) x \rangle$. Then $\langle y, U(t) E(\Omega') x \rangle = \langle y, E(\Omega') U(t) x \rangle = \int_{\Omega'} e^{it\lambda} \, d\mu_{y, x}$, so $\mu_{y, E(\Omega') x} = \chi_{\Omega'} \mu_{y, x}$, and evaluating at $\Omega$ gives $E(\Omega) E(\Omega') = E(\Omega \cap \Omega')$. So each $E(\Omega)$ is an orthogonal projection, $E(\mathbb{R}) = U(0) = I$, and countable additivity holds weakly, hence strongly for the orthogonal projections $E(\Omega_k)$ of disjoint sets.
4. $A$ is self-adjoint by @prop:spub-integral, and $\langle y, e^{itA} x \rangle = \int e^{it\lambda} \, d\mu_{y, x} = \langle y, U(t) x \rangle$, so $U(t) = e^{itA}$.

This route uses only the continuity of $t \mapsto \langle x, U(t) x \rangle$, in Bochner's theorem, and finds $E$ before $A$. The proof of @thm:ston-stone uses strong continuity to form the vector integrals $x_\varphi$ that make $D(A)$ dense and that give the resolvent in @eq:ston-resolvent-laplace, and it finds $A$ first. The analysis that the second proof does by hand is hidden in Bochner's theorem.
:::

::: solution exr:ston-ruelle
Write $M_R(v)$ for the limit of the time mean of $\lVert \chi_R e^{-itH} v \rVert^2$ when it exists, and $N_R(v) = \sup_t \lVert (1 - \chi_R) e^{-itH} v \rVert$.

Let $x \in \mathcal{H}_c \cap D(H)$. Since $P_c$ commutes with $H$, $(H + i) x \in \mathcal{H}_c$, and $\chi_R e^{-itH} x = \chi_R (H + i)^{-1} e^{-itH} (H + i) x$, so @thm:ston-rage with the compact $K = \chi_R (H + i)^{-1}$ gives $M_R(x) = 0$. The set $P_c D(H) = \mathcal{H}_c \cap D(H)$ is dense in $\mathcal{H}_c$. For $x \in \mathcal{H}_c$ and $x'$ in it with $\lVert x - x' \rVert \le \varepsilon$, $\lVert \chi_R e^{-itH} x \rVert^2 \le 2 \lVert \chi_R e^{-itH} x' \rVert^2 + 2\varepsilon^2$, so the upper limit of the mean is at most $2\varepsilon^2$, and $M_R(x) = 0$. For $x \in \mathcal{H}_{pp}$, @exr:ston-rage-pp gives $N_R(x) \to 0$; its proof does not use the compactness of $\chi_R (H + i)^{-1}$.

Now let $x = x_{pp} + x_c$ with $M_R(x) = 0$ for every $R$. Then $x_{pp} = x - x_c$ has time means tending to $0$, by $\lVert a + b \rVert^2 \le 2 \lVert a \rVert^2 + 2 \lVert b \rVert^2$. Choose $R$ with $N_R(x_{pp}) \le \frac12 \lVert x_{pp} \rVert$. Then $\lVert \chi_R e^{-itH} x_{pp} \rVert \ge \lVert x_{pp} \rVert - \lVert (1 - \chi_R) e^{-itH} x_{pp} \rVert \ge \frac12 \lVert x_{pp} \rVert$ for all $t$, so the time mean is at least $\frac14 \lVert x_{pp} \rVert^2$. Hence $x_{pp} = 0$ and $x \in \mathcal{H}_c$.

Finally let $N_R(x) \to 0$. Since $N_R(x_{pp}) \to 0$, also $N_R(x_c) \le N_R(x) + N_R(x_{pp}) \to 0$. Choose $R$ with $N_R(x_c) \le \frac12 \lVert x_c \rVert$. As before, $\lVert \chi_R e^{-itH} x_c \rVert \ge \frac12 \lVert x_c \rVert$ for all $t$, while $M_R(x_c) = 0$. So $x_c = P_c x = 0$ and $x \in \mathcal{H}_{pp}$.
:::

::: solution exr:ston-harmonic-split
The test `TestHarmonic` in `examples/N12/stone` does this computation. At $t = \frac14$ the relative errors in the discrete norm are, for the Lie and the Strang step,

| $n$ | Lie | Strang |
|---|---|---|
| $50$ | $2.095 \cdot 10^{-3}$ | $2.093 \cdot 10^{-3}$ |
| $100$ | $5.234 \cdot 10^{-4}$ | $5.232 \cdot 10^{-4}$ |
| $200$ | $1.308 \cdot 10^{-4}$ | $1.308 \cdot 10^{-4}$ |
| $400$ | $3.270 \cdot 10^{-5}$ | $3.270 \cdot 10^{-5}$ |
| $800$ | $8.176 \cdot 10^{-6}$ | $8.176 \cdot 10^{-6}$ |

Both errors fall by a factor $4.00$ at each doubling, so both steps have order $2$. At $t = \frac18$, against the reference, the Lie errors are $5.798 \cdot 10^{-2}$, $2.893 \cdot 10^{-2}$, $1.445 \cdot 10^{-2}$, $7.221 \cdot 10^{-3}$ and the Strang errors $3.520 \cdot 10^{-4}$, $8.799 \cdot 10^{-5}$, $2.200 \cdot 10^{-5}$, $5.498 \cdot 10^{-6}$ for $n = 50, 100, 200, 400$: the ratios are $2.00$ and $4.00$, so the Lie step has order $1$ there and the Strang step order $2$. Since the Strang step has order $2$, the reference with $25600$ steps is within about $10^{-9}$ of the exact solution.

By @eq:ston-lie-strang the Lie product is $P^{-1} S^n P$ with $P = e^{-i\tau V/2}$, and its error of order $1$ is $\frac{i\tau}{2} [V, e^{-itH}]$. At $t = \frac14$, $e^{-itH} = -i\Pi$ by @exr:ston-oscillator-period, and $V = 4\pi^2 x^2$ is even, so $V$ commutes with $\Pi$ and this term vanishes. At $t = \frac18$ the eigenvalues give $e^{-i\bar H/8} e_n = e^{-i\pi/4} (-i)^n e_n$, so by @prop:plch-hermite-transform $e^{-i\bar H/8} = e^{-i\pi/4} \mathcal{F}$, which does not commute with $V$. The exact solution there is $e^{-i\pi/4} e^{-\pi x^2 - 2\pi i x}$, the transform of $u(0)$, and the commutator term is of the size of $\tau$.
:::

::: solution exr:ston-exp-unitary
`selfAdjoint.expUnitary` sends an element $a$ of the self-adjoint part of a C*-algebra to $\exp(i a)$, as an element of the unitary group, and `Commute.expUnitary_add` is the law $e^{i(a + b)} = e^{ia} e^{ib}$ for commuting $a$ and $b$. The bounded operators on a Hilbert space form a C*-algebra in Mathlib. For the group law, $s a$ and $t a$ commute since both are multiples of $a$.

```lean
import Mathlib

open Complex NormedSpace

/-- For a bounded self-adjoint operator `a` on a complex Hilbert space, `exp (i a)` is unitary. -/
example {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a : H →L[ℂ] H) (ha : IsSelfAdjoint a) :
    exp (I • a) ∈ unitary (H →L[ℂ] H) :=
  (selfAdjoint.expUnitary ⟨a, ha⟩).prop

/-- The group law `U(s + t) = U(s) U(t)` for `U(t) = exp (i t a)`, with `t a` self-adjoint. -/
example {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a : H →L[ℂ] H) (ha : IsSelfAdjoint a) (s t : ℝ) :
    selfAdjoint.expUnitary ((s + t) • (⟨a, ha⟩ : selfAdjoint (H →L[ℂ] H))) =
      selfAdjoint.expUnitary (s • (⟨a, ha⟩ : selfAdjoint (H →L[ℂ] H))) *
        selfAdjoint.expUnitary (t • (⟨a, ha⟩ : selfAdjoint (H →L[ℂ] H))) := by
  rw [add_smul]
  exact Commute.expUnitary_add (((Commute.refl a).smul_left s).smul_right t)
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
