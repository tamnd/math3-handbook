---
title: Operators that depend on $z$
---

In the proof of @thm:hip-riesz-thorin the functions $f_z$ and $h_z$ moved with $z$, and $T$ did not. Stein saw that $T$ may also depend analytically on $z$.

::: definition def:hip-analytic-family (Analytic family) {lean="none: Mathlib has no families of operators on simple functions"}
For each $z$ in the strip $S$ let $T_z$ be a linear map from $S(\mu)$ to the functions on $Y$ that are integrable over each set of finite measure. The maps $T_z$ form an **analytic family of operators** of admissible growth if for all $f \in S(\mu)$ and $h \in S(\nu)$ the function
$$ z \mapsto \int_Y (T_z f) \, h \, d\nu $$
is continuous on $S$ and holomorphic inside $S$, and there are constants $A < \infty$ and $a < \pi$ with $\big| \int_Y (T_z f) h \, d\nu \big| \le \exp( A e^{a |\operatorname{Im} z|} )$. The constants may depend on $f$ and $h$.
:::

The growth condition is that of @prop:hip-growth.

::: theorem thm:hip-stein (Stein interpolation theorem) {lean="none: Mathlib has no interpolation theorem for operators"}
Let $\nu$ be $\sigma$-finite, let $1 \le p_0, p_1, q_0, q_1 \le \infty$, and let $(T_z)$ be an analytic family of admissible growth. Suppose that there is $c \ge 0$ with
$$ \lVert T_{iy} f \rVert_{q_0} \le M_0 \, e^{c|y|} \lVert f \rVert_{p_0} , \qquad \lVert T_{1 + iy} f \rVert_{q_1} \le M_1 \, e^{c|y|} \lVert f \rVert_{p_1} $$
for all $f \in S(\mu)$ and $y \in \mathbb{R}$. Then for $0 < \theta < 1$ and $p, q$ as in @eq:hip-theta
$$ \lVert T_\theta f \rVert_q \le e^{c \sqrt{\theta (1 - \theta)}} \, M_0^{1-\theta} M_1^{\theta} \, \lVert f \rVert_p \qquad (f \in S(\mu)) . $$ {#eq:hip-stein}
:::

The new point is the factor $e^{c|y|}$ on the sides (@fig:hip-strip). We remove it with a function that is small for large $|y|$ and has the value $1$ at $\theta$.

::: figure fig:hip-strip {fig=n13-hip-strip width=0.8}
The strip of Stein's theorem, with the bounds on its two sides. The factor $e^{\kappa (z - \theta)^2}$ is $1$ at the point $\theta$, and the shading shows how its modulus decreases for large $|y|$.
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

This is the **Stein interpolation theorem**. The factor is at most $e^{c/2}$.

::: example ex:hip-bessel (Powers of a multiplier)
On $\mathbb{R}$ let $T_z f$ be the function with the transform $(1 + \xi^2)^{-z} \hat f(\xi)$. For $f, h \in S(\mu)$ Plancherel's theorem gives $\int (T_z f) \overline{h} \, dx = \int (1 + \xi^2)^{-z} \hat f \, \overline{\hat h} \, d\xi$. This function of $z$ is bounded by $\lVert f \rVert_2 \lVert h \rVert_2$ on $S$, it is continuous by dominated convergence, and it is holomorphic inside $S$ by Fubini's theorem and @thm:cif-morera.

For $\operatorname{Re} z = 0$ the multiplier has modulus $1$, so $\lVert T_{iy} f \rVert_2 = \lVert f \rVert_2$. For $\operatorname{Re} z = 1$ the function $T_{1+iy} f$ is the convolution of $f$ with a function that is at most $\int \frac{d\xi}{1 + \xi^2} = \pi$. So $\lVert T_{1+iy} f \rVert_\infty \le \pi \lVert f \rVert_1$. With $c = 0$ the theorem gives $\lVert T_\theta f \rVert_{p'} \le \pi^\theta \lVert f \rVert_p$ for $\frac1p = \frac{1 + \theta}{2}$. For $\theta = \frac12$ the norm from $L^{4/3}$ to $L^4$ is at most $\sqrt\pi = 1.7725$.
:::

::: check chk:hip-stein
1. Let $T_z = e^{z^2} T$, where $T$ has norm $1$ on $L^2$. Find the best $M_0$, $M_1$ with $c = 0$, and compare the bound for $T_\theta$ with its norm.
2. Why may the family $T_z = \exp(-i e^{\pi i z}) \, T$ not be used in the theorem?
:::
