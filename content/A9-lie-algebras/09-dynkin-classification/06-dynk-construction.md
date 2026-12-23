---
title: The root systems of the diagrams
---

The first question of Section 9.1 is answered. Now we show that each of the nine types occurs. The classical series are done, and $G_2$ too. Four root systems remain, and all four come from vectors with integer or half-integer coordinates.

## A test for a base

To find the simple roots among many vectors we use one linear function.

::: lemma lem:dynk-base-test (A test for a base) {lean="none: needs Weyl chambers and the generation by simple reflections, which Mathlib does not have"}
Let $\Phi$ be a root system of rank $n$ in $E$, and let $\gamma \in E$ be a vector such that $(\gamma, \beta)$ is an integer and not $0$ for every $\beta \in \Phi$. If $\alpha_1, \dots, \alpha_n$ are $n$ different roots with $(\gamma, \alpha_i) = 1$, then they form a base of $\Phi$. The height of a root $\beta$ for this base is $(\gamma, \beta)$.
:::

::: proof
The vector $\gamma$ is regular. A positive root $\beta \in \Phi^+(\gamma)$ has $(\gamma, \beta) \geq 1$, so a sum of two positive roots has at least the value $2$. So $\alpha_i$ is not such a sum, and $\alpha_i \in \Delta(\gamma)$. By @thm:rsys-base-exists, $\Delta(\gamma)$ is a base, so it has $n$ elements and is $\{\alpha_1, \dots, \alpha_n\}$. If $\beta = \sum k_i\alpha_i$, then $(\gamma, \beta) = \sum k_i$.
:::

## $F_4$ and $E_8$

::: proposition prop:dynk-exceptional-roots (The root systems $F_4$, $E_8$, $E_7$ and $E_6$) {lean="none: Mathlib does not construct the root systems F4, E6, E7 and E8 from lattices"}
All choices of signs occur in the following lists, except where a condition is given.

