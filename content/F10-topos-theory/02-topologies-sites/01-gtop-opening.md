---
title: Covers without points
---

This section looks at one rule of gluing in two settings. The first setting is the line, where the rule is the sheaf condition of F6. The second is a ring, where there are no points to look at. The same three facts about covers appear in both.

## Gluing on the line

Let $U \subseteq \mathbb{R}$ be open, and let $C(U)$ be the set of continuous functions $U \to \mathbb{R}$. Open sets $U_i \subseteq U$ *cover* $U$ if their union is $U$. By @def:shv-sheaf, the presheaf $C$ is a sheaf on $\mathbb{R}$. Let $(U_i)_{i \in I}$ cover $U$, and let $s_i \in C(U_i)$ agree on each $U_i \cap U_j$. Then there is exactly one $s \in C(U)$ whose restriction to each $U_i$ is $s_i$.

Look at what this statement uses. It uses the open sets, the inclusions between them, and the restriction of a function to a smaller open set. These are the presheaf $C$ on the poset $\mathsf{Open}(\mathbb{R})$ of @def:shv-open-sets. Besides this, it uses one more piece of information: which families $(U_i)$ cover which $U$. The points of $\mathbb{R}$ enter only through this piece. So if we know the covers, we can state the sheaf condition and forget the points.

The covers of open sets have three properties, which @fig:gtop-opening shows.

1. *The whole set covers itself.* The family with one member $U$ covers $U$.
2. *A cover restricts.* If $(U_i)$ covers $U$ and $V \subseteq U$ is open, then $(U_i \cap V)$ covers $V$. Indeed, each point of $V$ lies in some $U_i$, so in $U_i \cap V$.
3. *A cover of the members is a cover.* If $(U_i)$ covers $U$ and each $(U_{ij})_j$ covers $U_i$, then all the $U_{ij}$ cover $U$.

In the figure, the interval $U = (0, 4)$ has the cover by $U_1 = (0, 1.8)$, $U_2 = (1.2, 3)$ and $U_3 = (2.4, 4)$. The interval $V = (0.6, 2)$ meets only $U_1$ and $U_2$. The trace $U_3 \cap V$ is empty, and the empty set may stay in the family. In part (c) each $U_i$ is covered by two shorter intervals, and the six intervals cover $U$.

A sheaf glues along covers, and the three facts are what make gluing consistent. Fact 2 lets us compare two sections on a smaller set. Fact 3 lets us glue in two steps: first on each $U_i$, then on $U$. Section 2.6 shows that the sheaf condition on a site uses exactly these steps.

## Gluing in a ring

Now take the ring $\mathbb{Z}$, and the two rings
$$ \mathbb{Z}[1/2] = \{ a / 2^k : a \in \mathbb{Z}, k \ge 0 \} , \qquad \mathbb{Z}[1/3] = \{ b / 3^m : b \in \mathbb{Z}, m \ge 0 \} $$
inside $\mathbb{Q}$. Let $x = a / 2^k$ and $y = b / 3^m$ be equal as rational numbers. Then $a \cdot 3^m = b \cdot 2^k$. The power $2^k$ divides $a \cdot 3^m$ and has no common factor with $3^m$, so it divides $a$. Hence $x$ is an integer. Conversely, an integer lies in both rings. So the integers are exactly the pairs $(x, y)$ that agree.

Read this as a gluing rule. The ring $\mathbb{Z}$ plays the part of $U$. The rings $\mathbb{Z}[1/2]$ and $\mathbb{Z}[1/3]$ play the parts of $U_1$ and $U_2$. The ring $\mathbb{Z}[1/6]$, where both $2$ and $3$ are invertible, plays the part of $U_1 \cap U_2$. The maps of restriction are the inclusions $\mathbb{Z} \to \mathbb{Z}[1/2] \to \mathbb{Z}[1/6]$. They go in the direction opposite to the inclusions of open sets, so the site is the opposite of a category of rings.

What makes the two rings a cover? The argument above used that $2$ and $3$ have no common factor. In the language of ideals, $3 - 2 = 1$, so the ideal $(2, 3)$ is the whole ring. In general, for a commutative ring $R$ and elements $f_1, \dots, f_n$ with $(f_1, \dots, f_n) = R$, we will say that the rings $R[1/f_i]$ cover $R$. Section 2.8 defines $R[1/f]$ for every ring and proves the three facts:

1. $R[1/1] \cong R$, so $R$ covers itself.
2. A ring map $\varphi \colon R \to S$ carries a cover of $R$ to a cover of $S$, by the elements $\varphi(f_i)$. This is the restriction of a cover.
3. A cover of each $R[1/f_i]$ gives a cover of $R$.

Here there is no space and no point. The objects are rings, and the "covers" are a choice of families of ring maps. The next sections build the theory of gluing on this kind of data. A space of points for a ring exists, and A7 and G13 study it; this volume does not use it.

## The plan of the chapter

The covers of a space are families of open sets. The theory becomes simpler if we replace a family by the sieve that it generates. This is the set of the open sets that lie inside some member. Section 2.2 recalls sieves from Chapter 1 and adds the sieve of a family. Section 2.3 states the three facts for sieves. Section 2.4 goes back to families, since covers in practice are given as families.

::: check chk:gtop-opening
1. Do the intervals $(0, 2)$ and $(2, 4)$ cover $(0, 4)$? Find continuous functions on them that agree where the two intervals meet, and that are not the restrictions of one continuous function on $(0, 4)$.
2. The empty family covers the empty open set. Which element of $C(\varnothing)$ does the sheaf condition give for it?
3. Find integers $u$ and $v$ with $u \cdot 4 + v \cdot 9 = 1$. Why do $\mathbb{Z}[1/4]$ and $\mathbb{Z}[1/9]$ give the same gluing as $\mathbb{Z}[1/2]$ and $\mathbb{Z}[1/3]$?
4. Do the rings $\mathbb{Z}[1/2]$ and $\mathbb{Z}[1/6]$ cover $\mathbb{Z}$? Give a rational number in both that is not an integer.
:::
