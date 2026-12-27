---
title: Solutions
---

## Check yourself

::: answer chk:fred-examples
1. Here $\int_0^1 y \cdot y \, dy = \frac13$, so $(1 - \frac{\lambda}{3}) c = \frac13$ and $c = \frac{1}{3 - \lambda}$. The solution is $f = x + \frac{\lambda x}{3 - \lambda} = \frac{3 x}{3 - \lambda}$.
2. Yes, since $\int_0^1 y (y^2 - \frac12) \, dy = \frac14 - \frac14 = 0$. The solutions are $f = x^2 - \frac12 + t x$ for $t \in \mathbb{K}$.
3. $B_{11} = \int_0^1 1 = 1$, $B_{12} = B_{21} = \int_0^1 x \, dx = \frac12$ and $B_{22} = \int_0^1 x^2 \, dx = \frac13$.
:::

::: answer chk:fred-compact
1. Yes, of rank $1$: the operator is $x \mapsto f_1(x) \, y_1$ with $f_1(x) = x_1$ and $y_1 = e_1 + e_2$.
2. Yes. $Q^{-1}$ and $Q$ are bounded, so $Q^{-1} T Q$ is compact by @prop:fred-ideal.
3. $S^* S = I$, which is not compact, since the closed unit ball of $\ell^2$ is not compact (@cor:nsp-compact-ball). $S S^* x = (0, x_2, x_3, \ldots)$, so $(I - S S^*) x = x_1 e_1$. This operator has rank $1$, and it is compact.
:::

::: answer chk:fred-schauder
1. For $y \in \ell^1$ and $x \in c_0$, $(D' y)(x) = y(D x) = \sum_n y_n x_n / n$. So $D'$ is the diagonal operator on $\ell^1$ with the entries $1/n$. It is compact, by @thm:fred-schauder or by @exr:fred-diagonal.
2. $c = \int_0^1 x \, d\delta_{1/2}(x) = \frac12$, so $A' \delta_{1/2}$ is the measure with the density $\frac{y}{2}$.
3. $S'$ is not compact, by the converse half of @thm:fred-schauder. By the remark after the proof, $S^*$, the left shift, is not compact either. Directly, $S^* e_{n+1} = e_n$, and $(e_n)$ has no convergent subsequence.
:::

::: answer chk:fred-riesz
1. $z - T = 0$, so its kernel is the whole space, of infinite dimension. There is no contradiction, since $\frac12 I$ is not compact on an infinite-dimensional space (@cor:nsp-compact-ball).
2. $e_2$: $(I - T) e_2 = -e_1 \ne 0$ and $(I - T)^2 e_2 = -(I - T) e_1 = 0$.
3. $(z - T)^2 = z^2 - 2 z T + T^2 = z^2 (I - \frac{2}{z} T)$. So $T_2 = \frac{2}{z} T$, and $T_2 = 2 T$ for $z = 1$.
:::

::: answer chk:fred-alternative
1. Yes. $T'$ is compact on the Banach space $X^*$ by @thm:fred-schauder. By part 2 of @thm:fred-alternative, $\dim \ker(z - T') = \dim \ker(z - T) = 0$. So $z - T'$ is injective, and it is onto by part 1, applied to $T'$.
2. The condition is $\int_0^1 y (a + y) \, dy = \frac{a}{2} + \frac13 = 0$, so $a = -\frac23$.
3. The system is $(I - \lambda u v^{\mathsf{T}}) f = g$ with $u_i = x_i$ and $v_j = w_j x_j$, and its determinant is $1 - \lambda \sum_j w_j x_j^2 = 1 - 2 (\frac13 + \frac{h^2}{6}) = \frac{1 - h^2}{3}$. It is $0$ only for $h = 1$, that is, for $n = 2$ nodes.
:::

