---
title: The groups of this book
---

Eleven small groups run through this book. Each chapter meets them before it states a theorem, and each theorem is checked on their tables. This page gives each group with its order, generators and relations, the shape or the set on which it acts, and its conjugacy classes. Five of the groups are groups of symmetries of the shapes of @fig:a8-shapes. A conjugacy class is given by the order of its elements and its size. For example, "order 2: 3" is a class of 3 elements of order 2. The Go package `examples/A8/groups` builds each group from two or three generators, as a group of permutations, and checks the order and the classes of this page.

::: figure fig:a8-shapes {fig=a8-front-shapes width=0.95}
Five shapes and the groups of their symmetries. The triangle and the square, with all their symmetries, give $S_3$ and $D_4$. The rotations of the tetrahedron, the cube and the icosahedron give $A_4$, $S_4$ and $A_5$. The edges at the back of the three solids are dashed.
:::

## The cyclic groups $C_n$

$C_n = \langle r \mid r^n = 1 \rangle$ has order $n$. It is the group of rotations of a regular polygon with $n$ sides, and the group of the $n$-th roots of unity under multiplication. It is abelian, so each element is a class of its own. For example, $C_6$ has 6 classes of size 1: one of order 1, one of order 2, two of order 3 and two of order 6. The cyclic groups are the first examples of Chapters 1, 2 and 4, and Chapter 5 induces from them.

## The symmetric group $S_3$

$S_3 = \langle r, s \mid r^3 = s^2 = 1,\ srs^{-1} = r^{-1} \rangle$ has order 6. It is the group of all symmetries of an equilateral triangle, and the group of all permutations of its three vertices. The rotation $r$ by $2\pi/3$ is the 3-cycle $(1\ 2\ 3)$, and the reflection $s$ is a transposition. The classes are order 1: 1, order 2: 3 (the reflections) and order 3: 2 (the two rotations). $S_3$ opens Chapters 1 and 3, and Chapter 11 studies it over $\mathbb{F}_2$ and $\mathbb{F}_3$.

## The dihedral group $D_4$ and the quaternion group $Q_8$

$D_4 = \langle r, s \mid r^4 = s^2 = 1,\ srs^{-1} = r^{-1} \rangle$ has order 8. It is the group of all symmetries of a square, with $r$ the rotation by $\pi/2$. The classes are order 1: 1, order 2: 1 (the rotation $r^2$ by $\pi$) and order 4: 2 (the rotations by $\pm\pi/2$). The other two classes are order 2: 2 (the reflections in the diagonals) and order 2: 2 (the reflections in the lines through the midpoints of opposite sides).

$Q_8 = \langle i, j \mid i^4 = 1,\ i^2 = j^2,\ jij^{-1} = i^{-1} \rangle$ has order 8. Its elements are $\pm 1$, $\pm i$, $\pm j$ and $\pm k$, with $k = ij$, and they multiply as the quaternions. Chapter 1 writes them as $2 \times 2$ complex matrices. The classes are order 1: 1, order 2: 1 (the element $-1$) and three classes of order 4 with 2 elements each: $\{\pm i\}$, $\{\pm j\}$ and $\{\pm k\}$. $D_4$ and $Q_8$ are not isomorphic, since $D_4$ has 5 elements of order 2 and $Q_8$ has one. Chapter 4 shows that they have the same character table, and Chapter 10 tells them apart by the Frobenius-Schur indicator.

## The alternating group $A_4$

$A_4 = \langle a, b \mid a^2 = b^3 = (ab)^3 = 1 \rangle$ has order 12. It is the group of the even permutations of four points, and the group of rotations of a regular tetrahedron, which permute its four vertices. The classes are order 1: 1, order 2: 3, order 3: 4 and order 3: 4. The 3 elements of order 2 are the rotations by $\pi$ about the axes through the midpoints of two opposite edges. The 8 elements of order 3 are the rotations by $2\pi/3$ and $4\pi/3$ about the axes through a vertex and the center of the opposite face. They form two classes of 4: seen from its vertex, each rotation turns either one way or the other. $A_4$ has 4 classes and 3 characters of degree 1, so Chapter 4 finds its table quickly, and Chapter 5 finds it again by induction.

## The symmetric group $S_4$

$S_4 = \langle a, b \mid a^2 = b^3 = (ab)^4 = 1 \rangle$ has order 24. It is the group of all permutations of four points, and the group of all symmetries of a regular tetrahedron. It is also the group of rotations of a cube, which permute the four long diagonals of the cube. The classes are given by cycle types, and in the cube they are these rotations:

- order 1: 1, the identity;
- order 2: 3, the products of two disjoint transpositions, the rotations by $\pi$ about the axes through the centers of two opposite faces;
- order 2: 6, the transpositions, the rotations by $\pi$ about the axes through the midpoints of two opposite edges;
- order 3: 8, the 3-cycles, the rotations by $\pm 2\pi/3$ about the long diagonals;
- order 4: 6, the 4-cycles, the rotations by $\pm\pi/2$ about the axes through the centers of two opposite faces.

