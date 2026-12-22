---
title: Exercises
---

::: exercise exr:qfrm-multiplication {level=1}
Let $(X, \mu)$ be a σ-finite measure space and $g \ge 0$ measurable. Let $q(u) = \int g |u|^2 \, d\mu$ on $Q(q) = \{ u \in L^2 : g^{1/2} u \in L^2 \}$. Show that $q$ is closed, and that its operator is $M_g$ on its maximal domain $\{ u : g u \in L^2 \}$. Show that $C = \{ u \in L^2 : u = 0 \text{ where } g > n, \text{ for some } n \}$ is a form core.
:::

::: exercise exr:qfrm-c1-closure {level=1}
Let $q(u) = \int_0^1 |u'|^2$ on $C^1[0, 1] \subset L^2(0, 1)$. Show that $q$ is closable and that its closure is the form $q_N$ of @ex:qfrm-interval-forms, so that its operator is the Neumann operator. Show that the restriction of $q$ to $\{ u \in C^1[0, 1] : u(0) = u(1) = 0 \}$ has the closure $q_D$.
:::

::: exercise exr:qfrm-half-line-friedrichs {level=1}
Let $S = -\frac{d^2}{dx^2}$ on $C_c^\infty(0, \infty) \subset L^2(0, \infty)$. Show that $S \ge 0$, that the form domain of the closure of $q_S$ is $\{ u \in H^1(0, \infty) : u(0) = 0 \}$, and that the Friedrichs extension of $S$ is the operator $A_D^{+}$ of Chapter 4. Which nonnegative extension has the Neumann condition $u'(0) = 0$, and what is its form?
:::

::: exercise exr:qfrm-robin-large {level=1}
Let $\lambda_1(h)$ be the first eigenvalue of the Robin operator of @ex:qfrm-interval-forms. Show from the forms that $\lambda_1(h)$ increases with $h \ge 0$ and is at most $\pi^2$. The even eigenfunction $\cos k (x - \frac12)$ gives the equation $k \tan \frac k2 = h$. Put $k = \pi - \delta$ and show that
$$ \lambda_1(h) = \pi^2 - \frac{4\pi^2}{h} + O(h^{-2}) \qquad (h \to \infty) . $$
Compare with $6.9047$ for $h = 10$ and $9.4865$ for $h = 100$.
:::

::: exercise exr:qfrm-lsc-weak {level=2}
Prove @prop:qfrm-lower-semicontinuous again, with weak compactness instead of convex combinations. Let $q$ be closed and bounded below by $m$, and let $u_n \to u$ in $\mathcal{H}$ with $\liminf q(u_n) = c < \infty$. Pass to a subsequence with $q(u_n) \to c$, bounded in the form norm, and use part 2 of @thm:wtop-reflexive-ball in the Hilbert space $Q(q)$ to find a weak limit $v$. Show that $v = u$, and use @cor:wtop-lower-semicontinuous for the norm of $Q(q)$. Then prove the converse: a lower semicontinuous form is closed.
:::

::: exercise exr:qfrm-domain-inclusion {level=2}
Prove @prop:qfrm-domain-inclusion. Show that extension by $0$ maps $C_c^\infty(U)$ into $C_c^\infty(V)$ with the same norms in $H^1(\mathbb{R}^n)$, and pass to the closures. Then use part 1 of @thm:qfrm-representation. Show also that $\inf \sigma(-\Delta_U)$ is a decreasing function of $U$ in the sense that $U \subset V$ gives the inequality, and that equality can hold for $U \ne V$.
:::

::: exercise exr:qfrm-neumann-box {level=2}
Prove @prop:qfrm-neumann-box. For part 1 reduce to one interval and use the even extension of period $2a$. For part 2 let $k_j \ge 1$, and let $s_{k,j}$ be $c_k$ with the factor $\cos(k_j \pi x_j / a_j)$ replaced by $\sin(k_j \pi x_j / a_j)$. Show that $\langle s_{k,j}, \partial_j u \rangle = -(k_j \pi / a_j) \langle c_k, u \rangle$ for $u \in H^1(R)$, and that the $s_{k,j}$ with $k_j \ge 1$ form another orthonormal basis. For part 3 compare with @exr:qfrm-multiplication.
:::

