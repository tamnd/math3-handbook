---
title: Witt designs and their groups
---

Two designs with the same parameters can differ by more than the names of the points. An isomorphism of designs is a bijection between the two sets of points that maps the set of blocks of the first onto that of the second. An automorphism is an isomorphism of a design with itself.

::: theorem thm:asm-witt (Uniqueness of the Witt designs) {lean="none: the uniqueness of the Witt designs is not in Mathlib; the proof is long"}
Any two Steiner systems $S(5, 8, 24)$ are isomorphic, and so are any two Steiner systems $S(5, 6, 12)$. The same holds for $S(4, 7, 23)$ and for $S(4, 5, 11)$.
:::

We do not prove this. E. Witt proved it in 1938 [@witt1938], and a system with one of these four parameter sets is a **Witt design**. The Golay codes contain all four, by the last section. @fig:asm-table lists the designs of this chapter.

::: figure fig:asm-table {fig=d5-asm-table width=1}
Designs from codes: the parameters, the number $b$ of blocks, and the part $k/v$ of the points in a block. The designs with dark bars have $\lambda = 1$ and are Steiner systems, and the four Witt designs have a star.
:::

## The Mathieu groups

The automorphism group of $S(5, 8, 24)$ is the Mathieu group $M_{24}$. It is also the automorphism group of $\mathcal{G}_{24}$. The reason is that automorphisms of the code map octads to octads, and that the octads span the code, as a program confirms. It has
$$ |M_{24}| = 244823040 = 24 \cdot 23 \cdot 22 \cdot 21 \cdot 20 \cdot 48 $$ {#eq:asm-m24}
elements [@macwilliams1977]. The group can map each ordered 5-tuple of different points to each other one [@havlicek2001], and exactly 48 elements fix five given points.

The automorphism group of $S(5, 6, 12)$ is the Mathieu group $M_{12}$. For any two ordered 5-tuples of different points, exactly one of its elements maps the first to the second [@havlicek2001]. So $|M_{12}| = 12 \cdot 11 \cdot 10 \cdot 9 \cdot 8 = 95040$. This is the group of the design. The maps that preserve the code $\mathcal{G}_{12}$ can also change signs of letters, so they form a larger group.

::: example ex:asm-count-systems (How many copies)
The symmetric group on 12 points acts on the set of all systems $S(5, 6, 12)$ with these points. By @thm:asm-witt there is one orbit, and the stabilizer of a system is its automorphism group. So by @thm:act-orbit-stabilizer there are $12!/95040 = 5040$ systems on 12 given points. In the same way there are $7!/168 = 30$ systems $S(2, 3, 7)$ on seven given points if any two are isomorphic, which @exr:asm-seven-unique proves.
:::

For $t = 4$ and $t = 5$ and $t < k < v$, Steiner systems are rare. In 2001 a paper about $S(5, 6, 12)$ said that only finitely many with $t > 3$ seemed to be known, and none with $t > 5$ [@havlicek2001]. The next section tells what changed.

::: check chk:asm-witt
1. How many elements of $M_{24}$ map a given octad onto itself? Use that $M_{24}$ can map each octad onto each other octad.
2. How many Steiner systems $S(5, 8, 24)$ are there on 24 given points? Give a quotient.
3. A permutation of the positions maps each of the 132 blocks of $S(5, 6, 12)$ to a block and fixes the points $1, 2, 3, 4, 5$. Which one is it?
:::
