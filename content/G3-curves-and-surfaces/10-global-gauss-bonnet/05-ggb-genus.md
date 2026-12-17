---
title: Genus and the classification of surfaces
---

Take a sphere, cut two small round holes in it, and join the edges of the holes by a tube. The result looks like a torus. Each such tube is a handle. A sphere with two handles looks like a pretzel with two holes. In this section we count what a handle does to the Euler characteristic, and we state the theorem that every compact surface in space is a sphere with handles.

## Gluing regions

The Gauss-Bonnet theorem gives a rule for $\chi$ when we glue two regions along their boundaries, with no common triangulation needed.

::: lemma lem:ggb-gluing (Gluing regions)
Let $R_1$ and $R_2$ be regular regions of an oriented surface. Suppose that $R_1 \cap R_2$ is the union of some boundary curves of $R_1$, that these are also boundary curves of $R_2$, and that they are smooth closed curves. Then $R = R_1 \cup R_2$ is a regular region, and
$$ \chi(R) = \chi(R_1) + \chi(R_2) . $$ {#eq:ggb-gluing}
:::

::: proof
Near a common curve $C$ the region $R_1$ lies on one side of $C$ and $R_2$ on the other, so $C$ lies inside $R$, and the boundary curves of $R$ are the other boundary curves of $R_1$ and of $R_2$. So $R$ is a regular region. Add @eq:ggb-gauss-bonnet-region for $R_1$ and for $R_2$. Each region lies on the left of its positively oriented boundary, so the two regions run through $C$ in opposite directions, and the integrals of $\kappa_g$ along $C$ cancel, as in the proof of @thm:ggb-gauss-bonnet-region. A smooth curve has no exterior angles other than $0$. The integrals of $K$ over $R_1$ and $R_2$ add up to the integral over $R$, since $C$ has area $0$. What is left is @eq:ggb-gauss-bonnet-region for $R$, with $2\pi(\chi(R_1) + \chi(R_2))$ on the right. By @thm:ggb-chi-invariant this is $2\pi\chi(R)$.
:::

For example, the unit sphere is a band between two latitudes glued to two caps. The lemma gives $2 = \chi(\text{band}) + 1 + 1$, so a band has $\chi = 0$, as we found in @ex:ggb-region-worked. In the same way, let $P_k$ be the unit sphere with the insides of $k$ disjoint caps removed. Then $S^2$ is $P_k$ glued to $k$ caps, so
$$ \chi(P_k) = 2 - k . $$ {#eq:ggb-holes}

## Handles and the genus

::: definition def:ggb-genus (Handle and genus)
Let $S$ be a compact connected surface. A **handle** of $S$ is a regular region $H \subseteq S$ with two smooth boundary curves, such that a diffeomorphism from a neighbourhood of $H$ onto a neighbourhood of the band $Z = \{ x^2 + y^2 = 1, \ 0 \le z \le 1 \}$ of the cylinder maps $H$ onto $Z$. The surface $S$ has **genus** $g$ if it contains $g$ disjoint handles $H_1, \dots, H_g$ such that $S$ without the insides of the handles is diffeomorphic, in the same sense, to the sphere with $2g$ holes $P_{2g}$.
:::

The sphere has genus $0$, with no handles. The torus of revolution has genus $1$: its inner half $\cos v \le 0$ is a handle, and its outer half $\cos v \ge 0$ is a band, which is diffeomorphic to $P_2$. A cube with a square hole bored through it, with its edges rounded off, has genus $1$. A set that is not a compact surface has no genus in this sense. Two spheres that touch at one point do not form a surface, since no neighbourhood of the point of contact is the graph of a function over a plane.

For each $g \ge 1$ there is a surface $\Sigma_g$ of genus $g$ in $\mathbb{R}^3$. Take $g$ tori of revolution with their centres on the $x$-axis, each one so close to the next that they overlap, and round off the edges where they meet. @fig:ggb-genus shows these surfaces for $g = 0, 1, 2, 3$. The inner wall of each hole is a handle, and the rest is a sphere with $2g$ holes.

::: figure fig:ggb-genus {fig=g3-ggb-genus width=1.0}
Closed surfaces of genus $0$, $1$, $2$ and $3$. The darker band on the inner wall of each hole is a handle. Without the handles, each surface is a sphere with $2g$ holes. Under each surface is its Euler characteristic $2 - 2g$ and its total curvature $4\pi(1 - g)$.
:::

::: proposition prop:ggb-genus-chi (Genus and Euler characteristic)
A compact connected surface of genus $g$ has $\chi(S) = 2 - 2g$. So its genus is determined by $S$, and
$$ \iint_S K\,dA = 4\pi(1 - g) . $$ {#eq:ggb-genus-total}
:::

::: proof
Each handle $H_i$ has $\chi(H_i) = \chi(Z) = 0$, by @thm:ggb-chi-invariant and item 4 of @ex:ggb-chi-values. The rest $P$ of $S$ has $\chi(P) = \chi(P_{2g}) = 2 - 2g$, by @thm:ggb-chi-invariant and @eq:ggb-holes. Glue the handles to $P$ one at a time. Each handle meets the rest along its two boundary curves, which are smooth. By @lem:ggb-gluing each step adds $0$, so $\chi(S) = 2 - 2g$. Then $g = (2 - \chi(S))/2$ depends only on $S$, and @thm:ggb-gauss-bonnet gives @eq:ggb-genus-total.
:::

The counts of the voxel surfaces in @sec:ggb-discrete show the same law for meshes. A count of triangles shows why a handle costs $2$. Remove two triangles that do not touch from a triangulated surface, and join their boundaries by a tube made of six triangles, as on the side of a prism. The tube adds no vertices, it adds $3$ edges along the tube and $3$ diagonals, and it adds $6$ triangles while $2$ triangles go. So $V - E + F$ changes by $0 - 6 + 4 = -2$.

## The classification

Is every compact surface a sphere with handles? Yes, and this statement is the **classification of compact surfaces**. It was found in the nineteenth century, by Möbius [@mobius1863] among others, and its first complete proofs use the triangulations of Radó. We state it, and the proof is in Volume G5.

::: theorem thm:ggb-classification (Classification of compact surfaces)
Every compact connected surface in $\mathbb{R}^3$ has a genus $g \ge 0$. Two compact connected surfaces in $\mathbb{R}^3$ are diffeomorphic if and only if they have the same genus, and so if and only if they have the same Euler characteristic.
:::

A compact surface in $\mathbb{R}^3$ is orientable [@samelson1969], so the orientation that this chapter assumes is no restriction for them. The theorem with @prop:ggb-genus-chi says that $\chi(S)$ takes only the values $2, 0, -2, -4, \dots$, and that this one number decides the shape of $S$ up to diffeomorphism.

::: proposition prop:ggb-positive-sphere (Positive curvature gives a sphere)
A compact connected surface with $K > 0$ everywhere is diffeomorphic to the sphere.
:::

::: proof
The total curvature is positive, so $\chi(S) > 0$ by @thm:ggb-gauss-bonnet. By @thm:ggb-classification $S$ has a genus $g$, and $2 - 2g > 0$ by @prop:ggb-genus-chi. So $g = 0$, and by @def:ggb-genus the surface $S$ is diffeomorphic to $P_0 = S^2$.
:::

## Closed geodesics on a surface with positive curvature

On the torus of revolution two meridians $u = u_1$ and $u = u_2$ are closed geodesics that do not meet. On the unit sphere two great circles always meet. The next proposition says that the sphere is typical for $K > 0$.

::: proposition prop:ggb-closed-geodesics-meet (Closed geodesics meet when K > 0)
Let $S$ be a compact connected surface with $K > 0$. Then any two simple closed geodesics of $S$ meet.
:::

::: proof
First let $\boldsymbol{\gamma}$ be one simple closed geodesic. By @prop:ggb-positive-sphere there is a diffeomorphism $\psi$ from $S$ onto $S^2$. Choose a point $\mathbf{q}$ of $S^2$ that is not on $\psi(\boldsymbol{\gamma})$. The stereographic projection from $\mathbf{q}$ maps $S^2 \setminus \{\mathbf{q}\}$ onto the plane (@prop:rsf-stereographic), and it maps $\psi(\boldsymbol{\gamma})$ onto a simple closed curve. By the [[jordan-curve-theorem|Jordan curve theorem]] (@thm:jordan-curve) the plane without this curve has two connected parts, the inside and the outside, and the curve is the boundary of each. So $S$ without $\boldsymbol{\gamma}$ has two connected parts, one of them with the point $\psi^{-1}(\mathbf{q})$, and their closures $R_1$ and $R_2$ are regular regions with the single boundary curve $\boldsymbol{\gamma}$. On $\boldsymbol{\gamma}$ we have $\kappa_g = 0$ and no exterior angles, so @thm:ggb-gauss-bonnet-region gives $\iint_{R_i} K\,dA = 2\pi\chi(R_i)$. Both integrals are positive, so $\chi(R_1) \ge 1$ and $\chi(R_2) \ge 1$. Their sum is $\frac{1}{2\pi}\iint_S K\,dA = \chi(S) = 2$. So
$$ \iint_{R_1} K\,dA = \iint_{R_2} K\,dA = 2\pi . $$ {#eq:ggb-half-curvature}
Each simple closed geodesic cuts $S$ into two regions with the total curvature $2\pi$.

Now suppose that $\boldsymbol{\gamma}$ and $\boldsymbol{\delta}$ are simple closed geodesics that do not meet. Let $Q_1$ and $Q_2$ be the two regions of $\boldsymbol{\delta}$. The connected set $\boldsymbol{\gamma}$ lies in one of the two parts of $S$ without $\boldsymbol{\delta}$. Number them so that $\boldsymbol{\gamma}$ does not meet $Q_1$. Then $Q_1$ is a connected set that does not meet $\boldsymbol{\gamma}$, so it lies in the inside of $R_1$ or of $R_2$, say of $R_1$. The set $Q_1$ is compact and does not meet $\boldsymbol{\gamma}$, so some neighbourhood of $\boldsymbol{\gamma}$ does not meet $Q_1$. This neighbourhood contains points of the inside of $R_1$, since $\boldsymbol{\gamma}$ is the boundary of the inside of $R_1$. So $R_1 \setminus Q_1$ contains a nonempty open set $W$. Since $K > 0$,
$$ \iint_{R_1} K\,dA \ge \iint_{Q_1} K\,dA + \iint_{W} K\,dA > \iint_{Q_1} K\,dA . $$
By @eq:ggb-half-curvature both sides of this inequality are $2\pi$, which is impossible. So $\boldsymbol{\gamma}$ and $\boldsymbol{\delta}$ meet.
:::

::: example ex:ggb-genus-worked (A worked example: curvature of a surface of genus 2)
Let $S$ be a surface of genus $2$, as the third surface of @fig:ggb-genus. Then $\chi(S) = 2 - 4 = -2$, and @thm:ggb-gauss-bonnet gives $\iint_S K\,dA = -4\pi$, whatever the shape of $S$. The surface has points with $K > 0$ (@thm:gcv-compact-elliptic). Let $A \ge 0$ be the integral of $K$ over the part where $K > 0$. Then the integral of $K$ over the part where $K < 0$ is $-4\pi - A$, so it is at most $-4\pi$. In fact $A \ge 4\pi$, as @exr:ggb-genus-two-total explains, and then the part where $K < 0$ has a total of at most $-8\pi$.
:::

::: pitfall pit:ggb-genus-holes
The genus counts handles, not holes in the everyday sense. The region $P_k$ has $k$ holes, but it is not a compact surface, since it has boundary curves, and it has no genus. The surface of a solid cup with one handle has genus $1$: without its handle the cup is a sphere with two holes, and the handle closes them up.
:::

::: check chk:ggb-genus
1. A compact surface has $\iint K\,dA = -12\pi$. What is its genus?
2. Use @lem:ggb-gluing to find $\chi$ of the unit sphere without the insides of three disjoint caps.
3. Two meridians of the torus do not meet. Why does this not contradict @prop:ggb-closed-geodesics-meet?
:::
