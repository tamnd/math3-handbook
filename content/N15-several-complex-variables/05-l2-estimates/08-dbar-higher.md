---
title: Forms of higher degree
---

For $(0, q)$-forms with $q \ge 1$ only the algebra of the coefficients changes. We assume that the Levi form of $\varphi$ is at least $c \lvert w \rvert^2$, and then we need no inverse matrix.

## The identity for (0, q)-forms

We extend the coefficients $f_J$ of a $(0, q)$-form to all multi-indices $J$ of length $q$, so that $f_J$ changes its sign when two indices are exchanged. In particular $f_J = 0$ if an index occurs twice. For a multi-index $K$ of length $q - 1$ let $jK = (j, k_1, \ldots, k_{q-1})$. In a sum over $J$ and $j \in J$ each term $f_J$ is $\pm f_{jK}$ with $K = J \setminus j$. So
$$ {\sum_{\lvert K \rvert = q - 1}}' \sum_{j=1}^n \lvert f_{jK} \rvert^2 = q \, \lvert f \rvert^2 . $$ {#eq:dbar-q-count}

::: proposition prop:dbar-identity-q (The basic identity for $(0, q)$-forms) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, $\varphi \in C^\infty(\Omega)$ real and $1 \le q \le n$. Let $f$ be a $(0, q)$-form with coefficients in $C^2(\Omega)$ with compact support. Then
$$ {\sum_{\lvert K \rvert = q-1}}' \Big\lVert \sum_{j=1}^n \delta_j f_{jK} \Big\rVert_\varphi^2 + \lVert \bar\partial f \rVert_\varphi^2 = {\sum_{\lvert J \rvert = q}}' \sum_{k=1}^n \lVert \bar\partial_k f_J \rVert_\varphi^2 + {\sum_{\lvert K \rvert = q-1}}' \int_\Omega \sum_{j,k=1}^n \varphi_{j \bar k} \, f_{jK} \, \bar f_{kK} \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-identity-q}
:::

::: proof
The proof of @eq:dbar-first-term, for each fixed $K$ with $f_{jK}$ in the place of $f_j$, gives the first term as the sum of the last term and $\sum_K' \sum_{j,k} (\bar\partial_j f_{kK}, \bar\partial_k f_{jK})_\varphi$. So we need the pointwise formula
$$ \lvert \bar\partial f \rvert^2 = {\sum_{\lvert J \rvert = q}}' \sum_{k=1}^n \lvert \bar\partial_k f_J \rvert^2 - {\sum_{\lvert K \rvert = q-1}}' \sum_{j,k=1}^n \overline{\bar\partial_j f_{kK}} \; \bar\partial_k f_{jK} . $$ {#eq:dbar-q-pointwise}

Let $M = (m_0, \ldots, m_q)$ be increasing. The coefficient of $d\bar z_M$ in $\bar\partial f$ is $\sum_i (-1)^i \bar\partial_{m_i} f_{M \setminus m_i}$. In the square of its absolute value there are two kinds of terms.

*Equal indices.* The terms $\lvert \bar\partial_{m_i} f_{M \setminus m_i} \rvert^2$ of all $M$ add up to $\sum_J' \sum_{k \notin J} \lvert \bar\partial_k f_J \rvert^2$. The terms of the second sum in @eq:dbar-q-pointwise with $j = k$ are $\sum_J' \sum_{k \in J} \lvert \bar\partial_k f_J \rvert^2$, with a minus sign. So these parts of both sides agree.

*Different indices.* For $i \ne l$ let $k = m_i$, $j = m_l$ and $K = M \setminus \{ j, k \}$. If $l < i$, then $f_{M \setminus k} = (-1)^l f_{jK}$ and $f_{M \setminus j} = (-1)^{i-1} f_{kK}$. If $l > i$, the signs are $(-1)^{l-1}$ and $(-1)^i$. In both cases the product with $(-1)^{i + l}$ is $-1$, and the term is $- \bar\partial_k f_{jK} \; \overline{\bar\partial_j f_{kK}}$. All pairs $j \ne k$ and all $K$ that contain neither $j$ nor $k$ occur once. If $j$ or $k$ is in $K$, the term is 0.
:::

The same algebra with numbers $a_k$ in the place of $\bar\partial_k$ gives, for $a = \sum a_k \, d\bar z_k$,
$$ \lvert a \wedge f \rvert^2 = \lvert a \rvert^2 \lvert f \rvert^2 - {\sum_{\lvert K \rvert = q-1}}' \Big\lvert \sum_{j=1}^n \bar a_j \, f_{jK} \Big\rvert^2 . $$ {#eq:dbar-wedge}
So both $\lvert a \wedge f \rvert^2$ and the sum over $K$ are at most $\lvert a \rvert^2 \lvert f \rvert^2$. For $q = 1$ this is @eq:dbar-lagrange.

Suppose that $L_\varphi(z; w) \ge c \, \lvert w \rvert^2$ for all $z$ and $w$. We use this for each $K$ with the vector $w_j = f_{jK}$, and add with @eq:dbar-q-count:
$$ {\sum_{\lvert K \rvert = q-1}}' \sum_{j,k=1}^n \varphi_{j \bar k} \, f_{jK} \, \bar f_{kK} \ge q \, c \, \lvert f \rvert^2 . $$ {#eq:dbar-qc}

## The theorem for (0, q)-forms

::: theorem thm:dbar-higher (The estimate for $(0, q)$-forms) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, $1 \le q \le n$ and $c > 0$. Let $\varphi \in C^\infty(\Omega)$ be real such that $\varphi - c \lvert z \rvert^2$ is plurisubharmonic. Let $f \in L^2_{(0,q)}(\Omega, \varphi)$ with $\bar\partial f = 0$ in the sense of distributions. Then there is $u \in L^2_{(0,q-1)}(\Omega, \varphi)$ with
$$ \bar\partial u = f \qquad \text{and} \qquad \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \frac{1}{q c} \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-higher}
:::

