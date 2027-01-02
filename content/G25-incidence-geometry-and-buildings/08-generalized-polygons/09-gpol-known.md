---
title: Symmetry and what is known
---

@sec:gpol-free showed that generalized polygons without any symmetry exist for each $n \ge 3$. So a classification needs more hypotheses. The hypothesis that works best is a condition of symmetry that Tits introduced: the Moufang condition. For projective planes it is the condition of @def:ndpl-moufang. In this section we define it for all polygons, we prove that for planes it agrees with the old definition, and we state what is known. We end with the known finite polygons and the open questions, with the dates of the sources.

## Roots and apartments

Let $\mathcal{G}$ be a weak generalized $n$-gon. A root is a path $\alpha = (x_0, x_1, \dots, x_n)$ of length $n$ without return in the incidence graph. By part 3 of @lem:gpol-paths, $d(x_i, x_j) = |i - j|$ for all $i$ and $j$, since each part of $\alpha$ is a path without return of length at most $n$. In particular the ends $x_0$ and $x_n$ are opposite. An apartment contains $\alpha$ if all vertices $x_i$ and all edges $\{x_{i - 1}, x_i\}$ lie on the cycle. The next lemma counts these apartments.

::: lemma lem:gpol-root (Apartments through a root) {lean="none: this library has not stated it yet"}
Let $\mathcal{G}$ be a weak generalized $n$-gon, and let $\alpha = (x_0, \dots, x_n)$ be a root. For each neighbour $y$ of $x_0$ with $y \ne x_1$ there is exactly one apartment that contains $\alpha$ and the edge $\{y, x_0\}$. Each apartment that contains $\alpha$ arises in this way from exactly one $y$.
:::

::: proof
Let $y$ be a neighbour of $x_0$ with $y \ne x_1$. The incidence graph is bipartite, and $y$ and $x_0$ are of different kinds. So $d(y, x_n)$ and $d(x_0, x_n) = n$ have different parity. Also $d(y, x_n) \ge n - 1$, since $y$ and $x_0$ are neighbours, and $d(y, x_n) \le n$, since the diameter is $n$. So $d(y, x_n) = n - 1$. By part 3 of @lem:gpol-paths there is exactly one path $y = w_0, w_1, \dots, w_{n - 1} = x_n$ of length $n - 1$ from $y$ to $x_n$.

We show that no $w_i$ with $0 \le i \le n - 2$ is a vertex of $\alpha$. Suppose that $w_i = x_j$. Then $d(x_j, x_n) = n - j$, and $d(w_i, x_n) = n - 1 - i$, since $w_i, \dots, w_{n - 1}$ is a shortest path. So $j = i + 1 \ge 1$. Now look at the two paths
$$ x_j, \ x_{j - 1}, \ \dots, \ x_0, \ y \qquad \text{and} \qquad w_i, \ w_{i - 1}, \ \dots, \ w_0 = y . $$
Both go from $x_j = w_i$ to $y$. The first is without return, since $y \ne x_1$, and its length $j + 1 = i + 2$ is at most $n$. By part 3 of @lem:gpol-paths, $d(x_j, y) = i + 2$. But the second path has length $i$. This is a contradiction.

So the closed path
$$ x_0, \ x_1, \ \dots, \ x_n = w_{n - 1}, \ w_{n - 2}, \ \dots, \ w_0 = y, \ x_0 $$
has $2n$ different vertices: the $n + 1$ vertices of $\alpha$ and the $n - 1$ vertices $w_0, \dots, w_{n - 2}$, which are different from each other and not on $\alpha$. It is a cycle of length $2n$, so it is an apartment, and it contains $\alpha$ and the edge $\{y, x_0\}$.

Conversely, let $A$ be an apartment that contains $\alpha$. On the cycle $A$ the vertex $x_0$ has two neighbours. One is $x_1$; we call the other one $y$, so $y \ne x_1$. Go around $A$ from $x_n$ away from $x_{n - 1}$. This gives a path $x_n = v_0, v_1, \dots, v_n = x_0$ of length $n$, with $v_{n - 1} = y$. Its part $v_{n - 1}, \dots, v_0$ is a path of length $n - 1$ from $y$ to $x_n$. Since $d(y, x_n) = n - 1$, it is the unique path $w$ of the first part. So $A$ is the apartment that we built from $y$. The vertex $y$ is determined by $A$, as the neighbour of $x_0$ on $A$ other than $x_1$.
:::

Let $g$ be a collineation that fixes each vertex of $\alpha$. It maps each apartment that contains $\alpha$ to an apartment that contains $\alpha$. It maps the apartment of $y$ to the apartment of $g(y)$, since $g(y)$ is the neighbour of $x_0$ on the image other than $x_1$. So a group of such collineations is transitive on the apartments that contain $\alpha$ if and only if it is transitive on the neighbours of $x_0$ other than $x_1$.

