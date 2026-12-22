---
title: A soap film between two rings
---

## The equation of least area

A soap film pulls itself together until its area is as small as possible. The graph of $u$ over $U$ has the area
$$ \mathcal{A}(u) = \int_U \sqrt{1 + |\nabla u|^2} \, dx . $$ {#eq:eql-area}
This is the energy $\int_U G(\nabla u) \, dx$ with the density $G(p) = \sqrt{1 + |p|^2}$ of @ex:edg-area. If $u$ has the least area among all functions with the same boundary values, then the area does not change to first order when we add $s \varphi$ with $\varphi \in C_c^\infty(U)$. This gives $\int_U \nabla G(\nabla u) \cdot \nabla \varphi \, dx = 0$ (@exr:eql-first-variation), and here $\nabla G(\nabla u) = \frac{\nabla u}{W}$.

::: definition def:eql-minimal-surface (The equation of a soap film)
A function $u \in C^2(U)$ solves the *minimal surface equation* in $U$ if
$$ \operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} = 0 \quad \text{in } U . $$ {#eq:eql-minimal-surface}
:::

We take the derivative. With $W = \sqrt{1 + |\nabla u|^2}$ we have $\partial_i W = \frac1W \sum_j \partial_j u \, \partial_{ij} u$. So
$$ \operatorname{div} \frac{\nabla u}{W} = \frac{\Delta u}{W} - \frac{1}{W^3} \sum_{i,j=1}^n \partial_i u \, \partial_j u \, \partial_{ij} u , $$
and after multiplication by $W$ the equation reads
$$ \sum_{i,j=1}^n \Big( \delta_{ij} - \frac{\partial_i u \, \partial_j u}{1 + |\nabla u|^2} \Big) \partial_{ij} u = 0 . $$ {#eq:eql-minimal-surface-open}
For $n = 2$ we multiply by $W^2$ and get
$$ (1 + u_y^2) \, u_{xx} - 2 u_x u_y \, u_{xy} + (1 + u_x^2) \, u_{yy} = 0 . $$ {#eq:eql-lagrange}
Where the slope is small this is nearly $\Delta u = 0$. The matrix in @eq:eql-minimal-surface-open is positive definite for each value of $\nabla u$. Its eigenvalues are $\frac{1}{1 + |\nabla u|^2}$ in the direction of $\nabla u$ and $1$ across it. So the equation is elliptic, but its ellipticity becomes weak where the graph is steep. There lies the difficulty.

## The film between two rings

::: example ex:eql-catenoid (The film between two rings)
Let $U = \{ x \in \mathbb{R}^2 : 1 < |x| < R \}$. We look for a solution $u = u(r)$, $r = |x|$, that is $0$ at the outer ring $r = R$ and has the value $h > 0$ at the inner ring. For a radial function $\nabla u = u'(r) \, \frac xr$. The integral of @eq:eql-minimal-surface over the region between two circles gives, by the divergence theorem, that the flux through each circle is the same:
$$ \frac{r \, u'(r)}{\sqrt{1 + u'(r)^2}} = -c $$ {#eq:eql-first-integral}
with a constant $c$. The left side has an absolute value below $r$. This must hold for all $r > 1$, so $|c| \le 1$. We solve for $u'$:
$$ u'(r) = - \frac{c}{\sqrt{r^2 - c^2}} , \qquad u(r) = c \, \Big( \operatorname{arcosh} \frac Rc - \operatorname{arcosh} \frac rc \Big) \quad \text{for } 0 < c \le 1 . $$ {#eq:eql-catenoid}
The curve $r = c \cosh \frac{z}{c}$ is a *catenary*, the shape of a hanging chain, and the surface is a *catenoid*. The height is
$$ h(c) = \int_1^R \frac{c}{\sqrt{r^2 - c^2}} \, dr , \qquad 0 < c \le 1 . $$ {#eq:eql-height}
It is continuous and it increases with $c$, from $0$ to
$$ h(1) = \operatorname{arcosh} R . $$ {#eq:eql-critical}
So there is exactly one radial film for each height $0 < h \le \operatorname{arcosh} R$, and none above. The largest height is $\operatorname{arcosh} 2 = 1.3170$ for $R = 2$ and $\operatorname{arcosh} 3 = 1.7627$ for $R = 3$. For $c = 1$ the slope at the inner ring is infinite.
:::

The number $c$ has a meaning. The film pulls at the inner ring with a force that has the vertical part $\int_{|x| = 1} \frac{|u'|}{W} \, dS = 2 \pi c$, in units of the surface tension. A vertical film would pull with $2 \pi$, and no film can pull more. We shall see this number again in a computation. @fig:eql-catenary shows films for five values of it.

::: figure fig:eql-catenary {fig=n11-eql-catenary width=0.8}
The profiles of films that hang from the outer ring at $r = 2$, for five numbers $c$. The thick parts are graphs over $1 \le r \le 2$. The thin curves show how the catenaries go on through their necks. For $c = 1$ the profile is vertical at $r = 1$. The dashed curve is the envelope, and no catenary through the outer ring gets above it.
:::

The thin curves show what happens above the critical height. For a while there is still a surface, a catenoid with a neck between the rings. But over the points near the inner ring it has two heights, so it is not a graph. For @eq:eql-minimal-surface the problem has no solution. We prove in @prop:eql-annulus that there is no solution that is not radial either.

## What decides?

The Dirichlet problem for $-\Delta u = 0$ is solvable on every smooth domain. For the minimal surface equation the domain matters. We ask for conditions on $U$ under which

$$ \operatorname{div} \frac{\nabla u}{W} = 0 \ \text{ in } U , \qquad u = g \ \text{ on } \partial U $$ {#eq:eql-problem}

has a solution for *each* smooth $g$. The plan has four steps, and each step assumes that a smooth solution is given:

1. $|u| \le \max |g|$, by comparison with constants (@sec:eql-comparison);
2. $|\nabla u| \le K$ at the boundary, by comparison with planes. Only here the shape of $U$ enters (@sec:eql-boundary-gradient);
3. $|\nabla u| \le K$ inside, by comparison of $u$ with its own translates (@sec:eql-interior-gradient);
4. $[\nabla u]_\gamma \le C$, by the theorem of Chapter 9 (@sec:eql-gradient-holder).

A bound that is proved for a solution before we know that there is one is an *a priori estimate*. Step 3 makes the ellipticity uniform, and step 4 makes the coefficients Hölder continuous. Then the linear theory of Chapter 6 applies to $u$. The fixed point theorem of @sec:eql-leray-schauder turns the four bounds into a solution. We begin with it after the comparison principle, because it says which bounds we need.

::: check chk:eql-opening
1. The outer ring has the radius $6$ cm and the inner one $2$ cm. What is the largest height of a film that is a graph?
2. Why is $c < 0$ not needed in @ex:eql-catenoid?
3. For which $c$ is the slope at the inner ring equal to $1$?
4. In @eq:eql-lagrange put $u = xy$. Is it a solution? And $u = \arctan \frac yx$ for $x > 0$?
:::
