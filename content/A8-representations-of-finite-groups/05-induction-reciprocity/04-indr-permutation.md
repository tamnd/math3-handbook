---
title: Permutation characters
---

Let $G$ act on a finite set $X$. The permutation representation $\mathbb{C}X$ of @def:rgal-permutation has a basis $e_x$ with $ge_x = e_{gx}$. The matrix of $g$ is a permutation matrix, and its trace counts the points that $g$ fixes. This section reads such characters as induced characters, and uses reciprocity to decompose them.

## Fixed points

::: definition def:indr-permutation-character (Permutation character)
Let $G$ act on a finite set $X$. The **permutation character** of the action is the character $\pi$ of $\mathbb{C}X$, with
$$ \pi(g) = |\{x \in X : gx = x\}|. $$
:::

::: lean def:indr-permutation-character
:::

Let the action be transitive, let $x_0 \in X$, and let $H$ be the stabilizer of $x_0$. The map $gH \mapsto gx_0$ is a bijection $G/H \to X$, and it commutes with the action of $G$. By @prop:indr-induced-perm,
$$ \pi = \operatorname{Ind}_H^G 1. $$
If the action has several orbits, $\pi$ is the sum of the permutation characters of the orbits. By reciprocity, $\langle \pi, 1 \rangle_G = \langle 1, \operatorname{Res}1 \rangle_H = 1$ for a transitive action. In general, $\langle \pi, 1 \rangle$ is the number of orbits, which is Burnside's lemma (A3, @thm:act-burnside) in the language of characters.

## The rank of an action

The group $G$ acts on $X \times X$ by $g(x, y) = (gx, gy)$. The diagonal $\{(x, x)\}$ is one orbit when $G$ is transitive on $X$.

::: definition def:indr-rank (Rank)
Let $G$ act transitively on a finite set $X$. The **rank of a transitive action** is the number of orbits of $G$ on $X \times X$.
:::

::: lean def:indr-rank
:::

::: definition def:indr-doubly-transitive (Doubly transitive action)
Let $G$ act on a finite set $X$ with $|X| \ge 2$. The action is a **doubly transitive action**, or $2$-transitive, if for any two pairs $(x, y)$ and $(x', y')$ of distinct points there is a $g \in G$ with $gx = x'$ and $gy = y'$.
:::

::: lean def:indr-doubly-transitive
:::

A doubly transitive action is transitive. It has rank $2$: the orbits on $X \times X$ are the diagonal and the set of pairs of distinct points. Conversely, a transitive action of rank $2$ is doubly transitive.

::: proposition prop:indr-rank (The norm of a permutation character)
Let $G$ act transitively on a finite set $X$, with the permutation character $\pi$, and let $H$ be the stabilizer of a point. Then $\langle \pi, \pi \rangle$ is the rank of the action, and it is also the number of orbits of $H$ on $X$.
:::

::: proof
The values of $\pi$ are integers. The element $g$ fixes the pair $(x, y)$ exactly when it fixes $x$ and $y$, so $g$ fixes $\pi(g)^2$ points of $X \times X$. By Burnside's lemma on $X \times X$,
$$ \langle \pi, \pi \rangle = \frac{1}{|G|}\sum_{g \in G}\pi(g)^2 $$
is the number of orbits of $G$ on $X \times X$. For the second claim, use reciprocity with $\pi = \operatorname{Ind}_H^G 1$:
$$ \langle \pi, \pi \rangle_G = \langle 1, \operatorname{Res}\pi \rangle_H = \frac{1}{|H|}\sum_{h \in H}\pi(h). $$
This is the number of orbits of $H$ on $X$, by Burnside's lemma for $H$.
:::

::: lean prop:indr-rank
:::

::: theorem thm:indr-doubly-transitive (Doubly transitive actions) {lean="none: the proof needs that a permutation character of rank 2 is 1 plus an irreducible character, which rests on the decomposition into irreducible characters and is left to a later pass"}
Let $G$ act transitively on a finite set $X$ with $|X| \ge 2$, with the permutation character $\pi$. Then $\pi - 1$ is a character, and it is irreducible exactly when the action is doubly transitive.
:::

