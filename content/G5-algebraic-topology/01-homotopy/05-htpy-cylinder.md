---
title: Cylinders, cones and suspensions
---

Three gluings of G1 build new spaces from a space $X$ and the interval. The mapping cylinder turns any map into an inclusion, up to homotopy equivalence. The cone is always contractible. The suspension raises the dimension of a sphere by one.

## The mapping cylinder

::: definition def:htpy-mapping-cylinder (Mapping cylinder) {lean="none: Mathlib has no mapping cylinder"}
Let $f \colon X \to Y$ be a map. The **mapping cylinder** $M_f$ is the adjunction space $(X \times I) \cup_g Y$ of @def:spq-adjunction, with the closed set $X \times \{ 1 \}$ attached to $Y$ by $g(x, 1) = f(x)$.
:::

So $M_f$ is the cylinder $X \times I$ with its top $X \times \{ 1 \}$ glued to $Y$ along $f$. We write $[x, s]$ for the point of $(x, s)$, so that $[x, 1] = f(x)$. The bottom $X \times \{ 0 \}$ gives a copy of $X$ in $M_f$, by the map $j(x) = [x, 0]$. @fig:htpy-mapping-cylinder shows the mapping cylinder of the map $z \mapsto z^2$ of the circle: each vertical segment over $z$ ends at the point $z^2$ of the top circle. So each point of the top circle is met by two segments.

::: theorem thm:htpy-mapping-cylinder (The mapping cylinder retracts onto its target) {lean="none: the statement uses the mapping cylinder, which Mathlib does not have"}
Let $f \colon X \to Y$ be a map. Then $Y$ is a deformation retract of $M_f$, by the homotopy
$$ H([x, s], t) = [x, (1 - t) s + t] , \qquad H(y, t) = y . $$
So $M_f \simeq Y$.
:::

::: proof
Each point $[x, s]$ slides up its segment to the top, where it meets $Y$ at $f(x)$, and the points of $Y$ stay fixed. @exr:htpy-mapping-cylinder-proof asks you to check that $H$ is well defined and continuous; @lem:htpy-quotient-product is the main step. Then @lem:htpy-deformation-equivalence gives $M_f \simeq Y$.
:::

The retraction $r = H_1$ sends $[x, s]$ to $f(x)$, so $r j = f$. Thus each map $f$ is the composite of the map $j$, which puts $X$ into $M_f$ as its bottom, and the homotopy equivalence $r$. Up to homotopy equivalence, every map is the inclusion of a subspace.

::: figure fig:htpy-mapping-cylinder {fig=g5-htpy-mapping-cylinder width=0.8}
A schematic picture of the mapping cylinder of $f(z) = z^2$ on the circle. The bottom circle is $X$, the top circle is $Y$, and the segment over the point at angle $\theta$ of $X$ ends at the point at angle $2\theta$ of $Y$. Sixteen segments are drawn; the segments over $z$ and $-z$ end at the same point. The arrows show the deformation retraction onto $Y$.
:::

## The cone

The **cone on a space** $X$ is $C X = (X \times I) / (X \times \{ 1 \})$, as in G1 after @def:spq-adjunction. The class of $X \times \{ 1 \}$ is its apex. The cone is the mapping cylinder of the map from $X$ to a point (@exr:htpy-cone-cylinder). The map $(p, t) \mapsto (1 - t) p$ gives a continuous bijection $C S^n \to D^{n+1}$ from a compact space to a Hausdorff one, so $C S^n \cong D^{n+1}$ by @thm:tcpt-homeomorphism. For $n = 1$ this is @exr:spq-cone-suspension.

::: proposition prop:htpy-cone-contractible (Cones are contractible) {lean="none: Mathlib has no cone on a space"}
For each space $X$, the cone $C X$ has a deformation retraction onto its apex. So $C X$ is contractible.
:::

::: proof
The homotopy $J((x, s), t) = (x, (1 - t) s + t)$, followed by the quotient map onto $C X$, is constant on $X \times \{ 1 \}$ for each $t$. So it gives a homotopy $H$ on $C X$ by @cor:htpy-quotient-homotopy. It goes from the identity to the constant map at the apex, and it keeps the apex fixed.
:::

