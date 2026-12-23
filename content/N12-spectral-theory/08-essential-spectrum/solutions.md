---
title: Solutions
---

## Check yourself

::: answer chk:essp-opening
1. $\int \operatorname{sech}^2 x \, dx = [\tanh x]_{-\infty}^{\infty} = 2$. With $t = \tanh x$, $dt = \operatorname{sech}^2 x \, dx$ and $\operatorname{sech}^2 = 1 - t^2$, so $\int \operatorname{sech}^4 x \, dx = \int_{-1}^1 (1 - t^2) \, dt = \frac43$.
2. The product $s^2 \cdot st$ is odd, so its integral is $0$. Also, they are eigenvectors of the self-adjoint $H_V$ for the different eigenvalues $-4$ and $-1$.
:::

::: answer chk:essp-parts
1. Nothing changes: $\sigma_d(A_1) = \{ -3, -2 \} \cup \{ -\frac1n : n \ge 2 \}$ and $\sigma_{ess}(A_1) = \{0\}$, since the multiplicity $5$ is finite.
2. By @thm:spub-compact-resolvent, $\sigma(A) = \{ \lambda_n \}$ with eigenvalues of finite multiplicity and $|\lambda_n| \to \infty$. So a bounded interval contains only finitely many $\lambda_n$, every point of $\sigma(A)$ is isolated, and $\sigma(A) = \sigma_d(A)$.
:::

::: answer chk:essp-weyl-sequences
1. For $c_n = 0$ the factors $e^{ikx}$ cancel in $\bar u_n u_m$, and $\langle u_n, u_m \rangle = (L_n L_m)^{-1/2} \int \varphi(x/L_n) \varphi(x/L_m) \, dx$, which is not $0$ in general, for example for $\varphi \ge 0$. So $(u_n)$ is not orthonormal. It is a singular Weyl sequence: the bound on $\lVert (H_0 - k^2) u_n \rVert$ did not use $c_n$, and for $g \in L^1 \cap L^2$, $|\langle g, u_n \rangle| \le L_n^{-1/2} \lVert \varphi \rVert_\infty \lVert g \rVert_1 \to 0$, so $u_n \rightharpoonup 0$, since the $u_n$ are bounded and $L^1 \cap L^2$ is dense.
2. Any orthonormal sequence in $\ker(A - \lambda)$, since then $(A - \lambda) x_n = 0$.
:::

::: answer chk:essp-weyl
1. By part 3 of @prop:sadj-sum-product, $(A + B)^* = A^* + B^* = A + B$ on $D(A)$. If $B$ has finite rank, so has $B (A - i)^{-1}$, and a bounded operator of finite rank is compact.
2. For $n \ne 0$ the equation gives $E = r + \frac1r$, and at $n = 0$ it gives $E = 2r - 2$. So $r^2 - 2r - 1 = 0$, and $|r| < 1$ gives $r = 1 - \sqrt2$. Then $E = -2\sqrt2$.
:::

::: answer chk:essp-schrodinger
1. Yes. For $R > 0$, $V \chi_{\{|x| < R\}}$ is bounded with compact support, so it is in $L^2$, and $|V \chi_{\{|x| \ge R\}}| \le (1 + R)^{-1/4}$, which is small for large $R$. It is not in $L^2$, since $4\pi \int_0^\infty (1 + r)^{-1/2} r^2 \, dr = \infty$.
2. $V \in L^2(\mathbb{R})$, so $\sigma_{ess}(H) = [0, \infty)$ by @thm:essp-schrodinger. Since $V \ge 0$, $H \ge 0$, so there is no spectrum below $0$.
:::

::: answer chk:essp-confining
1. $\log(1 + x^2) \ge 0$ is continuous and tends to $\infty$, so yes. $-x^2$ is not bounded below, so no.
2. For $|x| > 1$ the slice $\{ y : x^2 y^2 < 1 \}$ has the length $\frac{2}{|x|}$, and $\int_{|x| > 1} \frac{2}{|x|} \, dx = \infty$. A unit vector with support far out in the channel has $\int |\partial_y u|^2 \ge \frac{\pi^2 x^2}{4}$ roughly, since the channel has the width $\frac{2}{|x|}$. So such vectors have large energy, and they give no Weyl sequence. The theorem gives a sufficient condition only.
:::

