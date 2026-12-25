---
title: Gauss's theorem for a box and for elementary solids
---

The boundary of a solid is a closed surface, and we give it the outward normal. The flux of a field out of the solid is the integral of $\mathbf{F} \cdot \mathbf{n}$ over the boundary. Gauss's theorem says that this flux equals the triple integral of the divergence. The proof is that of Green's theorem for a rectangle, one dimension higher.

## A box

Let $Q = [a_1, b_1] \times [a_2, b_2] \times [a_3, b_3]$ be a box, and write the field as $\mathbf{F} = (F_1, F_2, F_3)$. The boundary $\partial Q$ has six faces, shown in @fig:sg-gauss-box. On the face $x_1 = b_1$ the outward normal is $\mathbf{e}_1$, and on the face $x_1 = a_1$ it is $-\mathbf{e}_1$. The other four faces have the normals $\pm \mathbf{e}_2$ and $\pm \mathbf{e}_3$.

::: figure fig:sg-gauss-box {fig=n2-gauss-box width=0.6}
A box and its six faces, with the outward unit normal at the centre of each face. The normals of the two faces $x_1 = a_1$ and $x_1 = b_1$ are $-\mathbf{e}_1$ and $\mathbf{e}_1$, so these faces see only the first coordinate $F_1$ of the field. A segment parallel to the $x_1$-axis enters the box through one of them and leaves through the other.
:::

