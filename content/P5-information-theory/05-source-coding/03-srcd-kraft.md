---
title: Kraft and McMillan
---

A short code word is expensive. If 0 is a code word of a prefix-free code, then no other code word starts with 0, and half of all words are lost. The picture of intervals makes this exact.

Let $u = u_1 u_2 \ldots u_l$ be a word of digits. Its number is $0.u = \sum_{i=1}^{l} u_i D^{-i}$, and its interval is
$$ J(u) = \big[ \, 0.u, \; 0.u + D^{-l} \big) . $$ {#eq:srcd-word-interval}
A number $t \in [0, 1)$ has digits $t_1, t_2, \ldots$ to the base $D$, with $t_i = \lfloor D^i t \rfloor - D \lfloor D^{i-1} t \rfloor$. Then $J(u)$ is the set of all $t \in [0, 1)$ whose digits start with $u$, because $t \in J(u)$ means $\lfloor D^l t \rfloor = D^l \cdot 0.u$.

::: lemma lem:srcd-intervals (Words and intervals) {lean="none: not in Mathlib in this form"}
If the word $u$ is a start of the word $v$, then $J(v) \subseteq J(u)$. If neither word is a start of the other, then $J(u)$ and $J(v)$ have no common point.
:::

::: proof
If the digits of $t$ start with $v$ and $u$ starts $v$, then the digits of $t$ start with $u$. If $t$ lies in both intervals, then $u$ and $v$ both start the digits of $t$, so the shorter word starts the longer one.
:::

So the code words of a prefix-free code give intervals without common points in $[0, 1)$, and a word of length $l$ takes the length $D^{-l}$.

::: theorem thm:srcd-kraft (Kraft's inequality) {lean="none: Mathlib has part 1 as InformationTheory.IsPrefixFree.tsum_one_div_card_pow_length_le_one, and part 2 was not found"}
1. For the lengths $\ell_x$ of a prefix-free code, with a finite or countable alphabet, $\sum_x D^{-\ell_x} \le 1$.
2. Let $\ell_1, \ell_2, \ldots$ be a finite or infinite list of whole numbers $\ge 1$ with $\sum_i D^{-\ell_i} \le 1$. Then there is a prefix-free code with these lengths.
:::

::: proof
*Part 1.* By @lem:srcd-intervals the intervals $J(c(x))$ have no common points, and they lie in $[0, 1)$. So finitely many of them have a total length of at most 1. The sum of nonnegative terms is the supremum of its finite sums.

*Part 2.* For each $l$, at most $D^l$ numbers of the list are equal to $l$, since each of them adds $D^{-l}$ to a sum of at most 1. So only finitely many numbers are at most $l$, also in an infinite list. We can therefore number the list in increasing order, $\ell_1 \le \ell_2 \le \cdots$. Put $s_i = \sum_{j < i} D^{-\ell_j}$. Then $s_i + D^{-\ell_i} \le 1$, so $s_i < 1$. For $j < i$ we have $\ell_j \le \ell_i$, so $s_i$ is a multiple of $D^{-\ell_i}$. Let $c_i$ be the word of the first $\ell_i$ digits of $s_i$. Then $0.c_i = s_i$ and $J(c_i) = [s_i, s_{i+1})$. These intervals have no common points. By @lem:srcd-intervals no $c_i$ is a start of another $c_j$.
:::

@fig:srcd-kraft shows the construction for two lists of lengths.

::: figure fig:srcd-kraft {fig=p5-srcd-kraft width=1.0}
Code words as intervals of the unit interval. The upper row has the lengths 1, 2, 3, 3 and two digits. The lower row has the lengths 1, 1, 2, 2, 2 and three digits. In both rows the sum of Kraft is 1, and nothing is free.
:::

::: example ex:srcd-kraft (From lengths to words)
Let $D = 2$ and take the lengths 1, 2, 3, 3. The sum is $\frac12 + \frac14 + \frac18 + \frac18 = 1$. The left ends are 0, $\frac12$, $\frac34$ and $\frac78$, and the words are 0, 10, 110, 111. Let $D = 3$ and take 1, 1, 2, 2, 2. The sum is $\frac23 + \frac39 = 1$, and the words are 0, 1, 20, 21, 22. These are the two rows of @fig:srcd-kraft.

The lengths 1, 2, 2, 3 have the sum $\frac98$ for $D = 2$. No prefix-free code with two digits has them.
:::

If the sum of a finite list is exactly 1, the intervals fill $[0, 1)$. Then each infinite list of digits starts with a code word, and no word can be added to the code. If the sum of a finite list is below 1, there is a gap, and we can add words. For an infinite code the sum 1 says less. The words 1, 01, 001, and so on have the sum $\frac12 + \frac14 + \frac18 + \cdots = 1$, but the list $000\ldots$ starts with none of them.

## All readable codes

A code such as $\{0, 01, 11\}$ is uniquely decodable but not prefix-free. Could codes of this kind have shorter words? Brockway McMillan proved that they cannot. We follow the proof that counts texts of $k$ letters.

::: theorem thm:srcd-mcmillan (McMillan) {lean="none: Mathlib has it for finite sets as InformationTheory.IsUniquelyDecodable.finsetSum_one_div_card_pow_length_le_one"}
The lengths of each uniquely decodable code, with a finite or countable alphabet, satisfy $\sum_x D^{-\ell_x} \le 1$.
:::

::: proof
First let the alphabet be finite, let $m$ be the largest length, and let $S = \sum_x D^{-\ell_x}$. For $k \ge 1$ multiply out:
$$ S^k = \sum_{x_1, \ldots, x_k} D^{-(\ell_{x_1} + \cdots + \ell_{x_k})} = \sum_{l=k}^{km} N_l D^{-l} . $$ {#eq:srcd-power}
Here $N_l$ is the number of texts of $k$ letters whose code word has the length $l$. Different texts have different code words, and there are only $D^l$ words of length $l$. So $N_l \le D^l$, each term is at most 1, and $S^k \le km$ for all $k$. If $S$ were larger than 1, then $S^k$ would grow faster than each multiple of $k$. So $S \le 1$.

If the alphabet is countable, each finite part of the code is uniquely decodable, so each finite sum is at most 1. Then the whole sum is at most 1.
:::

The proof uses unique decoding only for texts with the same number of letters. The inequality itself, for all uniquely decodable codes, is **McMillan's inequality**. Together with part 2 of @thm:srcd-kraft it says that for each uniquely decodable code there is a prefix-free code with the same lengths. If we care about lengths only, prefix-free codes are enough.

::: pitfall pit:srcd-kraft (The inequality is about lengths)
The words 0, 00, 11 have the sum $\frac12 + \frac14 + \frac14 = 1$, but 00 has two readings. The inequality never proves that a given set of words is a good code. It says that some good code has these lengths, here 0, 10, 11.
:::

::: check chk:srcd-kraft
1. A code with $D = 2$ has the lengths 2, 2, 3, 3, 3, and all other words have the length 4. How many of them are there if the sum is 1?
2. A code with $D = 3$ has five words, and the sum of Kraft is 1. Find the lengths.
3. In @eq:srcd-power, what is $N_l$ for the code $\{0, 10, 11\}$ and $k = 2$?
:::
