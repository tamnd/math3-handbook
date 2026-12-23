---
title: Local invertibility
---

We start with linear maps, where the answer is complete. Let $T \colon \mathbb{R}^n \to \mathbb{R}^n$ be linear, with the matrix $A$. By the invertible matrix theorem of A1 (@thm:invertible-matrix), these statements are equivalent: $T$ is one to one, $T$ is onto, $A$ is invertible, $\det A \ne 0$. Then the inverse map is linear, with the matrix $A^{-1}$. An affine map $\mathbf{x} \mapsto \mathbf{c} + A\mathbf{x}$ is invertible under the same condition, and its inverse is $\mathbf{y} \mapsto A^{-1}(\mathbf{y} - \mathbf{c})$.

For a linear map, the condition is global: if $A$ is invertible, then $T$ is a bijection of the whole space $\mathbb{R}^n$ onto itself. A map that is only differentiable is close to a linear map near one point, and we can only expect an inverse near that point. This section gives a name to such a local inverse and finds a condition that it needs.

## Diffeomorphisms

An inverse of a differentiable map need not be differentiable. The function $x \mapsto x^3$ is a bijection of $\mathbb{R}$ onto $\mathbb{R}$, and its inverse $y \mapsto y^{1/3}$ has no derivative at $0$. We want inverses that are as good as the map itself.

::: definition def:local-diffeomorphism (Local diffeomorphism)
Let $V$ and $W$ be open sets of $\mathbb{R}^n$. A map $\mathbf{f} \colon V \to W$ is a diffeomorphism of $V$ onto $W$ when $\mathbf{f}$ is a bijection, $\mathbf{f}$ is of class $C^1$, and the inverse map $\mathbf{f}^{-1} \colon W \to V$ is of class $C^1$.

Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{f} \colon U \to \mathbb{R}^n$ be of class $C^1$, and let $\mathbf{a} \in U$. The map $\mathbf{f}$ is a **local diffeomorphism** at $\mathbf{a}$ when there are open sets $V \subseteq U$ and $W$ with $\mathbf{a} \in V$ and $\mathbf{f}(\mathbf{a}) \in W$, such that $\mathbf{f}$ restricted to $V$ is a diffeomorphism of $V$ onto $W$.
:::

::: lean def:local-diffeomorphism
:::

The inverse of $\mathbf{f}$ restricted to $V$ is a local inverse of $\mathbf{f}$ near $\mathbf{a}$. An invertible affine map of $\mathbb{R}^n$ is a diffeomorphism of $\mathbb{R}^n$ onto itself, since both the map and its inverse have constant Jacobian matrices. The function $x^3$ is a bijection of class $C^1$, but it is not a diffeomorphism of $\mathbb{R}$ onto $\mathbb{R}$, and it is not a local diffeomorphism at $0$.

## A condition from the chain rule

If $\mathbf{f}$ has a differentiable inverse $\mathbf{g}$, then $\mathbf{g} \circ \mathbf{f}$ is the identity, and the chain rule turns this into an equation for the Jacobian matrices. This is the rule $(f^{-1})'(f(a)) = 1/f'(a)$ of N1 (@thm:inverse-derivative), now with matrices.