::: proof
Since $\langle \pi, 1 \rangle = 1$, the trivial character is a constituent of $\pi$ with multiplicity $1$. So $\theta = \pi - 1$ is a character, of degree $|X| - 1 \ge 1$. Let $r$ be the rank. By @prop:indr-rank,
$$ \langle \theta, \theta \rangle = \langle \pi, \pi \rangle - 2\langle \pi, 1 \rangle + \langle 1, 1 \rangle = r - 2 + 1 = r - 1. $$
By @thm:chor-irreducibility, $\theta$ is irreducible exactly when $r - 1 = 1$, that is, when the action has rank $2$.
:::

The same count gives more. If the rank is $3$, then $\langle \pi, \pi \rangle = 3$ is a sum of squares of multiplicities, one of them $1$ for the trivial character. So $\pi$ is the sum of $1$ and two distinct irreducible characters.

## Computing permutation characters

::: algorithm alg:indr-perm-char (Permutation character and rank)
Input: the classes of $G$ with their sizes and a representative of each, as permutations of a finite set that contains $X$, and the points of $X$. Output: the permutation character $\pi$ on the classes, and $\langle \pi, \pi \rangle$.

1. Start with $s = 0$.
2. For each class $C$ with the representative $g$, count the points $x \in X$ with $gx = x$. This is $\pi(C)$. Add $|C|\,\pi(C)^2$ to $s$.
3. Return $\pi$ and $s/|G|$.
:::

```go file=examples/A8/induce/induce.go region=perm-char
pi := make([]characters.Cyc, len(cl.Rep))
var sum int64
for c, x := range cl.Rep {
    var fixed int64
    for _, p := range pts {
        if cl.G.Elems[x][p] == p {
            fixed++
        }
    }
    pi[c] = characters.Int(m, fixed)
    sum += int64(cl.Size[c]) * fixed * fixed
}
return pi, sum / int64(len(cl.G.Elems))
```

The cost is one test for each class and each point. A test of the package computes the action of $S_5$ on the $10$ pairs of points, which is @exr:indr-compute.

## Three actions of $S_4$

We use the classes $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3\ 4)$ of sizes $1, 6, 3, 8, 6$, and the five irreducible characters of $S_4$ from @sec:chor-decompose. @fig:indr-permutation shows three actions, and the objects that $(1\ 2)$ fixes.

::: figure fig:indr-permutation {fig=a8-indr-permutation width=0.95}
Three actions of $S_4$ on parts of a tetrahedron with the vertices $1, 2, 3, 4$: on the vertices, on the edges, and on the three pairs of opposite edges. The objects that $(1\ 2)$ fixes are drawn in the accent color. Below each action are its permutation character on the five classes and its rank.
:::

On the four points, $\pi = 4, 2, 0, 1, 0$ and $\langle \pi, \pi \rangle = \frac{1}{24}(16 + 6 \cdot 4 + 8 \cdot 1) = 2$. The action of $S_n$ on $\{1, \dots, n\}$ is doubly transitive for $n \ge 2$, so $\pi - 1$ is irreducible. For $S_4$ this is $\chi_3$.

