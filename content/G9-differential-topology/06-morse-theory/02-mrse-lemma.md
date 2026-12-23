---
title: The normal form
---

The second derivatives of a function on a manifold depend on the chart. At a critical point they give a quadratic form that does not. If this form is nondegenerate, it describes the function near the point up to a change of coordinates.

## The Hessian at a critical point

Let $f \colon M \to \mathbb{R}$ be smooth, $\dim M = n$, and let $p$ be a [[critical-point|critical point]], so $df_p = 0$. For $v, w \in T_pM$ choose smooth vector fields $V$ and $W$ near $p$ with $V_p = v$ and $W_p = w$, and put
$$ \operatorname{Hess}_p f(v, w) = V(Wf)(p) . $$ {#eq:mrse-hessian}
We have $V(Wf)(p) - W(Vf)(p) = df_p([V, W]_p) = 0$, so the value is symmetric in $v$ and $w$. The value is $v(Wf)$, so it depends on $V$ only through $v$. By the symmetry it depends on $W$ only through $w$. So $\operatorname{Hess}_p f$ is a symmetric bilinear form on $T_pM$, and no chart was used. In coordinates $x_1, \dots, x_n$ its matrix is the [[hessian-matrix|Hessian matrix]] $\bigl( \partial_i \partial_j f(p) \bigr)$. For a curve $\gamma$ in $M$ with $\gamma(0) = p$ and $\gamma'(0) = v$ we have
$$ (f \circ \gamma)''(0) = \operatorname{Hess}_p f(v, v) , $$ {#eq:mrse-second-derivative}
since the term with $\gamma''(0)$ is multiplied by $df_p = 0$.

::: pitfall pit:mrse-hessian (Second derivatives away from critical points)
At a point with $df_p \neq 0$ the matrix $(\partial_i\partial_j f)$ has no meaning without a chart. The function $x$ on $\mathbb{R}$ has the second derivative $0$ at $0$. In the coordinate $y$ with $x = y + y^2$ it is $2$. So do not ask for the index of a point that is not critical.
:::

::: definition def:mrse-index (Nondegenerate critical points, index, Morse function) {lean="none: Mathlib has the Hessian of maps between vector spaces as a second derivative, and no Hessian of a function on a manifold"}
Let $f \colon M \to \mathbb{R}$ be smooth.

- A critical point $p$ is a **nondegenerate critical point** if $\operatorname{Hess}_p f$ is a nondegenerate form.
- The **index of a critical point** $p$ is the largest dimension of a subspace of $T_pM$ on which $\operatorname{Hess}_p f$ is negative definite. We write $\lambda$ for it.
- $f$ is a **Morse function** if all its critical points are nondegenerate. If the manifold has a boundary, we also require that no critical point lies on the boundary.
:::

By the law of inertia (@thm:form-sylvester) the index is the number of negative eigenvalues of the matrix $(\partial_i\partial_j f(p))$ in any chart. In dimension $0$ each point is a nondegenerate critical point of index $0$. A local minimum that is nondegenerate has index $0$, and a local maximum has index $n$. Critical points on a boundary are not allowed in this chapter. A chart there is only half of a chart, and the normal form below does not describe the function.

::: example ex:mrse-torus (Four positions of a ring)
Tilt the ring of @eq:mrse-torus. With the angle $\alpha \in [0, \pi/2]$ between its axis and the vertical, the height is
$$ h_\alpha(u, v) = r \sin u \cos\alpha + (R + r\cos u)\cos v \sin\alpha . $$

*Lying,* $\alpha = 0$. Then $h_0 = r \sin u$. All points with $u = \pi/2$ or $u = 3\pi/2$ are critical, two whole circles. The Hessian is $0$ along the circles, so $h_0$ is not a Morse function.

*Tilted,* $\alpha > 0$. From $\partial_v h_\alpha = 0$ we get $\cos v = \pm 1$, since $R + r \cos u > 0$. Then $h_\alpha = \pm R\sin\alpha + r\sin(u \pm \alpha)$, and $\partial_u h_\alpha = 0$ gives $\sin(u \pm \alpha) = \pm 1$, with free signs. So there are four critical points. At them $\partial_u\partial_v h_\alpha = 0$, and $\partial_v^2 h_\alpha$ has the sign of $-\cos v$. We read off the table.

| Value | $R\sin\alpha + r$ | $R\sin\alpha - r$ | $-R\sin\alpha + r$ | $-R\sin\alpha - r$ |
| --- | --- | --- | --- | --- |
| Index | $2$ | $1$ | $1$ | $0$ |

For $\sin\alpha < r/R$ the second point is lower than the third. For $\sin\alpha = r/R$ both have the height $0$: one horizontal plane is tangent to the ring at two points. For $\sin\alpha > r/R$, in particular for the standing ring with $\alpha = \pi/2$, the third point is lower. So a Morse function can have two critical points on one level, and @fig:mrse-tilt shows what a small tilt does.
:::

## The lemma of Morse

Taylor's formula with the integral remainder writes a function with a critical point at $\mathbf{0}$ as a quadratic form whose coefficients depend on the point.

::: lemma lem:mrse-hadamard (Hadamard's lemma of the second order) {lean="none: Mathlib has Taylor's formula with an integral remainder and no form with a symmetric matrix of smooth coefficients"}
Let $U \subseteq \mathbb{R}^n$ be open and convex with $\mathbf{0} \in U$, and let $f \colon U \to \mathbb{R}$ be smooth with $f(\mathbf{0}) = 0$ and $df_{\mathbf{0}} = 0$. Then there are smooth functions $h_{ij} = h_{ji}$ on $U$ with
$$ f(\mathbf{x}) = \sum_{i, j} h_{ij}(\mathbf{x}) \, x_i x_j , \qquad h_{ij}(\mathbf{0}) = \tfrac12 \partial_i\partial_j f(\mathbf{0}) . $$
:::

::: proof
Fix $\mathbf{x}$ and let $g(t) = f(t\mathbf{x})$ for $t \in [0, 1]$. Then $g(0) = g'(0) = 0$. Integration by parts gives $g(1) = \int_0^1 g'(t) \, dt = \int_0^1 (1 - t) g''(t) \, dt$. Here $g''(t) = \sum_{i,j} \partial_i\partial_j f(t\mathbf{x}) \, x_i x_j$. So the functions $h_{ij}(\mathbf{x}) = \int_0^1 (1 - t) \, \partial_i\partial_j f(t\mathbf{x}) \, dt$ have the claimed properties. They are smooth, since we may differentiate under the integral.
:::

::: theorem thm:mrse-morse-lemma (Morse lemma) {lean="none: Mathlib has no Morse functions"}
Let $p$ be a nondegenerate critical point of index $\lambda$ of a smooth function $f$ on an $n$-manifold $M$. Then there is a chart $(x_1, \dots, x_n)$ of $M$ at $p$, with $p$ at the origin, in which
$$ f = f(p) - x_1^2 - \dots - x_\lambda^2 + x_{\lambda+1}^2 + \dots + x_n^2 . $$ {#eq:mrse-normal-form}
:::

::: proof
For $n = 0$ there is nothing to show. Take a chart with $p$ at $\mathbf{0}$ and a ball around $\mathbf{0}$ as its image, and subtract the constant $f(p)$. By @lem:mrse-hadamard we have $f(\mathbf{x}) = \mathbf{x}^T H(\mathbf{x}) \mathbf{x}$ with a smooth symmetric matrix $H(\mathbf{x})$, and $H_0 = H(\mathbf{0})$ is invertible. We look for a matrix $Q(\mathbf{x})$ with $Q^T H_0 Q = H$, that is, for a square root.

Let $B(\mathbf{x}) = H_0^{-1} H(\mathbf{x})$. It is near the unit matrix $I$ for small $\mathbf{x}$. Since $H$ and $H_0$ are symmetric,
$$ B^T H_0 = H H_0^{-1} H_0 = H = H_0 B . $$
By induction $(B^T)^k H_0 = H_0 B^k$ for all $k$, and so $q(B)^T H_0 = H_0 q(B)$ for each polynomial $q$, and for each power series that converges at $B$. Let $Q = \sum_k \binom{1/2}{k} (B - I)^k$ be the binomial series of $B^{1/2}$. It converges for $\lVert B - I \rVert < 1$ together with its derivatives, so $Q(\mathbf{x})$ is smooth near $\mathbf{0}$. It satisfies $Q^2 = B$ and $Q(\mathbf{0}) = I$. Hence
$$ Q^T H_0 Q = H_0 Q^2 = H_0 B = H . $$
Put $\mathbf{y} = Q(\mathbf{x})\mathbf{x}$. The derivative of this map at $\mathbf{0}$ is $Q(\mathbf{0}) = I$, so $\mathbf{y}$ gives coordinates near $p$. In them $f = \mathbf{x}^T Q^T H_0 Q \mathbf{x} = \mathbf{y}^T H_0 \mathbf{y}$ is a fixed quadratic form. A linear change of $\mathbf{y}$ makes it a sum of squares with the signs $\pm 1$, and the number of minus signs is $\lambda$ by @thm:form-sylvester.
:::

This is the **Morse lemma**. We call such a chart a *Morse chart* at $p$. @fig:mrse-lemma shows one in a case with a formula.

::: figure fig:mrse-lemma {fig=g9-mrse-lemma width=0.95}
Level curves of $f(x, y) = x^2 + x^3 - y^2$ near its saddle point. (a) In the coordinates $x$ and $y$. (b) In the coordinates $X = x\sqrt{1 + x}$ and $Y = y$, where $f = X^2 - Y^2$. The grid of (b) is drawn in (a) too.
:::

::: example ex:mrse-coordinates (A chart with a formula)
For $f(x, y) = x^2 + x^3 - y^2$ the matrix of @lem:mrse-hadamard can be $H = \operatorname{diag}(1 + x, -1)$. The proof gives $X = x\sqrt{1 + x}$ and $Y = y$. The derivative of $X$ is $(1 + \frac32 x)/\sqrt{1 + x}$, so $X$ is a coordinate for $x > -\frac23$ only. At $x = -\frac23$ lies the other critical point of $f$. There $f$ has the Hessian $\operatorname{diag}(-2, -2)$ and the index $2$. A chart in which $f = X^2 - Y^2$ cannot contain it.
:::

::: corollary cor:mrse-isolated (Nondegenerate critical points are isolated) {lean="none: Mathlib has no Morse functions"}
A nondegenerate critical point has a neighbourhood without another critical point. A Morse function on a compact manifold has only finitely many critical points.
:::

::: proof
In a Morse chart $df = 2(-x_1, \dots, -x_\lambda, x_{\lambda+1}, \dots, x_n)$ vanishes only at the origin. The set of all critical points is closed, so in a compact manifold it is compact. A compact set whose points are all isolated is finite.
:::

::: example ex:mrse-degenerate (Degenerate critical points)
The function $x^3$ on $\mathbb{R}$ has a degenerate critical point at $0$. For $\varepsilon > 0$ the function $x^3 + \varepsilon x$ has no critical point, and $x^3 - \varepsilon x$ has two, a maximum and a minimum. So a degenerate point has no fixed normal form that survives a small change.

The monkey saddle $f(x, y) = x^3 - 3xy^2$ has the Hessian $0$ at the origin. Three valleys go down from it, two for the legs and one for the tail. It is the real part of $z^3$. Push it by a linear function, the real part of $cz$ with $c \neq 0$. The critical points of $\operatorname{Re}(z^3 + cz)$ are the zeros of $3z^2 + c$, two different points. The Hessian matrix there has the determinant $-|6z|^2 < 0$, so both are saddle points of index $1$. A push in any direction splits the monkey saddle into two usual saddles.
:::

::: check chk:mrse-lemma
1. Find the critical points of $f(x, y) = x^3 - 3x + y^2$ and their indices. What is the index of the same points for $-f$?
2. Let $f$ be constant on a curve that runs through a critical point $p$. Can $p$ be nondegenerate? What if $f$ is critical at each point of the curve?
3. In the proof of @thm:mrse-morse-lemma, why is it not enough to find a smooth $Q$ with $Q^2 = B$?
:::
