---
title: Signatures and diagrams
---

What do we need to write down so that a second person can draw the same picture? We need the strands, the boxes, and the place of each box.

In this chapter a *word* is a finite sequence of letters without brackets, so it is a plain word in the sense of @def:mlch-word. The empty word is $()$. We write $p \, q$ for the word $p$ followed by the word $q$, and $S^*$ for the set of all words in the letters of a set $S$.

::: definition def:strd-signature (Monoidal signature)
A **monoidal signature** $\Sigma$ consists of a set $S$, whose elements are called *letters*, a set $B$, whose elements are called *boxes*, and two maps $s, t \colon B \to S^*$. The word $s(f)$ is the *source* of the box $f$ and $t(f)$ is its *target*. We write $f \colon s(f) \to t(f)$.
:::

The source of $f$ lists the strands that enter $f$ from above, and the target lists the strands that leave it below. Both words may be empty. A box $s \colon () \to ()$ stands for a scalar.

::: example ex:strd-signature (Two signatures)
1. The signature of a monoid has one letter $a$ and two boxes $m \colon a \, a \to a$ and $i \colon () \to a$, for the product and the unit.
2. For the examples of this section we take the letters $a$, $b$, $c$ and the boxes $f \colon a \, b \to c$, $g \colon c \to b \, a$ and $k \colon a \to ()$.
:::

If a box $a \to a$ is applied to the word $a \, a$, we must say to which $a$. So each step of our list names a box and all strands beside it.

::: definition def:strd-diagram (Layer, diagram)
Let $\Sigma$ be a monoidal signature. A *layer* is a triple $(u, f, v)$ of a box $f$ and two words $u, v \in S^*$. Its source is the word $u \, s(f) \, v$ and its target is $u \, t(f) \, v$. A **string diagram** $d \colon p \to q$ over $\Sigma$ is a finite sequence of layers $l_1, \dots, l_n$ that fit. The source of $l_1$ is $p$, the source of each $l_{i+1}$ is the target of $l_i$, and the target of $l_n$ is $q$. For $n = 0$ this means $p = q$, and we write $1_p$ for this diagram without layers.
:::

In the *picture* of a diagram each layer is a horizontal strip, with the first layer at the top. In the strip of $(u, f, v)$ the strands of $u$ run down on the left of the box $f$, and the strands of $v$ on the right. On the border between two strips we read a word, as in @fig:strd-layers.

::: figure fig:strd-layers {fig=f14-strd-layers width=0.9}
The diagram of @ex:strd-three with its three layers. The dashed lines cut the picture into strips, and the word on the right of each line lists the strands that the line meets. The right column gives the layers.
:::

::: example ex:strd-three (Three boxes)
With the boxes $f$, $g$ and $k$ of @ex:strd-signature we take the diagram $a \, b \, c \to c \, b$ with the layers $((), f, c)$, $(c, g, ())$, $(c \, b, k, ())$. The words on the borders are $a \, b \, c$, then $c \, c$, then $c \, b \, a$, then $c \, b$. The box $f$ does not touch the other two, so it can be applied later. This gives two more lists:
$$ (a \, b, g, ()) , \ \bigl( (), f, b \, a \bigr) , \ (c \, b, k, ()) \qquad \text{and} \qquad (a \, b, g, ()) , \ (a \, b \, b, k, ()) , \ \bigl( (), f, b \bigr) . $$
The box $k$ uses the strand $a$ that $g$ makes, so $k$ always comes after $g$. These three lists are all orders.
:::

We need three operations on diagrams.

- *Composition.* For $d \colon p \to q$ and $e \colon q \to r$ let $e \circ d \colon p \to r$ be the layers of $d$, followed by the layers of $e$.
- *Strands on the left.* For a word $x$ and $d \colon p \to q$ let $x \cdot d \colon x \, p \to x \, q$ have the layer $(x \, u, f, v)$ for each layer $(u, f, v)$ of $d$.
- *Strands on the right.* In the same way $d \cdot y \colon p \, y \to q \, y$ has the layers $(u, f, v \, y)$.

The rules $x \cdot (e \circ d) = (x \cdot e) \circ (x \cdot d)$, $(x \, x') \cdot d = x \cdot (x' \cdot d)$ and $(x \cdot d) \cdot y = x \cdot (d \cdot y)$ hold, and so do the first two on the right. Both sides are the same list of layers.

::: check chk:strd-diagrams
1. Over the signature of a monoid, write the diagram $a \to a$ that first puts $i$ to the left of the strand and then applies $m$.
2. Which word is the source of the diagram $(a, m, a)$, $((), m, a)$, $((), m, ())$, and which word is its target?
3. In which of the three lists of @ex:strd-three does $k$ stand higher than $f$?
:::
