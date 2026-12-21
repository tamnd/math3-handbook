---
title: Solutions
---

## Check yourself

::: answer chk:refl-examples
1. Let $f = \mathbf{1}_{[0, 1/2]}$. Then $\lVert f \rVert_p = 2^{-1/p}$ and $|f|^{p - 1} \operatorname{sgn} f = f$. So $u_f = 2^{(p - 1)/p} f = 2^{1/q} \mathbf{1}_{[0, 1/2]}$.
2. Here $q = \frac43$, and $\lVert \varphi_g \rVert = \lVert g \rVert_{4/3} = \big( \int_0^1 t^{8/3} \, dt \big)^{3/4} = (\frac{3}{11})^{3/4}$. It is attained at $u_g \in L^4$, the norming function of $g$ as a vector of $L^{4/3}$. Since $q - 1 = \frac13$, it is $u_g = t^{2/3} / (\frac{3}{11})^{1/4}$.
3. A function with $\int |f|^p \, d\mu < \infty$ has $f(a) = 0$, so $L^p(\mu) = \{ 0 \}$. Its dual is $\{ 0 \}$, and $L^q(\mu) = \{ 0 \}$ too. So $g \mapsto \varphi_g$ is an isometry, and there is no contradiction.
:::

::: answer chk:refl-lp-dual
1. $\varphi = \varphi_g$ with $g = 1$ on $[0, \frac12]$ and $g = -2$ on $(\frac12, 1]$. With $q = \frac32$, $\lVert \varphi \rVert = \lVert g \rVert_{3/2} = \big( \frac12 + \frac12 \cdot 2^{3/2} \big)^{2/3} = \big( \frac{1 + 2 \sqrt2}{2} \big)^{2/3}$.
2. It uses that $\mathbf{1}_A \in L^p$ for each $A$, that uniform convergence of the $s_k$ gives convergence in $L^p$, that $\int_{E_n} |g|^q \le n^q \mu(E_n)$ is finite, and that the Radon-Nikodym theorem applies.
3. For $A = [0, x]$, $F(x) = \nu(A) = \int_0^{1/2} \min(t, x) \, dt$. This is $\frac{x}{2} - \frac{x^2}{2}$ for $x \le \frac12$, and $\frac18$ for $x \ge \frac12$. So $g(s) = \frac12 - s$ on $[0, \frac12]$ and $g = 0$ on $(\frac12, 1]$. With $q = \frac32$, $\lVert \varphi \rVert = \big( \int_0^{1/2} (\frac12 - s)^{3/2} \, ds \big)^{2/3} = \big( \frac25 \cdot 2^{-5/2} \big)^{2/3} = \frac{1}{2 \cdot 5^{2/3}} \approx 0.171$.
:::

::: answer chk:refl-l1-dual
1. $a_n(t) = \frac{1}{2n} \to 0$, so $\Lambda(t) = 0$. $a_n(\mathbf{1}_{[0, 1/2]}) = 1$ for $n \ge 2$, so $\Lambda = 1$. $\mathbf{1}_{\mathbb{Q} \cap [0, 1]} = 0$ almost everywhere, so $\Lambda = 0$.
2. The dual of $\ell^p$ is $\ell^q$ for $1 < p < \infty$, and the dual of $\ell^1$ is $\ell^\infty$, as in @thm:bop-dual-ellp and @thm:bop-dual-ell1. The counting measure on $\mathbb{N}$ is $\sigma$-finite.
3. For $n \ge 1/c$, $a_n(f) = a_n(g)$. So $a(f) - a(g)$ has only finitely many terms $\ne 0$, and its $\limsup$ and $\liminf$ are $0$. By @thm:hahn-banach-limit-exists, $L(a(f) - a(g)) = 0$.
:::

::: answer chk:refl-reflexive
1. No. $c_{00}$ is not complete, and a reflexive space is complete. Directly: $c_{00}^*$ is $\ell^1$, and $c_{00}^{**}$ is $\ell^\infty$, as for $c_0$. The sequence $\mathbf{1}$ is not in $J(c_{00})$.
2. $b = e_1 + e_2$, since $\sum_k a_k b_k = a_1 + a_2$. Yes: $b \in c_0$, and it is $J(e_1 + e_2)$.
3. No. The dual $c^*$ is isometric to $\ell^1$ by @exr:bop-dual-c, and it is separable. So the lemma does not apply. The space $c$ is not reflexive by @chk:refl-properties.
:::

::: answer chk:refl-milman-pettis
1. $x = s_n = e_1 + \dots + e_n$. Then $\lVert s_n \rVert_\infty = 1 = \lVert \Phi \rVert$ and $\varphi_{e_i}(s_n) = 1 = \Phi(\varphi_{e_i})$ for $i \le n$.
2. $\delta_X(1) = 0$. For $x = (1, 0)$ and $y = (\frac12, \frac12)$, $\lVert x \rVert_1 = \lVert y \rVert_1 = 1$, $\lVert x - y \rVert_1 = 1$ and $\lVert \frac12 (x + y) \rVert_1 = 1$.
3. It uses that $J(X)$ is closed in $X^{**}$, which holds because $X$ is complete and $J$ keeps norms. The vectors $J x_0$ come within $2 \varepsilon$ of $\Phi$ for each $\varepsilon$, so $\Phi$ lies in the closure of $J(X)$.
:::

