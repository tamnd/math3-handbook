---
title: Solutions
---

## Check yourself

::: answer chk:isp-space
1. Take $P = (1, 1, 1)$ and $\mathbf{n} = (1, 1, 1)/\sqrt{3}$. Then $\sigma(x, y, z) = (x, y, z) - \tfrac{2}{3}(x + y + z - 3)(1, 1, 1)$.
2. Its matrix swaps two columns of $I$, so its determinant is $-1$ and it is opposite. It fixes each point of the plane $x = y$, so it is the reflection in that plane.
3. $x \mapsto (2, 4, 6) - x$. It is the rotation by $\pi$ about the line through $C$ parallel to the $z$-axis, followed by the reflection in the plane $z = 3$.
:::

::: answer chk:isp-rotations
1. The trace is $1$, so $\cos\theta = 0$ and $\theta = \pi/2$. The vector of @prop:isp-trace-angle is $(0, 0, 2)$, so the axis is the $z$-axis, and the rotation is counterclockwise as seen from $(0, 0, 1)$.
2. Then $\cos\theta = -1$, so $\theta = \pi$ and the matrix is a half-turn. Its square is $I$.
3. A screw motion. Its matrix is the rotation by $\pi/2$ about the $z$-axis, and the translation $(0, 0, 1)$ is along this axis.
:::

::: answer chk:isp-platonic
1. $1/3 + 1/5 = 8/15 = 1/2 + 1/30$, so $E = 30$.
2. $\{3, 5\}$, the icosahedron.
3. With $p = 6$ the inequality $(p - 2)(q - 2) < 4$ gives $q < 3$. In angles, three hexagons at a vertex already fill $2\pi$.
:::

::: answer chk:isp-solid-groups
1. $24$. By @prop:isp-dual-group the octahedron has the rotation group of the cube, the octahedral group $\mathcal{O} \cong S_4$.
2. Its order is $3$. The stabilizer of a vertex has $12 / 4 = 3$ elements by @thm:act-orbit-stabilizer.
3. A half-turn of $\mathcal{I}$ is a rotation of order $2$, and the list in the proof of @thm:isp-icosahedral has only the half-turns about the axes through the midpoints of opposite edges. The $30$ edges give $15$ such axes.
:::

::: answer chk:isp-finite-subgroups
1. The left side is $2(1 - 1/12) = 11/6$, and the right side is $1/2 + 2/3 + 2/3 = 11/6$.
2. The orbits have $12$, $8$ and $6$ poles, so there are $26$.
3. $D_1$ has the identity and one half-turn. It is a cyclic group of order $2$, conjugate to $C_2$.
:::

::: answer chk:isp-finite-o3
1. $C_1 \times \{\pm I\}$.
2. The rotation group of the box is $D_2$, so its full group is $D_2 \times \{\pm I\}$, of order $8$.
3. The centre of $\mathcal{I} \times \{\pm I\}$ contains $-I$, and the centre of $S_5$ is trivial.
:::

::: answer chk:isp-generate
1. The trace is $-1$, so $c = -1$ and step 3 applies. The matrix $A + I$ is $\operatorname{diag}(0, 0, 2)$, with the nonzero column $(0, 0, 2)$. So the rotation is the half-turn about the $z$-axis.
2. The cyclic group $\{I, C, C^2\}$ of order $3$.
3. In a finite group a generator $s$ of order $k$ has $s^{-1} = s^{k - 1}$, which is a product of generators.
:::

## Exercises

::: solution exr:isp-permutation-axis
1. The map is $(x, y, z) \mapsto (y, z, x)$. The trace is $0$, so $\theta = 2\pi/3$. The vector of @prop:isp-trace-angle is $(0 - 1, 0 - 1, 0 - 1) = (-1, -1, -1)$. So the axis is the line through $(1, 1, 1)$, and the map is the rotation by $2\pi/3$ about $-(1, 1, 1)/\sqrt{3}$. It is $C^2 = C^{-1}$.
2. The determinant is $1$ and the trace is $-1$, so the map is a half-turn. The matrix $A + I$ has the rows $(1, 1, 0)$, $(1, 1, 0)$, $(0, 0, 0)$, so the axis is the line through $(1, 1, 0)$.
:::