::: answer chk:fred-spectrum
1. Yes. The diagonal operator on $\ell^2$ with the entries $1/n$ is compact. Its eigenvalues are the numbers $1/n$, and $0$ lies in the spectrum by part 3 of @thm:fred-spectrum. By part 1 there are no other points. The interval $[0, 1]$ is not countable, so it is not the spectrum of a compact operator, by part 2.
2. If $T x = z x$ with $x \ne 0$, then $z x = T^2 x = z^2 x$, so $z = 0$ or $z = 1$. By part 1 of @thm:fred-spectrum, $\sigma(T) \subseteq \{0, 1\}$. On a space of infinite dimension $\sigma(T)$ is $\{0\}$ or $\{0, 1\}$, and on a nonzero space of finite dimension it can also be $\{1\}$, for $T = I$. A vector $y$ lies in the range of $T$ exactly when $T y = y$, so the range is $\ker(I - T)$, of finite dimension by @thm:fred-riesz.
3. Only for $\lambda = \pi^2$. For $\lambda \ne n^2 \pi^2$ the solution is unique, and it is $\frac{\sin(\pi x)}{1 - \lambda / \pi^2}$. The kernel of $K$ is symmetric and real, so $K^* = K$. For $\lambda = n^2 \pi^2$ the equation is solvable exactly when $\sin(\pi x)$ is orthogonal to $\sin(n \pi x)$, by @prop:fred-solvability. This fails only for $n = 1$.
:::

::: answer chk:fred-index
1. $P$ is not a Fredholm operator, since its kernel, the set of the $x$ with $x_1 = 0$, has infinite dimension. $I - P$ has the kernel spanned by $e_1$ and the range of codimension $1$, so it is a Fredholm operator with index $0$.
2. Yes. The index is $0$ and the kernel is $\{0\}$, so the cokernel is $\{0\}$ and $F$ is onto. Its inverse is bounded by @thm:omap-bounded-inverse.
3. Yes. The restriction is $F \iota$, where $\iota$ is the inclusion of $X_1$, with index $-c$. By @prop:fred-index-product the index is $\operatorname{ind} F - c$.
:::

::: answer chk:fred-fixed-point
1. The norm, the square root and the shift are continuous, so $f$ is continuous. Also $\lVert f(x) \rVert^2 = 1 - \lVert x \rVert^2 + \lVert x \rVert^2 = 1$. If $f(x) = x$, then $\lVert x \rVert = 1$, so $x_1 = 0$, and then $x_2 = x_1 = 0$, $x_3 = x_2 = 0$, and so on. So $x = 0$, against $\lVert x \rVert = 1$. The ball is closed, bounded and convex, but it is not compact, and $f(D)$ is not relatively compact: $f(e_n) = e_{n+1}$.
2. For $a > 0$, $u = 0$ on $[0, a]$ and $u = (t - a)^2$ for $t \ge a$. It is continuously differentiable, and $u' = 2 (t - a) = 2 \sqrt{u}$ for $t \ge a$.
3. The right side is a constant $c$, so $u = c$ with $c = \sin c$. Since $|\sin c| < |c|$ for $c \ne 0$, the only solution is $u = 0$.
:::

## Exercises

::: solution exr:fred-degenerate-rank
1. $T f = \sum_i \big( \int_0^1 b_i f \big) a_i$ lies in the span of the $a_i$. Let the $b_i$ be linearly independent. The map $f \mapsto (\int_0^1 b_1 f, \dots, \int_0^1 b_m f)$ onto $\mathbb{K}^m$ is onto. Otherwise a nonzero $c \in \mathbb{K}^m$ has $\int_0^1 \big( \sum_i c_i b_i \big) f = 0$ for each $f$, and $f = \overline{\sum_i c_i b_i}$ gives $\sum_i c_i b_i = 0$. So each $\sum_i \gamma_i a_i$ lies in the range.
2. $(x + y)^2 = x^2 \cdot 1 + x \cdot 2 y + 1 \cdot y^2$, with $a = (x^2, x, 1)$ and $b = (1, 2 y, y^2)$. Both triples are linearly independent, so the range is the span of $1, x, x^2$, and the rank is $3$.
3. $K \sin(n \pi x) = \frac{\sin(n \pi x)}{n^2 \pi^2}$ by Section 9.6. So the range contains the functions $\sin(n \pi x)$ for $n \ge 1$, which are linearly independent.
:::

::: solution exr:fred-diagonal
Let $d_n \to 0$, and let $d^{(N)}$ keep the first $N$ entries of $d$ and replace the others by $0$. Then $T_{d^{(N)}}$ has finite rank, and $\lVert T_d - T_{d^{(N)}} \rVert = \sup_{n > N} |d_n| \to 0$. So $T_d$ is compact by @prop:asc-compact-limit. Conversely, let $d_n \not\to 0$. There are $\varepsilon > 0$ and $n_1 < n_2 < \cdots$ with $|d_{n_k}| \ge \varepsilon$. Then $T_d e_{n_k} = d_{n_k} e_{n_k}$, and $\lVert d_{n_k} e_{n_k} - d_{n_j} e_{n_j} \rVert \ge \varepsilon$ for $k \ne j$, in each of the spaces. So the image of the bounded sequence $(e_{n_k})$ has no convergent subsequence, and $T_d$ is not compact.
:::

