---
title: Exercises
---

::: exercise exr:lcc-half-space {level=1}
Compute the Christoffel symbols of $g = (dx^2 + dy^2 + dz^2)/z^2$ on $z > 0$ from @eq:lcc-christoffel.
:::

::: exercise exr:lcc-meridian {level=1}
On the unit sphere, carry a vector from the north pole down a meridian to the equator. Then carry it along the equator through the angle $\alpha$, and up another meridian to the pole. By which angle has it turned?
:::

::: exercise exr:lcc-radial-divergence {level=1}
Compute $\operatorname{div}(r \, \partial_r)$ for the metrics $dr^2 + f(r)^2 d\theta^2$ with $f = r$, $f = \sin r$ and $f = \sinh r$. Evaluate the results at $r = 0.8$.
:::

::: exercise exr:lcc-three-operators {level=1}
Let $D$ be the trivial connection on $T\mathbb{R}^2$. Which of the operators $D_X Y + \langle X, Y \rangle \partial_x$, $D_X Y + X$ and $D_X Y + |X| Y$ are connections?
:::

::: exercise exr:lcc-prove-metric {level=2}
Prove @prop:lcc-metric.
:::

::: exercise exr:lcc-stereographic-frame {level=2}
In stereographic coordinates the round metric is $4(dx^2 + dy^2)/(1 + x^2 + y^2)^2$.

1. Find $\omega^2_1$ for the frame with $\theta^1 = 2 \, dx/(1 + x^2 + y^2)$ and $\theta^2 = 2 \, dy/(1 + x^2 + y^2)$, and compute $d\omega^2_1$.
2. Show that $d\omega^2_1 = -\theta^1 \wedge \theta^2$ for each orthonormal frame of the sphere. Conclude that $S^2$ has no orthonormal frame on the whole sphere.
:::

::: exercise exr:lcc-critical-hessian {level=2}
Let $p$ be a critical point of $f$.

1. Show that $\operatorname{Hess} f$ at $p$ is the same bilinear form for all Riemannian metrics on $M$.
2. Give a function on $\mathbb{R}$ and two metrics whose Hessians at a point that is not critical have different signs.
:::

::: exercise exr:lcc-product {level=2}
Let $M \times N$ have the product metric. Express its Levi-Civita connection for fields that are lifted from $M$ or from $N$. Show that $R(X, Y) = 0$ if $X$ is lifted from $M$ and $Y$ from $N$.
:::

::: exercise exr:lcc-conformal {level=2}
1. Prove @eq:lcc-conformal.
2. For which functions $u$ do $g$ and $e^{2u} g$ have the same connection, if $M$ is connected?
:::

::: exercise exr:lcc-same-curves {level=3}
Let $\nabla$ and $\nabla'$ be connections on $TM$ with the same torsion. Suppose that a curve $c$ satisfies $D_t c' = 0$ for $\nabla$ exactly if it does for $\nabla'$. Prove that $\nabla = \nabla'$.
:::

::: exercise exr:lcc-parallel-sections {level=3}
Let $\nabla$ be a connection on a bundle $E$ of rank $r$ over a connected $M$, and let $\mathcal{P}$ be the space of parallel sections over $M$.

1. Prove that $\dim \mathcal{P} \le r$.
2. Let $M$ be simply connected. Prove that $\dim \mathcal{P} = r$ exactly if $\nabla$ is flat.
3. Give a flat bundle with $r = 1$ and $\mathcal{P} = 0$.
:::

::: exercise exr:lcc-line-bundle {level=3}
Let $L$ be a complex line bundle with a metric over a simply connected $M$.

1. Prove that $L$ is trivial if it has a flat metric connection.
2. Let $\nabla$ be a metric connection on $L$ whose curvature is $d\alpha$ for a $1$-form $\alpha$ on $M$. Prove that $L$ is trivial.
:::

::: exercise exr:lcc-small-square {level=3}
Let $X = \partial_1$ and $Y = \partial_2$ be coordinate fields. Go from $p$ along $X$ for the time $s$, along $Y$ for the time $t$, and back along the other two sides of the square. Prove that transport around the square is $1 - st \, R(X, Y)$ up to terms of the third order. What is it for the other direction?

