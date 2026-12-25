---
title: Spin groups and groups of low dimension
---

By @thm:gsub-pi1-classical the group $\pi_1(SO(n))$ has two elements for $n \ge 3$. So the universal covering of $SO(n)$ has two sheets.

::: definition def:lcor-spin (The spin group) {lean="none: Mathlib has the spin group from the Clifford algebra, but not as the universal covering group"}
Let $n \ge 3$. The **spin group** $\mathrm{Spin}(n)$ is the universal covering group of $SO(n)$.
:::

It is compact, since $SO(n)$ is a union of finitely many compact evenly covered sets, and the preimage of each of them consists of two copies of it. Its dimension is $n(n - 1)/2$, and it is unique up to isomorphism over $SO(n)$. The kernel of $\mathrm{Spin}(n) \to SO(n)$ is a central subgroup with two elements. For $n \le 6$ the spin group is a classical group of Chapter 1, or for $n = 4$ a product of two.

::: theorem thm:lcor-low-rank (Coverings in low dimension) {lean="none: the proof is long and is left to a later pass"}
The following maps are homomorphisms of Lie groups onto the group on the right, and each kernel has two elements.

1. $SU(2) \to SO(3)$, where $q$ acts on the imaginary quaternions by $v \mapsto qv\bar q$.
2. $SU(2) \times SU(2) \to SO(4)$, where $(p, q)$ acts on the quaternions by $x \mapsto px\bar q$.
3. $Sp(2) \to SO(5)$, where $A$ acts by $X \mapsto AXA^*$ on the quaternionic $2 \times 2$ matrices with $X^* = X$ and trace $0$.
4. $SU(4) \to SO(6)$, where $A$ acts by $S \mapsto ASA^T$ on a real space of skew-symmetric complex $4 \times 4$ matrices.
5. $SL(2, \mathbb{C}) \to SO(1, 3)_0$, where $A$ acts by $X \mapsto AXA^*$ on the complex $2 \times 2$ matrices with $X^* = X$.
6. $SL(2, \mathbb{R}) \to SO(1, 2)_0$, where $A$ acts by $X \mapsto AXA^T$ on the real symmetric $2 \times 2$ matrices.

The maps 1 to 5 are the universal coverings. So $\mathrm{Spin}(3) \cong SU(2)$, $\mathrm{Spin}(4) \cong SU(2) \times SU(2)$, $\mathrm{Spin}(5) \cong Sp(2)$ and $\mathrm{Spin}(6) \cong SU(4)$.
:::

All six proofs have the same form. We find a real vector space with a quadratic form that the group keeps. This gives a homomorphism into an orthogonal group. The first group is connected, so the image lies in the identity component. If the kernel is discrete, then the differential is one to one (@prop:gliea-constant-rank). If the dimensions are equal too, the differential is bijective, and @lem:lcor-covering-hom shows that the map is a covering. @fig:lcor-low-rank lists the six maps.

::: figure fig:lcor-low-rank {fig=g12-lcor-low-rank width=1.0}
The coverings of @thm:lcor-low-rank. Each arrow has two sheets, and the two groups in a row have the same dimension. The fundamental group of the group on the left is on the right: it is trivial except in the last row.
:::

::: proof
*Part 1* is @thm:lgp-su2-so3, and $SU(2)$ is simply connected as the sphere $S^3$.

*Part 2.* For unit quaternions $p$ and $q$ we have $|px\bar q| = |x|$. So $(p, q)$ goes to an element of $O(4)$, and to $SO(4)$ since the source is connected. If $px\bar q = x$ for all $x$, then $x = 1$ gives $p = q$, and then $p$ commutes with all quaternions. So $p$ is real, and the kernel is $\{(1, 1), (-1, -1)\}$. Both dimensions are $6$.

*Part 3.* The matrices are
$$ X = \begin{pmatrix} t & u \\ \bar u & -t \end{pmatrix} , \quad t \in \mathbb{R}, \; u \in \mathbb{H} , \qquad X^2 = (t^2 + |u|^2)I . $$ {#eq:lcor-spin5}
They form a real space $V$ of dimension $5$, with the norm $|X|^2 = t^2 + |u|^2$. Let $A \in Sp(2)$, so $A^* = A^{-1}$, and let $X' = AXA^*$. Then $(X')^* = X'$, so its diagonal entries are real. For quaternions $a$ and $b$ the real parts of $ab$ and $ba$ are equal, so $\operatorname{Re} \operatorname{tr}(MN) = \operatorname{Re} \operatorname{tr}(NM)$ for quaternionic matrices. Hence $\operatorname{tr} X' = \operatorname{Re} \operatorname{tr}(AXA^{-1}) = \operatorname{Re} \operatorname{tr} X = 0$, and $X' \in V$. From $(X')^2 = AX^2A^{-1} = |X|^2I$ we get $|X'| = |X|$. So $Sp(2)$, which is connected, maps to $SO(5)$.