::: solution exr:fred-distance-compact
1. $e_n \rightharpoonup 0$ by @prop:wtop-orthonormal, so $T e_n \to 0$ by @prop:fred-weak-to-norm. Then $\lVert S - T \rVert \ge \lVert S e_n - T e_n \rVert \ge 1 - \lVert T e_n \rVert \to 1$.
2. $\lVert u_n \rVert^2 = n \cdot \frac1n = 1$. For $g \in L^2[0, 1]$, the Cauchy-Schwarz inequality gives $|\langle g, u_n \rangle| \le \sqrt{n} \cdot \frac{1}{\sqrt n} \big( \int_{1 - 1/n}^1 |g|^2 \big)^{1/2}$, which tends to $0$ by dominated convergence. By @thm:hilb-riesz-frechet these are all the functionals, so $u_n \rightharpoonup 0$. Next, $(1 - \frac1n)^2 \le \lVert M u_n \rVert^2 = n \int_{1 - 1/n}^1 x^2 \, dx \le 1$, so $\lVert M u_n \rVert \to 1$. As in part 1, $\lVert M - T \rVert \ge \lVert M u_n \rVert - \lVert T u_n \rVert \to 1$.
:::

::: solution exr:fred-sum-kernel
1. Write $x + y = x \cdot 1 + 1 \cdot y$, with $a_1 = x$, $b_1 = 1$, $a_2 = 1$ and $b_2 = y$. Then
$$ B = \begin{pmatrix} \frac12 & 1 \\ \frac13 & \frac12 \end{pmatrix} , \qquad \det(I - \lambda B) = 1 - \lambda - \frac{\lambda^2}{12} , \qquad r = \Big( 1, \frac12 \Big) . $$
If the determinant $\Delta$ is not $0$, Cramer's rule gives $c_1 = \frac{1}{\Delta}$ and $c_2 = \frac{1}{\Delta} \big( \frac12 + \frac{\lambda}{12} \big)$, so
$$ f = 1 + \lambda \, \frac{x + \frac12 + \frac{\lambda}{12}}{1 - \lambda - \frac{\lambda^2}{12}} . $$
$\Delta = 0$ for $\lambda = -6 \pm 4 \sqrt3$. Then the matrix has rank $1$, and its second column $(-\lambda, 1 - \frac{\lambda}{2})$ is not $0$. The determinant of $r$ and this column is $1 - \frac{\lambda}{2} + \frac{\lambda}{2} = 1 \ne 0$, so $r$ is not in the range, and there is no solution. There is never more than one solution.
2. A solution of $(I - \lambda_0 B) c = 0$ has $c_1 = \frac{3 (1 - \lambda_0 / 2)}{\lambda_0} c_2 = \sqrt3 \, c_2$, since $1 - \frac{\lambda_0}{2} = 4 - 2 \sqrt3$ and $\lambda_0 = 2 \sqrt3 (2 - \sqrt3)$. So the kernel is spanned by $h = x + \frac{1}{\sqrt3}$. The kernel is symmetric, so by Section 9.5 the equation is solvable exactly when $\int_0^1 (a + b x) \, h(x) \, dx = 0$, that is, $a \big( \frac12 + \frac{1}{\sqrt3} \big) + b \big( \frac13 + \frac{1}{2 \sqrt3} \big) = 0$. The second bracket is $\frac{1}{\sqrt3}$ times the first, so the condition is $a + \frac{b}{\sqrt3} = 0$.
:::

::: solution exr:fred-shift-powers
1. By @prop:fred-shift-index and @prop:fred-index-product, $\operatorname{ind} S^k = k \operatorname{ind} S = -k$ and $\operatorname{ind} (S^*)^k = k$.
2. By @prop:fred-index-product, $S^j (S^*)^k$ is a Fredholm operator with index $k - j$. For $j = k$, $S^k$ is injective, so the kernel is $\ker (S^*)^k = \operatorname{span}(e_1, \dots, e_k)$.
3. By @thm:fred-index-stable, $S^k + T$ is a Fredholm operator with index $-k \ne 0$. An invertible operator has index $0$.
:::

