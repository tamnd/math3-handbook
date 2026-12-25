---
title: Bundles over the 4-sphere
---

The great circles of the form $\{(e^{i\theta}z_1, e^{i\theta}z_2)\}$ fill $S^3$, and the space of these circles is $S^2$. This is the Hopf map $S^3 \to S^2$. With quaternions in the place of the complex numbers we get a map $S^7 \to S^4$ whose fibres are 3-spheres. Milnor's manifolds are other bundles with the same fibre and the same base.

## Quaternions as gluing maps

We write $\mathbb{H}$ for the quaternions of @eq:lgp-hamilton, $S^3$ for the group of the [[unit-quaternion-group|unit quaternions]] and $\bar{x}$ for the conjugate of $x$. The product is associative and not commutative, and $|xy| = |x||y|$. For $x \neq 0$ the inverse is $x^{-1} = \bar{x}/|x|^2$. The real part satisfies $\operatorname{Re}(xy) = \operatorname{Re}(yx)$. So $\operatorname{Re}(xyx^{-1}) = \operatorname{Re}(y)$.

The sphere $S^4$ consists of two copies of $\mathbb{H} = \mathbb{R}^4$, with the coordinates $u$ and $u'$. For $u \neq 0$ they are glued by $u' = u/|u|^2$. For integers $h$ and $j$ let
$$ (u, v) \sim (u', v') = \left( \frac{u}{|u|^2} , \ \frac{u^h v u^j}{|u|^{h+j}} \right) \qquad (u \neq 0) . $$ {#eq:exot-gluing}
Powers of $u$ stand on both sides of $v$. This is the source of all examples: the order matters.

::: definition def:exot-milnor-bundle (Milnor's sphere bundles) {lean="none: Mathlib has fibre bundles from cocycles but not these bundles over the 4-sphere"}
Let $h$ and $j$ be integers. Glue two copies of $\mathbb{H} \times \mathbb{H}$ by @eq:exot-gluing. The result is a vector bundle $E_{h,j} \to S^4$ of rank $4$. Its *disc bundle* $W_{h,j}$ is the set of all vectors with $|v| \leq 1$. The boundary
$$ M_{h,j} = \partial W_{h,j} = \{ |v| = 1 \} $$ {#eq:exot-milnor-manifold}
is **Milnor's sphere bundle** with the numbers $h$ and $j$.
:::

We have to check four things.

*It is a vector bundle.* For $u \neq 0$ the map $v \mapsto u^hvu^j/|u|^{h+j}$ is linear, it is invertible, and it depends smoothly on $u$. There are only two charts, so the cocycle condition is empty, and @thm:vbd-cocycle gives the bundle. In particular $E_{h,j}$ is a Hausdorff space.

*The norm is well defined.* Since $|v'| = |v|$, the function $|v|^2$ is smooth on $E_{h,j}$. The number $1$ is a regular value. So $W_{h,j}$ is an 8-manifold with the boundary $M_{h,j}$.

*It is compact.* $W_{h,j}$ is the union of the two compact sets $|u| \leq 1$ and $|u'| \leq 1$.

*It is orientable.* For unit quaternions $a$ and $b$ the map $v \mapsto avb$ of $\mathbb{R}^4$ has a determinant $\pm 1$. This sign is a continuous function on the connected space $S^3 \times S^3$, and for $a = b = 1$ it is $1$. So the fibres have one orientation in both charts. The base $S^4$ is orientable, and so is the manifold $E_{h,j}$.

@fig:exot-bundle shows the two halves of $M_{h,j}$. For $h + j = 0$ we met the manifold in Section 6.7. In this chapter the important case is $h + j = 1$.

::: figure fig:exot-bundle {fig=g9-exot-bundle width=1.0}
The manifold $M_{h,j}$ from two pieces $D^4 \times S^3$. Each disc $D^4$ is one half of $S^4$. Over the point $u$ of the common boundary the fibre of the first half is glued to the fibre of the second half by $v \mapsto u^hvu^j$. In the picture the base and the fibre both have the dimension $1$, in the place of $4$ and $3$.
:::

*Orientations.* We do not fix one orientation of $M_{h,j}$ now. If $M$ is a boundary of an oriented manifold $W$, then $M$ has the boundary orientation, and $-W$ has the boundary $-M$. In @sec:exot-invariant we choose the orientation of $W_{h,j}$ by its signature.

## The example with the name of Hopf

::: example ex:exot-hopf ($M_{1,0}$ is $S^7$)
Let $S^7$ be the set of all $(a, b) \in \mathbb{H}^2$ with $|a|^2 + |b|^2 = 1$. Where $b \neq 0$, let $u = ab^{-1}$ and $v = b/|b|$. Where $a \neq 0$, let $u' = \overline{ba^{-1}}$ and $v' = a/|a|$. If both are different from $0$, then $u^{-1} = ba^{-1}$. So
$$ u' = \overline{u^{-1}} = \frac{u}{|u|^2} , \qquad v' = \frac{a}{|a|} = \frac{ab^{-1}}{|ab^{-1}|} \cdot \frac{b}{|b|} = \frac{uv}{|u|} . $$
This is @eq:exot-gluing for $h = 1$ and $j = 0$. So we have a map $S^7 \to M_{1,0}$. It is a diffeomorphism, since both pieces have a smooth inverse:
$$ (u, v) \mapsto \frac{(uv, \, v)}{\sqrt{1 + |u|^2}} , \qquad (u', v') \mapsto \frac{(v', \, \overline{u'}v')}{\sqrt{1 + |u'|^2}} . $$ {#eq:exot-hopf-inverse}
The projection $(a, b) \mapsto ab^{-1}$ to $S^4 = \mathbb{H} \cup \{\infty\}$ is the Hopf map of the quaternions. Two points have the same image exactly if they differ by a factor from the right, $(aq, bq)$ with $q \in S^3$. So each fibre is a 3-sphere.

*The vector bundle.* The set of all $(a\lambda, b\lambda)$ with $\lambda \in \mathbb{H}$ is a quaternionic line in $\mathbb{H}^2$. Each such line is a real vector space of dimension $4$, and $S^4$ is the space of all lines. The same formulas, with $v = |(a, b)|\, b/|b|$ and $v' = |(a, b)|\, a/|a|$, show that $E_{1,0}$ is the tautological bundle: the fibre over a point is the line itself.
:::

## Homology

Which of the manifolds $M_{h,j}$ have the homology of $S^7$? For this we need the degree of a power map.

::: lemma lem:exot-degree (Degrees of products) {lean="none: Mathlib has no degree of maps between spheres"}
Let $f, g \colon S^3 \to S^3$ be continuous, and let $fg$ be the product $u \mapsto f(u)g(u)$ of unit quaternions. Then $\deg(fg) = \deg f + \deg g$. For each integer $m$ the map $u \mapsto u^m$ has the degree $m$.
:::

::: proof
By @thm:cup-kunneth and @thm:coh-uct the group $H_3(S^3 \times S^3)$ is $\mathbb{Z}^2$. The two projections $\mathrm{pr}_1$ and $\mathrm{pr}_2$ to $S^3$ give the coordinates of a class. Let $\alpha$ and $\beta$ be the classes of $S^3 \times 1$ and $1 \times S^3$. Then $\alpha$ has the coordinates $(1, 0)$ and $\beta$ has $(0, 1)$, so they are a basis. The map $(f, g) \colon S^3 \to S^3 \times S^3$ sends $[S^3]$ to $\deg f \cdot \alpha + \deg g \cdot \beta$. The multiplication $S^3 \times S^3 \to S^3$ is the identity on $S^3 \times 1$ and on $1 \times S^3$. So it sends $\alpha$ and $\beta$ to $[S^3]$. The product $fg$ is the composition of the two maps, and this proves the formula.

The identity has the degree $1$. By induction $u^m$ has the degree $m$ for $m \geq 1$. For $m = 0$ the map is constant. For negative exponents use $u^m \cdot u^{-m} = 1$. The right side has the degree $0$, so $u^{-m}$ has the degree $-m$.
:::

::: proposition prop:exot-homology-sphere (The homology of $M_{h,j}$) {lean="none: Mathlib has no computation of the homology of a sphere bundle"}
$M_{h,j}$ is a closed simply connected 7-manifold with
$$ H_3(M_{h,j}) \cong \mathbb{Z}/(h + j) , \qquad H_4(M_{h,j}) \cong \begin{cases} \mathbb{Z} & \text{for } h + j = 0 , \\ 0 & \text{otherwise} , \end{cases} $$ {#eq:exot-homology}
$H_0 \cong H_7 \cong \mathbb{Z}$ and no other homology. So $M_{h,j}$ is a [[homotopy-sphere|homotopy sphere]] exactly if $h + j = \pm 1$.
:::

::: proof
Let $A$ be the part $|u| \leq 1$ of $M = M_{h,j}$ and $A'$ the part $|u'| \leq 1$. Both are $D^4 \times S^3$, and $A \cap A'$ is $S^3 \times S^3$ with the coordinates $(u, v)$. In slightly larger open sets these three are deformation retracts.

*The fundamental group.* $A$ and $A'$ are simply connected, and $A \cap A'$ is path connected. By @thm:svk-van-kampen $M$ is simply connected.

*The degrees 3 and 4.* Use the sequence of @thm:exc-mayer-vietoris. It contains
$$ 0 \to H_4(M) \to H_3(A \cap A') \xrightarrow{\ \Phi\ } H_3(A) \oplus H_3(A') \to H_3(M) \to 0 . $$
Take the basis $\alpha$, $\beta$ of $H_3(S^3 \times S^3)$ as above. The coordinate $v$ gives $H_3(A) \cong \mathbb{Z}$, and it sends $\alpha$ to $0$ and $\beta$ to $1$. The coordinate $v' = u^hvu^j$ gives $H_3(A') \cong \mathbb{Z}$. On $S^3 \times 1$ it is the map $u \mapsto u^{h+j}$, of degree $h + j$ by @lem:exot-degree. On $1 \times S^3$ it is the identity. So up to the sign of one row
$$ \Phi = \begin{pmatrix} 0 & 1 \\ h + j & 1 \end{pmatrix} , \qquad \det \Phi = -(h + j) . $$ {#eq:exot-mv-matrix}
The cokernel is $\mathbb{Z}/(h+j)$. The kernel is $0$ for $h + j \neq 0$, and otherwise it is generated by $\alpha$.

*The other degrees.* The groups of $A \cap A'$ are $0$ in the degrees $1$, $2$, $4$ and $5$, and those of $A$ and $A'$ in all degrees except $0$ and $3$. So $H_k(M) = 0$ for $k = 1, 2, 5, 6$, and $H_7(M) \cong H_6(S^3 \times S^3) \cong \mathbb{Z}$.
:::

The number $h + j$ is up to the sign the [[euler-number-of-bundle|Euler number]] of $E_{h,j}$. You prove this in @exr:exot-euler-number with a section that has only isolated zeros. For the homology we do not need it.

From now on $h + j = 1$, and we write
$$ k = h - j = 2h - 1 , \qquad h = \frac{1 + k}{2} , \qquad j = \frac{1 - k}{2} . $$ {#eq:exot-k}
So $k$ is an odd integer, and each odd integer occurs. The case $h + j = -1$ gives no new manifolds, by @exr:exot-mirror-bundle.

::: check chk:exot-bundles
1. Write down @eq:exot-gluing for $M_{0,1}$ and find a diffeomorphism from $M_{0,1}$ to $S^7$.
2. For which $h$ and $j$ is $H_3(M_{h,j})$ a group with two elements?
3. Where does the proof of @prop:exot-homology-sphere use that $u$ and $v$ have norm $1$?
4. Suppose that quaternions were commutative. Why would there be only one bundle for each value of $h + j$?
:::