::: proof
We follow Sections 5.4 to 5.7 and name the changes.

*The adjoint.* The coefficient of $d\bar z_J$ in $\bar\partial u$ is $\sum_i (-1)^{i-1} \bar\partial_{j_i} u_{J \setminus j_i}$, and $(-1)^{i-1} f_J = f_{j_i K}$ for $K = J \setminus j_i$. So $\sum_J' \bar f_J \, (\bar\partial u)_J = \sum_K' \sum_j \bar f_{jK} \, \bar\partial_j u_K$, and as in @prop:dbar-adjoint-formula
$$ (T^* f)_K = - e^{\varphi_1} \sum_{j=1}^n \partial_j \big( e^{-\varphi_2} f_{jK} \big) . $$
Parts 2 and 3 of that proposition hold for each $K$ with $f_{jK}$ in the place of $f_j$.

*Density.* The errors of the cut-off are $e^{\varphi_1 - \varphi_2} \sum_j (\partial_j \eta_\nu) \, f_{jK}$ and $\bar\partial \eta_\nu \wedge f$. By @eq:dbar-wedge both have the bounds of @eq:dbar-error-t and @eq:dbar-error-s. The second step does not change.

*The estimate.* As in @eq:dbar-adjoint-psi, $\sum_j \delta_j f_{jK} = - e^\psi (T^* f)_K - \sum_j (\partial_j \psi) f_{jK}$. We sum the squares over $K$ and use @eq:dbar-wedge for the last sum. With @prop:dbar-identity-q this gives @cor:dbar-estimate, where the left side of @eq:dbar-qc stands in the place of the Levi form.