## Moufang polygons

::: definition def:gpol-moufang (Moufang polygon) {lean="none: Mathlib has no collineation groups of a geometry; the tie waits for Math3/G25/Ch08GeneralizedPolygons.lean"}
Let $\mathcal{G}$ be a generalized $n$-gon with $n \ge 3$. For a root $\alpha = (x_0, \dots, x_n)$, let $U_\alpha$ be the group of the collineations that fix each element incident with at least one of the inner elements $x_1, \dots, x_{n - 1}$. The geometry $\mathcal{G}$ is a **Moufang polygon** if for each root $\alpha$ the group $U_\alpha$ acts transitively on the apartments that contain $\alpha$.
:::

The group $U_\alpha$ is called the root group of $\alpha$. Its elements fix $x_0, \dots, x_n$: each $x_i$ is incident with an inner element, since $n \ge 3$. So by @lem:gpol-root, $\mathcal{G}$ is a Moufang polygon if and only if for each root $\alpha$ the group $U_\alpha$ is transitive on the neighbours of $x_0$ other than $x_1$. This second form is the definition of Boelaert and De Medts [@boelaertdemedts2012, §2.1]. They also state that $U_\alpha$ acts freely on this set, and that the first form is equivalent to it. Radu gives the same condition in the language of buildings [@radu2016, §2.2]. Cameron writes that the Moufang condition generalizes the existence of central collineations in projective planes [@cameronpps, §8.8]. The next proposition makes this exact.

::: proposition prop:gpol-moufang-plane (Moufang triangles) {lean="none: this library has not stated it yet"}
A projective plane is a Moufang polygon, as a generalized $3$-gon, if and only if it is a Moufang plane in the sense of @def:ndpl-moufang.
:::

::: proof
By @prop:gpol-three the projective plane $\Pi$ is a generalized $3$-gon. A root $\alpha = (x_0, x_1, x_2, x_3)$ has the inner elements $x_1$ and $x_2$. One of them is a point $C$ and the other is a line $l$ through $C$. The elements incident with $x_1$ or $x_2$ are the points of $l$ and the lines through $C$. So $U_\alpha$ is the group $\Gamma(C, l)$ of the collineations that fix each point of $l$ and each line through $C$, as in @def:dsrg-transitive. By the remark after @def:gpol-moufang, the root $\alpha$ satisfies the condition if and only if $\Gamma(C, l)$ is transitive on the neighbours of $x_0$ other than $x_1$. There are two kinds of roots.

First kind: $x_1 = l$ and $x_2 = C$. Then $x_0$ is a point $P$ of $l$ with $P \ne C$, and $x_3$ is a line $m$ through $C$ with $m \ne l$. The neighbours of $x_0$ other than $x_1$ are the lines through $P$ other than $l$. Each such line $k$ meets $m$ in a point $k \cap m$. This point is not $C$, since the only line through $P$ and $C$ is $l$. The map $k \mapsto k \cap m$ is a bijection from the lines through $P$ other than $l$ onto the points of $m$ other than $C$; its inverse maps $Q$ to the line $PQ$. Each $g \in \Gamma(C, l)$ fixes $P$ and $m$, so $g(k) \cap m = g(k \cap m)$. So the condition for $\alpha$ holds if and only if $\Gamma(C, l)$ is transitive on the points of $m$ other than $C$. These are the points of $m$ that are not $C$ and not on $l$, since $m \cap l = C$.

Second kind: $x_1 = C$ and $x_2 = l$. Then $x_0$ is a line $m$ through $C$ with $m \ne l$. The neighbours of $x_0$ other than $x_1$ are the points of $m$ other than $C$. So the condition for $\alpha$ holds if and only if $\Gamma(C, l)$ is transitive on these points.

For a flag $(C, l)$, each line $m \ne l$ through $C$ occurs in a root of each kind: the second kind is $(m, C, l, P)$ for any point $P \ne C$ of $l$, and the first kind is $(P, l, C, m)$. So the conditions for all roots with the inner elements $C$ and $l$ say this: for each line $m \ne l$ through $C$, the group $\Gamma(C, l)$ is transitive on the points of $m$ that are not $C$ and not on $l$. This is the condition that $\Pi$ is $(C, l)$-transitive. So $\Pi$ is a Moufang polygon if and only if it is $(C, l)$-transitive for each line $l$ and each point $C$ on $l$, that is, if and only if it is a Moufang plane.
:::

