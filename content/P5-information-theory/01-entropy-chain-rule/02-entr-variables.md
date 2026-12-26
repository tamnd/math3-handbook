---
title: Alphabets, laws and words
---

The winner of a race is a random horse, and a horse is no number. In P1 a random variable takes real values. Information theory speaks about letters, words, colours and horses, and the entropy depends only on the chances. This section fixes the words for the whole book.

::: definition def:entr-law (Alphabet, law, support) {lean="none: Mathlib has it as PMF"}
An alphabet is a nonempty finite set $\mathcal{X}$, and its elements are its letters. A law on $\mathcal{X}$ is a function $p : \mathcal{X} \to [0, 1]$ with $\sum_{x \in \mathcal{X}} p(x) = 1$. The support of $p$ is the set of the letters $x$ with $p(x) > 0$. A random variable $X$ with values in $\mathcal{X}$ has the law $p_X(x) = \mathbb{P}(X = x)$.
:::

We write $|\mathcal{X}|$ for the number of letters. The uniform law gives each letter the chance $1/|\mathcal{X}|$. When it is clear which variable we mean, we write $p(x)$ for $p_X(x)$ and $p(y)$ for $p_Y(y)$.

This agrees with P1. Number the letters by a one-to-one map $\nu : \mathcal{X} \to \{1, \ldots, |\mathcal{X}|\}$. Then $\nu(X)$ is a discrete random variable as in @def:rv-discrete, and its mass function takes the value $p_X(x)$ at the point $\nu(x)$. The event $\{X = x\}$ is the event $\{\nu(X) = \nu(x)\}$, so nothing that we say about events depends on the numbering. In this way each fact of P1 on discrete variables holds for variables with letters as values.

Some examples need an infinite alphabet, such as the number of tosses until the first head. We say so each time: a countable alphabet is a finite or countably infinite set, and the definitions stay the same. We then use two facts all the time. A series of nonnegative terms has a sum in $[0, \infty]$ (@prop:ser-nonneg-bounded), and this sum does not depend on the order of the terms. We can also add the terms in groups, first inside each group and then over the groups. Each way gives the supremum of the same finite sums, as in @sec:exp-discrete.

## Pairs

A pair $(X, Y)$ of variables is one variable with values in the product $\mathcal{X} \times \mathcal{Y}$. Its law $p(x, y) = \mathbb{P}(X = x, Y = y)$ is the joint law. The laws of $X$ and $Y$ are its row and column sums, $p(x) = \sum_y p(x, y)$ and $p(y) = \sum_x p(x, y)$, as in @prop:jd-marginal-pmf. For each $x$ with $p(x) > 0$, the conditional law of $Y$ given $X = x$ is $p(y \mid x) = p(x, y)/p(x)$. This is a law on $\mathcal{Y}$. For $p(x) = 0$ we do not define it, and no formula of this book uses it there. The variables $X$ and $Y$ are independent exactly if $p(x, y) = p(x) p(y)$ for all $x$ and $y$. This is @def:independent-random-variables: sum the products over the letters in two given sets.

::: example ex:entr-table (The table of this chapter)
Let $X$ take the values $a$ and $b$, and $Y$ the values 1, 2 and 3, with the joint law

| | $Y = 1$ | $Y = 2$ | $Y = 3$ | $p(x)$ |
| --- | --- | --- | --- | --- |
| $X = a$ | 0.3 | 0.1 | 0.1 | 0.5 |
| $X = b$ | 0.05 | 0.25 | 0.2 | 0.5 |
| $p(y)$ | 0.35 | 0.35 | 0.3 | 1 |

Given $Y = 1$, the letter $a$ has the chance $0.3/0.35 = \frac67$. Given $Y = 2$ it has $0.1/0.35 = \frac27$, and given $Y = 3$ it has $0.1/0.3 = \frac13$. The variables are not independent: $p(a, 1) = 0.3$, but $p(a) p(1) = 0.175$.
:::

A function $f : \mathcal{X} \to \mathcal{Z}$ makes a new variable $f(X)$, with the law $p_{f(X)}(z) = \sum_{x : f(x) = z} p(x)$. For a real function $g$, the mean is $\mathbb{E}[g(X)] = \sum_x p(x) g(x)$ (@thm:lotus). If $g$ has no finite value outside the support, the sum runs over the support. The variable $X$ is in its support with probability 1, so this changes no mean.

## Words

A word of length $n$ is a list $x_1 x_2 \ldots x_n$ of letters. We write $x^n$ for it, and $x_i^j$ for the part $x_i x_{i+1} \ldots x_j$. In the same way, $X^n$ is the random word $X_1 X_2 \ldots X_n$, and it is one variable with values in the alphabet $\mathcal{X}^n$. The word $x^0$ is empty. Read $x^{i-1}$ as "the past of place $i$".

If $p(x^n) > 0$, then each part of the word has a positive chance too, and the definition of the conditional law gives, step by step,
$$ p(x^n) = p(x_1) \, p(x_2 \mid x_1) \, p(x_3 \mid x_1 x_2) \cdots p(x_n \mid x^{n-1}) = \prod_{i=1}^{n} p(x_i \mid x^{i-1}) . $$ {#eq:entr-word}
The factor for $i = 1$ is $p(x_1)$, since the empty past says nothing. If the $X_i$ are independent copies of $X$, then $p(x^n) = p(x_1) p(x_2) \cdots p(x_n)$.

::: example ex:entr-word (The chance of a word)
Let the letters be independent with $p(a) = \frac23$ and $p(b) = \frac13$. The word $aab$ has the chance $\frac23 \cdot \frac23 \cdot \frac13 = \frac4{27}$, and so do $aba$ and $baa$. Among the words of one length, the chance of a word depends only on the number of its letters $b$.
:::

::: check chk:entr-variables
1. In @ex:entr-table, compute the conditional law of $Y$ given $X = a$.
2. Let $\mathcal{X}$ have one letter. What are the laws on $\mathcal{X}$? Is such a variable independent of each other variable?
3. Why does @eq:entr-word need the condition $p(x^n) > 0$?
:::
