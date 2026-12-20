---
title: O(3) and the Lorentz group
---

G2 studied three planes through their groups of isometries, the program of a Klein geometry (@def:erl-klein-geometry). Two of those groups are matrix groups of this chapter. This section reads them as Lie groups and compares their Lie algebras.

## The sphere and the hyperbolic plane {#sec:lgp-link-g2-groups link=G2}

By @thm:sph-isometries the isometries of the sphere $S^2$ are the maps $x \mapsto Ax$ with $A \in O(3)$. By @thm:hyb-isometries the isometries of the hyperbolic plane $\mathbf{H}^2$ are the maps $x \mapsto Ax$ with $A \in O^+(2, 1)$, the Lorentz matrices that keep the upper sheet. Both groups are closed subgroups of $\mathrm{GL}_3(\mathbb{R})$, and by @prop:lgp-dimensions both have dimension $3$. Each acts transitively, and by @thm:lgp-homogeneous and @sec:lgp-actions,
$$ S^2 = O(3)/O(2) , \qquad \mathbf{H}^2 = O^+(2, 1)/O(2) , $$
with the same stabilizer $O(2)$ of the point $e_3$ in both. The two planes differ in the groups and not in the stabilizers.

Euclidean geometry fits the same pattern. The isometries of $\mathbb{R}^2$ form the group $\mathrm{E}(2)$ of the maps $x \mapsto Qx + b$, a Lie group of dimension $3$, and $\mathbb{R}^2 = \mathrm{E}(2)/O(2)$. G2 called these the three planes of constant curvature, and each one is a homogeneous space of a $3$-dimensional Lie group with the stabilizer $O(2)$.

## Two Lie algebras {#sec:lgp-link-g2-algebras link=G2}

The Lie algebra of $O(3)$ is $\mathfrak{so}(3)$, with the basis $A_1, A_2, A_3$ and the brackets @eq:lgp-so3-brackets. The group $O^+(2, 1)$ is cut out by $A^{\mathsf{T}} J A = J$ with $J = \operatorname{diag}(1, 1, -1)$. Differentiating along a curve $A(t)$ with $A(0) = I$ gives its Lie algebra
$$ \mathfrak{so}(2, 1) = \{ X : X^{\mathsf{T}} J + J X = 0 \} . $$
A basis is the rotation $R$ in the $xy$-plane and the two boosts $K_1$ and $K_2$, the derivatives at $0$ of the boosts in the $xz$-plane and the $yz$-plane:
$$ R = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} , \quad K_1 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 1 & 0 & 0 \end{pmatrix} , \quad K_2 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} . $$
The commutators are
$$ [R, K_1] = K_2 , \qquad [R, K_2] = -K_1 , \qquad [K_1, K_2] = -R . $$ {#eq:lgp-so21-brackets}
Compare $\mathfrak{so}(3)$: with $A_3$ in the role of $R$, $[A_3, A_1] = A_2$ and $[A_3, A_2] = -A_1$ match the first two brackets, while $[A_1, A_2] = +A_3$ has the opposite sign of the third. The sign is the sign of the curvature. Two motions that move $e_3$ in perpendicular directions have a rotation about $e_3$ as their bracket, turning one way on the sphere and the other way on $\mathbf{H}^2$.

The two algebras are not isomorphic. In $\mathfrak{so}(3)$ each $\operatorname{ad} X = [X, \cdot]$ with $X \ne 0$ has the eigenvalues $0$ and $\pm i\lVert \mathbf{x} \rVert$, by the cross product. In $\mathfrak{so}(2, 1)$, $\operatorname{ad} K_1$ maps $R \mapsto -K_2$, $K_2 \mapsto -R$ and $K_1 \mapsto 0$, so it has the eigenvalue $1$ on $R - K_2$ and the eigenvalue $-1$ on $R + K_2$. An isomorphism would carry $K_1$ to an element with real nonzero eigenvalues. So the Lie algebra already tells the sphere from the hyperbolic plane. The algebra $\mathfrak{so}(2, 1)$ is isomorphic to $\mathfrak{sl}(2, \mathbb{R})$ of @eq:lgp-sl2-brackets: the map $H \mapsto 2K_1$, $E \mapsto K_2 - R$, $F \mapsto K_2 + R$ preserves the brackets (@chk:lgp-link-g2).

## The Möbius group {#sec:lgp-link-g2-mobius link=G2}

By @thm:pdh-half-plane-isometries the orientation-preserving isometries of the upper half-plane are the Möbius maps $z \mapsto \frac{az + b}{cz + d}$ with real coefficients and $ad - bc = 1$. The matrices $g$ and $-g$ give the same map, so this group is $PSL(2, \mathbb{R}) = SL(2, \mathbb{R})/\{\pm I\}$, a Lie group of dimension $3$ with the Lie algebra $\mathfrak{sl}(2, \mathbb{R})$. It is isomorphic to the identity component of $O^+(2, 1)$, a hyperbolic version of @thm:lgp-su2-so3 with $\{\pm I\}$ again as the kernel. The affine group of @sec:lgp-lie-groups is the subgroup of the matrices with $c = 0$ and $a > 0$, which act by $z \mapsto a^2 z + ab$, and by @sec:lgp-actions it acts transitively on $\mathbf{H}^2$ with trivial stabilizers.

G12 continues with the structure of Lie groups: the classification of the compact ones by their Lie algebras, their representations, and the invariant metrics that make them Riemannian manifolds. The three model planes of G2 return there as the simplest symmetric spaces.

::: check chk:lgp-link-g2
1. Verify $[R, K_1] = K_2$ and $[K_1, K_2] = -R$ in @eq:lgp-so21-brackets.
2. Check that $H \mapsto 2K_1$, $E \mapsto K_2 - R$, $F \mapsto K_2 + R$ carries $[E, F] = H$ to a true bracket in $\mathfrak{so}(2, 1)$.
3. Which matrices of $O(3)$ give the isometries of $S^2$ that fix $e_3$? Which of them reverse the orientation of $S^2$?
:::
