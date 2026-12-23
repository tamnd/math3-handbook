---
title: Surfaces
---

G5 classifies the closed surfaces with words of polygons (@thm:cw-classification). This section finds the same list with strips that slide on a disc. The proof is shorter, and it gives a diffeomorphism and not only a homeomorphism.

## Strips on a disc

Let $\Sigma$ be a connected closed surface. By @prop:hndl-one-zero-handle it has a decomposition with one disc $D$, some strips and one lid. The union $A$ of the disc and the strips has one boundary circle, since the lid closes it.

A strip has two *feet* on the circle $\partial D$. Go once around the circle and write down a letter for each foot. The result is a cyclic word in which each letter occurs twice, for example $a\,a$ or $a\,b\,a\,b$. For each letter we also note if the strip is *plain*, that is, if the disc with this strip is orientable, or *twisted*. By @prop:hndl-isotopy the word and the types determine $A$ up to a diffeomorphism. The place of a foot can be moved along the circle by an isotopy, as long as it does not meet another foot, and at each foot only the direction matters.

Two strips $a$ and $b$ are *interlaced* if their feet alternate along the circle, $a\,b\,a\,b$. A letter with two neighbouring feet, $a\,a$, stands next to the rest of the surface. So for two words $w_1$ and $w_2$ the surface of $w_1w_2$ is the boundary connected sum of the surfaces of $w_1$ and $w_2$.

*The slide.* Let a foot of $a$ stand directly beside a foot of $b$. It can slide along the edge of $b$ to the other foot of $b$. @fig:hndl-surface-edges gives the place where it arrives.

::: figure fig:hndl-surface-edges {fig=g9-hndl-surface-edges width=0.9}
The edges of a strip $b$ on a disc. The boundary of the disc is drawn as a line, and the disc lies below it. (a) If $b$ is plain, each edge joins the left side of one foot to the right side of the other one. (b) If $b$ is twisted, one edge joins the two left sides and the other one the two right sides.
:::

- If $b$ is plain, a foot on the left of one foot of $b$ arrives on the right of the other foot of $b$, and the other way round. The type of $a$ stays the same.
- If $b$ is twisted, a foot on the left of one foot of $b$ arrives on the left of the other foot, and the same holds for the right side. The type of $a$ changes, since $a$ now also runs through the half turn of $b$.

::: lemma lem:hndl-three-bands (One twisted strip changes two plain ones) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
A disc with one twisted strip $c$ and two interlaced plain strips $a$, $b$, with the word $c\,c\,a\,b\,a\,b$, becomes by six slides a disc with three twisted strips and the word $c\,c\,b\,b\,a\,a$.
:::

::: proof
In the table the foot that moves is marked by a hat, and the twisted strips are listed.

| Step | Slide | Word after the slide | Twisted |
| --- | --- | --- | --- |
| start | | $c\,c\,a\,b\,a\,b$ | $c$ |
| 1 | $a$ over $c$ | $c\,\hat{a}\,c\,b\,a\,b$ | $a, c$ |
| 2 | $b$ over $a$ | $c\,\hat{b}\,a\,c\,a\,b$ | $a, b, c$ |
| 3 | $c$ over $a$ | $c\,b\,\hat{c}\,a\,a\,b$ | $a, b$ |
| 4 | $b$ over $a$ | $c\,b\,c\,a\,\hat{b}\,a$ | $a$ |
| 5 | $b$ over $a$ | $c\,b\,c\,\hat{b}\,a\,a$ | $a, b$ |
| 6 | $c$ over $b$ | $c\,\hat{c}\,b\,b\,a\,a$ | $a, b, c$ |

In step 1 the foot of $a$ is on the right of the second foot of $c$, and $c$ is twisted, so it arrives on the right of the first foot. In step 2 the first foot of $b$ is on the left of the second foot of $a$. In step 3 the second foot of $c$ is on the left of the same foot of $a$. In step 4 the second foot of $b$ is on the right of it, and in step 5 it is on the left of it. In step 6 the second foot of $c$ is on the left of the second foot of $b$. Each of these six slides is over a twisted strip, so each one changes the type of the strip that moves.
:::

A disc with a twisted strip contains a Möbius band, so it is not orientable. An orientable set of strips can only have plain ones.

## The classification

Let $T_1$ be the surface of $a\,b\,a\,b$ with plain strips, and let $M_1$ be the Möbius band, the surface of $c\,c$ with a twisted strip. Both have one boundary circle. A lid makes the torus from $T_1$ and $\mathbb{R}P^2$ from $M_1$. For by @ex:hndl-spheres the torus is a disc with two strips and a lid. The strips are plain since the torus is orientable, and they are interlaced since otherwise $A$ would have three boundary circles.

::: theorem thm:hndl-surfaces (Closed surfaces up to diffeomorphism) {lean="none: Mathlib has no classification of surfaces"}
Each connected closed surface is diffeomorphic to exactly one of the surfaces
$$ S^2 , \qquad \#^g \, T^2 \ (g \geq 1) , \qquad \#^h \, \mathbb{R}P^2 \ (h \geq 1) . $$ {#eq:hndl-surface-list}
The first two types are orientable, with $\chi = 2$ and $\chi = 2 - 2g$. The last type is not orientable, with $\chi = 2 - h$.
:::

