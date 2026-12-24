---
title: The first variation
---

A ball has the least perimeter for its volume. A different question is which sets are *critical*: a small change that keeps the volume does not change the perimeter in first order. We move a set by a field and find the derivative.

For an invertible matrix $M$ let $\operatorname{cof} M = \det M \cdot M^{-T}$ be the matrix of the cofactors. If $M$ maps a small piece of a plane with the unit normal $\nu$ to another piece, then $|\operatorname{cof} M \, \nu|$ is the factor for the area.

::: lemma lem:isop-image (The perimeter of an image)
Let $P(E) < \infty$. Let $\Phi \colon \mathbb{R}^n \to \mathbb{R}^n$ be a $C^1$ diffeomorphism with $\det D\Phi > 0$ that is the identity outside a compact set. Then
$$ P(\Phi(E)) = \int_{\partial^*E} |\operatorname{cof} D\Phi \; \nu_E| \, d\mathcal{H}^{n-1} . $$ {#eq:isop-image}
:::

::: proof
Let $Y \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ with $|Y| \le 1$, and let $Z = \det D\Phi \, (D\Phi)^{-1} (Y \circ \Phi)$. This field is continuous with compact support. Let $\varphi \in C_c^1(\mathbb{R}^n)$ and $\psi = \varphi \circ \Phi^{-1}$. Then $\nabla \varphi = D\Phi^T \, (\nabla \psi) \circ \Phi$. So by the change of variables (@thm:cvar-change-of-variables)
$$ \int Z \cdot \nabla \varphi \, dx = \int \big( (Y \cdot \nabla \psi) \circ \Phi \big) \det D\Phi \, dx = \int Y \cdot \nabla \psi \, dy = - \int \psi \operatorname{div} Y \, dy = - \int \varphi \, d \, dx $$
with $d = (\operatorname{div} Y) \circ \Phi \, \det D\Phi$. Take $\varphi = \rho_\varepsilon(x - \cdot)$. We see that $\operatorname{div} (Z * \rho_\varepsilon) = d * \rho_\varepsilon$. For $\varepsilon \to 0$ the fields $Z * \rho_\varepsilon$ and their divergences converge uniformly to $Z$ and $d$, and all supports are in one compact set. So the Gauss-Green formula for $Z * \rho_\varepsilon$ gives in the limit
$$ \int_{\Phi(E)} \operatorname{div} Y \, dy = \int_E d \, dx = \int_{\partial^*E} Z \cdot \nu_E \, d\mathcal{H}^{n-1} = \int_{\partial^*E} (Y \circ \Phi) \cdot (\operatorname{cof} D\Phi \; \nu_E) \, d\mathcal{H}^{n-1} . $$ {#eq:isop-moved-field}
The supremum of the left side over $Y$ is $P(\Phi(E))$. Every $\eta \in C_c(\mathbb{R}^n; \mathbb{R}^n)$ with $|\eta| \le 1$ is a uniform limit of fields $Y \circ \Phi$ of this kind: mollify $\eta \circ \Phi^{-1}$. So by @eq:hcov-variation-sup the supremum of the right side is the total variation of the vector measure $(\operatorname{cof} D\Phi \; \nu_E) \, \mathcal{H}^{n-1} \llcorner \partial^*E$. This is the right side of @eq:isop-image.
:::

For $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ let $\Phi_t(x) = x + t X(x)$. If $|t| \sup \lVert DX \rVert < 1$, then $x \mapsto y - t X(x)$ is a contraction for each $y$. So $\Phi_t$ is a bijection, and it satisfies the hypotheses of @lem:isop-image.

::: theorem thm:isop-first-variation (First variation of the perimeter)
Let $P(E) < \infty$ and $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$, and write $\operatorname{div}_E X = \operatorname{div} X - \nu_E \cdot DX \, \nu_E$ on $\partial^*E$. Then
$$ \frac{d}{dt} P(\Phi_t(E)) \Big|_{t=0} = \int_{\partial^*E} \operatorname{div}_E X \, d\mathcal{H}^{n-1} . $$ {#eq:isop-first-variation}
If $|E| < \infty$, then
$$ \frac{d}{dt} |\Phi_t(E)| \, \Big|_{t=0} = \int_{\partial^*E} X \cdot \nu_E \, d\mathcal{H}^{n-1} . $$ {#eq:isop-volume-variation}
:::

::: proof
For a matrix $M$ we have $\det(I + tM) = 1 + t \operatorname{tr} M + O(t^2)$ and $(I + tM)^{-T} = I - t M^T + O(t^2)$, uniformly for $M$ in a bounded set. So with $M = DX$
$$ |\operatorname{cof}(I + tM) \, \nu| = \big| \nu + t (\operatorname{tr} M \; \nu - M^T \nu) + O(t^2) \big| = 1 + t (\operatorname{tr} M - \nu \cdot M \nu) + O(t^2) . $$ {#eq:isop-cofactor}
The measure $\mathcal{H}^{n-1}(\partial^*E) = P(E)$ is finite. Integrate and use @eq:isop-image. For the volume $|\Phi_t(E)| = \int_E \det(I + t DX)$ has the derivative $\int_E \operatorname{div} X$, and @cor:fper-gauss-green gives @eq:isop-volume-variation.
:::

The number $\operatorname{div}_E X$ is the *tangential divergence*. It leaves out the stretch in the direction of the normal, which does not change the area.

Let $0 < |E| < \infty$ and $P(E) < \infty$. We call $E$ **critical** for the isoperimetric problem if $\int_{\partial^*E} \operatorname{div}_E X = 0$ for all $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ with $\int_{\partial^*E} X \cdot \nu_E = 0$.

::: corollary cor:isop-critical (The multiplier)
Let $0 < |E| < \infty$ and $P(E) < \infty$.

1. Suppose that $P(E) \le P(\Phi(E))$ for all maps $\Phi = \mathrm{id} + X$ with $|\Phi(E)| = |E|$ for which $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ and $|X| + \lVert DX \rVert$ is small enough. Then $E$ is critical.
2. $E$ is critical if and only if there is a number $\lambda$ with
$$ \int_{\partial^*E} \operatorname{div}_E X \, d\mathcal{H}^{n-1} = \lambda \int_{\partial^*E} X \cdot \nu_E \, d\mathcal{H}^{n-1} \qquad \text{for all } X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n) . $$ {#eq:isop-critical}
3. If $E$ is critical and bounded, then $\lambda = \frac{(n-1) P(E)}{n |E|}$.
:::

::: proof
By @thm:isop-inequality $P(E) > 0$. So there is a field $Y$ with $\int_{\partial^*E} Y \cdot \nu_E = 1$.

*Part 1.* Let $\int_{\partial^*E} X \cdot \nu_E = 0$. The volume $F(s, t)$ of the image of $E$ under $\mathrm{id} + sX + tY$ is a polynomial in $s$ and $t$ near $0$, with $\partial_s F = 0$ and $\partial_t F = 1$ at $0$. By @thm:bder-implicit-function there is a $C^1$ function $t(s)$ with $t(0) = 0$, $t'(0) = 0$ and $F(s, t(s)) = |E|$. So $X_s = sX + t(s) Y$ is $sX + o(s)$ in the $C^1$ norm. The perimeter of the image under $\mathrm{id} + X_s$ has the derivative $\int \operatorname{div}_E X$ at $s = 0$, by @eq:isop-image and @eq:isop-cofactor. It is least for $s = 0$, so the derivative is $0$.

*Part 2.* If $E$ is critical, then let $\lambda = \int_{\partial^*E} \operatorname{div}_E Y$, and use the definition for the field $X - \big( \int_{\partial^*E} X \cdot \nu_E \big) Y$. The converse is clear.

*Part 3.* Take $X(x) = x$ near the closure of $E$. Then $\operatorname{div}_E X = n - 1$, and $\int_{\partial^*E} x \cdot \nu_E = n |E|$.
:::

## Constant mean curvature

Let $E$ be bounded and open with a boundary of class $C^2$. Then the outer normal has a $C^1$ extension $N$ to a neighborhood of $\partial E$ with $|N| = 1$. From $|N|^2 = 1$ we get $N \cdot DN \, w = 0$ for all vectors $w$. So $\operatorname{div} N = \operatorname{div}_E N$ on $\partial E$. It is the sum of the principal curvatures of $\partial E$. We call it $H$ here. For the ball of radius $r$ we can take $N = \frac{x}{|x|}$, so $H = \frac{n-1}{r}$. For $X = \eta N$ with $\eta \in C_c^1$ the terms with $\nabla \eta$ cancel, and
$$ \operatorname{div}_E (\eta N) = \eta H + \nabla \eta \cdot N - (N \cdot N)(\nabla \eta \cdot N) = \eta H . $$ {#eq:isop-curvature}
If $E$ is critical, then $\int_{\partial E} \eta (H - \lambda) = 0$ for all $\eta$. So $H = \lambda$: *the boundary of a critical set has constant mean curvature*. Physicists know this from soap bubbles. The pressure in a bubble is constant, and it is in balance with the tension of the film.

Which sets are critical? The union of two balls of equal radius with disjoint closures is critical with $\lambda = \frac{n-1}{r}$, but its perimeter is not least. We state two theorems without proof.

- *Alexandrov*: a bounded, connected open set in $\mathbb{R}^n$ whose boundary is connected, of class $C^2$ and of constant mean curvature is a ball [@alexandrov1962].
- *Delgadino and Maggi*: among the sets with finite volume and finite perimeter, the critical sets are exactly the finite unions of disjoint balls of equal radius [@delgadinomaggi2019]. The balls may touch.

The second theorem assumes no smoothness at all. So a set of finite perimeter is a general enough object to ask this question, and the answer has no surprises.

::: check chk:isop-first-variation
1. Find both derivatives in @thm:isop-first-variation for the ball $B(0, r)$ and a field with $X(x) = x$ near the ball.
2. Is the ring $\{1 < |x| < 2\}$ in the plane critical?
3. Two disjoint balls have the radii $1$ and $2$. Give a field that shows that their union is not critical.
:::
