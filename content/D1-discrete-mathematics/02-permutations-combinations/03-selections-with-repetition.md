---
title: Selections with repetition
---

A shop sells donuts of 4 kinds, with plenty of each kind, and we buy 6 donuts. Two boxes count as the same when they hold the same number of each kind, so order does not matter, and a kind may appear more than once. This is a selection with repetition, and the count is not $\binom{4}{6} = 0$ or $4^6$.

## Multisets

::: definition def:multiset-selection (Selection with repetition)
Let $A$ be a finite set and $k \ge 0$. A $k$-**multiset** on $A$, or a selection of $k$ elements of $A$ with repetition, is a function $m \colon A \to \{0, 1, 2, \dots\}$ with $\sum_{a \in A} m(a) = k$. The number $m(a)$ is the multiplicity of $a$.
:::

::: lean def:multiset-selection
:::

A box of donuts is a 6-multiset on the set of 4 kinds: $m(a)$ is the number of donuts of kind $a$. We write a multiset with its elements in increasing order and repeated, as in $\{1, 1, 3, 4, 4, 4\}$, which means $m(1) = 2$, $m(2) = 0$, $m(3) = 1$ and $m(4) = 3$. If $A = [n]$, the $k$-multisets on $A$ are the same thing as the solutions of
$$ x_1 + x_2 + \cdots + x_n = k $$ {#eq:sel-solutions}
in integers $x_i \ge 0$, with $x_i = m(i)$. So one count answers both questions.

## Stars and bars

Draw the box $\{1, 1, 3, 4, 4, 4\}$ as a row of 6 stars, one for each donut, with 3 bars that separate the kinds:
$$ \star \star \mid \; \mid \star \mid \star \star \star $$
The stars before the first bar are of kind 1, those between the first and second bar of kind 2, and so on. Kind 2 has no donut, so two bars stand next to each other. @fig:stars-bars shows more boxes.

::: figure fig:stars-bars {fig=d1-stars-bars width=0.9}
Three boxes of 6 donuts of 4 kinds, as rows of 6 stars and 3 bars. The places of the 3 bars among the 9 places determine the box, so there are $\binom{9}{3} = 84$ boxes.
:::

::: theorem thm:stars-and-bars (Stars and bars)
Let $n \ge 1$ and $k \ge 0$. The number of $k$-multisets on a set of $n$ elements, and the number of solutions of @eq:sel-solutions in nonnegative integers, is
$$ \binom{n + k - 1}{k} = \binom{n + k - 1}{n - 1} . $$
:::

::: proof
Let $(x_1, \dots, x_n)$ be a solution of @eq:sel-solutions. Send it to the word of length $n + k - 1$ over $\{\star, \mid\}$ that has $x_1$ stars, a bar, $x_2$ stars, a bar, and so on, ending with $x_n$ stars. The word has $k$ stars and $n - 1$ bars. Conversely, each word with $k$ stars and $n - 1$ bars comes from exactly one solution. In it, $x_1$ is the number of stars before the first bar, $x_i$ the number between bar $i - 1$ and bar $i$, and $x_n$ the number after the last bar. So the map is a bijection. A word with $n - 1$ bars among $n + k - 1$ places is determined by the $(n-1)$-subset of the places that hold bars, so @thm:count-combinations gives $\binom{n + k - 1}{n - 1}$ words. The two forms of the answer are equal by the complement rule $\binom{N}{j} = \binom{N}{N - j}$ of @ex:sel-complement-subsets.
:::

::: lean thm:stars-and-bars
:::

For the donuts, $n = 4$ and $k = 6$, so there are $\binom{9}{3} = 84$ boxes. The proof is a bijective proof in the sense of Chapter 1: the hard set (boxes) and the easy set (words with 3 bars) have a bijection between them.

::: example ex:sel-dice (Three dice)
Throw three dice of the same colour and record the result as a multiset of faces, so that 1, 3, 3 and 3, 1, 3 are the same result. Then there are $\binom{6 + 3 - 1}{3} = \binom{8}{3} = 56$ results. With three dice of different colours there are $6^3 = 216$ results, since then order matters.
:::

The 216 results of the coloured dice do not split evenly over the 56 results of the plain dice. The result 1, 1, 1 comes from one coloured throw, while 1, 2, 3 comes from 6. So we cannot get 56 by dividing 216 by $3!$, and $216 / 6 = 36$ is wrong. Division works only when each class has the same size, which is the hypothesis of the division rule in Section 5.

## Positive solutions and lower bounds

::: corollary cor:sel-positive (Positive solutions)
Let $1 \le n \le k$. The number of solutions of @eq:sel-solutions in integers $x_i \ge 1$ is $\binom{k - 1}{n - 1}$.
:::

::: proof
Put $y_i = x_i - 1$. Then $x_i \ge 1$ exactly when $y_i \ge 0$, and the equation becomes $y_1 + \cdots + y_n = k - n$. The map $(x_i) \mapsto (y_i)$ is a bijection between the two sets of solutions, with the inverse $y_i \mapsto y_i + 1$. By @thm:stars-and-bars there are $\binom{n + (k - n) - 1}{n - 1} = \binom{k - 1}{n - 1}$ solutions.
:::

::: lean cor:sel-positive
:::

The same substitution handles any lower bounds. There is a second proof of the corollary: in a row of $k$ stars there are $k - 1$ gaps, and a positive solution puts $n - 1$ bars into different gaps. Upper bounds are harder. @exr:sel-nonneg-solutions removes the solutions that break an upper bound by the complement, and Chapter 5 treats many upper bounds at once.

::: example ex:sel-candy (Sharing sweets)
Share 10 identical sweets among 4 children. With no condition there are $\binom{13}{3} = 286$ ways. If each child gets at least one sweet, there are $\binom{9}{3} = 84$ ways. If each child gets at least 2, set $y_i = x_i - 2$, so $y_1 + \cdots + y_4 = 2$, which has $\binom{5}{3} = 10$ solutions.
:::

::: pitfall pit:sel-identical-or-not (Identical or different)
Before you count, decide which objects are identical and which are different. Sharing 10 identical sweets among 4 children gives 286 ways. Sharing 10 different toys among 4 children gives $4^{10} = 1\,048\,576$ ways, since each toy picks its child. The children are different in both problems. Section 6 lists all the cases.
:::

::: check chk:sel-repetition
1. In how many ways can you choose 5 coins from a large pile of 1, 2, 5 and 10 cent coins?
2. How many solutions does $x_1 + x_2 + x_3 = 7$ have in positive integers?
3. Write the box with 2 donuts of kind 2 and 4 of kind 3 (out of kinds 1 to 4) as stars and bars.
:::
