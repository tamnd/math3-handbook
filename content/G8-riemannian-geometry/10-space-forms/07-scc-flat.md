---
title: Flat manifolds of low dimension
---

## Surfaces

::: proposition prop:scc-flat-surfaces (Compact flat surfaces)
Each compact connected flat surface is isometric to a flat torus or to a Klein bottle
$$ K_{a,b} = \mathbb{R}^2/\langle \alpha, \beta \rangle , \qquad \alpha(x, y) = \big(x + \tfrac{a}{2}, -y\big) , \quad \beta(x, y) = (x, y + b) , $$ {#eq:scc-klein}
with $a, b > 0$ (@fig:scc-klein). The surface determines the numbers $a$ and $b$.
:::

::: proof
Let the surface be $\mathbb{R}^2/\Gamma$, and let $L$ be the lattice of the translations in $\Gamma$. An isometry of $\mathbb{R}^2$ that keeps the orientation is a translation, or it has a fixed point. So each element of $\Gamma$ that keeps the orientation is in $L$. If there are no others, the surface is a flat torus.

Otherwise let $\gamma \in \Gamma$ change the orientation. We choose the coordinates with $\gamma(x, y) = (x + s, -y)$. It has no fixed point, so $s \ne 0$. The group is $L \cup L\gamma$. The square $\gamma^2$ is the translation by $(2s, 0)$. So the translations of $L$ along the $x$-axis are the multiples of some $(c, 0)$ with $c > 0$, and $2s \in c\mathbb{Z}$. For $v = (v_1, v_2) \in L$ the vector of $\gamma v\gamma^{-1}$ is $(v_1, -v_2)$, so $(2v_1, 0) \in L$ and $2v_1 \in c\mathbb{Z}$.

The element $v\gamma$ is $(x, y) \mapsto (x + s + v_1, -y + v_2)$. It has fixed points if $s + v_1 = 0$. If we also add multiples of $(c, 0)$, we see that $s + v_1 \notin c\mathbb{Z}$ for each $v \in L$. For $v = 0$ this gives $s \in \frac{c}{2} + c\mathbb{Z}$, and then $v_1 \in c\mathbb{Z}$ for each $v \in L$. So $L = \mathbb{Z}(c, 0) \oplus \mathbb{Z}(0, b)$ with $b > 0$. We may change $\gamma$ by a translation of $L$ so that $s = \frac{c}{2}$. With $a = c$ we have $\Gamma = \langle \alpha, \beta \rangle$.

Conversely the elements of $\langle\alpha, \beta\rangle$ are the translations by $(ma, lb)$ and the maps $(x, y) \mapsto (x + \frac{a}{2} + ma, -y + lb)$. None but $1$ has a fixed point. The least distance by which an element that changes the orientation moves a point is $\frac{a}{2}$, and the area is $\frac{ab}{2}$. Both do not change under conjugation, so $a$ and $b$ are determined.
:::

::: figure fig:scc-klein {fig=g8-scc-klein width=1.0}
(a) The Klein bottle $K_{a,b}$ with $a = 3$, $b = 1.1$. The left side is glued to the right side after a reflection, and the lower side to the upper one. The lines $y = 0$ and $y = \frac{b}{2}$ close after the length $\frac{a}{2}$. (b) Its double cover, the rectangular torus with the sides $a$ and $b$. The shift by half of the side together with the reflection exchanges the two halves.
:::

::: example ex:scc-klein (The double cover of a Klein bottle)
The lattice $L$ of $K_{a,b}$ is spanned by $(a, 0)$ and $(0, b)$, and $\Gamma/L$ has two elements. So the torus of the corollary is the rectangular torus with the sides $a$ and $b$. A torus with a lattice that has no two orthogonal basis vectors, for example the hexagonal torus, covers no flat Klein bottle with two sheets. The horizontal lines give closed geodesics of the length $a$, except two of them, which have the length $\frac{a}{2}$.
:::

## Dimension 3

In dimension $3$ there are exactly ten compact flat manifolds up to affine maps [@hantzschewendt1935; @conwayrossetti2003]. Six are orientable, with the holonomy groups $1$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/4$, $\mathbb{Z}/6$ and $\mathbb{Z}/2 \times \mathbb{Z}/2$. Four are not orientable. For the first five of the orientable ones take a prism over a lattice cell, and glue the top to the bottom after a rotation that keeps the lattice. The direction of the axis stays, so $b_1 \ge 1$. The sixth is different.

::: proposition prop:scc-hantzsche-wendt (The Hantzsche-Wendt manifold)
Let $\Gamma$ be the group that the following screw motions of $\mathbb{R}^3$ generate:
$$ \begin{aligned} a(x, y, z) &= \big(x + \tfrac12, -y + \tfrac12, -z\big) , \\ b(x, y, z) &= \big({-x}, y + \tfrac12, -z + \tfrac12\big) , \\ c(x, y, z) &= \big({-x} + \tfrac12, -y, z + \tfrac12\big) . \end{aligned} $$ {#eq:scc-hw}
Then $\mathbb{R}^3/\Gamma$ is a compact orientable flat manifold with the first Betti number $b_1 = 0$.
:::

It is the **Hantzsche-Wendt manifold** (@fig:scc-hantzsche-wendt).

::: proof
We compute $a^2(x, y, z) = (x + 1, y, z)$, and in the same way $b^2$ and $c^2$ are the translations $e_2$ and $e_3$ by the other unit vectors. So $\Gamma$ contains $L = \mathbb{Z}^3$. Further $ab(x, y, z) = (-x + \frac12, -y, z - \frac12)$, so $ab = e_3^{-1}c$. Hence each product of two of $a$, $b$, $c$ is the third one or $1$, up to an element of $L$. The rotation parts are diagonal with the entries $\pm 1$, so they keep $L$. So $\Gamma = L \cup La \cup Lb \cup Lc$. An element of $La$ changes $x$ by some $s \in \frac12 + \mathbb{Z}$, so it has no fixed point. The same holds for $Lb$ with $y$ and for $Lc$ with $z$. So $\Gamma$ acts freely. It is discrete, and the quotient is the image of a cube, so it is compact. All rotation parts have the determinant $1$, so it is orientable.

By @thm:shom-hurewicz $H_1$ is $\Gamma$ made abelian. In $\Gamma$ we have $be_1b^{-1} = e_1^{-1}$, so $2[e_1] = 0$ in $H_1$. In the same way $2[e_2] = 2[e_3] = 0$, by conjugation with $a$. Since $a^2 = e_1$, we get $4[a] = 0$, and the same for $b$ and $c$. So the generators of $H_1$ have finite order, $H_1$ is finite and $b_1 = 0$.
:::

::: figure fig:scc-hantzsche-wendt {fig=g8-scc-hantzsche-wendt width=0.75}
The axes of the screw motions $a$, $b$, $c$ in the unit cell $0 \le x, y, z \le 1$ of the lattice. The axis of $a$ is the line $y = \frac14$, $z = 0$. For $b$ it is $x = 0$, $z = \frac14$, and for $c$ it is $x = \frac14$, $y = 0$. Each motion turns by $180°$ and moves by $\frac12$ along the axis, as the arrow shows. No two axes meet.
:::

No vector of $\mathbb{R}^3$ except $0$ is fixed by the three rotation parts. So no parallel field except $0$ exists on this manifold, and each of its closed curves has a multiple that bounds.

## The space of flat tori

By @prop:rmet-flat-tori the flat tori up to isometry are the lattices up to $O(n)$. In dimension $2$ these classes form a picture. Let $T$ be an oriented flat torus of area $1$. We write its lattice in $\mathbb{C}$ and choose a basis $v_1, v_2$ with $v_2$ to the left of $v_1$. The number $z = v_2/v_1$ lies in the upper half plane $\operatorname{Im} z > 0$.

::: proposition prop:scc-flat-moduli (Flat tori as points)
1. Two oriented flat tori of area $1$ are isometric by a map that keeps the orientation exactly if their numbers satisfy $z' = \frac{pz + q}{rz + s}$ for some integers with $ps - qr = 1$. Each $z$ with $\operatorname{Im} z > 0$ occurs.
2. Let $D$ be the set of the $z$ with $\operatorname{Im} z > 0$, $|\operatorname{Re} z| \le \frac12$ and $|z| \ge 1$. Each class has a point in $D$. Two different points $z, z' \in D$ are in one class exactly if $z' = z \pm 1$, on the two vertical sides, or $z' = -\frac{1}{z}$, on the arc $|z| = 1$.
3. If the isometry may change the orientation, then $z$ and $-\bar{z}$ also give the same torus.
:::

So the classes are the points of the quotient by the modular group $SL(2, \mathbb{Z})$, and $D$ is a fundamental domain of it (@fig:scc-moduli).

::: proof
*1.* Another basis of the same orientation is $v_2' = pv_2 + qv_1$, $v_1' = rv_2 + sv_1$ with $ps - qr = 1$, and its quotient is $\frac{pz + q}{rz + s}$. An isometry that keeps the orientation comes from a rotation that takes one lattice to the other (@prop:rmet-flat-tori). A rotation multiplies $v_1$ and $v_2$ by the same number and does not change $z$. Conversely the lattice is $v_1(\mathbb{Z} + \mathbb{Z}z)$, and the area $1 = |v_1|^2\operatorname{Im} z$ determines $|v_1|$. So $z$ determines the lattice up to a rotation.

*2.* Let $v_1$ be a shortest vector of the lattice that is not $0$. It belongs to a basis $v_1, v_2$ (@alg:rmet-lattice). Add a multiple of $v_1$ to $v_2$ so that $|\operatorname{Re} z| \le \frac12$. Then $|z| = |v_2|/|v_1| \ge 1$, so $z \in D$.

Now let $z \in D$ and let $m$, $l$ be integers, not both $0$. Then
$$ |m + lz|^2 = m^2 + 2ml\operatorname{Re} z + l^2|z|^2 \ge m^2 - |ml| + l^2 \ge 1 . $$ {#eq:scc-shortest}
So $1$ is the shortest length in $\Lambda_z = \mathbb{Z} + \mathbb{Z}z$. If $z, z' \in D$ are in one class, then $\Lambda_{z'} = w\Lambda_z$ for a $w \in \mathbb{C}$. Comparing the shortest lengths gives $|w| = 1$, and comparing the areas gives $\operatorname{Im} z' = \operatorname{Im} z$.

If $w = \pm 1$, then $\Lambda_z$ contains $z'$, and with the same imaginary part $z' = z + m$. Both are in $D$, so $m = 0$, or $m = \pm 1$ and the points are on the two sides. If $w \ne \pm 1$, then $\Lambda_z$ contains the vector $w^{-1}$ of length $1$, and $\Lambda_{z'}$ contains $w$. So both have a shortest vector $m + lz$ with $l \ne 0$. Then @eq:scc-shortest is an equality, and its first step gives $|z| = 1$, and also $|z'| = 1$. With equal imaginary parts $z' = z$ or $z' = -\bar{z} = -\frac1z$. The converse is part 1 for $z + 1$ and $-\frac{1}{z}$.

*3.* The mirror image of the lattice has the basis $\bar{v}_1, -\bar{v}_2$ with the right orientation, so its number is $-\bar{z}$.
:::

The reduced basis of @eq:rmet-reduced gives the point in the right half $0 \le \operatorname{Re} z \le \frac12$ of $D$. This half contains one point for each torus of area $1$ without orientation.

::: figure fig:scc-moduli {fig=g8-scc-moduli width=0.7}
The domain $D$. The arrows show how the sides are glued: by $z \mapsto z + 1$, and on the arc by $z \mapsto -\frac{1}{z}$. The point $i$ is the square torus, and $e^{i\pi/3}$ is the hexagonal torus, with its partner $e^{2\pi i/3}$. The point $0.4 + 1.8i$ is the torus of Section 10.9. Tori far up in $D$ have a short closed geodesic. The dashed lines are images of the sides.
:::

::: check chk:scc-flat
1. Find $a$ and $b$ for the Klein bottle of @ex:chad-flat-manifolds, and its area.
2. Which lattices belong to the points of $D$ on the imaginary axis?
3. A flat torus of area $1$ has a shortest closed geodesic of length $\frac12$. Find $\operatorname{Im} z$ of its point in $D$.
:::
