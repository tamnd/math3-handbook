---
title: Loops and relations
---

The relations of a group are the loops of its Cayley graph. A presentation picks some of these loops and says that they give all others. In this section we glue a disc into each loop that the presentation picks, and we show that the result has no holes.

## Words that close

Let $\langle S \mid R \rangle$ be a presentation of $G$ (@def:pres-presentation), so $R$ is a set of reduced words in $F(S)$ and $G \cong F(S)/\langle\langle R \rangle\rangle$. We leave the empty word out of $R$. From now on $S$ is a set of letters with a map to $G$. Two letters may name the same element, and a letter may name $1$.

The path from $g$ that reads a word $w$ ends at $gw$. It closes exactly if $w = 1$ in $G$, that is, if $w \in \langle\langle R \rangle\rangle$. This does not depend on $g$. So each relator $r \in R$ gives a loop at each vertex $g$.

Recall the *presentation complex* $K$ from @thm:svk-every-group. It has one vertex $x_0$, one circle for each letter $s \in S$, and one disc for each $r \in R$, attached along the loop $\varphi_r$ that reads $r$. Its fundamental group is $F(S)/\langle\langle R \rangle\rangle \cong G$.

::: definition def:wmet-cayley-complex (Cayley complex)
The **Cayley complex** $X$ of the presentation $\langle S \mid R \rangle$ is made from the Cayley graph of $G$ and $S$ by attaching one disc $D_{g,r}$ for each pair $(g, r)$ with $g \in G$ and $r \in R$. The boundary circle of $D_{g,r}$ is cut into $\ell(r)$ equal arcs, and it runs along the path from $g$ that reads $r$, one arc for each letter.
:::

::: example ex:wmet-plane-complex (The plane as a Cayley complex)
The group $\mathbb{Z}^2$ has the presentation $\langle x, y \mid [x, y] \rangle$ (@prop:pres-z2). Its Cayley graph is the square grid in the plane. The path from $g$ that reads $xyx^{-1}y^{-1}$ runs round the square with the lower left corner $g$. So $D_{g,r}$ fills this square, and the Cayley complex is the plane (@fig:wmet-complex). The presentation complex is the torus, and the plane is its universal cover.
:::

::: figure fig:wmet-complex {fig=g17-wmet-complex width=0.9}
(a) The presentation complex of $\langle x, y \mid xyx^{-1}y^{-1} \rangle$: one vertex, two circles and one disc, drawn as a square whose opposite sides are glued. (b) A part of the Cayley complex, with edges from $g$ to $gx$, to the right, and from $g$ to $gy$, up. The loop at $g$ that reads $xyx^{-1}y^{-1}$ bounds the shaded disc $D_{g,r}$. Each vertex is the corner $g$ of exactly one square.
:::

There is one disc for each *pair* $(g, r)$, and different pairs can have the same boundary circle, with different starting points. This happens if $r$ is a proper power.

::: example ex:wmet-cyclic-complex (Finite cyclic groups)
Take $\mathbb{Z}/2 = \langle a \mid a^2 \rangle$. The Cayley graph has the vertices $1$ and $a$ and the two edges $e_{1,a}$ and $e_{a,a}$, which form one circle. The two discs $D_{1,a^2}$ and $D_{a,a^2}$ both fill this circle, so $X$ is a sphere. The presentation complex is the projective plane, and $X$ is its double cover. For $\mathbb{Z}/3 = \langle a \mid a^3 \rangle$ three discs fill one triangle. If there were only one, $\mathbb{Z}/3$ would fix its centre.
:::

## The universal cover

::: theorem thm:wmet-cayley-complex (The Cayley complex is the universal cover)
Let $K$ be the presentation complex and $X$ the Cayley complex of a presentation $\langle S \mid R \rangle$ of $G$.

1. $X$ is simply connected.
2. Let $p \colon X \to K$ send each edge $e_{g,s}$ onto the circle $s$ and each disc $D_{g,r}$ onto the disc $r$ by the identity. Then $p$ is a covering map. So $X$ is the universal cover of $K$.
3. $G$ acts on $X$ by $k \cdot e_{g,s} = e_{kg,s}$ and $k \cdot D_{g,r} = D_{kg,r}$. This is a covering space action, and its orbits are the fibres of $p$.
:::

::: proof
The map $p$ respects the gluing, since the boundary of $D_{g,r}$ reads $r$. So it is continuous. We show that it is a covering map. Points inside the disc $r$ are evenly covered by the open discs $D_{g,r}$. For the other points let $W$ be the open ball of radius $\frac12$ about $x_0$ in the graph of $K$, or one of the open edges. Let $U \subseteq K$ be the open set of $W$ and all points $\rho e^{i\theta}$ with $\rho > \frac12$ in the discs whose boundary point $e^{i\theta}$ goes to $W$.

