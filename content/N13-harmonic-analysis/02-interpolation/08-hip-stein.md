---
title: Operators that depend on $z$
---

In the proof of @thm:hip-riesz-thorin the functions $f_z$ and $h_z$ moved with $z$, and $T$ did not. But the three lines theorem does not see the difference. If $T$ also depends analytically on $z$, the same proof works. This remark of Stein is useful when an operator belongs to a family that has good bounds on $L^2$ for one parameter and on $L^1$ for another.

::: definition def:hip-analytic-family (Analytic family) {lean="none: Mathlib has no families of operators on simple functions"}
Let $S$ be the closed strip $0 \le \operatorname{Re} z \le 1$. For each $z \in S$ let $T_z$ be a linear map from $S(\mu)$ to the functions on $Y$ that are integrable over each set of finite measure. The maps $T_z$ form an **analytic family of operators** of admissible growth if for all $f \in S(\mu)$ and $h \in S(\nu)$ the function
$$ z \mapsto \int_Y (T_z f) \, h \, d\nu $$
is continuous on $S$ and holomorphic inside $S$, and there are constants $A < \infty$ and $a < \pi$ with $\big| \int_Y (T_z f) h \, d\nu \big| \le \exp( A e^{a |\operatorname{Im} z|} )$. The constants may depend on $f$ and $h$.
:::

The growth condition is that of @prop:hip-growth. It only serves to make the three lines theorem true, and its constants do not appear in the result.

