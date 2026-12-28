---
title: Growth at the boundary
---

On the ball $B_2$ let $z$ be a point with $\lvert z \rvert = 1 - d$. By @eq:berg-ball
$$ d^3 \, K_{B_2}(z, z) = \frac{2}{\pi^2 (2 - d)^3} \to \frac{1}{4 \pi^2} = 0.02533 \qquad (d \to 0) . $$ {#eq:berg-ball-growth}
For $d = 0.1$ and $d = 0.01$ the left side is $0.02954$ and $0.02571$. In this section we find such a limit for each bounded pseudoconvex domain at a strongly pseudoconvex boundary point.

Let $\rho$ be a defining function of $\partial\Omega$ near $p$ with $\lvert d\rho(p) \rvert = 1$, for the usual length of the real gradient. The Levi form $L_\rho(p; w)$ on the complex tangent vectors $w$ has $n - 1$ real eigenvalues $\lambda_1, \ldots, \lambda_{n-1}$ in an orthonormal basis. By @lem:plsh-change they do not depend on the choice of $\rho$. For the unit ball $\rho = \frac12 (\lvert z \rvert^2 - 1)$ gives $\lambda_j = \frac12$.

::: theorem thm:berg-boundary (The kernel at a strongly pseudoconvex point) {lean="none: not in Mathlib"}
Let $\Omega \subset \mathbb{C}^n$ be a bounded pseudoconvex open set. Suppose that $\partial\Omega$ is of class $C^2$ near the point $p \in \partial\Omega$, and that $p$ is strongly pseudoconvex. Let $\nu$ be the outer unit normal at $p$ and $\lambda_1, \ldots, \lambda_{n-1}$ the eigenvalues above. Then
$$ \lim_{d \to 0^+} d^{\, n+1} \, K_\Omega(p - d\nu, \, p - d\nu) = \frac{n!}{4 \pi^n} \prod_{j=1}^{n-1} \lambda_j . $$ {#eq:berg-boundary}
For $n = 1$ the product is empty, and the limit is $\frac{1}{4\pi}$.
:::

The plan of the proof is this. First we compute the kernel for the affine images of the ball that touch their tangent plane at $0$ with given eigenvalues. Then we show that only the part of $\Omega$ near $p$ matters. There a change of coordinates puts $\Omega$ between two of the model domains, one inside and one outside (@fig:berg-compare). By monotony the kernel of $\Omega$ lies between the two model kernels.

::: figure fig:berg-compare {fig=n15-berg-compare width=0.6}
The boundary of $\Omega$ near $p$ (thick), in the plane of $\operatorname{Re} w_n$ and one real direction of $w_1$. The outer model domain contains $\Omega$ near $p$, and near $p$ the inner one (gray) lies in $\Omega$.
:::

::: lemma lem:berg-model (The model domains) {lean="none: not in Mathlib"}
Let $a_1, \ldots, a_{n-1}, \mu > 0$ and $q(w) = \operatorname{Re} w_n + \sum_{j<n} a_j \lvert w_j \rvert^2 + \mu \lvert w_n \rvert^2$ on $\mathbb{C}^n$. The set $E = \{ q < 0 \}$ is the image of a ball under an affine map, and
$$ K_E(w, w) = \frac{n!}{4 \pi^n} \, \frac{a_1 \cdots a_{n-1}}{(-q(w))^{n+1}} . $$ {#eq:berg-model}
:::

::: proof
Let $\zeta_j = 2 \sqrt{\mu a_j} \, w_j$ for $j < n$ and $\zeta_n = 2 \mu w_n + 1$. Then $\lvert \zeta \rvert^2 = 1 + 4 \mu \, q(w)$. So this affine map takes $E$ onto $B_n$, and $1 - \lvert \zeta \rvert^2 = 4 \mu (-q)$. The square of the absolute value of its determinant is $4^n \mu^{n+1} a_1 \cdots a_{n-1}$. Now use @thm:berg-transform and @eq:berg-ball.
:::

The number $\mu$ does not appear in the result. This is why the limit in @eq:berg-boundary contains only the eigenvalues in the complex tangent directions.

::: lemma lem:berg-local (Localization) {lean="none: not in Mathlib"}
Let $\Omega$, $p$ be as in @thm:berg-boundary, and let $U$ be an open neighborhood of $p$. Then
$$ \frac{K_{\Omega \cap U}(z, z)}{K_\Omega(z, z)} \to 1 \qquad \text{for } z \to p , \ z \in \Omega . $$ {#eq:berg-local}
:::

::: proof
The quotient is at least 1 by part 5 of @thm:berg-kernel. We need an upper bound.

*A peak function.* By @lem:plsh-strong, whose proof is local, there is a defining function $\rho$ near $p$ whose Levi form at $p$ is positive definite on $\mathbb{C}^n$. Let $P$ be the holomorphic polynomial of degree at most 2 in Taylor's formula at $p$, with $\rho(z) = \operatorname{Re} P(z) + L_\rho(p; z - p) + o(\lvert z - p \rvert^2)$, as in @eq:plsh-second-order. So there are $c, r > 0$ such that the closed ball with center $p$ and radius $r$ lies in $U$ and in the domain of $\rho$, and there
$$ \operatorname{Re} P(z) \le \rho(z) - c \lvert z - p \rvert^2 . $$
The function $h = e^P$ has $h(p) = 1$. For $z \in \Omega$ with $\lvert z - p \rvert \le r$ we have $\lvert h(z) \rvert < 1$. If also $\lvert z - p \rvert \ge \frac r2$, then $\lvert h(z) \rvert \le \eta = e^{-c r^2 / 4} < 1$.

*One equation.* Let $\chi$ be a smooth function with values in $[0, 1]$ and compact support in $\{ \lvert \zeta - p \rvert < r \}$, and $\chi = 1$ for $\lvert \zeta - p \rvert \le \frac r2$. Let $z \in \Omega$ with $\lvert z - p \rvert < \frac r4$, and let $f \in A^2(\Omega \cap U)$ with $\lVert f \rVert \le 1$ and $\lvert f(z) \rvert^2 = K_{\Omega \cap U}(z, z)$. Let $k \in \mathbb{N}$. The form $\alpha = h^k f \, \bar\partial\chi$, continued by 0, is smooth on $\Omega$ with $\bar\partial\alpha = 0$. It is 0 outside of the shell $\frac r2 \le \lvert \zeta - p \rvert \le r$. There $\lvert h \rvert \le \eta$ and $\lvert \zeta - z \rvert \ge \frac r4$.

By part 3 of @thm:dbar-smooth with $\varphi(\zeta) = 2n \log \lvert \zeta - z \rvert$ there is $u \in C^\infty(\Omega)$ with $\bar\partial u = \alpha$ and
$$ \int_\Omega \frac{\lvert u(\zeta) \rvert^2 \, d\lambda(\zeta)}{\lvert \zeta - z \rvert^{2n} (1 + \lvert \zeta \rvert^2)^2} \le \int_\Omega \frac{\lvert \alpha(\zeta) \rvert^2}{\lvert \zeta - z \rvert^{2n}} \, d\lambda(\zeta) \le \Bigl( \frac4r \Bigr)^{2n} \eta^{2k} \, \sup \lvert \bar\partial\chi \rvert^2 . $$
The left side is finite, so $u(z) = 0$ by @lem:dbar-vanish. Since $\Omega$ is bounded, $\lVert u \rVert \le C \eta^k$ with $C$ independent of $z$, $f$ and $k$.

*The end.* The function $F = \chi h^k f - u$ is holomorphic on $\Omega$, with $F(z) = h(z)^k f(z)$ and $\lVert F \rVert \le 1 + C \eta^k$. So
$$ K_\Omega(z, z) \ge \frac{\lvert h(z) \rvert^{2k}}{(1 + C \eta^k)^2} \, K_{\Omega \cap U}(z, z) . $$
Let $z \to p$ for fixed $k$. Then $h(z) \to 1$, and the largest limit value of the quotient in @eq:berg-local is at most $(1 + C \eta^k)^2$. This holds for all $k$, so it is at most 1.
:::

::: proof (Proof of @thm:berg-boundary)
*Coordinates.* A translation and a unitary map do not change the kernel, the distances and the $\lambda_j$. So let $p = 0$, let $\nu$ be the direction of the positive $\operatorname{Re} z_n$ axis, and let the Levi form on the complex tangent space $\{ z_n = 0 \}$ be $\sum_{j<n} \lambda_j \lvert z_j \rvert^2$. Write $z' = (z_1, \ldots, z_{n-1})$. By @eq:plsh-second-order there is a homogeneous holomorphic polynomial $Q$ of degree 2 with
$$ \rho(z) = \operatorname{Re} \bigl( z_n + Q(z) \bigr) + L_\rho(0; z) + o(\lvert z \rvert^2) . $$ {#eq:berg-normal-form}
Let $0 < \varepsilon < \min_j \lambda_j$, or $\varepsilon = 1$ if $n = 1$. The terms of $L_\rho(0; z)$ with one factor $z_n$ or $\bar z_n$ are at most a constant times $\lvert z' \rvert \lvert z_n \rvert$. So there is a number $C$, which depends on $\varepsilon$, with
$$ \Bigl\lvert L_\rho(0; z) - \sum_{j<n} \lambda_j \lvert z_j \rvert^2 \Bigr\rvert \le \frac\varepsilon2 \lvert z' \rvert^2 + C \lvert z_n \rvert^2 . $$

*A term with $\lvert z_n \rvert^2$.* Put $M = C + 2$. Near $0$ the function $\rho + 2 M \rho^2$ has the same sign as $\rho$. Since $\rho^2 = (\operatorname{Re} z_n)^2 + o(\lvert z \rvert^2)$ and $2 (\operatorname{Re} z_n)^2 = \operatorname{Re} z_n^2 + \lvert z_n \rvert^2$, it is
$$ \rho + 2 M \rho^2 = \operatorname{Re} \bigl( z_n + Q(z) + M z_n^2 \bigr) + L_\rho(0; z) + M \lvert z_n \rvert^2 + o(\lvert z \rvert^2) . $$
Let $w' = z'$ and $w_n = z_n + Q(z) + M z_n^2$. By @thm:hsev-inverse this is a biholomorphic map $w = \Phi(z)$ from a neighborhood $U$ of $0$ onto a neighborhood $V$ of $0$, and $\det \Phi'(0) = 1$. As $w = z + O(\lvert z \rvert^2)$, we may write $w$ for $z$ in the terms of second order. For small $U$ the error $o(\lvert w \rvert^2)$ is at most $\frac\varepsilon2 \lvert w' \rvert^2 + \lvert w_n \rvert^2$. So on $V$ the function $\rho + 2M\rho^2$ lies between
$$ q_\pm(w) = \operatorname{Re} w_n + \sum_{j<n} (\lambda_j \pm \varepsilon) \lvert w_j \rvert^2 + \bigl( M \pm (C + 1) \bigr) \lvert w_n \rvert^2 . $$
Both factors of $\lvert w_n \rvert^2$ are positive. With $E_\pm = \{ q_\pm < 0 \}$ this says $E_+ \cap V \subseteq \Phi(\Omega \cap U) \subseteq E_-$.

*Comparison.* Let $z = -d\nu = (0, -d)$ and $w = \Phi(z)$. Then $w' = 0$ and $w_n = -d + O(d^2)$, so $-q_\pm(w) = d + O(d^2)$. By monotony and @lem:berg-model
$$ K_{\Phi(\Omega \cap U)}(w, w) \ge K_{E_-}(w, w) = \frac{n!}{4\pi^n} \, \frac{\prod_j (\lambda_j - \varepsilon)}{(d + O(d^2))^{n+1}} . $$
On the other side $K_{\Phi(\Omega \cap U)}(w, w) \le K_{E_+ \cap V}(w, w)$. The domain $E_+$ is the image of a ball under an affine map, so @lem:berg-local applies to it at the boundary point $0$. So we may replace $E_+ \cap V$ by $E_+$.

By @thm:berg-transform $K_{\Omega \cap U}(z, z) = \lvert \det \Phi'(z) \rvert^2 \, K_{\Phi(\Omega \cap U)}(w, w)$, and the first factor tends to 1. By @lem:berg-local we may replace $K_{\Omega \cap U}$ by $K_\Omega$. So all limit values of $d^{n+1} K_\Omega(z, z)$ for $d \to 0$ lie between $\frac{n!}{4\pi^n} \prod_j (\lambda_j - \varepsilon)$ and $\frac{n!}{4\pi^n} \prod_j (\lambda_j + \varepsilon)$. Let $\varepsilon \to 0$.
:::

::: example ex:berg-boundary-ellipsoid (Two kinds of boundary points)
Let $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$. At $(0, 1)$ the function $\rho = \frac14 (\lvert z \rvert^2 + \lvert w \rvert^4 - 1)$ has a gradient of length 1, and the Levi form on the complex tangent direction $(1, 0)$ is $\lambda = \frac14$. So $d^3 K_E \to \frac{1}{8\pi^2} = 0.01267$. The formula @eq:berg-ellipsoid gives $0.01618$ for $d = 0.1$ and $0.01270$ for $d = 0.001$.

At $(1, 0)$ the Levi form is 0 on the complex tangent direction $(0, 1)$. The theorem does not apply there. For $z = 1 - d$ and $w = 0$ we have $s^2 = 2d - d^2$ in @eq:berg-ellipsoid, and
$$ K_E = \frac{3}{2 \pi^2 s^5} \sim \frac{3}{2\pi^2 \, (2d)^{5/2}} . $$
The kernel grows only like $d^{-5/2}$, and $d^3 K_E \to 0$. @fig:berg-limit shows the three curves.
:::

::: figure fig:berg-limit {fig=n15-berg-limit width=0.75}
The product $d^3 K$ against the distance $d$ from the boundary: for the ball $B_2$, and for the ellipsoid $E$ at the points $(0, 1)$ and $(1, 0)$. The dots are the limits for $d \to 0$.
:::

## Smooth boundaries

::: theorem thm:berg-fefferman (Fefferman) {lean="none: stated without proof"}
Let $\Omega \subset \mathbb{C}^n$ be a strongly pseudoconvex domain with a $C^\infty$ boundary, and let $\rho$ be a $C^\infty$ function on a neighborhood of $\overline\Omega$ with $\Omega = \{ \rho < 0 \}$ and $d\rho \ne 0$ on $\partial\Omega$.

1. There are functions $a, b \in C^\infty(\overline\Omega)$ with $K_\Omega(z, z) = a(z) \, \lvert \rho(z) \rvert^{-n-1} + b(z) \log \lvert \rho(z) \rvert$ for $z \in \Omega$.
2. Let $\Omega'$ be a second domain of this kind. Then each biholomorphic map $F \colon \Omega \to \Omega'$ extends to a $C^\infty$ diffeomorphism from $\overline\Omega$ onto $\overline{\Omega'}$.
:::

Both parts are in [@fefferman1974], and we do not prove them. @thm:berg-boundary gives the values of $a$ on $\partial\Omega$.

Bell and Ligocka [@bellligocka1980] found a shorter way to part 2. It uses one property of the projection: $P_\Omega$ maps $C^\infty(\overline\Omega)$ into itself. For a strongly pseudoconvex domain with a $C^\infty$ boundary this follows from Kohn's theory of the $\bar\partial$-Neumann problem [@kohn1963; @kohn1964].

The property has a consequence that we can prove. Fix $w \in \Omega$, and let $\beta \ge 0$ be a smooth function of $\lvert \zeta - w \rvert$ with support in a small ball around $w$ and $\int \beta \, d\lambda = 1$. For $z \in \Omega$ we take the mean of the conjugate holomorphic function $\zeta \mapsto K_\Omega(z, \zeta)$ over each circle $\theta \mapsto w + e^{i\theta}(\zeta - w)$. It is $K_\Omega(z, w)$, so
$$ P_\Omega \beta (z) = \int_\Omega K_\Omega(z, \zeta) \, \beta(\zeta) \, d\lambda(\zeta) = K_\Omega(z, w) . $$ {#eq:berg-bump}
Hence $K_\Omega(\cdot, w) = P_\Omega \beta$ is smooth up to the boundary. Kerzman proved this for strongly pseudoconvex domains [@kerzman1971]. By the transformation rule, a biholomorphic map then relates two functions that are smooth up to the boundary. The proof of Bell and Ligocka begins here.

::: check chk:berg-boundary
1. Compute the limit @eq:berg-boundary for the ball of radius $R$ in $\mathbb{C}^2$, from the theorem and from the formula for the kernel.
2. Why does the proof need @lem:berg-local for the inner model $E_+$, but not for the outer model $E_-$?
3. What is the limit of $d^2 K(z, z)$ at the two boundary circles of the annulus $r < \lvert z \rvert < 1$?
:::
