---
title: The entropy bounds
---

Let $X$ be a random letter with the law $p$. A code with the lengths $\ell_x$ has the mean length
$$ L = \mathbb{E}[\ell_X] = \sum_x p(x) \, \ell_x . $$
We look for the least $L$ under the condition of Kraft. In @ex:entr-no-fewer a method of questions was a code with two digits. The same proof works for all codes.

::: theorem thm:srcd-entropy-bound (Bounds of the mean length) {lean="none: not in Mathlib"}
Let $X$ have the law $p$ on a finite or countable alphabet $\mathcal{X}$, and let codes have $D$ digits.

1. Each uniquely decodable code for $\mathcal{X}$ has $L \ge H_D(X)$. If $H(X) < \infty$, equality holds exactly if $p(x) = D^{-\ell_x}$ for all $x \in \mathcal{X}$.
2. Let at least two letters have a positive chance, and let $H(X) < \infty$. Then the letters of positive chance have a prefix-free code with $L < H_D(X) + 1$.
3. If only one letter has a positive chance, then $H_D(X) = 0$, and the least $L$ is 1.
:::

::: proof
*Part 1.* Put $q(x) = D^{-\ell_x}$. By @thm:srcd-mcmillan, $\sum_x q(x) \le 1$. Gibbs' inequality (@lem:entr-gibbs) gives
$$ H(X) \le \sum_x p(x) \log \frac1{q(x)} = \sum_x p(x) \, \ell_x \log D = L \log D . $$
Divide by $\log D$. For $H(X) = \infty$ this says $L = \infty$. For $H(X) < \infty$ equality holds exactly if $q = p$ on the whole alphabet.