So each Desarguesian plane is a Moufang $3$-gon, by @cor:dsrg-all, and so is the plane over an alternative division ring of @thm:ndpl-moufang. A finite Moufang plane is Desarguesian, by the theorem of Artin and Zorn that @sec:ndpl-moufang quotes. The Hughes planes have no $(C, l)$-transitivity at all (@sec:ndpl-classes), so they are not Moufang $3$-gons. So among the projective planes, the Moufang condition picks out the planes with the most symmetry.

For $n \ge 4$ the Moufang condition is a strong restriction. Here is the result, stated here and not proved.

::: theorem thm:gpol-moufang-types (Moufang polygons) {lean="none: stated, not proved in this book"}
Let $\mathcal{G}$ be a Moufang $n$-gon. Then $n = 3$, $4$, $6$ or $8$. Each Moufang polygon comes from an absolutely simple linear algebraic group of relative rank $2$, or from a corresponding classical group or a group of mixed type.
:::

Boelaert and De Medts state the theorem in this form and attribute it to Tits and Weiss [@boelaertdemedts2012, Theorem 2.1]. They write that Tits and Weiss finished the classification of the Moufang polygons in 2000, and that its hardest part is the case of the quadrangles. Cameron states the restriction on $n$ and names Tits and Weiss [@cameronpps, §8.8]. We did not open the book of Tits and Weiss. The theorem holds for infinite polygons too. So it gives a first consequence for the free polygons of @sec:gpol-free: for $n = 5$, $7$ and each $n \ge 9$, the free polygon $\mathcal{F}_n$ is a generalized $n$-gon that is not a Moufang polygon.

The theorem of Feit and Higman in Chapter 9 leaves the same numbers for finite polygons, without any symmetry: a finite generalized $n$-gon has $n = 3$, $4$, $6$ or $8$. The two theorems have different proofs. Chapter 9 uses the eigenvalues of a matrix, and the classification of Tits and Weiss uses groups.

## The known finite polygons

For $n = 3$ and $n = 4$ many finite examples are known, and many of them have no large group. For $n = 6$ and $n = 8$ the known examples all come from groups. Cameron writes that the only known finite thick generalized hexagons and octagons come from groups of Lie type [@cameronpps, §8.8]. He and Moorhouse state that the following geometries exist. We state them here and do not prove them.

::: theorem thm:gpol-exceptional (Hexagons and octagons from groups) {lean="none: stated, not proved in this book"}
1. For each prime power $q$ there is a generalized hexagon of order $(q, q^3)$, the dual of the twisted triality hexagon of order $(q^3, q)$.
2. For each $q = 2^{2e + 1}$ with $e \ge 0$ there is a generalized octagon of order $(q, q^2)$, the Ree-Tits octagon.
:::

Cameron gets the dual of the hexagon of part 1 by a twist of his construction of $G_2(F)$, with a field automorphism of order $3$ [@cameronpps, §8.9]. Moorhouse lists the three families of @thm:gpol-hexagon and @thm:gpol-exceptional with their numbers of points and lines, and names them after the groups $G_2(q)$, ${}^3 D_4(q)$ and ${}^2 F_4(q)$ [@moorhouse2007, §29]. Giraud and Thas write that the octagons come from a group structure in the Ree groups of type ${}^2 F_4$ [@giraudthas2011, Appendix B.5].

::: example ex:gpol-known-counts (The smallest hexagon and octagon from groups)
@prop:gpol-counts gives the sizes. For a hexagon of order $(s, t) = (q, q^3)$ we have $m = 3$ and $st = q^4$, so it has
$$ (1 + q)(1 + q^4 + q^8) \ \text{points and} \ (1 + q^3)(1 + q^4 + q^8) \ \text{lines}. $$
For $q = 2$ this is $3 \cdot 273 = 819$ points and $9 \cdot 273 = 2457$ lines. For an octagon of order $(q, q^2)$ we have $m = 4$ and $st = q^3$, and $1 + q^3 + q^6 + q^9 = (1 + q^3)(1 + q^6)$. So it has
$$ (1 + q)(1 + q^3)(1 + q^6) \ \text{points and} \ (1 + q^2)(1 + q^3)(1 + q^6) \ \text{lines}. $$
For $q = 2$ this is $3 \cdot 9 \cdot 65 = 1755$ points and $5 \cdot 9 \cdot 65 = 2925$ lines. These numbers agree with the numbers in Moorhouse's list [@moorhouse2007, §29].

