---
title: The Euclidean classification
---

In @ex:sym-ellipse of A1, a rotation turns $5x^2 + 4xy + 2y^2 = 6$ into an ellipse with no $xy$ term. There the conic had its centre at $0$. Now we allow linear terms. An isometry of the plane is $x \mapsto R x + t$ with an orthogonal matrix $R$ (@thm:ipl-affine). It changes the matrices of a conic by @eq:cnq-change with $M = R$.

::: theorem thm:cnq-euclidean-normal-form (Euclidean normal form) {lean="none: the proof needs the spectral theorem for symmetric matrices, and it is long"}
For each conic $q$ there is an isometry that, after a nonzero factor, moves $q$ to one of the following conics, with $a \ge b > 0$ and $p > 0$.

| Normal form | Name | Normal form | Name |
| --- | --- | --- | --- |
| $x^2/a^2 + y^2/b^2 - 1$ | ellipse | $x^2/a^2 + y^2/b^2$ | point |
| $x^2/a^2 + y^2/b^2 + 1$ | imaginary ellipse | $x^2/a^2 - y^2/b^2$ | two crossing lines |
| $x^2/a^2 - y^2/b^2 - 1$ | hyperbola | $x^2 - a^2$ | two parallel lines |
| $y^2 - 2 p x$ | parabola | $x^2 + a^2$ | two imaginary parallel lines |
| | | $x^2$ | double line |

In the hyperbola the condition $a \ge b$ is dropped. In the point and in the crossing lines, $b = 1$.
:::

::: proof
By the spectral theorem (@thm:spectral-real) there is an orthogonal matrix $R$ with $R^{\mathsf T} A R = \operatorname{diag}(\lambda_1, \lambda_2)$. We may take $\det R = 1$, by a change of sign of one column. After the rotation $x = R x'$,
$$ q = \lambda_1 x_1^2 + \lambda_2 x_2^2 + 2 b_1' x_1 + 2 b_2' x_2 + c , $$
where we drop the primes on $x$. Since $A \ne 0$, at least one $\lambda_k$ is not zero. Let $\lambda_1 \ne 0$.

If $\lambda_2 \ne 0$ too, the translation $x_k \mapsto x_k - b_k' / \lambda_k$ completes both squares and gives $\lambda_1 x_1^2 + \lambda_2 x_2^2 + k$. Multiply $q$ by $\pm 1/|k|$ when $k \ne 0$. If $\lambda_1$ and $\lambda_2$ have the same sign, we get the ellipse, the imaginary ellipse or the point. If they have opposite signs, we get the hyperbola, after a swap of the axes, or the crossing lines. The swap is a rotation by $\pi/2$, and it also makes $a \ge b$.

