---
title: "HNN extensions"
---

Van Kampen's theorem glues two spaces along a common part. We can also glue two parts of one space to each other. Take a space $X$ and attach the ends of a cylinder to two curves $\gamma$ and $\delta$ in $X$ (@fig:bsth-hnn). There is a new loop $t$ that runs along the cylinder, and in the new space $t\gamma t^{-1}$ is homotopic to $\delta$.

::: figure fig:bsth-hnn {fig=g17-bsth-hnn width=0.95}
Left: a space $X$ and a cylinder that joins the curves $\gamma$ and $\delta$. The loop $t$ runs through the cylinder from $\delta$ to $\gamma$. Right: a covering space in which the cylinders are unrolled. Each copy of $X$ gives a vertex of a tree, and each cylinder an edge.
:::

::: definition def:bsth-hnn (HNN extension)
Let $A$ be a group, let $C, D \leq A$ be subgroups, and let $\varphi \colon C \to D$ be an isomorphism. The **HNN extension** of $A$ by $\varphi$ is
$$ A *_\varphi = \langle A, t \mid t c t^{-1} = \varphi(c) \text{ for all } c \in C \rangle , $$
the quotient of $A * \langle t \rangle$ by the normal closure of the elements $tct^{-1}\varphi(c)^{-1}$. $A$ is the *base group*, and $t$ is the *stable letter*.
:::

The name honours Higman, Neumann and Neumann. For $A = \langle a \rangle \cong \mathbb{Z}$, $C = \langle a^m \rangle$, $D = \langle a^n \rangle$ and $\varphi(a^m) = a^n$ we get the group $BS(m, n)$ of @def:wmet-bs. For $C = D = 1$ we get $A * \mathbb{Z}$. For $C = D = A$ we get a semidirect product of $A$ and $\mathbb{Z}$.

More generally, let $\varphi_i \colon C_i \to D_i$ for $i \in I$ be isomorphisms between subgroups of $A$. We add one stable letter $t_i$ for each $i$, with the relations $t_ict_i^{-1} = \varphi_i(c)$ for $c \in C_i$. We need this in Section 6.4, and the proofs are the same.

## Britton's lemma

