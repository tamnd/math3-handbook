---
title: Sliding into the empty cell
---

Chapter 6 put a word $u$ into a tableau $P(u)$ by row insertion, one letter after another. It also defined Knuth equivalence, and showed two facts. Each word is Knuth equivalent to the reading word of its insertion tableau, and Knuth equivalent words have insertion tableaux of the same shape. One question was left open. Do Knuth equivalent words have the same insertion tableau? This chapter proves that they do. The tool is a second way to make a tableau, which Schützenberger called jeu de taquin [@schutzenberger1977].

## A game on skew tableaux

Take a skew tableau $T$ of shape $\lambda/\mu$, and take a corner $c$ of the inner shape $\mu$. Remove $c$ from $\mu$. Now $c$ is an empty cell inside the outer shape. Look at the entries right of $c$ and below $c$, and let the smaller one slide into $c$. If they are equal, the entry below slides. Then the empty cell is where this entry was, and we do the same there. When the empty cell has no right and no lower neighbor, it is a corner of the outer shape, and we remove it. This is one slide. The inner shape has lost one cell and the outer shape has lost one cell. @sec:jdtq-slides proves that the result is again a skew tableau.

We repeat the slides until the inner shape is empty. Then we have a tableau of a straight shape. At each stage we can choose the inner corner for the next slide, so the game has many orders. Here is a small case. Let

$$ T = \cdot\,\cdot\,2 \mid \cdot\,1 \mid 3\,4 , $$

with the shape $(3, 2, 2)/(2, 1)$. The dots are the cells of $\mu$. This $\mu$ has two corners, $(1, 2)$ and $(2, 1)$.

- Start with $(1, 2)$. The entry $1$ below it moves up, and then the entry $4$ below the new empty cell moves up. This gives $\cdot\,1\,2 \mid \cdot\,4 \mid 3$. Next, $(2, 1)$ is the only inner corner. The entry $3$ moves up, and we get $\cdot\,1\,2 \mid 3\,4$. A last slide into $(1, 1)$ moves $1$ left and $2$ left, and gives $1\,2 \mid 3\,4$.
- Start with $(2, 1)$. The entry $1$ moves left and then $4$ moves up, which gives $\cdot\,\cdot\,2 \mid 1\,4 \mid 3$. The slide into $(1, 2)$ moves $2$ left and gives $\cdot\,2 \mid 1\,4 \mid 3$. The slide into $(1, 1)$ moves $1$ up and then $3$ up, and gives $1\,2 \mid 3\,4$ again.

@fig:jdtq-orders shows the two orders. The stages between are different, and they have different shapes. But both orders end in the same tableau. It is $P(3\,4\,1\,2)$, the insertion tableau of the reading word of $T$. Insert $3$, then $4$, then $1$, which bumps $3$, then $2$, which bumps $4$.

::: figure fig:jdtq-orders {fig=d6-jdtq-orders width=0.97}
The skew tableau $T = \cdot\,\cdot\,2 \mid \cdot\,1 \mid 3\,4$ rectified in its two orders. The dots mark the cells of the inner shape, and the darker cell is the inner corner of the next slide. In the top row the first slide goes into $(1, 2)$, and in the bottom row into $(2, 1)$. The middle stages have the shapes $(3, 2, 1)/(1, 1)$ and $(3, 2)/(1)$ in the top row, and $(3, 2, 1)/(2)$ and $(2, 2, 1)/(1)$ in the bottom row. Both rows end in $1\,2 \mid 3\,4 = P(3\,4\,1\,2)$.
:::

## What the chapter proves

This is no accident. The main results are these.

1. A slide changes the reading word only by Knuth moves (@prop:jdtq-slide-knuth). So all orders end in $P(w(T))$, where $w(T)$ is the reading word of $T$ (@thm:jdtq-rectification). This tableau is the rectification of $T$.
2. Two words are Knuth equivalent exactly when they have the same insertion tableau (@thm:jdtq-plactic-classes). So the classes of words are in bijection with the tableaux. The classes form a monoid, the plactic monoid of Lascoux and Schützenberger [@lascouxschutzenberger1981].
3. The product in this monoid is a product of tableaux. We can compute it by insertion, by slides or by reading words (@prop:jdtq-product).
4. In the plactic monoid, the sum $S_\lambda$ of all tableaux of shape $\lambda$ behaves like the Schur polynomial $s_\lambda$. These sums commute, and they multiply like Schur polynomials (@thm:jdtq-plactic-symmetric).
5. Evacuation is an involution on the tableaux of a given shape. It reverses the weight. We can compute it by the reversed word or by slides (@thm:jdtq-evacuation).

The proof of item 2 does not use slides. It uses Greene's theorem from Chapter 6 and a new lemma on the restriction of Knuth moves. Slides come back in item 1, where the theorem of item 2 shows that the order does not matter.

Throughout the chapter, a tableau is a semistandard tableau of a straight shape, with positive integer entries. A word is a finite sequence of positive integers. We write a tableau by its rows from top to bottom, with bars between the rows, and we write a skew tableau in the same way with a dot for each cell of the inner shape. For a word $u$ we write $P(u)$ for its insertion tableau and $u \equiv u'$ for Knuth equivalence. Our test program is the package `slides` in `examples/D6/slides`. It checked the statements of the chapter on small cases, and each section says what it checked.

::: check chk:jdtq-opening
1. Find the reading word of $T = \cdot\,\cdot\,2 \mid \cdot\,1 \mid 3\,4$. The cells of $\mu$ do not count.
2. Rectify $\cdot\,1 \mid 2$ and $\cdot\,2 \mid 1$. Compare the results with $P(2\,1)$ and $P(1\,2)$.
3. Rectify the skew tableau $\cdot\,\cdot\,1 \mid 1$ of shape $(3, 1)/(2)$ in its only order.
:::
