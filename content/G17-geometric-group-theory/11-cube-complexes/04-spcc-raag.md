---
title: Right-angled Artin groups
---

In this chapter $\Gamma$ is a finite graph with the vertex set $V$, without loops and without double edges.

::: definition def:spcc-raag (Right-angled Artin group)
The **right-angled Artin group** of $\Gamma$ is
$$ A_\Gamma = \langle V \mid [u, v] \text{ for each edge } uv \text{ of } \Gamma \rangle . $$
:::

So joined vertices commute. In the diagrams of Coxeter groups the convention is another one: there two generators commute if they are *not* joined.

::: example ex:spcc-raags (Four graphs)
1. If all vertices are joined, $A_\Gamma = \mathbb{Z}^n$ with $n = |V|$. If there is no edge, $A_\Gamma$ is the free group $F_n$.
2. Let $\Gamma$ be a square with the vertices $a, b, c, d$ in this order. Then $a$ and $c$ generate a free group, $b$ and $d$ too, and each of $a, c$ commutes with each of $b, d$. The relations are those of a product, so $A_\Gamma = F_2 \times F_2$.
3. If $\Gamma$ is the union of two graphs $\Gamma_1$, $\Gamma_2$ without an edge between them, then $A_\Gamma = A_{\Gamma_1} * A_{\Gamma_2}$.
4. The group $A$ of Section 11.1 is $A_\Gamma$ for the path with four vertices.
:::

## Reduced words

A *letter* is $v$ or $v^{-1}$ with $v \in V$. Two letters are *joined* if their vertices are joined, so $v$ is not joined to $v^{-1}$ or to itself. A *swap* exchanges two neighbouring letters of a word that are joined. We write $w \sim w'$ if swaps lead from $w$ to $w'$. A word is *reduced* if no swaps lead to a word with two neighbours $y\,y^{-1}$, where $y$ is a letter.

::: lemma lem:spcc-cancel (Where a cancellation comes from)
A word $w$ is not reduced exactly if $w = p\,y\,u\,y^{-1}q$ with words $p, u, q$ and a letter $y$ that is joined to each letter of $u$.
:::

::: proof
If $w$ has this form, move $y^{-1}$ to the left through $u$ by swaps. Now let swaps lead from $w$ to a word with neighbours $y\,y^{-1}$. We follow these two letters back to $w$. A swap never exchanges two letters with the same vertex, so $y$ stands before $y^{-1}$ in $w$. A letter between them in $w$ has left this place, so it was exchanged with $y$ or with $y^{-1}$, and it is joined to $y$.
:::

::: theorem thm:spcc-normal-form (Normal form)
1. Each word can be changed to a reduced word by swaps and cancellations of neighbours $y\,y^{-1}$.
2. Two reduced words give the same element of $A_\Gamma$ exactly if swaps lead from one to the other.
3. The reduced words of $g$ are the shortest words of $g$. In particular, a reduced word that is not empty is not $1$.
:::

So for a fixed order of the letters each $g$ has one *normal form*: the first one of its reduced words in the order of a dictionary.

::: proof
1\. If a word is not reduced, swaps lead to neighbours that cancel. The word becomes shorter, so this ends.

2\. Swaps do not change the element. For the converse let $R$ be the set of the classes $[w]$ of reduced words under $\sim$. We make $A_\Gamma$ act on $R$. We say that $w$ *starts with* a letter $x$ if $w \sim xu$ for some word $u$.

*Removing a letter.* Let $v \in V$. In a swap the letters with vertex $v$ keep their order. So if $w \sim w'$ and we delete from both words the first letter with vertex $v$, the results are again equivalent. In particular $xu \sim xu'$ implies $u \sim u'$.

*The action of a letter $x$.* Let $w$ be reduced. If $w \sim x^{-1}u$, let $x \cdot [w] = [u]$. This does not depend on $u$, as we have seen, and $u$ is reduced. If $w$ does not start with $x^{-1}$, let $x \cdot [w] = [xw]$. We show that $xw$ is reduced. Otherwise $xw = p\,y\,u\,y^{-1}q$ as in @lem:spcc-cancel. The word $p$ is empty, since $w$ is reduced. So $y = x$ and $w = u\,x^{-1}q \sim x^{-1}u\,q$, a contradiction.

