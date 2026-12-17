---
title: The Euclidean classification
---

A1, Section 12.3 rotates a conic $x^T A x = 1$ with centre $0$ to its principal axes. Here the conic can have linear terms, and the parabola comes in. We move a conic by an isometry, a rotation followed by a translation, and we multiply its polynomial by a nonzero number.

::: theorem thm:cnq-euclidean-normal-form (Euclidean normal form)
For each conic there is an isometry $x = R x' + t$ with $R$ a rotation, after which the conic has one of the forms

1. $\lambda_1 x^2 + \lambda_2 y^2 + c$ with $\lambda_1 \lambda_2 \ne 0$;
2. $\lambda x^2 + 2p y$ with $\lambda \ne 0$ and $p \ne 0$;
3. $\lambda x^2 + c$ with $\lambda \ne 0$.

In form 1 the numbers $\lambda_1$ and $\lambda_2$ are the eigenvalues of $A$, and $c = \det \hat{A} / \det A$. In forms 2 and 3 the number $\lambda$ is the nonzero eigenvalue of $A$.
:::

::: proof
By the spectral theorem (@thm:spectral-real) there is an orthogonal matrix $R$ with $R^T A R = \operatorname{diag}(\lambda_1, \lambda_2)$. If $\det R = -1$, change the sign of its second column; then $R$ is a rotation. After $x = R x'$ the conic is $\lambda_1 x^2 + \lambda_2 y^2 + 2 k_1 x + 2 k_2 y + f$, where $(k_1, k_2)^T = R^T k$.

If $\lambda_1 \lambda_2 \ne 0$, complete the squares: $\lambda_1 x^2 + 2k_1 x = \lambda_1 (x + k_1/\lambda_1)^2 - k_1^2/\lambda_1$, and the same for $y$. The translation $x \mapsto x - k_1/\lambda_1$, $y \mapsto y - k_2 / \lambda_2$ gives form 1. The translation moves the point $x_0$ with $A x_0 = -k$ to the origin, and $c = F(x_0)$. This point is the centre of the conic. With $\hat{x}_0 = (x_0, 1)^T$ we get $\hat{A} \hat{x}_0 = (A x_0 + k, k^T x_0 + f) = (0, 0, F(x_0))^T$. Let $x_0 = (p_0, q_0)$. Add $p_0$ times the first column and $q_0$ times the second column of $\hat{A}$ to the third column. The third column becomes $\hat{A} \hat{x}_0 = (0, 0, F(x_0))^T$. This does not change the determinant, so $\det \hat{A} = \det A \cdot F(x_0)$.

If one eigenvalue is $0$, number them so that $\lambda_2 = 0$ and $\lambda = \lambda_1 \ne 0$. Complete the square in $x$ and translate in $x$: the conic is $\lambda x^2 + 2k_2 y + f'$. If $k_2 \ne 0$, the translation $y \mapsto y - f'/(2k_2)$ gives form 2 with $p = k_2$. If $k_2 = 0$, we have form 3.
:::

So a conic with $\det A \ne 0$ has a centre and its points are an ellipse, a hyperbola, two crossing lines, one point or the empty set. A conic with $\det A = 0$ is a parabola, two parallel lines, a double line or the empty set. In the normal form $x^2/a^2 + y^2/b^2 = 1$ with $a \ge b$ the eccentricity is $e = \sqrt{1 - b^2/a^2}$, and for the hyperbola $x^2/a^2 - y^2/b^2 = 1$ it is $e = \sqrt{1 + b^2/a^2}$.

## Invariants

The proof finds the normal form, and the next proposition shows that it is unique up to the order of $\lambda_1$ and $\lambda_2$ and up to a common factor.

::: proposition prop:cnq-invariants (Invariants of a conic)
Let $\tau = \operatorname{tr} A$, $\delta = \det A$ and $\Delta = \det \hat{A}$. An isometry does not change $\tau$, $\delta$ and $\Delta$. Multiplication of $F$ by $\mu \ne 0$ changes them to $\mu \tau$, $\mu^2 \delta$ and $\mu^3 \Delta$.
:::

::: proof
An isometry changes $A$ to $R^T A R = R^{-1} A R$ with $R$ orthogonal. Similar matrices have the same trace and determinant. It changes $\hat{A}$ to $T^T \hat{A} T$ with $\det T = \det R = \pm 1$, so $\det \hat{A}$ does not change. The rule for $\mu$ holds because $A$ is $2$ by $2$ and $\hat{A}$ is $3$ by $3$.
:::

The invariants fix the normal form. In form 1 the numbers $\lambda_1, \lambda_2$ are the roots of $\lambda^2 - \tau \lambda + \delta$, and $c = \Delta/\delta$. In form 2 we have $\lambda = \tau$ and $\Delta = -\lambda p^2$, so $p^2 = -\Delta/\tau$. A rotation of $180^\circ$ changes the sign of $p$. In form 3 both $\delta$ and $\Delta$ are zero, and @sec:cnq-compute finds $c$ from one more invariant.

::: figure fig:cnq-normal-form {fig=g2-cnq-normal-form width=1.0}
Left: the conic $5x^2 - 4xy + 8y^2 - 6x - 12y - 27 = 0$, with its centre $(1, 1)$ and its axes in the directions $(2, 1)$ and $(-1, 2)$. Right: the same ellipse after the rotation and the translation, $u^2/9 + v^2/4 = 1$.
:::

::: example ex:cnq-normal-form (A rotated ellipse)
Take $F = 5x^2 - 4xy + 8y^2 - 6x - 12y - 27$, as in @fig:cnq-normal-form. Here
$$A = \begin{pmatrix} 5 & -2 \\ -2 & 8 \end{pmatrix}, \qquad k = \begin{pmatrix} -3 \\ -6 \end{pmatrix}, \qquad \tau = 13, \quad \delta = 36.$$
The eigenvalues are the roots of $\lambda^2 - 13\lambda + 36$, which are $4$ and $9$, with the eigenvectors $(2, 1)$ and $(-1, 2)$. The centre solves $A x_0 = (3, 6)^T$, so $x_0 = (1, 1)$, and $F(1, 1) = -36$. Then $\Delta = 36 \cdot (-36) = -1296$. In the coordinates $u, v$ along the unit eigenvectors from the centre, the conic is $4u^2 + 9v^2 - 36$, or
$$\frac{u^2}{9} + \frac{v^2}{4} = 1.$$
It is an ellipse with half axes $3$ and $2$, so $c = \sqrt{5}$ and $e = \sqrt{5}/3$. The foci are $(1, 1) \pm \sqrt{5} \cdot (2, 1)/\sqrt{5}$, that is, $(3, 2)$ and $(-1, 0)$.
:::

::: check chk:cnq-euclidean
1. Find the normal form of $x^2 + y^2 - 4x + 2y = 4$.
2. Compute $\tau$, $\delta$ and $\Delta$ for the conic $xy - 1$, and find its normal form and its eccentricity.
3. Can an isometry move a conic with $\det A > 0$ to a conic with $\det A < 0$?
:::
