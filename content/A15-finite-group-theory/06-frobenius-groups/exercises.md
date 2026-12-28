---
title: Exercises
---

::: exercise exr:frbg-dihedral {level=1}
For which $n \ge 3$ is the dihedral group $D_n$ of order $2n$ a Frobenius group? Find the kernel and all complements in this case.
:::

::: exercise exr:frbg-small-orders {level=1}
Find all Frobenius groups of order at most 21, up to isomorphism. Give the kernel and the complement of each.
:::

::: exercise exr:frbg-count {level=1}
Let $G$ be a Frobenius group with the kernel $N$ and the complement $H$, as a group of permutations of the $|N|$ cosets of $H$.

1. How many elements of $G$ have no fixed point? How many have exactly one?
2. Let $|G| = 351$. Find $|N|$ and $|H|$, and both numbers of part 1.
3. Give an example of a Frobenius group of order 351.
:::

::: exercise exr:frbg-a4 {level=1}
Describe $A_4$ as a Frobenius group in the three ways of @prop:frbg-descriptions. Then find an isomorphism from $A_4$ to the group of all maps $x \mapsto ax + b$ of $\mathbb{F}_4$ with $a \ne 0$.
:::

::: exercise exr:frbg-center {level=2}
Let $G$ be a Frobenius group with the kernel $N$ and the complement $H$.

1. Show that $Z(G) = 1$.
2. Show that $N \le G'$ and $G/G' \cong H/H'$.
:::

::: exercise exr:frbg-fitting {level=2}
Let $G$ be a Frobenius group with the kernel $N$. Show that $|N|$ and $|G : N|$ are coprime, so $N$ is a Hall subgroup. Show that $N$ contains each nilpotent normal subgroup of $G$. Conclude that $N$ is the largest nilpotent normal subgroup of $G$. This subgroup is called the Fitting subgroup of $G$, and Chapter 7 studies it.
:::

::: exercise exr:frbg-normal-subgroups {level=2}
Let $M$ be a normal subgroup of a Frobenius group $G$ with the kernel $N$. Show that $M \le N$ or $N \le M$. Find all normal subgroups of the group of all maps $x \mapsto ax + b$ of $\mathbb{F}_{13}$ with $a \ne 0$.
:::

::: exercise exr:frbg-characters {level=2}
Let $G$ be a Frobenius group with the kernel $N$ and the complement $H$. For $h \in H$ and a character $\lambda$ of $N$ let $\lambda^h$ be the character $n \mapsto \lambda(h^{-1}nh)$.

1. Let $h \ne 1$. Show that conjugation by $h$ maps only one conjugacy class of $N$ to itself, and that $\lambda^h = \lambda$ for exactly one irreducible character $\lambda$ of $N$. Hint: compare two permutations of the rows and the columns of the character table of $N$.
2. Let $\lambda \ne 1_N$ be an irreducible character of $N$. Show that $\operatorname{Ind}_N^G\lambda$ is irreducible.
3. Show that each irreducible character of $G$ is an irreducible character of $G/N$ or one of the characters in part 2.
4. Find the degrees of the irreducible characters of the group of order 21 in @ex:frbg-affine.
:::

::: exercise exr:frbg-complement-two {level=2}
Show that the Frobenius groups with a complement of order 2 are exactly the groups $A \rtimes \langle t \rangle$. Here $A \ne 1$ is an abelian group of odd order, and $t$ has order 2 and inverts each element of $A$. How many of these groups have order 450, up to isomorphism?
:::

::: exercise exr:frbg-order-three {level=2}
Let $\alpha$ be a fixed-point-free automorphism of order 3 of a finite group $G$. By @thm:frbg-thompson $G$ is nilpotent. Show that $\gamma_3(G) = 1$, in these steps.

1. Show that $x$ and $\alpha(x)$ commute for each $x \in G$.
2. Suppose that $\gamma_3(G) \ne 1$. Show that we may assume $\gamma_4(G) = 1$. Write the abelian groups $A_i = \gamma_i(G)/\gamma_{i+1}(G)$ for $i = 1, 2, 3$ additively, and write $ax$ for $\alpha(x)$. The commutator gives bilinear maps $b : A_1 \times A_1 \to A_2$ and $t : A_2 \times A_1 \to A_3$. Show that $b(ax, y) = b(x, ay) = a^2b(x, y)$. Then show that $t(aw, z) = t(w, az) = a^2t(w, z)$. Hint: use part 1 for sums.
3. Let $T(x, y, z) = t(b(x, y), z)$. Show that $T(ax, y, z) = T(x, ay, z) = aT(x, y, z)$ and $T(x, y, az) = a^2T(x, y, z)$. Then use @lem:pgrp-hall-witt.
:::

