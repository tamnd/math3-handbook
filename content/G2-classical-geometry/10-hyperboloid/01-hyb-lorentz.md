---
title: The Lorentz form
---

The dot product of $\mathbb{R}^3$ is positive on each nonzero vector. In this section we change the sign of its last term. The new form takes negative values too, and the inequality of Cauchy and Schwarz turns around.

::: definition def:hyb-lorentz-form (Lorentz form)
The **Lorentz form** on $\mathbb{R}^3$ is
$$\langle x, y \rangle = x_1 y_1 + x_2 y_2 - x_3 y_3 = x^{\mathsf{T}} J y, \qquad J = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{pmatrix}.$$
:::

::: lean def:hyb-lorentz-form
:::

In Chapters 10 to 12 the brackets $\langle x, y \rangle$ mean the Lorentz form, and $x \cdot y$ is the dot product. The form is symmetric and bilinear (@def:form-bilinear). Its matrix $J$ is invertible, so it is nondegenerate (@def:form-nondegenerate), and its signature is $(2, 1)$ (@def:form-signature). By Sylvester's law (@thm:form-sylvester), each form of signature $(2, 1)$ on $\mathbb{R}^3$ has the matrix $J$ in a suitable basis. So this one form covers all cases. Note that $J^2 = I$ and $\langle J a, x \rangle = a \cdot x$.

## Three kinds of vectors

::: definition def:hyb-timelike (Timelike, spacelike and lightlike vectors)
Let $x \ne 0$ be a vector of $\mathbb{R}^3$. It is a **timelike vector** when $\langle x, x \rangle < 0$, a **spacelike vector** when $\langle x, x \rangle > 0$, and a **lightlike vector** when $\langle x, x \rangle = 0$.
:::

::: lean def:hyb-timelike
:::

::: definition def:hyb-light-cone (Light cone)
The **light cone** is the set of the vectors $x$ with $\langle x, x \rangle = 0$, that is, $x_1^2 + x_2^2 = x_3^2$.
:::

::: lean def:hyb-light-cone
:::

Write $x' = (x_1, x_2)$. A vector is timelike when $|x'| < |x_3|$, inside the double cone of @fig:hyb-light-cone, and spacelike when $|x'| > |x_3|$, outside it. The names come from physics. Hermann Minkowski in 1908 joined space and time into one space with such a form, with $x_3$ as time [@minkowski1909]. Light from $0$ spreads along the cone, and a slower body moves inside it.

::: figure fig:hyb-light-cone {fig=g2-hyb-light-cone width=0.62}
The plane $x_2 = 0$. The light cone meets it in the two dashed lines, and the shaded region holds the timelike vectors with $x_3 > 0$. The upper branch through $e_3 = (0, 0, 1)$ is part of the sheet $\mathbf{H}^2$ of @sec:hyb-model.
:::

The orthogonal complement of $x$ is $x^{\perp} = \{ y : \langle x, y \rangle = 0 \}$. For $x \ne 0$ it is a plane through $0$. Unlike for the dot product, $x$ lies in $x^{\perp}$ when $x$ is lightlike.

::: lemma lem:hyb-complement (The complement of a timelike vector)
Let $x$ be timelike. Then $\langle y, y \rangle > 0$ for each nonzero $y$ in $x^{\perp}$, and each vector $v$ is $a x + z$ for exactly one number $a$ and one $z$ in $x^{\perp}$.
:::

::: proof
Let $y \ne 0$ lie in $x^{\perp}$, so that $x' \cdot y' = x_3 y_3$. If $y_3 = 0$, then $\langle y, y \rangle = |y'|^2 > 0$. Otherwise the Cauchy-Schwarz inequality in $\mathbb{R}^2$ gives
$$|x_3| \, |y_3| = |x' \cdot y'| \le |x'| \, |y'| < |x_3| \, |y'|.$$
So $|y_3| < |y'|$ and $\langle y, y \rangle > 0$. For the second claim, $a = \langle v, x \rangle / \langle x, x \rangle$ and $z = v - a x$ is the only choice.
:::

::: lean lem:hyb-complement
:::

So on the plane $x^{\perp}$ the Lorentz form is an inner product, with lengths and angles. This is why angles make sense in the hyperbolic plane.

## The reversed inequality

::: theorem thm:hyb-reverse-cauchy-schwarz (Reversed Cauchy-Schwarz inequality) {lean="none: this library has not stated it yet"}
Let $x$ be timelike and $y$ any vector.

1. $\langle x, y \rangle^2 \ge \langle x, x \rangle \langle y, y \rangle$, with equality exactly when $y$ is a multiple of $x$.
2. If $y$ is also timelike, then $\langle x, y \rangle < 0$ when $x_3$ and $y_3$ have the same sign, and $\langle x, y \rangle > 0$ when they have opposite signs.
:::

::: proof
For part 1, write $y = a x + z$ with $z$ in $x^{\perp}$, by @lem:hyb-complement. Then
$$\langle x, y \rangle^2 - \langle x, x \rangle \langle y, y \rangle = a^2 \langle x, x \rangle^2 - \langle x, x \rangle (a^2 \langle x, x \rangle + \langle z, z \rangle) = -\langle x, x \rangle \langle z, z \rangle,$$
which is positive unless $z = 0$. For part 2, $|x' \cdot y'| \le |x'| \, |y'| < |x_3 y_3|$, so $\langle x, y \rangle = x' \cdot y' - x_3 y_3$ has the sign of $-x_3 y_3$.
:::

For the spacelike vectors $(1, 0, 0)$ and $(0, 1, 0)$ part 1 fails, since $0 < 1$.

::: check chk:hyb-lorentz
1. Sort the vectors $(1, 1, 2)$, $(3, 4, 5)$ and $(2, 0, 1)$ into timelike, spacelike and lightlike.
2. Check part 1 of @thm:hyb-reverse-cauchy-schwarz for $x = (0, 0, 1)$ and $y = (1, 1, 2)$.
3. Find a nonzero vector in $e_3^{\perp}$. Of which type is it, and why does @lem:hyb-complement predict this?
:::
