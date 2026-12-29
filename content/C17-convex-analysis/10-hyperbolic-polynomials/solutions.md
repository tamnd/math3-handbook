---
title: Solutions
---

## Check yourself

::: answer chk:hpbl-opening
(a) In the displayed formula for $81 p$ at $(1, 0)$: $81 - 99 + 12 + 6 = 0$. At $(0, 0)$, $p = \det I = 1$. (b) $\det \begin{pmatrix} 1 + x & y \\ y & 1 - x \end{pmatrix} = 1 - x^2 - y^2$, and its zero set is the unit circle. (c) $\det(I + s M) = (1 + 2 s)(1 - s)$ vanishes at $s = -\frac12$ and $s = 1$ only. The degree drops from $3$ to $2$, and the third point lies on the line at infinity.
:::

::: answer chk:hpbl-definition
(a) $e_2(x - t \mathbf{1}) = 3 t^2 - 2 e_1(x) t + e_2(x) = 3 t^2 - 12 t + 11$, with the roots $2 \pm 1/\sqrt3$, about $2.577$ and $1.423$. (b) $-x = (-3, -4, -1)$ has the eigenvalues $-1 \pm 5$, that is, $4$ and $-6$. This agrees with $\lambda_1(-x) = -\lambda_2(x) = 4$ and $\lambda_2(-x) = -\lambda_1(x) = -6$. (c) No: $p(1, -1) = -1 < 0$. All roots of $p(x - t e) = (x_1 - t)(x_2 + t)$ are real, so $-x_1 x_2$ is hyperbolic in the direction $(1, -1)$.
:::

::: answer chk:hpbl-garding
(a) Here $e_1 = \frac95$ and $e_2 = 1 - \frac15 - \frac15 = \frac35$, so $e_2(x - t \mathbf{1}) = 3 t^2 - \frac{18}{5} t + \frac35 = 3 (t - 1)(t - \frac15)$. Both eigenvalues are positive, so yes. (b) The eigenvalues are $1 \pm \lVert (1, 1) \rVert = 1 \pm \sqrt2$. The smaller is negative, so the point is not in the cone. (c) By @lem:hpbl-scaling, $\lambda_m(-e) = -\lambda_1(e) = -1 < 0$.
:::

::: answer chk:hpbl-concave
(a) $\lambda_2$ is the middle coordinate. It is $0$ at $(1, 0, 0)$ and at $(0, 0, 1)$, but $\frac12$ at their midpoint, so it is not convex. It is $1$ at $(1, 1, 0)$ and at $(0, 1, 1)$, but $\frac12$ at their midpoint $(\frac12, 1, \frac12)$, so it is not concave. (b) $f(u) = \sum_i e^{u_i}$ is convex and symmetric, so @thm:hpbl-spectral-functions applies.
:::

::: answer chk:hpbl-relaxations
(a) $e_1 = 3$ and $e_2 = 2$, so $3 t^2 - 6 t + 2 = 0$, with the roots $1 \pm 1/\sqrt3$. Both are positive, so the point is inside. This fits @lem:hpbl-multiplicity: its multiplicity for $e_3$ is $1$. (b) $\operatorname{mult}_p(x) = 2$, so by @lem:hpbl-multiplicity the multiplicity for $p^{(k)}$ is $\max(2 - k, 0)$. The point is inside for $k = 2$ and $k = 3$.
:::

::: answer chk:hpbl-barrier
(a) $p(x + s h) = \prod_i (x_i + s h_i) = p(x) \prod_i (1 + s h_i / x_i)$, so $\mu_i = h_i / x_i$. (b) $\nabla \varphi(\mathbf{1}) = -\nabla p / p = -\frac13 (2, 2, 2)$, so $\langle \nabla \varphi(\mathbf{1}), \mathbf{1} \rangle = -2 = -m$.
:::

::: answer chk:hpbl-lax
(a) $\det \begin{pmatrix} 4 & 3 \\ 3 & 5 \end{pmatrix} = 11 = 2 + 3 + 6$. (b) $B = \operatorname{diag}(1, -1)$ and $C = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$: then $\det \begin{pmatrix} x + y & z \\ z & x - y \end{pmatrix} = x^2 - y^2 - z^2$. (c) It is the union of the disjoint nonempty open sets $W_+$, $W_-$ and $W_0$ of @ex:hpbl-quartic.
:::

## Exercises