::: answer chk:refl-properties
1. No. The space $c_0$ is a closed subspace of $c$, and it is not reflexive. By @thm:refl-subspace, $c$ is not reflexive.
2. No. The vectors $(0, y)$ form a closed subspace isometric to $\ell^1$.
3. By the bounded inverse theorem, $\hat T(x + \ker T) = T x$ is an isomorphism of $X / \ker T$ onto $Y$. The kernel is closed, so $X / \ker T$ is reflexive by @cor:refl-quotient, and $Y$ is reflexive by @prop:refl-isomorphic.
:::

::: answer chk:refl-attain
1. $\lVert \varphi_b \rVert = \lVert b \rVert_2 = \sqrt2$, and the norm is attained at $u = b / \sqrt2$. The proof of @prop:refl-no-nearest gives $z = x_0 - \frac{\varphi_b(x_0)}{\varphi_b(u)} u = e_1 - \frac12 (e_1 + e_2) = (\frac12, -\frac12, 0, \ldots)$, at the distance $\frac{1}{\sqrt2}$.
2. Yes. $|\int_0^1 t f(t) \, dt| \le \int_0^1 t \, dt \, \lVert f \rVert_\infty = \frac12 \lVert f \rVert_\infty$, and $f = 1$ gives $\frac12$.
3. $\varphi(t) = \frac18 - \frac38 = -\frac14$, so the distance is $\frac14$ by @eq:refl-kernel-distance. It is not attained, since $\varphi$ does not attain its norm.
:::

## Exercises

::: solution exr:refl-norming-x
$\lVert f \rVert_3 = (\int_0^1 t^3)^{1/3} = 4^{-1/3}$, so $u_f = t^2 / \lVert f \rVert_3^2 = 4^{2/3} t^2$. Then $\lVert u_f \rVert_{3/2}^{3/2} = 4 \int_0^1 t^3 = 1$ and $\int_0^1 t \cdot 4^{2/3} t^2 = 4^{2/3}/4 = 4^{-1/3}$. In $L^{3/2}$ the exponent is $\frac32 - 1 = \frac12$, so the norming function of $u_f$ is $|u_f|^{1/2} / \lVert u_f \rVert_{3/2}^{1/2} = 4^{1/3} t = f / \lVert f \rVert_3$.
:::

::: solution exr:refl-c-attain
1. $|\psi(x)| \le \sum_k 2^{-k} |x_k| \le \lVert x \rVert_\infty$, and $\mathbf{1} \in c \subseteq \ell^\infty$ gives $\psi(\mathbf{1}) = 1$.
2. On both spaces $\lVert \psi \rVert = 1$ and $\psi(e_1) = \frac12$, so the distance is $\frac12$ by @eq:refl-kernel-distance. Let $z \in \ker \psi$ with $\lVert e_1 - z \rVert_\infty = \frac12$. Then $u = 2 (e_1 - z)$ has $\lVert u \rVert_\infty = 1$ and $\psi(u) = 1$, and this forces $u_k = 1$ for each $k$. So $z = e_1 - \frac12 \mathbf{1} = (\frac12, -\frac12, -\frac12, \ldots)$. In $c$ this is the only nearest point. In $c_0$ there is none, since $\mathbf{1} \notin c_0$.
3. James's theorem says that a space that is not reflexive has some bounded functional that does not attain its norm. It does not say that each functional fails. Part 4 gives such a functional on $c$.
4. $|\chi(x)| \le \lVert x \rVert_\infty + |\lim x| \le 2 \lVert x \rVert_\infty$. Let $x^{(n)}$ be $1$ for $k \le n$ and $-1$ for $k > n$. Then $\chi(x^{(n)}) = (1 - 2^{-n}) - 2^{-n} + 1 = 2 - 2^{1 - n} \to 2$. If $\lVert x \rVert_\infty \le 1$ and $\chi(x) = 2$, then $\psi(x) = 1$ and $\lim x = -1$. But $\psi(x) = 1$ forces $x_k = 1$ for each $k$.
:::

::: solution exr:refl-finite-dim
Let $e_1, \dots, e_n$ be a basis of $X$. Each linear functional on $X$ is bounded (@cor:nsp-finite-dim), so $X^*$ is the algebraic dual, with the dual basis $e_1^*, \dots, e_n^*$. So $\dim X^* = n$, and in the same way $\dim X^{**} = n$. The map $J$ is linear and keeps norms (@prop:hahn-bidual-isometry), so it is one to one. A one-to-one linear map between spaces of the same finite dimension is onto.
:::

::: solution exr:refl-l1-not-attained
1. $\lVert \varphi \rVert = \lVert t \rVert_\infty = 1$ by @prop:refl-holder-norm. Suppose $\lVert f \rVert_1 \le 1$ and $\varphi(f) = 1$. Then $\int (1 - t) |f| = \int |f| - \int t |f| \le 1 - \varphi(f) = 0$. So $f = 0$ almost everywhere, and $\varphi(f) = 0$, a contradiction.
2. $\lVert \varphi \rVert = \lVert t \rVert_q = (q + 1)^{-1/q}$. By @prop:refl-holder-norm, the maximum is at the norming function of $g(t) = t$ as a vector of $L^q$, $f = t^{q - 1} / \lVert t \rVert_q^{q - 1} = (q + 1)^{(q - 1)/q} t^{q - 1}$.
:::

