---
title: Multiply transitive groups
---

The two shuffles of twelve cards bring any five cards to any five places, and in one way only. This is far more than transitivity. In this section we count how many points a group can move at will, and we meet the best family of examples after $S_n$ and $A_n$.

## Moving several points

::: definition def:prim-multiply-transitive (k-transitive and sharply k-transitive) {lean="none: Mathlib has multiply pretransitive actions, and the tie is not made yet"}
Let $G$ act on $X$ with $|X| = n$, and let $1 \le k \le n$. The action is *$k$-transitive* if for any two sequences $(x_1, \dots, x_k)$ and $(y_1, \dots, y_k)$ of different points there is a $g \in G$ with $gx_i = y_i$ for all $i$. It is a **sharply k-transitive action** if there is always exactly one such $g$. A **multiply transitive action** is one that is $k$-transitive for some $k \ge 2$.
:::

So 1-transitive means transitive, and sharply 1-transitive means regular. A $k$-transitive action is also $j$-transitive for all $j \le k$. It is usually tested one point at a time.

::: lemma lem:prim-one-point-more (One point at a time) {lean="none: Mathlib has it for point stabilizers, and the tie is not made yet"}
Let $1 \le j < k \le n$, and let $G$ act on a set $X$ of $n$ points.

1. Let $Y$ be a set of $j$ points. The action is $k$-transitive if and only if it is $j$-transitive and $G_{(Y)}$ is $(k - j)$-transitive on $X \setminus Y$.
2. If the action is $k$-transitive, then $|G|$ is a multiple of $n(n - 1) \cdots (n - k + 1)$. A faithful $k$-transitive action is sharply $k$-transitive if and only if $|G|$ is equal to this number.
:::

::: proof
For 1, fix an order $(y_1, \dots, y_j)$ of $Y$. If the action is $k$-transitive, look at sequences of $k$ points that start with $y_1, \dots, y_j$. An element that sends one of them to another lies in $G_{(Y)}$, so $G_{(Y)}$ is $(k - j)$-transitive on the rest. Conversely, let $(x_1, \dots, x_k)$ be any sequence of different points. By $j$-transitivity some $g$ sends its first $j$ points to $y_1, \dots, y_j$. Then an element of $G_{(Y)}$ sends the other $k - j$ images to any prescribed points outside $Y$. So every sequence can be moved to one fixed sequence, and hence to any other.

For 2, $G$ acts transitively on the $n(n - 1) \cdots (n - k + 1)$ sequences of $k$ different points. By the orbit-stabilizer theorem this number divides $|G|$. The quotient is the order of the stabilizer of a sequence. The action on sequences is regular if and only if this order is 1.
:::

The group $S_n$ is sharply $n$-transitive on $n$ points. It is also sharply $(n - 1)$-transitive, because the image of the last point is no choice. The group $A_n$ with $n \ge 3$ is sharply $(n - 2)$-transitive. Among the two permutations of $n$ points that send $n - 2$ given points to given images, one is even and the other one is odd. By Section 1.1 the group of the two shuffles $r$ and $s$ is sharply 5-transitive on 12 points.

These are strong demands, and examples are rare. Jordan proved in 1872 that for $k \ge 4$ a sharply $k$-transitive group is $S_k$, $S_{k+1}$ or $A_{k+2}$, or $k = 4$ and $n = 11$, or $k = 5$ and $n = 12$ [@jordan1872; @dixon1996, Chapter 7]. The classification of the finite simple groups gives more: a 6-transitive group on $n$ points contains $A_n$. No proof without the classification is known. We do not prove these results and do not use them. @exr:prim-sharply-four treats the first step of Jordan's theorem.

## Fractional linear maps