::: solution exr:hpbl-quadratic
$q(x - t e) = q(e) t^2 - 2 t \, x^{\mathsf T} Q e + q(x)$ has degree $2$, and its roots are real exactly when the discriminant $4 (x^{\mathsf T} Q e)^2 - 4 q(e) q(x)$ is $\ge 0$. The eigenvalues are
$$ \lambda_{1,2}(x) = \frac{x^{\mathsf T} Q e \pm \sqrt{(x^{\mathsf T} Q e)^2 - q(x) q(e)}}{q(e)} . $$
:::

::: solution exr:hpbl-eigen
For $e_3$ the eigenvalues are the coordinates $3, 1, 0$. For $e_2$, $e_1(x) = 4$ and $e_2(x) = 3$, so $3 t^2 - 8 t + 3 = 0$, with the roots $(4 \pm \sqrt7)/3$, about $2.215$ and $0.451$. For $e_1$, $e_1(x - t \mathbf{1}) = 4 - 3 t$, with the root $\frac43$. Then $3 \ge 2.215 \ge 1 \ge 0.451 \ge 0$ and $2.215 \ge 1.333 \ge 0.451$.
:::

::: solution exr:hpbl-intersection
$p q$ is homogeneous, and $(p q)(e) = p(e) q(e) > 0$. The roots of $t \mapsto p(x - t e) q(x - t e)$ are those of the two factors, so they are real. The smallest eigenvalue of $x$ for $p q$ is the smaller of the smallest eigenvalues for $p$ and for $q$. It is $\ge 0$ exactly when both are.
:::

::: solution exr:hpbl-curves
(1) Hyperbolic: $x$ is positive at $(1, 0, 0)$, and $x^2 - y^2 - z^2$ is the Lorentz form with $x$ in the role of $t$; use @exr:hpbl-intersection. In the plane $x = 1$ the zero set is the circle $y^2 + z^2 = 1$. (2) Not hyperbolic: at $(0, 0, 1)$ we get $t^2 + 1$. In the plane $x = 1$ the zero set is the hyperbola $2 y^2 - z^2 = 1$. (3) Hyperbolic: the value at $(0, 1, 1)$ is $1$, and
$$ (y - t)(z - t) - x^2 = \det \begin{pmatrix} y - t & x \\ x & z - t \end{pmatrix} $$
has real roots, the eigenvalues of a symmetric matrix. The cone is the set of $(x, y, z)$ with $\begin{pmatrix} y & x \\ x & z \end{pmatrix} \succeq 0$. In the plane $y + z = 2$ put $y = 1 + w$ and $z = 1 - w$; the zero set is the circle $x^2 + w^2 = 1$.
:::

::: solution exr:hpbl-signature
Let $W = \{ x : x^{\mathsf T} Q e = 0 \}$. As $e^{\mathsf T} Q e > 0$, $Q e \ne 0$, so $\dim W = n - 1$ and $e \notin W$. First, $q$ is hyperbolic if and only if $q \le 0$ on $W$. If $q$ is hyperbolic and $x \in W$, @exr:hpbl-quadratic gives $0 \ge q(x) q(e)$. Conversely, write $x = \alpha e + w$ with $\alpha = x^{\mathsf T} Q e / q(e)$ and $w \in W$. Then $q(x) = \alpha^2 q(e) + q(w) \le \alpha^2 q(e)$, so $q(x) q(e) \le (x^{\mathsf T} Q e)^2$.

Since $q(e) > 0$, $Q$ has a positive eigenvalue. If it has two, let $V$ be the span of two orthonormal eigenvectors for them. Then $q > 0$ on $V \setminus \{ 0 \}$, and $\dim V + \dim W > n$ gives a point $0 \ne w \in V \cap W$ with $q(w) > 0$. So $q$ is not hyperbolic.

If $Q$ has exactly one positive eigenvalue, let $N$ be the span of the eigenvectors for the other eigenvalues, so $\dim N = n - 1$ and $q \le 0$ on $N$. Suppose $q(w) > 0$ for some $w \in W$. On the plane $U$ spanned by $e$ and $w$, $q(\alpha e + \beta w) = \alpha^2 q(e) + \beta^2 q(w)$, which is $> 0$ unless $\alpha = \beta = 0$. But $\dim U + \dim N > n$, so $U \cap N$ contains a point $u \ne 0$, with $q(u) > 0$ and $q(u) \le 0$. So $q \le 0$ on $W$, and $q$ is hyperbolic.
:::

