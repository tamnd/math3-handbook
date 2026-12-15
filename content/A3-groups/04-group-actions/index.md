---
title: Group actions, orbits and the class equation
---

Hold a cube and count its rotations. Pick the top face. A rotation can carry it to any of the six faces, and once the top face has a place, there are four quarter turns about the axis through it. So the cube has $6 \cdot 4 = 24$ rotations (@fig:act-opening). The count uses no list of rotations: it uses the way the group moves the faces.

::: figure fig:act-opening {fig=a3-act-opening width=0.95}
Left: the four rotations about the vertical axis fix the top face. Right: the rotations carry the top face to each of the six faces. The two numbers multiply to the order of the group, $6 \cdot 4 = 24$.
:::

A group that moves the points of a set is said to act on it. The faces of a cube, the corners of a square, the vectors of $\mathbb{R}^n$, the colourings of a necklace and the group itself under conjugation are all sets with a group acting on them. Each action cuts the set into orbits, and the orbit-stabilizer theorem says that the size of an orbit times the size of a stabilizer is the order of the group.

The chapter defines actions, orbits and stabilizers and proves the orbit-stabilizer theorem. It proves Cayley's theorem, that every group is a group of permutations, and a test for normal subgroups by the index. The action of a group on itself by conjugation gives the class equation, and from it the center of a $p$-group. Burnside's lemma counts orbits, such as the necklaces of F1, and Cauchy's theorem gives elements of prime order. Two short programs find orbits and count them.

## Goals

After this chapter you can:

- recognise an action, and write it as a homomorphism to a symmetric group;
- find orbits, stabilizers and fixed points, by hand and with a program;
- count the elements of a group of symmetries by the orbit-stabilizer theorem;
- find the conjugacy classes, centralizers and normalizers of small groups, and write their class equations;
- prove that a $p$-group has a nontrivial center and that a group of order $p^2$ is abelian;
- count colourings and necklaces up to symmetry with Burnside's lemma;
- prove Cauchy's theorem, and use it to find elements of prime order.

## Prerequisites

From the companion volume on proofs you need [[equivalence-relation|equivalence relations]] and [[partition|partitions]] (Chapter 6), [[binomial-coefficient|binomial coefficients]] (Chapter 7), and [[fermat-little-theorem|Fermat's little theorem]] with its proof by necklaces (Chapter 9). From A1 you need matrices acting on vectors. From Chapters 1 to 3 you need [[symmetric-group|symmetric groups]], the [[dihedral-group|dihedral groups]], [[subgroup|subgroups]], [[subgroup-coset|cosets]] and [[group-index|the index]], Lagrange's theorem, [[group-homomorphism|homomorphisms]] with their [[group-kernel|kernels]], [[normal-subgroup|normal subgroups]], [[conjugate-element|conjugation]] and the [[center-of-group|center]].
