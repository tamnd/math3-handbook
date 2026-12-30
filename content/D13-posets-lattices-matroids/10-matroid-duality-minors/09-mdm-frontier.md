---
title: Lists of excluded minors
---

A class of matroids that contains each minor and each isomorphic copy of its members is described by its excluded minors (@def:mdm-excluded-minor). Part 3 of @prop:mdm-representable-dual shows that the matroids representable over a fixed field form such a class. This section states the known lists for small fields, counts small matroids with our program, and states two conjectures of Rota. Apart from one remark on regular matroids, it proves nothing.

## The known lists

A matroid that is representable over $\mathbb{F}_3$ is called *ternary*. The table gives the excluded minors of four classes, up to isomorphism. Here $F_7^*$ is the dual of the Fano matroid $F_7$ of @def:mtd-fano.

| Class | Excluded minors | Source |
|---|---|---|
| binary | $U_{2,4}$ | @thm:mdm-binary; Tutte 1958 [@tutte1958] |
| ternary | $U_{2,5}$, $U_{3,5}$, $F_7$, $F_7^*$ | Bixby [@bixby1979] and Seymour [@seymour1979], 1979 |
| regular | $U_{2,4}$, $F_7$, $F_7^*$ | Tutte 1958 [@tutte1958] |
| graphic | $U_{2,4}$, $F_7$, $F_7^*$, $M(K_{3,3})^*$, $M(K_5)^*$ | Tutte, as stated in [@geelengerardswhittle2014] |

This chapter proves the first row. For the other rows it proves only that the listed matroids lie outside the class. By @prop:mdm-line, $U_{2,5}$ is not ternary, and by part 2 of @prop:mdm-representable-dual its dual $U_{3,5}$ is not ternary either. By @prop:mdm-fano, $F_7$ is not ternary, and so $F_7^*$ is not ternary. So none of $U_{2,4}$, $F_7$, $F_7^*$ is regular, since $U_{2,4}$ is not binary. Graphic matroids are regular, so these three are not graphic either. The proof of @thm:mdm-planar shows that $M(K_5)^*$ and $M(K_{3,3})^*$ are not graphic. The hard part of each row is that no other excluded minors exist, and we do not prove it.

The rows give one more fact. A binary and ternary matroid has no minor isomorphic to $U_{2,4}$, since $U_{2,4}$ is not binary. It has no minor isomorphic to $F_7$ or $F_7^*$, since these are not ternary. So by the third row it is regular. Conversely, a regular matroid is representable over every field, so it is binary and ternary. So the regular matroids are exactly the matroids that are binary and ternary. @fig:mdm-map draws these classes as regions, with one example in each part.

::: figure fig:mdm-map {fig=d13-mdm-map width=0.9}
Classes of matroids. A region lies inside another when one class lies inside the other. The tinted overlap of the binary and the ternary matroids is the class of regular matroids. The Vámos matroid $V_8$ is representable over no field (@thm:mdm-vamos), and $U_{2,5}$ is representable over $\mathbb{F}_4$ by @prop:mdm-line.
:::

For the field $\mathbb{F}_4$ with four elements, Geelen, Gerards and Kapoor found the list in 2000 [@geelengerardskapoor2000]. It has seven excluded minors, by the account in [@geelengerardswhittle2014]. For $\mathbb{F}_5$ and larger fields no list is known to this book.

## What the program checks

Our program in `examples/D13/minors/` lists the matroids with at most 6 elements up to isomorphism. For each one it searches for representations over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$, and for minors isomorphic to $U_{2,4}$, $U_{2,5}$ and $U_{3,5}$. On these matroids it confirms the first two rows of the table. It also checks that $F_7$ and $F_7^*$ are not ternary, while each matroid that comes from them by one deletion or one contraction is ternary. The numbers of matroids that it finds are these.

| Elements | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| all matroids | 1 | 2 | 4 | 8 | 17 | 38 | 98 |
| binary | 1 | 2 | 4 | 8 | 16 | 32 | 68 |
| ternary | 1 | 2 | 4 | 8 | 17 | 36 | 85 |
| over $\mathbb{F}_5$ | 1 | 2 | 4 | 8 | 17 | 38 | 98 |

The first row agrees with the numbers of @sec:mtd-small. On 4 elements the one matroid that is not binary is $U_{2,4}$. Each matroid with at most 6 elements is representable over $\mathbb{F}_5$.

## Two conjectures of Rota

In 1970 G.-C. Rota conjectured that for each finite field, the class of matroids representable over it has only finitely many excluded minors, up to isomorphism [@geelengerardswhittle2014]. The lists for $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_4$ are its known cases. In August 2014 Geelen, Gerards and Whittle published an overview of a proof, and wrote that the full write-up would take a few years [@geelengerardswhittle2014]. A preprint of Geelen and Hoersch of 8 May 2018 still speaks of "the reported proof of Rota's Conjecture" [@geelenhoersch2018]. We did not find the complete proof in print by December 2026, and this book uses the conjecture nowhere.

Most matroids lie outside all these lists. Nelson proved that the proportion of representable matroids among the matroids on $n$ elements tends to $0$ as $n \to \infty$ [@nelson2018]. The overview of 2014 still called this open.

The second conjecture is about bases. Let $B_1, \dots, B_n$ be bases of a vector space of dimension $n$, so that there are $n^2$ vectors in all. A *transversal base* is a base that contains exactly one vector of each $B_i$. In 1989 Rota conjectured that the $n^2$ vectors can be split into $n$ disjoint transversal bases, and the same for $n$ bases of any matroid of rank $n$ [@montgomerysauermann2025]. In other words, the vectors fill an $n \times n$ array whose $i$-th row is $B_i$ and whose columns are bases.

Write $o(n)$ for a quantity $f(n)$ with $f(n)/n \to 0$ as $n \to \infty$. Pokrovskiy proved that there are always $n - o(n)$ disjoint independent sets of size $n - o(n)$, each with at most one element of each $B_i$ [@pokrovskiy2025]. A preprint of Montgomery and Sauermann of 7 August 2025 announces $(1 - o(1))\, n$ disjoint transversal bases [@montgomerysauermann2025]. Two preprints of Ercan of 7 December 2026 announce more. The first announces a proof of the conjecture in dimension $p$ over each field in which $p \cdot 1 = 0$, for each prime $p$ [@ercan2026a]. The second announces the conjecture for regular matroids of each rank up to 121, from known counts of Latin squares [@ercan2026b]. A Latin square of order $n$ is an $n \times n$ array in which each row and each column holds each of $1, \dots, n$ once. This book uses none of these preprints.

## What comes next

Deletion and contraction also drive counts. For a graph, the number of spanning trees and the number of colorings both obey a rule that compares $G$ with $G \setminus e$ and $G / e$. The next chapter collects all such counts in one polynomial of a matroid, with one rule for both operations.

::: check chk:mdm-frontier

1. Show that $U_{2,5}$ is an excluded minor for the ternary matroids. Use @prop:mdm-line and @prop:mdm-minors.
2. Is $M(K_4)$ ternary? Is the matroid $F_7^-$ of @def:mtd-fano regular?
3. In $\mathbb{Q}^2$ let $B_1 = \{e_1, e_2\}$ and $B_2 = \{e_1 + e_2, e_1\}$. Write the $2 \times 2$ array of Rota's basis conjecture.
:::