::: exercise exr:qfrm-half-line-robin {level=2}
For real $\alpha$, let $q(u) = \int_0^\infty |u'|^2 + \alpha |u(0)|^2$ on $H^1(0, \infty)$. Show that $|u(0)|^2 \le \varepsilon \lVert u' \rVert^2 + \varepsilon^{-1} \lVert u \rVert^2$ for $\varepsilon > 0$, and deduce that $q$ is closed and bounded below. Show that its operator is $-u''$ with the condition $u'(0) = \alpha u(0)$. For $\alpha < 0$ show that $e^{\alpha x}$ is an eigenfunction with the eigenvalue $-\alpha^2$, and that $q(u) \ge -\alpha^2 \lVert u \rVert^2$.
:::

::: exercise exr:qfrm-form-sum {level=2}
Let $q_1$ and $q_2$ be closed forms bounded below by $m_1$ and $m_2$. Show that $q = q_1 + q_2$ on $Q(q_1) \cap Q(q_2)$ is closed and bounded below by $m_1 + m_2$. If $Q(q_1) \cap Q(q_2)$ is dense, the operator of $q$ is the *form sum* $A_1 \dotplus A_2$ of the operators $A_1$ and $A_2$ of $q_1$ and $q_2$. Show that $A_1 + A_2 \subset A_1 \dotplus A_2$. Let $V \ge 0$ be a measurable function on $\mathbb{R}^n$ that is integrable on bounded sets. Show that $-\Delta \dotplus M_V$ is defined, although $D(-\Delta) \cap D(M_V)$ may be $\{0\}$.
:::

::: exercise exr:qfrm-ball {level=3}
Let $B$ be the unit ball in $\mathbb{R}^n$. Put a cube inside $B$ and a cube around it, and use @prop:qfrm-domain-inclusion and @ex:qfrm-box to show that
$$ \frac{n \pi^2}{4} \le \lambda_1(B) \le \frac{n^2 \pi^2}{4} . $$
For $n = 2$ compare with the true value $j_{0,1}^2 \approx 5.7832$ of @ex:qfrm-disk. Which bound is closer, and why?
:::

::: exercise exr:qfrm-punctured-disk {level=3}
Let $D$ be the unit disk, $p_k = (2^{-k}, 0)$ for $k \ge 1$, and $U = D \setminus (\{0\} \cup \{ p_k : k \ge 1 \})$, an open set whose boundary is infinite. Show that $Q_U = Q_D$ and $-\Delta_U = -\Delta_D$. Use the cutoff functions of @ex:qfrm-punctured: first remove a neighbourhood of $0$, and then the finitely many points $p_k$ that remain in the support.
:::

::: exercise exr:qfrm-krein-zero {level=3}
Let $A_K$ be the operator of @ex:qfrm-krein-interval. Show directly, by integration by parts, that $A_K$ is symmetric and $\ge 0$, and that $\ker A_K$ is spanned by $1$ and $x$. Show that $A_K - z$ is onto for $z = -1$, so $A_K$ is self-adjoint. Find all eigenvalues: show that the odd eigenfunctions $\sin k (x - \frac12)$ need $\tan \frac k2 = \frac k2$, and find the first root $k \approx 8.9868$ by bisection.
:::

::: exercise exr:qfrm-interval-positivity {level=3}
Show, with part 2 of @thm:qfrm-beurling-deny and the form $q_D$, that $e^{-tA_D}$ is positivity preserving on $L^2(0, 1)$. Write the kernel of $e^{-tA_D}$ as the series $2 \sum_{k \ge 1} e^{-k^2 \pi^2 t} \sin k\pi x \sin k\pi y$. Why is its positivity not clear from the series for small $t$? Show it for large $t$ from the first term.
:::

::: exercise exr:qfrm-half-square {level=3}
Let $T = \{ (x, y) : 0 < y < x < \pi \}$, the half of the square $W = (0, \pi)^2$ below the diagonal. Show that $u = \sin x \sin 2y - \sin 2x \sin y$ vanishes on $\partial T$, that $-\Delta u = 5 u$, and that $u \ne 0$ in $T$. Let $v$ be an eigenfunction of $-\Delta_T$, and extend it to $W$ by $v(y, x) = -v(x, y)$. Show that the extension lies in $Q_W$ and is an eigenfunction of $-\Delta_W$, and deduce that $\lambda_1(T) = 5$.
:::

::: exercise exr:qfrm-friedrichs1934 {level=4 source=friedrichs1934}
Friedrichs built his extension without the language of forms [@friedrichs1934]. Let $S$ be densely defined and symmetric with $S \ge 1$.

