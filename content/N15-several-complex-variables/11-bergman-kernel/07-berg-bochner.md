---
title: Extension from the whole boundary
---

On the unit circle in $\mathbb{C}$ the function $\bar z$ is equal to $\frac1z$. It is not the boundary value of a holomorphic function on $\Delta$, since $\oint \bar z \, dz = 2 \pi i \ne 0$. In $\mathbb{C}^n$ with $n \ge 2$ the tangential equations are a necessary condition for such a boundary value, and in this section we show that they are also sufficient. The proof makes the error of an extension so small at $\partial\Omega$ that we can continue it by 0.

::: lemma lem:berg-flat (An extension that is almost holomorphic) {lean="none: not in Mathlib"}
Let $\rho$ be a real $C^\infty$ function on an open set $V \subseteq \mathbb{C}^n$ with $d\rho \ne 0$ on $M = \{ z \in V : \rho(z) = 0 \}$. Each CR function $f$ of class $C^\infty$ on $M$ has an extension $f_2$ of class $C^\infty$ to a neighborhood of $M$ with
$$ \bar\partial f_2 = \rho^2 \beta , $$ {#eq:berg-flat}
where $\beta$ is a $(0, 1)$-form with $C^\infty$ coefficients.
:::

::: proof
A $C^\infty$ function near $M$ that is 0 on $M$ is $\rho$ times a $C^\infty$ function. This follows from Taylor's formula in local coordinates that contain $\rho$. By @prop:berg-cr there is an extension $f_1$ with $\bar\partial f_1 = 0$ on $M$. So $\bar\partial f_1 = \rho \beta_1$ with a smooth form $\beta_1$. Then
$$ 0 = \bar\partial \bar\partial f_1 = \bar\partial\rho \wedge \beta_1 + \rho \, \bar\partial\beta_1 . $$
On $M$ this says $\bar\partial\rho \wedge \beta_1 = 0$, so $\beta_1$ is there a multiple of $\bar\partial\rho$. As in @eq:berg-h there is a $C^\infty$ function $h_2$ near $M$ with $\beta_1 = h_2 \, \bar\partial\rho$ on $M$. Hence $\beta_1 - h_2 \, \bar\partial\rho = \rho \beta_2$. Put $f_2 = f_1 - \frac12 h_2 \rho^2$. Then
$$ \bar\partial f_2 = \rho \beta_1 - h_2 \, \rho \, \bar\partial\rho - \tfrac12 \rho^2 \, \bar\partial h_2 = \rho^2 \bigl( \beta_2 - \tfrac12 \bar\partial h_2 \bigr) . $$
:::

::: theorem thm:berg-bochner (Extension from the boundary) {lean="none: not in Mathlib"}
Let $n \ge 2$, and let $\Omega \subset \mathbb{C}^n$ be a bounded open set with a boundary of class $C^\infty$ such that $\mathbb{C}^n \setminus \overline\Omega$ is connected. Let $f$ be a CR function of class $C^\infty$ on $\partial\Omega$. Then there is exactly one continuous function $F$ on $\overline\Omega$ that is holomorphic on $\Omega$ and equal to $f$ on $\partial\Omega$.
:::

::: proof
*Uniqueness.* The difference of two such functions is 0 on $\partial\Omega$, so it is 0 by @thm:hsev-maximum.

*A form with compact support.* There is one $C^\infty$ function $\rho$ on a neighborhood of $\partial\Omega$ that is a defining function near each boundary point: add local defining functions with a partition of unity. Take $f_2$ from @lem:berg-flat, and multiply it by a cutoff function that is 1 near $\partial\Omega$. This gives $g \in C_c^\infty(\mathbb{C}^n)$ with $g = f$ on $\partial\Omega$ and $\bar\partial g = \rho^2 \beta$ near $\partial\Omega$. Put
$$ \alpha = \bar\partial g \ \text{ on } \Omega , \qquad \alpha = 0 \ \text{ on } \mathbb{C}^n \setminus \Omega . $$
Near $\partial\Omega$ we have $\alpha = \min(\rho, 0)^2 \beta$. The function $t \mapsto \min(t, 0)^2$ is of class $C^1$ on $\mathbb{R}$. So $\alpha$ has coefficients in $C_c^1(\mathbb{C}^n)$. The equation $\bar\partial\alpha = 0$ holds outside of $\partial\Omega$, and at $\partial\Omega$ by continuity.

*The correction.* By @thm:hart-compact with $k = 1$ there is $u \in C_c^1(\mathbb{C}^n)$ with $\bar\partial u = \alpha$, and $u = 0$ on the unbounded component of $\mathbb{C}^n \setminus \operatorname{supp} \alpha$. The set $\mathbb{C}^n \setminus \overline\Omega$ is connected, unbounded and disjoint from $\operatorname{supp} \alpha$. So $u = 0$ on it, and then also on $\partial\Omega$. The function $F = g - u$ is continuous on $\overline\Omega$, with $\bar\partial F = \alpha - \alpha = 0$ on $\Omega$ and $F = f$ on $\partial\Omega$.
:::

Here $n \ge 2$ is used twice. For $n = 1$ there are no tangential equations, and the solution $u$ need not have compact support.

The complement must be connected. On the boundary of the shell $\{ 1 < \lvert z \rvert < 2 \}$ let $f = 0$ on the inner sphere and $f = 1$ on the outer one. This is a CR function. Suppose that $F$ exists. Write $z = (z', z_n)$, and fix $z'$ with $1 < \lvert z' \rvert < 2$. The disc of all $z_n$ with $\lvert z' \rvert^2 + \lvert z_n \rvert^2 < 4$ lies in the shell, and its boundary circle in the outer sphere. So $F = 1$ on this disc by the maximum principle. These discs fill a nonempty open set, and the shell is connected. So $F = 1$ on the whole shell by @thm:hsev-identity, and $F$ is not 0 on the inner sphere.

::: example ex:berg-boundary-sphere (A boundary value found by hand)
Let $c \in \mathbb{C}$ and $f = \bar z (z^2 + c \, w) + \lvert w \rvert^2 z$ on the unit sphere in $\mathbb{C}^2$. For which $c$ does $f$ have a holomorphic extension $F$ to the ball? On the sphere $f = z (\lvert z \rvert^2 + \lvert w \rvert^2) + c \, \bar z w = z + c \, \bar z w$. With $L$ from @eq:berg-sphere-field we get $L f = c \, w^2$. So $f$ is a CR function only for $c = 0$, and then $F(z, w) = z$.
:::

::: check chk:berg-bochner
1. In which step does the proof use that $f$ satisfies the tangential equations?
2. Is $\bar z w$ on the unit sphere of $\mathbb{C}^2$ the boundary value of a holomorphic function on the ball?
3. Why is $\bar\partial f_1 = 0$ on $\partial\Omega$ not enough for the proof?
:::