::: solution exr:fred-ideal-hilbert
1. If $T$ is compact, so is $T^* T$, by @prop:fred-ideal. Conversely, let $T^* T$ be compact, and let $\lVert x_n \rVert \le 1$. A subsequence has $T^* T x_{n_k}$ convergent. Then
$$ \lVert T (x_{n_k} - x_{n_j}) \rVert^2 = \langle x_{n_k} - x_{n_j}, T^* T (x_{n_k} - x_{n_j}) \rangle \le 2 \lVert T^* T x_{n_k} - T^* T x_{n_j} \rVert \to 0 , $$
so $(T x_{n_k})$ is a Cauchy sequence, and it converges.
2. Take $A \in \mathcal{J}$ and $x_0$ with $y_0 = A x_0 \ne 0$. Put $P x = \langle u, x \rangle x_0$ and $Q y = \langle y_0, y \rangle v / \lVert y_0 \rVert^2$, both bounded. Then $Q A P x = \langle u, x \rangle Q y_0 = \langle u, x \rangle v$, and $Q A P \in \mathcal{J}$. An operator of finite rank is $x \mapsto \sum_i f_i(x) y_i$ with $f_i = \langle u_i, \cdot \rangle$ by @thm:hilb-riesz-frechet, a finite sum of such operators.
3. By @prop:fred-finite-rank-limit each compact operator on $\ell^2$ is a limit in norm of operators of finite rank. They lie in $\mathcal{J}$ by part 2, and $\mathcal{J}$ is closed.
:::

::: solution exr:fred-rank-two-spectrum
1. $T f = \sum_i c_i(f) \, a_i$ with $c_i(f) = \int_0^1 b_i f$. Let $T f = z f$ with $f \ne 0$. Then $f = z^{-1} \sum_j c_j(f) a_j$, and $c_i(f) = z^{-1} \sum_j B_{ij} c_j(f)$. So $B c(f) = z \, c(f)$, and $c(f) \ne 0$ since $f \ne 0$. Conversely, let $B c = z c$. Then $f = \sum_j c_j a_j$ has $c(f) = B c$, and $T f = \sum_i (B c)_i a_i = z f$. Since the $a_i$ are linearly independent, $c \mapsto \sum_j c_j a_j$ is an injective linear map of $\ker(z - B)$ into $\ker(z - T)$, and $f \mapsto c(f)$ is an injective linear map in the other direction. So the dimensions agree.
2. $\cos(x - y) = \cos x \cos y + \sin x \sin y$, and with the integrals over $[0, 2\pi]$, $B = \pi I$. So $\pi$ is the only nonzero eigenvalue, with the eigenspace spanned by $\cos x$ and $\sin x$. Also $0 \in \sigma(T)$ by part 3 of @thm:fred-spectrum, with the eigenspace of the $f$ orthogonal to $\cos x$ and $\sin x$. So $\sigma(T) = \{0, \pi\}$.
:::

::: solution exr:fred-power-compact
1. $Q = \sum_{j=0}^{m-1} z^{m-1-j} T^j$. The sum $(z - T) Q$ telescopes to $z^m - T^m$, and $Q$ commutes with $T$.
2. For $0 \le t \le 1$ let $Q_t = \sum_{j=0}^{m-1} z^{m-1-j} t^j T^j$. Then $(z - t T) Q_t = Q_t (z - t T) = z^m - t^m T^m$. For $t = 0$ this is $z^m$. For $t > 0$ it is $t^m \big( (z/t)^m - T^m \big)$, a Fredholm operator by item 2 of Section 9.7. So $\ker(z - t T)$ lies in a space of finite dimension, and $\operatorname{ran}(z - t T)$ contains a space of finite codimension. Thus each $z - t T$ is Fredholm. As in the proof of @thm:fred-index-stable, @prop:fred-open makes the index locally constant on $[0, 1]$, and so constant. At $t = 0$ it is $0$.
3. With index $0$, $\dim \ker(z - T) = \dim \operatorname{coker}(z - T)$, so $z - T$ is injective exactly when it is onto. So each $z \ne 0$ in $\sigma(T)$ is an eigenvalue. If $T x = z x$, then $T^m x = z^m x$. By @thm:fred-spectrum, $T^m$ has only finitely many eigenvalues $w$ with $|w| \ge \varepsilon^m$, and each has $m$ roots of order $m$. So $T$ has only finitely many eigenvalues with $|z| \ge \varepsilon$.
4. $T(0, e_n) = (e_n, 0)$, with no convergent subsequence, so $T$ is not compact. $T^2(x, y) = T(y, 0) = (0, 0)$. For $z \ne 0$, $(z - T)(z^{-1} + z^{-2} T) = I - z^{-2} T^2 = I$, and the factors commute. $T$ is not injective, so $\sigma(T) = \{0\}$.
:::