::: proposition prop:inverse-derivative-rn (The derivative of an inverse)
Let $V$ and $W$ be open sets of $\mathbb{R}^n$, and let $\mathbf{f} \colon V \to W$ be a bijection with the inverse $\mathbf{g} \colon W \to V$. Let $\mathbf{a} \in V$ and $\mathbf{b} = \mathbf{f}(\mathbf{a})$. If $\mathbf{f}$ is differentiable at $\mathbf{a}$ and $\mathbf{g}$ is differentiable at $\mathbf{b}$, then the matrix $D\mathbf{f}(\mathbf{a})$ is invertible, and
$$ D\mathbf{g}(\mathbf{b}) = D\mathbf{f}(\mathbf{a})^{-1} . $$ {#eq:inv-inverse-derivative}
:::

::: proof
For all $\mathbf{x}$ in $V$ we have $\mathbf{g}(\mathbf{f}(\mathbf{x})) = \mathbf{x}$. The map $\mathbf{f}$ is differentiable at $\mathbf{a}$, and $\mathbf{g}$ is differentiable at $\mathbf{f}(\mathbf{a})$, so the chain rule (@thm:chain-rule-rn) gives $D\mathbf{g}(\mathbf{b}) \, D\mathbf{f}(\mathbf{a}) = I$, the Jacobian matrix of the identity. In the same way $\mathbf{f}(\mathbf{g}(\mathbf{y})) = \mathbf{y}$ on $W$ gives $D\mathbf{f}(\mathbf{a}) \, D\mathbf{g}(\mathbf{b}) = I$. So the two square matrices are inverses of each other.
:::

::: lean prop:inverse-derivative-rn
:::

So a map can have a differentiable local inverse near $\mathbf{a}$ only when $\det D\mathbf{f}(\mathbf{a}) \ne 0$. This determinant is the Jacobian determinant of Chapter 5. For $x^3$ at $0$ the derivative is $0$, and the inverse cannot be differentiable at $0$. The proposition does not say that the condition is enough. The inverse function theorem of @sec:inv-inverse says that it is enough for maps of class $C^1$.

## Examples in the plane

The next examples show what the determinant tells, and what it does not.

::: example ex:inv-square-map (The square map)
Let $\mathbf{f}(x, y) = (x^2 - y^2, \ 2xy)$. With $z = x + iy$ this is the map $z \mapsto z^2$, since $(x + iy)^2 = x^2 - y^2 + 2ixy$. Its Jacobian matrix and determinant are
$$ D\mathbf{f}(x, y) = \begin{bmatrix} 2x & -2y \\ 2y & 2x \end{bmatrix}, \qquad \det D\mathbf{f}(x, y) = 4(x^2 + y^2) . $$
The determinant is zero only at the origin. Near each other point, @fig:inv-local-inverse shows a local inverse. A small square $V$ around $\mathbf{a} = (1, 0.5)$ goes one to one onto a curved region $W$ around $\mathbf{f}(\mathbf{a}) = (0.75, 1)$. But $\mathbf{f}(-x, -y) = \mathbf{f}(x, y)$, so the square $-V$ goes onto the same region $W$. The map $\mathbf{f}$ is not one to one on the plane, and it has no global inverse. It has two local inverses near $(0.75, 1)$: the two square roots of a complex number.
:::

::: figure fig:inv-local-inverse {fig=n2-local-inverse width=0.95}
The square map $\mathbf{f}(x, y) = (x^2 - y^2, 2xy)$. (a) A small square $V$ around $\mathbf{a} = (1, 0.5)$ and the opposite square $-V$. (b) The map sends each of them one to one onto the same curved region $W$ around $\mathbf{f}(\mathbf{a}) = (0.75, 1)$. So $\mathbf{f}$ has a local inverse near $\mathbf{a}$, but no inverse on the plane.
:::

The polar map $\mathbf{P}(r, \theta) = (r\cos\theta, r\sin\theta)$ of Chapter 5 (@def:polar-map) behaves in the same way. Its Jacobian determinant is $r > 0$, but $\mathbf{P}(r, \theta + 2\pi) = \mathbf{P}(r, \theta)$, so it is not one to one.

::: example ex:inv-fold (The fold)
Let $\mathbf{f}(x, y) = (x^2, y)$. Its Jacobian determinant is $2x$, which is zero on the line $x = 0$. Near a point with $x > 0$, the map has the local inverse $(u, v) \mapsto (\sqrt{u}, v)$, and near a point with $x < 0$ it has the local inverse $(u, v) \mapsto (-\sqrt{u}, v)$. Near a point $(0, b)$ of the line, there is no local inverse: each disc around $(0, b)$ contains the two points $(\pm t, b)$ for small $t > 0$, and $\mathbf{f}$ sends both of them to $(t^2, b)$. @fig:inv-fold-map shows how $\mathbf{f}$ folds the plane along the line $x = 0$ onto the half-plane $u \ge 0$.
:::

::: figure fig:inv-fold-map {fig=n2-fold-map width=0.9}
The fold $\mathbf{f}(x, y) = (x^2, y)$. (a) The plane, with the line $x = 0$ (dashed) where $\det D\mathbf{f} = 2x$ is zero. (b) The image is the half-plane $u \ge 0$. The lines $x = \pm\tfrac12$ both go to the line $u = \tfrac14$, the lines $x = \pm 1$ both go to $u = 1$, and the line $x = 0$ goes to the edge $u = 0$.
:::

A zero determinant does not always mean that there is no local inverse. The map $(x, y) \mapsto (x^3, y)$ is a bijection of the plane, with the continuous inverse $(u, v) \mapsto (u^{1/3}, v)$, but its Jacobian determinant $3x^2$ is zero on the line $x = 0$. By @prop:inverse-derivative-rn, the inverse is not differentiable at the points of this line.

::: pitfall pit:inv-local-global
A nonzero Jacobian determinant at every point does not make a map one to one. The square map without the origin, the polar map and the map $(x, y) \mapsto (e^x \cos y, e^x \sin y)$ of @exr:inv-exp-map are local diffeomorphisms at each point of their domains, and none of them is one to one. The determinant gives local information. To prove that a map is one to one on a large set, you need another argument, for example a computation of the inverse, or the convexity argument of @exr:inv-global-lipschitz. In one variable the situation is different, as @exr:inv-one-variable shows.
:::

::: check chk:inv-local
1. Find the points where the map $\mathbf{f}(x, y) = (x + y, \ xy)$ has a Jacobian determinant zero. Show that $\mathbf{f}(x, y) = \mathbf{f}(y, x)$, and explain why $\mathbf{f}$ has no local inverse near a point of the line $y = x$.
2. The map $\mathbf{f}$ is a bijection of $V$ onto $W$, it is differentiable at $\mathbf{a}$ with $D\mathbf{f}(\mathbf{a}) = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, and its inverse $\mathbf{g}$ is differentiable at $\mathbf{f}(\mathbf{a})$. Find $D\mathbf{g}(\mathbf{f}(\mathbf{a}))$.
:::