::: solution exr:hpbl-product
$r$ is homogeneous of degree $m + k$, and $r(e, f) = p(e) q(f) > 0$. Also
$$ r\big( (x, y) - t (e, f) \big) = p(x - t e) \, q(y - t f) = p(e) q(f) \prod_i (\lambda_i(x) - t) \prod_j (\lambda_j(y) - t) . $$
So all roots are real, and they are the entries of $\lambda(x)$ and $\lambda(y)$. The smallest is $\ge 0$ exactly when $\lambda_m(x) \ge 0$ and $\lambda_k(y) \ge 0$.
:::

::: solution exr:hpbl-monotone
For $g$ as in the hint, $g(x) = g\big( \frac12 \cdot 2 (x + y) + \frac12 \cdot 2 (-y) \big) \le \frac12 g(2 (x + y)) + \frac12 g(-2 y) = g(x + y) + g(-y)$. By @prop:hpbl-sum-largest and @lem:hpbl-scaling, $g = \sigma_k$ is such a function. By @lem:hpbl-scaling with $s = -1$, $\sigma_k(-y) = -(\lambda_m(y) + \dots + \lambda_{m-k+1}(y))$, which is $\le 0$ since $y \in \Lambda_+$. So $\sigma_k(x) \le \sigma_k(x + y)$.
:::

::: solution exr:hpbl-newton
We have $g(t) = \sum_{j=0}^m E_j(u) t^{m-j} = \sum_j \binom{m}{j} \varepsilon_j t^{m-j}$. The proof of @prop:hpbl-derivative shows that the derivative of a polynomial of degree $\ge 1$ with only real roots has only real roots. So
$$ g^{(m-k-1)}(t) = m! \sum_{j=0}^{k+1} \frac{\varepsilon_j \, t^{k+1-j}}{j! \, (k+1-j)!} $$
has degree $k + 1$ and only real roots $\rho_i$. Its reverse $h(t) = t^{k+1} g^{(m-k-1)}(1/t)$ is a constant times $\prod_i (1 - \rho_i t)$, so it has only real roots too. Now
$$ h(t) = m! \sum_{j=0}^{k+1} \frac{\varepsilon_j \, t^j}{j! \, (k+1-j)!} , \qquad h^{(k-1)}(t) = \frac{m!}{2} \big( \varepsilon_{k-1} + 2 \varepsilon_k t + \varepsilon_{k+1} t^2 \big) . $$
If $\varepsilon_{k+1} \ne 0$, this quadratic has only real roots, so its discriminant $4 \varepsilon_k^2 - 4 \varepsilon_{k-1} \varepsilon_{k+1}$ is $\ge 0$. If $\varepsilon_{k+1} = 0$, the inequality reads $\varepsilon_k^2 \ge 0$.
:::

::: solution exr:hpbl-sturm
(1) For $f = t^4 - 1$: $f_1 = 4 t^3$, the remainder of $f$ by $f_1$ is $-1$, so $f_2 = 1$. The signs at $-\infty$ are $+, -, +$ and at $+\infty$ are $+, +, +$. So $f$ has $2 - 0 = 2$ real roots, $\pm 1$. For $f = 3 t^2 - 12 t + 11$: $f_1 = 6 t - 12$, and $f = (\frac12 t - 1) f_1 - 1$, so $f_2 = 1$. The signs are again $+, -, +$ and $+, +, +$, so there are two real roots. (2) The program finds three real roots for each of the 1000 points, as @cor:hpbl-elementary predicts. It counts roots with multiplicity by first splitting off repeated factors. (3) At $x = (1, 0, 0)$ the polynomial is $t^4 - 1$, with $2$ real roots.
:::

::: solution exr:hpbl-minkowski
Let $\mu_1, \dots, \mu_d \ge 0$ be the eigenvalues of $X^{-1/2} Y X^{-1/2}$. Then $\det(X + Y) = \det X \prod_i (1 + \mu_i)$ and $\det Y = \det X \prod_i \mu_i$, so equality means $\big( \prod_i (1 + \mu_i) \big)^{1/d} = 1 + \big( \prod_i \mu_i \big)^{1/d}$. If some $\mu_i = 0$, the right side is $1$, so all $\mu_i = 0$ and $Y = 0$. If all $\mu_i > 0$, look at the proof of @thm:hpbl-root-concave. Equality forces equality in both uses of @prop:lag-am-gm, so all $1/(1 + \mu_i)$ are equal, and all $\mu_i$ equal one number $c$. Then $X^{-1/2} Y X^{-1/2} = c I$ and $Y = c X$. Conversely, $Y = c X$ gives $\det((1 + c) X)^{1/d} = (1 + c) \det(X)^{1/d}$.
:::