*Part 2.* Now $0 < p(x) < 1$ for each letter of positive chance. Take
$$ \ell_x = \Big\lceil \log_D \frac1{p(x)} \Big\rceil \ge 1 . $$ {#eq:srcd-shannon}
Then $D^{-\ell_x} \le p(x)$, so the sum of Kraft is at most 1. By @thm:srcd-kraft there is a prefix-free code with these lengths. We have $\ell_x < \log_D \frac1{p(x)} + 1$, and the mean over $p$ gives $L < H_D(X) + 1$.

*Part 3.* The entropy is $1 \cdot \log 1 = 0$. A code word is not empty, so $L \ge 1$, and a word of one digit has $L = 1$.
:::

The code with the lengths of @eq:srcd-shannon is the **Shannon code** of the law $p$. A letter gets the number of digits that its surprise $\log_D(1/p(x))$ asks for, rounded up. All the loss comes from the rounding.

In part 1 a letter with the chance 0 counts too. Its code word costs nothing in the mean, but it takes a part of Kraft's sum. So a code with such a letter never has equality. For $D = 2$ equality needs chances such as $\frac12, \frac14, \frac18, \frac18$.

::: example ex:srcd-ten (Ten letters)
Ten letters have the chances 0.24, 0.18, 0.14, 0.11, 0.09, 0.08, 0.06, 0.05, 0.03 and 0.02. The entropy is 3.015. The Shannon code has the lengths 3, 3, 3, 4, 4, 4, 5, 5, 6, 6 and the mean 3.65. Its Kraft sum is $\frac{21}{32}$, so many words are free. A best code, from the next section, has the mean 3.05. @fig:srcd-lengths compares the lengths.
:::

::: figure fig:srcd-lengths {fig=p5-srcd-lengths width=1.0}
The lengths of the Shannon code (bars) and of Huffman's code (points) for ten letters. The line shows $\log(1/p(x))$. The Shannon code never goes below the line. Huffman's code does so for seven of the ten letters, and it has the smaller mean, 3.05 against 3.65.
:::

## The cost of a wrong law

A code is made for a law $q$, but the letters have the law $p$. The divergence of Chapter 2 is the price for each letter, up to one bit.

::: proposition prop:srcd-wrong-law (Code for a wrong law) {lean="none: not in Mathlib"}
Let $\mathcal{X}$ be finite, let $p$ and $q$ be laws on $\mathcal{X}$, and let $0 < q(x) < 1$ for all $x$. The lengths $\ell_x = \lceil \log(1/q(x)) \rceil$ belong to a prefix-free code with two digits. If $X$ has the law $p$, the mean length satisfies
$$ H(X) + D(p \,\Vert\, q) \le L < H(X) + D(p \,\Vert\, q) + 1 . $$
:::

::: proof
Since $q(x) < 1$, each $\ell_x$ is at least 1. Since $2^{-\ell_x} \le q(x)$, the sum of Kraft is at most 1, and the code exists. Take the mean over $p$ in $\log \frac1{q(x)} \le \ell_x < \log \frac1{q(x)} + 1$. By @eq:mutu-cross the mean of $\log(1/q(X))$ is $H(X) + D(p \,\Vert\, q)$.
:::

For example, let the ten letters of @ex:srcd-ten be equally likely in truth. Their entropy is $\log 10 = 3.322$. With the Shannon code of the wrong law the mean length is $\frac1{10}(3 + 3 + 3 + 4 + 4 + 4 + 5 + 5 + 6 + 6) = 4.3$. The divergence of the uniform law from the law of the example is 0.354, so the bounds are 3.676 and 4.676.

## Blocks of letters

One bit for each letter is a high price if the entropy is small. A code for blocks of $n$ letters pays the price of the rounding once for the block.

::: corollary cor:srcd-blocks (Codes for blocks) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be a stationary source with a finite alphabet and the entropy rate $\overline H$. Let $L_n$ be the least mean length of a uniquely decodable code with two digits for the words $X^n$. Then
$$ H(X^n) \le L_n \le H(X^n) + 1 , $$
and $\frac1n L_n \to \overline H$. No code for blocks costs less than $\overline H$ for each letter.
:::

::: proof
The word $X^n$ is one random letter from the finite alphabet of the words with positive probability. The lower bound is part 1 of @thm:srcd-entropy-bound. If two words have a positive probability, part 2 gives $L_n < H(X^n) + 1$. If there is only one such word, then $L_n = 1 = H(X^n) + 1$ by part 3. Divide by $n$. By part 2 of @thm:aepr-rate-exists, $\frac1n H(X^n)$ tends to $\overline H$ and is at least $\overline H$.
:::

The words of probability 0 need no code word, since they never occur. For independent letters with one law, $\overline H = H(X_1)$ and $\frac1n L_n$ lies between $H(X_1)$ and $H(X_1) + \frac1n$.

::: example ex:srcd-blocks (A coin with the chance 0.1)
The entropy of one flip is $h(0.1) = 0.469$. A code for single flips needs one bit for each, since a code word is not empty. For pairs give 00, 01, 10, 11 the lengths 1, 2, 3, 3. The mean is $0.81 + 0.18 + 0.27 + 0.03 = 1.29$, so 0.645 for each flip. Best codes for blocks of 3, 4 and 8 flips need 0.533, 0.493 and 0.476 bits for each flip. @fig:srcd-blocks shows the first ten values. The cost does not fall at each step: 0.470 for $n = 6$ is less than 0.474 for $n = 7$.
:::

::: figure fig:srcd-blocks {fig=p5-srcd-blocks width=0.9}
The least cost for each flip, for blocks of $n$ flips of a coin with the chance 0.1. Dashed line: the entropy 0.469. Thin curve: the upper bound $0.469 + \frac1n$ of the corollary.
:::

The list of all blocks is the difficulty. For $n = 100$ there are $2^{100}$ words, and no machine can hold their code. @sec:srcd-arithmetic finds the code word of one block without the list.

## Each single text

The entropy bound is about means. Could some code be good for most texts and pay with a few long words? The next theorem says no. The number $\log(1/p(x))$ is nearly a lower bound for each single letter or text.

::: theorem thm:srcd-competitive (Lengths of single words) {lean="none: not in Mathlib"}
1. Let $X$ have the law $p$ on a finite or countable alphabet, and let $\ell_x$ be the lengths of a uniquely decodable code with two digits. For each real $c > 0$
$$ \mathbb{P}\Big( \ell_X \le \log \frac1{p(X)} - c \Big) \le 2^{-c} . $$
2. Let $X_1, X_2, \ldots$ be random letters from a finite alphabet, and for each $n$ let a uniquely decodable code for words of length $n$ give $X^n$ the length $\ell^{(n)}(X^n)$. With probability one, for all but finitely many $n$,
$$ \ell^{(n)}(X^n) > \log \frac1{p(X^n)} - 2 \log n . $$
:::

::: proof
*Part 1.* Let $A$ be the set of all $x$ with $p(x) > 0$ and $\ell_x \le \log \frac1{p(x)} - c$. For $x \in A$ we have $p(x) \le 2^{-c} \, 2^{-\ell_x}$. The letters with $p(x) = 0$ occur with probability 0. So the probability is
$$ \sum_{x \in A} p(x) \le 2^{-c} \sum_{x \in A} 2^{-\ell_x} \le 2^{-c} , $$
by @thm:srcd-mcmillan.

*Part 2.* Let $n \ge 2$, and let $B_n$ be the event that the inequality is false. Part 1 for the letter $X^n$ and $c = 2 \log n$ gives $\mathbb{P}(B_n) \le n^{-2}$. The sum of these numbers is finite. By @thm:borel-cantelli-first, with probability one only finitely many $B_n$ happen.
:::

Part 2 needs no condition on the source. For independent letters with the law $p$, $\frac1n \log \frac1{p(X^n)} \to H(p)$ with probability one (@thm:aepr-iid). So for each sequence of codes, with probability one, $\liminf_{n \to \infty} \frac1n \ell^{(n)}(X^n) \ge H(p)$. The number of bits for each letter does not fall below $H(p)$ in the limit. The Shannon code of $X^n$ reaches this value, since it is longer than $\log \frac1{p(X^n)}$ by less than one bit.

Part 1 also compares the Shannon code with any other code. Let the other code be shorter by $k$ bits or more. The Shannon code has less than $\log(1/p(x)) + 1$ bits, so this happens with a probability of at most $2^{1-k}$. A gain of 10 bits has a chance below 0.002.

::: check chk:srcd-bounds
1. A letter has the chance $2^{-0.1}$. How many bits does the Shannon code give it, and how large is its part of the loss $L - H$?
2. For which laws on four letters does the code with four words of length 2 have $L = H$?
3. A friend says that his program makes each file of 1000 bits shorter by at least one bit. What does Kraft's inequality say?
:::
