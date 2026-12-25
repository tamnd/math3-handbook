---
title: The fundamental groups of the compact classical groups
---

The spheres are quotients of $SU(n)$, $Sp(n)$ and $SO(n)$. The exact sequence carries what we know about spheres to the groups, one size after the other.

::: lemma lem:gsub-sphere-maps (Maps of the 2-sphere into spheres) {lean="none: the proof needs smooth approximation of continuous maps, which Mathlib does not have"}
Let $m \ge 3$. Each continuous map $S^2 \to S^m$ is homotopic to a constant map.
:::

::: proof
The map is homotopic to a smooth map $f$ (@prop:pou-approximation, which G4 states without proof). Since $2 < m$, the image $f(S^2)$ has measure zero in $S^m$, by the easy case @prop:pou-mini-sard of [[sard-theorem|Sard's theorem]]. So some point $q \in S^m$ is not in the image. The space $S^m \setminus \{q\}$ is homeomorphic to $\mathbb{R}^m$ by stereographic projection. In $\mathbb{R}^m$ each map is homotopic to a constant map, by $(x, s) \mapsto (1 - s)f(x)$.
:::

::: theorem thm:gsub-pi1-classical (Fundamental groups of the compact classical groups) {lean="none: the proof needs the long exact sequence of a fibration, which Mathlib does not have"}
1. $SU(n)$ and $Sp(n)$ are [[simply-connected-space|simply connected]] for $n \ge 1$.
2. $\pi_1(U(n)) \cong \mathbb{Z}$ for $n \ge 1$, and $\det \colon U(n) \to U(1)$ induces an isomorphism of fundamental groups.
3. $\pi_1(SO(2)) \cong \mathbb{Z}$. For $n \ge 3$, $\pi_1(SO(n)) \cong \mathbb{Z}/2$, and the full turn in one coordinate plane is a loop whose class is not trivial.
:::

::: proof
All these groups are connected (@prop:gliea-connected).

1\. We use induction on $n$. $SU(1)$ is a point, and $Sp(1) = SU(2)$ is the sphere $S^3$, which is simply connected (@prop:fgrp-sphere). Let $n \ge 2$. In the sequence of $SU(n)/SU(n - 1) \cong S^{2n-1}$,
$$ \pi_1(SU(n - 1)) \to \pi_1(SU(n)) \to \pi_1(S^{2n-1}) , $$
the first group is trivial by induction. The last is trivial because $2n - 1 \ge 3$. By exactness the middle group is trivial. For $Sp(n)/Sp(n - 1) \cong S^{4n-1}$ the argument is the same.

2\. By @exr:gliea-un-quotient the map $B \mapsto (B D(\det B)^{-1}, \det B)$ with $D(z) = \operatorname{diag}(z, 1, \dots, 1)$ is a diffeomorphism $U(n) \to SU(n) \times U(1)$. By @prop:fgrp-product and part 1, the second component $\det$ induces an isomorphism onto $\pi_1(U(1)) \cong \mathbb{Z}$ (@thm:fgrp-circle).

3\. $SO(2)$ is a circle. For $SO(3)$ the claim is @prop:covr-so3. Let $n \ge 4$ and $SO(n)/SO(n - 1) \cong S^{n-1}$, with $n - 1 \ge 3$. Since $\pi_1(S^{n-1})$ is trivial, $i_* \colon \pi_1(SO(n - 1)) \to \pi_1(SO(n))$ is onto. By @lem:gsub-sphere-maps and @thm:gsub-exact-sequence it is injective. So $i_*$ is an isomorphism for each $n \ge 4$. It takes the full turn in a coordinate plane of $\mathbb{R}^{n-1}$ to the full turn in the same plane of $\mathbb{R}^n$. For a different plane of $\mathbb{R}^n$, conjugate by a path in $SO(n)$ from $I$ to a matrix that takes one oriented plane to the other. This is a homotopy of loops at $I$.
:::

@fig:gsub-chain shows the steps for $SO(n)$. The first step is different, by @ex:gsub-sequence-so3.

::: figure fig:gsub-chain {fig=g12-gsub-chain width=1.0}
The chain $SO(3) \subset SO(4) \subset SO(5)$. Each group acts on a sphere, and the group before it is the stabilizer of a point. The spheres $S^3$ and $S^4$ are simply connected, and maps of $S^2$ into them are homotopic to constant maps. So the inclusions do not change $\pi_1$. The first step $SO(2) \subset SO(3)$ has the sphere $S^2$, and there $\mathbb{Z}$ becomes $\mathbb{Z}/2$.
:::

Chapter 4 constructs the simply connected group over $SO(n)$ as a covering with two sheets.

::: check chk:gsub-pi1
1. Which step of the proof of part 3 fails for $n = 3$?
2. Find $\pi_1(U(2) \times SO(5))$.
3. Show that $V_2(\mathbb{C}^3)$ is simply connected.
:::