$S_4$ is in every chapter of the book. Chapter 4 opens with its table, and Chapter 11 studies it over $\mathbb{F}_2$ and $\mathbb{F}_3$.

## The alternating group $A_5$

$A_5 = \langle a, b \mid a^2 = b^3 = (ab)^5 = 1 \rangle$ has order 60. It is the group of the even permutations of five points, and the group of rotations of a regular icosahedron. The classes are these rotations of the icosahedron:

- order 1: 1, the identity;
- order 2: 15, the rotations by $\pi$ about the 15 axes through the midpoints of two opposite edges;
- order 3: 20, the rotations by $\pm 2\pi/3$ about the 10 axes through the centers of two opposite faces;
- order 5: 12, the rotations by $\pm 2\pi/5$ about the 6 axes through two opposite vertices;
- order 5: 12, the rotations by $\pm 4\pi/5$ about the same axes.

$A_5$ is simple, by A3, Chapter 6. Chapter 4 builds its table, Chapter 7 uses the table to test the lemmas of Burnside's theorem, and Chapter 10 decides which of its representations are real.

## The symmetric group $S_5$

$S_5$ is the group of all permutations of five points, of order 120. It is generated by the transposition $(1\ 2)$ and the 5-cycle $(1\ 2\ 3\ 4\ 5)$. Its classes are its cycle types. They are order 1: 1, order 2: 10 (transpositions), order 2: 15 (two disjoint transpositions), order 3: 20 (3-cycles) and order 4: 30 (4-cycles). The last two are order 5: 24 (5-cycles) and order 6: 20 (a 3-cycle times a disjoint transposition). Chapter 4 builds its table, and Chapters 8 and 9 build the table again from partitions and Young tableaux.

## The Frobenius group $F_{20}$

$F_{20}$ is the group of the maps $x \mapsto ax + b$ of the field $\mathbb{F}_5$, with $a \neq 0$, under composition. It has order 20. It is generated by $t : x \mapsto x + 1$ and $m : x \mapsto 2x$, with $t^5 = m^4 = 1$ and $mtm^{-1} = t^2$, so it is the semidirect product $C_5 \rtimes C_4$ of question 8 of @sec:a8-are-you-ready. It acts on the five points of $\mathbb{F}_5$. The classes are order 1: 1, order 2: 5 (the maps $x \mapsto -x + b$), order 4: 5 (the maps $x \mapsto 2x + b$), order 4: 5 (the maps $x \mapsto 3x + b$) and order 5: 4 (the translations $x \mapsto x + b$ with $b \neq 0$). Chapter 5 builds its table by induction from $C_5$, Chapter 6 by the little group method, and Chapter 7 uses it as an example of a Frobenius group.

## The groups $\mathrm{SL}_2(\mathbb{F}_3)$ and $\mathrm{GL}_2(\mathbb{F}_3)$

$\mathrm{GL}_2(\mathbb{F}_3)$ is the group of the invertible $2 \times 2$ matrices over the field $\mathbb{F}_3$, of order $(9 - 1)(9 - 3) = 48$. It acts on the 8 nonzero vectors of $\mathbb{F}_3^2$, and on the 4 lines through the origin. The action on the lines has the kernel $\{\pm I\}$ and gives an isomorphism of $\mathrm{GL}_2(\mathbb{F}_3)/\{\pm I\}$ onto $S_4$. The group is generated by the matrices
$$\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \quad \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}.$$
It has 8 classes: order 1: 1, order 2: 1 (the matrix $-I$), order 2: 12, order 3: 8, order 4: 6, order 6: 8, order 8: 6 and order 8: 6. A4, Section 10.8 counted these classes, and Chapter 6 finds the degrees of the characters of $\mathrm{GL}_2$ over every finite field.

$\mathrm{SL}_2(\mathbb{F}_3)$ is the subgroup of the matrices of determinant 1, of order 24. It is generated by the first matrix above and its transpose. It has 7 classes: order 1: 1, order 2: 1, order 3: 4, order 3: 4, order 4: 6, order 6: 4 and order 6: 4. Its 6 elements of order 4, with $\pm I$, form a normal subgroup isomorphic to $Q_8$, generated by
$$\begin{pmatrix} 0 & 2 \\ 1 & 0 \end{pmatrix} \quad \text{and} \quad \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}.$$
The quotient of $\mathrm{SL}_2(\mathbb{F}_3)$ by $\{\pm I\}$ is isomorphic to $A_4$, while $S_4$ contains $A_4$ as a subgroup. The two groups have the same order, but $\mathrm{SL}_2(\mathbb{F}_3)$ has 7 conjugacy classes and $S_4$ has 5, so the groups and their tables differ. Chapter 4 computes both tables with the program of Section 4.7.