::: solution exr:refl-functional-norms
On $L^1$: $\lVert w \rVert_\infty = 1$, and the norm is not attained, as in @exr:refl-l1-not-attained, since $|w| < 1$ on $(0, 1)$. On $L^2$: $\lVert w \rVert_2 = 1/\sqrt2$, attained at $\sqrt2 \cos(\pi t)$. On $L^\infty$: $\lVert w \rVert_1 = \int_0^1 |\cos(\pi t)| \, dt = 2/\pi$, attained at $\operatorname{sgn} w$, which is $1$ on $[0, \frac12)$ and $-1$ on $(\frac12, 1]$. On $C[0, 1]$: the norm is $2/\pi$ again, by part 2 of @exr:bop-riesz-1909. It is not attained: $\int f w = \int |w|$ with $|f| \le 1$ forces $f = \operatorname{sgn} w$ where $w \ne 0$, and this jumps at $\frac12$. So $\varphi$ attains its norm on $L^2$ and on $L^\infty$.
:::

::: solution exr:refl-half-line
1. Here $\varphi = \varphi_g$ with $g(t) = e^{-t}$, and the Lebesgue measure on $(0, \infty)$ is $\sigma$-finite. By @prop:refl-holder-norm, $\lVert \varphi \rVert = \lVert g \rVert_q = \big( \int_0^\infty e^{-q t} \, dt \big)^{1/q} = q^{-1/q}$. The norm is attained at $u_g = e^{-(q - 1) t} / \lVert g \rVert_q^{q - 1} = q^{(q - 1)/q} e^{-(q - 1) t}$.
2. On $L^1$ the norm is $\lVert g \rVert_\infty = 1$. It is not attained: $\varphi(f) = 1$ with $\lVert f \rVert_1 \le 1$ gives $\int (1 - e^{-t}) |f| \le 0$, so $f = 0$. On $L^\infty$ the norm is $\lVert g \rVert_1 = 1$, attained at $f = 1$.
:::