::: answer chk:essp-fredholm
1. The kernel of $P$ is the range of $I - P$, which has infinite dimension, so $P$ is not a Fredholm operator. $(P - \frac12)^2 = \frac14$, so $P - \frac12$ is invertible, and it is a Fredholm operator with the index $0$.
2. $C$ is self-adjoint, so it is closed, and $D(C)$ with the graph norm of $C$ is complete by @prop:ubd-closed-graph-norm.
:::

::: answer chk:essp-periodic
1. $H(\theta) = c + 2 \cos\theta$ takes all values in $[c - 2, c + 2]$. $\Delta(E) = E - c$, and $|E - c| \le 2$ gives the same interval.
2. $a^2 + 2 + 2 \cos\theta$ is smallest at $\theta = \pi$ and largest at $\theta = 0$. So $\pm |a|$ are the eigenvalues of $H(\pi)$ and $\pm \sqrt{a^2 + 4}$ those of $H(0)$.
:::

::: answer chk:essp-computing
1. The matrix belongs to another operator: it has the Dirichlet condition at $\pm L$, where $\operatorname{sech} x$ is not $0$, and the difference quotient in place of $-u''$. These cause errors of the order of $e^{-2L}$ and $h^2$.
2. By @thm:essp-floquet-bloch, $\{ |\Delta| \le 2 \}$ is the union of the $p$ bands $B_k$, and each interval that the algorithm returns is a union of bands that touch.
:::

::: solution exr:essp-projection
$\sigma(P) \subset \{0, 1\}$, $1$ is an eigenvalue if $\operatorname{ran} P \ne 0$, with the multiplicity $\dim \operatorname{ran} P$, and $0$ is an eigenvalue if $\ker P \ne 0$, with the multiplicity $\dim \ker P$. Both points are isolated, so each is in $\sigma_d$ if its eigenspace is finite-dimensional and nonzero, and in $\sigma_{ess}$ if it is infinite-dimensional.

| $\operatorname{ran} P$ | $\ker P$ | $\sigma_d(P)$ | $\sigma_{ess}(P)$ |
| --- | --- | --- | --- |
| finite | finite | $\sigma(P)$ | $\emptyset$ |
| infinite | finite | $\{0\}$ if $\ker P \ne 0$ | $\{1\}$ |
| finite | infinite | $\{1\}$ if $P \ne 0$ | $\{0\}$ |
| infinite | infinite | $\emptyset$ | $\{0, 1\}$ |
:::

::: solution exr:essp-compact
*With Weyl's theorem.* $T$ is compact, so it is relatively compact with respect to the zero operator, and $T = 0 + T$ is self-adjoint. On an infinite-dimensional space $\sigma_{ess}(0) = \{0\}$, so $\sigma_{ess}(T) = \{0\}$.

*Directly.* Let $\delta > 0$ and $J = \{ t : |t| \ge \delta \}$. If $E(J)$ had infinite rank, there would be an orthonormal sequence $(x_n)$ in its range. Then $x_n \rightharpoonup 0$, so $T x_n \to 0$ by @prop:fred-weak-to-norm, while $\lVert T x_n \rVert^2 = \int_J t^2 \, d\mu_{x_n} \ge \delta^2$. So $E(J)$ has finite rank. For $\lambda \ne 0$ and $\delta = |\lambda|/2$ this shows that $E((\lambda - \delta, \lambda + \delta))$ has finite rank, so $\lambda \notin \sigma_{ess}(T)$ by part 2 of @prop:essp-characterization. If $0 \notin \sigma_{ess}(T)$, then $E((-\delta, \delta))$ has finite rank for some $\delta$, and $\mathcal{H} = \operatorname{ran} E((-\delta, \delta)) \oplus \operatorname{ran} E(J)$ would be finite-dimensional. So $\sigma_{ess}(T) = \{0\}$.
:::

::: solution exr:essp-multiplication
$\lVert x_n \rVert^2 = n \cdot \frac1n = 1$, and $\lVert (M_x - \lambda) x_n \rVert^2 = n \int_{I_n} (x - \lambda)^2 \, dx \le \frac{1}{n^2}$. For $g \in L^2(0, 1)$ the Cauchy-Schwarz inequality gives $|\langle g, x_n \rangle| \le \lVert \chi_{I_n} g \rVert \to 0$, by dominated convergence. So $(x_n)$ is a singular Weyl sequence, and $\lambda \in \sigma_{ess}(A)$ by @thm:essp-weyl-criterion. Since $\sigma(M_x) = [0, 1]$, the essential range of $x$, $\sigma_{ess}(A) = [0, 1]$.
:::