Cameron states that Feit and Higman also found that $st$ is a square for a finite thick hexagon, and that $2st$ is a square for a finite thick octagon [@cameronpps, §8.8]. The known orders pass this test. For the hexagons, $st = q^2$ or $st = q^4$. For the octagons with $q = 2^{2e + 1}$, we get $2st = 2q^3 = 2^{6e + 4} = (2^{3e + 2})^2$. For $q = 4$ the number $2 \cdot 4^3 = 128$ is not a square, so no octagon of order $(4, 16)$ exists. This explains the odd powers of $2$.
:::

@tbl:gpol-known lists the known orders of finite generalized quadrangles, hexagons and octagons. In it $q$ is a prime power, and each order stands also for its dual order $(t, s)$.

| $n$ | orders $(s, t)$ | examples | where |
|---|---|---|---|
| $4$ | $(q, q)$, $(q, q^2)$, $(q^2, q^3)$ | classical | @sec:gpol-classical |
| $4$ | $(q - 1, q + 1)$ | Ahrens and Szekeres | @sec:gpol-higman |
| $6$ | $(q, q)$ | split Cayley $H(q)$ | @sec:gpol-hexagon |
| $6$ | $(q, q^3)$ | twisted triality | @thm:gpol-exceptional |
| $8$ | $(q, q^2)$, $q = 2^{2e + 1}$ | Ree and Tits | @thm:gpol-exceptional |

: The known orders of finite generalized quadrangles, hexagons and octagons, up to duality. {#tbl:gpol-known}

The table is a state of knowledge. Here are the sources, with their dates.

- Quadrangles. Giraud and Thas (arXiv, January 2011) discuss the known orders one by one, and these are the four orders of the table [@giraudthas2011, Appendix B.5]. For the order $(q, q)$ with $q$ odd, and for $(q, q^2)$ with $q \ge 5$, they write that there are examples that are not isomorphic. Moorhouse, in the version of his notes of August 2017, calls the quadrangles of order $(q - 1, q + 1)$ the only known ones in which $s$ and $t$ need not be powers of one prime [@moorhouse2007, §28.7].
- Hexagons and octagons. Petit and Van de Voorde (arXiv, November 2025) write that up to duality only two classes of finite thick generalized hexagons are known, the split Cayley hexagons of order $(q, q)$ and the twisted triality hexagons of order $(q^3, q)$. They also write that only one class of finite thick generalized octagons is known, the Ree-Tits octagons of order $(q, q^2)$ with $q$ an odd power of $2$ [@petitvandevoorde2025, §1.2]. Giraud and Thas (2011) and Cameron (2015) say the same.

For the hexagons, Giraud and Thas also state when $H(q)$ is isomorphic to its dual: this holds if and only if $q$ is a power of $3$ [@giraudthas2011, Appendix B.5]. For $q = 2$ this agrees with the computation of @exr:gpol-compute-dual. Moorhouse writes that the hexagon $G_2(2)$, with $63$ points and $63$ lines, is the unique generalized hexagon of order $2$ [@moorhouse2007, §29]. This cannot hold word for word. The dual of a hexagon of order $2$ has the order $2$ too, and by the statement of Giraud and Thas the hexagon $H(2)$ is not isomorphic to its dual. So the sentence must mean "unique up to duality". We did not open a source that proves it.

## Open questions

The sources list open questions, and we give them with the dates of the sources. We did not check whether they are still open today.

- Moorhouse (notes, version of August 2017) asks whether there is a generalized quadrangle of order $6$, or of order $(4, 11)$, and whether the quadrangle of order $(4, 6)$ is unique [@moorhouse2007, §28.9]. Both orders satisfy Higman's inequality: $6 \le 36$ and $11 \le 16$.
- Moorhouse (August 2017) writes that it is open whether the hexagon $G_2(3)$ of order $3$ is the only generalized hexagon of order $3$. He adds that nobody knows why the three families above should be the only finite generalized hexagons and octagons [@moorhouse2007, §29].
- Cameron (2015) writes that it is completely open whether a thick generalized $n$-gon with $n \ge 3$ can have $s$ finite and $t$ infinite [@cameronpps, §8.8]. @sec:gpol-free discussed this question.

::: check chk:gpol-known
1. In @prop:gpol-moufang-plane, let $\Pi = \mathbf{P}^2(\mathbb{F}_3)$, $l$ the line $z = 0$ and $C = [1 : 0 : 0]$. Which root $(P, l, C, m)$ of the first kind has $P = [0 : 1 : 0]$ and $m$ the line $y = 0$, and which elements of $\Gamma(C, l)$ move its apartments? Use @ex:dsrg-gamma-three.
2. How many apartments contain a given root in a finite generalized $n$-gon of order $(s, t)$?
3. Can a finite generalized octagon have the order $(8, 64)$? Can it have the order $(2, 4)$ by the test of @ex:gpol-known-counts?
:::
