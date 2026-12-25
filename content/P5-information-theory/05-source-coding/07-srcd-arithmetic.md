---
title: Arithmetic coding
---

We want to code a whole text $x^n = x_1 x_2 \ldots x_n$ as one letter of the alphabet $\mathcal{X}^n$. The words of length $n$ are in the order of a dictionary: the first place where two words differ decides. The piece of the text is an interval of the length $p(x^n)$. We find it letter by letter.

A model gives for each past $x^{i-1}$ a law $p(\cdot \mid x^{i-1})$ of the next letter. By @eq:entr-word, $p(x^n) = \prod_i p(x_i \mid x^{i-1})$ is then a law on $\mathcal{X}^n$. The model can be the true law of a source or any guess, for example a Markov chain. Start with the interval $[0, 1)$. At each step cut the interval of $x^{i-1}$ into pieces for the letters, in the order of the alphabet and in proportion to the numbers $p(a \mid x^{i-1})$. Keep the piece of the letter $x_i$. The interval of $x^i$ is $I(x^i) = [F(x^i), F(x^i) + p(x^i))$ with
$$ F(x^i) = F(x^{i-1}) + p(x^{i-1}) \sum_{a < x_i} p(a \mid x^{i-1}) , \qquad p(x^i) = p(x^{i-1}) \, p(x_i \mid x^{i-1}) , $$ {#eq:srcd-refine}
and with $F(x^0) = 0$, $p(x^0) = 1$. The next lemma gives an interval a word.

::: lemma lem:srcd-dyadic (A word inside an interval) {lean="none: not in Mathlib in this form"}
Let $[s, s + \delta) \subseteq [0, 1)$ with $\delta > 0$, and let $\ell = \lceil \log \frac1\delta \rceil + 1$. Put $z = 2^{-\ell} \lceil 2^\ell s \rceil$, the first multiple of $2^{-\ell}$ at $s$ or later. Then $[z, z + 2^{-\ell}) \subseteq [s, s + \delta)$. It is the interval $J(u)$ of a word $u$ of $\ell$ bits.
:::

::: proof
We have $s \le z < s + 2^{-\ell}$ and $2 \cdot 2^{-\ell} \le \delta$. So $z + 2^{-\ell} < s + 2 \cdot 2^{-\ell} \le s + \delta \le 1$. Hence $2^\ell z$ is a whole number from 0 to $2^\ell - 1$, and $u$ is this number, written with $\ell$ bits.
:::

::: theorem thm:srcd-arithmetic (Arithmetic code) {lean="none: not in Mathlib"}
Let $p(x^n)$ be the law of a model on $\mathcal{X}^n$. For each text with $p(x^n) > 0$ let $c(x^n)$ be the word of @lem:srcd-dyadic for its interval $I(x^n)$. Then $c(x^n)$ has
$$ \ell(x^n) = \Big\lceil \log \frac1{p(x^n)} \Big\rceil + 1 < \log \frac1{p(x^n)} + 2 $$
bits. For fixed $n$ these words form a prefix-free code. If $X^n$ has the law of the model, the mean length is less than $H(X^n) + 2$.
:::

::: proof
The intervals $I(x^n)$ for the different texts of length $n$ have no common points: at the first place where two texts differ, @eq:srcd-refine keeps two different pieces. By @lem:srcd-dyadic each $J(c(x^n))$ lies inside $I(x^n)$. By @lem:srcd-intervals no word is a start of another. The mean of $\log \frac1{p(X^n)}$ is $H(X^n)$.
:::

A code of this kind is an **arithmetic code**. If the true law is $q$ and the model has the law $p$, then the mean length lies between $H + D(q \,\Vert\, p)$ and $H + D(q \,\Vert\, p) + 2$, where $H$ is the entropy of $q$ on $\mathcal{X}^n$. (Each text that occurs must have a positive chance in the model.) So a law on texts and a code for texts are nearly the same thing. A law gives a code that needs at most 2 bits more than $\log(1/p(x^n))$. Conversely, a uniquely decodable code gives numbers $2^{-\ell(x^n)}$ with a sum of at most 1. Section 6.3 uses this to choose a model for an unknown source.

::: example ex:srcd-abac (The word abac)
Let the letters be independent with the chances $p(a) = 0.6$, $p(b) = 0.3$, $p(c) = 0.1$. The intervals for the text $abac$ are

| Text so far | Interval | Width |
| --- | --- | --- |
| $a$ | $[0, 0.6)$ | 0.6 |
| $ab$ | $[0.36, 0.54)$ | 0.18 |
| $aba$ | $[0.36, 0.468)$ | 0.108 |
| $abac$ | $[0.4572, 0.468)$ | 0.0108 |

We have $\log(1/0.0108) = 6.53$, so $\ell = 8$. Now $2^8 \cdot 0.4572 = 117.04$, and the next whole number is 118. It has the bits 01110110, and this is the code word. Its interval is $[0.4609, 0.4648)$. @fig:srcd-arithmetic shows the four steps.
:::

::: figure fig:srcd-arithmetic {fig=p5-srcd-arithmetic width=1.0}
The four refinements for the text $abac$. Each row shows the interval of the text so far, stretched to the full width, and its three pieces. The shaded piece is the interval of the next row. The bar below the last row is the interval of the code word 01110110.
:::

## How to read the text back

The reader knows the model, the number $n$ and the bits. Let $t$ be the number whose digits are the code word and then finitely many others, for example the next text in the file. Then $t \in J(c(x^n)) \subseteq I(x^n)$. The intervals of the starts of the text contain $I(x^n)$, so $t \in I(x^i)$ for each $i \le n$. The reader follows the same steps. If he knows $x^{i-1}$, he cuts $I(x^{i-1})$ into the same pieces and finds the one that contains $t$. It is the piece of $x_i$, since the pieces have no common points.

The words of texts of different lengths can be starts of each other. For example, the text $a$ and the text $aa$ have intervals with the same left end. With the law of @ex:srcd-abac they have the words 00 and 000. So the reader must know $n$. We can write $n$ in front of the text, or add a special letter to the alphabet that marks the end.

## The amount of work

For each letter the writer needs the sum $\sum_{a < x_i} p(a \mid x^{i-1})$ and then two multiplications and one addition, by @eq:srcd-refine. If the model gives the sums, there are $2n$ multiplications and $n$ additions for the whole text. Compare this with a list of $\lvert \mathcal{X} \rvert^n$ words for Huffman's code. The reader also has to find the right piece, with at most $\lceil \log \lvert \mathcal{X} \rvert \rceil$ comparisons if the sums are given in order.

But the count hides something: the numbers get long. In the example the width after four letters needs four decimal places. If all chances are multiples of $2^{-w}$, then $F(x^i)$ and $p(x^i)$ need up to $iw$ bits. One operation on such numbers costs a time that grows with $i$, and the whole text costs a time that grows like $n^2$. The next section keeps only $w$ bits of the width and still loses nearly nothing.

::: check chk:srcd-arithmetic
1. Find the interval and the code word of the text $ca$ for the law of @ex:srcd-abac.
2. A model gives a letter the chance 0 after a certain past, but the letter occurs. What goes wrong?
3. Let all letters have the chance $\frac12$ and let the alphabet be $\{0, 1\}$. What is the code word of $x^n$?
:::