*Inverses.* We have $x^{-1} \cdot (x \cdot [w]) = [w]$. In the first case $u$ does not start with $x$, since $x^{-1}u$ is reduced. So $x^{-1} \cdot [u] = [x^{-1}u] = [w]$. In the second case $x^{-1} \cdot [xw] = [w]$. So $x$ acts as a bijection, and $x^{-1}$ as its inverse.

*Relations.* Let $x$ and $y$ be joined letters. We show that $x \cdot (y \cdot [w]) = y \cdot (x \cdot [w])$.

- Let $w$ start neither with $x^{-1}$ nor with $y^{-1}$. If $yw \sim x^{-1}u$, remove the first letter with the vertex of $y$ from both. This shows that $w$ starts with $x^{-1}$, a contradiction. So $x \cdot (y \cdot [w]) = [xyw]$. In the same way the other side is $[yxw]$, and these are equal.
- Let $w \sim x^{-1}u$, and let $w$ not start with $y^{-1}$. Then $u$ does not start with $y^{-1}$, since $x^{-1}y^{-1} \sim y^{-1}x^{-1}$. So $y \cdot (x \cdot [w]) = [yu]$. On the other side $yw \sim yx^{-1}u \sim x^{-1}yu$, so $x \cdot (y \cdot [w]) = [yu]$. The case with $x$ and $y$ exchanged is the same.
- Let $w \sim x^{-1}u \sim y^{-1}u'$. Remove the first letter with the vertex of $y$ from the last two words. This gives $u' \sim x^{-1}u_0$ for a word $u_0$. So $y \cdot [w] = [x^{-1}u_0]$ and $x \cdot (y \cdot [w]) = [u_0]$. Also $x^{-1}u \sim y^{-1}x^{-1}u_0 \sim x^{-1}y^{-1}u_0$, so $u \sim y^{-1}u_0$. Hence $y \cdot (x \cdot [w]) = [u_0]$.

By @thm:pres-dyck the group $A_\Gamma$ acts on $R$. Let $w = x_1 \cdots x_k$ be reduced. No end $x_{i+1} \cdots x_k$ starts with $x_i^{-1}$, so the element $w$ sends the class of the empty word to $[w]$. If two reduced words give the same element, their classes are equal.

3\. By 1 each word of $g$ leads to a reduced word of $g$ that is not longer. By 2 all reduced words of $g$ have the same length. The empty word is the only word in its class.
:::

::: corollary cor:spcc-subgroups (Subgroups and torsion)
1. Let $\Delta$ be a full subgraph of $\Gamma$: some vertices, with all edges of $\Gamma$ between them. The subgroup of $A_\Gamma$ generated by the vertices of $\Delta$ is $A_\Delta$.
2. $A_\Gamma$ has no element of finite order except $1$.
:::

::: proof
1\. The inclusion of the vertices gives a homomorphism $A_\Delta \to A_\Gamma$. Take a reduced word of an element that is not $1$. Two letters of it are joined in $\Delta$ exactly if they are joined in $\Gamma$. So the word is also reduced for $\Gamma$, and the image is not $1$.

2\. Let $g \neq 1$. Conjugate elements have the same order, so let $g$ be an element whose reduced words are shortest in its conjugacy class. Let $w$ be a reduced word of $g$. We show that $w^k$ is reduced for all $k \geq 1$. Then $g^k \neq 1$.

Suppose that $w^k = p\,y\,u\,y^{-1}q$ as in @lem:spcc-cancel. The two letters are not in the same copy of $w$. If a whole copy lies between them, $u$ contains the letter $y$, but $y$ is not joined to itself. So they are in neighbouring copies, $y$ at the place $m$ of $w$ and $y^{-1}$ at the place $n$. If $n > m$, then $u$ contains the place $m$ of the second copy, again a letter $y$. So $n < m$, and $w = t\,y^{-1}r\,y\,s$ with all letters of $s$ and $t$ joined to $y$. Then $w \sim y^{-1}\,t\,r\,s\,y$. So $g$ is conjugate to the element of $t\,r\,s$, which has a shorter word. This is a contradiction.
:::

## The Salvetti complex

Let $(\mathbb{R}/\mathbb{Z})^V$ be the torus with one circle for each vertex of $\Gamma$. It is a cube complex with one vertex $o$ and one cube for each subset $\sigma \subseteq V$: the points of the open cube have coordinates in $(0, 1)$ for $v \in \sigma$ and $0$ for the others. A *clique* of $\Gamma$ is a set of vertices that are pairwise joined. The empty set and single vertices are cliques.