::: solution exr:isp-tetra-dual
The face opposite $v_1$ has the vertices $v_2$, $v_3$, $v_4$, and its centre is $(v_2 + v_3 + v_4)/3 = -v_1/3$, since the four vertices add up to $0$. In the same way the centres are $-v_i/3$ for $i = 1, \ldots, 4$. So the map $x \mapsto -x/3$ maps the tetrahedron onto the new one: the factor is $1/3$ and the matrix is the point reflection $-I$. The image of a regular tetrahedron under a similarity is regular.
:::

::: solution exr:isp-icosahedron-edges
Take $a = (0, 1, \varphi)$ and use $\varphi^2 = \varphi + 1$. The squared distances from $a$ are $4$ to $(0, -1, \varphi)$, $(\pm 1, \varphi, 0)$ and $(\pm\varphi, 0, 1)$; $4\varphi^2$ to $(0, 1, -\varphi)$, $(\pm 1, -\varphi, 0)$ and $(\pm\varphi, 0, -1)$; and $4\varphi^2 + 4$ to $(0, -1, -\varphi)$. The matrix $C$ and the sign changes map the set of vertices to itself and move $a$ to each vertex, so each vertex has the same distances. The edges join the vertices at distance $2$, so $E = 12 \cdot 5/2 = 30$. The five neighbours of $a$ form a cycle with steps of length $2$, for example $(1, \varphi, 0)$ and $(\varphi, 0, 1)$, so five triangles meet at $a$. Each face is a triangle and each edge lies on two faces, so $F = 2E/3 = 20$. Then $V - E + F = 12 - 30 + 20 = 2$.
:::

::: solution exr:isp-two-reflections
Let $\sigma_1(x, y, z) = (x, -y, z)$, the reflection in the plane $y = 0$, and $\sigma_2(x, y, z) = (y, x, z)$, the reflection in the plane $x = y$. The planes meet in the $z$-axis at the angle $\pi/4$, and $\sigma_2\sigma_1(x, y, z) = \sigma_2(x, -y, z) = (-y, x, z)$.

Let $\sigma_3$ and $\sigma_4$ be the reflections in the planes $z = 0$ and $z = 1$. Then $\sigma_4\sigma_3(x, y, z) = (x, y, z + 2)$, so the screw motion is $\sigma_4 \sigma_3 \sigma_2 \sigma_1$. Three reflections give an opposite isometry, and the screw motion is direct. Two reflections give a rotation or a translation by @prop:isp-two-reflections. The screw motion raises $z$ by $2$, so it fixes no point, and it is not a translation. So four is the least number.
:::

::: solution exr:isp-types
1. The matrix is $C$, the rotation by $2\pi/3$ about $(1, 1, 1)$, and $b = (1, 1, 1)$ is along the axis. So the map is a screw motion with the axis through $0$ and $(1, 1, 1)$, the angle $2\pi/3$ and the translation $(1, 1, 1)$.
2. The matrix is $-I$, so the map is the point reflection $x \mapsto 2c - x$ with $c = (1, 0, 0)$.
3. The reflection in the plane $z = 0$, followed by the translation by $(1, 0, 0)$ parallel to that plane. It is a glide reflection.
4. The rotation by $\pi/2$ about the $z$-axis, followed by the reflection in the plane $z = 0$. It is a rotary reflection with centre $0$.
:::

::: solution exr:isp-prism
Put the centre of the box at $0$ and its long edges parallel to the $z$-axis. A rotation of the box maps the two square faces to themselves or swaps them. The rotations are the rotations by $0$, $\pi/2$, $\pi$, $3\pi/2$ about the $z$-axis and four half-turns about horizontal lines. Two of these lines pass through the centres of opposite side faces, and two through the midpoints of opposite vertical edges. This is $D_4$ with $8$ elements. The point reflection $-I$ maps the box to itself, so the full group is $D_4 \times \{\pm I\}$ with $16$ elements. The first is of type 1 in @thm:isp-finite-o3 and the second of type 2.
:::

