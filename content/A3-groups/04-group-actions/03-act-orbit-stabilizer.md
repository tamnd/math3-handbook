---
title: The orbit-stabilizer theorem
---

Let $D_4$ act on the corners of a square, with $r = (1\ 2\ 3\ 4)$ and $s = (2\ 4)$. The stabilizer of corner 1 is $\{e, s\}$. The two elements $r$ and $rs$ both send corner 1 to corner 2, since $s$ fixes 1. In the same way each left coset of $\{e, s\}$ sends corner 1 to one corner, and different cosets send it to different corners (@fig:act-orbit-stabilizer). So there are as many corners as cosets: $4 = 8/2$.

::: figure fig:act-orbit-stabilizer {fig=a3-act-orbit-stabilizer width=0.7}
$D_4$ acting on the corners of a square. The stabilizer of corner 1 is $\{e, s\}$. The two elements of each left coset $g\{e, s\}$ send corner 1 to the same corner $g(1)$, and the four cosets match the four corners.
:::

## The theorem

::: theorem thm:act-orbit-stabilizer (Orbit-stabilizer theorem)
Let a group $G$ act on a set $X$ and let $x \in X$. The map
$$ g G_x \mapsto g \cdot x $$
is a well defined bijection from the set of left cosets of the stabilizer $G_x$ to the orbit $G \cdot x$. So $|G \cdot x| = [G : G_x]$, and if $G$ is finite,
$$ |G| = |G \cdot x| \cdot |G_x| . $$ {#eq:act-orbit-stabilizer}
:::

::: proof
For $g, h \in G$,
$$ g \cdot x = h \cdot x \iff (h^{-1}g) \cdot x = x \iff h^{-1}g \in G_x \iff gG_x = hG_x . $$
Read from right to left, this says that the map is well defined: two names of the same coset give the same point. Read from left to right, it says that the map is one to one. It is onto by the definition of the orbit. So the orbit has as many points as there are left cosets of $G_x$, which is the index $[G : G_x]$ (@def:cos-index). For finite $G$, Lagrange's theorem (@thm:cos-lagrange) gives $|G| = [G : G_x] \cdot |G_x|$.
:::

::: lean thm:act-orbit-stabilizer
:::

::: corollary cor:act-orbit-divides (Orbit sizes divide the order)
If a finite group $G$ acts on a set, the size of every orbit divides $|G|$.
:::

::: lean cor:act-orbit-divides
:::

So $S_4$, of order 24, has no orbit of size 5 on any set. A group of order 15 acting on a set of 7 points has orbits of sizes 1, 3 and 5 only. Since 7 is not a sum of 3s and 5s, the action fixes at least one point.

## Counting symmetries

The theorem counts a group of symmetries from one orbit and one stabilizer. We take two facts for granted. The rotations of each solid below carry any face to any other face. And the rotations that keep a face in place are the turns about the axis through its centre. G2 proves these facts.

::: example ex:act-solids (The rotations of the regular solids)
1. The regular tetrahedron has 4 faces, each a triangle. The rotations that fix a face are the 3 turns by multiples of $2\pi/3$ about its axis. So the tetrahedron has $4 \cdot 3 = 12$ rotations.
2. The cube has 6 faces, each a square, and 4 turns fix a face: $6 \cdot 4 = 24$ rotations (@fig:act-opening).
3. The regular dodecahedron has 12 faces, each a regular pentagon, and 5 turns fix a face: $12 \cdot 5 = 60$ rotations.
:::

Other orbits give the same counts, which is a check. The cube has 8 corners, and 3 rotations fix a corner, the turns about the long diagonal through it: $8 \cdot 3 = 24$. It has 12 edges, and 2 rotations fix an edge, the identity and the half turn about the axis through its midpoint: $12 \cdot 2 = 24$. The dodecahedron has 20 corners with 3 turns each and 30 edges with 2 each: $20 \cdot 3 = 30 \cdot 2 = 60$.

The axes also sort the 24 rotations by kind (@fig:act-cube-axes). This list lets us find the group. The rotations permute the 4 long diagonals of the cube, so there is a homomorphism from the rotation group to $S_4$.

::: figure fig:act-cube-axes {fig=a3-act-cube-axes width=0.95}
The axes of the rotations of a cube. Through the centres of opposite faces: 3 axes, each with 3 rotations other than the identity. Through opposite corners: 4 axes with 2 each. Through the midpoints of opposite edges: 6 axes with 1 each. With the identity, $1 + 9 + 8 + 6 = 24$.
:::

::: example ex:act-cube-s4 (The rotations of a cube form $S_4$)
We check that no rotation other than the identity fixes all four diagonals. A quarter turn about a face axis moves the four diagonals in a cycle of length 4. A half turn about a face axis swaps them in two pairs. A turn about a long diagonal fixes that diagonal and moves the other three in a cycle of length 3. A half turn about an edge axis fixes the two diagonals that are perpendicular to its axis and swaps the other two. So the action on the diagonals is faithful, and the rotation group is isomorphic to a subgroup of $S_4$ of order 24, which is all of $S_4$.
:::

The kinds of rotation match the classes of @fig:act-classes-s4 in @sec:act-class-equation. There are 6 quarter turns and 6 four-cycles, 3 face half turns and 3 products of two transpositions, 8 corner turns and 8 three-cycles, 6 edge half turns and 6 transpositions. The test `TestCubeDiagonals` of the package `orbit` builds the 24 rotations as permutations of the corners and checks that they give 24 different permutations of the diagonals.

::: check chk:act-orbit-stabilizer
1. A group of order 12 acts transitively on a set of 4 points. What is the order of a stabilizer?
2. The rotations of the cube act on the 3 axes through the centres of opposite faces. Find the orbit and the stabilizer of the vertical axis, and check @eq:act-orbit-stabilizer.
3. Can a group of order 8 act transitively on a set of 6 points?
:::