::: solution exr:fred-alternative-index
1. The range $R$ of $I - T$ is closed by @thm:fred-riesz. The first half of the proof of part 2 of @prop:fred-solvability shows that the codimension of $R$ is at most $\dim R^0 = \dim \ker(I - T')$. By @thm:fred-schauder, $T'$ is compact, so this dimension is finite by @thm:fred-riesz.
2. With part 1 and @thm:fred-riesz, $I - t T$ is a Fredholm operator for each $t$. Its index is locally constant in $t$ by @prop:fred-open, so constant on $[0, 1]$. At $t = 0$ it is $\operatorname{ind} I = 0$.
3. Since $\dim \ker(I - T) = \dim \operatorname{coker}(I - T)$, $I - T$ is injective exactly when it is onto, and @thm:omap-bounded-inverse bounds the inverse. For $z \ne 0$ apply this to $T / z$.
4. Let $k$ be the codimension of $R$, with $X = R \oplus \operatorname{span}(x_1, \dots, x_k)$. Each $f \in R^0$ is fixed by $f(x_1), \dots, f(x_k)$, so $\dim R^0 \le k$. With part 1, $k = \dim R^0 = \dim \ker(I - T')$, since $R^0 = \ker(I - T')$. By part 2, $\dim \ker(I - T) = k$. For $z \ne 0$ apply this to $T / z$, since $\ker(z - T') = \ker(I - (T/z)')$. The proofs of @prop:fred-open and @prop:fred-index-product use only linear algebra, the bounded inverse theorem, the Neumann series and @prop:hahn-finite-complemented, so no step uses @thm:fred-alternative.
:::

::: solution exr:fred-schauder-weak-star
1. $T(X)$ is the union of the sets $T(n \overline{B}_X)$. Each is relatively compact, so totally bounded, and it has a countable dense subset made of finite $\frac1k$-nets. So $T(X)$ is separable, and so is its closure.
2. The restrictions of the $g_n$ to $Y_0$ form a bounded sequence in $Y_0^*$. By @prop:wtop-sequential, a subsequence converges weak-star in $Y_0^*$, that is, at each point of $Y_0$.
3. Let $L$ be the closure of $T(\overline{B}_X)$, compact and contained in $Y_0$, and let $\lVert g_n \rVert \le c$ with $c > 0$. Given $\varepsilon > 0$, take a finite $\frac{\varepsilon}{3 c}$-net $y_1, \dots, y_r$ of $L$, and $k_0$ with $|g_{n_k}(y_i) - g_{n_j}(y_i)| < \frac{\varepsilon}{3}$ for $k, j \ge k_0$ and each $i$. For $y \in L$ take $y_i$ with $\lVert y - y_i \rVert < \frac{\varepsilon}{3 c}$. Then $|g_{n_k}(y) - g_{n_j}(y)| < \varepsilon$. So $\lVert T' g_{n_k} - T' g_{n_j} \rVert = \sup_{\lVert x \rVert \le 1} |(g_{n_k} - g_{n_j})(T x)| \le \varepsilon$, and $(T' g_{n_k})$ converges in the Banach space $X^*$.
4. Parts 1 to 3 for $S' \in B(Y^*, X^*)$ show that $S''$ is compact. As in the proof of @thm:fred-schauder, $J_Y S = S'' J_X$ for the canonical embeddings, so $J_Y(S(B_X))$ lies in $S''$ of the unit ball of $X^{**}$, and it is totally bounded. Since $J_Y$ is an isometry (@prop:hahn-bidual-isometry), $S(B_X)$ is totally bounded, and its closure in the complete space $Y$ is compact (@cor:cpt-closed-totally-bounded).
:::

::: solution exr:fred-coordinate-projections
1. $\lVert y - P_n y \rVert$ is the norm of the tail of $y$, which tends to $0$, and $\lVert I - P_n \rVert \le 2$. Given $\varepsilon > 0$, take a finite $\varepsilon$-net $y_1, \dots, y_r$ of $L$ and $N$ with $\lVert y_i - P_n y_i \rVert < \varepsilon$ for $n \ge N$ and each $i$. For $y \in L$ and $\lVert y - y_i \rVert < \varepsilon$, $\lVert y - P_n y \rVert \le \lVert (I - P_n)(y - y_i) \rVert + \lVert y_i - P_n y_i \rVert < 3 \varepsilon$.
2. Let $L$ be the closure of $T(\overline{B}_Z)$, compact since $X$ is complete. Then $\lVert T - P_n T \rVert = \sup_{\lVert z \rVert \le 1} \lVert (I - P_n) T z \rVert \le \sup_{y \in L} \lVert y - P_n y \rVert \to 0$, and $P_n T$ has rank at most $n$.
3. $(T - T P_n) x = \big( \sum_{k > n} x_k \big) e_1$, which has norm at most $\lVert x \rVert_1$, and norm $1$ for $x = e_{n+1}$. So $\lVert T - T P_n \rVert = 1$, although $T$ has rank $1$.
:::

::: solution exr:fred-fredholm1903
1. $k(x_i, x_j) = \sum_l a_l(x_i) b_l(x_j)$, so the matrix $(k(x_i, x_j))$ is the product of the $n \times m$ matrix $(a_l(x_i))$ and the $m \times n$ matrix $(b_l(x_j))$. By the Cauchy-Binet formula its determinant is $\sum_S \det(a_s(x_i))_{i, s \in S} \det(b_s(x_j))_{s \in S, j}$, over the sets $S \subseteq \{1, \dots, m\}$ with $n$ elements. Expand both determinants over the bijections $\sigma, \tau$ of $\{1, \dots, n\}$ onto $S$, and integrate. The term of $\sigma$ and $\tau$ gives $\operatorname{sgn} \sigma \operatorname{sgn} \tau \prod_i B_{\tau(i) \sigma(i)}$. For fixed $\sigma$, the sum over $\tau$ is the principal minor $\det(B_{s t})_{s, t \in S}$. There are $n!$ bijections $\sigma$. So $c_n = n! \, e_n(B)$, where $e_n(B)$ is the sum of the principal minors of size $n$, and $e_n(B) = 0$ for $n > m$. Since $\det(I + t B) = \sum_n t^n e_n(B)$, $d(\lambda) = \det(I - \lambda B)$.
2. $B = \begin{pmatrix} 1 & \frac12 \\ \frac12 & \frac13 \end{pmatrix}$ from @chk:fred-examples, so $d(\lambda) = (1 - \lambda)(1 - \frac{\lambda}{3}) - \frac{\lambda^2}{4} = 1 - \frac{4 \lambda}{3} + \frac{\lambda^2}{12}$. Directly, $c_1 = \int_0^1 (1 + x^2) \, dx = \frac43$, and
$$ c_2 = \int_0^1 \!\! \int_0^1 \big( (1 + x^2)(1 + y^2) - (1 + x y)^2 \big) \, dx \, dy = \int_0^1 \!\! \int_0^1 (x - y)^2 \, dx \, dy = \frac16 . $$
The matrices $(k(x_i, x_j))$ have rank at most $2$, so $c_n = 0$ for $n \ge 3$, and $d(\lambda) = 1 - \frac43 \lambda + \frac{1}{12} \lambda^2$ again.
3. The columns of $(k(x_i, x_j))$ have the length at most $\sqrt{n} \, \beta$, so $|\det| \le n^{n/2} \beta^n$, and $|c_n| \le n^{n/2} \beta^n$. Since $e^n \ge n^n / n!$, $n! \ge (n/e)^n$. So the term of order $n$ of $d(\lambda)$ has the absolute value at most $(e \, \beta \, |\lambda| / \sqrt{n})^n$. Its root of order $n$ tends to $0$, so the series converges for each $\lambda$, and $d$ is entire.
:::

::: solution exr:fred-riesz1918
Put $U = I - T$.

1. Let $q$ be as given. $U$ maps $R_q$ onto $R_{q+1} = R_q$. Suppose that $y \ne 0$ lies in $R_q \cap N_1$. As in the proof of part 1 of @thm:fred-alternative, there are $y_k \in R_q$ with $U^{k-1} y_k = y$, and then $y_k \in N_k$, $y_k \notin N_{k-1}$, against @prop:fred-chains. So $R_q \cap N_1 = \{0\}$. If $x \in N_{q+1}$, then $U^q x \in R_q \cap N_1$, so $x \in N_q$. Thus $N_{q+1} = N_q$, and $p \le q$. Next, for $x \in X$, $U^q x \in R_q = R_{2 q}$, say $U^q x = U^{2 q} y$. Then $x - U^q y \in N_q$, so $X = N_q + R_q$. Since $N_q = N_p$, each $x = n + r$ with $n \in N_p$ and $r \in R_q$ has $U^p x = U^p r \in R_{p + q} \subseteq R_{p+1}$. So $R_p = R_{p+1}$, and $q \le p$.
2. By part 1, $X = N_p + R_p$. If $x \in N_p \cap R_p$, then induction on $k$ with $R_p \cap N_1 = \{0\}$ gives $N_k \cap R_p = \{0\}$, so $x = 0$. $U$ commutes with $U^p$, so it maps $N_p$ into $N_p$ and $R_p$ into $R_{p+1} = R_p$. The same holds for $T = I - U$.
3. $U$ maps $R_p$ onto $R_{p+1} = R_p$, and it is injective there since $R_p \cap N_1 = \{0\}$. $R_p$ is closed by @thm:fred-riesz, so the inverse is bounded by @thm:omap-bounded-inverse. $U^p = 0$ on $N_p$ by definition.
4. $p = 3$, $N_3 = \operatorname{span}(e_1, e_2, e_3)$, and $R_3$ is the set of the $x$ with $x_1 = x_2 = x_3 = 0$.
:::

::: solution exr:fred-nystrom-compute
1. Call `Nystrom(func(x, y float64) float64 { return x * y }, func(float64) float64 { return 1 }, lambda, Trapezoid(n))`, and compare the value at $1$ with $1 + \frac{3 \lambda}{2 (3 - \lambda)}$. The program gives these errors.

| $\lambda$ | $n = 10$ | $n = 100$ | $n = 1000$ |
| --- | --- | --- | --- |
| $1$ | $2.322 \cdot 10^{-3}$ | $1.913 \cdot 10^{-5}$ | $1.879 \cdot 10^{-7}$ |
| $2$ | $3.750 \cdot 10^{-2}$ | $3.061 \cdot 10^{-4}$ | $3.006 \cdot 10^{-6}$ |
| $2.9$ | $9.485$ | $6.445 \cdot 10^{-2}$ | $6.320 \cdot 10^{-4}$ |

Each step divides $h$ by about $10$ and the error by about $100$. By Section 9.5 the Nyström value at $1$ is $1 + \frac{\lambda}{2} / (\Delta - \frac{\lambda h^2}{6})$ with $\Delta = 1 - \frac{\lambda}{3}$. So the error is
$$ \frac{\lambda}{2} \cdot \frac{\lambda h^2 / 6}{\Delta \, (\Delta - \lambda h^2 / 6)} \approx \frac{\lambda^2 h^2}{12 \Delta^2} = C h^2 , \qquad C = \frac{3 \lambda^2}{4 (3 - \lambda)^2} . $$
$C$ is $0.1875$, $3$ and $630.75$ for the three values of $\lambda$. For $\lambda = 1$ and $n = 10$, $C h^2 = 2.315 \cdot 10^{-3}$.

2. $\lambda = 2.9$ is close to the exceptional value $3$, where $I - \lambda A$ is not invertible, and $\Delta = \frac{1}{30}$ is small. The value at $1$ depends on the quadrature through $1 / (\Delta - \frac{\lambda h^2}{6})$, and the derivative of $1 / \Delta$ in $\Delta$ has the size $1 / \Delta^2 = 900$. So the quadrature error $\frac{\lambda h^2}{6}$ is multiplied by about $900 \cdot \frac{\lambda}{2}$, against $\frac94 \cdot \frac{\lambda}{2}$ for $\lambda = 1$. For $n = 10$ the change $\frac{\lambda h^2}{6} \approx 0.006$ is not even small against $\Delta$, so $C h^2 \approx 7.8$ underestimates the error.
:::

::: solution exr:fred-lean
```lean
import Mathlib.Analysis.Normed.Operator.Compact.FredholmAlternative
import Mathlib.Analysis.Complex.Basic

open Module End

example {X : Type*} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X]
    {T : X →L[ℂ] X} (hT : IsCompactOperator T) {c : ℂ} (hc : c ≠ 0) :
    HasEigenvalue (T : End ℂ X) c ∨ c ∈ resolventSet ℂ T :=
  hT.hasEigenvalue_or_mem_resolventSet hc
```

`HasEigenvalue` is stated for the linear map underlying `T`, which the coercion `(T : End ℂ X)` produces. A point of the resolvent set is a point outside the spectrum, so this is part 1 of @thm:fred-spectrum.
:::

::: solution exr:fred-completely-continuous
1. Let $(x_n)$ be bounded. By @thm:wtop-reflexive-ball a subsequence tends weakly to some $x$, and then $T x_{n_k} \to T x$ in norm. So $T$ is compact.
2. By Schur's theorem, $x_n \rightharpoonup x$ in $\ell^1$ gives $x_n \to x$ in norm, so the identity is completely continuous. It is not compact, since the closed unit ball of $\ell^1$ is not compact (@cor:nsp-compact-ball). So part 1 needs reflexivity.
:::

::: solution exr:fred-diagonal-fredholm
1. Let $Z$ be the set of the $n$ with $d_n = 0$. Let $Z$ be finite and $\liminf |d_n| > 0$. Then $|d_n| \ge \delta > 0$ for $n \notin Z$. The kernel of $T_d$ is spanned by the $e_n$ with $n \in Z$. The range is the subspace of the $x$ with $x_n = 0$ for $n \in Z$, since $T_d$ maps this subspace onto itself, with the inverse of entries $1/d_n$. So $T_d$ is Fredholm with index $|Z| - |Z| = 0$. If $Z$ is infinite, the kernel has infinite dimension. If $Z$ is finite and $\liminf |d_n| = 0$, take $n_1 < n_2 < \cdots$ outside $Z$ with $|d_{n_k}| \le 1/k^2$, and $y = \sum_k \frac1k e_{n_k}$. The partial sums of $y$ lie in the range, since $\frac1k e_{n_k} = T_d \big( \frac{1}{k d_{n_k}} e_{n_k} \big)$. But $y = T_d x$ would need $|x_{n_k}| = \frac{1}{k |d_{n_k}|} \ge k$. So the range is not closed, and $T_d$ is not Fredholm, by @lem:fred-closed-range.
2. Let $f_n = \mathbf{1}_{[1/n, 1]} / x$. Then $M f_n = \mathbf{1}_{[1/n, 1]} \to 1$ in $L^2[0, 1]$. But $M f = 1$ needs $f = 1/x$ almost everywhere, which is not in $L^2[0, 1]$. So the range of $M$ is not closed, and $M$ is not Fredholm, by @lem:fred-closed-range.
:::

::: solution exr:fred-bifurcation
1. The right side is $\lambda c x$ with $c = \int_0^1 y \sin u(y) \, dy$. So $u = a x$ with $a = \lambda c$, and then $c = \varphi(a)$. Conversely, each $a$ with $a = \lambda \varphi(a)$ gives the solution $a x$.
2. Since $|\sin s| \le |s|$, with equality only for $s = 0$, $|\varphi(a)| < \int_0^1 y^2 |a| \, dy = \frac{|a|}{3}$ for $a \ne 0$. Then $|a| = |\lambda| |\varphi(a)| < \frac{|\lambda| |a|}{3} \le |a|$ for $|\lambda| \le 3$, which is impossible. So $a = 0$.
3. An integration by parts gives $\varphi(a) = \psi(a) / a^2$ with $\psi(a) = \sin a - a \cos a$, for $a \ne 0$. Since $\psi(0) = 0$ and $\psi'(a) = a \sin a$, $\psi > 0$ on $(0, \pi]$. Also $\psi(\frac{3 \pi}{2}) = -1$, so $\psi$ has a first zero $a^* \in (\pi, \frac{3 \pi}{2})$. On $(0, a^*)$ the function $g(a) = a / \varphi(a) = a^3 / \psi(a)$ is continuous. It tends to $3$ as $a \to 0$, since $\varphi(a) = \frac{a}{3} - \frac{a^3}{30} + \cdots$, and to $\infty$ as $a \to a^*$. By the intermediate value theorem, $g(a) = \lambda$ for some $a \in (0, a^*)$ for each $\lambda > 3$. Then $u = a x \ne 0$ is a solution.
:::