::: solution exr:refl-bidual-c
1. The map $a \mapsto f_a$ is an isometric isomorphism of $\ell^1(\mathbb{N}_0)$ onto $c^*$. By @thm:bop-dual-ell1, on the index set $\mathbb{N}_0$, each functional on $\ell^1(\mathbb{N}_0)$ is $a \mapsto \sum_{k \ge 0} a_k b_k$ for one $b \in \ell^\infty(\mathbb{N}_0)$, with the norm $\lVert b \rVert_\infty$. Composing the two maps gives the claim.
2. $(J x)(f_a) = f_a(x) = a_0 \lim x + \sum_{k \ge 1} a_k x_k$. So $b_0 = \lim x$ and $b_k = x_k$ for $k \ge 1$.
3. By part 2, each $J x$ has $b_k = x_k \to \lim x = b_0$. Conversely, if $b_k \to b_0$, then $x = (b_1, b_2, \ldots) \in c$ has $J x = b$. The sequence $b = (0, 1, 1, \ldots)$ has $b_k \to 1 \ne 0$, so it is outside $J(c)$. It gives the functional $f_a \mapsto \sum_{k \ge 1} a_k$. So $c$ is not reflexive.
4. Each $a \in \ell^1$ acts on $c_0$ by $z \mapsto \sum_{k \ge 1} a_k z_k$. Then $(T^* a)(x) = a_1 \lim x + \sum_{k \ge 1} a_{k + 1} (x_k - \lim x)$, so $T^* a = f_{a'}$ with $a'_0 = a_1 - \sum_{k \ge 2} a_k$ and $a'_k = a_{k + 1}$ for $k \ge 1$. For $b \in \ell^\infty(\mathbb{N}_0)$,
$$ (T^{**} b)(a) = \sum_{k \ge 0} a'_k b_k = a_1 b_0 + \sum_{k \ge 2} a_k (b_{k - 1} - b_0) . $$
So $T^{**} b = (b_0, b_1 - b_0, b_2 - b_0, \ldots)$, the formula of $T$ with $b_0$ in place of $\lim x$. It is onto $\ell^\infty$, with the inverse $z \mapsto (z_1, z_2 + z_1, z_3 + z_1, \ldots)$. By part 3, $b \in J(c)$ exactly when $b_k \to b_0$, that is, when $T^{**} b \in c_0$. So $T^{**}$ maps $J(c)$ onto $c_0$, and the rest of $c^{**}$ onto $\ell^\infty \setminus c_0$. This set is not empty, so $J(c) \ne c^{**}$.
5. Let $\beta \in J(c)$, so $\beta_k \to \beta_0$. Then $\lVert b - \beta \rVert_\infty \ge \max \big( |\beta_0|, \lim_k |1 - \beta_k| \big) = \max(|\beta_0|, |1 - \beta_0|) \ge \frac12$, and $\beta = \frac12 \mathbf{1}$ gives $\frac12$. By part 4, $T^{**} b = (0, 1, 1, \ldots)$. Each $z \in c_0$ has $\lVert T^{**} b - z \rVert_\infty \ge \lim_k |1 - z_k| = 1$, and $z = 0$ gives $1$. The same argument gives the distance $1$ from $\mathbf{1}$ to $c_0$. Since $T^{**}$ maps $J(c)$ onto $c_0$, $1 = \operatorname{dist}(T^{**} b, c_0) \le \lVert T^{**} \rVert \operatorname{dist}(b, J(c)) = \frac12 \lVert T^{**} \rVert$. So $T^{**}$ doubles this distance, and $\lVert T^{**} \rVert \ge 2$.
:::

::: solution exr:refl-l1-dual
1. Each $\mathbf{1}_A$ lies in $L^1$, and $\nu$ is additive since $\varphi$ is linear. For disjoint $A_k$ with the union $A$ and $B_n = A_1 \cup \dots \cup A_n$, $\lVert \mathbf{1}_A - \mathbf{1}_{B_n} \rVert_1 = m(A \setminus B_n) \to 0$, so $\nu(B_n) \to \nu(A)$. If $m(A) = 0$, then $\mathbf{1}_A = 0$ in $L^1$ and $\nu(A) = 0$. The Radon-Nikodym theorem (@thm:radn-radon-nikodym) gives $g$.
2. Let $c > \lVert \varphi \rVert$, and suppose $B = \{ |g| > c \}$ has $m(B) > 0$. The function $f = m(B)^{-1} \mathbf{1}_B \operatorname{sgn} g$ has $\lVert f \rVert_1 = 1$. Part 1 and linearity give $\varphi(f) = m(B)^{-1} \int_B |g| > c$, which is impossible.
3. By part 1 and linearity, $\varphi(s) = \int s g$ for each simple $s$. Both $\varphi$ and $\varphi_g$ are bounded, by part 2 and Hölder's inequality, and the simple functions are dense in $L^1$ (@thm:lsp-dense). So $\varphi = \varphi_g$. Part 2 gives $\lVert g \rVert_\infty \le \lVert \varphi \rVert$, and Hölder's inequality gives $\lVert \varphi \rVert \le \lVert g \rVert_\infty$.
4. A Borel function $f$ with $\int |f| \, d\mu = \sum_t |f(t)| < \infty$ is $\ne 0$ at countably many points only. So the sum converges absolutely, and $|\varphi(f)| \le \sum_t |f(t)| = \lVert f \rVert_1$. The only $\mu$-null set is $\varnothing$, so $L^\infty(\mu)$ is the space of the bounded Borel functions. If $\varphi = \varphi_g$, then $g(t) = \varphi_g(\mathbf{1}_{\{t\}}) = \varphi(\mathbf{1}_{\{t\}}) = \mathbf{1}_N(t)$ for each $t$. So $g = \mathbf{1}_N$, which is not a Borel function, a contradiction.
:::

::: solution exr:refl-subspace
1. The restriction $f \mapsto f|_M$ is linear from $X^*$ to $M^*$, with $\lVert f|_M \rVert \le \lVert f \rVert$. So $|\tilde\Phi(f)| \le \lVert \Phi \rVert \lVert f \rVert$. Since $X$ is reflexive, $\tilde\Phi = J x$.
2. If $x \notin M$, then $\operatorname{dist}(x, M) > 0$ since $M$ is closed, and @prop:hahn-distance gives $f \in M^0$ with $f(x) > 0$. But $f|_M = 0$, so $f(x) = \tilde\Phi(f) = \Phi(0) = 0$.
3. Let $h \in M^*$, and let $f \in X^*$ extend $h$ (@thm:hahn-norming). Then $\Phi(h) = \Phi(f|_M) = \tilde\Phi(f) = f(x) = h(x)$, since $x \in M$. So $\Phi = J_M x$.
:::

::: solution exr:refl-ell1-explicit
1. The triangle inequality and $\lVert \varphi_x \rVert = \lVert x \rVert_1$ give $\le$. Let $\eta > 0$. Choose $n$ with $\sum_{k > n} |x_k| < \eta$, and $b$ with $\lVert b \rVert_\infty \le 1$ and $\Psi(b) > \lVert \Psi \rVert - \eta$. Let $b'_k = \operatorname{sgn} x_k$ for $k \le n$ and $b'_k = b_k$ for $k > n$. Then $\lVert b' \rVert_\infty \le 1$, and $b' - b$ has finitely many terms $\ne 0$, so $\Psi(b') = \Psi(b)$. Also $\varphi_x(b') \ge \sum_{k \le n} |x_k| - \sum_{k > n} |x_k| \ge \lVert x \rVert_1 - 2 \eta$. So $\Phi(b') \ge \lVert x \rVert_1 + \lVert \Psi \rVert - 3 \eta$.
2. For $y \in \ell^1$, $\Phi - J y = \varphi_{x - y} + \Psi$ is the decomposition of $\Phi - J y$. By part 1, $\lVert \Phi - J y \rVert = \lVert x - y \rVert_1 + \lVert \Psi \rVert$. This is at least $\lVert \Psi \rVert$, with equality exactly when $y = x$.
3. $\Phi(e_k) = 0$ by @thm:hahn-banach-limit-exists, since $e_k \to 0$. So $x = 0$ and $\Psi = \Phi$. Since $|\Phi(b)| \le \lVert b \rVert_\infty$ and $\Phi(\mathbf{1}) = 1$, $\lVert \Phi - J x \rVert = \lVert \Phi \rVert = 1$, and by part 2 the distance from $\Phi$ to $J(\ell^1)$ is $1$. So $\Phi \notin J(\ell^1)$, and $\ell^1$ is not reflexive.
4. $\lambda(A) = \sum_{k \in A} x_k + \Psi(\mathbf{1}_A)$. The first term is countably additive, since $x \in \ell^1$. So $\lambda$ is countably additive exactly when $\lambda_\Psi(A) = \Psi(\mathbf{1}_A)$ is. If $\Psi = 0$, it is. Let $\Psi \ne 0$. The sequences with finitely many values are dense in $\ell^\infty$, so $\lambda_\Psi(A) \ne 0$ for some $A$. But $\lambda_\Psi(\{ k \}) = \Psi(e_k) = 0$ for each $k$. If $\lambda_\Psi$ were countably additive, then $\lambda_\Psi(A) = \sum_{k \in A} \lambda_\Psi(\{ k \}) = 0$.
:::

::: solution exr:refl-compute
1. With $K = 720$ angles, `Modulus` gave $0.00524$, $0.04354$, $0.16694$ for $p = 3$ and $0.00098$, $0.01601$, $0.09072$ for $p = 4$. For $p = 4$, the values at $\varepsilon = \frac12$ and $\varepsilon = 1$ are the numbers of @chk:bsp-convexity and @ex:bsp-delta-numbers. The formula gives the same numbers within $2 \cdot 10^{-5}$. For $p \ge 2$ the bound from the proof of @prop:bsp-clarkson is the modulus of the plane.
2. For $p = \frac32$ the program gave $0.01588$, $0.06712$, $0.17378$, and the bound with $q = 3$ is $0.00524$, $0.04353$, $0.16694$. The modulus is larger, and the bound is not sharp for $p < 2$.
3. The program gave $\delta_X(1) \approx 0.0132$, $0.00131$ and $0.000131$. The modulus tends to $0$ as $p \to 1$, about like $0.13 (p - 1)$. For $\ell^1$ in the plane, $\delta_X(1) = 0$ by @chk:refl-milman-pettis.
:::

::: solution exr:refl-lean
In Mathlib, `NormedSpace.inclusionInDoubleDualLi` is the canonical embedding as a linear isometry. Its proof that the norm is kept uses `exists_dual_vector''`, a norming functional as in @thm:hahn-norming. A linear isometry is one to one.

```lean
import Mathlib.Analysis.Normed.Module.DoubleDual

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

example (x : E) : ‖NormedSpace.inclusionInDoubleDual ℝ E x‖ = ‖x‖ :=
  (NormedSpace.inclusionInDoubleDualLi (E := E) ℝ).norm_map x

example : Function.Injective (NormedSpace.inclusionInDoubleDual ℝ E) :=
  (NormedSpace.inclusionInDoubleDualLi (E := E) ℝ).injective
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:refl-hexagon
1. The side from $(1, 0)$ to $(\frac12, \frac{\sqrt3}{2})$ is the vector $(-\frac12, \frac{\sqrt3}{2})$, which is a corner of the hexagon. So its norm is $1$, and the other sides follow by symmetry.
2. For $\varepsilon \le 1$ let $x = (1, 0)$ and $y = x + \varepsilon (-\frac12, \frac{\sqrt3}{2})$. Both lie on one side, and so does their midpoint. So $\lVert \frac12 (x + y) \rVert_H = 1$ and $\delta_X(\varepsilon) = 0$. Let $\varepsilon > 1$. The pairs $(x, y)$ of the unit ball with $\lVert x - y \rVert_H \ge \varepsilon$ form a compact set, so the infimum is attained. If it were $0$, then $\lVert x + y \rVert_H = 2$, and a norming functional $f$ of $\frac12 (x + y)$ has $f(x) = f(y) = 1$. So the segment from $x$ to $y$ lies in the line $f = 1$ and on the boundary of the hexagon, so in one side. Then $\lVert x - y \rVert_H \le 1$, a contradiction.
3. The norm $\lVert v \rVert_H$ is the largest inner product of $v$ with the six vectors of the length $\frac{2}{\sqrt3}$ at the angles $30^\circ, 90^\circ, \dots, 330^\circ$, the outer normals of the sides. For $x - y = (\frac32, \frac{\sqrt3}{2})$ the largest is at $30^\circ$, and it is $2$. For $\frac12 (x + y) = (\frac14, -\frac{\sqrt3}{4})$ it is $\frac12$. So $\delta_X(2) \le \frac12$. In a strictly convex space, $\lVert x \rVert, \lVert y \rVert \le 1$ and $\lVert x - y \rVert = 2$ force $y = -x$, so the midpoint is $0$, and $\delta_X(2) = 1$. The hexagon is not strictly convex.
4. The space is reflexive, since its dimension is finite (@exr:refl-finite-dim). It is not uniformly convex, by part 2.
:::

::: solution exr:refl-product
1. Let $h_{(f, g)}(x, y) = f(x) + g(y)$. Then $|h_{(f, g)}(x, y)| \le \max(\lVert f \rVert, \lVert g \rVert) (\lVert x \rVert + \lVert y \rVert)$. The vectors $(x, 0)$ and $(0, y)$ show that $\lVert h_{(f, g)} \rVert \ge \lVert f \rVert$ and $\ge \lVert g \rVert$. Each $h \in (X \times Y)^*$ is $h_{(f, g)}$ with $f(x) = h(x, 0)$ and $g(y) = h(0, y)$.
2. Let $\Phi \in (X \times Y)^{**}$. By part 1, $f \mapsto \Phi(h_{(f, 0)})$ is a bounded functional on $X^*$, so it is $J x$ for some $x \in X$. In the same way $g \mapsto \Phi(h_{(0, g)})$ is $J y$. Then $\Phi(h_{(f, g)}) = f(x) + g(y) = h_{(f, g)}(x, y)$, so $\Phi$ is the image of $(x, y)$ under the canonical embedding.
3. $L^2[0, 1]$ and $\ell^3$ are reflexive (@prop:refl-ellp), so their product is reflexive by part 2. In $\ell^2 \times c_0$ the vectors $(0, y)$ form a closed subspace isometric to $c_0$. By @thm:refl-not-reflexive, @prop:refl-isomorphic and @thm:refl-subspace, $\ell^2 \times c_0$ is not reflexive.
:::

::: solution exr:refl-kernel-l1
By @exr:refl-l1-not-attained, $\lVert \varphi \rVert = 1$, and $\varphi$ does not attain its norm. Since $\varphi(x_0) = \frac12$, @eq:refl-kernel-distance gives the distance $\frac12$, and by @prop:refl-no-nearest no point of $\ker \varphi$ attains it. Let $u_n = n \mathbf{1}_{[1 - 1/n, 1]}$, with $\lVert u_n \rVert_1 = 1$ and $\varphi(u_n) = 1 - \frac{1}{2n}$. As in the proof of @prop:refl-no-nearest, $f_n = x_0 - c_n u_n$ with $c_n = \varphi(x_0) / \varphi(u_n) = \frac{n}{2n - 1}$ lies in $\ker \varphi$, and $\lVert x_0 - f_n \rVert_1 = c_n \to \frac12$.
:::

::: solution exr:refl-lp-dual-convex
1. $\varphi \big( \frac12 (f_n + f_m) \big) \to 1$ as $n, m \to \infty$, and $\lVert \frac12 (f_n + f_m) \rVert_p \ge \varphi \big( \frac12 (f_n + f_m) \big)$. If $\lVert f_n - f_m \rVert_p \ge \varepsilon$ for some large $n, m$, then $\lVert \frac12 (f_n + f_m) \rVert_p \le 1 - \delta(\varepsilon)$, with $\delta(\varepsilon) > 0$ by @prop:bsp-clarkson. So $(f_n)$ is a Cauchy sequence. Its limit $f$ has $\lVert f \rVert_p \le 1$ and $\varphi(f) = 1$, so $\lVert f \rVert_p = 1$.
2. For real $a, b$, the derivative of $t \mapsto |a + t b|^p$ is $p |a + t b|^{p - 1} \operatorname{sgn}(a + t b) \, b$. For $|t| \le 1$ it is at most $p (|a| + |b|)^{p - 1} |b|$ in absolute value. The function $(|f| + |h|)^{p - 1} |h|$ is integrable by Hölder's inequality, since $(|f| + |h|)^{p - 1} \in L^q$. By the mean value theorem and dominated convergence, the difference quotients of $\int |f + t h|^p$ converge to $p \int |f|^{p - 1} \operatorname{sgn} f \, h$.
3. Let $G(t) = \lVert f + t h \rVert_p$. By part 2 and $G(0) = 1$, $G'(0) = \int |f|^{p - 1} \operatorname{sgn} f \, h = \int u_f h$. The function $G(t) - 1 - t \varphi(h)$ is $\ge 0$ and is $0$ at $t = 0$. So its derivative there is $0$, and $\varphi(h) = \int u_f h$. For $\varphi \ne 0$ of any norm, apply this to $\varphi / \lVert \varphi \rVert$. The argument uses no $\sigma$-finiteness.
:::

::: solution exr:refl-helly
1. With $x$ as in condition 1, $|\sum_i a_i c_i| = |(\sum_i a_i f_i)(x)| \le (M + \eta) \lVert \sum_i a_i f_i \rVert$. Let $\eta \to 0$.
2. The map $T$ is onto $\mathbb{R}^n$: otherwise some $a \ne 0$ is orthogonal to $T(X)$, and then $\sum_i a_i f_i = 0$. Choose $x_j$ with $T x_j = e_j$. The set $U$ is convex. If $x$ is in the open ball, so is $x + \sum_j t_j x_j$ for small $t$, and $T$ maps it to $T x + t$. So $U$ is open. If $c \notin U$, then @thm:hahn-separation-open in $\mathbb{R}^n$ gives $a \ne 0$ with $\sum_i a_i u_i < \sum_i a_i c_i$ for $u \in U$. The supremum of the left side over $U$ is $(M + \eta) \lVert \sum_i a_i f_i \rVert$. With condition 2, $(M + \eta) \lVert \sum_i a_i f_i \rVert \le M \lVert \sum_i a_i f_i \rVert$, so $\sum_i a_i f_i = 0$, and $a = 0$ by independence. So $c \in U$.
3. If all $f_i = 0$, condition 2 gives $c = 0$, and $x = 0$ works. Otherwise choose a maximal independent subfamily $f_{i_1}, \dots, f_{i_r}$, and write $f_j = \sum_l \lambda_{j l} f_{i_l}$. Condition 2 with $a = e_j - \sum_l \lambda_{j l} e_{i_l}$ gives $c_j = \sum_l \lambda_{j l} c_{i_l}$. The vector $x$ of part 2 for the subfamily then has $f_j(x) = c_j$ for each $j$.
:::

::: solution exr:refl-milman-pettis-seq
1. Let $\varepsilon > 0$ and $\delta = \delta_X(\varepsilon) > 0$. For $m \ge n$ we have $f_n(x_m) = \Phi(f_n) = f_n(x_n)$, so $\lVert \frac12 (x_n + x_m) \rVert \ge \Phi(f_n)$. The vectors $u = x_n / (1 + \frac1n)$ and $v = x_m / (1 + \frac1n)$ lie in the unit ball, and $\lVert \frac12 (u + v) \rVert \ge \Phi(f_n) / (1 + \frac1n)$. For large $n$ this is $> 1 - \delta$, so $\lVert u - v \rVert < \varepsilon$ and $\lVert x_n - x_m \rVert < 2 \varepsilon$.
2. Now $f_n(y_n) = \Phi(f_n) = f_n(x_n)$, so $\lVert \frac12 (x_n + y_n) \rVert \ge \Phi(f_n)$. The argument of part 1 gives $\lVert x_n - y_n \rVert < 2 \varepsilon$ for large $n$. Hence $y_n \to x$, and $f(x) = \lim_n f(y_n) = \Phi(f)$. Since $f$ was arbitrary, $\Phi = J x$. A $\Phi \ne 0$ of any norm is $\lVert \Phi \rVert$ times one of the norm $1$, so $J$ is onto.
:::

::: solution exr:refl-strict-not-enough
1. Let $N(x) = (\sum_k 2^{-k} x_k^2)^{1/2}$. It is the norm of a weighted inner product, and $N(x) \le (\sum_k 2^{-k})^{1/2} \lVert x \rVert_\infty = \lVert x \rVert_\infty$. So $|||\cdot|||$ is a norm, with the two bounds.
2. Let $|||x||| = |||y||| = 1$ and $|||x + y||| = 2$. Both triangle inequalities, for $\lVert \cdot \rVert_\infty$ and for $N$, must be equalities. For $N$, equality in the Cauchy-Schwarz inequality gives $y = \lambda x$ with $\lambda \ge 0$, since $x \ne 0$. Then $|||y||| = \lambda |||x|||$ gives $\lambda = 1$, so $x = y$.
3. By part 1 the identity is an isomorphism of $(c_0, \lVert \cdot \rVert_\infty)$ onto $(c_0, |||\cdot|||)$. By @thm:refl-not-reflexive and @prop:refl-isomorphic, the new space is not reflexive. By @thm:refl-milman-pettis, it is not uniformly convex.
:::

::: solution exr:refl-linfty-dual-hb
1. The constant $\frac12$ is at the distance $\frac12$. Let $f$ be continuous, let $v = f(\frac12)$, and let $\eta > 0$. By continuity, $|1 - f| > |1 - v| - \eta$ on an interval to the left of $\frac12$, and $|f| > |v| - \eta$ on an interval to the right. Both intervals have positive measure. So $\lVert \mathbf{1}_{[0, 1/2]} - f \rVert_\infty \ge \max(|1 - v|, |v|) - \eta \ge \frac12 - \eta$.
2. By @prop:hahn-distance there is a $\Theta \in L^\infty[0, 1]^*$ with $\Theta = 0$ on $C[0, 1]$, $\lVert \Theta \rVert \le 1$ and $\Theta(\mathbf{1}_{[0, 1/2]}) = \frac12$.
3. Suppose $\Theta = \varphi_h$. Then $\int f h = 0$ for each continuous $f$. Each $\mathbf{1}_{[a, b]}$ is the limit at each point of continuous functions $f_n$ with $|f_n| \le 1$. By dominated convergence $\int_a^b h = 0$. So $\int_0^x h = 0$ for each $x$, and $h = 0$ almost everywhere by @thm:ldiff-ftc. Then $\varphi_h(\mathbf{1}_{[0, 1/2]}) = 0 \ne \frac12$.
4. $\lVert \Lambda - \varphi_h \rVert \le \lVert \Lambda \rVert + \lVert \varphi_h \rVert = 1 + \lVert h \rVert_1$, by @prop:refl-linfty-dual and @prop:refl-holder-norm. Let $\eta > 0$, and choose $c \in (0, 1)$ with $\int_0^c |h| < \eta$, by dominated convergence. Let $f = \mathbf{1}_{[0, c]} - \mathbf{1}_{(c, 1]} \operatorname{sgn} h$, with $\lVert f \rVert_\infty \le 1$. For $n > 1/c$, $a_n(f) = 1$, so $\Lambda(f) = 1$. Also $\int f h = \int_0^c h - \int_c^1 |h| \le 2 \eta - \lVert h \rVert_1$. So $(\Lambda - \varphi_h)(f) \ge 1 + \lVert h \rVert_1 - 2 \eta$. The distance from $\Lambda$ to the image of $L^1$ is $1$, attained only at $h = 0$. This proves the second claim of @prop:refl-linfty-dual again.
:::

::: solution exr:refl-small-p
1. $\varphi$ is continuous at $0$ and $\varphi(0) = 0$. So some $r > 0$ has $|\varphi(f)| < 1$ whenever $d(f) = d(f - 0) < r$.
2. The function $x \mapsto \int_0^x |f|^p$ is continuous, by dominated convergence, and it goes from $0$ to $d(f)$. So such an $s$ exists. Since $\varphi(f \mathbf{1}_{[0, s]}) + \varphi(f \mathbf{1}_{(s, 1]}) = 1$, one of the two terms is at least $\frac12$, and twice this half is $f_1$. Its value is $d(2 f \mathbf{1}_A) = 2^p \cdot \frac12 d(f) = 2^{p - 1} d(f)$.
3. Suppose $\varphi \ne 0$, and choose $f$ with $\varphi(f) = 1$. Apply part 2 to $f_k / \varphi(f_k)$ again and again. Since $\varphi(f_k) \ge 1$, dividing by it does not increase $d$, so $\varphi(f_k) \ge 1$ and $d(f_k) \le 2^{k (p - 1)} d(f)$. As $p < 1$, $d(f_k) < r$ for large $k$, against part 1. A norm would have $\lVert 2 f \rVert = 2 \lVert f \rVert$, but $d(2 f) = 2^p d(f)$. Also, a normed space $\ne \{ 0 \}$ has functionals $\ne 0$ by @thm:hahn-norming.
:::

::: solution exr:refl-riesz1910
1. Let $c_i = |\Delta F_i|^{q - 1} \operatorname{sgn}(\Delta F_i) / (\Delta x_i)^{q - 1}$ and $f = \sum_i c_i \mathbf{1}_{(x_{i - 1}, x_i]}$. Since $\mathbf{1}_{(x_{i - 1}, x_i]} = \mathbf{1}_{[0, x_i]} - \mathbf{1}_{[0, x_{i - 1}]}$ almost everywhere, $\varphi(f) = \sum_i c_i \Delta F_i = S$, the sum on the left. With $(q - 1) p = q$, $\lVert f \rVert_p^p = \sum_i |c_i|^p \Delta x_i = S$. So $S \le \lVert \varphi \rVert S^{1/p}$, and $S^{1/q} \le \lVert \varphi \rVert$.
2. Let $(a_j, b_j)$ be disjoint intervals in $[0, 1]$. Add the gaps to get a partition. Part 1 bounds the sum over the chosen intervals, since the other terms are $\ge 0$. With $q/p = q - 1$, Hölder's inequality gives
$$ \sum_j |\Delta F_j| = \sum_j \frac{|\Delta F_j|}{(\Delta x_j)^{1/p}} (\Delta x_j)^{1/p} \le \lVert \varphi \rVert \Big( \sum_j (b_j - a_j) \Big)^{1/p} . $$
So $F$ is absolutely continuous.
3. $F(0) = \varphi(0) = 0$, so $F(x) = \int_0^x g$ by @thm:ldiff-ftc. On the dyadic partition of the level $n$, let $D_n$ be the step function equal to $\Delta F_i / \Delta x_i$, the mean of $g$ over the interval. At a Lebesgue point $x$ of $g$, the dyadic interval $I \ni x$ of the length $2^{-n}$ lies in $B(x, 2^{-n})$, so $|D_n(x) - g(x)|$ is at most twice the mean of $|g - g(x)|$ over this ball. So $D_n \to g$ almost everywhere. By part 1, $\int |D_n|^q \le \lVert \varphi \rVert^q$, and Fatou's lemma gives $\int |g|^q \le \lVert \varphi \rVert^q$.
4. $\varphi(\mathbf{1}_{[0, x]}) = F(x) = \int \mathbf{1}_{[0, x]} g$, so $\varphi = \varphi_g$ on the step functions. Both are bounded on $L^p$, and the step functions are dense (@thm:lsp-dense). So $\varphi = \varphi_g$.
:::

::: solution exr:refl-james1951
1. For a fixed chain, $x \mapsto (x_{k_i} - x_{k_{i + 1}})_i$ is linear into $\mathbb{R}^{n - 1}$, and the Euclidean norm of its value is a seminorm. A supremum of seminorms is a seminorm. If $\lVert x \rVert = 0$, all $x_k$ are equal, and $x = 0$ since $x_k \to 0$. The chain $k < m$ gives $|x_k - x_m| \le \lVert x \rVert$, and $m \to \infty$ gives $|x_k| \le \lVert x \rVert$. Each index appears in at most two squares, and $(s - t)^2 \le 2 s^2 + 2 t^2$. So the sum is at most $4 \lVert x \rVert_2^2$.
2. Along a chain, $(s_n)_{k_i} - (s_n)_{k_{i + 1}}$ is $\ne 0$ only where the chain passes from $k_i \le n$ to $k_{i + 1} > n$, at most once, and then it is $1$. The chain $(n, n + 1)$ gives $1$. For $s_m - s_n = e_{n + 1} + \dots + e_m$ there are at most two such steps, and the chain $(n, n + 1, m + 1)$ has two.
3. $\Phi$ is linear, and $|f(s_n)| \le \lVert f \rVert$ by part 2, so $\lVert \Phi \rVert \le 1$. The coordinate functional $y \mapsto y_k$ is bounded by part 1. If $\Phi = J x$, then $x_k = \lim_n (s_n)_k = 1$ for each $k$, and $x$ is not a null sequence.
4. By part 2, $\lVert s_m - s_n \rVert = \sqrt2$ for $m \ne n$. So no subsequence is a Cauchy sequence.
:::
