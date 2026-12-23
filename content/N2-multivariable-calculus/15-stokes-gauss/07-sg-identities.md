---
title: Grad, curl and div
---

The three operators of vector calculus form a chain. The gradient takes a function to a vector field, the curl takes a vector field to a vector field, and the divergence takes a vector field to a function:
$$ \text{functions} \xrightarrow{\ \nabla \ } \text{vector fields} \xrightarrow{\ \operatorname{curl} \ } \text{vector fields} \xrightarrow{\ \operatorname{div} \ } \text{functions} . $$
Two steps in a row always give 0, as @fig:sg-vector-identities shows.

::: figure fig:sg-vector-identities {fig=n2-vector-identities width=0.95}
The chain of grad, curl and div in $\mathbb{R}^3$. Each arrow is an operator. The two curved arrows below the chain show the compositions $\operatorname{curl} \nabla$ and $\operatorname{div} \operatorname{curl}$, which are 0. Above the chain are the theorems that belong to each step: the gradient theorem for curves, Stokes's theorem for surfaces, and Gauss's theorem for solids.
:::

::: proposition prop:curl-grad-zero (The curl of a gradient is zero)
Let $f$ be of class $C^2$ on an open set $U \subseteq \mathbb{R}^3$. Then $\operatorname{curl} \nabla f = \mathbf{0}$ on $U$.
:::

::: proof
With $\nabla f = (f_x, f_y, f_z)$, the first coordinate of the curl is $\partial_y f_z - \partial_z f_y = f_{zy} - f_{yz}$. It is 0 by Schwarz's theorem (@thm:schwarz). The other two coordinates are the same with the letters moved in a cycle.
:::

::: lean prop:curl-grad-zero
:::

::: proposition prop:div-curl-zero (The divergence of a curl is zero)
Let $\mathbf{F} = (P, Q, R)$ be of class $C^2$ on an open set $U \subseteq \mathbb{R}^3$. Then $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$ on $U$.
:::

::: proof
By @eq:sg-curl,
$$ \operatorname{div} \operatorname{curl} \mathbf{F} = (R_{yx} - Q_{zx}) + (P_{zy} - R_{xy}) + (Q_{xz} - P_{yz}) . $$
By Schwarz's theorem the six terms cancel in pairs.
:::

::: lean prop:div-curl-zero
:::

The two identities fit the integral theorems. If $\mathbf{F} = \nabla f$, then the circulation of $\mathbf{F}$ around each closed curve is 0 by the gradient theorem (@thm:gradient-theorem). Stokes's theorem then says that the flux of $\operatorname{curl} \mathbf{F}$ through each small disc is 0, and so $\operatorname{curl} \mathbf{F} = \mathbf{0}$ by @prop:sg-curl-circulation. In the same way, @eq:sg-closed-curl says that the flux of a curl out of each closed surface is 0, and then @eq:sg-div-limit gives $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.

## The converse questions

Is each field with zero curl a gradient? Is each field with zero divergence a curl? On a convex set, both answers are yes. For the curl this is @thm:poincare-lemma of Chapter 12: a field of class $C^1$ with $\operatorname{curl} \mathbf{F} = \mathbf{0}$ on a star-shaped open set, such as a convex set, is a gradient. For the divergence we prove it on a box. A field $\mathbf{A}$ with $\operatorname{curl} \mathbf{A} = \mathbf{G}$ is a **vector potential** of $\mathbf{G}$.

::: proposition prop:sg-vector-potential (A vector potential on a box) {lean="none: the proof needs differentiation under the integral sign in each coordinate, and it is long"}
Let $U$ be an open box, let $\mathbf{G} = (G_1, G_2, G_3)$ be of class $C^2$ on $U$ with $\operatorname{div} \mathbf{G} = 0$, and let $(x_0, y_0, z_0)$ be a point of $U$. Define $\mathbf{A} = (A_1, A_2, 0)$ by
$$ A_1 = \int_{z_0}^{z} G_2(x, y, t) \, dt - \int_{y_0}^{y} G_3(x, s, z_0) \, ds , \qquad A_2 = -\int_{z_0}^{z} G_1(x, y, t) \, dt . $$
Then $\operatorname{curl} \mathbf{A} = \mathbf{G}$ on $U$.
:::