An element of the new group $G$ is a word
$$ w = g_0 \, t_{i_1}^{\varepsilon_1} \, g_1 \, t_{i_2}^{\varepsilon_2} \cdots t_{i_n}^{\varepsilon_n} \, g_n , \qquad g_k \in A, \quad \varepsilon_k = \pm 1 . $$ {#eq:bsth-word}
A *pinch* in $w$ is a part $t_ict_i^{-1}$ with $c \in C_i$, or $t_i^{-1}dt_i$ with $d \in D_i$. We can replace it by $\varphi_i(c)$ or by $\varphi_i^{-1}(d)$. This removes two stable letters. A word without a pinch is *reduced*.

::: theorem thm:bsth-britton (Britton's lemma) {lean="none: Mathlib has HNNExtension.ReducedWord; the tie is not made yet"}
A word as in @eq:bsth-word with $n \geq 1$ that is $1$ in $G$ contains a pinch. If a reduced word equals another reduced word in $G$, then both have the same number of stable letters. The map $A \to G$ is injective.
:::

::: proof
As for amalgams we find a normal form and let $G$ act on the normal forms from the right.

*Normal forms.* For each $i$ choose representatives $R_{C_i}$ of the cosets $aC_i$ in $A$, and $R_{D_i}$ of the cosets $aD_i$, with $1$ in each set. A normal form is a word
$$ x_1t_{i_1}^{\varepsilon_1}x_2t_{i_2}^{\varepsilon_2} \cdots x_nt_{i_n}^{\varepsilon_n} \alpha , \qquad \alpha \in A , $$
that contains no part $t_i1t_i^{-1}$ or $t_i^{-1}1t_i$ and in which $x_k \in R_{D_i}$ if $t_{i_k}^{\varepsilon_k} = t_i$, and $x_k \in R_{C_i}$ if $t_{i_k}^{\varepsilon_k} = t_i^{-1}$. Let $\Omega$ be the set of these words.

*The action.* An element $a \in A$ changes $\alpha$ to $\alpha a$. To multiply by $t_i$, write $\alpha = xd$ with $x \in R_{D_i}$ and $d \in D_i$. In $G$ we have $xdt_i = xt_i\varphi_i^{-1}(d)$. So we replace $\alpha$ by $xt_i\varphi_i^{-1}(d)$, except if $x = 1$ and the letter before $\alpha$ is $t_i^{-1}$. In this case the end of the word is $x_nt_i^{-1}d$, and we replace it by $x_n\varphi_i^{-1}(d)$. For $t_i^{-1}$ we do the same with $\alpha = xc$, $x \in R_{C_i}$, $c \in C_i$ and $\varphi_i$ in place of $\varphi_i^{-1}$.

*Inverse maps.* We apply $t_i$ and then $t_i^{-1}$. In the first case the word now ends in $xt_i\varphi_i^{-1}(d)$, and $\varphi_i^{-1}(d) \in C_i$ has the representative $1$. So we are in the exceptional case for $t_i^{-1}$, and we get $x\varphi_i(\varphi_i^{-1}(d)) = \alpha$ back. In the exceptional case the new last entry is $x_n\varphi_i^{-1}(d)$ with $x_n \in R_{C_i}$. If $x_n = 1$, then the letter before it is not $t_i$, since the old word was a normal form. So $t_i^{-1}$ gives $x_nt_i^{-1}d$, the old word. In the other order the computation is the same. So $t_i$ acts as a bijection.

*Relations.* Let $c \in C_i$. Multiply first by $\varphi_i(c)$ and then by $t_i$. The entry $\alpha = xd$ becomes $xd\varphi_i(c)$, with the same $x$. So the result is as for $t_i$, but with $\varphi_i^{-1}(d)c$ in place of $\varphi_i^{-1}(d)$. This is also the result of $t_i$ and then $c$. So $t_ic$ and $\varphi_i(c)t_i$ act in the same way, and $G$ acts on $\Omega$.

*Conclusion.* A normal form applied to the empty word $1 \in \Omega$ gives itself. So different normal forms are different elements of $G$, and $A \to G$ is injective. Now let $w$ be a reduced word. We bring it to normal form from the left. We write $g_0t_{i_1}^{\varepsilon_1} = x_1t_{i_1}^{\varepsilon_1}h$ and replace $g_1$ by $hg_1$, and so on. If $t_{i_1}^{\varepsilon_1} = t_i$, then $h \in C_i$, and if it is $t_i^{-1}$, then $h \in D_i$. So $g_1$ and $hg_1$ lie in the same subgroups that matter for a pinch, and no pinch appears. So the normal form of $w$ has $n$ stable letters. For $n \geq 1$ it is not $1$.
:::

The first claim is **Britton's lemma**. It decides whether a word is $1$: remove pinches as long as there are any, and look at what remains. This needs a test for the membership in $C_i$ and $D_i$.

::: example ex:bsth-not-one (A word in BS(2, 3))
Let $w = tat^{-1}\,a\,ta^{-1}t^{-1}\,a^{-1}$ in $BS(2, 3)$, where $C = \langle a^2 \rangle$ and $D = \langle a^3 \rangle$. A pinch would need $a^{\pm 1} \in C$ between $t$ and $t^{-1}$, or $a \in D$ between $t^{-1}$ and $t$. Both are false, so $w$ is reduced, and $w \neq 1$.
:::

Chapter 1 left this open, and now we can finish the example of Baumslag and Solitar.

::: proposition prop:bsth-not-hopfian (BS(2, 3) is not Hopfian) {lean="none: no Mathlib theorem about these groups"}
The map $a \mapsto a^2$, $t \mapsto t$ gives a surjective homomorphism from $BS(2, 3)$ to itself that is not injective. So $BS(2, 3)$ is not Hopfian and not residually finite.
:::

::: proof
The relation is kept, since $ta^4t^{-1} = (ta^2t^{-1})^2 = a^6$. The image contains $t$, $a^2$ and $ta^2t^{-1} = a^3$, so also $a$. The word $w = [tat^{-1}, a]$ of @ex:bsth-not-one goes to $[ta^2t^{-1}, a^2] = [a^3, a^2] = 1$, but $w \neq 1$. A finitely generated residually finite group is Hopfian by @thm:wmet-malcev.
:::

::: example ex:bsth-lamplighter (The lamplighter group is not finitely presented)
Let $a_i = t^iat^{-i}$. The group $L_2$ has the generators $a, t$ and the relators $a^2$ and $[a_i, a_j]$ (@def:wmet-lamplighter). Suppose that $L_2$ is finitely presented. By @prop:wmet-fp-generators finitely many of these relators are enough. So there is $N \geq 1$ such that $L_2$ is the group $G_N$ with the relators $a^2$ and $[a_i, a_j]$ for $|i - j| \leq N$.

Let $B$ be the group $(\mathbb{Z}/2)^{N+1}$ with the basis $a_0, \dots, a_N$, and let $\varphi(a_i) = a_{i+1}$ for $i < N$. This is an isomorphism from $C = \langle a_0, \dots, a_{N-1} \rangle$ to $D = \langle a_1, \dots, a_N \rangle$. The HNN extension $B *_\varphi$ is $G_N$, since $a_i = t^ia_0t^{-i}$ holds in it for $i \leq N$, and conjugation by $t$ gives the other commutators. The element $a_{N+1} = ta_Nt^{-1}$ of $L_2$ commutes with $a_0$. But the word
$$ [a_{N+1}, a_0] = ta_Nt^{-1} \, a_0 \, ta_Nt^{-1} \, a_0 $$
is reduced in $B *_\varphi$, since $a_N \notin C$ and $a_0 \notin D$. So it is not $1$, a contradiction.
:::

## The tree

Let $T$ be the graph whose vertices are the cosets $gA$ and whose edges are the cosets $gD$, where $gD$ starts at $gA$ and ends at $gtA$. The end is well defined, since $gdtA = gt\varphi^{-1}(d)A = gtA$. The group $A *_\varphi$ acts on $T$ from the left. All vertices form one orbit and all edges form one orbit, so the quotient graph is a loop. The edges that start at $A$ correspond to the cosets of $D$ in $A$. The edges that end at $A$ correspond to the cosets of $C$ in $A$. For $gtA = A$ means $g = a't^{-1}$ with $a' \in A$, and $a't^{-1}D$ depends only on the coset $a'C$. A word as in @eq:bsth-word is a path from $A$ in this graph. The path runs backward through an edge that it has just used exactly at a pinch. So @thm:bsth-britton says that $T$ is a tree. @thm:bsth-graph-tree below gives the details for all graphs of groups.

::: example ex:bsth-bs-tree (Trees of Baumslag-Solitar groups)
The tree of $BS(m, n)$ has at each vertex $|n|$ starting and $|m|$ ending edges. For $BS(2, 3)$ all valences are $5$. The word of @ex:bsth-not-one runs through $4$ edges and never turns back (@fig:bsth-britton).

For $BS(1, 2)$ the valence is $3$, and exactly one edge ends at each vertex. Follow these edges backward from any vertex. The rays from two vertices meet, since any path in $T$ first runs backward and then forward: after a forward edge a backward one would be the same edge. So all rays belong to one end of $T$. The group keeps the directions, so it fixes this end. It fixes no vertex. This is the tree behind the sheets of the Cayley graph in Chapter 1.
:::

::: figure fig:bsth-britton {fig=g17-bsth-britton width=0.95}
The tree of $BS(2, 3)$ near the vertex $A = \langle a \rangle$. Each arrow $gD$ leads from $gA$ to $gtA$. Three arrows start at each vertex, and two end there. The heavy path belongs to the word $tat^{-1}ata^{-1}t^{-1}a^{-1}$. It ends at a vertex different from $A$.
:::

::: example ex:bsth-surface-handle (A curve that does not separate)
Cut the surface $M_2$ along the curve $a$ of @fig:bsth-surface. The relation $[a, b][c, d] = 1$ says $bab^{-1} = [c, d]a$. So $\pi_1(M_2)$ is the HNN extension of the free group $F(a, c, d)$ with the stable letter $b$, $C = \langle a \rangle$ and $D = \langle [c, d]a \rangle$. The base group is the group of the cut surface, of genus $1$ with two boundary circles. These circles are $a$ and $[c, d]a$.
:::

::: check chk:bsth-hnn
1. Is $t^{-1}a^2ta^{-1}$ reduced in $BS(2, 3)$? Is it $1$? What about $ta^2t^{-1}a^{-3}$?
2. Describe the tree of the HNN extension $\mathbb{Z}^2 = \langle a \rangle *_{\mathrm{id}}$ with $C = D = \langle a \rangle$.
3. Which valences has the tree of the group $G_N$ of @ex:bsth-lamplighter?
:::