::: solution exr:hpbl-rank-one
For vectors $w, v$, multiply out:
$$ \begin{pmatrix} I & 0 \\ v^{\mathsf T} & 1 \end{pmatrix} \begin{pmatrix} I + w v^{\mathsf T} & w \\ 0 & 1 \end{pmatrix} \begin{pmatrix} I & 0 \\ -v^{\mathsf T} & 1 \end{pmatrix} = \begin{pmatrix} I & w \\ 0 & 1 + v^{\mathsf T} w \end{pmatrix} . $$
Taking determinants, $\det(I + w v^{\mathsf T}) = 1 + v^{\mathsf T} w$. With $w = D^{-1} u$, $\det(D + u v^{\mathsf T}) = \det D \det(I + w v^{\mathsf T}) = \det D (1 + v^{\mathsf T} D^{-1} u)$. For $D = \operatorname{diag}(x_1, \dots, x_{n-1})$ with all $x_i \ne 0$, $u = x_n \mathbf{1}$ and $v = \mathbf{1}$:
$$ \det(D + x_n J) = x_1 \cdots x_{n-1} \Big( 1 + x_n \sum_{j<n} \frac{1}{x_j} \Big) = x_1 \cdots x_{n-1} + x_n \sum_{j<n} \prod_{i<n, \, i \ne j} x_i = e_{n-1}(x) . $$
Both sides are polynomials, equal on a dense set, so they are equal everywhere by continuity.
:::

::: solution exr:hpbl-lineality
Let $v \in L$ and $x \in \Lambda_{++}$. By @thm:hpbl-garding, part 2, $p$ is hyperbolic in the direction $x$ with the same cones. By @rem:hpbl-lines, $v \in \Lambda_+ \cap (-\Lambda_+)$, and by the same remark for the direction $x$, all eigenvalues $\mu_i$ of $v$ in the direction $x$ are $0$. By @eq:hpbl-line, $p(x + s v) = p(x) \prod_i (1 + s \mu_i) = p(x)$. So the polynomial $(x, s) \mapsto p(x + s v) - p(x)$ vanishes on the open set $\Lambda_{++} \times \mathbb{R}$. All its derivatives vanish at a point of this set, so all its Taylor coefficients there vanish, and it is zero.

Conversely, if $p(x + s v) = p(x)$ for all $x$ and $s$, take $x = -t e$ and $s = 1$: $p(v - t e) = p(-t e) = (-t)^m p(e)$. By @eq:hpbl-factor all eigenvalues of $v$ are $0$.

By the second description, $L$ is a subspace: if $v, w \in L$, then $p(x + s (v + w)) = p((x + s v) + s w) = p(x + s v) = p(x)$, and $c v \in L$ for each real $c$ in the same way. For $x \in \Lambda_+$ and $v \in L$, $p(x + v - t e) = p(x - t e)$, so $\lambda(x + v) = \lambda(x)$ and $x + v \in \Lambda_+$. With $0 \in L$, $\Lambda_+ + L = \Lambda_+$.
:::

::: solution exr:hpbl-derivative-sdp
By @eq:hpbl-derivatives with $k = 1$ and $\det I = 1$, $D_I \det(X) = E_2(\lambda(X))$. By the remark after @prop:hpbl-nested, the eigenvalues of $X$ for $D_I \det$ are those of $u = \lambda(X)$ for $e_2$ on $\mathbb{R}^3$ in the direction $\mathbf{1}$, the roots of $3 t^2 - 2 e_1(u) t + e_2(u)$. They are real, with the sum $\frac23 e_1(u)$ and the product $\frac13 e_2(u)$. Both are $\ge 0$ exactly when $e_1(u) \ge 0$ and $e_2(u) \ge 0$. Here $e_1(u) = \operatorname{tr} X$ and $2 e_2(u) = (\sum_i u_i)^2 - \sum_i u_i^2 = (\operatorname{tr} X)^2 - \lVert X \rVert_F^2$. So the cone is $\{ X : \operatorname{tr} X \ge \lVert X \rVert_F \}$.