::: definition def:spcc-salvetti (Salvetti complex)
The **Salvetti complex** $S_\Gamma$ is the union of the cubes of $(\mathbb{R}/\mathbb{Z})^V$ that belong to the cliques of $\Gamma$.
:::

It has one loop $v$ for each $v \in V$, one square for each edge and one $3$-cube for each triangle of $\Gamma$. If $c_k$ is the number of cliques with $k$ vertices, the Euler characteristic is $\chi(S_\Gamma) = \sum_k (-1)^kc_k$. For the path with four vertices this is $1 - 4 + 3 = 0$, and @fig:spcc-salvetti shows the link of the vertex.

::: proposition prop:spcc-salvetti (Properties of the Salvetti complex)
1. $\pi_1(S_\Gamma) = A_\Gamma$, and the loop $v$ gives the generator $v$.
2. $S_\Gamma$ is nonpositively curved. Its universal cover $X_\Gamma$ is a contractible CAT(0) space, and $A_\Gamma$ acts on it geometrically.
3. $A_\Gamma$ has a subgroup $\mathbb{Z}^m$ exactly if $\Gamma$ has a clique with $m$ vertices.
:::

::: figure fig:spcc-salvetti {fig=g17-spcc-salvetti width=0.8}
The link of the vertex of $S_\Gamma$ for the path with the vertices $a, b, c, d$. It has two vertices for each vertex of $\Gamma$ and four edges for each edge of $\Gamma$, so $8$ vertices and $12$ edges. Each edge of $\Gamma$ gives a loop with four edges, and there is no triangle.
:::

::: proof
1\. The squares are attached along the words $[u, v]$ for the edges $uv$. So the claim is @prop:cw-presentation, since cells of dimension at least $3$ do not change the group (@thm:cw-two-skeleton).

2\. The oriented edges that start in $o$ are $v^+$ (the loop $v$) and $v^-$ (its reverse) for $v \in V$. A corner of the cube of $\sigma$ is a choice of a sign $\varepsilon_v$ for each $v \in \sigma$. It gives the simplex with the corners $v^{\varepsilon_v}$, $v \in \sigma$. So the corners of a simplex are different, and they determine $\sigma$ and the signs. The link is a simplicial complex. Two vertices $u^\varepsilon$ and $v^\delta$ are joined exactly if $u$ and $v$ are joined in $\Gamma$. A set of pairwise joined vertices therefore has at most one sign for each vertex of $\Gamma$, and these vertices of $\Gamma$ form a clique. So it is the set of corners of a simplex, and the link is flag. Now use @cor:spcc-cover. The space $S_\Gamma$ is compact, so the action is geometric by @cor:qiso-universal-cover.

3\. A clique $\Delta$ with $m$ vertices gives $A_\Delta = \mathbb{Z}^m$, by @cor:spcc-subgroups. Conversely let $\mathbb{Z}^m \leq A_\Gamma$. By @prop:catz-geometric its elements are semisimple. So by @thm:catz-flat-torus there is an isometric embedding of $E^m$ in $X_\Gamma$. Let $F$ be its image. Among the cubes whose interior meets $F$ let $C$ have the largest dimension $k$, and let $z \in F$ be a point in the interior of $C$. Near $z$ the space $X_\Gamma$ consists of points in the interiors of $C$ and of cubes with the face $C$. The latter do not meet $F$. So a small ball of $F$ around $z$ lies in $C$, and it is a ball of $E^m$ that is isometrically embedded in $E^k$. Hence $m \leq k$. The cube $C$ belongs to a clique with $k$ vertices, and $m$ of them form a clique.
:::

The edges and squares of $X_\Gamma$ form the Cayley complex of the presentation (@thm:wmet-cayley-complex). An edge path in it is a word, and by @thm:spcc-normal-form it is as short as possible exactly if the word is reduced. In @lem:spcc-cancel the edges $y$ and $y^{-1}$ cross the same hyperplane, since each letter of $u$ carries $y$ along a square. This is one direction of the second part of @thm:spcc-hyperplanes for $X_\Gamma$.

::: check chk:spcc-raag
1. In the group of the path $a, b, c, d$, which of the words $a\,c\,a^{-1}$, $b\,a\,c\,b^{-1}$, $a\,d\,b\,a^{-1}$ are reduced?
2. Let $\Gamma$ be a triangle with one more vertex joined to one corner. Give $\chi(S_\Gamma)$ and the largest $m$ with $\mathbb{Z}^m \leq A_\Gamma$.
:::