::: solution exr:isp-octahedral-classes
By @lem:isp-conjugate a conjugate of $R_{\mathbf{u}, \theta}$ is $R_{g\mathbf{u}, \theta}$. The group $\mathcal{O}$ moves each face centre, each vertex and each edge midpoint to each other one of its kind, and it maps $\mathbf{u}$ to $-\mathbf{u}$ in each case. So the classes are $\{I\}$, the $3$ half-turns about the face axes and the $6$ rotations by $\pm\pi/2$ about the face axes. The other two are the $8$ rotations by $\pm 2\pi/3$ about the diagonals and the $6$ half-turns about the edge axes. A face half-turn and an edge half-turn are not conjugate, since $\mathcal{O}$ does not map a face axis to an edge axis. Under $\mathcal{O} \cong S_4$ these classes are the identity, the $3$ products of two transpositions, the $6$ four-cycles, the $8$ three-cycles and the $6$ transpositions. For example, the edge half-turn about $(1, -1, 0)$ swaps the diagonals through $v_2$ and $v_3$ and fixes the other two.
:::

::: solution exr:isp-rodrigues-111
Let $N$ be the matrix with the rows $(0, -1, 1)$, $(1, 0, -1)$, $(-1, 1, 0)$, and $J$ the matrix with all entries $1$. Then $K = N/\sqrt{3}$ and $K^2 = \mathbf{u}\mathbf{u}^{\mathsf{T}} - I = J/3 - I$. With $\sin\theta = \sqrt{3}/2$ and $1 - \cos\theta = 3/2$,
$$R = I + \tfrac{1}{2} N + \tfrac{3}{2}\Bigl(\tfrac{1}{3} J - I\Bigr) = \tfrac{1}{2}(J + N - I).$$
The rows are $(0, 0, 1)$, $(1, 0, 0)$, $(0, 1, 0)$, so $R = C$. The rotation by $-2\pi/3$ is $C^{-1} = C^2 = C^{\mathsf{T}}$.
:::

::: solution exr:isp-cube-48
A symmetry of the cube fixes the centre $0$, so the group $G$ is a subgroup of $O(3)$ with $H = G \cap SO(3) = \mathcal{O}$. The point reflection $-I$ maps $(\pm 1, \pm 1, \pm 1)$ to itself. By @thm:isp-finite-o3, $G = \mathcal{O} \cup (-\mathcal{O}) \cong \mathcal{O} \times \{\pm I\}$, with $48$ elements. The opposite elements are $-g$ for $g$ in $\mathcal{O}$. If $g$ is a half-turn, $-g$ is the reflection in the plane perpendicular to its axis. This gives $3 + 6 = 9$ reflections, in the planes $x = 0$, $y = 0$, $z = 0$ and $x = \pm y$, $y = \pm z$, $x = \pm z$. The other $15$ opposite elements are rotary reflections: $-I$, the $6$ elements $-g$ for the quarter-turns $g$, and the $8$ elements $-g$ for the rotations of order $3$.
:::

::: hint exr:isp-euler-eigen
If $A\mathbf{z} = \lambda\mathbf{z}$ with a complex vector $\mathbf{z} \ne 0$, then $|\lambda|^2\, \overline{\mathbf{z}}^{\mathsf{T}}\mathbf{z} = \overline{(A\mathbf{z})}^{\mathsf{T}} A\mathbf{z} = \overline{\mathbf{z}}^{\mathsf{T}} \mathbf{z}$, so $|\lambda| = 1$. A real cubic has a real root, and the nonreal roots come in pairs $\mu$, $\overline{\mu}$. The product of the eigenvalues is $\det A = 1$ by @thm:trace-det-eigenvalues. If the roots are $\lambda$, $\mu$, $\overline{\mu}$, then $\lambda |\mu|^2 = \lambda = 1$. If all three are real, they are $\pm 1$ with product $1$, so at least one is $1$.
:::

::: hint exr:isp-five-solids-unique
At a vertex $v$, the $q$ edges have length $1$, consecutive edges make the angle $(1 - 2/p)\pi$, and the dihedral angles are equal. Show that these data fix the $q$ edges and the $q$ faces at $v$ up to an isometry. Let $f$ be the isometry that maps this star of the first solid to the star of a vertex of the second. If $f$ maps a face $F$ onto a face, then it maps each face next to $F$ onto a face, since the dihedral angle and the face are fixed. The faces are connected through edges, so $f$ maps each face onto a face.
:::

