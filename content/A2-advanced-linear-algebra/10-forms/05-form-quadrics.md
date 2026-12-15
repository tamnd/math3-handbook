---
title: Quadrics and the second derivative test
---

## Conics and quadric surfaces

A quadric in $\mathbb{R}^n$ is the set of solutions of $x^{\mathsf T}Ax + 2b^{\mathsf T}x + c = 0$, with $A$ symmetric and not zero. If $Ax_0 = -b$ has a solution, the shift $x = x_0 + y$ removes the linear part and leaves $y^{\mathsf T}Ay = k$ with $k = -c - b^{\mathsf T}x_0$. Such a quadric has the center $x_0$. A linear change of $y$ then makes the form $y_1^2 + \dots + y_p^2 - y_{p+1}^2 - \dots - y_{p+q}^2$. So the signature $(p, q)$ and the sign of $k$ decide the shape up to a linear map.

| Signature | $Q = 1$ | $Q = 0$ | $Q = -1$ |
| --- | --- | --- | --- |
| $(2, 0)$ | ellipse | a point | empty |
| $(1, 1)$ | hyperbola | two crossing lines | hyperbola |
| $(1, 0)$ | two parallel lines | one line | empty |
| $(3, 0)$ | ellipsoid | a point | empty |
| $(2, 1)$ | hyperboloid of one sheet | cone | hyperboloid of two sheets |

The signature $(0, 2)$ gives the same shapes as $(2, 0)$ with $k$ replaced by $-k$, and the same holds for $(1, 2)$ and $(2, 1)$. When $Ax_0 = -b$ has no solution, $A$ is singular and the quadric is a parabola or a paraboloid (@exr:form-parabola). @fig:form-quadrics shows the three surfaces of signature $(2, 1)$.

::: figure fig:form-quadrics {fig=a2-form-quadrics width=0.95}
The quadrics $x^2 + y^2 - z^2 = k$ of signature $(2, 1)$. Left: $k = 1$, the hyperboloid of one sheet. Middle: $k = 0$, the cone of the isotropic vectors. Right: $k = -1$, the hyperboloid of two sheets. Each surface is drawn by its horizontal circles (coloured) and by its curves in the plane $y = 0$ (black).
:::

The cone in the middle separates the two other surfaces. Inside it $Q < 0$, and outside it $Q > 0$. In physics, with the form $x^2 + y^2 - t^2$, this is the light cone, and the vectors inside it are the time-like ones.

## The second derivative test

Let $f : \mathbb{R}^n \to \mathbb{R}$ have continuous second partial derivatives, and let $a$ be a critical point, with $\nabla f(a) = 0$. The Hessian $H$ is the symmetric matrix of the partial derivatives $\partial^2f/\partial x_i\partial x_j$ at $a$. Taylor's theorem gives
$$ f(a + h) = f(a) + \tfrac12h^{\mathsf T}Hh + r(h), \qquad r(h)/\lVert h \rVert^2 \to 0 \text{ as } h \to 0 . $$ {#eq:form-taylor}
So near $a$ the function looks like its quadratic form, and the signature of $H$ decides the type of the point.

- If the signature is $(n, 0)$, then $a$ is a strict local minimum.
- If it is $(0, n)$, then $a$ is a strict local maximum.
- If $n_+ > 0$ and $n_- > 0$, then $a$ is a saddle point: $f$ takes values above and below $f(a)$ in every neighborhood of $a$.
- If $H$ is degenerate and the other cases do not apply, the test gives no answer.

For the first case, let $\lambda > 0$ be the least eigenvalue of $H$. Then $h^{\mathsf T}Hh \ge \lambda\lVert h \rVert^2$, and $|r(h)| < \frac{\lambda}{4}\lVert h \rVert^2$ for small $h \neq 0$, so $f(a + h) > f(a)$. For a saddle, take $u$ with $u^{\mathsf T}Hu > 0$ and $w$ with $w^{\mathsf T}Hw < 0$. Along the lines $a + tu$ and $a + tw$ the function rises and falls for small $t \neq 0$. In the last case both $x^4 + y^2$ and $-x^4 + y^2$ have the Hessian $\operatorname{diag}(0, 2)$ at the origin, but the first has a minimum there and the second does not.

::: example ex:form-double-well (A double well)
Let $f(x, y) = x^4 - 2x^2 + y^2$. Then $\nabla f = (4x^3 - 4x, 2y)$, which is zero at $(0, 0)$ and $(\pm1, 0)$, and $H = \operatorname{diag}(12x^2 - 4, 2)$. At $(\pm1, 0)$ the Hessian is $\operatorname{diag}(8, 2)$, with signature $(2, 0)$, so both points are minima with $f = -1$. At the origin it is $\operatorname{diag}(-4, 2)$, with signature $(1, 1)$, a saddle. @fig:form-hessian shows the level curves.
:::

::: figure fig:form-hessian {fig=a2-form-hessian width=0.8}
Level curves of $f(x, y) = x^4 - 2x^2 + y^2$ from @ex:form-double-well. The curves near the two minima (coloured dots) are close to ellipses, the level curves of a positive definite form. Near the saddle (black dot) they are close to the hyperbolas of a form with signature $(1, 1)$, and the level curve $f = 0$ crosses itself there.
:::

In $n$ variables the test needs the signature of an $n \times n$ matrix, and @alg:form-inertia gives it with exact pivots and no eigenvalues. Mixed partial derivatives give entries off the diagonal, and then the signs of the diagonal entries by themselves decide nothing (@exr:form-mixed-hessian).

::: check chk:form-quadrics
Name the conic $3x^2 + 2xy + 3y^2 = 1$ and the quadric surface $x^2 - y^2 - z^2 = 1$.
:::
