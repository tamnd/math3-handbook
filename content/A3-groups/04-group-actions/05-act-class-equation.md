---
title: Conjugacy and the class equation
---

Sort the 24 elements of $S_4$ by the shape of their cycles: the identity, 6 transpositions, 3 products of two disjoint transpositions, 8 three-cycles and 6 four-cycles (@fig:act-classes-s4). Conjugation keeps the shape, since $\sigma\tau\sigma^{-1}$ is $\tau$ with its numbers renamed by $\sigma$ (@ex:hom-conjugate-permutations). And any two permutations of $S_4$ with the same shape are conjugate, since some $\sigma$ renames the numbers of one into the numbers of the other. So the five boxes are the orbits of $S_4$ acting on itself by conjugation, and their sizes add up to 24.

::: figure fig:act-classes-s4 {fig=a3-act-classes-s4 width=0.95}
The elements of $S_4$ in their conjugacy classes, with the size of each class above it and the shape of its cycles below. The sizes $1, 6, 3, 8, 6$ divide 24 and add up to 24.
:::

## Conjugacy classes, centralizers and normalizers

::: definition def:act-conjugacy-class (Conjugacy class)
Let $G$ act on itself by conjugation, $g \cdot x = gxg^{-1}$. The orbit of $x$ is the **conjugacy class** of $x$,
$$ \operatorname{cl}(x) = \{ gxg^{-1} : g \in G \} . $$
:::

::: lean def:act-conjugacy-class
:::

By @prop:act-orbits-partition the conjugacy classes form a partition of $G$. The class of $x$ is $\{x\}$ exactly when $x$ commutes with every element, that is, when $x$ lies in the center $Z(G)$. In an abelian group every class has one element.

::: definition def:act-centralizer (Centralizer and normalizer)
Let $G$ be a group.

1. The **centralizer** of $x \in G$ is the set $C_G(x) = \{ g \in G : gx = xg \}$ of the elements that commute with $x$. It is the stabilizer of $x$ under conjugation.
2. The **normalizer** of a subgroup $H$ is the set $N_G(H) = \{ g \in G : gHg^{-1} = H \}$. It is the stabilizer of $H$ when $G$ acts by conjugation on the set of its subgroups.
:::

::: lean def:act-centralizer
:::

Both are subgroups, as stabilizers (@prop:act-stabilizer-subgroup). The center is the intersection of all the centralizers. The normalizer of $H$ contains $H$, and $H$ is normal in $N_G(H)$; $H$ is normal in $G$ exactly when $N_G(H) = G$. The orbit-stabilizer theorem now counts conjugates.

::: proposition prop:act-class-size (Counting conjugates)
Let $G$ be a finite group.

1. The class of $x$ has $[G : C_G(x)]$ elements. In particular its size divides $|G|$.
2. A subgroup $H$ has $[G : N_G(H)]$ conjugates $gHg^{-1}$.
:::

::: proof
Apply @thm:act-orbit-stabilizer to $G$ acting by conjugation, on $G$ for part 1 and on the set of subgroups for part 2.
:::

::: lean prop:act-class-size
:::

::: example ex:act-classes (Conjugacy classes)
1. In $D_4$, with $r$ the quarter turn: the classes are $\{e\}$, $\{r^2\}$, $\{r, r^3\}$, $\{s, r^2 s\}$ and $\{rs, r^3 s\}$, of sizes $1, 1, 2, 2, 2$. For instance $C_{D_4}(r) = \langle r \rangle$ has index 2, and $rsr^{-1} = r^2 s$ (@sec:hom-automorphisms).
2. In $D_n$ with $n$ odd: $\{e\}$, the $(n - 1)/2$ pairs $\{r^k, r^{-k}\}$, and one class of all $n$ reflections. For $D_5$: $10 = 1 + 2 + 2 + 5$.
3. In $D_n$ with $n$ even: $\{e\}$, $\{r^{n/2}\}$, the $(n - 2)/2$ pairs $\{r^k, r^{-k}\}$, and two classes of $n/2$ reflections each. For $D_6$: $12 = 1 + 1 + 2 + 2 + 3 + 3$.
4. In $S_4$ the classes are those of @fig:act-classes-s4. The centralizer of $(1\ 2\ 3)$ is $\langle (1\ 2\ 3) \rangle$, of index $24/3 = 8$, the size of the class of three-cycles.
5. In $S_4$ the normalizer of $\langle (1\ 2\ 3\ 4) \rangle$ is the copy of $D_4$ that contains it, so this cyclic subgroup has $24/8 = 3$ conjugates. Each of them holds two of the six 4-cycles, a 4-cycle and its inverse.
:::

