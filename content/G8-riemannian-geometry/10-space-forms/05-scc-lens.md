---
title: Lens spaces and the sphere of Poincaré
---

## Lens spaces

Let $p \ge 1$ and let $q$ be prime to $p$. With $\zeta = e^{2\pi i/p}$ the matrix
$$ T_q(z_1, z_2) = (\zeta z_1, \zeta^q z_2) $$ {#eq:scc-lens}
of $O(4)$ generates a cyclic group of order $p$. This is the action @eq:covr-lens-action. No power $T_q^j \ne 1$ has the eigenvalue $1$, so the [[lens-space|lens space]] $L(p, q) = S^3/\langle T_q\rangle$ is a spherical space form with $\pi_1 \cong \mathbb{Z}/p$ (@prop:covr-lens) and the volume $2\pi^2/p$. $L(1, 1)$ is $S^3$, and $L(2, 1)$ is $\mathbb{R}P^3$. @fig:scc-lens shows a cell of $L(5, 2)$.

::: figure fig:scc-lens {fig=g8-scc-lens width=0.9}
(a) A cell of $L(5, 2)$: the points of $S^3$ with $|\arg z_1| \le \frac{\pi}{5}$, in stereographic projection from $(-1, 0)$. Its two caps are half great spheres. They meet in the circle $z_1 = 0$ at the angle $\frac{2\pi}{5}$. (b) The upper cap and (c) the lower cap, both seen from above. The map $T_2$ takes the lower cap to the upper one after a turn by $\frac{2}{5}$ of the full turn, so sectors with equal numbers are glued.
:::

$T_q$ adds $\frac{2\pi}{p}$ to $\arg z_1$, so the $p$ images of the cell $|\arg z_1| \le \frac{\pi}{p}$ fill $S^3$ without a common inner point.

::: proposition prop:scc-lens-isometry (Isometric lens spaces)
Let $q$ and $q'$ be prime to $p$. Then $L(p, q)$ and $L(p, q')$ are isometric if and only if $q' \equiv \pm q$ or $qq' \equiv \pm 1$ modulo $p$.
:::

