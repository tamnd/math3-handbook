---
title: Neighbors of the theorem
---

In this section the ball is replaced by another shape, by a set that is almost a ball, and by several regions at once.

## A perimeter that depends on the direction

A crystal grows with flat faces. Its surface has an energy per area that depends on the direction of the face. Let $f$ be a positive continuous function on the unit sphere $S^{n-1}$. For a set with $P(E) < \infty$ let
$$ P_f(E) = \int_{\partial^*E} f(\nu_E) \, d\mathcal{H}^{n-1} , $$ {#eq:isop-weighted}
and let $P_f(E) = \infty$ if $P(E) = \infty$. The **Wulff shape** of $f$ is
$$ W = \{ x \in \mathbb{R}^n : x \cdot \nu < f(\nu) \ \text{ for all } \nu \in S^{n-1} \} . $$ {#eq:isop-wulff-shape}
It contains $0$, and it is convex and bounded. It is open, because the minimum of $f(\nu) - x \cdot \nu$ over the sphere is positive for $x \in W$. For $f = 1$ we get the unit ball and the perimeter.

::: theorem thm:isop-wulff (Wulff inequality)
Let $E \subset \mathbb{R}^n$ be measurable with $|E| < \infty$. Then
$$ P_f(E) \ge n \, |W|^{1/n} \, |E|^{(n-1)/n} , $$ {#eq:isop-wulff}
with equality for $E = a + rW$ with $a \in \mathbb{R}^n$ and $r > 0$.
:::

::: proof
*The inequality.* Let $P(E) < \infty$ and $h = h_W$. This is a supremum of linear functions, $h \le f$ on the sphere, and $0 \le h(y) \le C|y|$. Let $v = 1_E * \rho_\varepsilon$. By @eq:fper-structure we have $-\nabla v(x) = \int_{\partial^*E} \rho_\varepsilon(x - y) \, \nu_E(y) \, d\mathcal{H}^{n-1}(y)$. A linear function goes inside the integral, so
$$ h(-\nabla v(x)) \le \int_{\partial^*E} \rho_\varepsilon(x - y) \, h(\nu_E(y)) \, d\mathcal{H}^{n-1}(y) , \qquad \int h(-\nabla v) \, dx \le \int_{\partial^*E} h(\nu_E) \, d\mathcal{H}^{n-1} \le P_f(E) . $$ {#eq:isop-wulff-mollified}
Let $\chi \in C_c^1(\mathbb{R}^n)$ with $0 \le \chi \le 1$, $\chi = 1$ on $B(0, R)$ and $|\nabla \chi| \le \frac2R$. Then $h(-\nabla (\chi v)) \le h(-\nabla v) + \frac{2C}{R} v$. We put $u = \chi v$ and $K = W$ into @prop:isop-functions and get
$$ n |W|^{1/n} \, \lVert \chi v \rVert_{n/(n-1)} \le P_f(E) + \tfrac{2C}{R} |E| . $$
Let $R \to \infty$, and then $\varepsilon \to 0$ with Fatou's lemma.

*Equality.* Translations keep $P_f$, and $P_f(rW) = r^{n-1} P_f(W)$. So let $E = W$. The perimeter of $W$ is finite by @exr:fper-convex. Let $x \in \partial^*W$. Then $x \in \partial W$, so $x \cdot \nu \le f(\nu)$ for all $\nu$. Because $x \notin W$, there is a $\nu_0$ with $x \cdot \nu_0 = f(\nu_0)$. So $W$ lies in the half-space $\{ y : y \cdot \nu_0 < x \cdot \nu_0 \}$. By @thm:fper-degiorgi the blow-ups of $W$ at $x$ converge to a half-space with the outer normal $\nu_W(x)$. It lies in $\{ y : y \cdot \nu_0 \le 0 \}$, so $\nu_W(x) = \nu_0$. Hence $x \cdot \nu_W(x) = f(\nu_W(x))$ on $\partial^*W$. The Gauss-Green formula with $X(x) = x$ gives $n |W| = P_f(W)$, and this is @eq:isop-wulff with equality.
:::

::: example ex:isop-wulff (A square crystal)
Let $n = 2$ and $f(\nu) = |\nu_1| + |\nu_2|$. The condition $x \cdot \nu < |\nu_1| + |\nu_2|$ for all $\nu$ means $|x_1| < 1$ and $|x_2| < 1$. So $W = (-1, 1)^2$, and each of its four sides has $f = 1$ and $P_f(W) = 8$. The disc of the same area $4$ has the radius $r = \frac{2}{\sqrt\pi}$ and
$$ P_f = r \int_0^{2\pi} \big( |\cos \theta| + |\sin \theta| \big) \, d\theta = 8r = \frac{16}{\sqrt\pi} = 9.027 . $$
For this weight the square is better than the disc.
:::

@fig:isop-wulff shows this weight and two others with their shapes.

::: figure fig:isop-wulff {fig=n20-isop-wulff width=0.95}
Three weights and their Wulff shapes. The outer curve has the distance $f(\nu)$ from the center in the direction $\nu$. (a) $f = |\nu_1| + |\nu_2|$. (b) $f = \max(|\nu_1|, |\nu_2|)$. (c) $f = 1 + 0.3 \cos 4\theta$.
:::

In (c) the four corners of $W$ do not touch the outer curve in the directions with large $f$. A face with such a normal costs so much that the crystal does not have it.

## Almost a ball

Let $0 < |E| < \infty$. Suppose that $P(E)$ is only a little larger than the perimeter of a ball $B$ with the same volume. Is $E$ close to a ball? We measure
$$ \delta(E) = \frac{P(E)}{P(B)} - 1 , \qquad \alpha(E) = \inf_{x \in \mathbb{R}^n} \frac{|E \Delta (x + B)|}{|B|} . $$ {#eq:isop-deficit}
Fusco, Maggi and Pratelli proved that there is a constant $C(n)$ with
$$ \alpha(E)^2 \le C(n) \, \delta(E) \qquad \text{for all measurable } E \text{ with } 0 < |E| < \infty $$ {#eq:isop-quantitative}
[@fuscomaggipratelli2008]. A second proof replaces the Knothe map by the Brenier map of optimal transport, and it works for $P_f$ too [@figallimaggipratelli2010]. The exponent $2$ is the best one. Ellipses with the semiaxes $e^s$ and $e^{-s}$ show why: $\delta \approx \frac34 s^2$ for small $s$, and the difference to the unit disc has the area $\approx 4s$. @exr:isop-fuglede proves an estimate of this form for plane sets near the disc, after Fuglede [@fuglede1989].

## Several regions

Two soap bubbles that meet share a wall. This costs less area than two separate spheres. The *standard double bubble* has three spherical pieces, or arcs in the plane. They meet at angles of $120°$, see @exr:isop-double-bubble. If $r_1 \le r_2$ are the radii of the outer pieces and $r_3$ is the radius of the wall, then
$$ \frac{1}{r_1} = \frac{1}{r_2} + \frac{1}{r_3} , $$ {#eq:isop-bubble-radii}
with $r_3 = \infty$ if the wall is flat. @fig:isop-bubble shows two of them.

::: figure fig:isop-bubble {fig=n20-isop-bubble width=0.8}
Standard double bubbles in the plane. (a) Equal areas: the wall is a segment. (b) The left region has four times the area of the right one. The wall bends into the larger region. In both pictures all angles at the two corners are $120°$.
:::

- Hutchings, Morgan, Ritoré and Ros proved that in $\mathbb{R}^3$ the standard double bubble is the way with least area to enclose two given volumes and to keep them apart [@hutchings2002].
- Milman and Neeman proved for $\mathbb{R}^n$ and for the sphere $S^n$ that the standard bubbles are best for two regions if $n \ge 2$, for three regions if $n \ge 3$, and for four regions if $n \ge 4$ [@milmanneeman2025]. The volumes are arbitrary.
- For infinitely many regions of equal area in the plane the regular hexagons are best. Hales proved this honeycomb conjecture: a partition of the plane into regions of equal area has, on average, at least the perimeter of the hexagonal one [@hales2001].

::: check chk:isop-neighbors
1. What is the Wulff shape of the constant weight $f = 2$, and what is $P_f(W)$ for $n = 2$?
2. In the proof of @thm:isop-wulff, where is it used that $W$ is convex?
3. Two regions of equal area in the plane form a standard double bubble. What does @eq:isop-bubble-radii say about the wall?
:::
