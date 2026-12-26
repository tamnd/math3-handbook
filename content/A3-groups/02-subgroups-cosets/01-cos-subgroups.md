---
title: Subgroups
---

The four turns $e$, $r$, $r^2$, $r^3$ of a square form a group of their own inside $D_4$. A product of two turns is a turn, the inverse of a turn is a turn, and the identity is a turn. The four reflections do not form a group: the product of two reflections is a turn. @fig:cos-opening draws all the groups that live inside $D_4$ in this way. This section defines them and gives a short test for them.

## The definition

::: definition def:cos-subgroup (Subgroup)
A subset $H$ of a group $G$ is a **subgroup** of $G$ when it holds $e$, the product $ab$ of any $a$, $b$ in $H$, and the inverse $a^{-1}$ of any $a$ in $H$. We write $H \le G$.
:::

::: lean def:cos-subgroup
:::

A subgroup is a group under the operation of $G$, restricted to $H$. The product lands in $H$, associativity holds in $H$ because it holds in $G$, and $H$ has the identity and the inverses of $G$. Every group $G$ has the two subgroups $\{e\}$, the [trivial subgroup]{.idx}, and $G$ itself. A subgroup other than $G$ is a [proper subgroup]{.idx}. The relation $\le$ is transitive: if $K \le H$ and $H \le G$, then $K \le G$.

::: example ex:cos-first-subgroups (Subgroups in the groups of Chapter 1)
1. The rotations $\{e, r, \dots, r^{n-1}\}$ form a subgroup of $D_n$ of order $n$. So does $\{e, s\}$ for each reflection $s$, since $s^2 = e$.
2. For each integer $n$, the multiples of $n$ form the subgroup $n\mathbb{Z} = \{\dots, -2n, -n, 0, n, 2n, \dots\}$ of $\mathbb{Z}$. A sum of two multiples of $n$ is a multiple of $n$, and so is the negative of one. In particular $0\mathbb{Z} = \{0\}$ and $1\mathbb{Z} = \mathbb{Z}$.
3. The matrices of determinant 1 form the subgroup $\mathrm{SL}_n(F)$ of $\mathrm{GL}_n(F)$. By the product rule of A1 (@thm:det-product), $\det(AB) = \det A \det B = 1$ and $\det(A^{-1}) = 1/\det A = 1$ when $\det A = \det B = 1$.
4. The chain $\mathbb{Z} \le \mathbb{Q} \le \mathbb{R}$ holds under addition, and $\{1, -1\} \le \mathbb{Q}^\times \le \mathbb{R}^\times$ under multiplication.
5. In $\mathbb{Z}/12$ the set $\{0, 4, 8\}$ is a subgroup: $4 + 4 = 8$, $4 + 8 = 0$, $8 + 8 = 4$, and $4$ and $8$ are inverse to each other.
:::

Here are sets that fail. The odd integers are not a subgroup of $\mathbb{Z}$: $1 + 1 = 2$ is even, and $0$ is missing. The natural numbers $\{0, 1, 2, \dots\}$ hold $0$ and all sums, but not the negative $-1$ of $1$. The set of reflections of $D_n$ does not hold the identity. The set $\{1, -1\}$ is a subgroup of $\mathbb{R}^\times$, but it is not a subgroup of $\mathbb{R}$ under addition, since the operations differ. A subgroup always uses the operation of the larger group.

## The subgroup test

The three conditions of @def:cos-subgroup fold into one.

::: proposition prop:cos-subgroup-test (The subgroup test)
A subset $H$ of a group $G$ is a subgroup exactly when $H$ is not empty and $ab^{-1} \in H$ for all $a$ and $b$ in $H$.
:::

::: proof
A subgroup holds $e$, so it is not empty, and with $a$ and $b$ it holds $b^{-1}$ and then $ab^{-1}$. Conversely, let $H$ be nonempty with $ab^{-1} \in H$ for all $a$, $b$ in $H$. Pick $a$ in $H$. Then $e = aa^{-1} \in H$. For $b$ in $H$, $b^{-1} = eb^{-1} \in H$. For $a$, $b$ in $H$, we now know $b^{-1} \in H$, so $ab = a(b^{-1})^{-1} \in H$.
:::

::: lean prop:cos-subgroup-test
:::

In a group written with $+$, the test reads: $H$ is not empty and $a - b \in H$ for all $a$, $b$ in $H$. With it, $n\mathbb{Z}$ is a subgroup in one line: $na - nb = n(a - b)$.

For a finite set the inverses come for free, as they did for the closure of permutations in Chapter 1.

::: proposition prop:cos-finite-subgroup (The finite subgroup test)
A nonempty finite subset $H$ of a group is a subgroup exactly when $ab \in H$ for all $a$ and $b$ in $H$.
:::

::: proof
A subgroup is closed under products. Conversely, let $H$ be finite, nonempty and closed under products, and let $a \in H$. The powers $a, a^2, a^3, \dots$ all lie in $H$, which is finite, so two of them are equal, $a^i = a^j$ with $i < j$. Then $a^{j-i} = e$, so $e \in H$, and $a$ has finite order $m$. Its inverse $a^{-1} = a^{m-1}$ is $e$ when $m = 1$ and a power of $a$ when $m \ge 2$. So $a^{-1} \in H$.
:::

::: lean prop:cos-finite-subgroup
:::

The test fails for infinite sets: the set $\{1, 2, 3, \dots\}$ is closed under addition, but it is not a subgroup of $\mathbb{Z}$. @exr:cos-finite-order-test finds the exact condition.

## Intersections

::: proposition prop:cos-intersection (Intersections of subgroups)
The intersection of any nonempty family of subgroups of a group $G$ is a subgroup of $G$.
:::

::: proof
Let $H$ be the intersection. Each subgroup of the family holds $e$, so $e \in H$. If $a$, $b$ lie in $H$, then they lie in every subgroup of the family, and so does $ab^{-1}$. So $ab^{-1} \in H$, and $H$ is a subgroup by @prop:cos-subgroup-test.
:::

::: lean prop:cos-intersection
:::

For example, $4\mathbb{Z} \cap 6\mathbb{Z}$ is the set of integers divisible by both 4 and 6, which is $12\mathbb{Z}$, since $12$ is the least common multiple. In $D_4$, the subgroups $\{e, r^2, s, r^2 s\}$ and $\{e, r^2, rs, r^3 s\}$ meet in $\{e, r^2\}$. A union of subgroups is seldom a subgroup: $2\mathbb{Z} \cup 3\mathbb{Z}$ holds $2$ and $3$ but not $2 + 3 = 5$. @exr:cos-union shows that the union of two subgroups is a subgroup only when one of them contains the other.

::: check chk:cos-subgroups
1. Is $\{e, r^2, s, rs\}$ a subgroup of $D_4$?
2. Is $\{0, 3, 6, 9\}$ a subgroup of $\mathbb{Z}/12$? Is $\{0, 3, 6\}$?
3. Is the set of upper triangular matrices with ones on the diagonal a subgroup of $\mathrm{GL}_2(\mathbb{R})$?
:::
