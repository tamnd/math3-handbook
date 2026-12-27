---
title: Channel capacity
---

An old typewriter has 26 keys. When you press a key, it prints the letter of the key or the next letter of the alphabet, each with the chance $\frac12$. After Z comes A again. Somebody reads the page and wants to know which keys you pressed. How much can you tell this reader with one stroke?

@fig:cpty-typewriter shows a safe way. Use only every second key. Then no two keys can print the same letter, so the reader is never in doubt. There are 13 such keys, and a stroke carries $\log 13 = 3.70$ bits. The other 13 keys are not used at all. Could a clever use of all 26 keys carry more?

::: figure fig:cpty-typewriter {fig=p5-cpty-typewriter width=1.0}
A part of the typewriter. Each key prints its own letter or the next one, each with the chance $\frac12$. The dark keys A, C, E, G are every second key. No two of them can print the same letter.
:::

The answer is no, and this chapter says why. The machine is a channel: for each input it gives a law on the outputs. The sender chooses the law of the inputs, and the information between input and output depends on this choice. Its largest value is the capacity of the channel. A bound for the capacity has to cover all input laws at once, and we find a test that does this with one short computation.

Two questions guide the chapter. How do we find the best input law, and how do we know that it is the best? And what happens if we use a channel many times, or several channels together? The last section turns the picture around. There the unknown input is a source of a text, and the capacity is the price that a coder pays for not knowing the source.

Capacity is a formula in this chapter. That it is also the largest rate of codes with small errors is the subject of Chapters 8 and 9.

## Goals

After this chapter you can:

- write a channel as a matrix and find the law of the output;
- say what a channel without memory is, and why feedback changes the formula for a word;
- prove that a best input law exists, and test with one condition for each letter if a given law is the best;
- compute the capacity of the common channels by hand, and of any finite channel by an algorithm with a proved error bound;
- compute the capacity of several channels that you use side by side or as a choice;
- say which part of the capacity is left if no error at all is allowed;
- compute the price for not knowing which of finitely many sources wrote a text.

## Prerequisites

Chapter 1: @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @cor:entr-subadditivity, and @eq:entr-small once. Chapter 2: @def:mutu-divergence, @thm:mutu-nonnegative, @prop:mutu-forms, @thm:mutu-concave-convex, @prop:mutu-continuous, @thm:mutu-data-processing, @thm:mutu-divergence-processing, and @eq:mutu-cross once. The exercises also use @thm:mutu-contraction and @thm:mutu-pinsker. P1: @thm:jensen. N3: @thm:cpt-heine-borel, @prop:cpt-rm-sequential, @thm:mcont-extreme-value. Two exercises use linear algebra: vectors are linearly independent if only the sum with all coefficients 0 gives the zero vector, and more than $m$ vectors in $\mathbb{R}^m$ are never linearly independent. The text on zero errors uses a graph and an [[independent-set|independent set]] of its vertices from D1.

All alphabets are finite and not empty, $\log$ has the base 2, and $\ln$ is the natural logarithm. As in Chapter 2, a channel $W$ from $\mathcal{X}$ to $\mathcal{Y}$ gives for each input $x$ a law $W_x$ on $\mathcal{Y}$ with $W_x(y) = W(y \mid x)$. An input with the law $p$ has an output with the law $pW$, and $I(p, W)$ is the information between the two. By @eq:mutu-mean-divergence,
$$ I(p, W) = \sum_{x \in \mathcal{X}} p(x) \, D(W_x \,\Vert\, pW) . $$ {#eq:cpty-mean}
Here and later a term with $p(x) = 0$ is $0$, also if its divergence is $\infty$. The law $\delta_x$ gives the letter $x$ the chance 1.

The programs are in `examples/P5/capacity/`.