The space $X$ itself need not be contractible: $C S^1$ is contractible and $S^1$ is not. The cone also gives a test that extends @prop:htpy-nullhomotopic-extends to all spaces. A map $f \colon X \to Y$ is nullhomotopic exactly when it extends to $C X$, with $X$ as the bottom $X \times \{ 0 \}$. If $H$ is a homotopy from $f$ to a constant map, then $H$ is constant on $X \times \{ 1 \}$ and gives a map on $C X$, by @thm:spq-quotient-universal. Conversely, an extension $F$ gives the homotopy $H(x, t) = F([x, t])$.

## The suspension

The **suspension of a space** $X$ is the space $S X$ obtained from $X \times [-1, 1]$ by collapsing $X \times \{ 1 \}$ to one point and $X \times \{ -1 \}$ to another. It is two cones on $X$ glued along their bottoms (@fig:htpy-cone-suspension).

::: proposition prop:htpy-suspension-sphere (Suspensions of spheres) {lean="none: Mathlib has no suspension of a space"}
For $n \ge 0$ the suspension $S(S^n)$ is homeomorphic to $S^{n+1}$.
:::

::: proof
Let $g \colon S^n \times [-1, 1] \to S^{n+1} \subseteq \mathbb{R}^{n+1} \times \mathbb{R}$ be
$$ g(p, t) = \bigl( \sqrt{1 - t^2} \, p, \, t \bigr) . $$
It is continuous, and $|g(p, t)|^2 = (1 - t^2) + t^2 = 1$. It is onto: a point $(u, t)$ of $S^{n+1}$ with $|t| < 1$ is $g(u / |u|, t)$, and the poles $(0, \pm 1)$ are $g(p, \pm 1)$. It sends $S^n \times \{ 1 \}$ to the north pole and $S^n \times \{ -1 \}$ to the south pole, and it is one to one on the other points. So by @thm:spq-quotient-universal it gives a continuous bijection from $S(S^n)$ onto $S^{n+1}$. The suspension is compact, as an image of a compact space, and $S^{n+1}$ is Hausdorff, so the bijection is a homeomorphism (@thm:tcpt-homeomorphism).
:::

For $n = 0$ the suspension of the two points $S^0$ is two segments joined at both ends, a circle. For $n = 1$ the suspension of the circle is the sphere $S^2$, with the circles $S^1 \times \{ t \}$ as its circles of latitude.

::: figure fig:htpy-cone-suspension {fig=g5-htpy-cone-suspension width=0.9}
(a) The cone on a circle: the circles $S^1 \times \{ t \}$ shrink to the apex as $t$ grows from $0$ to $1$. (b) The suspension of a circle: the circles $S^1 \times \{ t \}$ for $t$ from $-1$ to $1$, with radius $\sqrt{1 - t^2}$, form the sphere $S^2$, by @prop:htpy-suspension-sphere.
:::

## Two retracts of one space

::: proposition prop:htpy-common-retract (Two deformation retracts of one space)
If $A$ and $B$ are both deformation retracts of a space $Z$, then $A$ and $B$ have the same homotopy type.
:::

::: proof
By @lem:htpy-deformation-equivalence the inclusions of $A$ and of $B$ into $Z$ are homotopy equivalences. So $A \simeq Z$ and $Z \simeq B$, and $A \simeq B$ because $\simeq$ is an equivalence relation on spaces (@sec:htpy-equivalence).
:::

::: lean prop:htpy-common-retract
:::

For example, the closed annulus $1 \le |x| \le 2$ has deformation retractions onto its inner circle and onto its outer circle, by the radial motion of @prop:htpy-punctured-space. A less obvious example is the mapping cylinder $M_\varphi$ of the collapse $\varphi \colon \Theta \to S^1 \vee S^1$ of @prop:htpy-theta. It deformation retracts onto $S^1 \vee S^1$ by @thm:htpy-mapping-cylinder, and onto the theta graph by @prop:htpy-hep-retract below. The converse of @prop:htpy-common-retract also holds, and @sec:htpy-extension states it: two spaces of the same homotopy type are deformation retracts of one space.

::: check chk:htpy-cylinder
1. What is the mapping cylinder of the identity map of $X$? Of the inclusion of a point into $I$?
2. In the mapping cylinder of $z \mapsto z^2$, which points of $X \times I$ are glued to the point $1$ of $Y$?
3. What is the suspension of the interval $I$, up to homeomorphism?
:::