Write $X = Y + \frac{\tau}{3} I$ with $\tau = \operatorname{tr} X$ and $\operatorname{tr} Y = 0$. Then $\lVert X \rVert_F^2 = \lVert Y \rVert_F^2 + \frac{\tau^2}{3}$, and the condition becomes $\lVert Y \rVert_F \le \sqrt{2/3} \, \tau$: a Lorentz cone in the coordinates $(Y, \tau)$. The point $\operatorname{diag}(1, 1, -\frac15)$ has trace $\frac95$ and norm $\sqrt{2.04} < \frac95$, so it lies in the cone, but it is not positive semidefinite.
:::

::: solution exr:hpbl-permanent
(1) Expanding the product, the coefficient of $x_1 x_2 x_3$ is $\sum_\pi a_{1 \pi(1)} a_{2 \pi(2)} a_{3 \pi(3)} = \operatorname{per} A$, and $\partial_1 \partial_2 \partial_3$ of a cubic form is this coefficient. For $x > 0$, the rows of $A$ sum to $1$, so concavity of $\log$ gives $\log \sum_j a_{ij} x_j \ge \sum_j a_{ij} \log x_j$. Add over $i$; the columns sum to $1$, so $\log p(x) \ge \log(x_1 x_2 x_3)$. If some $x_j = 0$, then $p(x) \ge 0 = x_1 x_2 x_3$.

(2) Let $s = \sum_i a_i / b_i = R'(0)/R(0) \ge 0$. By @prop:lag-am-gm, $R(t) = R(0) \prod_i (1 + a_i t / b_i) \le R(0) (1 + s t / 3)^3$ for $t > 0$. If $s = 0$, then $R$ is constant and $c t \le R(0)$ for all $t > 0$, so $c \le 0 = R'(0)$. If $s > 0$, take $t = 3 / (2 s)$: $\frac{3 c}{2 s} \le \frac{27}{8} R(0)$, so $c \le \frac94 R(0) s = \frac94 R'(0)$.

(3) The eigenvalues of $(0, 0, 1)$ for $p$ in the direction $\mathbf{1}$ are the numbers $a_{i3} > 0$, so $(0, 0, 1) \in \Lambda_{++}(p, \mathbf{1})$. By @thm:hpbl-garding, part 2, $p$ is hyperbolic in the direction $(0, 0, 1)$ with the same cones. By @prop:hpbl-derivative, $r = D_{(0, 0, 1)} p$ is hyperbolic in the direction $(0, 0, 1)$. By @prop:hpbl-nested, $\mathbf{1} \in \Lambda_{++}(p, (0, 0, 1)) \subseteq \Lambda_{++}(r, (0, 0, 1))$. By @thm:hpbl-garding, part 2, for $r$, it is hyperbolic in the direction $\mathbf{1}$.

(4) $\beta = \partial_1 \partial_2 q = \partial_1 \partial_2 \partial_3 p = \operatorname{per} A$, and $\alpha, \beta, \gamma \ge 0$ since $p$ has nonnegative coefficients. The quadratic form $r$ is hyperbolic, so by @exr:hpbl-signature its matrix has exactly one positive eigenvalue. If $\beta^2 < 4 \alpha \gamma$, then $q$ is positive definite on the plane $x_3 = 0$. This plane meets the span of the other two eigenvectors in a point $u \ne 0$, with $r(u) > 0$ and $r(u) \le 0$. So $\beta^2 \ge 4 \alpha \gamma$.

Fix $x_1, x_2 > 0$ and let $R(t) = p(x_1, x_2, t) = \prod_i (b_i + a_{i3} t)$, with $b_i = a_{i1} x_1 + a_{i2} x_2 > 0$. By (1), $R(t) \ge x_1 x_2 t$, and $R'(0) = r(x_1, x_2, 0) = q(x_1, x_2)$. By (2), $q(x_1, x_2) \ge \frac49 x_1 x_2$, that is, $\alpha \frac{x_1}{x_2} + \beta + \gamma \frac{x_2}{x_1} \ge \frac49$. The infimum of the left side over $x_1, x_2 > 0$ is $\beta + 2 \sqrt{\alpha \gamma} \le 2 \beta$. So $\operatorname{per} A = \beta \ge \frac29$.

For a doubly stochastic $A$ with some zero entries, apply this to $(1 - s) A + \frac{s}{3} J$ and let $s \to 0$. Equality holds for $A = \frac13 J$, with $\operatorname{per} A = 6/27$.
:::

