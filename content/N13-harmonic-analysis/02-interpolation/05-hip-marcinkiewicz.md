---
title: The theorem of Marcinkiewicz
---

The maximal function $M$ satisfies $\lVert Mf \rVert_\infty \le \lVert f \rVert_\infty$ and a weak bound on $L^1$. It is not linear, and on $L^1$ it has no strong bound: $Mf$ is not integrable unless $f = 0$. So the theorem of Riesz and Thorin says nothing about it. But $M$ has a property that is almost as good as linearity.

::: definition def:hip-sublinear (Sublinear operator) {lean="none: Mathlib states this property inside single theorems and has no name for it"}
Let $T$ map a linear space $D$ of measurable functions on $X$ to the measurable functions on $Y$. $T$ is **sublinear** if for all $f, g \in D$ and all scalars $c$, almost everywhere,
$$ |T(f + g)| \le |Tf| + |Tg| , \qquad |T(cf)| = |c| \, |Tf| . $$
:::

Every linear operator is sublinear, and so is the supremum $\sup_j |T_j f|$ of a sequence of linear operators, if it is finite almost everywhere.

::: theorem thm:hip-marcinkiewicz (Marcinkiewicz interpolation theorem) {lean="none: new; the Carleson project has a version, but Mathlib does not"}
Let $\mu$ and $\nu$ be $\sigma$-finite, let $1 \le p_0 \le q_0 \le \infty$ and $1 \le p_1 \le q_1 \le \infty$, and let $q_0 \ne q_1$. Let $T$ be a sublinear operator on $L^{p_0}(\mu) + L^{p_1}(\mu)$ that is of weak type $(p_0, q_0)$ with the constant $M_0$ and of weak type $(p_1, q_1)$ with the constant $M_1$. For $0 < \theta < 1$ let $p$ and $q$ be as in @eq:hip-theta. Then
$$ \lVert Tf \rVert_q \le C \, M_0^{1 - \theta} M_1^{\theta} \, \lVert f \rVert_p \quad (f \in L^p(\mu)) , \qquad C = 2 \bigg( \frac{q \, r_0}{|q - q_0|} + \frac{q \, r_1}{|q - q_1|} \bigg)^{1/q} , $$ {#eq:hip-marcinkiewicz}
where $r_j = \frac{q_j}{p_j}$, and the term of an exponent $q_j = \infty$ is left out.
:::

The idea is that of the opening. We cut $f$ at a height $A$ into a large part $g$ and a small part $h$, and we use one weak bound for each. The new point is that $A$ depends on the height $\alpha$ at which we measure $Tf$. @fig:hip-marcinkiewicz shows the two parts. For $p_j = q_j$ the cut is at $A = \alpha$ after a scaling.

::: figure fig:hip-marcinkiewicz {fig=n13-hip-marcinkiewicz width=0.95}
The function $f(x) = x^{-1/2}$ on $(0, 6)$, cut at the height $A = 1$. The part $g$ is $f$ where $f > A$. It is not bounded, but it lives on the short interval $(0, 1)$ and has the integral $2$. The part $h$ is $f$ where $f \le A$, so it is at most $A$.
:::

::: proof
*Normalization.* We may assume $M_0, M_1 > 0$, since a larger constant is allowed. Replace $T$ by $sT$ and $\nu$ by $c \nu$ with $s, c > 0$. This changes the weak constant $M_j$ into $s c^{1/q_j} M_j$, and the norm of $T$ from $L^p$ to $L^q$ by the factor $s c^{1/q}$. Because $q_0 \ne q_1$, we can choose $c$ and then $s$ with $s c^{1/q_j} M_j = 1$ for $j = 0, 1$. Then $s c^{1/q} = (s c^{1/q_0})^{1-\theta} (s c^{1/q_1})^\theta = M_0^{\theta - 1} M_1^{-\theta}$. So it is enough to prove the theorem for $M_0 = M_1 = 1$. By $|T(cf)| = |c| |Tf|$ it is also enough to take $\lVert f \rVert_p = 1$.

Since $q$ lies strictly between $q_0$ and $q_1$, it is finite, and $p \le q$ is finite too. The layer-cake formula for $|Tf|^q$ gives, with the distribution function $d_{Tf}(\alpha) = \nu\{ |Tf| > \alpha \}$ of @def:hmx-distribution,
$$ \lVert Tf \rVert_q^q = q \int_0^\infty \alpha^{q-1} d_{Tf}(\alpha) \, d\alpha = 2^q \, q \int_0^\infty \alpha^{q-1} d_{Tf}(2\alpha) \, d\alpha . $$ {#eq:hip-layer}

*The case $p_0 = p_1$.* Here $p = p_0$, and $d_{Tf}(\alpha) \le \min(\alpha^{-q_0}, \alpha^{-q_1})$. If some $q_j = \infty$, then $|Tf| \le 1$, and $d_{Tf}(\alpha) = 0$ for $\alpha \ge 1$. We integrate the first form in @eq:hip-layer over $(0, 1)$ and $(1, \infty)$ and get $\lVert Tf \rVert_q^q \le \frac{q}{|q - q_0|} + \frac{q}{|q - q_1|}$, without the term of an infinite $q_j$. This is at most $C^q$, because $r_j \ge 1$.

*The cut.* Now let $p_0 < p_1$. This is no restriction, since we can exchange the two end points. For $\alpha > 0$ let $A = \alpha^\sigma$ with a real number $\sigma \ne 0$ that we choose below. Let $g = f$ where $|f| > A$ and $g = 0$ elsewhere, and let $h = f - g$. Put
$$ G_0(\alpha) = \int_{\{|f| > A\}} |f|^{p_0} \, d\mu \le A^{p_0 - p} , \qquad G_1(\alpha) = \int_{\{|f| \le A\}} |f|^{p_1} \, d\mu \le A^{p_1 - p} \quad (p_1 < \infty) . $$
The two bounds hold because $|f|^{p_0} \le A^{p_0 - p} |f|^p$ on the first set and $|f|^{p_1} \le A^{p_1 - p} |f|^p$ on the second, and $\lVert f \rVert_p = 1$. So $g \in L^{p_0}$ and $h \in L^{p_1}$. From $|Tf| \le |Tg| + |Th|$ we get
$$ d_{Tf}(2\alpha) \le d_{Tg}(\alpha) + d_{Th}(\alpha) . $$ {#eq:hip-split}

*The case $q_0, q_1 < \infty$.* Then $p_1 < \infty$. The weak bounds give $d_{Tg}(\alpha) \le \alpha^{-q_0} G_0(\alpha)^{r_0}$ and $d_{Th}(\alpha) \le \alpha^{-q_1} G_1(\alpha)^{r_1}$. The powers $r_j$ stand in the way of Tonelli's theorem, so we remove them. Since $r_j \ge 1$ and $G_j \le A^{p_j - p}$, we have $G_j^{r_j} \le A^{(p_j - p)(r_j - 1)} G_j$. Hence
$$ \int_0^\infty \alpha^{q-1} d_{Tg}(\alpha) \, d\alpha \le \int_X |f|^{p_0} \int_{\{ \alpha : \, \alpha^\sigma < |f| \}} \alpha^{e_0 - 1} \, d\alpha \, d\mu , \qquad e_0 = q - q_0 + \sigma (p_0 - p)(r_0 - 1) . $$
We want the result to be a multiple of $\int |f|^p \, d\mu = 1$. The inner integral is over $(0, |f|^{1/\sigma})$ if $\sigma > 0$, and over $(|f|^{1/\sigma}, \infty)$ if $\sigma < 0$. It equals $\frac{1}{|e_0|} |f|^{e_0/\sigma}$ if $e_0$ and $\sigma$ have the same sign. So we need $e_0 = \sigma (p - p_0)$, and this means
$$ q - q_0 = \sigma \, r_0 \, (p - p_0) . $$
Then $e_0 = \frac{q - q_0}{r_0}$ has the sign of $\sigma$, and the integral is $\frac{r_0}{|q - q_0|}$. In the same way the integral with $d_{Th}$ is at most
$$ \int_X |f|^{p_1} \int_{\{ \alpha : \, \alpha^\sigma \ge |f| \}} \alpha^{e_1 - 1} \, d\alpha \, d\mu = \frac{r_1}{|q - q_1|} , \qquad \text{if} \quad q - q_1 = \sigma \, r_1 \, (p - p_1) . $$
Both conditions on $\sigma$ can be written as
$$ \sigma = \frac{q}{p} \cdot \frac{\frac{1}{q_j} - \frac1q}{\frac{1}{p_j} - \frac1p} \qquad (j = 0, 1) . $$ {#eq:hip-sigma}
The two quotients are equal, because the three points $(\frac{1}{p_0}, \frac{1}{q_0})$, $(\frac1p, \frac1q)$ and $(\frac{1}{p_1}, \frac{1}{q_1})$ lie on one line. So one $\sigma$ satisfies both conditions, and $\sigma \ne 0$ since $q_0 \ne q_1$. By @eq:hip-layer and @eq:hip-split, $\lVert Tf \rVert_q^q \le 2^q q \big( \frac{r_0}{|q - q_0|} + \frac{r_1}{|q - q_1|} \big) = C^q$.

*The case $q_1 = \infty$.* We take $\sigma$ from @eq:hip-sigma again. For $j = 1$ it says $\sigma = \frac{p_1}{p_1 - p}$, and $\sigma = 1$ if $p_1 = \infty$. If $p_1 < \infty$, then $\lVert h \rVert_{p_1} \le A^{(p_1 - p)/p_1} = \alpha$. If $p_1 = \infty$, then $|h| \le A = \alpha$. So $|Th| \le \alpha$ almost everywhere, and $d_{Th}(\alpha) = 0$. The term with $d_{Tg}$ is as before, because $q_0 < \infty$.

*The case $q_0 = \infty$.* Now @eq:hip-sigma for $j = 0$ says $\sigma = -\frac{p_0}{p - p_0}$, so $\lVert g \rVert_{p_0} \le A^{(p_0 - p)/p_0} = \alpha$ and $d_{Tg}(\alpha) = 0$. The term with $d_{Th}$ is as before, because $q_1 < \infty$ and so $p_1 < \infty$.
:::

This is the **Marcinkiewicz interpolation theorem**. Compared with @thm:hip-riesz-thorin it needs less, because weak bounds, sublinear operators and real scalars are allowed. It also gives less: the constant $C$ is larger than $1$, and the condition $p_j \le q_j$ is new.

## The size of the constant

At the end points of the segment $q \to q_0$ or $q \to q_1$, and $C$ grows like $|q - q_j|^{-1/q}$. This must be so, because a weak bound at an end point need not be a strong bound. For the end points $(1, 1)$ and $(2, 2)$ the constant is
$$ C(p) = 2 \Big( \frac{p}{p - 1} + \frac{p}{2 - p} \Big)^{1/p} \qquad (1 < p < 2) . $$
@fig:hip-constant shows it. It is $19.469$ at $p = 1.1$, $7.6673$ at $p = \frac43$ and $9.9573$ at $p = 1.9$, and its least value is $6.5275$ at $p = 1.567$. For the Fourier transform the true constant at $p = \frac43$ is $0.9367$, so the price for the weaker hypotheses is high.

::: figure fig:hip-constant {fig=n13-hip-constant width=0.7}
The constant $C(p)$ of the theorem for the end points $(1, 1)$ and $(2, 2)$. It tends to $\infty$ at both ends. The least value $6.5275$ is at $p = 1.567$.
:::

::: example ex:hip-maximal (The maximal function)
The operator $M$ is sublinear. It is of weak type $(1, 1)$ with the constant $3^n$ (@thm:ldiff-maximal-inequality) and of type $(\infty, \infty)$ with the constant $1$. Here $r_0 = 1$, the second term is left out, and $1 - \theta = \frac1p$. So $\lVert Mf \rVert_p \le 2 (3^n p')^{1/p} \lVert f \rVert_p$ for $1 < p < \infty$, which is the bound of @prop:ldiff-maximal-lp.

The growth for $p \to 1$ has the right order. On the line let $f = 1_{[-1, 1]}$. For $|x| > 1$ the best interval around $x$ is the one that reaches the far end of $[-1, 1]$, so $Mf(x) = \frac{1}{1 + |x|}$. Hence $\lVert Mf \rVert_p^p \ge 2 \int_1^\infty (1 + x)^{-p} \, dx = \frac{2^{2-p}}{p - 1}$, while $\lVert f \rVert_p^p = 2$. @exr:hip-maximal compares the two constants.
:::

## The hypotheses

::: example ex:hip-limits (What fails without the hypotheses)
*Equal exponents $q_0 = q_1$.* On $(0, 1)$ let $Tf(y) = y^{-1/q} \int_0^1 f \, dx$ with $1 \le q < \infty$. The function $y^{-1/q}$ has $\lVert y^{-1/q} \rVert_{q,\infty} = 1$, and $|\int f| \le \lVert f \rVert_p$. So $T$ is of weak type $(p, q)$ for all $p \ge 1$. But $y^{-1/q}$ is not in $L^q$, so no type $(p, q)$ follows.

*Exponents with $q_j < p_j$.* On $(0, \infty)$ let $Tf(x) = x^{-1/s} f(x)$ with $1 < s < \infty$. Let $\frac1r = \frac1p + \frac1s \le 1$ and $\lVert f \rVert_p = 1$. If $x^{-1/s} |f(x)| > \alpha$, then $x^{-1/s} > t$ or $|f(x)| > \frac{\alpha}{t}$. So the measure of this set is at most $t^{-s} + t^p \alpha^{-p}$ for each $t > 0$. The choice $t^{s+p} = \alpha^p$ gives $2 \alpha^{-r}$. So $T$ is of weak type $(p, r)$ for all $p$ with $s' \le p < \infty$. The function $f(x) = x^{-1/p} (\log x)^{-1/r} 1_{\{x > e\}}$ is in $L^p$, since $\frac pr > 1$. But $|Tf|^r = \frac{1}{x \log x}$ for $x > e$ is not integrable. So $T$ is of type $(p, r)$ for no $p$.
:::

::: check chk:hip-marcinkiewicz
1. A sublinear operator is of weak type $(1, 1)$ and of weak type $(3, 3)$. For which $p$ is it of type $(p, p)$?
2. A sublinear operator is of weak type $(1, 2)$ and of type $(2, \infty)$, both with the constant $1$. Find $p$, $q$ and $C$ at $\theta = \frac12$.
3. In the proof the cut is at $A = \alpha^\sigma$. What is $\sigma$ if $p_0 = q_0$ and $p_1 = q_1$?
:::
