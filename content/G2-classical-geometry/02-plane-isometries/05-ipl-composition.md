---
title: Composition and conjugation
---

The freedom in @prop:ipl-two-reflections turns products of isometries into a game with lines. The first example is the product of two rotations about different points.

::: proposition prop:ipl-rotation-product (Product of two rotations) {lean="none: the proof is long and is left to a later pass"}
Let $P \ne Q$, and let $\alpha$ and $\beta$ be angles strictly between $0$ and $2\pi$.

1. If $\alpha + \beta$ is not $2\pi$, then $\rho_{Q, \beta} \rho_{P, \alpha}$ is the rotation by $\alpha + \beta$ about a point $R$. If $\alpha + \beta < 2\pi$, then $R$ is the third vertex of a triangle $PQR$ whose angles at $P$ and at $Q$ are $\alpha/2$ and $\beta/2$.
2. If $\alpha + \beta = 2\pi$, then $\rho_{Q, \beta} \rho_{P, \alpha}$ is a translation.
:::

::: proof
Let $\ell$ be the line $PQ$. By @prop:ipl-two-reflections we can write $\rho_{P, \alpha} = \sigma_\ell \sigma_m$, where $m$ passes through $P$ and the angle from $m$ to $\ell$ is $\alpha/2$. In the same way $\rho_{Q, \beta} = \sigma_n \sigma_\ell$, where $n$ passes through $Q$ and the angle from $\ell$ to $n$ is $\beta/2$. Then
$$\rho_{Q, \beta} \rho_{P, \alpha} = \sigma_n \sigma_\ell \sigma_\ell \sigma_m = \sigma_n \sigma_m.$$
The lines $m$ and $n$ make the angles $\alpha/2$ and $\beta/2$ with $\ell$, as in @fig:ipl-rotations. They are parallel exactly when $\alpha/2 + \beta/2 = \pi$, and then the product is a translation. Otherwise they meet at a point $R$, and the angle from $m$ to $n$ is $\alpha/2 + \beta/2$. So the product is the rotation about $R$ by $\alpha + \beta$.
:::

::: figure fig:ipl-rotations {fig=g2-ipl-rotations width=0.6}
The product of two rotations. The line $m$ through $P$ makes the angle $\alpha/2$ with the line $PQ$, and the line $n$ through $Q$ makes the angle $\beta/2$. The rotation $\rho_{P, \alpha}$ is $\sigma_\ell \sigma_m$, and $\rho_{Q, \beta}$ is $\sigma_n \sigma_\ell$. Their product $\sigma_n \sigma_m$ is the rotation about $R$ by $\alpha + \beta$.
:::

Next we conjugate. In a group, the conjugate of $h$ by $g$ is $g h g^{-1}$. For isometries it is the map $h$ seen through $g$: it does at $g(P)$ what $h$ does at $P$.

::: proposition prop:ipl-conjugation (Conjugates of isometries) {lean="none: this library has not stated it yet"}
Let $g(x) = Ax + b$ be an isometry.

1. $g \tau_{\mathbf{v}} g^{-1} = \tau_{A\mathbf{v}}$.
2. $g \sigma_\ell g^{-1} = \sigma_{g(\ell)}$.
3. $g \rho_{P, \theta} g^{-1} = \rho_{g(P), \theta}$ if $g$ is direct, and $\rho_{g(P), -\theta}$ if $g$ is opposite.
4. The conjugate of a glide reflection with axis $\ell$ and vector $\mathbf{v}$ is a glide reflection with axis $g(\ell)$ and vector $A\mathbf{v}$.
:::

::: proof
(1) The inverse is $g^{-1}(x) = A^{-1}(x - b)$, so $g \tau_{\mathbf{v}} g^{-1}(x) = A(A^{-1}(x - b) + \mathbf{v}) + b = x + A\mathbf{v}$.

(2) The map $h = g \sigma_\ell g^{-1}$ is opposite, by the determinants. It fixes each point $g(X)$ with $X$ on $\ell$. These points form the line $g(\ell)$, by @lem:ipl-lines-to-lines and since $g$ is a bijection. An opposite isometry with a line of fixed points is a reflection, by @thm:ipl-chasles, so $h = \sigma_{g(\ell)}$.

(3) The map $h = g \rho_{P, \theta} g^{-1}$ is direct and fixes $g(P)$, so it is a rotation about $g(P)$. Its linear part is $A R_\theta A^{-1}$. This is $R_\theta$ if $A$ is a rotation matrix, since rotation matrices commute. It is $R_{-\theta}$ if $A$ is a reflection matrix, since $S_\varphi R_\theta S_\varphi = R_{-\theta}$ by the formula $S_\beta S_\alpha = R_{2(\beta - \alpha)}$.

