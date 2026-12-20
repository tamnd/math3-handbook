---
title: Circulation and flux
---

Think of a vector field $\mathbf{F}$ in the plane as the velocity of a thin layer of fluid. A closed curve in the fluid gives two numbers. The first measures how much the fluid flows along the curve, and the second measures how much fluid crosses the curve. Green's theorem gives a double integral for each of them.

## Circulation

Let $\boldsymbol{\gamma}$ be a regular closed curve with the unit tangent vector $\mathbf{T}$, and let $ds$ be the element of arc length. Then $d\mathbf{r} = \mathbf{T} \, ds$, so
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot \mathbf{T} \, ds . $$
The integrand is the component of the field along the curve. The integral is the [circulation]{.idx} of $\mathbf{F}$ around $\boldsymbol{\gamma}$. In this language Green's theorem says that the circulation around $\partial D$ is the integral of the scalar curl over $D$:
$$ \int_{\partial D} \mathbf{F} \cdot \mathbf{T} \, ds = \iint_D \operatorname{curl} \mathbf{F} \, dA . $$ {#eq:green-circulation}

Apply this to a small square $R_h$ of side $h$ with the centre $\mathbf{p}$. The scalar curl is continuous, so on $R_h$ it differs from $\operatorname{curl} \mathbf{F}(\mathbf{p})$ by a small amount when $h$ is small. Thus
$$ \operatorname{curl} \mathbf{F}(\mathbf{p}) = \lim_{h \to 0} \frac{1}{h^2} \int_{\partial R_h} \mathbf{F} \cdot \mathbf{T} \, ds . $$ {#eq:green-curl-limit}
The scalar curl at a point is the circulation per unit area around the point. A small paddle wheel put into the fluid at $\mathbf{p}$ turns counterclockwise when $\operatorname{curl} \mathbf{F}(\mathbf{p}) > 0$ and clockwise when it is negative. @fig:green-circulation-cells shows how the circulations of the small squares add up to the circulation around the boundary.

A field can turn the paddle wheel without flowing in circles. The shear flow $\mathbf{F} = (y, 0)$ moves the fluid to the right above the $x$-axis and to the left below it. Its flow lines are straight, but $\operatorname{curl} \mathbf{F} = 0 - 1 = -1$. A paddle wheel feels a faster flow on its upper side than on its lower side, so it turns clockwise. Conversely, the angle field of @eq:green-angle-field flows in circles, but its scalar curl is 0 away from the origin.

## Flux

To measure the fluid that crosses a curve, we need the normal vector of the curve. For a curve that runs counterclockwise around a region, the unit normal that points out of the region is $\mathbf{T}$ turned by a quarter turn clockwise:
$$ \mathbf{n} = (T_2, -T_1) . $$
Indeed, $\mathbf{T}$ turned counterclockwise points into the region by @def:positively-oriented-boundary, so $\mathbf{n}$ is the opposite of that vector.

::: definition def:flux-plane (Flux across a curve)
Let $\boldsymbol{\gamma}$ be a regular closed curve with the unit tangent vector $\mathbf{T}$ and the normal $\mathbf{n} = (T_2, -T_1)$, and let $\mathbf{F} = (P, Q)$ be continuous on its trace. The **flux** of $\mathbf{F}$ across $\boldsymbol{\gamma}$ is
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot \mathbf{n} \, ds = \int_{\boldsymbol{\gamma}} P \, dy - Q \, dx . $$
:::

The two forms agree: $\mathbf{T} \, ds = (dx, dy)$, so $\mathbf{n} \, ds = (dy, -dx)$, and $\mathbf{F} \cdot \mathbf{n} \, ds = P \, dy - Q \, dx$. If $\mathbf{F}$ is the velocity of the fluid, $\mathbf{F} \cdot \mathbf{n} \, ds$ is the area of fluid that crosses an element of length $ds$ of the curve per unit of time, counted positive when it flows out.

::: definition def:divergence-plane (Divergence in the plane)
Let $\mathbf{F} = (P, Q)$ be a vector field of class $C^1$ on an open set $U \subseteq \mathbb{R}^2$. The **divergence** of $\mathbf{F}$ is the function
$$ \operatorname{div} \mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} \quad \text{on } U . $$
:::

::: proposition prop:green-flux-form (Green's theorem in flux form)
Let $D$ and $\mathbf{F} = (P, Q)$ be as in @thm:green-general, and let $\mathbf{n}$ be the unit normal of $\partial D$ that points out of $D$. Then
$$ \int_{\partial D} \mathbf{F} \cdot \mathbf{n} \, ds = \iint_D \operatorname{div} \mathbf{F} \, dA . $$ {#eq:green-flux}
:::

::: proof
Apply Green's theorem to the field $\mathbf{G} = (-Q, P)$, which is $\mathbf{F}$ turned by a quarter turn counterclockwise. Its scalar curl is $\partial P / \partial x - \partial (-Q) / \partial y = \operatorname{div} \mathbf{F}$, and its line integral is $\int_{\partial D} -Q \, dx + P \, dy$, the flux of $\mathbf{F}$ across $\partial D$.
:::

::: lean prop:green-flux-form
:::

In @fig:green-flux-boundary the field $\mathbf{F}(x, y) = (x, y)/2$ crosses the boundary of a disc. Its divergence is $1/2 + 1/2 = 1$, so the flux is the area of the disc.

::: figure fig:green-flux-boundary {fig=n2-flux-boundary width=0.7}
The field $\mathbf{F}(x, y) = (x, y)/2$ and the disc of radius 1.5. At eight points of the boundary circle the field is drawn in colour. There it equals $0.75 \, \mathbf{n}$, where $\mathbf{n}$ is the outward unit normal. The field flows out of the disc everywhere, and its divergence is 1 at each point, so the flux is the area $2.25\pi$ of the disc.
:::

The same argument as for the curl gives the meaning of the divergence. It is the flux out of a small square per unit area:
$$ \operatorname{div} \mathbf{F}(\mathbf{p}) = \lim_{h \to 0} \frac{1}{h^2} \int_{\partial R_h} \mathbf{F} \cdot \mathbf{n} \, ds . $$
Where $\operatorname{div} \mathbf{F} > 0$ the fluid spreads out from a source, and where $\operatorname{div} \mathbf{F} < 0$ it collects into a sink. A fluid that is not compressed and has no sources has $\operatorname{div} \mathbf{F} = 0$, and then the flux across each closed curve that bounds a region in $U$ is 0.

::: example ex:green-radial-rotation (A radial field and a rotation field)
For the radial field $\mathbf{F} = (x, y)$ we get $\operatorname{div} \mathbf{F} = 2$ and $\operatorname{curl} \mathbf{F} = 0$. On the circle of radius $r$ the field is $r\mathbf{n}$, so the flux is $r \cdot 2\pi r = 2\pi r^2$, which is twice the area. The circulation is 0, since $\mathbf{F} \cdot \mathbf{T} = 0$.

For the rotation field $\mathbf{G} = (-y, x)$ the roles change: $\operatorname{div} \mathbf{G} = 0$ and $\operatorname{curl} \mathbf{G} = 2$. On the circle the field is $r\mathbf{T}$, so the flux is 0 and the circulation is $2\pi r^2$.
:::

In Chapter 15 both forms of Green's theorem become theorems in space. The circulation form becomes the theorem of Stokes, for a surface and its boundary curve, and the flux form becomes the theorem of Gauss, for a solid and its boundary surface.

::: check chk:green-flux
1. Compute $\operatorname{div} \mathbf{F}$ and $\operatorname{curl} \mathbf{F}$ for $\mathbf{F} = (x^2 - y, \ xy)$.
2. Compute the flux of $\mathbf{F} = (x^3, y^3)$ across the boundary of the square $[0, 1]^2$ by @prop:green-flux-form.
:::