::: proof
*Step 1, blocks.* Let $A$ be a disc with $k \geq 1$ strips and with one boundary circle. We show that slides give a word that consists of blocks $c\,c$ with $c$ twisted and blocks $a\,b\,a\,b$ with $a$, $b$ plain.

Suppose that there is a twisted strip $c$. The disc with $c$ is a Möbius band, and its boundary is one circle. All other strips have their feet on this circle. By an isotopy of the circle we move all these feet into one small arc of it that lies in $\partial D$. On the way they slide over $c$. Now the word is $c\,c\,w$.

Suppose that all strips are plain. Take one of them, $a$. The disc with $a$ is an annulus. If each other strip had both feet on one of the two boundary circles, then $\partial A$ would have at least one component for each of these two circles. So there is a strip $b$ with one foot on each circle. Then $a$ and $b$ are interlaced. We follow the boundary of the disc with $a$ and $b$. Start at the left side of the first foot. Its edge leads to the right side of the third foot, and then $\partial D$ leads to the left side of the fourth foot. In each such step we go from the left side of a foot to the right side of the other foot of its strip, and along $\partial D$ to the left side of the next foot. After four steps all four edges are used, so this is one circle. Move the feet of all other strips on this circle into one small arc in $\partial D$. The word is $a\,b\,a\,b\,w$.

In both cases $A$ is the boundary connected sum of a block and the surface $A'$ of $w$. A boundary connected sum of surfaces with $r$ and $s$ boundary circles has $r + s - 1$ boundary circles. So $\partial A'$ is one circle, and $A'$ has fewer strips. We continue with $A'$. The slides of the feet of $w$ do not touch the blocks that are ready.

*Step 2, one type.* The order of the blocks does not matter. An isotopy of the boundary circle moves an arc with all feet of one block along the other blocks, and at the end the block has the same word, perhaps read backwards. If there is a block $c\,c$, we use it with @lem:hndl-three-bands to replace each block $a\,b\,a\,b$ by two blocks of twisted strips. So $A$ is diffeomorphic to $\natural^g T_1$ or to $\natural^h M_1$, or it is a disc.

*Step 3, the lid.* The lid is attached by a diffeomorphism of a circle. By @exr:tubn-two-discs it is isotopic to the identity or a reflection, and a reflection extends to the lid. So by @prop:hndl-isotopy $\Sigma$ is determined by $A$. The disc $A = D$ gives $S^2$.

We compare with the connected sum. In the surface of $w_1 w_2$ with a lid, let $A_1$ and $A_2$ be the two halves of $D$ with the strips of $w_1$ and of $w_2$, made a little smaller. The rest is a strip of $D$ between them and the lid, which touches the strip along its two free edges. So the rest is an annulus with one boundary circle on $A_1$ and one on $A_2$. This is a collar, and $\Sigma$ is $A_1$ and $A_2$ glued along their boundary circles. The surfaces $A_i$ with a lid, minus the lid, give the same. The gluing map does not matter: a reflection of the word $a\,b\,a\,b$ or $c\,c$ is a diffeomorphism of $T_1$ or $M_1$ that reverses the boundary circle. So $\natural^g T_1$ with a lid is $\#^g T^2$, and $\natural^h M_1$ with a lid is $\#^h \mathbb{R}P^2$.

*Step 4, no repetition.* By @eq:hndl-euler a surface with $k$ strips has $\chi = 1 - k + 1$, with $k = 2g$ or $k = h$. The surface is orientable exactly if all strips are plain. The numbers $\chi$ and the orientability do not change under diffeomorphisms, and together they determine the place in the list @eq:hndl-surface-list.
:::

The Euler characteristic and the orientability are also invariants of homeomorphisms (@cor:cw-distinct-surfaces). So two closed smooth surfaces that are homeomorphic are diffeomorphic. In dimension $4$ and in dimension $7$ this is false, and Chapter 10 has an example in dimension $7$.

::: example ex:hndl-surface-word (Find the surface)
Four plain strips have the word $a\,b\,c\,d\,a\,b\,c\,d$. We count the boundary circles. Number the feet from $0$ to $7$. From the right side of foot $i$ we go along the disc to the left side of foot $i + 1$. Its strip is plain, so its edge leads to the right side of the foot $i + 1 + 4$. So the foot number grows by $5$ modulo $8$ in each step. Since $5$ is prime to $8$, one circle uses all eight edges. One lid closes the surface, and $\chi = 1 - 4 + 1 = -2$. All strips are plain, so it is $T^2 \# T^2$.

For three plain strips $a\,b\,c\,a\,b\,c$ the step is $4$ modulo $6$. There are two circles with three edges each. Two lids give $\chi = 1 - 3 + 2 = 0$, and the surface is a torus.
:::

::: check chk:hndl-surfaces
1. A disc has two interlaced strips, both twisted, and one lid if possible. How many boundary circles are there, and what is the surface?
2. Which surface is $T^2 \# T^2 \# \mathbb{R}P^2$ in the list?
3. Where does Step 1 use that $\partial A$ is connected?
4. Do the slides in @lem:hndl-three-bands change the number of boundary circles?
:::
