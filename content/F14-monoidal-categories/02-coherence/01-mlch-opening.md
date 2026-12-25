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

::: example ex:mlch-signs (Two routes with signs)
Let $K$ be a field, and take the category $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ of @prop:mnct-z2. Its associator has the sign $\omega(x, y, z) = (-1)^{xyz}$ on vectors of degrees $x$, $y$, $z$. Let $a$, $b$, $c$, $d$ and $e$ be five vectors of degree $1$. The degree of a block is the number of its letters modulo $2$. The three steps of @eq:mlch-short-route have the signs
$$ \omega(1, 1, 1) = -1 , \qquad \omega(0, 1, 0) = 1 , \qquad \omega(1, 1, 1) = -1 , $$
and their product is $1$. In the second step the blocks are $ab$, $c$ and $de$, so the degrees are $0$, $1$ and $0$. The six steps of @eq:mlch-long-route have the signs
$$ \omega(1, 1, 1) , \quad \omega(1, 0, 1) , \quad \omega(1, 1, 1) , \quad \omega(1, 1, 1) , \quad \omega(1, 0, 1) , \quad \omega(1, 1, 1) . $$
Four of them are $-1$ and two are $1$, so the product is $1$ again.
:::

The two products agree, and nothing in the computation says why. The axioms of a monoidal category speak about four factors and here we have five.

## The graph of all bracketings

There are 14 ways to bracket five factors (@sec:mnct-opening). Draw a point for each of them, and join two points by an edge if one step leads from the first to the second. The program of @sec:mlch-rewriting finds 21 edges. @fig:mlch-associahedron shows the result. It is not a random graph: the points and edges are those of a polyhedron with nine faces. Six faces are pentagons and three are squares.

::: figure fig:mlch-associahedron {fig=f14-mlch-associahedron width=0.95}
The 14 bracketings of five factors and the 21 steps between them, drawn flat. Eight faces lie inside, and the ninth is the outer pentagon. The two routes from $(((ab)c)d)e$ to $a(b(c(de)))$ of this section are marked: the solid one has three steps, the dashed one has six. A face with the letter p is a pentagon, and a face with the letter s is a square.
:::

This picture answers the question for five factors. Go once around a face with five edges: it is the pentagon axiom, with a block in the place of one factor, or multiplied by one more factor. Go around a square: its two steps change separate parts of the word, so their order does not matter. If each face commutes, then the two routes around a union of faces agree too.

Can we do the same for all words? For six factors there are 42 points and 84 edges, for seven there are 132 and 330. A computer can check each of these graphs, but not all of them. The unit makes it worse. The words $a$, $Ia$, $I(Ia)$ and $(II)(aI)$ all stand for the object $a$ up to isomorphism, so there are infinitely many words even for one letter.

We need an argument that treats all words at once. The plan has three parts. First we say precisely what a diagram of associators and unit maps is (@sec:mlch-formal). Then we replace the category by an equivalent one in which brackets do not matter (@sec:mlch-cayley and @sec:mlch-strictification). In that category there is nothing to prove, and @sec:mlch-coherence carries the result back.

::: check chk:mlch-opening
1. Which three blocks does the third step of @eq:mlch-long-route move, and by which associator?
2. From $(ab)(c(de))$ there are three edges in the graph. Find the three bracketings at their other ends.
3. The word $((ab)(cd))e$ contains two places where a step $(xy)z \to x(yz)$ is possible. Find both results.
:::