(4) Write the glide reflection as $\tau_{\mathbf{v}} \sigma_\ell$, and use $g \tau_{\mathbf{v}} \sigma_\ell g^{-1} = (g \tau_{\mathbf{v}} g^{-1})(g \sigma_\ell g^{-1})$ with (1) and (2). The vector $A\mathbf{v}$ is parallel to $g(\ell)$.
:::

The proposition gives the [[conjugacy-class|conjugacy classes]] of $E(2)$. Each line is $g(\ell)$ for some isometry $g$, so all reflections are conjugate. Two translations are conjugate exactly when their vectors have the same length. Two rotations by $\theta$ and $\theta'$, with $\theta$ not a multiple of $2\pi$, are conjugate exactly when $\theta' = \pm\theta$ up to a multiple of $2\pi$. Two glide reflections are conjugate exactly when their vectors have the same length. In each case the quantity that the class keeps is a distance or an angle. This is the first trace of a principle of Chapter 12: the invariants of a geometry are the quantities that its group keeps.

Now we find the finite subgroups of $E(2)$. A bounded figure, such as a flower or the plan of a building, has a group of symmetries that contains no translation, and often the group is finite. Each point is the centroid of finitely many points, and isometries keep centroids, because they are affine: for weights $\lambda_i$ with sum $1$,
$$g\Big(\sum_i \lambda_i x_i\Big) = A \sum_i \lambda_i x_i + b = \sum_i \lambda_i (A x_i + b) = \sum_i \lambda_i\, g(x_i).$$

::: theorem thm:ipl-leonardo (Finite groups of isometries) {lean="none: the proof is long and is left to a later pass"}
Let $G$ be a finite subgroup of $E(2)$ with $n$ elements. Then all elements of $G$ fix one point $c$, and one of these holds:

1. $G$ is the cyclic group of the rotations about $c$ by the multiples of $2\pi/n$;
2. $n = 2k$, and $G$ is a [[dihedral-group]] $D_k$: it has the $k$ rotations about $c$ by the multiples of $2\pi/k$ and the reflections in $k$ lines through $c$.
:::

::: proof
Take a point $x_0$, and let $c$ be the centroid of its images: $c = \frac{1}{n} \sum_{h \in G} h(x_0)$. For $g$ in $G$, the centroid rule gives $g(c) = \frac{1}{n} \sum_{h} gh(x_0) = c$, since $h \mapsto gh$ is a bijection of $G$. Move $c$ to $O$ by a translation; this conjugates $G$, and by @prop:ipl-conjugation rotations stay rotations and reflections stay reflections. So we may assume that $G$ fixes $O$. Then $G$ is a subgroup of $O(2)$.

The rotations of $G$ form a subgroup $H$ with $m$ elements. If $m = 1$, let $\theta = 2\pi$. Otherwise let $\theta$ be the least angle in $(0, 2\pi)$ of a rotation $R_\theta$ in $H$. For each $R_\psi$ in $H$, write $\psi = q\theta + r$ with $0 \le r < \theta$. Then $R_r = R_\psi R_\theta^{-q}$ is in $H$, so $r = 0$ by the choice of $\theta$. So $H$ is the cyclic group generated by $R_\theta$, and $\theta = 2\pi/m$.

If $G = H$, this is case 1. Otherwise $G$ has a reflection $s$. For each opposite $g$ in $G$, the product $s^{-1} g$ is in $H$. So $G = H \cup sH$, $n = 2m$, and the elements of $sH$ are opposite matrices that fix $O$: reflections in $m$ lines through $O$. The rotation $R_\theta$ and the reflection $s$ satisfy $s R_\theta s = R_\theta^{-1}$ by @prop:ipl-conjugation, so $G$ is the dihedral group $D_m$ of @def:grp-dihedral.
:::

The theorem carries the name of Leonardo da Vinci (1452 to 1519). Hermann Weyl tells in his lectures on symmetry of 1952 that Leonardo listed the symmetries that a central building can have, and found the cyclic and the dihedral groups [@weyl1952]. @fig:ipl-leonardo shows one pattern of each kind.

::: figure fig:ipl-leonardo {fig=g2-ipl-leonardo width=0.7}
(a) A pattern whose group is cyclic of order $5$, the rotations by the multiples of $72^\circ$, with no mirror. (b) A pattern whose group is dihedral of order $10$, with five mirrors through the centre.
:::

::: check chk:ipl-composition
1. What is $\rho_{P, \pi} \rho_{Q, \pi}$ for two points $P \ne Q$?
2. Let $g = \sigma_\ell$ for the $x$-axis $\ell$. Find $g \rho_{(0, 1), \pi/2} g^{-1}$.
3. Can a finite group of isometries contain a translation $\tau_{\mathbf{v}}$ with $\mathbf{v} \ne 0$?
:::