Chapter 6 proves that two permutations in $S_n$ are conjugate exactly when they have the same shape of cycles, for every $n$.

## The class equation

The classes with one element are the elements of the center. Collect them, and pick one element $x_1, \dots, x_k$ from each of the other classes. Since the classes form a partition of $G$, the following equation holds. It is the **class equation** of $G$.

::: theorem thm:act-class-equation (The class equation)
Let $G$ be a finite group, and let $x_1, \dots, x_k$ be one element from each conjugacy class with more than one element. Then
$$ |G| = |Z(G)| + \sum_{i = 1}^{k} [G : C_G(x_i)] , $$ {#eq:act-class-equation}
and each index $[G : C_G(x_i)]$ is greater than 1 and divides $|G|$.
:::

::: proof
The classes partition $G$. The classes with one element are the $\{z\}$ with $z \in Z(G)$, and they give the term $|Z(G)|$. The class of $x_i$ has $[G : C_G(x_i)]$ elements by @prop:act-class-size, and this is greater than 1 by the choice of $x_i$.
:::

::: lean thm:act-class-equation
:::

@fig:act-class-equation-bars draws two class equations. For $S_3$ the equation reads $6 = 1 + 2 + 3$: the center is trivial, the two 3-cycles form a class, and the three transpositions form a class. The equation is a strong condition on the sizes, as the next results and @exr:act-order-p-cubed show.

::: figure fig:act-class-equation-bars {fig=a3-act-class-equation-bars width=0.85}
The class equations of $D_6$ and of $S_4$ as bars. The dark pieces are the center. For $D_6$: $12 = 2 + 2 + 2 + 3 + 3$. For $S_4$: $24 = 1 + 3 + 6 + 6 + 8$.
:::

## Groups of prime power order

::: definition def:act-p-group (p-group)
Let $p$ be a prime. A **p-group** is a finite group whose order is a power $p^k$ of $p$, with $k \geq 0$.
:::

::: lean def:act-p-group
:::

$D_4$ and $Q_8$ are 2-groups of order 8, and $\mathbb{Z}/27$ is a 3-group. When a $p$-group acts on a set, every orbit has a size that divides $p^k$, so every orbit with more than one point has a size divisible by $p$. This gives a congruence.

::: proposition prop:act-fixed-points-mod-p (Fixed points of a p-group)
Let a $p$-group $P$ act on a finite set $X$. Then
$$ |X| \equiv |X^P| \pmod p . $$
:::

::: proof
The orbits partition $X$. The orbits with one point are the points of $X^P$. Every other orbit has size $[P : P_x] > 1$, which divides $|P| = p^k$ (@cor:act-orbit-divides), so it is a multiple of $p$. Hence $|X| - |X^P|$ is a multiple of $p$.
:::

::: lean prop:act-fixed-points-mod-p
:::

::: proposition prop:act-p-group-center (The center of a p-group)
A $p$-group $P$ with $|P| > 1$ has a center with more than one element.
:::

::: proof
Let $P$ act on itself by conjugation. The fixed points are the elements of $Z(P)$, so @prop:act-fixed-points-mod-p gives $|Z(P)| \equiv |P| \equiv 0 \pmod p$. Since $e \in Z(P)$, the center has at least $p$ elements.
:::

::: lean prop:act-p-group-center
:::

::: corollary cor:act-order-p-squared (Groups of order p squared)
Every group of order $p^2$, with $p$ prime, is abelian.
:::

::: proof
Let $|G| = p^2$. By @prop:act-p-group-center, $|Z(G)|$ is $p$ or $p^2$. If it were $p$, then $G/Z(G)$ would have order $p$, so it would be cyclic (@cor:cos-prime-order). But if $G/Z(G)$ is cyclic, then $G$ is abelian (@exr:hom-center-cyclic-quotient), and then $Z(G) = G$, a contradiction. So $Z(G) = G$.
:::

::: lean cor:act-order-p-squared
:::

So the groups of order 4, 9, 25 and 49 are abelian. Order 8 is the first prime power with groups that are not abelian, $D_4$ and $Q_8$; their centers have order 2, as the proposition demands.

::: check chk:act-class-equation
1. Write the class equation of $Q_8$.
2. Find the centralizer of $s$ in $D_4$ and check that its index is the size of the class of $s$.
3. Can a group of order 27 have a center of order 9?
4. Why is the class equation $10 = 1 + 1 + 3 + 5$ impossible?
:::
