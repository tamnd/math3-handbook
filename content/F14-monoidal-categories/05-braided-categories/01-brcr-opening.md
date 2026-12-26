---
title: Swapping twice
---

Three people stand in a row, $A$, $B$ and $C$, and they want to stand in the order $C$, $B$, $A$. In one step two neighbours exchange their places. One way is to exchange the first two, then the last two, then the first two again. Another way starts with the last two. Do the two ways give the same result?

## Vectors

For vector spaces the answer is yes. Let $\sigma(v \otimes w) = w \otimes v$. Starting on the left $u \otimes v \otimes w$ goes to $v \otimes u \otimes w$, to $v \otimes w \otimes u$ and to $w \otimes v \otimes u$. Starting on the right we go through $u \otimes w \otimes v$ and $w \otimes u \otimes v$ to the same vector $w \otimes v \otimes u$. So both maps are the same. Also $\sigma \circ \sigma = 1$. So with these exchanges a map depends only on the final order of the factors.

Now let the vectors have degrees 0 or 1, and use the sign rule $\sigma(v \otimes w) = (-1)^{\lvert v \rvert \lvert w \rvert} \, w \otimes v$ (@prop:mcc-graded-symmetric). Each pair of vectors changes its order exactly once, in both ways. So both ways give the sign $(-1)^{\lvert u \rvert \lvert v \rvert + \lvert u \rvert \lvert w \rvert + \lvert v \rvert \lvert w \rvert}$. Again they agree, and again $\sigma \circ \sigma = 1$.

## Strings

Now $A$, $B$ and $C$ hold strings that are fixed at the ceiling, and all steps are made in the same way: the one who comes from the left passes in front. Each pair crosses once, in both ways. The string of $A$ is always in front of the two others, and the string of $B$ is in front of the string of $C$. So the strings lie in three layers, and we can push one picture into the other. The two ways agree. @fig:brcr-yang-baxter in the next section shows both pictures.

But an exchange done twice is not the identity, by @fig:brcr-double-swap. So now a result does not depend on the final order only. And if in some steps the person from the left passes behind, then the two ways can differ. In @ex:brcr-reverse we prove this for one pair of pictures.

So we have three questions.

1. Which rules must an exchange $\sigma_{A, B} \colon A \otimes B \to B \otimes A$ satisfy so that pictures with crossing strands have a value? F6 gives two hexagons. @sec:brcr-braidings asks for the solutions on graded spaces.
2. When are two pictures with crossings the same? @sec:brcr-braid-group and @sec:brcr-symmetric-group answer this with a group for the strings and with the symmetric group for the swaps.
3. Are the two hexagons enough? This is the coherence theorem in @sec:brcr-coherence.

The last three sections use the answers, first for symmetric categories and then for a category that gets a braiding by force.

## How we read a picture

We fix the rules here, because books differ.

- A picture is read from top to bottom, as in Chapter 3. So $g \circ f$ has $f$ at the top.
- In the picture of the braiding $\sigma_{A, B} \colon A \otimes B \to B \otimes A$ the strand of $A$ goes from the upper left to the lower right, and it lies *over* the strand of $B$. The strand below is drawn with a gap.
- In the picture of $\sigma_{A, B}^{-1} \colon B \otimes A \to A \otimes B$ the strand from the upper left lies *under* the other one.

::: check chk:brcr-opening
1. In a picture of $\sigma_{B, A} \circ \sigma_{A, B}$, which strand lies in front at the upper crossing, and which one at the lower crossing?
2. Four vectors of degree 1 are put in the reverse order by the sign rule. Which sign do you get?
3. How many exchanges of neighbours do you need at least to reverse a row of four people?
:::
