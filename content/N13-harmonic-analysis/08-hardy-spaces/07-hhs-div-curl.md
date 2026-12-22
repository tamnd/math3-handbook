---
title: Products
---

If $E \in L^p$ and $B \in L^{p'}$ are vector fields on $\mathbb{R}^n$, then $E \cdot B = \sum_i E_i B_i$ is in $L^1$ by Hölder's inequality, and in general this is all. But if $\operatorname{div} E = 0$ and $B$ is a gradient, the product has a hidden cancellation. For $B = \nabla v$ it is $\operatorname{div}(vE)$, so its integral is $0$ if the fields decay.

For fields in $L^p$ we read both conditions in the sense of distributions. For $E = (E_1, \dots, E_n)$ and $B = (B_1, \dots, B_n)$ in $L^1_{\mathrm{loc}}$ the condition $\operatorname{div} E = 0$ means that $\int E \cdot \nabla \psi \, dx = 0$ for all $\psi \in C_c^\infty(\mathbb{R}^n)$. The condition $\operatorname{curl} B = 0$ means that $\int (B_i \, \partial_j \psi - B_j \, \partial_i \psi) \, dx = 0$ for all such $\psi$ and all $i, j$.

::: theorem thm:hhs-div-curl (Div-curl theorem in $H^1$) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Let $n \ge 2$ and $1 < p < \infty$. Let $E \in L^p(\mathbb{R}^n; \mathbb{C}^n)$ with $\operatorname{div} E = 0$ and $B \in L^{p'}(\mathbb{R}^n; \mathbb{C}^n)$ with $\operatorname{curl} B = 0$ in the sense of distributions. Then $E \cdot B \in H^1(\mathbb{R}^n)$ and
$$ \lVert E \cdot B \rVert_{H^1} \le C \, \lVert E \rVert_p \, \lVert B \rVert_{p'} $$ {#eq:hhs-div-curl}
with $C$ that depends only on $n$ and $p$.
:::

This is the **div-curl theorem in $H^1$** of Coifman, Lions, Meyer and Semmes [@coifmanlions1993]. By @thm:hhs-maximal we must bound the means of $E \cdot B$ with smooth weights. In such a mean we integrate by parts. This moves the derivative from $v$ to the weight, and we may subtract a constant from $v$. The next inequality then gives back a mean of $|\nabla v|$, with a smaller exponent than Hölder's inequality needs. This gain lets us use the maximal theorem.

::: lemma lem:hhs-poincare (Sobolev-Poincaré inequality on a ball) {lean="none: Mathlib has Sobolev inequalities for functions with compact support, but no version with a mean over a ball"}
Let $1 < r < n$ and $\frac1q = \frac1r - \frac1n$. There is $C$ that depends only on $n$ and $r$ such that for each ball $D$ of radius $t$ and each function $v \in C^1$ on a neighborhood of $\overline D$
$$ \Big( \frac{1}{|D|} \int_D |v - v_D|^q \, dx \Big)^{1/q} \le C \, t \, \Big( \frac{1}{|D|} \int_D |\nabla v|^r \, dx \Big)^{1/r} . $$ {#eq:hhs-poincare}
:::

::: proof
Let $F = |\nabla v|$ on $D$ and $F = 0$ elsewhere. Let $x, y \in D$, $y = x + \rho \theta$ with $|\theta| = 1$. The segment from $x$ to $y$ lies in $D$, so $|v(y) - v(x)| \le \int_0^\infty F(x + s \theta) \, ds$. We take the mean over $y \in D$ in polar coordinates (@thm:cvar-polar), where $\rho < 2t$:
$$ |v(x) - v_D| \le \frac{1}{|D|} \int_0^{2t} \rho^{n-1} \, d\rho \int_{|\theta| = 1} \int_0^\infty F(x + s \theta) \, ds \, d\sigma(\theta) = \frac{2^n}{n \omega_n} \int_{\mathbb{R}^n} \frac{F(w)}{|x - w|^{n-1}} \, dw . $$
The last integral is $T_1 F(x)$ in @thm:hip-hls with $a = 1$. So $\lVert (v - v_D) 1_D \rVert_q \le C \lVert F \rVert_r$. Divide by $|D|^{1/q}$, where $|D|^{-1/q} = |D|^{1/n} |D|^{-1/r} = \omega_n^{1/n} \, t \, |D|^{-1/r}$.
:::

::: proof (Proof of @thm:hhs-div-curl)
*Exponents.* Choose $s$ with
$$ \max \Big( \frac1p, \frac1n \Big) < \frac1s < \min \Big( 1, \frac1p + \frac1n \Big) , \qquad \text{and let} \quad \frac1r = 1 + \frac1n - \frac1s . $$ {#eq:hhs-exponents}
Such an $s$ exists because $p > 1$ and $n \ge 2$. Then $1 < s < p$. From $\frac1s < 1$ and $\frac1s > \frac1n$ we get $1 < r < n$, and $\frac1s < \frac1p + \frac1n$ gives $\frac1r > 1 - \frac1p = \frac{1}{p'}$, so $r < p'$. Moreover $\frac1r - \frac1n = 1 - \frac1s = \frac{1}{s'}$.

*Smooth fields.* First let $E$ and $B$ be $C^\infty$ too. Then $\operatorname{curl} B = 0$ at each point. We use @thm:poincare-lemma for the real and the imaginary part of $B$, and get $B = \nabla v$ with $v \in C^\infty(\mathbb{R}^n)$. Let $\Phi \in C_c^\infty(\mathbb{R}^n)$ be $0$ outside the ball $B_1(0)$ with $\int \Phi = 1$. Fix $x$ and $t > 0$, let $D$ be the ball $B_t(x)$, and let $c = v_D$. As $\operatorname{div} E = 0$, $E \cdot B = \operatorname{div}((v - c) E)$. We integrate by parts:
$$ (E \cdot B) * \Phi_t(x) = \frac1t \int_D (v(y) - c) \, E(y) \cdot (\nabla \Phi)_t(x - y) \, dy . $$
Since $|(\nabla \Phi)_t| \le \frac{C}{|D|}$, Hölder's inequality with $s$ and $s'$ and @lem:hhs-poincare with $q = s'$ give
$$ |(E \cdot B) * \Phi_t(x)| \le \frac Ct \Big( \frac{1}{|D|} \int_D |E|^s \Big)^{1/s} \Big( \frac{1}{|D|} \int_D |v - v_D|^{s'} \Big)^{1/s'} \le C \Big( \frac{1}{|D|} \int_D |E|^s \Big)^{1/s} \Big( \frac{1}{|D|} \int_D |B|^r \Big)^{1/r} . $$ {#eq:hhs-local}
Hence $M_\Phi(E \cdot B) \le C \, (M|E|^s)^{1/s} (M|B|^r)^{1/r}$ at each point. As $s < p$ and $r < p'$, $M$ is bounded on $L^{p/s}$ and on $L^{p'/r}$ (@prop:ldiff-maximal-lp). So by Hölder's inequality
$$ \lVert M_\Phi (E \cdot B) \rVert_1 \le C \, \big\lVert (M|E|^s)^{1/s} \big\rVert_p \, \big\lVert (M|B|^r)^{1/r} \big\rVert_{p'} \le C \, \lVert E \rVert_p \, \lVert B \rVert_{p'} . $$ {#eq:hhs-div-curl-smooth}

*All fields.* Let $\varphi$ be a mollifier, $E^k = E * \varphi_{1/k}$ and $B^k = B * \varphi_{1/k}$. These fields are $C^\infty$, and by the definition with $\psi(y) = \varphi_{1/k}(x - y)$ they satisfy $\operatorname{div} E^k = 0$ and $\operatorname{curl} B^k = 0$. By @prop:lsp-mollify $E^k \to E$ in $L^p$ and $B^k \to B$ in $L^{p'}$. So $E^k \cdot B^k \to E \cdot B$ in $L^1$, and $(E^k \cdot B^k) * \Phi_t(x) \to (E \cdot B) * \Phi_t(x)$ for all $x$ and $t$. Hence $M_\Phi(E \cdot B) \le \liminf_k M_\Phi(E^k \cdot B^k)$. By Fatou's lemma @eq:hhs-div-curl-smooth holds for $E$ and $B$ too, with the right side for $E^k$ and $B^k$, which are at most $\lVert E \rVert_p$ and $\lVert B \rVert_{p'}$. Now use @thm:hhs-maximal.
:::

## Determinants

::: corollary cor:hhs-jacobian (Jacobian determinants) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Let $n \ge 2$, and let $u = (u_1, \dots, u_n)$ with real $u_i \in W^{1,n}(\mathbb{R}^n)$. Then $\det Du \in H^1(\mathbb{R}^n)$ and $\lVert \det Du \rVert_{H^1} \le C_n \prod_{i=1}^n \lVert \nabla u_i \rVert_n$.
:::

::: proof
First let the $u_i$ be $C^\infty$ too. We expand the determinant along the first row. This gives $\det Du = E \cdot \nabla u_1$, where $E_j$ is the cofactor of $\partial_j u_1$. It is a polynomial in the entries of the other rows, and $|E| \le C \prod_{i \ge 2} |\nabla u_i|$. So $E \in L^{n/(n-1)}$ by Hölder's inequality. We claim that $\operatorname{div} E = 0$. The sum $\sum_j \partial_j E_j$ consists of the terms
$$ \operatorname{sgn}(\pi) \; \partial_{\pi(1)} \partial_{\pi(i)} u_i \prod_{m \ne 1, i} \partial_{\pi(m)} u_m , \qquad \pi \text{ a permutation}, \; i \ge 2 . $$
If we exchange the values $\pi(1)$ and $\pi(i)$, the sign changes, and the rest does not. So the terms cancel in pairs. As $\operatorname{curl} \nabla u_1 = 0$, @thm:hhs-div-curl with $p = \frac{n}{n-1}$ gives the claim.

For all $u_i \in W^{1,n}$ we mollify. The determinants of $u^k = u * \varphi_{1/k}$ tend to $\det Du$ in $L^1$, and we use Fatou's lemma for $M_\Phi$ as before.
:::

For $n = 2$ this is the div-curl theorem for $E = (\partial_2 u, -\partial_1 u)$ and $B = \nabla v$, with
$$ E \cdot B = \partial_2 u \, \partial_1 v - \partial_1 u \, \partial_2 v = - \det D(u, v) . $$

::: example ex:hhs-determinant (A product with both signs)
Let $u = x_1 e^{-|x|^2/2}$ and $v = x_2 e^{-|x|^2/2}$ on the plane. Then
$$ - E \cdot B = \det D(u, v) = e^{-|x|^2} \big( (1 - x_1^2)(1 - x_2^2) - x_1^2 x_2^2 \big) = (1 - |x|^2) \, e^{-|x|^2} . $$
The determinant is positive in the unit disc and negative outside (@fig:hhs-div-curl). Each part has the integral $\pm \frac{\pi}{e}$, and the sum is $0$.
:::

::: figure fig:hhs-div-curl {fig=n13-hhs-div-curl width=0.95}
The fields of @ex:hhs-determinant. Left: lines of the field $E$, which are the level lines of $u$, and level lines of $v$ (dashed). Right: the sign of $E \cdot B$. It is negative in the unit disc and positive outside. The two families of lines are tangent to each other on the unit circle.
:::

The corollary says more than $\det Du \in L^1$. If $\det Du \ge 0$ on a ball, then $\det Du \cdot \log^+ \det Du$ is integrable on each smaller concentric ball by @exr:hhs-positive.

::: check chk:hhs-div-curl
1. Where does the proof use $n \ge 2$?
2. Let $n = 2$ and $p = 2$. Which $s$ are allowed in @eq:hhs-exponents? Find $r$ for $s = \frac43$.
3. Find $E$ and $B$ in $L^2(\mathbb{R}^2; \mathbb{R}^2)$ with $\operatorname{div} E = 0$ and $E \cdot B \notin H^1$.
:::