::: solution exr:hpbl-mixed
*The formula for $P$.* The function $p(s_1 x^1 + \dots + s_m x^m)$ is a homogeneous polynomial of degree $m$ in $s$, so its mixed derivative $\partial_{s_1} \cdots \partial_{s_m}$ is a constant. For $m = 1$, $P(x^1) = p(x^1)$. Let $q(z) = \frac1m D_{x^1} p(z) = \frac1m \partial_{s_1} p(s_1 x^1 + z) \big|_{s_1 = 0}$. Then, for the polarization $P_q$ of $q$,
$$ P_q(x^2, \dots, x^m) = \frac{1}{m!} \, \partial_{s_1} \partial_{s_2} \cdots \partial_{s_m} p\Big( s_1 x^1 + \sum_{i \ge 2} s_i x^i \Big) = P(x^1, \dots, x^m) , $$
where the point $s_1 = 0$ does not matter since the derivative is constant.

*The key inequality.* Let $a, y \in \Lambda_{++}$. By @thm:hpbl-garding, part 2, $p$ is hyperbolic in the direction $a$, and the eigenvalues $\mu_i$ of $y$ in this direction are positive. By @eq:hpbl-factor, $p(y + s a) = p(a) \prod_i (\mu_i + s)$, so $D_a p(y) = p(a) E_{m-1}(\mu)$ and $p(y) = p(a) \prod_i \mu_i$. By @prop:lag-am-gm for the $m$ numbers $\prod_{j \ne i} \mu_j$,
$$ \frac1m E_{m-1}(\mu) \ge \Big( \prod_i \mu_i \Big)^{(m-1)/m} , \qquad \text{so} \qquad \frac1m D_a p(y) \ge p(a)^{1/m} p(y)^{(m-1)/m} . $$

*Induction on $m$.* The case $m = 1$ is an equality. Let $m \ge 2$. By @prop:hpbl-derivative, $q$ is hyperbolic in the direction $x^1$, of degree $m - 1$. By @prop:hpbl-nested, $\Lambda_{++}(p, x^1) \subseteq \Lambda_{++}(q, x^1)$, and $\Lambda_{++}(p, x^1) = \Lambda_{++}(p, e)$ contains $x^2, \dots, x^m$. By induction,
$$ P(x^1, \dots, x^m) = P_q(x^2, \dots, x^m) \ge \prod_{i \ge 2} q(x^i)^{1/(m-1)} . $$
By the key inequality with $a = x^1$, the factor for $i$ is at least $p(x^1)^{1/(m(m-1))} p(x^i)^{1/m}$. There are $m - 1$ factors, so the product is at least $\prod_{i=1}^m p(x^i)^{1/m}$.
:::

::: solution exr:hpbl-branden
(1) $\det(G + t B) = \det G \det(I + t C)$ with $C = G^{-1/2} B G^{-1/2} \succeq 0$. If $\beta_i \ge 0$ are the eigenvalues of $C$, this is $\det G \prod_i (1 + t \beta_i)$, of degree equal to the number of $\beta_i \ne 0$, which is $\operatorname{rank} C = \operatorname{rank} B$.

(2) $h_M(\mathbf{1} + t \mathbf{1}_S) = \sum_B (1 + t)^{\lvert B \cap S \rvert}$. All terms have positive coefficients, so the degree is $\max_B \lvert B \cap S \rvert$, which is $r_M(S)$ by a basic fact on matroids [@branden2011, eq. (4)].

(3) With $G = \sum_i B_i$ and $B_S = \sum_{i \in S} B_i$, $h_M(\mathbf{1} + t \mathbf{1}_S)^N = \det(G + t B_S)$. By (1) and (2), $N r_M(S) = \operatorname{rank} B_S$. If $B_S v = 0$, then $\sum_{i \in S} v^* B_i v = 0$, with $v^*$ the conjugate transpose of $v$. Each term is $0$, and $B_i v = 0$ since $\lVert B_i^{1/2} v \rVert^2 = 0$. So $\ker B_S = \bigcap_{i \in S} \ker B_i$. Taking orthogonal complements, $\operatorname{range} B_S = \sum_{i \in S} \operatorname{range} B_i$.