Hint: take a frame that is parallel along the first side and along all lines in the direction $Y$.
:::

::: exercise exr:lcc-lie-group {level=3}
Let $G$ be a Lie group with a bi-invariant metric. For a constant $c$ let $\nabla^c$ be the connection with $\nabla^c_X Y = c[X, Y]$ for left-invariant fields.

1. Show that $\nabla^c$ is metric, and compute its torsion.
2. Compute the curvature. For which $c$ is $\nabla^c$ flat for every $G$?
3. Find a parallel frame on $G$ for each of these $c$.
:::

::: exercise exr:lcc-ambrose-singer {level=4 source=kobayashinomizu1963}
The theorem of Ambrose and Singer [@kobayashinomizu1963, Chapter II, Section 8]. Let $M$ be simply connected, and let $\mathfrak{h}_p$ be the span of all maps $P_c^{-1} R(u, v) P_c$ for curves $c$ from $p$. For a smooth closed curve $c$ at $p$ you may use a smooth map $F \colon [0, 1]^2 \to M$ that is $c$ on the top side and $p$ on the other three sides.

1. Let $E$ be a complex line bundle. Show that $P_c$ or its inverse is $\exp \int F^* \Omega$.
2. Show that $P_c \mathfrak{h}_p P_c^{-1} = \mathfrak{h}_q$ for each curve $c$ from $p$ to $q$, and that $\mathfrak{h}_p$ is closed under $[A, B] = AB - BA$.
3. Let $H$ be the connected Lie group of linear maps of $E_p$ with the Lie algebra $\mathfrak{h}_p$. Prove that $P_c \in H$ for each smooth closed curve $c$ at $p$.
4. The source proves that each element of $H$ is a $P_c$. Use this step without proof, and find $\operatorname{Hol}_p$ for a metric connection on an oriented real bundle of rank $2$.
:::

::: exercise exr:lcc-weyl {level=4 source=weyl1918}
Weyl's connections [@weyl1918]. Let $\varphi$ be a $1$-form on $(M, g)$.

1. Show that there is exactly one connection $\nabla^\varphi$ with no torsion and $\nabla^\varphi_X g = -2\varphi(X) \, g$. Compute $\nabla^\varphi_X Y - \nabla_X Y$.
2. Show that transport for $\nabla^\varphi$ keeps angles. By which factor does a length change along a curve $c$? Conversely, let $\nabla'$ be a connection with no torsion whose transport along each curve multiplies $g$ by a factor. Show that $\nabla' = \nabla^\varphi$ for exactly one $\varphi$.
3. Which $1$-form belongs to the same connection and the metric $e^{2u} g$? Show that $d\varphi$ does not change.
4. Prove that $d\varphi = 0$ exactly if $\nabla^\varphi$ is, near each point, the Levi-Civita connection of a metric $e^{2u} g$.
:::

::: exercise exr:lcc-ellipsoid {level=2 compute=true}
On the ellipsoid of @fig:lcc-transport take the closed curves $(p + 0.4 \cos t, \, 0.5 + 0.4 \sin t)$ for $p = 0.6, 0.8, \dots, 2.4$. The package has `Ellipsoid`, `Circle`, `Transport`, `Angle` and `EllipsoidCurvature`.

1. Compute the angle by which a vector turns around each curve, and compare it with the integral of $K$ over the disc.
2. For which of the ten curves is the angle largest? Explain the place.
:::

::: exercise exr:lcc-lean {level=2 lean=true}
The difference $A$ of two metric connections with no torsion gives the trilinear form $S(X, Y, Z) = \langle A(X, Y), Z \rangle$. It is symmetric in $X, Y$ and skew in $Y, Z$. Prove in Lean that such a form is $0$.

```lean
example {V : Type*} [AddCommGroup V] [Module ℝ V] (S : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (h₁ : ∀ x y z, S x y z = S y x z) (h₂ : ∀ x y z, S x y z = -S x z y) : S = 0 := by
  sorry
```
:::
