---
title: The dual of $L^p$ for $1 < p < \infty$
---

N3 stated that $L^1[a, b]$ is complete (@thm:leb-l1-complete), and N6 proved it for all the spaces $L^p(\mu)$. This section finds their duals. N6 did one case in @exr:lsp-riesz-dual: for $1 < p \le 2$ on $[0, 1]$, the functionals come from $L^2$ through the Riesz-Fréchet theorem, as in Riesz's paper of 1910 [@riesz1910]. Here we use the Radon-Nikodym theorem, for all $p$ and all measures.

::: theorem thm:refl-lp-dual (The dual of $L^p$)
Let $\mu$ be a measure, and let $1 < p < \infty$. For each $\varphi \in L^p(\mu)^*$ there is exactly one $g \in L^q(\mu)$ with $\varphi = \varphi_g$, and $\lVert g \rVert_q = \lVert \varphi \rVert$. So $g \mapsto \varphi_g$ is an isometric isomorphism of $L^q(\mu)$ onto $L^p(\mu)^*$.
:::

::: lean thm:refl-lp-dual
:::

The idea is to evaluate $\varphi$ on indicators. The set function $\nu(A) = \varphi(\mathbf{1}_A)$ is a signed measure, and its density with respect to $\mu$ is the function $g$. @ex:refl-volterra-density follows these steps for one functional.

::: proof
By @prop:refl-holder-norm, $g \mapsto \varphi_g$ keeps norms, so $g$ is unique if it exists. We find $g$ in three steps.

*Step 1: $\mu$ is finite.* Then $\mathbf{1}_A \in L^p$ for each $A \in \mathcal{A}$, and we let $\nu(A) = \varphi(\mathbf{1}_A)$. Since $\varphi$ is linear, $\nu$ is finitely additive and $\nu(\varnothing) = 0$. Let $A$ be the union of the disjoint sets $A_1, A_2, \ldots$, and let $B_n = A_1 \cup \dots \cup A_n$. Then
$$ \lVert \mathbf{1}_A - \mathbf{1}_{B_n} \rVert_p = \mu(A \setminus B_n)^{1/p} \to 0 , $$
since $p < \infty$. So $\nu(B_n) \to \nu(A)$. The sets $A_k$ have the union $A$ in each order, so the series $\sum_k \nu(A_k)$ converges to $\nu(A)$ in each order. A series of real numbers that converges in each order converges absolutely, by Riemann's rearrangement theorem. So $\nu$ is a signed measure. If $\mu(A) = 0$, then $\mathbf{1}_A = 0$ in $L^p$, so $\nu(A) = 0$, and $\nu \ll \mu$. By @thm:radn-radon-nikodym there is an integrable $g$ with $\varphi(\mathbf{1}_A) = \int_A g \, d\mu$ for each $A$. By linearity, $\varphi(s) = \int s g \, d\mu$ for each simple function $s$.

Let $f$ be bounded and measurable. There are simple functions $s_k$ with $|s_k| \le |f|$ that converge to $f$ uniformly. Since $\mu$ is finite, $s_k \to f$ in $L^p$, so $\varphi(s_k) \to \varphi(f)$. Also $\int s_k g \to \int f g$ by dominated convergence, with the bound $\lVert f \rVert_\infty |g|$. So $\varphi(f) = \int f g \, d\mu$ for each bounded $f$.

Now we show $g \in L^q$. Let $E_n = \{ |g| \le n \}$ and $f_n = |g|^{q - 1} \operatorname{sgn} g \, \mathbf{1}_{E_n}$, a bounded function. Since $(q - 1) p = q$,
$$ \int_{E_n} |g|^q \, d\mu = \varphi(f_n) \le \lVert \varphi \rVert \lVert f_n \rVert_p = \lVert \varphi \rVert \Big( \int_{E_n} |g|^q \, d\mu \Big)^{1/p} . $$
The integral on the left is finite. We divide by its power $1/p$ and get $\big( \int_{E_n} |g|^q \big)^{1/q} \le \lVert \varphi \rVert$. By monotone convergence $\lVert g \rVert_q \le \lVert \varphi \rVert$. The functionals $\varphi$ and $\varphi_g$ are bounded, and they agree on the simple functions. These are dense in $L^p$ by @thm:lsp-dense, so $\varphi = \varphi_g$.

*Step 2: $\mu$ is $\sigma$-finite.* Let $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ be sets of finite measure with the union $\Omega$. The functions of $L^p$ that vanish outside $\Omega_n$ form a copy of $L^p(\Omega_n)$. Step 1 gives a $g_n$ on $\Omega_n$ with $\varphi(f) = \int f g_n$ for these $f$, and $\lVert g_n \rVert_q \le \lVert \varphi \rVert$. By the uniqueness, $g_{n + 1} = g_n$ almost everywhere on $\Omega_n$. So there is one $g$ with $g = g_n$ on each $\Omega_n$, and $\lVert g \rVert_q \le \lVert \varphi \rVert$ by monotone convergence. For $f \in L^p$, $f \mathbf{1}_{\Omega_n} \to f$ in $L^p$ by dominated convergence. So $\varphi(f) = \lim \int_{\Omega_n} f g = \int f g$.