(4) Let $W = A \cap B$, $I_C = d(AC) + d(BC) - d(ABC) - d(C)$ and $I_D = d(AD) + d(BD) - d(ABD) - d(D)$. Since $d(A) + d(B) - d(AB) = \dim(A \cap B)$ and $d(C) + d(D) - d(CD) = \dim(C \cap D)$, moving terms turns the inequality into
$$ \dim W \le I_C + I_D + \dim(C \cap D) . $$
First, $I_C$ is $\dim((A + C) \cap (B + C)) - \dim C$. This intersection contains $W + C$, so $I_C \ge \dim(W + C) - \dim C = \dim W - \dim(W \cap C)$. In the same way $I_D \ge \dim W - \dim(W \cap D)$. Finally $W \cap C \cap D \subseteq C \cap D$, and
$$ \dim(W \cap C \cap D) = \dim(W \cap C) + \dim(W \cap D) - \dim\big( (W \cap C) + (W \cap D) \big) . $$
The last space lies in $W$, so $\dim(C \cap D) \ge \dim(W \cap C) + \dim(W \cap D) - \dim W$. Adding the three bounds gives $\dim W$.

(5) For $t \ge 0$, $h_{V_8}(\mathbf{1} + t \delta_i) > 0$, since $h_{V_8}$ is a sum of monomials with coefficient $1$. So $\det(I + t A_i) \ne 0$ for $t \ge 0$, and $A_i$ has no negative eigenvalue. Let $P = \sum_i A_i$. Since $h_{V_8}$ is homogeneous of degree 4, $\det(I + t P) = (1 + t)^{4 N}$. So $P$ has the eigenvalue $1$ with multiplicity $4 N$, and its other eigenvalues are $0$. Thus $P$ is the orthogonal projection onto a space $R$ of dimension $4 N$.

From $0 \preceq A_i \preceq P$, $A_i$ is $0$ on $R^\perp$, and so it maps $R$ into $R$. Let $A_i'$ be the matrix of $A_i$ on $R$ in an orthonormal basis of $R$. Then $\sum_i A_i' = I$ and $\det(I + \sum_i x_i A_i) = \det(I + \sum_i x_i A_i') = \det(\sum_i (1 + x_i) A_i')$. With $y = x + \mathbf{1}$ this says $h_{V_8}(y)^N = h_{V_8}(\mathbf{1})^N \det(\sum_i y_i A_i')$. The matrices $A_i'$ have $4 N$ rows, so $B_i = h_{V_8}(\mathbf{1})^{1/4} A_i'$ gives $h_{V_8}(y)^N = \det(\sum_i y_i B_i)$. Here $B_i \succeq 0$ and $\sum_i B_i = h_{V_8}(\mathbf{1})^{1/4} I \succ 0$.

(6) Suppose that $f^N$ has a representation as in (5), and take the $B_i$ of (5). Let $V_i = \operatorname{range} B_i$ and put $A = \sum_{i \in S_3} V_i$, $B = \sum_{i \in S_4} V_i$, $C = \sum_{i \in S_1} V_i$, $D = \sum_{i \in S_2} V_i$. By (3), the dimension of a sum of these spaces is $N$ times the rank of the matching union. The left side of (4) is $N (2 + 2 + 4 + 4 + 4) = 16 N$, and the right side is $N (3 + 3 + 3 + 3 + 3) = 15 N$. This contradicts (4), and it proves the second claim of @thm:hpbl-branden.
:::

::: solution exr:hpbl-lean
By `charpoly_eq`, the characteristic polynomial is $\prod_i (t - \lambda_i)$ with the real eigenvalues $\lambda_i$, so a complex root $z$ equals some $\lambda_i$.
```lean
theorem hpbl_det_hyperbolic {n : Type*} [Fintype n] [DecidableEq n]
    (X : Matrix n n ℝ) (hX : X.IsHermitian) (z : ℂ)
    (hz : (X.charpoly.map (algebraMap ℝ ℂ)).IsRoot z) : z.im = 0 := by
  rw [hX.charpoly_eq] at hz
  simp only [Polynomial.map_prod, Polynomial.map_sub, Polynomial.map_X, Polynomial.map_C,
    Polynomial.IsRoot, Polynomial.eval_prod, Polynomial.eval_sub, Polynomial.eval_X,
    Polynomial.eval_C] at hz
  obtain ⟨i, -, hi⟩ := Finset.prod_eq_zero_iff.mp hz
  rw [sub_eq_zero.mp hi]
  simp
```
:::