::: hint exr:isp-pole-icosahedron
Let $r$ be a rotation of order $5$ about $p$. The points other than $\pm p$ have orbits of size $5$ under $\langle r \rangle$, and $12 = 1 + 1 + 5 + 5$. So $-p$ is in $\Omega$, and the other ten points form two regular pentagons in planes $x \cdot p = h_1$ and $x \cdot p = h_2$. Since $-\Omega = \Omega$, we have $h_2 = -h_1$. Let $h = h_1 > 0$. Each point of $\Omega$ has the same distances to the others, since $G$ moves it to each other point. Compare the five nearest neighbours of $p$ with those of a point of the upper pentagon, and show that $h = 1/\sqrt{5}$ and that the two pentagons are turned by $\pi/5$ against each other. The icosahedron with a vertex at $p$ has this shape.
:::

::: hint exr:isp-trace-class
The trace fixes the angle $\theta$ in $[0, \pi]$ by @prop:isp-trace-angle. For two rotations $R_{\mathbf{u}, \theta}$ and $R_{\mathbf{u}', \theta}$, choose $g$ in $SO(3)$ with $g\mathbf{u} = \mathbf{u}'$ and use @lem:isp-conjugate. In $\mathcal{O}$, a face half-turn and an edge half-turn both have the trace $-1$ but are not conjugate. In $\mathcal{I}$ the trace decides the class, by the table of @sec:isp-generate.
:::

::: hint exr:isp-full-groups
`Generate` only needs a finite group, so it works for matrices in $O(3)$. Add `Ints` of $-I$ to the generators of @sec:isp-generate. An opposite element with the trace $1$ has the eigenvalues $-1$, $1$, $1$, so it is a reflection, and a nonzero column of $I - A$ is normal to its mirror. The $15$ mirrors of $\mathcal{I} \times \{\pm I\}$ are perpendicular to the $15$ axes of the half-turns.
:::

::: hint exr:isp-euler-sphere
If $A = B$, the diameter through $A$ stays. Otherwise the plane that bisects the chord $AB$ and the plane that bisects $BC$ pass through the centre $O$. If they are different, they meet in a diameter. Let $P$ be an end of it, so $|PA| = |PB| = |PC|$. The image of $P$ has the distances $|PA|$ from $B$ and $|PB|$ from $C$, as $P$ has. Two points of the sphere have these distances, and they are mirror images in the plane $OBC$. A motion keeps the orientation of the triangle $PAB$, so the image is $P$. Treat the case of equal planes separately.
:::

::: hint exr:isp-klein-vertices
Put a vertex at $(0, 0, 1)$. The five neighbours lie at the height $1/\sqrt{5}$, and the next five at the height $-1/\sqrt{5}$, turned by $\pi/5$. Stereographic projection from $(0, 0, 1)$ maps a point at the height $h$ and the longitude $\alpha$ to $\sqrt{(1 + h)/(1 - h)}\, e^{i\alpha}$. The two radii are $\varphi$ and $1/\varphi$. Now use $\varepsilon + \varepsilon^4 = 2\cos(2\pi/5) = 1/\varphi$ and $\varepsilon^2 + \varepsilon^3 = 2\cos(4\pi/5) = -\varphi$.
:::

::: hint exr:isp-dihedral-angle
Take edges of length $1$. Let $w_1, \ldots, w_q$ be the neighbours of a vertex $v$ in cyclic order. Two consecutive neighbours lie on a face, at the distance $2\cos(\pi/p)$, so they form a regular $q$-gon with this side. Look at the edge $v w_2$ and the faces through $w_1$ and $w_3$. The perpendiculars from $w_1$ and $w_3$ to the line $v w_2$ have the same foot and the length $\sin(2\pi/p)$, and they make the angle $\delta$. So $|w_1 w_3| = 2\sin(2\pi/p)\sin(\delta/2)$. A diagonal of the $q$-gon gives $|w_1 w_3| = 4\cos(\pi/p)\cos(\pi/q)$. The angles are about $70.53^\circ$, $90^\circ$, $109.47^\circ$, $116.57^\circ$ and $138.19^\circ$ for $\{3, 3\}$, $\{4, 3\}$, $\{3, 4\}$, $\{5, 3\}$ and $\{3, 5\}$.
:::