1. The $24$ vectors $\pm\varepsilon_i \pm \varepsilon_j$ with $i < j$ and the $24$ vectors $\pm\varepsilon_i$ and $\tfrac12(\pm\varepsilon_1 \pm \varepsilon_2 \pm \varepsilon_3 \pm \varepsilon_4)$ form a root system in $\mathbb{R}^4$. It has the base
$$ \varepsilon_2 - \varepsilon_3, \quad \varepsilon_3 - \varepsilon_4, \quad \varepsilon_4, \quad \tfrac12(\varepsilon_1 - \varepsilon_2 - \varepsilon_3 - \varepsilon_4) $$
with the diagram $F_4$.
2. The $112$ vectors $\pm\varepsilon_i \pm \varepsilon_j$ with $i < j$ and the $128$ vectors $\tfrac12\sum_{i=1}^8 \pm\varepsilon_i$ with an even number of minus signs form a root system in $\mathbb{R}^8$. It has the base
$$ \alpha_1 = \tfrac12(\varepsilon_1 + \varepsilon_8) - \tfrac12(\varepsilon_2 + \dots + \varepsilon_7), \quad \alpha_2 = \varepsilon_1 + \varepsilon_2, \quad \alpha_i = \varepsilon_{i-1} - \varepsilon_{i-2} \ (3 \leq i \leq 8) $$ {#eq:dynk-e8-base}
with the diagram $E_8$.
3. The roots of $E_8$ that are orthogonal to the root $\delta = \varepsilon_7 + \varepsilon_8$ form a root system of rank $7$ with $126$ roots and the base $\alpha_1, \dots, \alpha_7$. Its diagram is $E_7$.
4. The roots of $E_8$ that are orthogonal to $\delta$ and to $\delta' = \varepsilon_6 - \varepsilon_7$ form a root system of rank $6$ with $72$ roots and the base $\alpha_1, \dots, \alpha_6$. Its diagram is $E_6$. The roots $\delta$ and $\delta'$ generate a root system $A_2$.
:::

::: proof
*The axioms for $E_8$.* Let $M$ be the set of the vectors in $\mathbb{R}^8$ whose coordinates are all integers or all in $\tfrac12 + \mathbb{Z}$, and have an even sum. Sums and differences of such vectors are again in $M$. We claim that $(x, y) \in \mathbb{Z}$ for all $x, y \in M$. This is clear if both have integer coordinates. Write a vector with half-integer coordinates as $h + a$ with $h = \tfrac12(1, \dots, 1)$ and integers $a_i$. Its sum is $4 + \sum a_i$, so $\sum a_i$ is even. For an integer vector $y \in M$ we get $(h + a, y) = \tfrac12\sum y_i + (a, y) \in \mathbb{Z}$. For two half-integer vectors $(h + a, h + b) = 2 + \tfrac12\sum a_i + \tfrac12\sum b_i + (a, b) \in \mathbb{Z}$.

Let $\Phi = \{v \in M : (v, v) = 2\}$. A vector of $\Phi$ with integer coordinates has two coordinates $\pm1$, and there are $\binom82 \cdot 4 = 112$ of them. In a vector with half-integer coordinates each square is at least $\tfrac14$, and $8 \cdot \tfrac14 = 2$. So all coordinates are $\pm\tfrac12$. With $m$ minus signs the sum is $4 - m$, so $m$ is even, and there are $2^7 = 128$ such vectors. So $\Phi$ is the set of part 2. It is finite, spans $\mathbb{R}^8$ and does not contain $0$. If $v$ and $cv$ are in $\Phi$, then $c^2 = 1$, and (R2) holds. For $\alpha, \beta \in \Phi$ we have $\langle\beta, \alpha\rangle = (\beta, \alpha) \in \mathbb{Z}$. So $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ is in $M$, and it has the same length as $\beta$. So it is in $\Phi$.

*The base of $E_8$.* Let $\gamma = (0, 1, 2, 3, 4, 5, 6, 23)$. For $i < j$ the numbers $(\gamma, \pm\varepsilon_i \pm \varepsilon_j)$ are integers and not $0$, since the coordinates of $\gamma$ are different and $\geq 0$. The coordinates of $\gamma$ have the sum $44$. So a sum of them with signs is even, and it is not $0$ because $23 > 0 + 1 + \dots + 6 = 21$. So $(\gamma, \beta)$ is a nonzero integer for all roots. We have $(\gamma, \alpha_1) = \tfrac12(0 + 23 - 21) = 1$ and $(\gamma, \alpha_2) = 0 + 1 = 1$, and the other $\alpha_i$ are differences of neighbors in $0, 1, \dots, 6$. By @lem:dynk-base-test we have a base.

All roots have the length $\sqrt2$, so $c_{ij} = (\alpha_i, \alpha_j)$. The roots $\alpha_3, \dots, \alpha_8$ form a chain. The root $\alpha_2$ has the product $1 - 1 = 0$ with $\alpha_3 = \varepsilon_2 - \varepsilon_1$, the product $-1$ with $\alpha_4 = \varepsilon_3 - \varepsilon_2$ and $0$ with the later ones. The root $\alpha_1$ has the product $\tfrac12 - \tfrac12 = 0$ with $\alpha_2$, the product $-\tfrac12 - \tfrac12 = -1$ with $\alpha_3$ and $0$ with the later ones. So the diagram is the chain $1, 3, 4, 5, 6, 7, 8$ with the vertex $2$ joined to $4$. This is $E_8$.

*$F_4$.* Let $M'$ be the set of the vectors in $\mathbb{R}^4$ whose coordinates are all integers or all in $\tfrac12 + \mathbb{Z}$. It is closed under sums and differences. Let $\Phi$ be the set of $v \in M'$ with $(v, v) \in \{1, 2\}$. The integer vectors in $\Phi$ are $\pm\varepsilon_i$ and $\pm\varepsilon_i \pm \varepsilon_j$. For half-integer coordinates $(v, v)$ is $\tfrac14$ times a sum of four odd squares. Every odd square is $1$, or $9$ or more. So the sum is $4$, or at least $12$, and $(v, v) \in \{1, 2\}$ leaves the $16$ vectors with coordinates $\pm\tfrac12$. So $\Phi$ is the set of part 1.

It satisfies (R1). If $v$ and $cv$ are in $\Phi$, then $c^2 \in \{\tfrac12, 1, 2\}$, and $c$ is rational because the coordinates are rational. So $c = \pm1$. For (R4) let $\alpha, \beta \in \Phi$. If $(\alpha, \alpha) = 1$, then $\langle\beta, \alpha\rangle = 2(\beta, \alpha)$. This is an integer, since $2(x, y) \in \mathbb{Z}$ for all $x, y \in M'$: for two half-integer vectors $(x, y)$ is a sum of four numbers in $\tfrac14 + \tfrac12\mathbb{Z}$. If $(\alpha, \alpha) = 2$, then $\alpha = \pm\varepsilon_i \pm \varepsilon_j$ and $\langle\beta, \alpha\rangle = (\beta, \alpha) = \pm\beta_i \pm \beta_j \in \mathbb{Z}$. So $s_\alpha(\beta) \in M'$ with the length of $\beta$, and (R3) holds.

For the base take $\gamma = (8, 3, 2, 1)$. Its products with the integer vectors of $\Phi$ are $\pm8, \pm3, \pm2, \pm1$ and sums and differences of two of these, so they are not $0$. The sum of the coordinates is $14$. So $\tfrac12(\pm8 \pm 3 \pm 2 \pm 1)$ is an integer, and it is not $0$ because $8 > 6$. The four vectors have the values $3 - 2$, $2 - 1$, $1$ and $\tfrac12(8 - 6)$, all equal to $1$. By @lem:dynk-base-test they form a base. The inner products of neighbors are $-1$, $-1$ and $-\tfrac12$, the other products are $0$, and the squared lengths are $2, 2, 1, 1$. So $c_{12} = c_{21} = -1$, $c_{23} = -2$, $c_{32} = -1$ and $c_{34} = c_{43} = -1$. This is the matrix of @ex:dynk-read-f4.

*$E_7$ and $E_6$.* Let $W$ be a subspace of $\mathbb{R}^8$. The roots of $E_8$ in $W$ form a root system in their span: (R2) and (R4) are inherited, and $s_\alpha(\beta) \in W$ for $\alpha, \beta \in W$. In part 3, $W$ is the orthogonal complement of $\delta$. We check that $(\delta, \alpha_1) = -\tfrac12 + \tfrac12 = 0$, that $\delta$ is orthogonal to $\alpha_2, \dots, \alpha_7$, and that $(\delta, \alpha_8) = 1$. So for a root $\beta = \sum k_i\alpha_i$ we have $(\delta, \beta) = k_8$. So $\beta \in W$ exactly when $k_8 = 0$, and $\alpha_1, \dots, \alpha_7$ satisfy (B1) and (B2) in $W$. Their diagram is $E_8$ without the vertex $8$, which is $E_7$. In part 4 we also have $(\delta', \alpha_i) = 0$ for $i \leq 6$ and $(\delta', \alpha_7) = 1$. So the roots orthogonal to both have $k_7 = k_8 = 0$, and $\alpha_1, \dots, \alpha_6$ is a base with the diagram $E_6$. Since $(\delta, \delta') = -1$, the roots $\pm\delta$, $\pm\delta'$, $\pm(\delta + \delta')$ form a root system $A_2$.

*The numbers.* A root is orthogonal to $\delta$ if its last coordinates satisfy $x_7 = -x_8$. These are $4 \cdot \binom62 = 60$ roots $\pm\varepsilon_i \pm \varepsilon_j$ with $i < j \leq 6$, the two roots $\pm(\varepsilon_7 - \varepsilon_8)$, and $2 \cdot 2^5 = 64$ roots with half-integer coordinates. The sum is $126$. If the root is also orthogonal to $\delta'$, then $x_6 = x_7 = -x_8$. The integer vectors with this property have $x_6 = x_7 = x_8 = 0$, and there are $4 \cdot \binom52 = 40$. For the others there are $2$ choices of $x_6$ and $2^4$ choices for the first five signs, so $32$ roots. The sum is $72$.
:::

The proof for $E_8$ follows the one for $D_n$ in Chapter 7. We take all vectors of the length $\sqrt2$ in a set that is closed under sums. In $\mathbb{R}^8$ the set may also contain half-integer vectors, and all products stay integers. @fig:dynk-f4 and @fig:dynk-e8-petrie show $F_4$ and $E_8$ in a plane.

::: figure fig:dynk-f4 {fig=a9-dynk-f4 width=0.62}
The $48$ roots of $F_4$ in a plane that a product of the four simple reflections turns by $30^\circ$. The $24$ long roots are drawn in ink and the $24$ short roots in color. Each kind forms two rings of $12$ points.
:::

::: figure fig:dynk-e8-petrie {fig=a9-dynk-e8-petrie width=0.8}
The $240$ roots of $E_8$ in the plane that a product of the eight simple reflections turns by $12^\circ$. They lie on eight circles with $30$ roots each. A line joins two roots of the outer circle, or one root of the outer circle and one of the next circle, if their angle is $60^\circ$.
:::

The number $30$ in @fig:dynk-e8-petrie is the order of a product of the eight simple reflections of $E_8$. Chapter 8 calls it the Coxeter number and lists it for every type (@prop:wgrp-coxeter-table). For the picture the program computes the powers of the product, and the first one that is the identity is the $30$th.

## All nine types

::: theorem thm:dynk-root-systems (Irreducible root systems and diagrams) {lean="none: needs the classification of Dynkin diagrams, which Mathlib does not have"}
1. For each of the nine types of @thm:dynk-diagrams there is an irreducible root system with a base that has this diagram.
2. Root systems of different types are not isomorphic. All bases of an irreducible root system have the same Dynkin diagram.

So the Dynkin diagram gives a bijection between the irreducible root systems up to isomorphism and the nine types.
:::

::: proof
1. For $A_n$, $B_n$, $C_n$ and $D_n$ take @prop:rsys-classical and @ex:dynk-classical-matrices. For $G_2$ take @ex:rsys-g2-coordinates; its two roots form a base, as Section 7.7 shows. The other four are in @prop:dynk-exceptional-roots. The diagrams are connected, so the root systems are irreducible by @prop:dynk-connected.

2. Isomorphic root systems have the same rank and the same number of roots. So we compare the numbers in the table of Section 9.1 for equal rank $n$. We have $n(n + 1) = 2n^2$ only for $n = 1$, and $n(n + 1) = 2n(n - 1)$ only for $n = 3$, where $D_n$ is not on the list. The exceptional types have ranks $2$, $4$, $6$, $7$ and $8$. There the classical numbers are $6, 8$ in rank $2$ and $20, 32, 24$ in rank $4$. In ranks $6$, $7$ and $8$ they are $42, 72, 60$, then $56, 98, 84$, and then $72, 128, 112$. So only $B_n$ and $C_n$ have the same number in each rank $n \geq 3$, and in rank $6$ also $E_6$ with $72$.

An isomorphism keeps the pairings. So it also keeps the number $s$ of the roots $\alpha$ for which there is a root $\beta \neq \pm\alpha$ with $|\langle\beta, \alpha\rangle| \geq 2$. By @prop:rsys-pairs such an $\alpha$ is shorter than $\beta$. In $B_n$ they are the roots $\pm\varepsilon_i$, so $s = 2n$. In $C_n$ they are the roots $\pm\varepsilon_i \pm \varepsilon_j$, so $s = 2n(n - 1)$. In $E_6$ all roots have the same length, so $s = 0$. For $n \geq 3$ these numbers are different.

Now let $\Phi$ be irreducible with two bases. By @thm:dynk-diagrams both diagrams are on the list. By @thm:dynk-cartan-determines, $\Phi$ is isomorphic to the root system of each of the two types from part 1. So the two types are equal. For the last sentence, @thm:dynk-cartan-determines shows that root systems with the same diagram are isomorphic, and part 1 shows that each type occurs.
:::

So the type of an irreducible root system is well defined. For a reducible one the type is the list of the types of its parts, as in $A_1 \times A_1$.

## The highest root

In the Hasse diagram of $G_2$ in Chapter 7 there is one root at the top. This is true for every irreducible root system.

::: definition def:dynk-highest-root (Highest root)
Let $\Phi$ be irreducible with a base $\Delta$. The **highest root** of $\Phi$ for $\Delta$ is the positive root $\theta$ of the largest height.
:::

::: lean def:dynk-highest-root
:::

::: proposition prop:dynk-highest (The highest root is unique) {lean="none: the uniqueness of the highest root needs a long argument on irreducible root systems; Mathlib does not have it"}
Let $\Phi$ be irreducible with a base $\alpha_1, \dots, \alpha_n$. There is exactly one positive root $\theta$ such that no $\theta + \alpha_i$ is a root. All coefficients of $\theta$ are positive. For every root $\beta$ the difference $\theta - \beta$ is a combination of the simple roots with integer coefficients $\geq 0$.
:::

::: proof
Let $\theta = \sum k_i\alpha_i$ be a positive root such that no $\theta + \alpha_i$ is a root. A root of the largest height has this property. By @cor:rsys-difference, $(\theta, \alpha_i) \geq 0$ for all $i$, so $(\theta, \beta) \geq 0$ for every positive root $\beta$.

*The coefficients are positive.* Let $I$ be the set of the $i$ with $k_i > 0$, and let $j \notin I$. Then $(\theta, \alpha_j) = \sum_{i \in I} k_i(\alpha_i, \alpha_j)$ is a sum of numbers $\leq 0$, and it is $\geq 0$. So every term is $0$, and $\alpha_j$ is orthogonal to all $\alpha_i$ with $i \in I$. By @prop:rsys-irreducible-base there is no such $j$.

*No $\theta + \delta$ with a positive root $\delta$ is a root.* Suppose that there is such a $\delta$, and take one of the smallest height. It is not simple. By @prop:rsys-add-simple, $\delta = \delta_1 + \alpha_i$ with a positive root $\delta_1$. Let $\sigma = \theta + \delta$. Then $(\sigma, \delta) = (\theta, \delta) + (\delta, \delta) > 0$, so $(\sigma, \delta_1) > 0$ or $(\sigma, \alpha_i) > 0$. In the first case $\sigma - \delta_1 = \theta + \alpha_i$ is a root by @cor:rsys-difference, which is false. In the second case $\sigma - \alpha_i = \theta + \delta_1$ is a root, but $\delta_1$ has a smaller height than $\delta$. Both cases are impossible.

*There is only one.* Let $\theta' = \sum k'_i\alpha_i$ be another root with the property. Then $(\theta, \theta') = \sum k'_i(\theta, \alpha_i)$, where all $k'_i > 0$ and all terms are $\geq 0$. They are not all $0$, since $\theta \neq 0$. So $(\theta, \theta') > 0$, and $\theta - \theta'$ is a root. If it is positive, then $\theta' + (\theta - \theta')$ is a root, against the last step for $\theta'$. If it is negative, exchange $\theta$ and $\theta'$.

*The difference.* Let $\beta$ be a positive root. We add simple roots to $\beta$ as long as the result is a root. This ends, because there are finitely many roots, and it ends at $\theta$. So $\theta - \beta$ is a sum of simple roots. For a negative root $\beta$ add $-\beta$ to $\theta$.
:::

The last step is also an algorithm. No choice in it can go wrong.

::: algorithm alg:dynk-highest-root (Highest root)
Input: the Cartan matrix of an irreducible root system. Output: the coefficients of the highest root.

1. Find all positive roots as in the proof of @thm:dynk-cartan-determines.
2. Start with $\beta = \alpha_1$. While some $\beta + \alpha_i$ is a root, replace $\beta$ by $\beta + \alpha_i$.
3. Return $\beta$.
:::

```go file=examples/A9/dynkin/dynkin.go region=highest
for grown := true; grown; {
    grown = false
    for i := range beta {
        if up := add(beta, i, 1); roots.Has(up) {
            beta, grown = up, true
        }
    }
}
```

The table gives the coefficients $k_1, \dots, k_n$ in the numbering of @fig:dynk-opening. The coordinates belong to the bases of this chapter and of Chapter 7.

| Type | Highest root | Coefficients | Height |
| --- | --- | --- | --- |
| $A_n$ | $\varepsilon_1 - \varepsilon_{n+1}$ | $1, 1, \dots, 1$ | $n$ |
| $B_n$ | $\varepsilon_1 + \varepsilon_2$ | $1, 2, \dots, 2$ | $2n - 1$ |
| $C_n$ | $2\varepsilon_1$ | $2, \dots, 2, 1$ | $2n - 1$ |
| $D_n$ | $\varepsilon_1 + \varepsilon_2$ | $1, 2, \dots, 2, 1, 1$ | $2n - 3$ |
| $E_6$ | $\tfrac12(1, 1, 1, 1, 1, -1, -1, 1)$ | $1, 2, 2, 3, 2, 1$ | $11$ |
| $E_7$ | $\varepsilon_8 - \varepsilon_7$ | $2, 2, 3, 4, 3, 2, 1$ | $17$ |
| $E_8$ | $\varepsilon_7 + \varepsilon_8$ | $2, 3, 4, 6, 5, 4, 3, 2$ | $29$ |
| $F_4$ | $\varepsilon_1 + \varepsilon_2$ | $2, 3, 4, 2$ | $11$ |
| $G_2$ | $-\varepsilon_1 - \varepsilon_2 + 2\varepsilon_3$ | $3, 2$ | $5$ |

To check a row it is enough to see three things. The vector is a root of the largest length, it is the sum with these coefficients, and its products with all simple roots are $\geq 0$. Then $\theta + \alpha_i$ is longer than $\theta$, so it is not a root, and @prop:dynk-highest applies. The length matters: in $B_n$ the short root $\varepsilon_1$ also has products $\geq 0$ with all simple roots. In $E_8$ the highest root is $\delta$ itself. It is orthogonal to all simple roots except $\alpha_8$, and this explains why its orthogonal roots form $E_7$.

The long roots give a second way to build $G_2$ (@fig:dynk-g2-in-a2). Take the hexagon $A_2$ and add a smaller hexagon. Its corners are the centers of the six triangles that $0$ forms with two neighboring roots. In the same way $F_4$ contains $D_4$ as its long roots, and @exr:dynk-f4 starts from there.

::: figure fig:dynk-g2-in-a2 {fig=a9-dynk-g2-in-a2 width=0.58}
$G_2$ as two hexagons. The long roots, in ink, form a root system $A_2$ with the simple roots $\alpha_2$ and $3\alpha_1 + \alpha_2$. The short roots, in color, are one third of the sums of two neighbors in the outer hexagon. So $2\alpha_1 + \alpha_2$ is the center of the colored triangle. The highest root is $3\alpha_1 + 2\alpha_2$.
:::

::: check chk:dynk-construction
1. How many positive roots does $F_4$ have, and what is the dimension of a semisimple Lie algebra with this root system?
2. Which roots of $B_3$ are orthogonal to its highest root? What is the type of this root system?
3. The highest root of $F_4$ is long. Find the short positive root of the largest height with the help of $\gamma = (8, 3, 2, 1)$.
:::
