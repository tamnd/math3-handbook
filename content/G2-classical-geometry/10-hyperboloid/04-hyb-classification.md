---
title: Three kinds of motion
---

A rotation of the sphere fixes an axis. A matrix $A$ of $\mathrm{O}^+(2,1)$ with $\det A = 1$ also fixes a vector. There are three kinds of vectors, so there are three kinds of motion. In this section we sort them and show that the trace tells the kind. The matrices with $\det A = -1$, such as the reflections, reverse the orientation, and we leave them aside.

::: lemma lem:hyb-fixed-vector (A fixed vector) {lean="none: this library has not stated it yet"}
Let $A$ lie in $\mathrm{O}^+(2,1)$ with $\det A = 1$. Then $A m = m$ for some $m \ne 0$. If $A \ne I$, the vectors fixed by $A$ form a line through $0$.
:::

::: proof
Since $A^{-1} = J A^{\mathsf{T}} J$ and the matrices are $3 \times 3$,
$$\det(I - A) = \det A \, \det(A^{-1} - I) = \det(A^{\mathsf{T}} - I) = -\det(I - A).$$
So $\det(I - A) = 0$. Now let the fixed vectors form a plane $W$, let $m$ span $W^{\perp}$, and let $v$ lie outside $W$. For $w$ in $W$, $\langle A v - v, w \rangle = \langle A v, A w \rangle - \langle v, w \rangle = 0$, so $A v = v + c m$. If $m$ lies outside $W$, take $v = m$: then $A m = (1 + c) m$, and $\det A = 1$ gives $c = 0$. If $m$ lies in $W$, then $m$ is lightlike, $\langle v, m \rangle \ne 0$, and $\langle A v, A v \rangle = \langle v, v \rangle$ gives $2 c \langle v, m \rangle = 0$. In both cases $c = 0$ and $A = I$.
:::

::: definition def:hyb-elliptic (Elliptic isometry)
Let $A \ne I$ lie in $\mathrm{O}^+(2,1)$ with $\det A = 1$. The isometry $A$ is an **elliptic isometry** if its fixed vectors are timelike.
:::

::: lean def:hyb-elliptic
:::

::: definition def:hyb-parabolic (Parabolic isometry)
An isometry $A$ as in @def:hyb-elliptic is a **parabolic isometry** if its fixed vectors are lightlike.
:::

::: lean def:hyb-parabolic
:::

::: definition def:hyb-translation (Hyperbolic translation)
An isometry $A$ as in @def:hyb-elliptic is a **hyperbolic translation** if its fixed vectors are spacelike.
:::

::: lean def:hyb-translation
:::

An elliptic isometry fixes a point of $\mathbf{H}^2$, and the other two fix none. A translation that fixes $m$ maps the line $L_m$, its axis, to itself. The model matrices are $R_\theta$, which fixes $e_3$, $B_t$, which fixes $e_2$ and moves its axis $x_2 = 0$ by $t$, and
$$P_s = \begin{pmatrix} 1 - s^2/2 & -s & -s^2/2 \\ s & 1 & s \\ s^2/2 & s & 1 + s^2/2 \end{pmatrix}.$$
A direct check shows that $P_s$ lies in $\mathrm{O}^+(2,1)$, that $P_s P_t = P_{s + t}$, and that $P_s$ fixes the lightlike vector $(-1, 0, 1)$.

::: theorem thm:hyb-classification (Classification by the trace) {lean="none: the proof is long and is left to a later pass"}
Let $A \ne I$ lie in $\mathrm{O}^+(2,1)$ with $\det A = 1$.

1. $A$ is elliptic exactly when $\operatorname{tr} A < 3$. Then $A$ is conjugate in $\mathrm{O}^+(2,1)$ to $R_\theta$ for one $\theta$ in $(0, 2\pi)$, and $\operatorname{tr} A = 1 + 2 \cos \theta$.
2. $A$ is parabolic exactly when $\operatorname{tr} A = 3$. Then $A$ is conjugate to $P_s$ for some $s \ne 0$.
3. $A$ is a translation exactly when $\operatorname{tr} A > 3$. Then $A$ is conjugate to $B_t$ for one $t > 0$, and $\operatorname{tr} A = 1 + 2 \cosh t$.
:::

::: proof
Conjugation keeps the trace, and the traces $1 + 2 \cos \theta$, $3$ and $1 + 2 \cosh t$ lie in the disjoint sets $[-1, 3)$, $\{3\}$ and $(3, \infty)$. By @lem:hyb-fixed-vector each $A$ has exactly one kind. So it is enough to prove the claims about conjugates. We prove the elliptic one, and the others are @exr:hyb-classification-proof. Scale the fixed vector to a point $p$ of $\mathbf{H}^2$, and take $G$ with $G e_3 = p$ (@lem:hyb-transitive). Then $G^{-1} A G$ fixes $e_3$, so it is $\operatorname{diag}(Q, 1)$ with $\det Q = 1$. So $Q$ is a rotation by some $\theta \ne 0$.
:::

@fig:hyb-types shows how the three kinds move points. The orbits under the family $P_s$ are called horocycles, and the orbits under $B_t$ are the curves at a fixed distance from the axis.

::: figure fig:hyb-types {fig=g2-hyb-types width=0.95}
Orbits drawn by the central projection $x \mapsto (x_1 / x_3, x_2 / x_3)$ into the unit disc. (a) The rotations $R_\theta$: circles about the centre. (b) The maps $P_s$: horocycles, all touching the boundary at the image of $(-1, 0, 1)$. (c) The translations $B_t$: the axis and curves at a fixed distance from it, all ending at the images of $(\pm 1, 0, 1)$.
:::

::: check chk:hyb-classification
1. Find the trace of $B_t$ for $t = \ln 2$. Which kind is it?
2. Compute the product of the reflections with the normals $e_1$ and $e_2$. Which kind is it, and which point does it fix?
3. Find the trace of $P_1$ and a vector that it fixes.
:::