::: proof
*If.* The isometry $(z_1, z_2) \mapsto (z_1, \bar{z}_2)$ of $S^3$ conjugates $T_q$ to $T_{-q}$. Let $qq' \equiv 1$. The isometry $(z_1, z_2) \mapsto (z_2, z_1)$ conjugates $T_q$ to $(z_1, z_2) \mapsto (\zeta^q z_1, \zeta z_2)$, and the power $q'$ of this map is $T_{q'}$. Since $q'$ is prime to $p$, the power generates the same group. So the groups are conjugate, and @thm:scc-killing-hopf applies. The case $qq' \equiv -1$ combines both.

*Only if.* By @thm:scc-killing-hopf there is a $\psi \in O(4)$ that conjugates the two groups. So $\psi T_q \psi^{-1} = T_{q'}^j$ with $j$ prime to $p$. As a real matrix, $T_q$ has the complex eigenvalues $\zeta^{\pm 1}$ and $\zeta^{\pm q}$. So, with multiplicity and modulo $p$,
$$ \{1, -1, q, -q\} = \{j, -j, jq', -jq'\} . $$
If $j \equiv \pm 1$, remove $1$ and $-1$ from both sides. This leaves $\{q, -q\} = \{q', -q'\}$, so $q' \equiv \pm q$. Otherwise $1 \equiv \pm jq'$. Remove these again: $\{q, -q\} = \{j, -j\}$, so $j \equiv \pm q$ and $qq' \equiv \pm jq' \equiv \pm 1$.
:::

The proof allows isometries that change the orientation. They are the reason for the signs.

::: example ex:scc-lens-five (L(5, 1) and L(5, 2))
$2 \not\equiv \pm 1$ and $1 \cdot 2 \not\equiv \pm 1$ modulo $5$. So $L(5, 1)$ and $L(5, 2)$ are not isometric, although they have the same curvature, volume and fundamental group. But $L(7, 2)$ and $L(7, 4)$ are isometric, since $2 \cdot 4 = 8 \equiv 1$ modulo $7$.

The difference is visible in lengths. $T_1$ multiplies the whole vector by $\zeta$. So it moves each point by the distance $\frac{2\pi}{5}$, and through each point of $L(5, 1)$ there is a closed geodesic of this length. In $L(5, 2)$ the powers of $T_2$ move a point by the distance $t$ with $\cos t = |z_1|^2\cos\frac{2\pi j}{5} + |z_2|^2\cos\frac{4\pi j}{5}$. The value $t = \frac{2\pi}{5}$ occurs only for $z_2 = 0$ or $z_1 = 0$. So exactly two closed geodesics have this length. @fig:scc-clifford shows a torus between them.
:::

::: figure fig:scc-clifford {fig=g8-scc-clifford width=1.0}
The torus $|z_1| = |z_2| = \frac{1}{\sqrt{2}}$ in $S^3$ is a flat square with opposite sides glued. Its axes are $\arg z_1$ and $\arg z_2$ in parts of a full turn. The dots are the orbit of the corner. (a) The group of $L(5, 1)$ moves each dot along the diagonal by the distance $\frac{2\pi}{5} = 1.2566$ in $S^3$. (b) For $L(5, 2)$ the dots form a square pattern, and neighbours have the distance $1.8235$ in $S^3$.
:::

## A homology sphere that is not a sphere

By @ex:rmet-su2 the group $SU(2)$ of the unit quaternions is $S^3$, and multiplication from the left by an element is an isometry. It has no fixed point if the element is not $1$. So for each finite subgroup $G$ of $SU(2)$ the quotient $S^3/G$ is a spherical space form.

Let $\mathcal{I} \subset SO(3)$ be the group of the $60$ rotations of the icosahedron, and let $\rho \colon SU(2) \to SO(3)$ be the double cover of @thm:lgp-su2-so3. The group $\mathcal{I}^* = \rho^{-1}(\mathcal{I})$ has $120$ elements. The **Poincaré sphere** is $S^3/\mathcal{I}^*$.

::: proposition prop:scc-poincare (The Poincaré sphere)
1. $S^3/\mathcal{I}^*$ has the homology groups of $S^3$, but its fundamental group has order $120$. Its volume is $\frac{\pi^2}{60} = 0.164493$.
2. It is isometric to the regular dodecahedron of $S^3$ with the dihedral angles $120°$, in which each face is glued to the opposite face after a turn by $\frac{1}{10}$ of the full turn.
:::

::: proof
*Part 1.* The order is that of $\mathcal{I}^*$ by @thm:covr-deck-group, and the volume is $\frac{2\pi^2}{120}$. We show that $\mathcal{I}^*$ is equal to its commutator subgroup $C$. The group $\mathcal{I} \cong A_5$ (@thm:isp-icosahedral) is simple and not abelian (@thm:alt-a5-simple), so it is its own commutator subgroup, and $\rho(C) = \mathcal{I}$. Hence $C$ has order $120$ or $60$. If it had order $60$, then $\rho$ would be an isomorphism from $C$ to $A_5$, and $C$ would have an element of order $2$. By @thm:scc-cyclic this is $-1$. But $\rho(-1) = 1$, a contradiction. So $C = \mathcal{I}^*$, and $H_1 = 0$ by @thm:shom-hurewicz. Left multiplications belong to a connected group, so they keep the orientation, and the quotient $X$ is oriented. By @thm:pdual-closed $H_3(X) \cong \mathbb{Z}$ and $H_2(X) \cong H^1(X) \cong \mathrm{Hom}(H_1(X), \mathbb{Z}) = 0$.

*Part 2.* If $\rho(g)$ is a rotation by $\theta$, then $g$ has the distance $\frac{\theta}{2}$ or $\pi - \frac{\theta}{2}$ from $1$. The angles in $\mathcal{I}$ are $0°$, $72°$, $144°$, $120°$ and $180°$. So the elements of $\mathcal{I}^*$ other than $1$ that are nearest to $1$ are the twelve $g_{\mathbf{n}} = \cos 36° + \sin 36°\,\mathbf{n}$, where $\mathbf{n}$ is a vertex of the icosahedron. All others have a distance of at least $60°$. Let $P$ be the set of the points $x = \cos r + \sin r\,\mathbf{v}$, $|\mathbf{v}| = 1$, that are at most as far from $1$ as from each $g_{\mathbf{n}}$. The condition is $\cos r \ge \cos r\cos 36° + \sin r\sin 36°\,\mathbf{v} \cdot \mathbf{n}$. Some $\mathbf{n}$ has $\mathbf{v} \cdot \mathbf{n} > 0$, so $\cos r > 0$ on $P$, and the condition is
$$ (\tan r\,\mathbf{v}) \cdot \mathbf{n} \le \tan 18° \quad \text{for each } \mathbf{n} . $$
So in the projection $x \mapsto \tan r\,\mathbf{v}$ from the centre of the sphere $P$ is a regular dodecahedron of $\mathbb{R}^3$ with the inradius $\tan 18°$. In a regular dodecahedron of $\mathbb{R}^3$ the inradius is $0.794654$ times the circumradius, so $\tan r \le 0.40888$ and $r \le 22.3° < 30°$ on $P$. Hence points of $P$ are nearer to $1$ than to the other elements of $\mathcal{I}^*$. So $P$ consists of the points for which $1$ is a nearest element. Left multiplication by $g$ takes $P$ to the same set for $g$. So the $120$ images of $P$ fill $S^3$ without common inner points, and the quotient is $P$ with its faces glued.

The face of $P$ in the direction $-\mathbf{n}$ is $P \cap g_{\mathbf{n}}^{-1}P$. The element $g_{\mathbf{n}}$ takes it to $g_{\mathbf{n}}P \cap P$, the face in the direction $\mathbf{n}$. With $h = \cos 18° + \sin 18°\,\mathbf{n}$ we have $g_{\mathbf{n}}x = h(hxh^{-1})h$. The map $x \mapsto hxh^{-1}$ is the turn by $36°$ about the axis $\mathbf{n}$. The map $x \mapsto hxh$ moves $1$ to $g_{\mathbf{n}}$, and it fixes each vector orthogonal to $1$ and $\mathbf{n}$. So it is the translation along the axis without a turn.

Let $\mathbf{n}$ and $\mathbf{n}'$ be neighbours, so $\mathbf{n} \cdot \mathbf{n}' = \frac{1}{\sqrt{5}}$. The dot products of $1$, $g_{\mathbf{n}}$ and $g_{\mathbf{n}'}$ are all $\cos 36°$, since $\cos^2 36° + \frac{1}{\sqrt{5}}\sin^2 36° = \cos 36°$. So the three cells at the common edge are placed symmetrically, and each has the angle $120°$.
:::

Threlfall and Seifert found this cell of the group [@seifertthrelfall1931], and Weber and Seifert glued dodecahedra with the turns $\frac{1}{10}$ and $\frac{3}{10}$ [@weberseifert1933].

::: check chk:scc-lens
1. Is $L(8, 3)$ isometric to $L(8, 5)$? Is it isometric to $L(8, 1)$?
2. The number of sheets of $S^3 \to S^3/\mathcal{I}^*$ is $120$. How many cells meet at each vertex of the pattern of the cells?
3. Why does the same argument not show that $S^3/Q_8$ has $H_1 = 0$?
:::