::: solution exr:essp-free-band
For $p = 1$, $H(\theta) = 2 \cos\theta$, whose values fill $[-2, 2]$. The discriminant is $\operatorname{tr} M_0 = E$, and $|E| \le 2$ is the same set. For $a = 0$, @ex:essp-period-two gives $[-2, 0] \cup [0, 2]$.
:::

::: solution exr:essp-characterization
Let $I_\varepsilon = (\lambda - \varepsilon, \lambda + \varepsilon)$. By part 1 of @prop:spub-spectrum-support, a Borel set that does not meet $\sigma(A)$ has $E = 0$.

*Part 1.* Let $\lambda \in \sigma_d(A)$. Choose $\varepsilon$ with $I_\varepsilon \cap \sigma(A) = \{\lambda\}$. Then $E(I_\varepsilon) = E(\{\lambda\})$, the projection onto $\ker(A - \lambda)$ by part 2 of @prop:spub-spectrum-support, which has finite rank. Conversely, let $\lambda \in \sigma(A)$ and let $E(I_\varepsilon)$ have the finite rank $m$. If $I_\varepsilon \cap \sigma(A)$ had $m + 1$ points, disjoint open intervals in $I_\varepsilon$ around them would have nonzero orthogonal projections $E(J_k) \le E(I_\varepsilon)$, and the rank would be at least $m + 1$. So $I_\varepsilon \cap \sigma(A)$ is finite, and $\lambda$ is isolated. For a smaller $\varepsilon'$ with $I_{\varepsilon'} \cap \sigma(A) = \{\lambda\}$, $E(\{\lambda\}) = E(I_{\varepsilon'}) \ne 0$ has finite rank, so $\lambda$ is an eigenvalue of finite multiplicity.

*Part 2.* If every $E(I_\varepsilon)$ has infinite rank, then every $E(I_\varepsilon) \ne 0$, so $\lambda \in \sigma(A)$, and $\lambda \notin \sigma_d(A)$ by part 1. If $\lambda \in \sigma_{ess}(A)$, then $\lambda \in \sigma(A) \setminus \sigma_d(A)$, so by part 1 no $E(I_\varepsilon)$ has finite rank.

*Part 3.* Let $\lambda_k \to \lambda$ with $\lambda_k \in \sigma_{ess}(A)$, and $\varepsilon > 0$. For $|\lambda_k - \lambda| < \frac\varepsilon2$, $(\lambda_k - \frac\varepsilon2, \lambda_k + \frac\varepsilon2) \subset I_\varepsilon$, so $E(I_\varepsilon)$ has infinite rank, and $\lambda \in \sigma_{ess}(A)$ by part 2. If $\lambda$ is a limit of distinct points $\mu_k \in \sigma_d(A)$, every $I_\varepsilon$ contains infinitely many $\mu_k$, whose eigenvectors are orthogonal and lie in $\operatorname{ran} E(I_\varepsilon)$. So $E(I_\varepsilon)$ has infinite rank, and $\lambda \in \sigma_{ess}(A)$.
:::

::: solution exr:essp-compact-resolvent
If $A$ has compact resolvent, @thm:spub-compact-resolvent gives eigenvalues of finite multiplicity with $|\lambda_n| \to \infty$, so every point of $\sigma(A)$ is isolated and $\sigma_{ess}(A) = \emptyset$. Conversely, let $\sigma_{ess}(A) = \emptyset$. By part 2 of @prop:essp-characterization each $\lambda \in \mathbb{R}$ has an interval $I_\lambda$ around it with $E(I_\lambda)$ of finite rank. Finitely many of them cover $[-N, N]$, so $E([-N, N])$ has finite rank. Then $\sigma(A) \cap [-N, N]$ is a finite set of eigenvalues of finite multiplicity, as in the proof of part 1, and $E([-N, N])$ is the sum of the projections $E(\{\lambda\})$ onto their eigenspaces. Orthonormal bases of all eigenspaces give an orthonormal sequence $(e_n)$ of eigenvectors. It is complete, since $E([-N, N]) x \to x$ for every $x$. Each $[-N, N]$ contains only finitely many $\lambda_n$, so $|\lambda_n| \to \infty$, and $A$ has compact resolvent by @thm:spub-compact-resolvent. For the second statement, $\sigma_{ess}(A + B) = \sigma_{ess}(A) = \emptyset$ by part 2 of @thm:essp-weyl.
:::

::: solution exr:essp-confining
*The form.* $|V| \le V + 2c$ and $V + c \le |V| + c$, so $Q(q)$ is the domain of the form $\int (V + c) |u|^2$ on $H^1$. This form is closed and nonnegative by @exr:qfrm-multiplication, and so is $\int |\nabla u|^2$, so their sum $q + c$ is closed by @exr:qfrm-form-sum, and $q \ge -c$.

*Compactness.* Let $\lVert u \rVert_+^2 = q(u) + (c + 1) \lVert u \rVert^2 = \lVert \nabla u \rVert^2 + \int (V + c + 1) |u|^2$, and let $K$ be the unit ball of $Q(q)$ in this norm. $K$ is bounded in $L^2$, since $V + c + 1 \ge 1$. The tails are uniformly small by @eq:essp-tails. For translates, $\lVert \tau_h u - u \rVert \le |h| \lVert \nabla u \rVert \le |h|$, first for $u \in C_c^\infty$ and then by density in $H^1$. So $K$ is totally bounded in $L^2(\mathbb{R}^n)$ by @thm:lsp-kolmogorov-riesz. By @thm:qfrm-representation, $Q(q) = D((H + c + 1)^{1/2})$ with $\lVert (H + c + 1)^{1/2} u \rVert = \lVert u \rVert_+$, so $(H + c + 1)^{-1/2}$ maps the unit ball of $L^2$ into $K$ and is compact. Then $(H + c + 1)^{-1} = (H + c + 1)^{-1/2} (H + c + 1)^{-1/2}$ is compact, and $H$ has compact resolvent.

*The spectrum.* By @thm:spub-compact-resolvent, $\sigma(H)$ is a sequence of eigenvalues of finite multiplicity with $|\lambda_n| \to \infty$. Since $H \ge -c$, $\lambda_n \to \infty$, and $\sigma_{ess}(H) = \emptyset$ by @cor:essp-compact-resolvent.
:::

::: solution exr:essp-fredholm
*$\lambda \notin \sigma_{ess}$ gives a Fredholm operator.* If $\lambda \in \rho(A)$, $A - \lambda$ is a bijection from $D_A$ onto $\mathcal{H}$. If $\lambda \in \sigma_d(A)$, choose $\varepsilon$ with $E((\lambda - \varepsilon, \lambda + \varepsilon)) = E(\{\lambda\}) = P$, as in @exr:essp-characterization. The kernel is $\operatorname{ran} P$, of finite dimension. Let $f(t) = (t - \lambda)^{-1}$ for $|t - \lambda| \ge \varepsilon$ and $f(t) = 0$ otherwise. Then $|f| \le \frac1\varepsilon$ and $t f(t)$ is bounded, so for $y \in \operatorname{ran} P^\perp$ the vector $x = f(A) y$ lies in $D(A)$, and $(A - \lambda) x = E(\{ |t - \lambda| \ge \varepsilon \}) y = (I - P) y = y$. Also $\langle e, (A - \lambda) x \rangle = \langle (A - \lambda) e, x \rangle = 0$ for $e \in \operatorname{ran} P$. So $\operatorname{ran}(A - \lambda) = \operatorname{ran} P^\perp$ is closed with the codimension $\dim \ker(A - \lambda)$, and the index is $0$.

*A Fredholm operator gives $\lambda \notin \sigma_{ess}$.* Let $N = \ker(A - \lambda)$, of finite dimension, with the projection $Q$, and let the range be closed. The restriction of $A - \lambda$ to $D(A) \cap N^\perp$, a closed subspace of $D_A$, is a bounded bijection onto $\operatorname{ran}(A - \lambda)$, a Hilbert space. By @thm:omap-bounded-inverse, $\lVert w \rVert \le \lVert w \rVert_A \le M \lVert (A - \lambda) w \rVert$ for $w \in D(A) \cap N^\perp$. If $\lambda \in \sigma_{ess}(A)$, take a singular Weyl sequence $(x_n)$. Then $Q x_n \to 0$, since $Q$ has finite rank and $x_n \rightharpoonup 0$. So $w_n = x_n - Q x_n$ has $\lVert w_n \rVert \to 1$ and $(A - \lambda) w_n = (A - \lambda) x_n \to 0$, which contradicts the bound.

*The index.* For real $\lambda$, $\operatorname{ran}(A - \lambda)^\perp = \ker(A - \lambda)$ by @prop:sadj-kernel-range, and the range is closed, so its codimension is $\dim \ker(A - \lambda)$.
:::

::: solution exr:essp-sech-one
With $s' = -st$ and $t' = s^2$, $u' = (s^2 + ikt + k^2) e^{ikx}$ and $u'' = (-2s^2 t + 2ik s^2 - k^2 t + ik^3) e^{ikx}$. So $-u'' - 2s^2 u = (k^2 t - ik^3) e^{ikx} = k^2 u$.

Let $a = \frac{d}{dx} + t$, so $a^* = -\frac{d}{dx} + t$. On $H^2(\mathbb{R})$, $a^* a = -\frac{d^2}{dx^2} + t^2 - s^2 = H + 1$ and $a a^* = -\frac{d^2}{dx^2} + t^2 + s^2 = H_0 + 1$. Let $H u = E u$ with $E < 0$. If $a u \ne 0$, then $a a^* (a u) = a (H + 1) u = (E + 1) a u$, so $H_0 (a u) = E (a u)$, which is impossible, as $H_0 \ge 0$. So $a u = 0$, that is $u' = -t u$ and $u = C \operatorname{sech} x$, and $E = -1$.

As $x \to \infty$, $u \approx (1 - ik) e^{ikx}$, and as $x \to -\infty$, $u \approx -(1 + ik) e^{ikx}$. Both are multiples of $e^{ikx}$, with the ratio $-\frac{1 - ik}{1 + ik}$ of modulus $1$. A wave from the left goes through with a change of phase, and no part of it comes back.
:::

::: solution exr:essp-sech-family
With $t^2 = 1 - s^2$, $a_n^* a_n = -\frac{d^2}{dx^2} + n^2 t^2 - n s^2 = H_n + n^2$ and $a_n a_n^* = -\frac{d^2}{dx^2} + n^2 t^2 + n s^2 = H_{n-1} + n^2$. The equation $f' = -n t f$ gives $f = C \operatorname{sech}^n x$, and $-f' + n t f = 0$ gives $f = C \cosh^n x$, not in $L^2$. So $\ker a_n = \operatorname{span} \{\operatorname{sech}^n\}$ and $\ker a_n^* = 0$.

The case $n = 0$ is $H_0$, with $\sigma_d = \emptyset$. Assume the claim for $n - 1$. Let $H_n u = E u$ with $E < 0$. If $a_n u = 0$, then $u$ is a multiple of $\operatorname{sech}^n$ and $E = -n^2$. Otherwise $H_{n-1} (a_n u) = a_n (a_n^* a_n - n^2) u = E \, a_n u$, so $E \in \{ -1, \ldots, -(n - 1)^2 \}$. Conversely, if $H_{n-1} w = -j^2 w$ with $j < n$ and $w \ne 0$, then $a_n^* w \ne 0$ and $H_n (a_n^* w) = a_n^* (a_n a_n^* - n^2) w = -j^2 a_n^* w$. For $E \ne -n^2$, $a_n$ is injective on the eigenspace of $E$, so it has dimension at most $1$; for $E = -n^2$ every eigenvector lies in $\ker a_n$, since $-n^2 \notin \sigma(H_{n-1})$. So the negative eigenvalues of $H_n$ are $-1, \ldots, -n^2$, all simple. $V = -n(n + 1) \operatorname{sech}^2 x$ is in $L^2(\mathbb{R})$, so $\sigma_{ess}(H_n) = [0, \infty)$ by @thm:essp-schrodinger, and the negative spectrum is $\sigma_d(H_n)$. The eigenfunctions are $\operatorname{sech}^n x$, $a_n^* \operatorname{sech}^{n-1} x$, $a_n^* a_{n-1}^* \operatorname{sech}^{n-2} x$, and so on.
:::

::: solution exr:essp-step
$M_V$ is bounded, so it has relative bound $0$ (@exr:krel-bounded), and $H = H_0 + V$ is self-adjoint on $H^2(\mathbb{R})$. Since $\langle u, H u \rangle = \lVert u' \rVert^2 - \int_0^\infty |u|^2 \ge -\lVert u \rVert^2$, $\sigma(H) \subset [-1, \infty)$. For $\lambda = k^2 - 1$, take the $u_n$ of @ex:essp-cutoff-waves. Their supports lie in $(0, \infty)$, where $V = -1$, so $(H - \lambda) u_n = (H_0 - k^2) u_n \to 0$, and $\lambda \in \sigma_{ess}(H)$. So $\sigma_{ess}(H) = [-1, \infty)$. If $M_V$ were relatively compact, part 2 of @thm:essp-weyl would give $[0, \infty)$. Directly: $(H_0 - i) u_n \rightharpoonup 0$, but $V (H_0 - i)^{-1} (H_0 - i) u_n = -u_n$ has the norm $1$, so $V (H_0 - i)^{-1}$ is not compact by @prop:fred-weak-to-norm.
:::

::: solution exr:essp-jacobi-limit
$(H - H_b) u(n) = (a_n - 1) u(n + 1) + (a_{n-1} - 1) u(n - 1) + (b_n - b) u(n)$. Each term is a diagonal operator $D$ with entries that tend to $0$, times a shift. $D$ is the norm limit of its truncations to $|n| \le N$, which have finite rank, so it is compact by part 1 of @prop:fred-ideal. By part 2 of @prop:fred-ideal, $D$ times a shift is compact, and by part 1 so is the sum $H - H_b$. By part 2 of @thm:essp-weyl, $\sigma_{ess}(H) = \sigma_{ess}(H_{free}) + b = [b - 2, b + 2]$, with @exr:essp-free-band and @thm:essp-floquet-bloch.

On $\ell^2(\mathbb{N})$ with $\mathbb{N} = \{1, 2, \ldots\}$, write $\ell^2(\mathbb{Z}) = \ell^2(\mathbb{N}) \oplus \ell^2(\mathbb{Z} \setminus \mathbb{N})$. Then $H_{free} = H_+ \oplus H_- + F$, where $F$ has rank $2$ and comes from the bond between $0$ and $1$. The reflection $n \mapsto 1 - n$ makes $H_-$ unitarily equivalent to $H_+$, so $[-2, 2] = \sigma_{ess}(H_+ \oplus H_+) = \sigma_{ess}(H_+)$ by part 2 of @prop:essp-characterization. The first part of the solution then works on $\ell^2(\mathbb{N})$.
:::

::: solution exr:essp-kronig-limit
At $k = m\pi$, $f(k) = (-1)^m$. Let $k = (m - 1)\pi + \delta$ with $0 < \delta < \pi$. Then $(-1)^{m-1} f(k) = \cos\delta + \frac{\alpha}{2k} \sin\delta$, and $|f(k)| \le 1$ requires $\frac{\alpha}{2k} \le \frac{1 - \cos\delta}{\sin\delta} = \tan\frac\delta2$. Since $k < m\pi$, this gives $\delta \ge 2 \arctan \frac{\alpha}{2m\pi}$, so $k \ge m\pi - \varepsilon_m(\alpha)$ with $\varepsilon_m(\alpha) = \pi - 2 \arctan \frac{\alpha}{2m\pi} \to 0$. For $E \le 0$, $\Delta(E) = 2 \cosh\kappa + \frac{\alpha}{\kappa} \sinh\kappa > 2$, so there is no spectrum there. So the spectrum lies in $\bigcup_m [(m\pi - \varepsilon_m)^2, m^2\pi^2]$. As $\alpha \to \infty$, the jump $\alpha u(n)$ of $u'$ forces $u(n) \to 0$ for states of bounded energy. The cells $(n, n + 1)$ then decouple into copies of the Dirichlet problem on $(0, 1)$, with the eigenvalues $m^2\pi^2$, each of infinite multiplicity.
:::

::: solution exr:essp-period-three
With $w = e^{i\theta}$,
$$ H(\theta) = \begin{pmatrix} v_0 & 1 & \bar w \\ 1 & v_1 & 1 \\ w & 1 & v_2 \end{pmatrix} . $$
In $(H u)(3m)$ the term $u(3m - 1) = u(2 + 3(m - 1))$ gives $\sum_m u(2 + 3(m - 1)) e^{-im\theta} = \bar w (U u)_2$, and in $(H u)(3m + 2)$ the term $u(3(m + 1))$ gives $w (U u)_0$; the other terms give the entries $1$ and $v_j$. With $e_j = E - v_j$, the expansion along the first row gives
$$ \det (E - H(\theta)) = e_0 (e_1 e_2 - 1) - (e_2 + w) - (\bar w + e_1) = \Delta(E) - 2 \cos\theta , $$
and $\operatorname{tr}(M_2 M_1 M_0) = e_0 e_1 e_2 - e_0 - e_1 - e_2 = \Delta(E)$. So $E \in \sigma(H(\theta))$ if and only if $\Delta(E) = 2 \cos\theta$.

For each $y \in [-2, 2]$, $\Delta(E) = y$ has three real roots with multiplicity, the eigenvalues of a Hermitian matrix. If $\Delta'(E_0) = 0$ with $|\Delta(E_0)| < 2$, the values $y$ near $\Delta(E_0)$ on one side would have only one root, so $\Delta$ is strictly monotone where $|\Delta| < 2$. So $\{ |\Delta| \le 2 \}$ consists of three intervals on which $\Delta$ runs between $\pm 2$, and two of them touch exactly at a double root of $\Delta \mp 2$, that is, at a double eigenvalue of $H(0)$ or $H(\pi)$.

For $v = (0, 0, c)$, $\Delta(E) = E^3 - c E^2 - 3E + c$. For $c = 0$, $\Delta - 2 = (E + 1)^2 (E - 2)$ and $\Delta + 2 = (E - 1)^2 (E + 2)$, so the bands touch at $\pm 1$ and fill $[-2, 2]$. For $H(0)$, the vector $(1, -1, 0)$ has the eigenvalue $-1$, and on the span of $(1, 1, 0)/\sqrt2$ and $(0, 0, 1)$ the matrix is $\begin{pmatrix} 1 & \sqrt2 \\ \sqrt2 & c \end{pmatrix}$, with the eigenvalues $\frac12 (1 + c \pm \sqrt{(c - 1)^2 + 8})$. One of them is $-1$ only if $(3 + c)^2 = (c - 1)^2 + 8$, that is $c = 0$. For $H(\pi)$, conjugation with $\operatorname{diag}(1, 1, -1)$ gives the entries $1, -1, 1$ off the diagonal; $(1, 1, 0)$ has the eigenvalue $1$, and the rest is $\begin{pmatrix} -1 & \sqrt2 \\ \sqrt2 & c \end{pmatrix}$, with an eigenvalue $1$ only if $(3 - c)^2 = (c + 1)^2 + 8$, that is $c = 0$. So for $c \ne 0$ all eigenvalues of $H(0)$ and $H(\pi)$ are simple, and the three bands are separated by two gaps.
:::

::: solution exr:essp-weyl-form
1. Since $\sigma(A)$ is closed, Weyl's set lies in $\sigma(A)$. A point of $\sigma(A)$ outside it is isolated and is not an eigenvalue of infinite multiplicity. An isolated point $\lambda$ of $\sigma(A)$ is an eigenvalue, since $E(\{\lambda\}) = E((\lambda - \varepsilon, \lambda + \varepsilon)) \ne 0$ for small $\varepsilon$. So the points outside Weyl's set form $\sigma_d(A)$, and the set is $\sigma_{ess}(A)$. A compact self-adjoint $K$ is relatively compact with respect to $A$, and $A + K$ is bounded and self-adjoint, so @thm:essp-weyl gives Weyl's result.
2. $E(\Omega)$ for $D$ is the projection onto the span of the $e_j$ with $r_j \in \Omega$, so $\sigma(D)$ is the closure of $\{ r_j \}$, which is $[0, 1]$. Every point of $[0, 1]$ is a limit of other $r_j$, so $\sigma_d(D) = \emptyset$ and $\sigma_{ess}(D) = [0, 1]$. $\sigma_{ess}(M_x) = [0, 1]$ by @exr:essp-multiplication, and $M_x$ has no eigenvalues, since $(x - \lambda) f = 0$ almost everywhere forces $f = 0$.
3. @thm:essp-weyl says only that the essential spectra agree, and $\sigma_{ess}(U D U^{-1}) = [0, 1] = \sigma_{ess}(M_x)$. It says nothing about eigenvalues inside $\sigma_{ess}$, and a compact perturbation can create or destroy them.
:::

::: solution exr:essp-kronig-wells
1. Over a free piece of length $\ell = 1 - b$, $(u, u')$ is multiplied by $\begin{pmatrix} \cos k\ell & \frac{\sin k\ell}{k} \\ -k \sin k\ell & \cos k\ell \end{pmatrix}$, and over the barrier by $\begin{pmatrix} \cosh \kappa b & \frac{\sinh \kappa b}{\kappa} \\ \kappa \sinh \kappa b & \cosh \kappa b \end{pmatrix}$. The trace of the product is $2 \cos k\ell \cosh \kappa b + (\frac\kappa k - \frac k\kappa) \sin k\ell \sinh \kappa b$, the formula. The trace does not depend on where the period starts.
2. With $V_0 = \alpha/b$, $\kappa b = (\alpha b - k^2 b^2)^{1/2} \to 0$, so $\cosh \kappa b \to 1$ and $\frac{\sinh \kappa b}{\kappa} = b (1 + o(1))$. Then $\frac{\kappa^2 - k^2}{k \kappa} \sinh \kappa b = \frac{(\kappa^2 - k^2) b}{k} (1 + o(1)) \to \frac{\alpha}{k}$, and $\Delta(E) \to 2 \cos k + \frac{\alpha}{k} \sin k$.
3. For $E = -\kappa^2 < 0$, $u_1 = \cosh \kappa x$ and $u_2 = \frac{\sinh \kappa x}{\kappa}$, so $\Delta = 2 \cosh\kappa + \frac\alpha\kappa \sinh\kappa$. For $\alpha \ge 0$, $\Delta > 2$. In general $\Delta - 2 = \frac{\sinh\kappa}{\kappa} (2\kappa \tanh\frac\kappa2 + \alpha)$, and $\kappa \tanh\frac\kappa2$ increases from $0$ to $\infty$. So for $\alpha < 0$ there is exactly one $\kappa_0 > 0$ with $\Delta = 2$, $\Delta > 2$ for $\kappa > \kappa_0$, and the spectrum starts at $-\kappa_0^2$.
:::

::: solution exr:essp-box-sech
With $h = 10^{-3}$:

| $L$ | $E_0$ | $E_1$ | $E_2$ | $E_3$ |
| --- | --- | --- | --- | --- |
| $5$ | $-3.999999993$ | $-0.998908784$ | $0.19406665$ | $0.72168811$ |
| $10$ | $-4.000000191$ | $-1.000000320$ | $0.03405031$ | $0.13509834$ |
| $20$ | $-4.000000191$ | $-1.000000369$ | $0.00720722$ | $0.02880429$ |
| $40$ | $-4.000000191$ | $-1.000000369$ | $0.00166456$ | $0.00665767$ |

The errors of $E_0$ and $E_1$ for $L \ge 20$ are those of the difference quotient; they fall by $4$ when $h$ is halved. The prediction $(\frac{m\pi}{2(L - 3/2)})^2$ is $0.20142$, $0.034151$, $0.0072094$, $0.0016646$ for $m = 1$ and $0.80568$, $0.13660$, $0.028837$, $0.0066585$ for $m = 2$, close to $E_2$ and $E_3$ for large $L$.

For $k > 0$, $u_k = (3t^2 - 3ikt - 1 - k^2) e^{ikx}$ is $(1 - ik)(2 - ik) e^{ikx}$ near $+\infty$ and $(1 + ik)(2 + ik) e^{ikx}$ near $-\infty$, up to $O(e^{-2|x|})$. Write $(1 - ik)(2 - ik) = \rho e^{-i\beta}$ with $\beta = \arctan k + \arctan\frac k2$. The real solutions are $\operatorname{Re}(e^{i\gamma} u_k)$, and the Dirichlet conditions at $\pm L$ give $\cos(kL - \beta + \gamma) = 0 = \cos(-kL + \beta + \gamma)$, so $2(kL - \beta) = m\pi$. For small $k$, $\beta \approx \frac32 k$, so $k (2L - 3) \approx m\pi$.
:::

::: solution exr:essp-lean-compact
```lean
import Mathlib

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]

theorem isCompactOperator_of_sub (S T : E →L[ℂ] E) (hS : IsCompactOperator S)
    (hTS : IsCompactOperator (T - S)) : IsCompactOperator T := by
  have h := hS.add hTS
  have e : (⇑S + ⇑(T - S) : E → E) = ⇑T := by
    ext x
    simp
  rwa [e] at h

theorem isCompactOperator_sub_trans (A C D : E →L[ℂ] E)
    (hCA : IsCompactOperator (C - A)) (hDC : IsCompactOperator (D - C)) :
    IsCompactOperator (D - A) := by
  have h := hDC.add hCA
  have e : (⇑(D - C) + ⇑(C - A) : E → E) = ⇑(D - A) := by
    ext x
    simp
  rwa [e] at h
```

`IsCompactOperator` is a property of the function, so `hS.add hTS` is about the pointwise sum $S + (T - S)$, and `simp` shows that this function is $T$. The relation is reflexive, since $0$ is compact, and symmetric by `IsCompactOperator.neg`; the second theorem makes it transitive. For bounded self-adjoint $A$ and $C$ with $C - A$ compact, part 2 of @thm:essp-weyl gives $\sigma_{ess}(C) = \sigma_{ess}(A)$, so $\sigma_{ess}$ is constant on each class.

The code was checked with Lean 4.36.0 and Mathlib.
:::