::: exercise exr:frbg-sl23 {level=2}
Over $\mathbb{F}_5$ let
$$
S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad U = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}, \qquad T = \begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix} .
$$

1. Show that $Q = \langle S, U \rangle$ is a quaternion group of order 8, that $T$ has order 3, and that $TQT^{-1} = Q$.
2. Let $K = Q\langle T \rangle$. Show that $K \cong \mathrm{SL}_2(3)$. You may use that the Sylow 2-subgroup of $\mathrm{SL}_2(3)$ is normal and is a quaternion group.
3. Show that $\mathbb{F}_5^2 \rtimes K$ is a Frobenius group of order 600, and that it is sharply 2-transitive on 25 points. Is its near-field the one of @ex:frbg-dickson?
:::

::: exercise exr:frbg-prime-near-field {level=2}
Show that a near-field with $p$ elements, where $p$ is a prime, is the field $\mathbb{F}_p$.
:::

::: exercise exr:frbg-sharply-three {level=2}
Let $G$ be sharply 3-transitive on a finite set $X$ with at least three points.

1. Show that the stabilizer of a point $x$ is sharply 2-transitive on $X \setminus \{x\}$.
2. For which sizes $|X| \le 12$ is there a sharply 3-transitive group?
:::

::: exercise exr:frbg-conjugate-complements {level=3}
Let $H_1$ and $H_2$ be two Frobenius complements in the same finite group $G$. That is, both make $G$ a Frobenius group. Show that the two kernels are equal, and that $H_1$ and $H_2$ are conjugate in $G$.
:::

::: exercise exr:frbg-partitions {level=3}
A *partition* of a group $U$ is a set of at least two subgroups other than 1. Their union is $U$, and different ones meet only in 1.

1. Show that each Frobenius group has a partition.
2. Find a partition of $S_4$. Which orders do its subgroups have?
3. Let $U$ be a finite abelian group with a partition. Show that there is a prime $p$ with $x^p = 1$ for all $x \in U$.
:::

::: exercise exr:frbg-self-centralizing {level=3}
Let $G$ be a finite nonabelian simple group with a Sylow 5-subgroup $A$ of order 5. Suppose that $C_G(A) = A$ and $|N_G(A)| = 10$. Show that $N_G(A)$ is a dihedral group. Then use the class functions of @ex:frbg-isometry-a5 to prove the following.

1. There are irreducible characters $\Theta_1 \ne \Theta_2$ of $G$ of the same degree $f$ and an irreducible character $\Psi$ of degree $f + 1$ or $f - 1$, and $1_G$ is not among them.
2. The degree of each irreducible character other than $1_G$, $\Theta_1$, $\Theta_2$ and $\Psi$ is a multiple of 5.
3. If $\Psi(1) = f + 1$, then $f$ has the remainder 3 modulo 5. If $\Psi(1) = f - 1$, then it has the remainder 2.

Verify the result for $A_5$, where the degrees are 1, 3, 3, 4, 5.
:::

::: exercise exr:frbg-dickson-tables {level=4 compute=true}
Write a program that builds the near-fields of @ex:frbg-dickson with $q = 5$ and $q = 7$ as tables.

1. Verify the four rules of @def:frbg-near-field for both tables.
2. How many elements of each order does the multiplicative group have? Compare the first group with the group $K$ of @exr:frbg-sl23.
3. For how many triples $(a, b, c)$ is $a \circ (b + c) \ne a \circ b + a \circ c$?
4. For which $c$ is $c \circ (a + b) = c \circ a + c \circ b$ for all $a$ and $b$?
:::

::: exercise exr:frbg-lean-inverts {level=2 lean=true}
Let $\varphi$ be a homomorphism from a finite group $G$ to itself with $\varphi(\varphi(g)) = g$ for all $g$, and let 1 be its only fixed point. Prove in Lean that $\varphi(g) = g^{-1}$ for all $g$, and that $G$ is commutative. Use `MonoidHom.FixedPointFree.commutatorMap_surjective`, which is part 1 of @prop:frbg-automorphism for the map $x \mapsto x\varphi(x)^{-1}$, but not the lemmas of Mathlib on involutive maps.
:::

## Talk about it

- *Teach it.* Draw a pentagon. Let somebody choose two symmetries without a fixed corner, and compute the product. Then do the same with a hexagon. Why does one of the two sets of symmetries give a subgroup, and the other not?
- The kernel is defined by a simple rule, but the proof that it is a subgroup uses complex numbers. Where exactly do the complex numbers enter? Could the values of the characters lie in another field?
- A near-field satisfies all rules of a field except two. Which facts about fields that you know are still true in a near-field? Look at the number of solutions of $x \circ x = 1$ and of $x \circ x = -1$.
- Project: Extend the table of @sec:frbg-computing to all orders at most 100. Which new kinds of complements and kernels appear? Use the program to verify each group that you find.
