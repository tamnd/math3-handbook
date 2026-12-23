---
title: Which maps come from the algebra?
---

Let $\rho \colon SU(2) \to SO(3)$ be the covering of @thm:lgp-su2-so3. We write the elements of $SU(2)$ as unit quaternions $q$, and $\rho(q)$ is the rotation $v \mapsto qv\bar q$ of the space of the imaginary quaternions. The differential $d\rho_1 \colon \mathfrak{su}(2) \to \mathfrak{so}(3)$ is an isomorphism. So the inverse
$$ \varphi = (d\rho_1)^{-1} \colon \mathfrak{so}(3) \to \mathfrak{su}(2) $$
is a homomorphism of Lie algebras too. The map $d\rho_1$ comes from a homomorphism of groups. Does $\varphi$?

::: example ex:lcor-no-inverse (An isomorphism that no homomorphism gives)
Suppose that $F \colon SO(3) \to SU(2)$ is a homomorphism of Lie groups with $dF_I = \varphi$. Then $F \circ \rho$ is a homomorphism from $SU(2)$ to itself, and its differential at $1$ is $\varphi \circ d\rho_1$, the identity. The identity of $SU(2)$ has the same differential. Since $SU(2)$ is connected, @thm:lgp-homomorphism gives $F \circ \rho = \mathrm{id}$. But $\rho(-1) = I = \rho(1)$, so $F(\rho(-1)) = F(\rho(1))$. This says $-1 = 1$, which is false. So there is no such $F$.
:::

To see what goes wrong, try to build $F$. A homomorphism with the differential $\varphi$ must take $\exp X$ to $\exp \varphi(X)$. The turn by the angle $\theta$ about the axis $\mathbf{n}$ then goes to the quaternion $\cos(\theta/2) + \sin(\theta/2)\mathbf{n}$. For small angles this is a good rule. Follow it along the path of the turns about one axis from $0$ to $2\pi$. The path of the rotations comes back to $I$, and the path of the quaternions ends at $-1$. So the rule gives two values at $I$.

The problem is a loop. If the loop of the turns could be shrunk to a point in $SO(3)$, then the end point in $SU(2)$ would move continuously during the shrinking. It would stay in the set $\rho^{-1}(I) = \{1, -1\}$, so it would not move at all, and for the constant loop it is $1$. Since it is $-1$, the loop cannot be shrunk.

We will prove that loops are the only problem. The table gives the main results of this chapter. In it, $\mathfrak{g}$ and $\mathfrak{h}$ are the Lie algebras of $G$ and $H$.

| Algebra | Group | Where |
| --- | --- | --- |
| a subalgebra of $\mathfrak{g}$ | exactly one connected Lie subgroup of $G$ | @thm:lcor-subgroup |
| a homomorphism $\mathfrak{g} \to \mathfrak{h}$ | exactly one homomorphism $G \to H$, if $G$ is simply connected | @thm:lcor-integrate |
| a real Lie algebra of finite dimension | exactly one simply connected Lie group, up to isomorphism | @thm:lcor-lie-third |
| the same algebra | the quotients of this group by its discrete central subgroups | @cor:lcor-equivalence |

These results together are the **Lie correspondence**. A space is [[simply-connected-space|simply connected]] when it is path-connected and each loop in it can be shrunk to a point (@def:fgrp-simply-connected). So a simply connected group is always connected.

We use two facts again and again. A homomorphism $F$ of Lie groups satisfies $F(\exp X) = \exp dF_e(X)$. Two homomorphisms from a **connected** group with the same differential at $e$ are equal. Both are parts of @thm:lgp-homomorphism.

::: check chk:lcor-opening
1. Let $\gamma(\theta)$ be the turn by $\theta$ about the axis $\mathbf{n}$, for $0 \le \theta \le 6\pi$. Where does the path of the quaternions over it end, if it starts at $1$?
2. Which homomorphism $SU(2) \to SO(3)$ has the differential $0$?
3. For $c \in \mathbb{R}$, the map $x \mapsto cx$ is a homomorphism of the Lie algebra $\mathbb{R}$. For which $c$ is it the differential of a homomorphism from the circle group $U(1)$ to itself, if we write the algebra of $U(1)$ as $i\mathbb{R}$?
:::
