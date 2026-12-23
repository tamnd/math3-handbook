---
title: Finite groups of rotations
---

The groups $\mathcal{T}$, $\mathcal{O}$ and $\mathcal{I}$ are finite groups of rotations of space. There are two more kinds that are easy to find. The rotations by the multiples of $2\pi/n$ about one axis form a cyclic group $C_n$ of order $n$. Add the $n$ half-turns about the lines in the plane perpendicular to the axis that make the angles $k\pi/n$ with a fixed line. The result is the rotation group $D_n$ of a regular $n$-gon in that plane, a dihedral group of order $2n$. In this section we prove that there are no other finite groups of rotations. Felix Klein found the list and used it to study the equation of degree five [@klein1884].

The proof counts the points that the rotations fix on the unit sphere $S^2$.

::: definition def:isp-pole (Pole)
Let $G$ be a finite subgroup of $SO(3)$. A **pole** of $G$ is a unit vector $p$ with $gp = p$ for some $g \ne I$ in $G$.
:::

::: lean def:isp-pole
:::

By @thm:isp-euler, each $g \ne I$ in $G$ has exactly two poles, the two unit vectors on its axis. For a pole $p$, the stabilizer $G_p$ consists of the rotations in $G$ about the axis through $p$, with $I$. It acts faithfully on the plane $p^\perp$ by rotations, so it is cyclic by @thm:ipl-leonardo. Let $n_p = |G_p| \ge 2$. A rotation $g$ in $G$ maps poles to poles: if $hp = p$ then $(ghg^{-1})(gp) = gp$. So $G$ acts on the set of poles, and $n_p$ is the same for the poles in one orbit.

::: proposition prop:isp-pole-counting (The pole equation) {lean="none: the proof is long and is left to a later pass"}
Let $G \ne \{I\}$ be a finite subgroup of $SO(3)$ of order $N$, and let its poles form $k$ orbits, with the stabilizer orders $n_1, \ldots, n_k$. Then
$$2 \Bigl( 1 - \frac{1}{N} \Bigr) = \sum_{i = 1}^{k} \Bigl( 1 - \frac{1}{n_i} \Bigr).$$
:::

::: proof
Count the pairs $(g, p)$ with $g \ne I$ in $G$ and $p$ a pole of $g$. Each of the $N - 1$ elements $g \ne I$ has two poles, so there are $2(N - 1)$ pairs. Each pole $p$ is a pole of the $n_p - 1$ elements of $G_p$ other than $I$. By @thm:act-orbit-stabilizer the orbit of a pole with stabilizer order $n_i$ has $N / n_i$ poles. So
$$2(N - 1) = \sum_{i = 1}^{k} \frac{N}{n_i} (n_i - 1).$$
Divide by $N$.
:::

## Solving the pole equation

The left side of the equation is at least $1$, since $N \ge 2$, and it is less than $2$. Each term on the right is at least $1/2$ and less than $1$. So $k = 2$ or $k = 3$.

If $k = 2$, the equation is $2/N = 1/n_1 + 1/n_2$. Since $n_i \le N$, this forces $n_1 = n_2 = N$. Each of the two orbits is one pole, and all of $G$ fixes it.

If $k = 3$, order the stabilizer orders as $n_1 \le n_2 \le n_3$. The equation becomes
$$\frac{1}{n_1} + \frac{1}{n_2} + \frac{1}{n_3} = 1 + \frac{2}{N} > 1.$$
If $n_1 \ge 3$, the left side is at most $1$. So $n_1 = 2$ and $1/n_2 + 1/n_3 > 1/2$. If $n_2 = 2$, then $n_3$ can be each $n \ge 2$ and $N = 2n$. If $n_2 = 3$, then $n_3$ is $3$, $4$ or $5$, with $N = 12$, $24$ or $60$. If $n_2 \ge 4$, then $1/n_2 + 1/n_3 \le 1/2$.

| $(n_1, n_2, n_3)$ | $N$ | orbit sizes | group |
|---|---|---|---|
| $(2, 2, n)$ | $2n$ | $n$, $n$, $2$ | $D_n$ |
| $(2, 3, 3)$ | $12$ | $6$, $4$, $4$ | $\mathcal{T}$ |
| $(2, 3, 4)$ | $24$ | $12$, $8$, $6$ | $\mathcal{O}$ |
| $(2, 3, 5)$ | $60$ | $30$, $20$, $12$ | $\mathcal{I}$ |

For $\mathcal{I}$ the three orbits are the $30$ points over the midpoints of the edges of the icosahedron, the $20$ points over the centres of the faces, and the $12$ vertices. @fig:isp-poles shows them.

