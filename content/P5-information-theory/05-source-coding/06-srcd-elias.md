---
title: A code without sorting
---

Huffman's algorithm needs all chances at once and sorts them. The proof of Kraft's inequality sorts the lengths. There is a code that needs no sorting. It finds the word of a letter from its place in the alphabet, and this idea leads to arithmetic codes.

Let $\mathcal{X}$ be a finite alphabet in a fixed order. Cut the unit interval into pieces, one for each letter, in this order. The piece of the letter $x$ is
$$ I(x) = \big[ F(x), \; F(x) + p(x) \big) , \qquad F(x) = \sum_{a < x} p(a) . $$ {#eq:srcd-piece}
The number $F(x)$ is the sum of the chances of all letters before $x$. The pieces have no common points, and together they are $[0, 1)$. Letters with $p(x) = 0$ have an empty piece.

An interval of a word fits into $I(x)$ if the word is long enough. Take the middle of the piece, and cut its list of digits after enough places.

::: theorem thm:srcd-elias (Shannon-Fano-Elias code) {lean="none: not in Mathlib"}
For each letter $x$ with $p(x) > 0$ let $m_x = F(x) + \frac12 p(x)$ be the middle of its piece. Let $c(x)$ be the word of the first
$$ \ell_x = \Big\lceil \log \frac1{p(x)} \Big\rceil + 1 $$
binary digits of $m_x$. Then $J(c(x)) \subseteq I(x)$. The code is prefix-free, and it keeps the order: if $x < y$, then $c(x)$ comes before $c(y)$ in the order of a dictionary. Its mean length satisfies $L < H(X) + 2$.
:::

::: proof
Let $z = 0.c(x)$. We cut off digits, so $z \le m_x < z + 2^{-\ell_x}$. The choice of $\ell_x$ gives $2^{-\ell_x} \le \frac12 p(x)$. Therefore
$$ z > m_x - 2^{-\ell_x} \ge m_x - \tfrac12 p(x) = F(x) , \qquad z + 2^{-\ell_x} \le m_x + \tfrac12 p(x) = F(x) + p(x) . $$
So $J(c(x)) = [z, z + 2^{-\ell_x}) \subseteq I(x)$. The pieces have no common points, so by @lem:srcd-intervals no word is a start of another. For $x < y$ the interval $J(c(x))$ lies to the left of $J(c(y))$. At the first digit where the two words differ, $c(x)$ has the smaller digit, because its number is smaller. The mean of $\ell_x < \log \frac1{p(x)} + 2$ is less than $H(X) + 2$.
:::

This is the **Shannon-Fano-Elias code**. Its lengths are one more than those of the Shannon code. This digit pays for the order: without it, the words of length $\lceil \log(1/p(x)) \rceil$ need a sorted list.

::: example ex:srcd-elias (The five letters again)
In the order $a, b, c, d, e$ the middles are 0.2, 0.5, 0.7, 0.85 and 0.95. The lengths are 3, 4, 4, 5, 5. The words are 001, 1000, 1011, 11011 and 11110. The mean is 3.8, worse than the fixed length of 3. @fig:srcd-elias shows the middles.
:::

::: figure fig:srcd-elias {fig=p5-srcd-elias width=0.9}
The Shannon-Fano-Elias code of the five letters. The height of a step is the chance of its letter. The dot is the middle of the step, and the thick bar is the interval of the code word. Each bar lies inside its step.
:::

For single letters the code is bad. Its value is that it works for each alphabet, also for the alphabet of all words of length $n$, without a list of the other words. Two digits for the whole block are $\frac2n$ digits for each letter. The program needs only the number $F(x^n)$. The next section computes it.

::: check chk:srcd-elias
1. Compute the code for the law $(\frac12, \frac14, \frac14)$. Which words can be made shorter?
2. Why does the proof take the middle of the piece and not its left end?
:::