::: theorem thm:hip-stein (Stein interpolation theorem) {lean="none: Mathlib has no interpolation theorem for operators"}
Let $\nu$ be $\sigma$-finite, let $1 \le p_0, p_1, q_0, q_1 \le \infty$, and let $(T_z)$ be an analytic family of admissible growth. Suppose that there is $c \ge 0$ with
$$ \lVert T_{iy} f \rVert_{q_0} \le M_0 \, e^{c|y|} \lVert f \rVert_{p_0} , \qquad \lVert T_{1 + iy} f \rVert_{q_1} \le M_1 \, e^{c|y|} \lVert f \rVert_{p_1} $$
for all $f \in S(\mu)$ and $y \in \mathbb{R}$. Then for $0 < \theta < 1$ and $p, q$ as in @eq:hip-theta
$$ \lVert T_\theta f \rVert_q \le e^{c \sqrt{\theta (1 - \theta)}} \, M_0^{1-\theta} M_1^{\theta} \, \lVert f \rVert_p \qquad (f \in S(\mu)) . $$ {#eq:hip-stein}
:::

@fig:hip-strip shows the strip with the two bounds. The new point is the factor $e^{c|y|}$ on the sides. We multiply $F$ by a function that is small for large $|y|$ and has the value $1$ at $\theta$.

::: figure fig:hip-strip {fig=n13-hip-strip width=0.8}
The strip of Stein's theorem. On the left side $T_{iy}$ maps $L^{p_0}$ to $L^{q_0}$, and on the right side $T_{1+iy}$ maps $L^{p_1}$ to $L^{q_1}$. Both bounds may grow like $e^{c|y|}$. The factor $e^{\kappa (z - \theta)^2}$ is $1$ at the point $\theta$, and the shading shows how its modulus decreases for large $|y|$.
:::

::: proof
Let $f \in S(\mu)$ and $h \in S(\nu)$ with $\lVert f \rVert_p = \lVert h \rVert_{q'} = 1$. Let $f_z$ and $h_z$ be as in the proof of @thm:hip-riesz-thorin, with $f_z = f$ if $p = \infty$. Put
$$ F(z) = \int_Y (T_z f_z) \, h_z \, d\nu = \sum_{k,l} |a_k|^{P(z)} |b_l|^{Q(z)} e^{i(\alpha_k + \beta_l)} \int_{B_l} T_z 1_{A_k} \, d\nu . $$
This is a finite sum of products of a bounded exponential function and a function that is analytic by assumption. So $F$ is continuous on $S$, holomorphic inside, and it satisfies the growth condition @eq:hip-growth with some $A$ and some $a < \pi$. On the two sides Hölder's inequality gives, as before,
$$ |F(iy)| \le M_0 e^{c|y|} , \qquad |F(1 + iy)| \le M_1 e^{c|y|} . $$

Let $\kappa > 0$ and $G(z) = F(z) \, e^{\kappa (z - \theta)^2}$. For $z = x + iy$ the new factor has the modulus $e^{\kappa (x - \theta)^2 - \kappa y^2} \le e^{\kappa}$, so $G$ satisfies the growth condition too. Since $c|y| - \kappa y^2 \le \frac{c^2}{4\kappa}$,
$$ |G(iy)| \le M_0 \, e^{\kappa \theta^2 + \frac{c^2}{4\kappa}} , \qquad |G(1 + iy)| \le M_1 \, e^{\kappa (1 - \theta)^2 + \frac{c^2}{4\kappa}} . $$
By @prop:hip-growth and $(1 - \theta) \theta^2 + \theta (1 - \theta)^2 = \theta (1 - \theta)$,
$$ |F(\theta)| = |G(\theta)| \le M_0^{1-\theta} M_1^\theta \, \exp\Big( \kappa \, \theta (1 - \theta) + \frac{c^2}{4\kappa} \Big) . $$
For $c > 0$ the exponent is least at $\kappa = \frac{c}{2 \sqrt{\theta(1 - \theta)}}$, where it is $c \sqrt{\theta (1 - \theta)}$. For $c = 0$ let $\kappa \to 0$. Now $F(\theta) = \int (T_\theta f) h \, d\nu$, and @lem:hip-converse gives @eq:hip-stein.
:::

This is the **Stein interpolation theorem**. The factor is at most $e^{c/2}$. Bounds that grow faster than $e^{c|y|}$ are allowed too, as long as $\log$ of the bound is at most $A e^{a|y|}$ with $a < \pi$; then the constant is another one [@stein1956].

::: example ex:hip-bessel (Powers of a multiplier)
On $\mathbb{R}$ let $T_z f$ be the function with the transform $(1 + \xi^2)^{-z} \hat f(\xi)$. For $f, h \in S(\mu)$ Plancherel's theorem gives $\int (T_z f) \overline{h} \, dx = \int (1 + \xi^2)^{-z} \hat f \, \overline{\hat h} \, d\xi$. This function of $z$ is bounded by $\lVert f \rVert_2 \lVert h \rVert_2$ on $S$, it is continuous by dominated convergence, and it is holomorphic inside $S$ by @prop:cif-integral-holomorphic.

For $\operatorname{Re} z = 0$ the multiplier has modulus $1$, so $\lVert T_{iy} f \rVert_2 = \lVert f \rVert_2$. For $\operatorname{Re} z = 1$ the function $T_{1+iy} f$ is the convolution of $f$ with a function that is at most $\int \frac{d\xi}{1 + \xi^2} = \pi$. So $\lVert T_{1+iy} f \rVert_\infty \le \pi \lVert f \rVert_1$. With $c = 0$ the theorem gives
$$ \lVert T_\theta f \rVert_{p'} \le \pi^\theta \lVert f \rVert_p , \qquad \frac1p = \frac{1 + \theta}{2} . $$
For $\theta = \frac12$ the operator with the multiplier $(1 + \xi^2)^{-1/2}$ maps $L^{4/3}$ to $L^4$ with norm at most $\sqrt\pi = 1.7725$.
:::

The next example has an operator $T$ that does not move, but its bounds are in different spaces with weights. The family appears when we remove the weights.

::: example ex:hip-weights (Change of weights)
Let $T$ be a bounded linear operator on $L^2(\mu)$ with $\mu$ $\sigma$-finite, and let $w_0, w_1$ be measurable functions with $\delta \le w_j \le \frac1\delta$ for some $\delta > 0$. Suppose that $\int |Tf|^2 w_j \, d\mu \le M_j^2 \int |f|^2 w_j \, d\mu$ for $j = 0, 1$. Then the bound holds for the weight $w_\theta = w_0^{1-\theta} w_1^\theta$ with the constant $M_0^{2(1-\theta)} M_1^{2\theta}$.

To see this, let $\rho_z = w_0^{(1-z)/2} w_1^{z/2}$ and $T_z f = \rho_z \, T(\rho_z^{-1} f)$. The logarithms of $w_0$ and $w_1$ are bounded, so $\rho_z^{\pm 1}$ are power series in $z$ that converge uniformly on $X$ for bounded $z$. Hence $\int (T_z f) h \, d\mu = \int T(\rho_z^{-1} f) \, \rho_z h \, d\mu$ is entire in $z$, and it is bounded on $S$, since $|\rho_z|$ depends on $\operatorname{Re} z$ only. For $z = iy$ we have $|\rho_z|^2 = w_0$, so $\lVert T_{iy} f \rVert_2 \le M_0 \lVert f \rVert_2$, and in the same way $\lVert T_{1+iy} f \rVert_2 \le M_1 \lVert f \rVert_2$. The theorem gives $\lVert T_\theta f \rVert_2 \le M_0^{1-\theta} M_1^\theta \lVert f \rVert_2$ for simple $f$, and so for all $f \in L^2$. Now replace $f$ by $\rho_\theta f$. The constant does not depend on $\delta$.
:::

::: check chk:hip-stein
1. Which value of $\theta$ gives the largest factor $e^{c \sqrt{\theta(1-\theta)}}$?
2. Let $T_z = e^{z^2} T$ with a bounded operator $T \colon L^2 \to L^2$ of norm $1$. Find the best $M_0$, $M_1$ with $c = 0$, and compare the bound of the theorem for $T_\theta$ with its norm.
3. Why may the family $T_z = \exp(-i e^{\pi i z}) \, T$ not be used in the theorem?
:::