::: theorem thm:gauss-box (Gauss's theorem for a box)
Let $Q$ be a box in $\mathbb{R}^3$, and let $\mathbf{F}$ be a vector field of class $C^1$ on an open set that contains $Q$. Then
$$ \iint_{\partial Q} \mathbf{F} \cdot d\mathbf{S} = \iiint_Q \operatorname{div} \mathbf{F} \, dV , $$ {#eq:sg-gauss-box}
where $\partial Q$ has the outward normal.
:::

::: proof
We show that the two faces with the normals $\pm \mathbf{e}_1$ give $\iiint_Q \partial F_1 / \partial x_1 \, dV$. The same argument for the other two pairs gives the integrals of $\partial F_2 / \partial x_2$ and $\partial F_3 / \partial x_3$, and the sum is @eq:sg-gauss-box.

On the face $x_1 = b_1$ we have $\mathbf{F} \cdot \mathbf{n} = F_1$, and on the face $x_1 = a_1$ we have $\mathbf{F} \cdot \mathbf{n} = -F_1$. Each face is a rectangle $A = [a_2, b_2] \times [a_3, b_3]$ moved in space, with $dS = dx_2 \, dx_3$. So the two faces give
$$ \iint_A \big( F_1(b_1, x_2, x_3) - F_1(a_1, x_2, x_3) \big) \, dx_2 \, dx_3 = \iint_A \int_{a_1}^{b_1} \frac{\partial F_1}{\partial x_1}(x_1, x_2, x_3) \, dx_1 \, dx_2 \, dx_3 , $$
by the fundamental theorem of calculus in $x_1$ for fixed $(x_2, x_3)$. The function $\partial F_1 / \partial x_1$ is continuous on $Q$, so Fubini's theorem (@thm:fubini-box) turns the iterated integral into $\iiint_Q \partial F_1 / \partial x_1 \, dV$.
:::

::: lean thm:gauss-box
:::

The same proof works for a box in $\mathbb{R}^n$, with $2n$ faces. For $n = 2$ it is the flux form of Green's theorem on a rectangle (@prop:green-flux-form).

::: example ex:sg-cube-again (The cube of Chapter 14)
In @ex:surf-cube-flux the field $\mathbf{F}(\mathbf{x}) = \mathbf{x}$ had the flux 3 out of the unit cube. Its divergence is 3, and the cube has the volume 1, so @thm:gauss-box gives 3 at once. For the cube $[0, 2]^3$ it gives $3 \cdot 8 = 24$, and for the field $(x^2, \ y^2, \ z^2)$ on the unit cube it gives $\iiint (2x + 2y + 2z) \, dV = 3$.
:::

Now we prove @eq:sg-div-limit. Let $Q_h$ be the cube of side $h$ with the centre $\mathbf{p}$. By @thm:gauss-box the flux out of $Q_h$ is $\iiint_{Q_h} \operatorname{div} \mathbf{F} \, dV$. Let $\varepsilon > 0$. The divergence is continuous, so it differs from $\operatorname{div} \mathbf{F}(\mathbf{p})$ by less than $\varepsilon$ on $Q_h$ when $h$ is small. Then the flux differs from $h^3 \operatorname{div} \mathbf{F}(\mathbf{p})$ by at most $h^3 \varepsilon$. This is @eq:sg-div-limit.

## Elementary solids

A solid between two graphs is the analogue in space of the elementary region of @def:elementary-region. For Gauss's theorem we need such a description in each of the three directions.

::: definition def:elementary-solid (Elementary solid)
A set $E \subseteq \mathbb{R}^3$ is an **elementary solid** if it has the following form for each of the three coordinates. For the coordinate $z$:
$$ E = \{ (x, y, z) : (x, y) \in D, \ \varphi(x, y) \le z \le \psi(x, y) \} , $$
where $D$ is an elementary region of the $xy$-plane, and $\varphi \le \psi$ are continuous functions on $D$ of class $C^1$ on the interior of $D$. For the coordinates $x$ and $y$ the same holds with the roles of the letters exchanged. Also, the boundary of $E$ is made of finitely many regular surface patches.
:::

::: lean def:elementary-solid
:::

Boxes, tetrahedra, balls and solid cylinders are elementary solids. For the ball of radius $a$, the region $D$ is the disc of radius $a$, and $\psi = -\varphi = \sqrt{a^2 - x^2 - y^2}$. This function has no derivative on the circle $x^2 + y^2 = a^2$, and that is why the definition asks for derivatives only inside $D$. A solid cone is not an elementary solid, because its tip is a point inside $D$ where $\varphi$ has no derivative. The boundary of an elementary solid has three parts, shown in @fig:sg-gauss-elementary. They are the top, the graph of $\psi$; the bottom, the graph of $\varphi$; and the side wall, the set of points $(x, y, z)$ with $(x, y)$ on $\partial D$ and $\varphi \le z \le \psi$. The side wall is vertical, and it can be empty.

::: figure fig:sg-gauss-elementary {fig=n2-gauss-elementary width=0.75}
A solid between the graph of $\varphi$ below and the graph of $\psi$ above, over a disc $D$ of the $xy$-plane. The outward normal points up on the top, down on the bottom, and sideways on the vertical side wall. A vertical segment enters the solid through the bottom and leaves through the top.
:::

::: theorem thm:gauss-elementary (Gauss's theorem for an elementary solid) {lean="none: the proof needs flux integrals over the curved faces of an elementary solid, and it is long"}
Let $E$ be an elementary solid, and let $\mathbf{F}$ be a vector field of class $C^1$ on an open set that contains $E$. Then
$$ \iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E \operatorname{div} \mathbf{F} \, dV , $$ {#eq:sg-gauss}
where $\partial E$ has the outward normal.
:::

::: proof
Write $\mathbf{F} = (P, Q, R)$. We prove
$$ \iint_{\partial E} (0, 0, R) \cdot d\mathbf{S} = \iiint_E \frac{\partial R}{\partial z} \, dV $$ {#eq:sg-gauss-third}
with the description of $E$ in the direction $z$. The descriptions in the directions $x$ and $y$ give the same formulas for $P$ and $Q$, and the sum is @eq:sg-gauss.

On the side wall the normal is horizontal, so $(0, 0, R) \cdot \mathbf{n} = 0$, and the wall gives 0. The top is the graph of $\psi$ over $D$, and its outward normal points up. By @eq:surf-graph-flux with the field $(0, 0, R)$, the top gives $\iint_D R(x, y, \psi(x, y)) \, dA$. If $\psi$ has derivatives only inside $D$, as for a ball, we apply @eq:surf-graph-flux to smaller regions inside $D$ and let them grow to $D$, as in @ex:surf-hemisphere-graph. The integrand $R(x, y, \psi(x, y))$ is continuous on $D$, so the limit is the same integral. We omit the details of this limit. The bottom is the graph of $\varphi$, and its outward normal points down, the opposite of the normal of the graph patch. So the bottom gives $-\iint_D R(x, y, \varphi(x, y)) \, dA$. Together,
$$ \iint_{\partial E} (0, 0, R) \cdot d\mathbf{S} = \iint_D \big( R(x, y, \psi) - R(x, y, \varphi) \big) \, dA = \iint_D \int_{\varphi(x, y)}^{\psi(x, y)} \frac{\partial R}{\partial z} \, dz \, dA , $$
by the fundamental theorem of calculus in $z$. The right side is $\iiint_E \partial R / \partial z \, dV$ by Fubini's theorem for a solid between two graphs, @eq:mult-fubini-solid.
:::

## Examples

::: example ex:sg-gauss-cylinder (A cylinder)
Let $E$ be the solid cylinder $x^2 + y^2 \le 4$, $0 \le z \le 3$, and $\mathbf{F} = (x^3, \ y^3, \ z^2)$. The flux through the curved side and the two discs needs three integrals. With Gauss's theorem, $\operatorname{div} \mathbf{F} = 3x^2 + 3y^2 + 2z$, and in cylindrical coordinates
$$ \iiint_E \operatorname{div} \mathbf{F} \, dV = \int_0^3 \int_0^{2\pi} \int_0^2 (3s^2 + 2z) \, s \, ds \, d\theta \, dz = \int_0^3 2\pi (12 + 4z) \, dz = 72\pi + 36\pi = 108\pi . $$
:::

With $\mathbf{F} = (x, 0, 0)$, $(0, y, 0)$ or $(0, 0, z)$ we have $\operatorname{div} \mathbf{F} = 1$, and the theorem gives the volume of $E$ as a flux. The mean of the three fields is $\mathbf{x}/3$, so
$$ \operatorname{vol}(E) = \frac{1}{3} \iint_{\partial E} \mathbf{x} \cdot \mathbf{n} \, dS . $$ {#eq:sg-volume-flux}
For the ball of radius $a$, $\mathbf{x} \cdot \mathbf{n} = a$ on the sphere, and the formula gives $\frac{1}{3} a \cdot 4\pi a^2 = \frac{4}{3}\pi a^3$.

## Checking the theorem numerically

The function `FluxOut` of the examples computes the flux out of a box face by face, with the midpoint rule on each face. The function `DivIntegral` computes the triple integral of the divergence by the midpoint rule on $m^3$ small boxes. The flux loop pairs the two faces with the normals $\pm \mathbf{e}_k$, as in the proof of @thm:gauss-box:

```go file=examples/N2/boxflux/boxflux.go region=flux
sum := 0.0
for k := 0; k < 3; k++ {
    i, j := (k+1)%3, (k+2)%3 // the coordinates along the two faces
    hi, hj := (b[i]-a[i])/float64(m), (b[j]-a[j])/float64(m)
    for s := 0; s < m; s++ {
        for t := 0; t < m; t++ {
            var p, q [3]float64 // the matching points on the two faces
            p[i] = a[i] + (float64(s)+0.5)*hi
            p[j] = a[j] + (float64(t)+0.5)*hj
            q = p
            p[k], q[k] = b[k], a[k]
            sum += (F(p)[k] - F(q)[k]) * hi * hj
        }
    }
}
return sum
```

For the field of @ex:sg-gauss-cylinder on the box $[0, 1] \times [0, 2] \times [0, 3]$ both functions give $48$ up to the error of the midpoint rule, which falls like $1/m^2$ (@exr:sg-box-compute).

::: check chk:sg-gauss
1. Use @thm:gauss-box to compute the flux of $\mathbf{F} = (xy, \ yz, \ zx)$ out of the unit cube $[0, 1]^3$.
2. Use @eq:sg-volume-flux to compute the volume of the tetrahedron with the corners $\mathbf{0}$, $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$. Why is $\mathbf{x} \cdot \mathbf{n} = 0$ on three of its faces?
:::
