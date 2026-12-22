---
title: "Several parameters"
---

The solution of the heat equation $\partial_t u - \Delta u = f$ on $\mathbb{R}^n \times \mathbb{R}$ has a scale of its own: $t$ behaves like the square of $x$. We look at its symbol in the plane.

::: example ex:hml-heat (The symbol of $\partial_1^2 (\partial_t - \Delta)^{-1}$)
Let $n = 1$, and let $\xi_1$ and $\tau$ be the frequencies of $x$ and $t$. The operator $\partial_1^2 (\partial_t - \partial_1^2)^{-1}$ has the symbol
$$ \frac{-4\pi^2 \xi_1^2}{2\pi i \tau + 4\pi^2 \xi_1^2} = - m(\xi_1, \xi_2) , \qquad m(\xi) = \frac{\xi_1^2}{\xi_1^2 + i \xi_2} , \quad \xi_2 = \frac{\tau}{2\pi} . $$ {#eq:hml-heat}
By rule 4 the change of scale in $\tau$ keeps the norm. The function $m$ is smooth outside $0$, $|m| \le 1$, and $m(\lambda \xi_1, \lambda^2 \xi_2) = m(\xi)$ for $\lambda > 0$ (@fig:hml-heat). So $\partial_1 m(\lambda, \lambda^2) = \lambda^{-1} \partial_1 m(1, 1)$, and $|\partial_1 m(1, 1)| = \big| \frac{2i}{(1 + i)^2} \big| = 1$. At this point $|\xi| = \lambda \sqrt{1 + \lambda^2}$. Therefore $|\xi| \, |\partial_1 m| = \sqrt{1 + \lambda^2}$, which has no bound. Mikhlin's condition @eq:hml-mikhlin fails.
:::

::: figure fig:hml-heat {fig=n13-hml-heat width=0.62}
The modulus of $m = \xi_1^2 / (\xi_1^2 + i\xi_2)$: white is near $0$, and the darkest shade is near $1$. The levels are parabolas. On the dashed parabola $\xi_2 = \xi_1^2$ the modulus is $\frac{1}{\sqrt2}$, and the derivative $\partial_1 m$ has the modulus $\frac{1}{|\xi_1|}$, which for large $|\xi_1|$ is much larger than $\frac{1}{|\xi|}$.
:::

But $\xi_1 \partial_1 m$ is bounded, because it is continuous outside $0$ and has the same invariance as $m$. So the change of $\xi_1$ by a factor $2$ gives a bounded change of $m$, and the same is true for $\xi_2$. We need a theorem that treats each variable on its own scale. The octaves of $|\xi|$ give way to dyadic rectangles (@fig:hml-octaves).

::: figure fig:hml-octaves {fig=n13-hml-octaves width=0.92}
Left: the octaves of the plane, with $1 \le |\xi| < 2$ shaded. Right: the dyadic rectangles. The two shaded ones are $2 \le \xi_1 < 4$, $1 \le \xi_2 < 2$ in the first quadrant, and $\frac14 \le |\xi_1| < \frac12$, $2 \le |\xi_2| < 4$ in the third.
:::

A dyadic interval here is a set $[2^j, 2^{j+1})$ or $(-2^{j+1}, -2^j]$, $j \in \mathbb{Z}$, and a dyadic rectangle is a product $I_1 \times \dots \times I_n$ of dyadic intervals. For $\beta \in \{0, 1\}^n$ the derivative $\partial^\beta$ is of order at most one in each variable. We write $d\xi_\beta$ for the product of the $d\xi_i$ with $\beta_i = 1$, and $I_\beta$ for the product of the $I_i$ with $\beta_i = 1$.

::: theorem thm:hml-product (Marcinkiewicz in $\mathbb{R}^n$) {lean="none: new; Mathlib has no Littlewood-Paley theory"}
Let $1 < p < \infty$. Let $m$ be a function on $\mathbb{R}^n$ with $|m| \le A$. Suppose that on the set where all $\xi_i \ne 0$ the derivatives $\partial^\beta m$ exist and are continuous for all $\beta \in \{0, 1\}^n$. Suppose also that for all $\beta \ne 0$ in $\{0, 1\}^n$ and all dyadic rectangles
$$ \int_{I_\beta} |\partial^\beta m(\xi)| \, d\xi_\beta \le A \qquad \text{for all } \xi_i \in I_i \text{ with } \beta_i = 0 . $$ {#eq:hml-product-condition}
Then $m \in \mathcal{M}_p(\mathbb{R}^n)$ with $\lVert m \rVert_{\mathcal{M}_p} \le C_{p,n} A$. This holds with another $C_{p,n}$ if $|\xi^\beta \partial^\beta m(\xi)| \le A$ for all $\beta \in \{0, 1\}^n$ and all $\xi$ with all $\xi_i \ne 0$.
:::

The last sentence follows because $\int_{I_i} |\xi_i|^{-1} d\xi_i = \log 2$. The proof is that of @thm:hml-marcinkiewicz, with two changes. The square function must have one piece for each rectangle, and the steps come from an integral of mixed derivatives. For the first change we apply the one-dimensional pieces in each variable, and use products of random signs.

For $j \in \mathbb{Z}^n$ let $D_j$ be the operator with the symbol $1$ on the set $2^{j_i} \le |\xi_i| < 2^{j_i + 1}$, $i = 1, \dots, n$, and $0$ elsewhere. This set consists of $2^n$ dyadic rectangles.

::: lemma lem:hml-rectangles (Square functions for rectangles) {lean="none: new; Mathlib has no Littlewood-Paley theory"}
Let $1 < p < \infty$. There are $c, C > 0$ that depend only on $p$ and $n$ such that
$$ c \lVert f \rVert_p \le \Big\lVert \Big( \sum_{j \in \mathbb{Z}^n} |D_j f|^2 \Big)^{1/2} \Big\rVert_p \le C \lVert f \rVert_p \qquad (f \in L^2 \cap L^p) . $$ {#eq:hml-rectangles}
:::

::: proof
*Random signs.* We number the Rademacher functions of @def:hlp-rademacher by $\mathbb{Z}$. For $j \in \mathbb{Z}^n$ and $t \in [0, 1)^n$ let $r_j(t) = r_{j_1}(t_1) \cdots r_{j_n}(t_n)$. These functions are orthonormal in $L^2([0, 1)^n)$. Let $F = \sum_j a_j r_j$ be a finite sum. We claim that
$$ \Big( \sum_j |a_j|^2 \Big)^{1/2} = \lVert F \rVert_2 \le B \lVert F \rVert_1 , \qquad B = B_4^{2n} , $$ {#eq:hml-signs}
with the constant $B_4$ of @thm:hlp-khinchin. First, $\lVert F \rVert_4 \le B_4^n \lVert F \rVert_2$. For $n = 1$ this is Khinchin's inequality. For $n > 1$ write $F = \sum_l r_l(t_1) G_l(t_2, \dots, t_n)$. Khinchin's inequality in $t_1$ and the triangle inequality in $L^2([0, 1)^{n-1})$ give
$$ \lVert F \rVert_4^4 \le B_4^4 \int \Big( \sum_l |G_l|^2 \Big)^2 \le B_4^4 \Big( \sum_l \lVert G_l \rVert_4^2 \Big)^2 , $$
and we use induction for the $G_l$. Now Hölder's inequality gives $\lVert F \rVert_2 \le \lVert F \rVert_1^{1/3} \lVert F \rVert_4^{2/3} \le B_4^{2n/3} \lVert F \rVert_1^{1/3} \lVert F \rVert_2^{2/3}$, which is @eq:hml-signs.

*Upper bound.* Fix $J$. For $1 \le i \le n$ and $s \in [0, 1)$ let $R^{(i)}_s$ be the operator with the symbol $r_l(s)$ for $2^l \le |\xi_i| < 2^{l+1}$, $|l| \le J$, and $0$ for all other $\xi_i$. On the line @thm:hlp-sharp gives
$$ c_p \lVert R_s h \rVert_p \le \Big\lVert \Big( \sum_{|l| \le J} |r_l(s) D_l h|^2 \Big)^{1/2} \Big\rVert_p \le C_p \lVert h \rVert_p . $$
So by rule 4 the operator $R^{(i)}_s$ has a norm at most $E = C_p / c_p$ on $L^p(\mathbb{R}^n)$. The product $R^{(1)}_{t_1} \cdots R^{(n)}_{t_n}$ is $\sum_j r_j(t) D_j$, where the sum is over all $j$ with $|j_i| \le J$ for each $i$. By @eq:hml-signs and Hölder's inequality in $t$
$$ \int_{\mathbb{R}^n} \Big( \sum_j |D_j f|^2 \Big)^{p/2} dx \le B^p \int_{[0, 1)^n} \int_{\mathbb{R}^n} \Big| \sum_j r_j(t) D_j f(x) \Big|^p dx \, dt \le B^p E^{np} \lVert f \rVert_p^p . $$
Let $J \to \infty$, and use monotone convergence.

*Lower bound.* Let $f \in L^2 \cap L^p$, and let $h$ be a simple function that is $0$ outside a set of finite measure. The symbols of the $D_j$ are the indicator functions of disjoint sets that cover almost all of $\mathbb{R}^n$. So
$$ \Big| \int f \, \overline h \, dx \Big| = \Big| \sum_j \int D_j f \, \overline{D_j h} \, dx \Big| \le \int \Big( \sum_j |D_j f|^2 \Big)^{1/2} \Big( \sum_j |D_j h|^2 \Big)^{1/2} dx . $$
Hölder's inequality and the upper bound for $p'$ and $h$ bound this by $C \lVert (\sum_j |D_j f|^2)^{1/2} \rVert_p \lVert h \rVert_{p'}$. @lem:hip-converse gives the claim.
:::

::: proof (Proof of @thm:hml-product)
*Preparation.* Almost everywhere $m$ is the sum of its restrictions to the $2^n$ octants. Reflections of single coordinates keep the norm and the hypotheses. So we may assume that $m = 0$ outside $(0, \infty)^n$. For a rectangle $R$ let $S_R$ be the operator with the symbol $1_R$. We need @lem:hlp-intervals for bounded rectangles $R_1, \dots, R_N$ with sides parallel to the axes:
$$ \Big\lVert \Big( \sum_l |S_{R_l} f_l|^2 \Big)^{1/2} \Big\rVert_p \le C \, \Big\lVert \Big( \sum_l |f_l|^2 \Big)^{1/2} \Big\rVert_p , $$ {#eq:hml-rectangle-list}
where $C$ depends only on $p$ and $n$. This follows from the lemma in one variable after the other, with the other variables fixed, and from Tonelli's theorem.

*One rectangle.* Let $R = I_1 \times \dots \times I_n$ with $I_i = [a_i, b_i)$, $a_i = 2^{j_i}$ and $b_i = 2a_i$. On the closure of $R$ the $\partial^\beta m$ are continuous. The fundamental theorem of calculus in each variable gives for $\xi \in R$
$$ m(\xi) = \sum_{\beta \in \{0, 1\}^n} \int_{\{\eta_\beta : \, a_i \le \eta_i \le \xi_i\}} \partial^\beta m(\eta_\beta, a) \, d\eta_\beta . $$ {#eq:hml-mixed}
Here $(\eta_\beta, a)$ has the coordinates $\eta_i$ where $\beta_i = 1$ and $a_i$ where $\beta_i = 0$, and the term for $\beta = 0$ is $m(a)$. The number $\xi_i$ enters through the cut $\eta_i \le \xi_i$ only. So as a function of $\xi \in R$ the term for $\beta$ is an integral over $\eta_\beta$ of $\partial^\beta m(\eta_\beta, a)$ times the indicator function of
$$ R(\beta, \eta_\beta) = \{\xi \in R : \xi_i \ge \eta_i \text{ if } \beta_i = 1\} . $$

*Simple symbols.* Let $k \ge 1$. We divide the closure of $I_\beta$ into $2^{k|\beta|}$ equal boxes $Q$, and choose in each a point $\eta_Q$ where $|\partial^\beta m(\cdot, a)|$ is least. For $\xi \in R$ let
$$ m_k(\xi) = \sum_\beta \sum_Q \partial^\beta m(\eta_Q, a) \, |Q| \, 1_{R(\beta, \eta_Q)}(\xi) , \qquad \sum_\beta \sum_Q |\partial^\beta m(\eta_Q, a)| \, |Q| \le 2^n A . $$ {#eq:hml-mixed-steps}
The second formula holds because of the choice of $\eta_Q$ and @eq:hml-product-condition. We do this for the rectangles with $|j_i| \le k$ for all $i$, and set $m_k = 0$ elsewhere. The sums $m_k(\xi)$ are Riemann sums of @eq:hml-mixed, so $m_k \to m$ at each point of $(0, \infty)^n$. By rule 5 it is enough to bound $\lVert m_k \rVert_{\mathcal{M}_p}$ by $CA$.

*All rectangles.* On each $R$ we have $m_k = \sum_l \delta_{R,l} 1_{R_l}$, with $R_l \subset R$ and $\sum_l |\delta_{R,l}| \le 2^n A$. This is @eq:hml-steps with $2^n A$ in place of $2A$. Let $f_R = S_R f$ and $g_R = S_R T_{m_k} f$. As in @eq:hml-weights, the Cauchy-Schwarz inequality and @eq:hml-rectangle-list give
$$ \Big\lVert \Big( \sum_R |g_R|^2 \Big)^{1/2} \Big\rVert_p \le 2^n A C \, \Big\lVert \Big( \sum_R |f_R|^2 \Big)^{1/2} \Big\rVert_p . $$
Let $F$ have the transform $1_{(0, \infty)^n} \hat f$. The symbol $m_k$ is a finite sum of cuts, so $T_{m_k} f \in L^2 \cap L^p$ by @prop:hml-polygon. For $R$ with the numbers $j$ we have $D_j F = f_R$ and $D_j T_{m_k} f = g_R$. So @lem:hml-rectangles for $T_{m_k} f$ and for $F$, together with $\lVert F \rVert_p \le C \lVert f \rVert_p$ from the same proposition, gives $\lVert T_{m_k} f \rVert_p \le CA \lVert f \rVert_p$.
:::

For $n \le 2$ the condition @eq:hml-mikhlin implies the last condition of @thm:hml-product, since $|\xi_i| \le |\xi|$ and $[\frac n2] + 1 = n$. For $n \ge 3$ neither theorem contains the other. Mikhlin's theorem needs only $[\frac n2] + 1$ derivatives, but each must be at most a constant times $|\xi|^{-|\beta|}$. @thm:hml-product needs $n$ derivatives, one in each variable, but only $|\xi^\beta \partial^\beta m|$ must be bounded.

For the symbol $m$ of @ex:hml-heat the functions $\xi_1 \partial_1 m$, $\xi_2 \partial_2 m$ and $\xi_1 \xi_2 \partial_1 \partial_2 m$ are invariant under $(\xi_1, \xi_2) \mapsto (\lambda \xi_1, \lambda^2 \xi_2)$ and continuous outside $0$. So they are bounded by their values on the compact curve $\xi_1^4 + \xi_2^2 = 1$. By @thm:hml-product $m$ is a multiplier for $1 < p < \infty$, and
$$ \lVert \partial_1^2 u \rVert_p \le C_p \lVert \partial_t u - \partial_1^2 u \rVert_p , \qquad \lVert \partial_t u \rVert_p \le (1 + C_p) \lVert \partial_t u - \partial_1^2 u \rVert_p $$ {#eq:hml-heat-estimate}
for $u \in \mathcal{S}(\mathbb{R}^2)$. @exr:hml-heat treats $\mathbb{R}^n \times \mathbb{R}$.

::: check chk:hml-product
1. Is $m(\xi) = \operatorname{sgn}(\xi_1) \operatorname{sgn}(\xi_2)$ covered by @thm:hml-product? By @thm:hml-mikhlin?
2. Does $m(\xi) = \operatorname{sgn}(\xi_1 - \xi_2)$ satisfy the hypotheses of @thm:hml-product? Is it a multiplier?
3. Find $\lambda$ with $m(\lambda \xi_1, \lambda^2 \xi_2)$ on the curve $\xi_1^4 + \xi_2^2 = 1$ for $\xi = (1, 0)$ and for $\xi = (0, 4)$.
:::