::: figure fig:isp-poles {fig=g2-isp-poles width=0.6}
The $62$ poles of the icosahedral group on the unit sphere, with the icosahedron drawn on the sphere. The $12$ large dots are the poles of the rotations of order $5$, the $20$ middle dots those of order $3$, and the $30$ small dots those of order $2$.
:::

## The classification

::: theorem thm:isp-finite-so3 (Finite subgroups of SO(3)) {lean="none: the proof needs the pole equation, which this library has not stated yet"}
A finite subgroup $G$ of $SO(3)$ is a cyclic group $C_n$ of rotations about one axis or a dihedral group $D_n$ of order $2n$. Otherwise it is the rotation group of a regular tetrahedron, octahedron or icosahedron with centre $0$.
:::

::: proof
If $G = \{I\}$, it is $C_1$. Otherwise we go through the rows of the pole equation.

Two orbits. All of $G$ fixes a pole $p$, so $G = G_p$, and $G_p$ is a cyclic group of rotations about one axis.

$(2, 2, n)$. Let $p$ be in the orbit of size $2$, with $n_p = n$. Then $G_p$ has index $2$, so it is normal in $G$ (@prop:hom-index-two). Let $q$ be the other pole of the orbit, so $q = gp$ for some $g$. Then $G_q = gG_pg^{-1} = G_p$. A rotation $r \ne I$ in $G_p$ fixes $q$, and $q \ne p$, so $q = -p$. Each element $g$ of $G \setminus G_p$ maps $p$ to $-p$. The component of $p$ along the axis of $g$ does not change, so $p$ is perpendicular to the axis, and then the angle of $g$ is $\pi$. So $g$ is a half-turn about a line in $p^\perp$. Restricted to the plane $p^\perp$, the elements of $G_p$ act as $n$ rotations and these half-turns act as $n$ reflections in lines. Only $I$ fixes each point of $p^\perp$, so this restriction is injective. By @thm:ipl-leonardo the image is a dihedral group of order $2n$, and its mirrors are the mirrors of a regular $n$-gon. So $G = D_n$.

$(2, 3, 3)$. Let $\Omega$ be an orbit of $4$ poles, $p$ in $\Omega$, and $r$ a rotation of order $3$ about $p$. Then $r$ fixes only $\pm p$ on the sphere. If $-p$ were in $\Omega$, then $r$ would permute the other $2$ points of $\Omega$ with no fixed point, which a permutation of order $3$ cannot do. So $r$ moves the $3$ points of $\Omega \setminus \{p\}$ in a cycle, and they have the same distance from $p$. This holds for each $p$ in $\Omega$, so all six distances in $\Omega$ are equal, and $\Omega$ is the set of vertices of a regular tetrahedron. $G$ maps $\Omega$ to itself, so it is a subgroup of the rotation group of the tetrahedron. Both have order $12$, so they are equal.

$(2, 3, 4)$. Let $\Omega$ be the orbit of $6$ poles, $p$ in $\Omega$ and $r$ a rotation of order $4$ about $p$. The half-turn $r^2$ fixes only $\pm p$, so each point of $\Omega$ other than $\pm p$ has $4$ images under the powers of $r$. Since $6 = 1 + 1 + 4$, the point $-p$ is in $\Omega$, and the other $4$ points form one cycle of $r$. They have the same distance from $p$ and from $-p$, so they lie in the plane $p^\perp$, at the corners of a square. Hence $\Omega$ is the set of vertices of a regular octahedron, and as before $G$ is its rotation group.

$(2, 3, 5)$. Let $\Omega$ be the orbit of $12$ poles. The same method shows that $\Omega$ is the set of vertices of a regular icosahedron, and that $G$ is its rotation group. @exr:isp-pole-icosahedron asks for the details.
:::

Two regular tetrahedra with centre $0$ and vertices on the unit sphere differ by a matrix $g$ in $O(3)$. If $\det g = -1$, replace $g$ by $g\sigma$, where $\sigma$ is a reflection that maps the first tetrahedron to itself. The same holds for the octahedron and the icosahedron. So each finite subgroup of $SO(3)$ is conjugate in $SO(3)$ to $C_n$, $D_n$, $\mathcal{T}$, $\mathcal{O}$ or $\mathcal{I}$. The groups $D_2$, $\mathcal{T}$, $\mathcal{O}$ and $\mathcal{I}$ are the rotation groups of a rectangular box with three different edges, the tetrahedron, the cube and the icosahedron.

::: check chk:isp-finite-subgroups
1. Check the pole equation for $\mathcal{T}$, with $N = 12$ and $(n_1, n_2, n_3) = (2, 3, 3)$.
2. How many poles does the octahedral group have?
3. What is the group $D_1$?
:::
