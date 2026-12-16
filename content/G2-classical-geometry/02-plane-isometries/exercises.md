---
title: Exercises
---

::: exercise exr:ipl-reflection-matrix {level=1}
Write the reflection in the line $y = 2x + 1$ as a formula $(x, y) \mapsto (\ldots, \ldots)$. Check that it fixes $(0, 1)$ and $(1, 3)$.
:::

::: exercise exr:ipl-two-meeting {level=1}
Let $\ell$ be the $x$-axis and $m$ the line $y = x$. Find $\sigma_m \sigma_\ell$ and $\sigma_\ell \sigma_m$ as formulas, and name them.
:::

::: exercise exr:ipl-type {level=1}
Find the type of each isometry. For a rotation give the centre, and for a reflection or a glide reflection give the axis.

1. $(x, y) \mapsto (y, x)$.
2. $(x, y) \mapsto (-x + 4, -y + 2)$.
3. $(x, y) \mapsto (y + 2, x)$.
4. $(x, y) \mapsto (x + 1, y - 3)$.
:::

::: exercise exr:ipl-glide-three {level=2}
Write the glide reflection $(x, y) \mapsto (x + 2, -y)$ as a product of three reflections. Show that it is not a product of fewer reflections. Can you choose the three mirrors so that none of them is the $x$-axis?
:::

::: exercise exr:ipl-conj-translation {level=2}
Show that the rotations about $O$ do not form a normal subgroup of $E(2)$. Find the conjugate of $\rho_{O, \theta}$ by $\tau_{\mathbf{v}}$.
:::

::: exercise exr:ipl-rotation-centre {level=2}
Find the type of $\rho_{(1, 0), \pi/2}\, \rho_{(0, 0), \pi/2}$ by a computation with matrices. Then check the result with @prop:ipl-rotation-product.
:::

::: exercise exr:ipl-similarity-fixed {level=2}
Find the ratio, the angle and the centre of the spiral similarity $z \mapsto (1 + i)z + 2$. Write it as $\delta_{c, k} \rho_{c, \theta}$.
:::

::: exercise exr:ipl-segment-isometries {level=2}
Let $s$ be the segment from $(-1, 0)$ to $(1, 0)$. Find all isometries $f$ with $f(s) = s$, and show that they form a group with four elements.
:::

::: exercise exr:ipl-two-fixed {level=2}
Let $f$ be an isometry that fixes two distinct points $P$ and $Q$. Show that $f$ is the identity or the reflection in the line $PQ$.
:::

::: exercise exr:ipl-three-concurrent {level=3}
Let $\ell$, $m$ and $n$ be three lines through one point $P$. Show that $\sigma_n \sigma_m \sigma_\ell$ is the reflection in a line through $P$. Show the same for three parallel lines, with a line parallel to them.
:::

::: exercise exr:ipl-chasles-synthetic {level=3}
Let $\ell$, $m$ and $n$ be three lines that do not all pass through one point and are not all parallel. Show, without coordinates, that $\sigma_n \sigma_m \sigma_\ell$ is a glide reflection. Use the freedom in the choice of the pairs of lines in @prop:ipl-two-reflections.
:::

::: exercise exr:ipl-dihedral-mirrors {level=3}
Let $\ell$ and $m$ be lines through $O$ at the angle $\pi/k$, with $k \ge 2$. Show that $\sigma_\ell$ and $\sigma_m$ generate a group with $2k$ elements, and that this group is the dihedral group $D_k$ of @thm:ipl-leonardo.
:::

::: exercise exr:ipl-finite-order {level=3}
An isometry $f$ has finite order when $f^n = \mathrm{id}$ for some $n \ge 1$. Show that an isometry of finite order is the identity, a reflection or a rotation by a rational multiple of $2\pi$.
:::

::: exercise exr:ipl-decompose-random {level=3 compute=true}
Add a test to `examples/G2/isom` which checks that @alg:ipl-decompose returns $0$ reflections for the identity, $1$ for a reflection, $2$ for a translation or a rotation and $3$ for a glide reflection. Run it on $1000$ random products of reflections, and count how often each type comes up for products of $1$, $2$ and $3$ reflections.
:::

::: exercise exr:ipl-chasles-motion {level=4 source=chasles1830}
Chasles stated his theorem for space. Let $f(x) = Ax + b$ be an isometry of $\mathbb{R}^3$ with $\det A = 1$. Show that $f$ is a translation or a screw motion: a rotation about a line, followed by a translation along the same line.
:::

::: exercise exr:ipl-bounded-orbit {level=4 source=weyl1952}
Weyl explains that each symmetry of a bounded figure, such as a rosette, fixes its centre. Let $G$ be a group of isometries of the plane, finite or infinite, such that the orbit $\{ g(P) : g \in G \}$ of one point $P$ is bounded. Show that all elements of $G$ fix one point. Use the smallest closed disc that contains the orbit, and show that it is unique.
:::

::: exercise exr:ipl-napoleon {level=4 source=coxeter1967}
On the sides of a triangle $ABC$ build three equilateral triangles outside it. Show that their centres are the vertices of an equilateral triangle. Use the product of the three rotations by $2\pi/3$ about the centres.
:::

## Talk about it

- Euclid moved one triangle onto another to prove SAS, and Hilbert made SAS an axiom. After this chapter, which of the two ways do you prefer, and why?
- A wallpaper repeats a pattern in two directions, and a frieze repeats it in one. Which of the five types of isometries can be symmetries of a frieze?
- Project: take a photograph of a building or a plant with a finite group of symmetries, and find the group by @thm:ipl-leonardo.
