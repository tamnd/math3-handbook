---
title: The theorem of Levi-Civita
---

On the tangent bundle there is one more condition. A tangent bundle knows the brackets of its sections, and a connection can respect them.

## Torsion

::: definition def:lcc-torsion (Torsion)
The **torsion of a connection** $\nabla$ on $TM$ is
$$ T(X, Y) = \nabla_X Y - \nabla_Y X - [X, Y] . $$ {#eq:lcc-torsion}
The connection has no torsion if $T = 0$.
:::

It is linear over functions. In $T(fX, Y)$ the term $-(Yf) X$ from $\nabla_Y(fX)$ cancels the term $+(Yf) X$ from $-[fX, Y]$, and $T$ is skew. So $T$ is a tensor. In a chart $[\partial_i, \partial_j] = 0$ and
$$ T(\partial_i, \partial_j) = (\Gamma^k_{ij} - \Gamma^k_{ji}) \partial_k . $$
A connection has no torsion exactly if $\Gamma^k_{ij} = \Gamma^k_{ji}$ in each chart. For a map $f(s, t)$ into $M$ this symmetry gives
$$ D_s \, \partial_t f = D_t \, \partial_s f , $$ {#eq:lcc-symmetry}
because in @eq:lcc-along-chart both sides are $(\partial_s \partial_t f^k + \Gamma^k_{ij} \, \partial_s f^i \, \partial_t f^j) \partial_k$. The next chapter uses this line for families of curves.

## One connection for each metric

::: theorem thm:lcc-levi-civita (Levi-Civita)
Let $M$ be a Riemannian manifold. There is exactly one connection on $TM$ that is metric and has no torsion.
:::

It is the **Levi-Civita connection** of $M$. The plan of the proof is to compute $\langle \nabla_X Y, Z \rangle$ from the two conditions, and then to use the result as the definition.

::: proof
Uniqueness. Let $\nabla$ satisfy both conditions. Write the metric condition three times:
$$ \begin{aligned} X \langle Y, Z \rangle &= \langle \nabla_X Y, Z \rangle + \langle Y, \nabla_X Z \rangle , \\ Y \langle Z, X \rangle &= \langle \nabla_Y Z, X \rangle + \langle Z, \nabla_Y X \rangle , \\ Z \langle X, Y \rangle &= \langle \nabla_Z X, Y \rangle + \langle X, \nabla_Z Y \rangle . \end{aligned} $$
Add the first two lines and subtract the third. Replace $\nabla_Y X$ by $\nabla_X Y - [X, Y]$, and use $\nabla_Y Z - \nabla_Z Y = [Y, Z]$ and $\nabla_X Z - \nabla_Z X = -[Z, X]$. The result is
$$ \begin{aligned} 2 \langle \nabla_X Y, Z \rangle = {} & X \langle Y, Z \rangle + Y \langle Z, X \rangle - Z \langle X, Y \rangle \\ & + \langle [X, Y], Z \rangle - \langle [Y, Z], X \rangle + \langle [Z, X], Y \rangle . \end{aligned} $$ {#eq:lcc-koszul}
The right side does not contain $\nabla$, and $\langle \cdot, \cdot \rangle$ is not degenerate. So $\nabla_X Y$ is determined.

Existence. Let $C(X, Y, Z)$ be the right side of @eq:lcc-koszul. It is additive in each argument. Replace $Z$ by $fZ$. The extra terms are
$$ (Xf) \langle Y, Z \rangle + (Yf) \langle Z, X \rangle - (Yf) \langle Z, X \rangle - (Xf) \langle Z, Y \rangle = 0 . $$
So $C(X, Y, \cdot)$ is linear over functions. It is a $1$-form, and there is exactly one vector field $\nabla_X Y$ with $2 \langle \nabla_X Y, Z \rangle = C(X, Y, Z)$ for all $Z$. We check the rules.

- *Linear in $X$.* For $fX$ the extra terms are $(Yf) \langle Z, X \rangle - (Zf) \langle X, Y \rangle - (Yf) \langle X, Z \rangle + (Zf) \langle X, Y \rangle = 0$.
- *Product rule.* For $fY$ they are $(Xf) \langle Y, Z \rangle - (Zf) \langle X, Y \rangle + (Xf) \langle Y, Z \rangle + (Zf) \langle Y, X \rangle = 2 (Xf) \langle Y, Z \rangle$.
- *No torsion.* When $X$ and $Y$ are exchanged, only the term $\langle [X, Y], Z \rangle$ changes in the sum. So $C(X, Y, Z) - C(Y, X, Z) = 2 \langle [X, Y], Z \rangle$.
- *Metric.* In $C(X, Y, Z) + C(X, Z, Y)$ all terms cancel except $2 X \langle Y, Z \rangle$.
:::

The equation @eq:lcc-koszul is the **Koszul formula**.

::: remark rem:lcc-nondegenerate (What the proof used)
The proof used that $\langle \cdot, \cdot \rangle$ is symmetric, smooth and not degenerate. It did not use that $\langle v, v \rangle$ is positive. So the theorem holds for a metric with the signature $(n - 1, 1)$, as in the theory of relativity, which C15 treats.
:::

## The Christoffel symbols

Put $X = \partial_i$, $Y = \partial_j$ and $Z = \partial_l$ in @eq:lcc-koszul. The brackets vanish, and with the inverse matrix $(g^{kl})$ of $(g_{kl})$
$$ \Gamma^k_{ij} = \tfrac{1}{2} \, g^{kl} \big( \partial_i g_{jl} + \partial_j g_{il} - \partial_l g_{ij} \big) . $$ {#eq:lcc-christoffel}

::: example ex:lcc-warped (Rotational metrics)
Let $g = dr^2 + f(r)^2 d\theta^2$. The only derivative of a coefficient that is not $0$ is $\partial_r g_{\theta\theta} = 2ff'$. So
$$ \Gamma^r_{\theta\theta} = -f f' , \qquad \Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = \frac{f'}{f} , $$ {#eq:lcc-warped-gamma}
and the other symbols are $0$. For $f = \sin r$ this is the sphere: $\nabla_{\partial_\theta} \partial_\theta = -\sin r \cos r \, \partial_r$ points north above the equator, in agreement with @eq:lcc-opening.
:::

::: example ex:lcc-half-plane (The half-plane)
Let $g = (dx^2 + dy^2)/y^2$ on $y > 0$. Then $\partial_y g_{xx} = \partial_y g_{yy} = -2/y^3$, and @eq:lcc-christoffel gives
$$ \Gamma^x_{xy} = \Gamma^x_{yx} = -\frac{1}{y} , \qquad \Gamma^y_{xx} = \frac{1}{y} , \qquad \Gamma^y_{yy} = -\frac{1}{y} . $$ {#eq:lcc-half-plane-gamma}
Carry the vector $V = \partial_y$ from $(0, b)$ along the horizontal line $c(t) = (t, b)$. The equations are $\dot{V}^x = V^y/b$ and $\dot{V}^y = -V^x/b$. So
$$ V(t) = \sin(t/b) \, \partial_x + \cos(t/b) \, \partial_y . $$
The vector turns clockwise, and the angle is the hyperbolic length $t/b$ of the path. To the eye the line is straight, but the transport shows that it is curved.
:::

## Isometries and submanifolds

The construction uses only the metric. So an isometry $\varphi \colon M \to N$ takes the connection of $M$ to that of $N$: the connection $d\varphi(\nabla_{d\varphi^{-1} X} \, d\varphi^{-1} Y)$ on $TN$ is metric and has no torsion. The same holds for local isometries, since connections are local. So local isometries commute with parallel transport.

::: proposition prop:lcc-submanifold (Submanifolds)
Let $N$ be a Riemannian manifold with the connection $\bar{\nabla}$, and let $M \subseteq N$ be a submanifold with the induced metric. Then the Levi-Civita connection of $M$ is the tangential part
$$ \nabla_X Y = (\bar{\nabla}_X Y)^\top . $$ {#eq:lcc-tangential}
:::

::: proof
The field $Y$ is a section of $TN|_M$, the pullback of $TN$ by the inclusion. By @prop:lcc-induced this bundle has a connection $\bar{\nabla}$. So the right side makes sense, and it is a connection on $TM$ as in @ex:lcc-projection. It is metric as in @ex:lcc-subbundle: only the tangential part of $\bar{\nabla}_X Y$ counts in the inner product with a tangent field. For the torsion, extend $X$ and $Y$ to fields $\bar{X}$ and $\bar{Y}$ on an open set of $N$. Then $\bar{\nabla}_{\bar{X}} \bar{Y} - \bar{\nabla}_{\bar{Y}} \bar{X} = [\bar{X}, \bar{Y}]$. At points of $M$ this bracket is $[X, Y]$, which is tangent to $M$. So the tangential parts give $T = 0$. By @thm:lcc-levi-civita this is the Levi-Civita connection.
:::

For $N = \mathbb{R}^m$ the connection $\bar{\nabla}$ is the ordinary derivative. So the connection by projection is the Levi-Civita connection. For a surface in $\mathbb{R}^3$ the symbols @eq:lcc-christoffel are those of @def:egr-christoffel.

## A conformal change of the metric

Let $g' = e^{2u} g$. Put $g'$ in @eq:lcc-koszul. The derivatives of the factor $e^{2u}$ give three extra terms, and
$$ \nabla'_X Y = \nabla_X Y + (Xu) Y + (Yu) X - \langle X, Y \rangle \operatorname{grad} u . $$ {#eq:lcc-conformal}
Here the inner product and the gradient belong to $g$. @exr:lcc-conformal asks for the details. The half-plane is a test, with $u = -\log y$ and $\operatorname{grad} u = -\frac{1}{y} \partial_y$. For $X = Y = \partial_x$ the formula gives $\frac{1}{y} \partial_y$, as in @eq:lcc-half-plane-gamma.

::: pitfall pit:lcc-torsion-frame
In a frame that does not come from a chart, no torsion does not mean symmetric symbols. For an orthonormal frame $\nabla_{e_i} e_j - \nabla_{e_j} e_i = [e_i, e_j]$, and the bracket need not vanish. Use @eq:lcc-christoffel only for coordinate fields.
:::

::: check chk:lcc-levi-civita
1. Let $\nabla$ be the trivial connection of $\mathbb{R}^3$, and put $\nabla'_X Y = \nabla_X Y + X \times Y$ with the cross product. Is it metric? What is its torsion?
2. Which connection belongs to the metric $c^2 g$, with a constant $c > 0$?
3. Compute the Christoffel symbols of $dr^2 + r^2 d\theta^2$ from @eq:lcc-warped-gamma, and compare with the third question of Section 2.2.
:::