*Step 3: $\mu$ is arbitrary.* Call a set $E \in \mathcal{A}$ $\sigma$-finite if it is a countable union of sets of finite measure. For such an $E$, Step 2 gives a $g_E$ on $E$ with $\varphi(f) = \int f g_E$ for each $f$ that vanishes outside $E$. If $E \subseteq F$, then $g_F = g_E$ almost everywhere on $E$. Let $s \le \lVert \varphi \rVert^q$ be the supremum of $\lVert g_E \rVert_q^q$ over the $\sigma$-finite sets $E$. Choose $E_n$ with $\lVert g_{E_n} \rVert_q^q \to s$, and let $E$ be their union. Then $E$ is $\sigma$-finite, and $\lVert g_E \rVert_q^q = s$, since $E$ contains each $E_n$. Let $g = g_E$ on $E$ and $g = 0$ outside $E$.

For a $\sigma$-finite $F \supseteq E$, we have $\lVert g_F \rVert_q^q = s + \int_{F \setminus E} |g_F|^q \le s$, so $g_F = 0$ almost everywhere on $F \setminus E$. Now let $f \in L^p$. Each set $\{ |f| > 1/k \}$ has finite measure, since $\mu\{|f| > 1/k\} \le k^p \lVert f \rVert_p^p$. So $F = E \cup \{ f \ne 0 \}$ is $\sigma$-finite, and $\varphi(f) = \int f g_F = \int f g$.
:::

The proof uses $p < \infty$ for the countable additivity of $\nu$. For $p = \infty$, $\lVert \mathbf{1}_A - \mathbf{1}_{B_n} \rVert_\infty = 1$ whenever $\mu(A \setminus B_n) > 0$, so $\nu$ need not be countably additive, and Section 6.3 shows that the theorem fails. Step 3 uses $p < \infty$ again, in the bound $\mu\{ |f| > 1/k \} \le k^p \lVert f \rVert_p^p$. @exr:refl-lp-dual-convex gives a second proof, by uniform convexity and without the Radon-Nikodym theorem. For the counting measure on $\mathbb{N}$ the theorem is @thm:bop-dual-ellp.

## A functional and its density

::: example ex:refl-volterra-density (The density of an iterated integral)
Let $1 < p < \infty$, and let
$$ \varphi(f) = \int_0^1 \Big( \int_0^t f(s) \, ds \Big) dt \qquad (f \in L^p[0, 1]) . $$
Since $\big| \int_0^t f \big| \le \lVert f \rVert_1 \le \lVert f \rVert_p$, $\varphi$ is bounded. The proof of @thm:refl-lp-dual evaluates $\varphi$ on indicators. For $A = [0, x]$,
$$ F(x) = \nu([0, x]) = \int_0^1 \min(t, x) \, dt = x - \tfrac12 x^2 . $$
By @thm:ldiff-ftc the density is $g = F'$, so $g(s) = 1 - s$. Fubini's theorem confirms that $\varphi(f) = \int_0^1 f(s) (1 - s) \, ds$, since the point $s$ lies in $[0, t]$ for $t \in [s, 1]$. By @prop:refl-holder-norm,
$$ \lVert \varphi \rVert = \lVert 1 - s \rVert_q = (q + 1)^{-1/q} . $$
For $p = 2$ this is $3^{-1/2} \approx 0.577$.
:::

@fig:refl-density shows the function $F$ and the difference quotients of $F$ over the intervals of the length $\frac14$ and $\frac18$. Over $[a, a + h]$ the quotient is $1 - a - \frac{h}{2}$, the value of $g$ at the midpoint. The step functions approach $g$ as $h$ decreases.

::: figure fig:refl-density {fig=n7-refl-density width=0.95}
Left: $F(x) = \nu([0, x]) = x - \frac12 x^2$ for the functional of @ex:refl-volterra-density, with the chords over the four intervals of the length $\frac14$. Right: the density $g(s) = 1 - s$, and the slopes of the chords over the intervals of the length $\frac14$ and $\frac18$, as step functions.
:::

::: check chk:refl-lp-dual
1. Let $\varphi(f) = \int_0^{1/2} f - 2 \int_{1/2}^1 f$ on $L^3[0, 1]$. Find the function $g$ of @thm:refl-lp-dual and the norm of $\varphi$.
2. In Step 1, where does the proof use that $\mu$ is finite?
3. Let $\varphi(f) = \int_0^{1/2} \big( \int_0^t f(s) \, ds \big) dt$ on $L^3[0, 1]$. Find the density $g$ of $\varphi$, as in @ex:refl-volterra-density, and $\lVert \varphi \rVert$.
:::
