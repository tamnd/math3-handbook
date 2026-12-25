---
title: Harmonic differentials
---

A harmonic function on a compact surface is constant, as this section shows. So on a compact surface the right objects are not harmonic functions but forms that are locally $du$ with $u$ harmonic. All forms in this chapter are smooth and have complex coefficients unless we say otherwise.

## The definition

::: definition def:hodg-harmonic-differential (Harmonic differential) {lean="none: Mathlib has no differential forms on a manifold, and no exterior derivative or star operator on them"}
Let $X$ be a Riemann surface. A **harmonic differential** on $X$ is a smooth $1$-form $\omega$ on $X$ with

$$ d\omega = 0 \qquad \text{and} \qquad d \star \omega = 0 . $$ {#eq:hodg-harmonic}
:::

In a chart let $\omega = P \, dx + Q \, dy$, so that $\star \omega = - Q \, dx + P \, dy$. Then $d\omega = (Q_x - P_y) \, dx \wedge dy$ and $d \star \omega = (P_x + Q_y) \, dx \wedge dy$. So $\omega$ is harmonic exactly when

$$ P_y = Q_x \qquad \text{and} \qquad P_x = - Q_y . $$ {#eq:hodg-harmonic-chart}

These are the Cauchy-Riemann equations for $P - iQ$ when $P$ and $Q$ are real. A harmonic differential also satisfies $P_{xx} + P_{yy} = - Q_{yx} + Q_{xy} = 0$, and in the same way $Q$ is harmonic.

::: proposition prop:hodg-harmonic-local (Local form) {lean="none: the statement uses harmonic differentials on a surface, which Mathlib does not have"}
A smooth $1$-form $\omega$ on $X$ is harmonic if and only if each point of $X$ has a neighbourhood $U$ and a complex harmonic function $u$ on $U$ with $\omega = du$ on $U$.
:::

::: proof
For a smooth function $u$ in a chart, $d \star du = (u_{xx} + u_{yy}) \, dx \wedge dy$. If $\omega = du$ with $u$ harmonic, then $d\omega = 0$ and $d \star \omega = 0$. Conversely let $\omega$ be harmonic. On a chart disc the closed form $\omega$ is $du$ for a smooth $u$, by the Poincaré lemma (@thm:drc-poincare-lemma) for its real and imaginary parts. Then $0 = d \star du$ says that $u$ is harmonic.
:::

Near each point a real harmonic $u$ is the real part of a holomorphic function (@thm:harm-conjugate-exists). This holds only locally. On $\mathbb{C} \setminus \{ 0 \}$ the function $\log |z|$ is harmonic, and it is not the real part of a holomorphic function there.

::: lemma lem:hodg-harmonic-constant (Harmonic functions on a compact surface)
A harmonic function on a compact Riemann surface is constant.
:::

::: proof
The real and imaginary parts are harmonic, so let $u$ be real. Since $X$ is compact, $u$ attains its maximum $M$. The set $\{ u = M \}$ is closed and not empty. It is open too: if $u(p) = M$, then the maximum principle (@thm:harm-maximum) in a chart disc at $p$ shows that $u = M$ on this disc. Since $X$ is connected, $u = M$ on $X$.
:::

::: lean lem:hodg-harmonic-constant
:::

So on a compact surface a harmonic differential that is $df$ for a global function $f$ is $0$. The harmonic differentials of a compact surface are found through their periods, not through functions.

## Holomorphic and antiholomorphic parts

By @prop:sdf-star-conformal, $\star$ multiplies forms of type $(1, 0)$ by $-i$ and forms of type $(0, 1)$ by $i$. So the two parts of a $1$-form $\omega$ are

$$ \omega^{1, 0} = \tfrac{1}{2} (\omega + i \star \omega) , \qquad \omega^{0, 1} = \tfrac{1}{2} (\omega - i \star \omega) . $$ {#eq:hodg-parts-star}

::: proposition prop:hodg-harmonic-split (Harmonic is holomorphic plus antiholomorphic) {lean="none: the statement uses harmonic differentials and the star operator on a surface, which Mathlib does not have"}
A smooth $1$-form $\omega$ on $X$ is harmonic if and only if $\omega = \alpha + \bar\beta$ with $\alpha, \beta \in \Omega(X)$. The forms $\alpha$ and $\beta$ are unique. If $\omega$ is harmonic, then so are $\star \omega$ and $\bar\omega$.
:::

::: proof
Let $\omega$ be harmonic. By @eq:hodg-parts-star the form $\omega^{1, 0}$ is closed, so $\alpha = \omega^{1, 0}$ is in $\Omega(X)$ by @thm:sdf-closed. In the same way $\omega^{0, 1}$ is closed, and its conjugate $\beta$ is a closed form of type $(1, 0)$, so $\beta \in \Omega(X)$.

Conversely, let $\alpha \in \Omega(X)$. Then $d\alpha = 0$ by the same theorem and $d \star \alpha = - i \, d\alpha = 0$, so $\alpha$ is harmonic. The equations @eq:hodg-harmonic are linear, and $\star \bar\omega = \overline{\star \omega}$, so $\bar\omega$ is harmonic when $\omega$ is, and $\alpha + \bar\beta$ is harmonic. Since $\alpha$ has type $(1, 0)$ and $\bar\beta$ type $(0, 1)$, they are the two parts of $\omega$, which are unique. Last, $\star \star \omega = - \omega$ is closed when $\omega$ is, so $\star \omega$ is harmonic.
:::

For example, $\mathbb{P}^1$ has no holomorphic differential but $0$ (@prop:sdf-sphere-dz). So it has no harmonic differential but $0$. The surface $X_{a, b}$ of @ex:hodg-l-shape has the harmonic differentials $dz$ and $d\bar z$, and so $dx$ and $dy$. We shall see that there are two more dimensions of them.

::: proposition prop:hodg-torus (Harmonic differentials on a torus) {lean="none: Mathlib has no de Rham cohomology and no differential forms on a manifold"}
The harmonic differentials on $X = \mathbb{C}/\Lambda$ are the forms $a \, dx + b \, dy$ with $a, b \in \mathbb{C}$. Each class in $H^1(X; \mathbb{C})$ contains exactly one of them.
:::

::: proof
The forms $dx$ and $dy$ are invariant under translations, so they are forms on $X$, and they are harmonic. Each $\alpha \in \Omega(X)$ is $c \, dz$ with $c \in \mathbb{C}$ by @prop:sdf-torus-dz. By @prop:hodg-harmonic-split the harmonic differentials are the $c \, dz + c' \, d\bar z$, and these are the combinations of $dx$ and $dy$ (@fig:hodg-harmonic-torus).

The space $H^1(X; \mathbb{C})$ has dimension $2$ (@prop:drc-torus). The form $a \, dx + b \, dy$ has the period $a \operatorname{Re} \lambda + b \operatorname{Im} \lambda$ along the segment from $0$ to $\lambda \in \Lambda$. If it is $0$ for two $\lambda$ that are independent over $\mathbb{R}$, then $a = b = 0$. So the map from the harmonic differentials to $H^1(X; \mathbb{C})$ is injective between spaces of dimension $2$, and it is bijective.
:::

Here $H^1(X; \mathbb{C})$ is the space of the closed complex $1$-forms modulo the forms $df$ with $f$ complex. A complex form is closed or exact exactly when its real and imaginary parts are, so $\dim_{\mathbb{C}} H^1(X; \mathbb{C}) = \dim_{\mathbb{R}} H^1(X)$.

::: figure fig:hodg-harmonic-torus {fig=g6-hodg-harmonic-torus width=0.92}
Three closed forms on the square torus, drawn on the unit square. The arrow at a point has the components $P$ and $Q$ of $P \, dx + Q \, dy$. (a) The harmonic form $dx$. (b) The harmonic form $dy = \star dx$. (c) The form $dx + df$ with $f = \frac{1}{8} \sin(2 \pi x) \cos(2 \pi y)$. It has the same periods as $dx$, and a larger norm.
:::

## The shortest form in a class

::: example ex:hodg-shortest (Least norm on the square torus)
Let $X = \mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$, and let $f$ be a smooth function on $X$. By Fubini's theorem and the periodicity of $f$, $\langle df, dx \rangle = \int_0^1 \int_0^1 f_x \, dx \, dy = 0$. So

$$ \| dx + df \|^2 = \| dx \|^2 + \| df \|^2 \ge \| dx \|^2 = 1 . $$

All closed forms with the periods of $dx$ have the form $dx + df$. So $dx$ is the shortest form in its class. For the $f$ of @fig:hodg-harmonic-torus, $f_x = \frac{\pi}{4} \cos(2 \pi x) \cos(2 \pi y)$ and $f_y = - \frac{\pi}{4} \sin(2 \pi x) \sin(2 \pi y)$. The mean of each square is $\frac{\pi^2}{16} \cdot \frac{1}{4}$, so $\| df \|^2 = \pi^2/32 \approx 0.31$.
:::

This is the pattern for every compact surface. The harmonic form of a class is the closed form of least norm in it, that is, the foot of the perpendicular from $0$ to the set of all $\omega + df$. To find feet of perpendiculars we need a complete space.

::: check chk:hodg-harmonic
1. Is $x \, dx - y \, dy$ harmonic on $\mathbb{C}$? Is $x \, dy$? Is $y \, dx + x \, dy$?
2. Write $dx$ on $\mathbb{C}$ as $\alpha + \bar\beta$ with holomorphic differentials $\alpha$ and $\beta$.
3. On $\mathbb{C} \setminus \{ 0 \}$ let $\omega = d \log |z|$. Find $\star \omega$ and the holomorphic part $\omega^{1, 0}$.
:::
