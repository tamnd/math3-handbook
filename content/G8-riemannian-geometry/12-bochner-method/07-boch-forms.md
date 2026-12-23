---
title: Forms of higher degree
---

For $1$-forms the curvature term is $\operatorname{Ric}$. What replaces it for $k$-forms? The same proof gives an answer, and the curvature operator of Section 4.4 makes it readable.

## The curvature term

Each $\Xi \in \Lambda^2 T_pM$ acts on $T_pM$ as a skew map, and by the product rule on forms:
$$ (x \wedge y) w = \langle y, w \rangle x - \langle x, w \rangle y , \qquad (\Xi\omega)(Y_1, \dots, Y_k) = -\sum_j \omega(Y_1, \dots, \Xi Y_j, \dots, Y_k) . $$ {#eq:boch-action}
Then $\langle \Xi w, z \rangle = \langle \Xi, z \wedge w \rangle$. So @eq:rcur-operator says $R(x, y) = \hat{R}(x \wedge y)$, as maps of $T_pM$ and of forms. On forms $\Xi$ is skew too, and
$$ (e_a \wedge e_b) \omega = e^a \wedge i_{e_b}\omega - e^b \wedge i_{e_a}\omega , $$ {#eq:boch-basis-action}
since both sides satisfy the product rule and agree on $1$-forms.

::: proposition prop:boch-forms (Weitzenböck's formula for $k$-forms)
For each $k$-form $\omega$
$$ \Delta_H\omega = \nabla^*\nabla\omega + \mathcal{R}(\omega) , \qquad \mathcal{R}(\omega) = \sum_{i,j} e^i \wedge i_{e_j} \big( R(e_j, e_i)\omega \big) . $$ {#eq:boch-forms}
Let $\Xi_\alpha$ be an orthonormal basis of $\Lambda^2 T_pM$ with $\hat{R} \, \Xi_\alpha = \lambda_\alpha \Xi_\alpha$. Then at $p$
$$ \langle \mathcal{R}(\omega), \omega \rangle = \sum_\alpha \lambda_\alpha \, |\Xi_\alpha\omega|^2 . $$ {#eq:boch-operator-term}
:::

::: proof
Take a frame that is parallel at $p$. By @lem:boch-d and @eq:boch-codifferential
$$ d\delta\omega = -\sum_{i,j} e^i \wedge i_{e_j} \nabla^2_{ij}\omega , \qquad \delta d\omega = -\sum_{i,j} i_{e_j} \big( e^i \wedge \nabla^2_{ji}\omega \big) . $$
Since $i_{e_j}(e^i \wedge \beta) = \delta_{ij}\beta - e^i \wedge i_{e_j}\beta$, the second sum is $\nabla^*\nabla\omega + \sum e^i \wedge i_{e_j} \nabla^2_{ji}\omega$. With @eq:boch-commute the sum of the two is @eq:boch-forms.

In $\mathcal{R}(\omega)$ exchange $i$ and $j$ and take the mean. By @eq:boch-basis-action
$$ \mathcal{R}(\omega) = \tfrac12 \sum_{i,j} (e_i \wedge e_j) \hat{R}(e_j \wedge e_i) \omega = -\sum_{i<j} (e_i \wedge e_j) \hat{R}(e_i \wedge e_j) \omega = -\sum_\alpha \Xi_\alpha \hat{R}(\Xi_\alpha) \omega . $$ {#eq:boch-casimir}
The last step holds because the sum over an orthonormal basis of $\Lambda^2 T_pM$ does not depend on the basis. So $\langle \mathcal{R}(\omega), \omega \rangle = -\sum \lambda_\alpha \langle \Xi_\alpha\Xi_\alpha\omega, \omega \rangle$, and $\Xi_\alpha$ is skew.
:::

For $k = 1$ @eq:boch-forms is @eq:boch-weitzenbock, by @eq:boch-ricci-term. On the unit sphere $\hat{R} = 1$. Then @eq:boch-casimir has a simple value. Apply $e_a \wedge e_b$ twice to $e^1 \wedge \dots \wedge e^k$. If exactly one of $a, b$ is among $1, \dots, k$, the result is $-e^1 \wedge \dots \wedge e^k$. If not, it is $0$. There are $k(n-k)$ pairs of the first kind, so
$$ -\sum_\alpha \Xi_\alpha\Xi_\alpha\omega = k(n-k) \, \omega , \qquad \sum_\alpha |\Xi_\alpha\omega|^2 = k(n-k) \, |\omega|^2 $$ {#eq:boch-sphere-term}
for every $k$-form. So $\mathcal{R}(\omega) = k(n-k)\omega$ on $S^n$. For $k = 1$ this is $\operatorname{Ric} = n - 1$.

## Positive curvature operators

::: theorem thm:boch-meyer (Meyer; Gallot and Meyer)
Let $M$ be a compact connected Riemannian manifold of dimension $n$ whose curvature operator has no negative eigenvalue at any point.

1. Each harmonic form is parallel. So $\dim \mathcal{H}^k(M) \le \binom{n}{k}$ and $b_k(M) \le \binom{n}{k}$.
2. If all eigenvalues are positive at one point, then $\mathcal{H}^k(M) = 0$ and $b_k(M) = 0$ for $0 < k < n$.
:::

As before, the statements on $b_k$ use the stated part of @thm:boch-hodge.

::: proof
Let $\Delta_H\omega = 0$. Take the inner product of @eq:boch-forms with $\omega$ and integrate. By @prop:boch-rough and @eq:boch-operator-term
$$ \int_M |\nabla\omega|^2 \, dV_g + \int_M \sum_\alpha \lambda_\alpha |\Xi_\alpha\omega|^2 \, dV_g = 0 . $$ {#eq:boch-meyer}
Both integrands are $\ge 0$, so $\omega$ is parallel and the second one is $0$ everywhere. A parallel form is known from its value at one point. At the point of part 2 all $\lambda_\alpha > 0$, so all $\Xi_\alpha\omega = 0$. By @eq:boch-sphere-term $k(n-k)|\omega|^2 = 0$ there. So $\omega = 0$ at this point, and hence everywhere.
:::

The condition is stronger than a sign of $K$. For orthonormal $x, y$ we have $K(x, y) = \langle \hat{R}(x \wedge y), x \wedge y \rangle$. So $\hat{R} > 0$ implies $K > 0$. The converse is false, and complex projective space shows that $K > 0$ is not enough for part 2.

::: example ex:boch-cpn (Complex projective space)
Let $J$ be the multiplication by $i$ on the tangent spaces of $\mathbb{C}P^n$, $n \ge 2$, with $1 \le K \le 4$. For an orthonormal basis $e_1, Je_1, \dots, e_n, Je_n$ let $\Omega = \sum e_j \wedge Je_j$ and $J(x \wedge y) = Jx \wedge Jy$. The curvature operator is
$$ \hat{R}(\xi) = \xi + J\xi + 2 \langle \xi, \Omega \rangle \Omega . $$ {#eq:boch-cpn}
Indeed $\langle x \wedge y, \Omega \rangle = \langle Jx, y \rangle$, so the right side gives $K = 1 + \langle Jx, y \rangle^2 + 2\langle Jx, y \rangle^2$, as in @cor:rcur-cpn. With $a_{xy} = \langle Jx, y \rangle$ the last two terms give $a_{xz}a_{yw} - a_{xw}a_{yz} + 2a_{xy}a_{zw}$, whose cyclic sum over $x, y, w$ is $0$. So the first Bianchi identity holds, and @prop:rcur-sectional-determines gives equality.

On $\Lambda^2$ we have $J^2 = 1$. Thus $\hat{R}$ is $0$ where $J\xi = -\xi$, for example for $\xi = e_1 \wedge e_2 - Je_1 \wedge Je_2$. It is $2$ where $J\xi = \xi$ and $\xi \perp \Omega$, and $2n + 2$ on $\Omega$. For $\mathbb{C}P^2$ the eigenvalues are $0, 0, 2, 2, 2, 6$. So $\hat{R}$ is only nonnegative, although $K \ge 1$.

There is a parallel $2$-form, $\omega(X, Y) = \langle JX, Y \rangle$. The map $[z_0 : z'] \mapsto [z_0 : -z']$ is an isometry with a fixed point $p$, it keeps $\omega$, and it acts on $T_p$ as $-1$. So $(\nabla\omega)_p$, a form in three vectors, is equal to $-(\nabla\omega)_p$, and it is $0$. The isometry group is transitive, so $\nabla\omega = 0$. The powers $\omega, \omega \wedge \omega, \dots, \omega^n$ are parallel, so they are harmonic, and $\omega^n \ne 0$. Hence $b_{2j}(\mathbb{C}P^n) \ge 1$ for $0 \le j \le n$, by @prop:boch-shortest. With @thm:boch-meyer no metric on $\mathbb{C}P^n$, $n \ge 2$, has a curvature operator that is nonnegative everywhere and positive at one point.
:::

So the hypothesis in part 2 cannot be weakened to $K > 0$. But it can be weakened in another way. Petersen and Wink showed that $b_k = 0$ for $1 \le k \le \frac{n}{2}$ if the sum of the lowest $n - k$ eigenvalues is positive (@exr:boch-lowest).

::: check chk:boch-forms
1. What is $\mathcal{R}(\omega)$ for $k = n$? Use @eq:boch-operator-term.
2. Find the harmonic $2$-forms of $S^2 \times S^2$. Compare with the bound of @thm:boch-meyer.
3. Can $S^1 \times S^3$ have a metric as in part 2 of @thm:boch-meyer?
:::
