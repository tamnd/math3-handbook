---
title: The index of an equilibrium
---

A small circle around an isolated equilibrium has an index that does not depend on the radius. This number belongs to the equilibrium. For the equilibria of the linear types it is $+1$ or $-1$, and the index of a large curve is the sum of the indices of the equilibria inside. Together with the fact that a closed orbit has the index $1$, this gives a test that excludes closed orbits.

::: definition def:phpl-index-equilibrium (Index of an equilibrium)
Let $\mathbf{p}$ be an equilibrium of $\mathbf{f}$, and let $r_0 > 0$ be such that the closed disc of radius $r_0$ about $\mathbf{p}$ lies in $W$ and contains no other equilibrium. The **index of an equilibrium** $\mathbf{p}$ is $I_{\mathbf{f}}(\mathbf{p}) = I_{\mathbf{f}}(\gamma_r)$, where $\gamma_r(s) = \mathbf{p} + r(\cos 2\pi s, \sin 2\pi s)$ and $0 < r \le r_0$.
:::

::: lean def:phpl-index-equilibrium
:::

By part 1 of @thm:phpl-index-homotopy, with $H(s, \lambda) = \gamma_{r + \lambda(r' - r)}(s)$, the index does not depend on $r$. The same definition at a point $\mathbf{p}$ with $\mathbf{f}(\mathbf{p}) \ne \mathbf{0}$ gives $0$, by @cor:phpl-index-disc.

::: proposition prop:phpl-index-types (The index of a simple equilibrium)
Let $\mathbf{p}$ be an equilibrium such that $A = D\mathbf{f}(\mathbf{p})$ has $\det A \ne 0$. Then $\mathbf{p}$ is isolated and $I_{\mathbf{f}}(\mathbf{p}) = \operatorname{sign} \det A$. So a saddle has the index $-1$, and a node, a focus or a center of the linear system has the index $+1$.
:::

::: proof
Let $m = \min \{ \lVert A\mathbf{u} \rVert : \lVert \mathbf{u} \rVert = 1 \}$, which is positive. Since $\mathbf{f}(\mathbf{p} + \mathbf{u}) = A\mathbf{u} + o(\lVert \mathbf{u} \rVert)$, there is an $r > 0$ with $\lVert \mathbf{f}(\mathbf{p} + \mathbf{u}) - A\mathbf{u} \rVert < m \lVert \mathbf{u} \rVert \le \lVert A\mathbf{u} \rVert$ for $0 < \lVert \mathbf{u} \rVert \le r$. Then $\mathbf{f}(\mathbf{p} + \mathbf{u}) \ne \mathbf{0}$ there, so $\mathbf{p}$ is isolated. By @lem:phpl-dog, applied to the curves $\mathbf{f}(\gamma_r(s))$ and $A(\gamma_r(s) - \mathbf{p})$, the index of $\mathbf{p}$ is the index of the unit circle $\mathbf{u}(\varphi) = (\cos\varphi, \sin\varphi)$ for the linear field $A\mathbf{u}$.

For this field @eq:phpl-index-integral applies. With $F + iG = A\mathbf{u}$ we have $F G' - G F' = \det(A\mathbf{u}, A\mathbf{u}') = \det A \cdot \det(\mathbf{u}, \mathbf{u}') = \det A$, since $\mathbf{u}' = (-\sin\varphi, \cos\varphi)$. So
$$ I = \frac{\det A}{2\pi} \int_0^{2\pi} \frac{d\varphi}{\lVert A\mathbf{u}(\varphi) \rVert^2} . $$
Here $\lVert A\mathbf{u} \rVert^2 = \mathbf{u}^T M \mathbf{u}$ with $M = A^T A$, a positive definite matrix with $\det M = (\det A)^2$. By the spectral theorem $M = R \operatorname{diag}(\mu_1, \mu_2) R^T$ with a rotation $R$, and a rotation shifts $\varphi$ by a constant, which does not change the integral over a period. So the integral is
$$ \int_0^{2\pi} \frac{d\varphi}{\mu_1 \cos^2\varphi + \mu_2 \sin^2\varphi} = 4 \int_0^{\infty} \frac{dt}{\mu_1 + \mu_2 t^2} = \frac{2\pi}{\sqrt{\mu_1 \mu_2}} = \frac{2\pi}{|\det A|} , $$
with $t = \tan\varphi$ on each quarter of the period. Hence $I = \det A / |\det A|$. The determinant is negative for a saddle and positive for the other types of @thm:lsys-classification.
:::

@fig:phpl-index-types shows the four cases. For a saddle the field turns once clockwise while the point goes once counterclockwise around the circle. An equilibrium with $\det A = 0$ can have any index: the field $z^n$ has the index $n$ at $0$ and $\bar z^n$ has the index $-n$, by the computation of @fig:phpl-index-curve.

::: figure fig:phpl-index-types {fig=n4-phpl-index-types panels=4 cols=4 width=1.0}
The field on a circle around four linear equilibria, with a few orbits in grey. (a) The saddle $(x, -y)$ has the index $-1$. (b) The node $(-x, -2y)$, (c) the focus $(-x/4 - y, \, x - y/4)$ and (d) the center $(-y, x)$ have the index $+1$.
:::

## The sum of the indices

::: theorem thm:phpl-index-sum (The index of a curve is the sum of the indices inside)
Let $\mathbf{f}$ be of class $C^2$, and let $\gamma$ be a piecewise $C^1$ simple closed curve, run counterclockwise, such that $\gamma$ and its inside lie in $W$. Let $\mathbf{f}$ have no zero on $\gamma$ and the zeros $\mathbf{p}_1, \dots, \mathbf{p}_k$ inside $\gamma$. Then
$$ I_{\mathbf{f}}(\gamma) = \sum_{j=1}^k I_{\mathbf{f}}(\mathbf{p}_j) . $$
:::

::: proof
On the set $W_0$ where $\mathbf{f} \ne \mathbf{0}$ let $\omega = (f \, dg - g \, df)/(f^2 + g^2)$, the form of @eq:phpl-index-integral. It is the field $\mathbf{A}(\mathbf{f})$ of @eq:green-angle-field composed with $\mathbf{f}$ and paired with $d\mathbf{f}$. Near each point of $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, the angle field is the gradient of an angle function $\Theta$ of class $C^\infty$. So near each point of $W_0$ the form $\omega$ is the differential of $\Theta \circ \mathbf{f}$, a function of class $C^2$, and by the symmetry of the second derivatives its scalar curl is $0$.

Choose radii $r_j$ so small that the closed discs $D_j$ of radius $r_j$ about $\mathbf{p}_j$ lie inside $\gamma$ and are disjoint. The region $D$ between $\gamma$ and the circles $\partial D_j$ lies in $W_0$, and so does an open set that contains it, since the zeros of $\mathbf{f}$ form a closed set. By @thm:green-general,
$$ \oint_\gamma \omega - \sum_{j=1}^k \oint_{\partial D_j} \omega = \iint_D 0 \, dA = 0 , $$
with all curves run counterclockwise. Divide by $2\pi$ and use @eq:phpl-index-integral.
:::

The result needs $\mathbf{f}$ of class $C^2$ only because of Green's theorem. It holds for continuous fields with isolated zeros, with a proof that uses only @thm:phpl-index-homotopy, but that proof needs more topology of the plane than we have.

::: example ex:phpl-index-sum (Three equilibria inside a circle)
The damped Duffing system @eq:phpl-duffing has the saddle $(0, 0)$ with the index $-1$ and the foci $(\pm 1, 0)$ with the index $+1$. By @thm:phpl-index-sum the circle of radius $2$ about the origin has the index $1 + 1 - 1 = 1$, and the function `Index` returns $1$ for it with $256$ points. On the other hand $\mathbf{f}$ behaves like $(y, -x^3)$ for large $(x, y)$, and on a large circle this field turns once, in agreement. @fig:phpl-index-sum shows the field on the circle and on three small circles.
:::

::: figure fig:phpl-index-sum {fig=n4-phpl-index-sum width=0.9}
The field of the damped Duffing system @eq:phpl-duffing on the circle of radius $2$ (accent arrows) and on circles of radius $0.3$ about the equilibria (dark arrows). The indices are $+1$, $-1$ and $+1$ for the small circles from left to right, and their sum $1$ is the index of the large circle.
:::

## Closed orbits

The field along a closed orbit is the velocity of a solution, so it is tangent to the orbit. Its index is the number of turns of the tangent of a simple closed curve. Hopf proved in 1935 that this number is always $\pm 1$.

::: lemma lem:phpl-hopf (The turning tangent)
Let $\gamma \colon [0, 1] \to \mathbb{R}^2$ be a simple closed curve of class $C^1$ with $\gamma'(s) \ne \mathbf{0}$ and $\gamma'(0) = \gamma'(1)$. Then the winding number of $\gamma'$ about $\mathbf{0}$ is $+1$ if $\gamma$ runs counterclockwise and $-1$ if it runs clockwise.
:::

We do not prove the lemma here. Its proof, by Hopf's secant map, is @exr:phpl-hopf, and the volume G3 on curves and surfaces proves it in its second chapter as the theorem of turning tangents.

::: theorem thm:phpl-orbit-encloses (A closed orbit surrounds equilibria)
Let $\Gamma$ be a closed orbit of @eq:phpl-system, run counterclockwise, whose inside lies in $W$. Then $I_{\mathbf{f}}(\Gamma) = 1$. If $\mathbf{f}$ is of class $C^2$, then the inside of $\Gamma$ contains an equilibrium, and if it contains finitely many, the sum of their indices is $1$.
:::

::: proof
Let $\mathbf{x}$ be a solution on $\Gamma$ with the smallest period $T$, and let $\gamma(s) = \mathbf{x}(Ts)$. Then $\gamma$ is a simple closed curve of class $C^1$, and $\gamma' = T \mathbf{f}(\gamma) \ne \mathbf{0}$, with $\gamma'(0) = \gamma'(1)$. So $\mathbf{f} \circ \gamma$ is a positive multiple of $\gamma'$, and by @lem:phpl-hopf its winding number is $\pm 1$, with the sign of the direction of $\gamma$. If $\mathbf{x}$ runs counterclockwise, this is $I_{\mathbf{f}}(\Gamma) = 1$. If it runs clockwise, the winding number is $-1$, and running $\Gamma$ counterclockwise reverses the sign, so again $I_{\mathbf{f}}(\Gamma) = 1$.

Let $\mathbf{f}$ be of class $C^2$. If there were no equilibrium inside $\Gamma$, then @thm:phpl-index-sum with $k = 0$ would give $I_{\mathbf{f}}(\Gamma) = 0$. The last claim is @thm:phpl-index-sum.
:::

So a closed orbit cannot lie, together with its inside, in a region without equilibria, and it cannot surround one saddle and nothing else. It can still lie in a ring without equilibria, as long as the hole of the ring contains one. Two examples show how this is used.

::: example ex:phpl-lv-index (The cycles surround the coexistence point)
In @thm:phpl-lotka-volterra the cycles surround $\mathbf{p} = (c/d, a/b)$. The Jacobian matrix at $\mathbf{p}$ is $\begin{pmatrix} 0 & -bc/d \\ ad/b & 0 \end{pmatrix}$ with the determinant $ac > 0$, so $I_{\mathbf{f}}(\mathbf{p}) = 1$, in agreement with @thm:phpl-orbit-encloses.
:::

::: example ex:phpl-competition-no-cycle (Competing species do not oscillate)
For the competing species @eq:phpl-competition, a closed orbit cannot meet the axes, since they are invariant and consist of orbits. So it lies in the open quadrant $Q$. The complement of $Q$ is connected, unbounded and disjoint from the orbit, so it lies in the outside, and the inside of the orbit lies in $Q$. The only equilibrium in $Q$ is the saddle $(1, 1)$, with the index $-1$. By @thm:phpl-orbit-encloses there is no closed orbit.
:::

::: check chk:phpl-equilibrium-index
1. What is the index of the equilibrium $(0, 0)$ of $x' = 2x + y$, $y' = x - 3y$?
2. A field of class $C^2$ has exactly two equilibria, both saddles. Can it have a closed orbit?
3. A closed orbit surrounds three equilibria with $\det D\mathbf{f} \ne 0$. How many of them can be saddles?
:::