::: proof
The curl of $(A_1, A_2, 0)$ is $(-\partial_z A_2, \ \partial_z A_1, \ \partial_x A_2 - \partial_y A_1)$. By the fundamental theorem of calculus, $-\partial_z A_2 = G_1$ and $\partial_z A_1 = G_2$, because the second term of $A_1$ does not depend on $z$. For the third coordinate we differentiate under the integral sign, by @lem:tech-differentiate-under, which applies because $\mathbf{G}$ is of class $C^2$:
$$ \partial_x A_2 - \partial_y A_1 = -\int_{z_0}^{z} \big( \partial_x G_1 + \partial_y G_2 \big)(x, y, t) \, dt + G_3(x, y, z_0) . $$
Since $\operatorname{div} \mathbf{G} = 0$, the integrand is $-\partial_t G_3(x, y, t)$, so the integral is $G_3(x, y, z) - G_3(x, y, z_0)$, and the third coordinate is $G_3(x, y, z)$.
:::

A vector potential is not unique. If $\operatorname{curl} \mathbf{A} = \mathbf{G}$, then also $\operatorname{curl}(\mathbf{A} + \nabla f) = \mathbf{G}$ for each $f$ of class $C^2$, by @prop:curl-grad-zero.

::: example ex:sg-potential-rotation (A potential for a constant field)
Let $\mathbf{G} = (0, 0, 1)$ and $(x_0, y_0, z_0) = \mathbf{0}$. The formula gives $A_1 = -y$ and $A_2 = 0$, so $\mathbf{A} = (-y, 0, 0)$, and indeed $\operatorname{curl} \mathbf{A} = (0, 0, 0 - (-1)) = (0, 0, 1)$. The rotation $\frac{1}{2}(-y, x, 0)$ of @ex:sg-rotation is another potential. The two differ by $\frac{1}{2}(y, x, 0) = \nabla(\frac{1}{2} x y)$.
:::

On sets with holes the answers can be no. The angle field around the $z$-axis has the curl $\mathbf{0}$ on the space without the axis, but its circulation around the unit circle is $2\pi$, so it is not a gradient there. The inverse square field $\mathbf{E}$ has the divergence 0 on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$. If it were a curl there, its flux out of the unit sphere would be 0 by @eq:sg-closed-curl. The flux is $4\pi$, so $\mathbf{E}$ is not a curl on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$. The holes of a set decide which of these questions have the answer yes. This idea leads to the de Rham cohomology of the volume G4.

## The Laplacian and other rules

The composition $\operatorname{div} \nabla$ is not 0: it is the Laplacian $\Delta f = f_{xx} + f_{yy} + f_{zz}$. With Gauss's theorem it gives the flux of a gradient,
$$ \iint_{\partial E} \nabla f \cdot \mathbf{n} \, dS = \iiint_E \Delta f \, dV . $$ {#eq:sg-laplacian-flux}
The integrand $\nabla f \cdot \mathbf{n}$ on the left is the derivative of $f$ in the direction of the outward normal. So if $f$ is harmonic, the mean slope of $f$ out of each sphere is 0. In @exr:sg-green-identities you derive the identities of Green from this formula.

The operators also obey product rules, which follow from the product rule for partial derivatives (@exr:sg-product-rules):
$$ \operatorname{div}(f \mathbf{F}) = \nabla f \cdot \mathbf{F} + f \operatorname{div} \mathbf{F} , \qquad \operatorname{curl}(f \mathbf{F}) = \nabla f \times \mathbf{F} + f \operatorname{curl} \mathbf{F} . $$ {#eq:sg-product-rules}

::: check chk:sg-identities
1. Verify @prop:div-curl-zero for $\mathbf{F} = (x^2 y, \ y z^2, \ x z)$ by computing both operators.
2. Use the formula of @prop:sg-vector-potential to find a vector potential of $\mathbf{G} = (y, z, x)$, with $(x_0, y_0, z_0) = \mathbf{0}$. Check that $\operatorname{div} \mathbf{G} = 0$ first.
:::