On the six edges, $\pi = 6, 2, 2, 0, 0$ and $\langle \pi, \pi \rangle = \frac{1}{24}(36 + 6 \cdot 4 + 3 \cdot 4) = 3$. The three orbits on ordered pairs of edges are visible in @fig:indr-rank: two equal edges ($6$ pairs), two edges with a common vertex ($24$ pairs), and two opposite edges ($6$ pairs). The stabilizer of the edge $\{1, 2\}$ is $\{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$. Its orbits on the edges are $\{1, 2\}$, $\{3, 4\}$, and the four other edges. So $\pi$ is the sum of $1$ and two distinct irreducible characters. @sec:chor-decompose found them: $\pi = 1 + \chi_2 + \chi_3$.

::: figure fig:indr-rank {fig=a8-indr-rank width=0.95}
The orbits of $S_4$ on ordered pairs. Left: the $16$ pairs $(i, j)$ of points, in two orbits, $i = j$ and $i \ne j$. Right: the $36$ pairs of edges, in three orbits: equal edges, edges with a common vertex, and opposite edges. Each orbit has its own color, and the counts are the sizes of the orbits.
:::

On the three pairs of opposite edges, $\pi = 3, 1, 3, 0, 1$, and $\langle \pi, \pi \rangle = \frac{1}{24}(9 + 6 + 27 + 6) = 2$. So this action of $S_4$ is doubly transitive, and $\pi - 1 = 2, 0, 2, -1, 0 = \chi_2$.

## The Sylow subgroups of $A_5$

The group $A_5$ has $24$ elements of order $5$, so it has $6$ subgroups of order $5$, and $A_5$ acts on them by conjugation. The action is transitive by the second Sylow theorem (A3, @thm:syl-second). By the third Sylow theorem (A3, @thm:syl-third), the stabilizer $N(P)$ of one of them, $P$, has the order $60/6 = 10$. Its elements are the $5$ elements of $P$ and $5$ elements of order $2$.

An element $g$ fixes the subgroup $Q$ exactly when $g \in N(Q)$. The $6$ normalizers contain $6 \cdot 5 = 30$ pairs of an involution and a normalizer. The $15$ involutions of $A_5$ are conjugate, so each lies in $2$ normalizers. An element of order $3$ lies in no normalizer, since $3$ does not divide $10$. An element of order $5$ lies only in the normalizer of the subgroup that it generates. On the classes of $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3\ 4\ 5)$ and $(1\ 3\ 5\ 2\ 4)$, of sizes $1, 15, 20, 12, 12$,
$$ \pi = 6, 2, 0, 1, 1, \qquad \langle \pi, \pi \rangle = \tfrac{1}{60}(36 + 15 \cdot 4 + 12 + 12) = 2. $$
So the action is doubly transitive, and $\pi - 1 = 5, 1, -1, 0, 0$ is an irreducible character of degree $5$ of $A_5$. It is a row of the table of $A_5$ in Chapter 4.

## Lines in a plane over a finite field

Let $q$ be a prime power, and let $\mathrm{GL}_2(\mathbb{F}_q)$ act on the $q + 1$ lines through $0$ in $\mathbb{F}_q^2$. Two distinct lines $\langle u \rangle$ and $\langle v \rangle$ give a basis $u, v$, and each basis can be sent to each other basis. So the action is doubly transitive, and $\pi - 1$ is an irreducible character of degree $q$.

For $q = 3$, there are $4$ lines and $|\mathrm{GL}_2(\mathbb{F}_3)| = 48$ (@fig:indr-lines). The stabilizer of the line $\langle (1, 0) \rangle$ is the group of upper triangular matrices, of order $2 \cdot 2 \cdot 3 = 12$, and $48/12 = 4$. A matrix fixes a line exactly when the line is spanned by an eigenvector. The matrices $\pm I$ fix all $4$ lines. The $12$ matrices with the eigenvalues $1$ and $-1$ fix $2$ lines. The $16$ matrices with one eigenvalue and one eigenline fix $1$ line, and the $18$ matrices with no eigenvalue in $\mathbb{F}_3$ fix none. Then $\langle \pi, \pi \rangle = \frac{1}{48}(2 \cdot 16 + 12 \cdot 4 + 16) = 2$, as the theorem predicts. The kernel of the action is $\{I, -I\}$, so the action gives a map onto a subgroup of order $24$ of $S_4$, which is $S_4$.

::: figure fig:indr-lines {fig=a8-indr-lines width=0.8}
The nine points of $\mathbb{F}_3^2$ and the four lines through $0$. The matrix $U = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ fixes the line $\langle (1, 0) \rangle$, drawn in the accent color, and permutes the other three lines in a cycle, as the arrows show. So $\pi(U) = 1$.
:::

::: check chk:indr-permutation
1. The stabilizer in $S_4$ of the pair $\{\{1, 2\}, \{3, 4\}\}$ of opposite edges has order $8$. Find its orbits on the three pairs, and the rank of the action.
2. Find the rank of the action of $C_n$ on itself by left multiplication.
3. Let $G$ act doubly transitively on a set of $n$ points. Show that $n(n - 1)$ divides $|G|$.
:::
