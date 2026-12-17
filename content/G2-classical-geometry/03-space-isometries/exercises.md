---
title: Exercises
---

::: exercise exr:isp-permutation-axis {level=1}
Find the axis and the angle of each rotation.

1. The matrix with the rows $(0, 1, 0)$, $(0, 0, 1)$, $(1, 0, 0)$.
2. The matrix with the rows $(0, 1, 0)$, $(1, 0, 0)$, $(0, 0, -1)$.
:::

::: exercise exr:isp-tetra-dual {level=1}
Find the centres of the four faces of the tetrahedron with the vertices $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$, $(-1, -1, 1)$. Show that they are the vertices of a regular tetrahedron, and give the factor and the matrix that map the first tetrahedron onto it.
:::

::: exercise exr:isp-icosahedron-edges {level=1}
Show that each vertex of the icosahedron of @thm:isp-five-solids has exactly five other vertices at distance $2$, and that all other distances between vertices are larger. Deduce that the icosahedron has $30$ edges and $20$ faces, and check Euler's formula.
:::

::: exercise exr:isp-two-reflections {level=2}
Write the rotation $(x, y, z) \mapsto (-y, x, z)$ as a product of two reflections in planes. Then write the screw motion $(x, y, z) \mapsto (-y, x, z + 2)$ as a product of four reflections, and show that three are not enough.
:::

::: exercise exr:isp-types {level=2}
Find the type of each isometry. Give the axis and the angle of a rotation, a screw motion or a rotary reflection, and the plane of a reflection or a glide reflection.

1. $(x, y, z) \mapsto (z + 1, x + 1, y + 1)$.
2. $(x, y, z) \mapsto (2 - x, -y, -z)$.
3. $(x, y, z) \mapsto (x + 1, y, -z)$.
4. $(x, y, z) \mapsto (-y, x, -z)$.
:::

::: exercise exr:isp-prism {level=2}
A box has a square base of side $1$ and the height $2$. Find its rotation group and its full symmetry group, with their orders. Which type of @thm:isp-finite-o3 is each?
:::

::: exercise exr:isp-octahedral-classes {level=2}
Find the conjugacy classes of the octahedral group $\mathcal{O}$. Use @lem:isp-conjugate, and match each class with a cycle type of $S_4$ under the isomorphism of @thm:isp-octahedral.
:::

::: exercise exr:isp-rodrigues-111 {level=2}
Use @thm:isp-rodrigues to find the matrix of the rotation by $2\pi/3$ about $\mathbf{u} = (1, 1, 1)/\sqrt{3}$. Compare it with the matrix $C$ of @ex:isp-cyclic. What is the rotation by $-2\pi/3$?
:::

::: exercise exr:isp-cube-48 {level=2}
Show that the full symmetry group of the cube $(\pm 1, \pm 1, \pm 1)$ is $\mathcal{O} \times \{\pm I\}$ and has $48$ elements. How many of them are reflections in planes, and how many are rotary reflections?
:::

::: exercise exr:isp-euler-eigen {level=3}
Give a second proof of @thm:isp-euler with eigenvalues. Let $A$ be in $SO(3)$. Show that each complex eigenvalue of $A$ has absolute value $1$, and that the characteristic polynomial has a real root. Use the product of the three eigenvalues to show that $1$ is an eigenvalue.
:::

::: exercise exr:isp-five-solids-unique {level=3}
Show that two regular polyhedra with the same Schläfli symbol are similar. Scale them to equal edges, map a vertex and its edges of the first to those of the second, and show that the isometry maps the whole first solid onto the second.
:::

::: exercise exr:isp-pole-icosahedron {level=3}
Complete the case $(2, 3, 5)$ of @thm:isp-finite-so3. Let $\Omega$ be the orbit of $12$ poles. Show that $-p$ is in $\Omega$ for each $p$ in $\Omega$, and that the other $10$ points form two regular pentagons in planes perpendicular to $p$. Then show that $\Omega$ is the set of vertices of a regular icosahedron.
:::

::: exercise exr:isp-trace-class {level=3}
Show that two elements of $SO(3)$ are conjugate in $SO(3)$ if and only if they have the same trace. Is the same true in the group $\mathcal{O}$? In $\mathcal{I}$?
:::

::: exercise exr:isp-full-groups {level=3 compute=true}
Use `Generate` of `examples/G2/rot3` with $-I$ among the generators to list the $120$ elements of $\mathcal{I} \times \{\pm I\}$. Sort them by the determinant and the trace. Find the $15$ reflections and the planes of their mirrors, and check that the other opposite elements are rotary reflections. Do the same for the $48$ elements of the full group of the cube.
:::

::: exercise exr:isp-euler-sphere {level=4 source=euler1776}
Euler stated his theorem for a sphere: in each motion of a sphere about its centre, some diameter keeps its place. Prove this with geometry and without matrices. Let the motion move a point $A$ to $B$ and $B$ to $C$, and look at the planes that bisect the arcs $AB$ and $BC$.
:::

::: exercise exr:isp-klein-vertices {level=4 source=klein1884}
Klein puts the icosahedron in the unit sphere with two vertices at the poles, and projects the sphere stereographically from the north pole onto the complex plane. Let $\varepsilon = e^{2\pi i/5}$. Show that the vertices go to $0$, $\infty$ and the ten points $\varepsilon^\nu(\varepsilon + \varepsilon^4)$ and $\varepsilon^\nu(\varepsilon^2 + \varepsilon^3)$ for $\nu = 0, \ldots, 4$.
:::

::: exercise exr:isp-dihedral-angle {level=4 source=coxeter1973}
Coxeter gives the dihedral angle $\delta$ of the regular polyhedron $\{p, q\}$ by $\sin(\delta/2) = \cos(\pi/q) / \sin(\pi/p)$. Prove this formula, and compute $\delta$ for the five solids. Check your values for the cube and the octahedron with the coordinates of @thm:isp-five-solids.
:::

## Talk about it

- A screw motion has no fixed point, but it has a fixed line, its axis. Which isometries of space have a fixed line, and which have a fixed point?
- The five Platonic solids appear in dice, molecules and viruses. Why are many viruses shaped like an icosahedron and not like a cube?
- Project: make paper models of the five solids. For each, mark the axes of the rotations and count the rotations by @prop:isp-order.