1. On $D(S)$ let $[u, v] = \langle u, S v \rangle$. Show that it is an inner product with $[u, u] \ge \lVert u \rVert^2$, and let $\mathcal{K}$ be the completion.
2. Show that the inclusion of $D(S)$ into $\mathcal{H}$ extends to an injective bounded map $\mathcal{K} \to \mathcal{H}$. For injectivity, let $u_n$ be Cauchy for $[\cdot, \cdot]$ with $u_n \to 0$ in $\mathcal{H}$, and use $[u_n, u_n] = [u_n, u_n - u_m] + \langle S u_n, u_m \rangle$.
3. For $f \in \mathcal{H}$ let $Gf \in \mathcal{K}$ satisfy $[w, Gf] = \langle w, f \rangle$ for $w \in \mathcal{K}$. Show that $G$ is bounded, injective and self-adjoint on $\mathcal{H}$, and that $A = G^{-1}$ extends $S$.
4. Show that $A$ is the operator $A_F$ of @thm:qfrm-friedrichs.
:::

::: exercise exr:qfrm-beurlingdeny1958 {level=4 source=beurlingdeny1958}
Beurling and Deny worked with contractions of the values [@beurlingdeny1958]. Let $\mathcal{H} = L^2(X, \mu)$, and let $q \ge 0$ be a closed form with operator $A$ such that $\bar u \in Q(q)$ and $q(\bar u) = q(u)$ for $u \in Q(q)$. Suppose that for every real $u \in Q(q)$ the function $\min(u, 1)$ lies in $Q(q)$ and $q(\min(u, 1)) \le q(u)$.

1. Let $\lambda > 0$ and $f$ real with $f \le 1$, and let $u = \lambda (\lambda + A)^{-1} f$. Show that $u$ minimizes $J(w) = q(w) + \lambda \lVert w - f \rVert^2$ on $Q(q)$.
2. Show that $J(\min(u, 1)) \le J(u)$, and deduce that $u \le 1$.
3. Show with @prop:ston-euler that $e^{-tA} f \le 1$ for real $f \le 1$ in $L^2$. If $q$ also satisfies the condition of part 2 of @thm:qfrm-beurling-deny, deduce that $0 \le f \le 1$ gives $0 \le e^{-tA} f \le 1$. Check both hypotheses for the forms $q_D$ and $q_U$ of this chapter.
:::

::: exercise exr:qfrm-lshape-compute {level=2 compute=true}
With the function `FirstEigenvalue` of `examples/N12/forms`, compute the first eigenvalue $\lambda_\ell$ of the L-shape for the mesh widths $\ell = \frac18, \frac1{16}, \frac1{32}, \frac1{64}$. Estimate the rate $p$ from $2^p \approx (\lambda_{2\ell} - \lambda_\ell) / (\lambda_\ell - \lambda_{\ell/2})$ and compare with $\frac43$. Then extrapolate: if $\lambda_\ell \approx \lambda + c \ell^p$, show that $\lambda \approx \lambda_\ell - (\lambda_{2\ell} - \lambda_\ell) / (2^p - 1)$, and compare the result with $9.6397238440$. Do the same for the unit square, where $p = 2$.
:::

::: exercise exr:qfrm-lax-milgram {level=2 lean=true}
Let `V` be a real Hilbert space and `B : V →L[ℝ] V →L[ℝ] ℝ` a bounded bilinear form with `IsCoercive B`. This is the bounded case of @thm:qfrm-representation. Prove in Lean with Mathlib that for every `f : V` there is exactly one `u : V` with `B u v = ⟪f, v⟫` for all `v`, using `IsCoercive.continuousLinearEquivOfBilin` and its lemma `continuousLinearEquivOfBilin_apply`.
:::

## Talk about it

- Explain to a classmate why a form needs fewer derivatives than its operator, and why this makes forms the natural way to set boundary conditions.
- The Dirichlet condition is in the form domain, and the Neumann condition comes out of the operator. Discuss which boundary conditions can be put into a form domain, and which ones must be natural.
- The L-shape has a domain that is not in $H^2$, and its finite element eigenvalue converges slowly. Discuss how one could see the corner from the numbers only, without the exact value.
- Project: build a `Grid` for the square $(-1, 1)^2$ with a slit from the center to the middle of one side, compute its first eigenvalue with `FirstEigenvalue`, and measure the rate. Which exponent replaces $\frac23$?