*The proof of the theorem.* We choose $\chi$ as before, without the term $\log(1 + \Lambda)$. For $\Phi = \varphi + \chi(p)$ the Levi form is at least $\big( c + (1 + \frac1\varepsilon) \lvert \partial \psi \rvert^2 \big) \lvert w \rvert^2$. By @eq:dbar-qc for $\Phi$, for $g \in \operatorname{dom} T^* \cap \ker S$
$$ q c \int_\Omega \lvert g \rvert^2 e^{-\Phi} \, d\lambda \le (1 + \varepsilon) \, \lVert T^* g \rVert_{\varphi_1}^2 . $$
Since $e^{-\varphi_2} \le e^{-\varphi/2} e^{-\Phi/2}$, the Cauchy-Schwarz inequality gives
$$ \lvert (f, g)_{\varphi_2} \rvert^2 \le \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda \cdot \int_\Omega \lvert g \rvert^2 e^{-\Phi} \, d\lambda \le \frac{1 + \varepsilon}{q c} \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda \cdot \lVert T^* g \rVert_{\varphi_1}^2 . $$
Also $\lvert f \rvert^2 e^{-\varphi_2} \le \lvert f \rvert^2 e^{-\varphi}$, so $f \in \ker S$. The rest is as before, with weak limits in each coefficient.
:::

::: example ex:dbar-sharp-q (The constant 1/q)
Let $\Omega = \mathbb{C}^n$, $\varphi = \lvert z \rvert^2$ and $f = d\bar z_1 \wedge \cdots \wedge d\bar z_q$. Here $c = 1$, and the theorem gives a solution with $\int \lvert u \rvert^2 e^{-\varphi} \le \frac1q \pi^n$. A solution of this size is
$$ u = \frac1q \sum_{i=1}^q (-1)^{i-1} \bar z_i \; d\bar z_1 \wedge \cdots \widehat{d\bar z_i} \cdots \wedge d\bar z_q , $$
where the hat means that this factor is left out. Each term gives $\bar\partial (\ldots) = \frac1q f$, and $\int \lvert u \rvert^2 e^{-\varphi} d\lambda = \frac{1}{q^2} \cdot q \cdot \pi^n$. @exr:dbar-exact-q shows that no solution has a smaller integral.
:::

A form of type $(p, q)$ is $\sum_I' dz_I \wedge f_I$ with $(0, q)$-forms $f_I$, and $\bar\partial$ acts on each $f_I$, up to the sign $(-1)^p$. So the theorem holds for these forms too, with the same constant.

## No weight

::: corollary cor:dbar-local (Solutions in $L^2_{\mathrm{loc}}$) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex and $1 \le q \le n$. Let $f$ be a $(0, q)$-form with coefficients in $L^2_{\mathrm{loc}}(\Omega)$ and $\bar\partial f = 0$ in the sense of distributions. Then there is a $(0, q-1)$-form $u$ with coefficients in $L^2_{\mathrm{loc}}(\Omega)$ and $\bar\partial u = f$.
:::

::: proof
Let $p$ be the function of @thm:plsh-exhaustion, and let $A_m$ be the integral of $\lvert f \rvert^2$ over $\{ m - 1 \le p < m \}$, for $m \in \mathbb{Z}$. Since $\{ p \le 0 \}$ is compact, $\int_{\{ p < 0 \}} \lvert f \rvert^2 < \infty$. Choose a convex increasing $\chi \in C^\infty(\mathbb{R})$ with $\chi \ge 0$ and $\chi(t) \ge \log(2^m (1 + A_m))$ for $t \ge m - 1 \ge 0$. The function $\varphi = \lvert z \rvert^2 + \chi(p)$ satisfies the hypothesis of @thm:dbar-higher with $c = 1$, and $\int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda \le \int_{\{p < 0\}} \lvert f \rvert^2 d\lambda + \sum_{m \ge 1} 2^{-m} < \infty$. The solution $u$ has coefficients in $L^2_{\mathrm{loc}}(\Omega)$.
:::

If $f$ is smooth, $u$ need not be smooth for $q \ge 2$. We can add $\bar\partial v$ for a $(0, q-2)$-form $v$ that is not smooth. For $q = 1$ the next section shows that all solutions are smooth.

::: check chk:dbar-higher
1. Write out @eq:dbar-wedge for $n = 2$ and $q = 2$.
2. Let $n = q = 2$ and $\varphi = \lvert z_1 \rvert^2 + 3 \lvert z_2 \rvert^2$. Compute the left side of @eq:dbar-qc for $f = f_{12} \, d\bar z_1 \wedge d\bar z_2$. Is $q c$ the best factor?
3. Why does @eq:dbar-higher hold for each $u$ of least norm, if it holds for one solution?
:::