If $\lambda_2 = 0$, complete the square in $x_1$ to get $\lambda_1 x_1^2 + 2 b_2' x_2 + c'$. If $b_2' \ne 0$, translate $x_2$ by $c' / (2 b_2')$ to remove $c'$. This leaves $\lambda_1 x_1^2 + 2 b_2' x_2$. A rotation by $\pm\pi/2$ and the factor $1/\lambda_1$ give $y^2 - 2 p x$ with $p = |b_2' / \lambda_1|$. If $b_2' = 0$, we get $\lambda_1 x_1^2 + c'$, which gives the last three forms.
:::

@fig:cnq-normal-form shows an example. The axes of a centred conic are its principal axes, the eigenvectors of $A$ (@cor:principal-axes).

::: example ex:cnq-euclidean (A normal form)
Let $q = 5x^2 + 4xy + 8y^2 - 18x - 36y + 9$. Here $A$ has the rows $(5, 2)$ and $(2, 8)$, with the eigenvalues $4$ and $9$ and the unit eigenvectors $u_1 = (2, -1)/\sqrt5$ and $u_2 = (1, 2)/\sqrt5$. The centre solves $A t = (9, 18)$, so $t = (1, 2)$, and $q(t) = -36$. In the coordinates $x = t + s_1 u_1 + s_2 u_2$,
$$ q = 4 s_1^2 + 9 s_2^2 - 36 , \qquad \text{or} \qquad \frac{s_1^2}{9} + \frac{s_2^2}{4} = 1 . $$
So $q$ is an ellipse with the centre $(1, 2)$, the half-axes $3$ and $2$, the major axis along $u_1$ and the eccentricity $\sqrt5/3$.
:::

::: figure fig:cnq-normal-form {fig=g2-cnq-normal-form}
The Euclidean normal form. (a) The ellipse $5x^2 + 4xy + 8y^2 - 18x - 36y + 9 = 0$ of @ex:cnq-euclidean, with its centre $(1, 2)$ and its axes along the eigenvectors $u_1$ and $u_2$. (b) Its normal form $x^2/9 + y^2/4 = 1$, after a translation and a rotation.
:::

## Invariants

The normal form of a conic is unique. To prove this, we look for numbers that an isometry does not change.

::: proposition prop:cnq-invariants (Invariants of a conic) {lean="none: the proof needs the Euclidean normal form, which this library has not stated yet"}
Under an isometry, the numbers $\operatorname{tr} A$, $\det A$ and $\det \hat A$ do not change. Under $q \mapsto \lambda q$ they are multiplied by $\lambda$, $\lambda^2$ and $\lambda^3$. In particular:

1. If $\det A \ne 0$, the normal form is $\lambda_1 x^2 + \lambda_2 y^2 + k$, where $\lambda_1$, $\lambda_2$ are the roots of $\lambda^2 - (\operatorname{tr} A) \lambda + \det A$ and $k = \det \hat A / \det A$.
2. If $\det A = 0$ and $\det \hat A \ne 0$, the conic is a parabola with $p^2 = -\det \hat A / (\operatorname{tr} A)^3$.
:::

::: proof
For an isometry $x = R x' + t$, @eq:cnq-change gives $A' = R^{\mathsf T} A R = R^{-1} A R$. This matrix is similar to $A$, so it has the same trace and determinant. Also $\det \hat A' = (\det R)^2 \det \hat A = \det \hat A$. The factor $\lambda$ multiplies a $2 \times 2$ determinant by $\lambda^2$ and a $3 \times 3$ one by $\lambda^3$.

For part 1, the form $\lambda_1 x^2 + \lambda_2 y^2 + k$ has $\operatorname{tr} A = \lambda_1 + \lambda_2$, $\det A = \lambda_1 \lambda_2$ and $\det \hat A = \lambda_1 \lambda_2 k$. For part 2, the proof of @thm:cnq-euclidean-normal-form moves $q$ to $\lambda x^2 + 2 \beta y$, with no factor. Its matrix has $\operatorname{tr} A = \lambda$ and $\det \hat A = -\lambda \beta^2$. It is the parabola $x^2 = -2(\beta/\lambda) y$, so $p^2 = \beta^2 / \lambda^2 = -\det \hat A / (\operatorname{tr} A)^3$.
:::

So the invariants fix the normal form when $\det A \ne 0$ and for the parabola. For the last three forms of @thm:cnq-euclidean-normal-form, the distance $2a$ between the two lines fixes it. For example, the ellipse of @ex:cnq-euclidean has $\operatorname{tr} A = 13$, $\det A = 36$ and $\det \hat A = -1296$. So $k = -36$, and $\lambda_1$, $\lambda_2$ are the roots $4$ and $9$ of $\lambda^2 - 13 \lambda + 36$. The numbers $(\operatorname{tr} A)^2 / \det A$ and $(\det \hat A)^2 / (\det A)^3$ do not change under $q \mapsto \lambda q$. The first fixes the ratio $\lambda_1 / \lambda_2$, and so the shape of a centred conic up to similarity. For the ellipse $x^2/a^2 + y^2/b^2 = 1$ the second is $a^2 b^2$, which gives the area $\pi a b$ (@exr:cnq-invariant-shape).

::: check chk:cnq-euclidean
1. Find $\operatorname{tr} A$, $\det A$ and $\det \hat A$ for the conic $xy - 1$.
2. Find the Euclidean normal form of $xy - 1$.
3. Find $p$ in the normal form of the parabola $x^2 - y$.
:::