For $k = 3$ there is an infinite family. Let $\mathbb{F}_q$ be the field with $q$ elements, where $q$ is a power of a prime. The space $\mathbb{F}_q^2$ has $q^2 - 1$ nonzero vectors, and each line through 0 contains $q - 1$ of them. So there are $q + 1$ lines through 0. The set of these lines is the *projective line* over $\mathbb{F}_q$. Name the line of the vector $(x, 1)$ by $x \in \mathbb{F}_q$ and the line of $(1, 0)$ by $\infty$. An invertible matrix permutes the lines, by

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix} \colon \ x \mapsto \frac{ax + b}{cx + d} , \qquad ad - bc \ne 0 .
$$ {#eq:prim-fractional}

Here $x = -d/c$ goes to $\infty$, and $\infty$ goes to $a/c$, which is $\infty$ for $c = 0$. A matrix fixes every line if and only if it is a multiple of the identity: if $(1, 0)$, $(0, 1)$ and $(1, 1)$ go to multiples of themselves, the matrix is diagonal with equal entries. The group $\mathrm{PGL}_2(q)$ is the quotient of $\mathrm{GL}_2(q)$ by these $q - 1$ matrices. It acts faithfully on the $q + 1$ lines.

::: proposition prop:prim-pgl2 (A sharply 3-transitive group) {lean="none: not in Mathlib"}
The group $\mathrm{PGL}_2(q)$ is sharply 3-transitive on the $q + 1$ lines through $0$ in $\mathbb{F}_q^2$. Its order is $(q + 1)q(q - 1)$.
:::

::: proof
Let $\ell_1, \ell_2, \ell_3$ be three different lines, and let $w \in \ell_3$ be a nonzero vector. Nonzero vectors of $\ell_1$ and $\ell_2$ form a basis, so $w = u_1 + u_2$ with $u_1 \in \ell_1$ and $u_2 \in \ell_2$. Neither $u_1$ nor $u_2$ is 0, since $\ell_3$ is different from $\ell_1$ and $\ell_2$. So the three lines give a basis $u_1, u_2$ such that $u_1 + u_2$ spans the third line. Another choice of $w$ is a multiple $tw$, and it gives the basis $tu_1, tu_2$. So the basis is unique up to a common factor.

Let $\ell_1', \ell_2', \ell_3'$ be three more different lines with the basis $u_1', u_2'$. The linear map with $u_i \mapsto u_i'$ sends $\ell_i$ to $\ell_i'$ for $i = 1, 2, 3$. If $A$ is any linear map that does this, then $Au_1, Au_2$ is a basis of the kind that belongs to $\ell_1', \ell_2', \ell_3'$. So $Au_i = tu_i'$ with one factor $t$, and all such $A$ give the same element of $\mathrm{PGL}_2(q)$. The order follows from @lem:prim-one-point-more.
:::

For small $q$ we find groups that we know. For $q = 2$ and $q = 3$ the orders are 6 and 24, so $\mathrm{PGL}_2(2) \cong S_3$ and $\mathrm{PGL}_2(3) \cong S_4$. The group $\mathrm{PGL}_2(4)$ has 60 elements and acts faithfully on 5 points. It has index 2 in $S_5$, so it is $A_5$ by @cor:alt-normal-sn. The first new group is $\mathrm{PGL}_2(5)$.

::: example ex:prim-pgl-five (Six points and 120 elements)
The group $\mathrm{PGL}_2(5)$ acts on $0, 1, 2, 3, 4, \infty$ and has $6 \cdot 5 \cdot 4 = 120$ elements. We look for the one with $0 \mapsto 1$, $1 \mapsto 3$ and $\infty \mapsto 0$. As $\infty$ goes to $0$, the map is $x \mapsto b/(cx + d)$, and we can take $b = 1$. From $0 \mapsto 1$ we get $d = 1$, and from $1 \mapsto 3$ we get $c + 1 = 1/3 = 2$. So it is $x \mapsto 1/(x + 1)$. The other images are now forced: $2 \mapsto 2$, $3 \mapsto 4$ and $4 \mapsto \infty$, see @fig:prim-projective-line.

The map $x \mapsto x + 1$ is a 5-cycle that fixes $\infty$. The map $x \mapsto 2x$ is a 4-cycle that fixes $0$ and $\infty$. No element other than 1 fixes three points. In particular the group contains no transposition and no 3-cycle. So it has index 6 in $S_6$ and is not one of the six point stabilizers, because it is transitive. @exr:prim-s5-in-s6 shows that it is isomorphic to $S_5$.
:::

::: figure fig:prim-projective-line {fig=a15-prim-projective-line width=0.85}
The projective line over $\mathbb{F}_5$ with its six points, and the element $x \mapsto 1/(x + 1)$ of $\mathrm{PGL}_2(5)$. The three solid arrows show the images $0 \mapsto 1$, $1 \mapsto 3$ and $\infty \mapsto 0$ that we choose. They determine the map. The dashed arrows and the dashed loop at 2 show the other three images.
:::

::: example ex:prim-shuffles-pgl (The six pairs of the perfect shuffles)
The two perfect shuffles $o$ and $i$ of @eq:prim-perfect-shuffles permute the six pairs $\{t, 11 - t\}$ with $0 \le t \le 5$. From the formulas, $o$ fixes the pair of $0$ and moves the others in the cycle $1 \to 2 \to 4 \to 3 \to 5 \to 1$. The shuffle $i$ moves the pairs in the cycle $0 \to 1 \to 3 \to 4 \to 2 \to 5 \to 0$. Give the pair of 0 the new name $\infty$, and give the pairs of $1, 2, 4, 3, 5$ the names $0, 1, 2, 3, 4$. Then $o$ becomes $x \mapsto x + 1$. In the new names $i$ is $\infty \to 0 \to 3 \to 2 \to 1 \to 4 \to \infty$, and this is $x \mapsto 3/(x + 1)$. So the group on the six pairs lies in $\mathrm{PGL}_2(5)$. The program finds that it has 120 elements, so it is all of $\mathrm{PGL}_2(5)$.
:::

## Regular normal subgroups

A 2-transitive group is primitive by @prop:prim-two-transitive. So each minimal normal subgroup of it is one of the types in @thm:prim-two-minimal. If the subgroup is regular, high transitivity leaves little room.

::: theorem thm:prim-regular-normal (Regular normal subgroups) {lean="none: not in Mathlib"}
Let $G$ be a $k$-transitive permutation group on $X$ with $k \ge 2$, and let $N$ be a regular normal subgroup of $G$.

1. $N$ is an elementary abelian $p$-group for a prime $p$.
2. If $k \ge 3$, then $p = 2$ or $|N| = 3$.
3. If $k \ge 4$, then $|X| = 4$ and $G = \operatorname{Sym}(X) \cong S_4$.
:::

::: proof
Fix a point $x$ and name the point $ux$ by $u \in N$. As in the proof of @thm:prim-affine, an element $g \in G_x$ sends $ux$ to $(gug^{-1})x$. So in the new names $G_x$ acts on $N$ by automorphisms. By @lem:prim-one-point-more it is $(k - 1)$-transitive on the set $N \setminus \{1\}$. An automorphism respects equations, and this gives the restrictions.

For 1, any two elements of $N \setminus \{1\}$ are related by an automorphism, so they have the same order. This order is a prime $p$, since a power of an element of composite order has a smaller order. So $N$ is a $p$-group, and $Z(N) \ne 1$ by @prop:act-p-group-center. The center is characteristic, so it contains all elements of $N \setminus \{1\}$ together with one of them. Hence $N$ is abelian.

For 2, let $u \ne 1$ and $p \ne 2$. Then $u^{-1} \ne u$. An element of $G_x$ that fixes $u$ also fixes $u^{-1}$. But the stabilizer of $u$ in $G_x$ is transitive on $N \setminus \{1, u\}$. So this set is $\{u^{-1}\}$, and $|N| = 3$.

For 3, $|N| = |X| \ge 4$, so $p = 2$ by part 2. Let $u \ne v$ be in $N \setminus \{1\}$. An element of $G_x$ that fixes $u$ and $v$ also fixes $uv$, and $uv$ is none of $1, u, v$. The stabilizer of $u$ and $v$ in $G_x$ is transitive on $N \setminus \{1, u, v\}$. So this set is $\{uv\}$, and $|X| = 4$. A 4-transitive group on 4 points is the full symmetric group.
:::

All cases occur. The affine maps $x \mapsto ax + b$ of $\mathbb{F}_q$ with $a \ne 0$ are sharply 2-transitive, and the translations are the regular normal subgroup. The group $\mathrm{AGL}(V)$ of a space over $\mathbb{F}_2$ of dimension at least 2 is 3-transitive (@exr:prim-agl-two). The exception $|N| = 3$ is $S_3$ on three points.

## A test for simple groups

If a group has no regular normal subgroup, then a simple point stabilizer makes the whole group simple. In this way simplicity climbs from a small group to a larger one.

::: proposition prop:prim-simple-stabilizer (Simple stabilizers) {lean="none: not in Mathlib in this form"}
Let $G$ be a primitive permutation group on $X$ without a regular normal subgroup. If $G_x$ is simple for a point $x$, then $G$ is simple.
:::

::: proof
Let $N \ne 1$ be a normal subgroup of $G$. By @thm:prim-normal-transitive it is transitive, so $G = NG_x$ by @lem:prim-transitive. The group $N \cap G_x$ is normal in $G_x$. If it is 1, then $N$ is regular, which is excluded. So it is $G_x$, and then $G_x \le N$ and $G = NG_x = N$.
:::

::: example ex:prim-an-simple (Alternating groups once more)
Suppose we know that $A_5$ is simple (@thm:alt-a5-simple). The group $A_6$ is 4-transitive on 6 points, and the stabilizer of a point is $A_5$. By @thm:prim-regular-normal a 4-transitive group with a regular normal subgroup has degree 4. So $A_6$ has none, and it is simple. In the same way $A_7$ is simple because $A_6$ is, and so on for all $n \ge 6$. This is a second proof of @thm:alt-an-simple, and it does not touch a single 3-cycle. The step from $A_4$ to $A_5$ fails, since $A_4$ is not simple.
:::

::: check chk:prim-multiple
1. How many elements of $\mathrm{PGL}_2(7)$ fix no point, one point, two points of the eight points of the projective line? Use that the group is sharply 3-transitive and that the elements with only one fixed point are the conjugates of $x \mapsto x + b$ with $b \ne 0$.
2. Find the element of $\mathrm{PGL}_2(5)$ that exchanges $0$ and $\infty$ and fixes $1$.
3. Can a 4-transitive group of degree 9 have a normal subgroup of order 9?
:::
