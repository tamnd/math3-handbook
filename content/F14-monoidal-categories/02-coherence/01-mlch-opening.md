---
title: Fourteen bracketings
---

Take five objects $a$, $b$, $c$, $d$, $e$ of a monoidal category. In this section we leave out the sign $\otimes$. We want to go from $(((ab)c)d)e$, where all brackets are on the left, to $a(b(c(de)))$, where they are on the right. An associator replaces a part $(xy)z$ by $x(yz)$, and we call this a step.

## Two routes

One route has three steps:
$$ (((ab)c)d)e \to ((ab)c)(de) \to (ab)(c(de)) \to a(b(c(de))) . $$ {#eq:mlch-short-route}
Its first step is $\alpha_{(ab)c, d, e}$. Here $(ab)c$ moves as one block. Another route moves the small blocks first and needs six steps:
$$ \begin{aligned} (((ab)c)d)e &\to ((a(bc))d)e \to (a((bc)d))e \to (a(b(cd)))e \\ &\to a((b(cd))e) \to a(b((cd)e)) \to a(b(c(de))) . \end{aligned} $$ {#eq:mlch-long-route}
Each route gives an isomorphism from the first object to the last one. Are the two isomorphisms equal?

For sets they are. An element of $(((AB)C)D)E$ has the form $((((a, b), c), d), e)$. Each step moves brackets and keeps the five entries in their order. So both routes send this element to $(a, (b, (c, (d, e))))$. This argument uses elements, and the objects of a general category have none.

The axioms of a monoidal category speak about four factors, and here we have five.

## The graph of all bracketings

There are 14 ways to bracket five factors (@sec:mnct-opening). Draw a point for each of them, and join two points by an edge if one step leads from the first to the second. The program of @sec:mlch-rewriting finds 21 edges. The result is @fig:mlch-associahedron on the first page of this chapter. The points and edges are those of a polyhedron with nine faces, six pentagons and three squares.

This picture answers the question for five factors. Go once around a face with five edges: it is the pentagon axiom, with a block in the place of one factor, or multiplied by one more factor. Go around a square: its two steps change separate parts of the word, so their order does not matter. If each face commutes, then the two routes around a union of faces agree too.

Can we do the same for all words? For six factors there are 42 points and 84 edges. A computer can check each of these graphs, but not all of them. The unit makes it worse. The words $a$, $Ia$, $I(Ia)$ and $(II)(aI)$ all stand for the object $a$ up to isomorphism, so there are infinitely many words even for one letter.

We need an argument that treats all words at once. First we say precisely what a diagram of associators and unit maps is (@sec:mlch-formal). Then we replace the category by an equivalent one in which brackets do not matter.

::: check chk:mlch-opening
1. Which three blocks does the third step of @eq:mlch-long-route move, and by which associator?
2. From $(ab)(c(de))$ there are three edges in the graph. Find the three bracketings at their other ends.
:::