If $W$ is the ball about $x_0$, then its preimage in the graph of $X$ is the disjoint union of the open balls $W_h$ of radius $\frac12$ about the vertices $h$. Each $W_h$ contains the first half of $e_{h,s}$ and the second half of $e_{hs^{-1},s}$ for each $s$, so $p$ maps it bijectively onto $W$. Let $r = r_ir_i'$, where $r_i$ consists of the first $i$ letters of $r$. The corner of $D_{g,r}$ after $i$ letters is at $gr_i$. So for each $r$ and each $i < \ell(r)$ exactly one of the discs $D_{g,r}$ has its corner number $i$ at $h$, namely the one with $g = hr_i^{-1}$. Let $U_h$ be $W_h$ together with the pieces of discs at these corners. Then $p^{-1}(U)$ is the disjoint union of the $U_h$, and $p$ maps each $U_h$ bijectively onto $U$. A set in $U_h$ or in $U$ is open exactly if its preimages in the edges and discs are open, so these bijections are homeomorphisms. If $W$ is an open edge, the same argument works with one set for each edge $e_{h,s}$.

For part 1 let $\gamma$ be a loop in $X$ at the vertex $1$. By @thm:svk-attach-cell, for all discs at once, $\pi_1$ of the graph maps onto $\pi_1(X, 1)$. So we may assume that $\gamma$ is an edge path (@thm:svk-graph-free). It closes, so the word $w$ that it reads is $1$ in $G$. Then $w \in \langle\langle R \rangle\rangle$, and the loop $p \circ \gamma$, which reads $w$ in $K$, is nullhomotopic. Since $p$ is a covering map, $p_*$ is injective (@prop:covr-injective), so $\gamma$ is nullhomotopic in $X$.

In part 3 the element $k$ maps $U_h$ to $U_{kh}$, and it permutes the other sheets in the same way. For $k \ne 1$ no sheet goes to itself, so this is a covering space action (@def:covr-action). The orbit of $e_{g,s}$ consists of all edges with the label $s$, and the same holds for vertices and discs, so the orbits are the fibres of $p$.
:::

With no relators, $X$ is the Cayley graph of a free group, and the theorem says that this graph is a tree. In general it says that the discs of the relators fill *each* loop in the Cayley graph. @sec:wmet-dehn counts how many discs you need.

## Finitely presented groups

::: definition def:wmet-finitely-presented (Finitely presented group)
A group is a **finitely presented group** if it has a presentation $\langle S \mid R \rangle$ in which $S$ and $R$ are finite.
:::

Finite groups, free groups of finite rank and $\mathbb{Z}^2$ are finitely presented. The definition asks for one good presentation, but no finite set of generators is a bad choice.

::: proposition prop:wmet-fp-generators (Finitely many relators are enough)
Let $G$ be finitely presented, and let $\langle T \mid Q' \rangle$ be a presentation of $G$ in which $T$ is finite. Then there is a finite subset $Q'' \subseteq Q'$ with $G = \langle T \mid Q'' \rangle$. In particular each finite set of generators of $G$ is part of a finite presentation.
:::

::: proof
Let $\langle S \mid R \rangle$ be a finite presentation of $G$. For each letter $s \in S$ choose a word $\alpha(s) \in F(T)$ that names the same element of $G$. For each $t \in T$ choose in the same way a word $\beta(t) \in F(S)$. These choices extend to homomorphisms $\alpha \colon F(S) \to F(T)$ and $\beta \colon F(T) \to F(S)$ (@thm:pres-universal), and both keep the named element of $G$. Let
$$ Q = \{ \alpha(r) : r \in R \} \cup \{ t^{-1}\alpha(\beta(t)) : t \in T \} , $$ {#eq:wmet-new-relators}
and let $N$ be the normal closure of $Q$ in $F(T)$. Let $M$ be the kernel of $F(T) \to G$. Each element of $Q$ names $1$, so $N \subseteq M$.

For the other inclusion let $w \in M$. Modulo $N$ each letter $t$ equals $\alpha(\beta(t))$, so $w$ equals $\alpha(\beta(w))$. The word $\beta(w)$ names $1$ in $G$, so it is a product of conjugates of elements $r^{\pm 1}$ with $r \in R$. Then $\alpha(\beta(w))$ is a product of conjugates of elements $\alpha(r)^{\pm 1}$, which lie in $N$. So $w \in N$, and $M = N$.

The normal closure of $Q'$ is also $M$. So each of the finitely many $q \in Q$ is a product of finitely many conjugates of elements of $Q'$ and their inverses. Let $Q''$ be the finite set of the elements of $Q'$ that occur in these products. Then $Q$ lies in the normal closure of $Q''$, and this normal closure lies in $M$. So it is $M$. For the last sentence take $Q' = M \setminus \{ 1 \}$.
:::

A finitely generated group need not be finitely presented. @sec:wmet-gallery introduces the lamplighter group, which has two generators, and Chapter 6 proves that it has no finite presentation.

::: check chk:wmet-loops
1. How many discs of the Cayley complex of $\langle x, y \mid [x, y] \rangle$ contain a given edge in their boundary?
2. The presentation $\langle a \mid a^5 \rangle$ has a Cayley complex with how many vertices, edges and discs?
3. Where does the path from $g$ end that reads the first $i$ letters $r_i$ of a relator $r$, and where does the rest of $r$ lead from there?
4. Use the relators of @eq:wmet-new-relators to pass from $\mathbb{Z} = \langle a \mid \varnothing \rangle$ to the generators $T = \{ u, v \}$ with $u = a^2$, $v = a^3$, $a = u^{-1}v$.
:::