Let $A$ be in the kernel. Then $AX = XA$ for all $X \in V$. For $t = 1$ and $u = 0$ this makes $A$ diagonal with entries $a$ and $b$. For $t = 0$ it says $au = ub$ for all $u$. With $u = 1$ we get $a = b$, so $a$ commutes with all quaternions and is real. Since $|a| = 1$, the kernel is $\{I, -I\}$. Both dimensions are $10$ (@prop:gliea-classical-dimensions), and $Sp(2)$ is simply connected by @thm:gsub-pi1-classical.

*Part 4.* Let $E$ be the complex space of the skew-symmetric complex $4 \times 4$ matrices $S$, of dimension $6$. It has the coordinates $s_{ij}$ with $i < j$. For $S \in E$ let $S' \in E$ be the matrix with
$$ s'_{12} = s_{34} , \; s'_{13} = -s_{24} , \; s'_{14} = s_{23} , \; s'_{23} = s_{14} , \; s'_{24} = -s_{13} , \; s'_{34} = s_{12} . $$ {#eq:lcor-dual}
Let $\operatorname{Pf}(S) = s_{12}s_{34} - s_{13}s_{24} + s_{14}s_{23}$ be the Pfaffian of $S$. A direct multiplication gives $SS' = -\operatorname{Pf}(S)I$, and $\det S = \operatorname{Pf}(S)^2$. We claim that for $A \in SU(4)$
$$ (ASA^T)' = \bar A S' A^* . $$ {#eq:lcor-dual-rule}
Let $\det S \ne 0$ first. Then $\operatorname{Pf}(ASA^T)^2 = \det(ASA^T) = \det S = \operatorname{Pf}(S)^2$. So the continuous function $A \mapsto \operatorname{Pf}(ASA^T)$ takes at most two values on the connected group $SU(4)$. It is constant, and its value is the one at $I$, which is $\operatorname{Pf}(S)$. Now $S' = -\operatorname{Pf}(S)S^{-1}$, and
$$ (ASA^T)' = -\operatorname{Pf}(S)(ASA^T)^{-1} = (A^T)^{-1}S'A^{-1} = \bar AS'A^* . $$
Both sides of @eq:lcor-dual-rule are linear in $S$, and the matrices with $\det S \ne 0$ are dense in $E$. So the rule holds for all $S$.

Let $V = \{ S \in E : S' = \bar S \}$. For $S \in V$ the rule gives $(ASA^T)' = \bar A\bar SA^* = \overline{ASA^T}$, so $SU(4)$ maps $V$ to itself. An element of $V$ is given by the three complex numbers $s_{12}, s_{13}, s_{14}$, because $s_{34} = \bar s_{12}$, $s_{24} = -\bar s_{13}$ and $s_{23} = \bar s_{14}$. So $V$ is a real space of dimension $6$. For a unitary matrix $A$ the number $\operatorname{tr}(SS^*)$ does not change under $S \mapsto ASA^T$. On $V$ it is $4(|s_{12}|^2 + |s_{13}|^2 + |s_{14}|^2)$. So $SU(4)$ maps to $SO(6)$.

Let $A$ be in the kernel. Then $ASA^T = S$ for $S \in V$, and so for all $S \in V + iV = E$. For $S = uv^T - vu^T$ the columns of $S$ span the plane of the vectors $u$ and $v$, if these are independent. The columns of $ASA^T = (Au)(Av)^T - (Av)(Au)^T$ span the plane of $Au$ and $Av$. So $A$ maps each plane of $\mathbb{C}^4$ to itself. Each line is the intersection of two planes, so $A$ maps each line to itself, and $A = cI$. From $c^2S = S$ we get $c = \pm 1$. Both dimensions are $15$, and $SU(4)$ is simply connected by @thm:gsub-pi1-classical.

*Part 5.* Write a complex matrix with $X^* = X$ as
$$ X = \begin{pmatrix} x_0 + x_3 & x_1 - ix_2 \\ x_1 + ix_2 & x_0 - x_3 \end{pmatrix} , \qquad \det X = x_0^2 - x_1^2 - x_2^2 - x_3^2 . $$ {#eq:lcor-hermitian}
For $\det A = 1$ we have $(AXA^*)^* = AXA^*$ and $\det(AXA^*) = \det X$. The group $SL(2, \mathbb{C})$ is connected, so it maps to $SO(1, 3)_0$. If $A$ is in the kernel, then $X = I$ gives $AA^* = I$, so $AX = XA$ for all $X$ with $X^* = X$. Each complex $2 \times 2$ matrix is $X_1 + iX_2$ with such $X_1$ and $X_2$. So $A = cI$ with $c^2 = 1$. Both real dimensions are $6$. The group $SL(2, \mathbb{C})$ is simply connected, as in @ex:lcor-integrate.

*Part 6.* Take $x_2 = 0$ in @eq:lcor-hermitian and real $A$. The determinant is then a form with one plus sign and two minus signs. The kernel is $\{I, -I\}$: if $AA^T = I$ and $A$ commutes with all real symmetric matrices, then it commutes with $\operatorname{diag}(1, -1)$, so it is diagonal, and with $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, so it is $cI$. Both dimensions are $3$. By @cor:gsub-components the fundamental group of $SL(2, \mathbb{R})$ is $\mathbb{Z}$, so this covering is not the universal one.
:::

The theorem gives isomorphisms of Lie algebras:
$$ \mathfrak{so}(4) \cong \mathfrak{su}(2) \oplus \mathfrak{su}(2) , \quad \mathfrak{so}(5) \cong \mathfrak{sp}(2) , \quad \mathfrak{so}(6) \cong \mathfrak{su}(4) , \quad \mathfrak{so}(1, 3) \cong \mathfrak{sl}(2, \mathbb{C}) . $$ {#eq:lcor-low-algebras}
In the last one $\mathfrak{sl}(2, \mathbb{C})$ is a real Lie algebra of dimension $6$. So the two series of the matrices that keep a symmetric form and of the quaternionic matrices meet in dimension $10$, as Chapter 1 announced.

## The Lorentz group

In part 5 the points of the light cone $x_0^2 = x_1^2 + x_2^2 + x_3^2$ are the matrices with determinant $0$. @fig:lcor-lorentz shows a boost, which is an element of $SO(1, 3)_0$ that changes only $x_0$ and one more coordinate.

::: figure fig:lcor-lorentz {fig=g12-lcor-lorentz width=1.0}
(a) The light cone in the coordinates $x_1, x_3$ (horizontal) and $x_0$ (up), for $x_2 = 0$. Its points are the matrices with $\det X = 0$. The points above the cone have $\det X > 0$. (b) The boost of rapidity $1$ in the plane of $x_3$ and $x_0$. It stretches one light line by $e$ and the other by $1/e$, and the point $(0, 1)$ moves along the hyperbola $x_0^2 - x_3^2 = 1$.
:::

::: example ex:lcor-boost (The boost of rapidity $1$)
Let $A = \operatorname{diag}(e^{1/2}, e^{-1/2}) \approx \operatorname{diag}(1.6487, 0.6065)$. Then
$$ AXA^* = \begin{pmatrix} e(x_0 + x_3) & x_1 - ix_2 \\ x_1 + ix_2 & e^{-1}(x_0 - x_3) \end{pmatrix} . $$
So $x_1$ and $x_2$ do not change. Half the sum and half the difference of the diagonal entries are
$$ x_0' = \cosh(1) \, x_0 + \sinh(1) \, x_3 , \qquad x_3' = \sinh(1) \, x_0 + \cosh(1) \, x_3 , $$
with $\cosh 1 \approx 1.5431$ and $\sinh 1 \approx 1.1752$. This is the boost of rapidity $1$ along the axis $x_3$. The matrix $-A$ gives the same boost.
:::

::: pitfall pit:lcor-half (Half angles)
The number in $SU(2)$ or $SL(2, \mathbb{C})$ is half of the angle or half of the rapidity. A boost of rapidity $1$ comes from $e^{1/2}$ and not from $e$. If you forget the factor, then the boost is the square of the right one.
:::

::: check chk:lcor-spin
1. Find both elements of $SU(2) \times SU(2)$ over the map $x \mapsto ix\bar i$ of the quaternions. What does this map do to $1$, $i$, $j$ and $k$?
2. Is there an isomorphism from $SO(4)$ to $SU(2) \times SO(3)$?
3. Which $A \in SL(2, \mathbb{C})$ gives the boost of rapidity $2$ along the axis $x_3$?
:::
