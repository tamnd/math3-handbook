---
title: Surfaces made of patches
---

A sphere, a cylinder with its lid, or the surface of a can, cannot be given by one regular patch. We cut such a surface into patches, apply @thm:stokes-patch to each patch, and add. The fluxes add up to the flux through the whole surface. The line integrals add up to the line integral around the edge of the whole surface, because each inner edge is run twice, once in each direction, and the two runs cancel. @fig:sg-stokes-cancellation shows this for a surface cut into four patches.

::: figure fig:sg-stokes-cancellation {fig=n2-stokes-cancellation width=0.75}
A surface cut into four patches, each with its boundary curve, drawn a little inside the patch. All four patches have the upward normal. Along each inner edge the two neighbouring curves run in opposite directions, so their line integrals cancel. What remains is the outer edge of the surface, run counterclockwise when seen from above.
:::

## The orientation of the boundary

For the cancellation, the orientations of the patches must fit together. This needs an oriented surface, and a direction on its edge that fits the orientation.

::: definition def:sg-induced-orientation (Induced orientation of the boundary) {lean="none: the definition uses a vector that points into a curved surface, which this library has not defined yet"}
Let $S$ be a surface with the orientation $\mathbf{n}$, whose edge $\partial S$ is a union of finitely many piecewise $C^1$ closed curves. A direction on these curves is the **induced orientation** if, at each point $\mathbf{p}$ of $\partial S$ where the curve has a velocity $\mathbf{v} \ne \mathbf{0}$, the vector $\mathbf{n}(\mathbf{p}) \times \mathbf{v}$ points into $S$. We write $\partial S$ for the edge with this direction.
:::

For the $xy$-plane with $\mathbf{n} = \mathbf{e}_3$, the vector $\mathbf{e}_3 \times \mathbf{v} = (-v_2, v_1, 0)$ is $\mathbf{v}$ turned by a quarter turn counterclockwise, so the definition is @def:positively-oriented-boundary. For a patch on a rectangle with $\mathbf{n} = \mathbf{N}/\lVert \mathbf{N} \rVert$, the induced orientation is the direction of the boundary curve of @sec:sg-stokes-patch. In words: walk along $\partial S$ with your head in the direction of $\mathbf{n}$, and the surface is on your left. If we change $\mathbf{n}$ to $-\mathbf{n}$, the direction of $\partial S$ changes too, and both sides of Stokes's formula change their sign.

::: theorem thm:stokes-surface (Stokes's theorem) {lean="none: the statement uses surfaces made of several patches and the induced orientation, which this library has not defined yet"}
Let $S$ be a compact oriented surface, made of finitely many regular patches of class $C^2$ that meet only along their edges, with the orientation $\mathbf{n}$. Let its edge $\partial S$ be a union of finitely many piecewise $C^1$ closed curves, with the induced orientation. Let $\mathbf{F}$ be of class $C^1$ on an open set that contains $S$. Then
$$ \oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} . $$ {#eq:sg-stokes}
:::

We do not prove this theorem in this generality. Suppose that the patches are maps on rectangles, as in @thm:stokes-patch. Suppose also that each inner edge is the image of a side of two rectangles, run in opposite directions. Then the proof is the sum of @eq:sg-stokes-patch over the patches. The flux integrals add up by @def:flux-integral, and the line integrals over the inner edges cancel. A full proof must show that each surface of the theorem can be cut this way, and it needs a precise notion of a surface with an edge. These are the tools of the volume G4 Manifolds. For each surface in this chapter we give the cut by hand.

The theorem needs an orientation. The Möbius band of @prop:mobius-not-orientable has no orientation, so the flux of a curl through it has no meaning, and @thm:stokes-surface says nothing about it.

## Consequences

Two surfaces $S_1$ and $S_2$ with the same edge and the same induced direction on it have
$$ \iint_{S_1} \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} = \iint_{S_2} \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} , $$ {#eq:sg-same-boundary}
since both sides equal the same line integral. So we can choose the easier surface, as in @fig:sg-same-boundary.

::: example ex:sg-hemisphere-disc (A hemisphere and a disc)
Let $\mathbf{F} = (y z, \ x z + x, \ x y)$ and let $S$ be the upper half of the unit sphere with the outward normal. The field $(yz, xz, xy)$ is the gradient of $xyz$, so it has the curl $\mathbf{0}$ by @chk:sg-curl-div, and $\operatorname{curl} \mathbf{F} = \operatorname{curl}(0, x, 0) = (0, 0, 1)$. The edge of $S$ is the unit circle, counterclockwise seen from above. The unit disc $D$ in the $xy$-plane with the normal $\mathbf{e}_3$ has the same edge with the same direction. On $D$ the integrand is $\operatorname{curl} \mathbf{F} \cdot \mathbf{e}_3 = 1$, so
$$ \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} = \iint_D 1 \, dA = \pi . $$
The direct computation on the hemisphere needs the normal of @eq:surf-sphere-normal and gives the same number (@exr:sg-hemisphere).
:::

A [closed surface]{.idx}, such as a sphere or a torus, has no edge. Then the left side of @eq:sg-stokes is 0:
$$ \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} = 0 \quad \text{for each closed oriented surface } S . $$ {#eq:sg-closed-curl}
For the sphere we can see this with two patches. The upper and the lower hemisphere with the outward normal have the same edge, the equator, but with opposite directions. Seen from above, the edge of the upper hemisphere runs counterclockwise, and the edge of the lower one clockwise. So the two fluxes cancel.

Stokes's theorem also works in the other direction. It turns a hard line integral into a flux through a surface of our choice.

::: example ex:sg-stokes-ellipse (A line integral by a flux)
Let $C$ be the curve where the plane $z = y$ cuts the cylinder $x^2 + y^2 = 1$, run counterclockwise seen from above, and let $\mathbf{F} = (-y^3, \ x^3, \ -z^3)$. The curve is an ellipse, and a direct parametrization gives an integral of $\sin^4$ and $\cos^4$. Instead, let $S$ be the part of the plane inside the cylinder, the graph of $f(x, y) = y$ over the unit disc, with the upward normal $(0, -1, 1)$. Its edge with the induced orientation is $C$. Here $\operatorname{curl} \mathbf{F} = (0, 0, 3x^2 + 3y^2)$, and by @eq:surf-graph-flux
$$ \oint_C \mathbf{F} \cdot d\mathbf{r} = \iint_{x^2 + y^2 \le 1} 3(x^2 + y^2) \, dA = \int_0^{2\pi} \int_0^1 3 s^3 \, ds \, d\theta = \frac{3\pi}{2} . $$
:::

::: pitfall pit:sg-stokes-orientation (Match the normal and the edge)
The sign in Stokes's theorem depends on the match between $\mathbf{n}$ and the direction of $\partial S$. With the outward normal on the upper hemisphere, the equator must run counterclockwise seen from above, and not clockwise. Before you use the theorem, check the right hand rule at one point of the edge.
:::

::: check chk:sg-stokes-surface
1. Let $S$ be the closed can of @chk:surf-integral, with the outward normal, and let $\mathbf{F} = (x^2 z, \ e^y, \ \sin(xz))$. Explain without computing why $\iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} = 0$.
2. Let $S$ be the side of the cylinder $x^2 + y^2 = 1$, $0 \le z \le 1$, with the outward normal. Its edge has two circles. Find their induced directions.
:::
