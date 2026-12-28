---
title: Exercises
---

::: exercise exr:liet-sp62 {level=1}
Compute the order of $\mathrm{Sp}_6(2)$. How many totally isotropic planes does the form on $\mathbb{F}_2^6$ have?
:::

::: exercise exr:liet-lines {level=1}
Let $B$ be a nondegenerate alternating form on $\mathbb{F}_q^4$. Show that there are $(q + 1)(q^2 + 1)$ totally isotropic planes, and that $q + 1$ of them contain a given point.
:::

::: exercise exr:liet-dihedral {level=1}
Show that $\mathrm{O}_2^+(q)$ is a dihedral group of order $2(q - 1)$, and that $\mathrm{O}_2^-(q)$ is a dihedral group of order $2(q + 1)$. Which group is $\mathrm{O}_2^+(3)$?
:::

::: exercise exr:liet-sp2 {level=1}
1. Show with matrices that $\mathrm{Sp}_2(q) = \mathrm{SL}_2(q)$.
2. How many symplectic transvections has $\mathrm{Sp}_{2m}(q)$, and how many transvections has $\mathrm{SL}_{2m}(q)$?
:::

::: exercise exr:liet-two-squares {level=2}
Show that each element of $\mathbb{F}_q$ is a sum of two squares. For $c \ne 0$ find the number of pairs $(x, y)$ with $x^2 + y^2 = c$.
:::

::: exercise exr:liet-zeros {level=2}
Let $Q$ be a quadratic form on $\mathbb{F}_q^n$ that may be degenerate.

1. Let $R$ be the set of the $r \in V^\perp$ with $Q(r) = 0$, and let $k = \dim R$. Express the number of zeros of $Q$ by the number of zeros of a nondegenerate form.
2. Let $n = 2m$ and let $Q$ be nondegenerate of type $\varepsilon$. How many solutions has $Q(v) = c$ for $c \ne 0$?
3. Which numbers of zeros are possible for a quadratic form on $\mathbb{F}_2^4$?
:::

::: exercise exr:liet-sp-polynomial {level=2}
Let $M$ be the matrix of an element of $\mathrm{Sp}_{2m}(q)$, and let $\chi(X) = \det(X - M)$.

1. Show without @thm:liet-sp-generate that $\det M = \pm 1$. Where is the sign decided?
2. Show that $\chi(X) = X^{2m}\chi(X^{-1})$.
3. Let $q$ be odd. Show that the root $-1$ of $\chi$ has even multiplicity, and that the same holds for the root 1.
:::

::: exercise exr:liet-rank-three {level=2}
Let $m \ge 2$. Show that $\mathrm{Sp}_{2m}(q)$ has rank 3 on the points of $\mathbb{F}_q^{2m}$, and find the lengths of the three orbits of a point stabilizer.
:::

::: exercise exr:liet-hermitian-points {level=2}
Let $B$ be a nondegenerate Hermitian form on $V = \mathbb{F}_{q^2}^n$. Show that $Q(v) = B(v, v)$ is a quadratic form on $V$ as a space of dimension $2n$ over $\mathbb{F}_q$, and find its type. Deduce the number of isotropic points of $V$.
:::

::: exercise exr:liet-psu32 {level=2}
Let $V = \mathbb{F}_4^3$ with a nondegenerate Hermitian form.

1. Show that $V$ has 9 isotropic points and 12 others, and that the 12 points form four triples of pairwise orthogonal points.
2. Show that $\mathrm{PSU}_3(2)$ has order 72 and is solvable.
:::

::: exercise exr:liet-o4minus {level=2}
Show that $\mathrm{O}_4^-(2) \cong S_5$. Use the isotropic points.
:::

::: exercise exr:liet-so3 {level=2}
Let $q$ be odd, and let $V$ be the space of the $2 \times 2$ matrices over $\mathbb{F}_q$ with trace 0.

1. Show that the determinant is a nondegenerate quadratic form on $V$. Show that conjugation by matrices of $\mathrm{GL}_2(q)$ gives an isomorphism from $\mathrm{PGL}_2(q)$ to $\mathrm{SO}_3(q)$, the group of the elements of $\mathrm{O}_3(q)$ with determinant 1.
2. Show that $\Omega_3(q) \cong \mathrm{PSL}_2(q)$.
:::

::: exercise exr:liet-omega4 {level=3}
Let $V$ be the set of the matrices $X = \begin{pmatrix} a & b \\ \bar b & d \end{pmatrix}$ with $a, d \in \mathbb{F}_q$ and $b \in \mathbb{F}_{q^2}$. Use the maps $X \mapsto gX\bar g^T$ with $g \in \mathrm{SL}_2(q^2)$ to show that $\Omega_4^-(q) \cong \mathrm{PSL}_2(q^2)$ for each odd $q$. What changes for even $q$?
:::

::: exercise exr:liet-sp-forms {level=3}
Let $B$ be the alternating form of $\mathrm{Sp}_{2m}(2)$, and let $Q$ be a quadratic form with the polar form $B$. For $a \in V$ let $Q_a(v) = Q(v) + B(a, v)$.

1. Show that the $Q_a$ are all quadratic forms with the polar form $B$, and that $Q_a$ has the type of $Q$ if and only if $Q(a) = 0$. How many forms of each type are there?
2. Show that $\mathrm{Sp}_{2m}(2)$ acts 2-transitively on the forms of each type, if there is more than one.
:::

::: exercise exr:liet-s8 {level=3}
Let $S_8 = \mathrm{O}_6^+(2)$ act on $E_8$ as in @thm:liet-a8.

1. Find the orbits of the stabilizer of a division of the eight letters into two sets of four on all 35 divisions. Which of them are collinear with the given one?
2. Show that there are 30 totally isotropic subspaces of dimension 3, and that a transposition fixes none of them.
3. Show that $A_8$ acts 2-transitively on a set with 15 elements.
:::

::: exercise exr:liet-psp43-psu42 {level=3}
1. Show that $\mathrm{PSp}_4(3)$ and $\mathrm{PSU}_4(2)$ have the same order.
2. Show that $\mathrm{PSp}_4(3)$ acts transitively on 40 points and on 40 lines, where each line has 4 points and each point lies on 4 lines.
3. An orthogonal frame of $\mathbb{F}_4^4$ is a set of four pairwise orthogonal points that are not isotropic. Show that $\mathrm{PSU}_4(2)$ acts transitively on 40 nonisotropic points and on 40 frames with the same numbers as in 2.
:::

::: exercise exr:liet-ranks {level=4 compute=true}
For small $q$ and $n$ let the isometry group of each nondegenerate form act on the isotropic points. Compute the orbits of a point stabilizer. Find formulas for their lengths and prove them. Which forms give fewer than three orbits?
:::

::: exercise exr:liet-lean {level=2 lean=true}
Write in Lean: if $B$ is an alternating bilinear form on a module over a commutative ring, then the map $v \mapsto v + cB(a, v)a$ keeps $B$. Prove it.
:::

## Talk about it

- The symplectic groups need no condition on determinants, but the unitary groups do. Where does the proof of simplicity pay for this?
- In which proofs did characteristic 2 need a different argument, and in which did it make things easier?
- @fig:liet-opening has a symmetry of order 5, but not each symmetry of the 15 points can be seen. Can you draw the points so that a symmetry of order 3 is visible?
- Which entries in the table of @thm:liet-table are proved in this book, and which do you have to believe?
