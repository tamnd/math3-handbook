---
title: The interchange move
---

When can two neighbouring layers be exchanged? "When the boxes do not touch" is not precise if a box has no strands, as we saw in @eq:strd-three-orders. So we look at the words.

Let $(u, f, y)$ and $(x, g, w)$ be two neighbouring layers. The word between them is $u \, t(f) \, y = x \, s(g) \, w$. If the piece $s(g)$ lies inside $y$, then $g$ stands to the right of $f$ and uses none of the strands that $f$ makes. In this case $y = v \, s(g) \, w$ and $x = u \, t(f) \, v$ for a word $v$.

::: definition def:strd-interchange (Interchange move)
Let $f$ and $g$ be boxes and let $u, v, w \in S^*$. The **interchange move** replaces the two neighbouring layers
$$ \bigl( u, f, v \, s(g) \, w \bigr) , \ \bigl( u \, t(f) \, v, g, w \bigr) \qquad \text{by} \qquad \bigl( u \, s(f) \, v, g, w \bigr) , \ \bigl( u, f, v \, t(g) \, w \bigr) $$ {#eq:strd-move}
or the second pair by the first. All other layers stay. Two diagrams $d, e \colon p \to q$ are *equivalent*, $d \sim e$, if a finite sequence of moves leads from $d$ to $e$.
:::

Both pairs lead from $u \, s(f) \, v \, s(g) \, w$ to $u \, t(f) \, v \, t(g) \, w$, so a move gives a diagram again, with the same source, target and number of layers. In both pairs $f$ stands to the left of $g$, and in the first pair it is higher.

::: example ex:strd-cup (A box with no strand below)
Take $f \colon a \to ()$ and $g \colon () \to b$, and the diagram $a \to b$ with the layers $((), f, ())$, $((), g, ())$. The word between the layers is empty. This pair is of the first form in @eq:strd-move with $u = v = w = ()$. The move gives $(a, g, ())$, $((), f, b)$, with $g$ to the right of the strand $a$.

The same pair is also of the second form, with $g$ as the left box and $f$ as the right one. This move gives $((), g, a)$, $(b, f, ())$, with $g$ to the left of $a$. No other moves are possible, so the class has three diagrams. They are the three formulas of @eq:strd-three-orders.
:::

## The exchange of two diagrams

Whole diagrams that stand side by side can be exchanged too.

::: lemma lem:strd-exchange (Exchange lemma)
Let $d \colon p \to p'$ and $e \colon q \to q'$ be diagrams. Then
$$ (p' \cdot e) \circ (d \cdot q) \ \sim \ (d \cdot q') \circ (p \cdot e) . $$
:::

::: proof
Let $d$ have the layers $l_1, \dots, l_m$, with the words $p = p_0, p_1, \dots, p_m = p'$ on its borders. Let $e$ have the layers $k_1, \dots, k_n$ with the words $q = q_0, \dots, q_n = q'$.

*One layer each.* Let $m = n = 1$, with $l_1 = (u, f, v')$ and $k_1 = (v'', g, w)$. The left side has the layers $(u, f, v' \, v'' \, s(g) \, w)$ and $(u \, t(f) \, v' \, v'', g, w)$. This is the first pair of @eq:strd-move with $v = v' \, v''$, and the second pair is the right side. So one move is enough, also if some of the words are empty.

*In general.* Put the word $p_i \, q_j$ at the point $(i, j)$ for $0 \le i \le m$ and $0 \le j \le n$, as in @fig:strd-tensor. The layer $l_i \cdot q_j$ leads from $(i - 1, j)$ to $(i, j)$, and the layer $p_i \cdot k_j$ leads from $(i, j - 1)$ to $(i, j)$. So each route from $(0, 0)$ to $(m, n)$ with these steps is a diagram $p \, q \to p' \, q'$. By the first case the two routes around one small square differ by one move. The left side of the claim is the route with the $m$ steps of $d$ first, and the right side is the route with the $n$ steps of $e$ first. We come from one to the other by passing the $mn$ squares one by one. If $m = 0$ or $n = 0$, then both sides are the same list.
:::

::: figure fig:strd-tensor {fig=f14-strd-tensor width=0.95}
The exchange lemma for a diagram $d$ with three layers and a diagram $e$ with two. Each point is a word, and each arrow is a layer. The upper route applies $d$ first, and the lower route applies $e$ first. Each of the six squares is one interchange move.
:::

## The category of diagrams

Lists of layers do not form a monoidal category, because $d$ and $e$ side by side need an order. Modulo the move they do.

Let $\mathcal{D}(\Sigma)$ have the words over $S$ as objects and the classes of diagrams under $\sim$ as morphisms. For diagrams $d \colon p \to p'$ and $e \colon q \to q'$ we set
$$ p \otimes q = p \, q , \qquad d \otimes e = (p' \cdot e) \circ (d \cdot q) . $$ {#eq:strd-tensor}
So the layers of $d$ come first, and then the layers of $e$. The unit is the empty word $()$. We write $f$ also for the diagram $s(f) \to t(f)$ with the single layer $((), f, ())$.

For the universal property let $\mathcal{C}$ be a strict monoidal category. An *assignment* $X$ of $\Sigma$ in $\mathcal{C}$ is an object $X_a$ for each letter $a$ and a morphism $X_f \colon s(f)(X) \to t(f)(X)$ for each box $f$. Here $p(X) = X_{a_1} \otimes \dots \otimes X_{a_n}$ for a word $p = a_1 \cdots a_n$, and $()(X) = I$.

::: theorem thm:strd-free (Diagrams form the free strict monoidal category)
Let $\Sigma$ be a monoidal signature.

1. With @eq:strd-tensor, $\mathcal{D}(\Sigma)$ is a strict monoidal category.
2. Let $\mathcal{C}$ be a strict monoidal category and let $X$ be an assignment of $\Sigma$ in $\mathcal{C}$. Then there is exactly one strict monoidal functor $\mathcal{D}(\Sigma) \to \mathcal{C}$ that sends each letter $a$ to $X_a$ and each box $f$ to $X_f$.
:::

::: proof
We check that all operations respect the move, and then the axioms. For the universal property we give each layer a value and use the interchange law of $\mathcal{C}$.

*The operations are defined on classes.* A move inside $d$ or $e$ is a move inside $e \circ d$. The operation $x \cdot (-) \cdot y$ sends the two pairs of @eq:strd-move for the words $u, v, w$ to the two pairs for $x \, u, v, w \, y$. So it respects $\sim$, and then the same holds for $\otimes$.

*Category and functor.* Composition is the joining of lists, so it is associative, and the lists $1_p$ are identities. The product $1_p \otimes 1_q$ has no layers, so it is $1_{pq}$. Let $d \colon p \to p'$, $d' \colon p' \to p''$, $e \colon q \to q'$ and $e' \colon q' \to q''$. Then
$$ (d' \otimes e') \circ (d \otimes e) = (p'' \cdot e') \circ (d' \cdot q') \circ (p' \cdot e) \circ (d \cdot q) \sim (p'' \cdot e') \circ (p'' \cdot e) \circ (d' \cdot q) \circ (d \cdot q) , $$
by @lem:strd-exchange for $d'$ and $e$. The last diagram is $(p'' \cdot (e' \circ e)) \circ ((d' \circ d) \cdot q) = (d' \circ d) \otimes (e' \circ e)$. So $\otimes$ is a functor.

*Strictness.* On words $(p \, q) \, r = p \, (q \, r)$ and $() \, p = p = p \, ()$. Let $h \colon r \to r'$ be a third diagram. Then $(d \otimes e) \otimes h$ and $d \otimes (e \otimes h)$ are both the list $(p' \, q' \cdot h) \circ (p' \cdot e \cdot r) \circ (d \cdot q \, r)$, and $1_{()} \otimes d = d = d \otimes 1_{()}$ as lists. So identities are natural maps in the places of $\alpha$, $\lambda$ and $\rho$, and the pentagon and the triangle commute. This proves part 1.

*Existence.* Send a word $p$ to $p(X)$, a layer $(u, f, v)$ to the morphism $1_{u(X)} \otimes X_f \otimes 1_{v(X)}$, a diagram to the composite of the values of its layers, and $1_p$ to the identity. Write $1_u$ for $1_{u(X)}$. By the interchange law in $\mathcal{C}$ both pairs of @eq:strd-move have the value
$$ 1_u \otimes X_f \otimes 1_v \otimes X_g \otimes 1_w . $$ {#eq:strd-both}
The law holds for all objects, so it covers the case that a source or a target is $I$. Hence equivalent diagrams have the same value, and we get a functor $D \colon \mathcal{D}(\Sigma) \to \mathcal{C}$. By definition $D(p \otimes q) = D(p) \otimes D(q)$. Since $1_x \otimes (-) \otimes 1_y$ is a functor, $D(x \cdot d \cdot y) = 1_x \otimes D(d) \otimes 1_y$. So
$$ D(d \otimes e) = \bigl( 1_{p'} \otimes D(e) \bigr) \circ \bigl( D(d) \otimes 1_q \bigr) = D(d) \otimes D(e) , $$
and $D$ is strict monoidal.

*Uniqueness.* A strict monoidal functor $D$ has $D(()) = I$ and $D(p \otimes q) = D(p) \otimes D(q)$, so the objects $X_a$ determine it on words. By @eq:strd-tensor the layer $(u, f, v)$ is the morphism $1_u \otimes f \otimes 1_v$ of $\mathcal{D}(\Sigma)$. So its value must be $1_u \otimes X_f \otimes 1_v$. Each diagram is a composite of layers, so $D$ is determined on all morphisms.
:::

We write $d(X)$ for the value $D(d)$ of a diagram, as in the notation $v(X)$ of Chapter 2.

The theorem is the reason for the choice of the move. With fewer exchanges, for example not those with an empty middle word $v$, the product $\otimes$ is no functor. With more, some assignment has two values for one class.

::: check chk:strd-interchange
1. Take $f \colon a \to a$ and $g \colon b \to b$. Write the two diagrams $a \, b \to a \, b$ in which each box occurs once, and give the words $u, v, w$ of the move between them.
2. Can the layers $((), g, a)$ and $(b, f, ())$ of @ex:strd-cup be exchanged in two ways?
3. The layers of $(p' \cdot e) \circ (d \cdot q)$ are 4 layers of $d$ and 5 layers of $e$. How many moves does the proof of @lem:strd-exchange use?
:::
