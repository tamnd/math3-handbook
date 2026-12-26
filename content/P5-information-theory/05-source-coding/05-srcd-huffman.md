---
title: Huffman's code
---

The Shannon code rounds each length up and wastes a part of Kraft's sum. We now construct a code with the least possible mean length. Shannon's idea begins with the likely letters. David Huffman began at the other end, with the least likely ones.

The rule for two digits is short. Join the two least likely letters into one new letter, whose chance is the sum of the two. Repeat this until one letter is left. The joins form a tree, and its edges carry the digits. D12 names the algorithm and proves that it is best for two digits and positive weights (@alg:grd-huffman, @thm:grd-huffman). It also finds the time: with a heap, $O(m \log m)$ operations for $m$ letters. Here we need chances 0 and more than two digits.

::: example ex:srcd-huffman (The five letters)
The chances are 0.4, 0.2, 0.2, 0.1, 0.1. First join $d$ and $e$ into $de$, with the chance 0.2. Now there are three letters with the chance 0.2, namely $b$, $c$ and $de$, and any two of them can be joined.

- Join $b$ and $c$ into $bc$ with 0.4. Then 0.4, 0.4 and 0.2 are left. Join $a$ and $de$, and then the last two. This gives code A, with the lengths 2, 2, 2, 3, 3.
- Join $c$ and $de$ into $cde$ with 0.4. Then join $b$ and $cde$, and at the end $a$. This gives code B, with the lengths 1, 2, 3, 4, 4.

@fig:srcd-huffman shows both ways. The sums of the chances of the new letters are $0.2 + 0.4 + 0.6 + 1 = 2.2$ in both cases, and this is the mean length. The lengths of code A differ less from each other, which helps if a code word must fit into a small register.
:::

::: figure fig:srcd-huffman {fig=p5-srcd-huffman panels=2 width=1.0}
The joins for the five letters. Each column shows the chances after one more join, and the two lines at a new letter show which letters it joins. Left: code A. Right: code B. The new letters have the chances 0.2, 0.4, 0.6 and 1 in both panels.
:::

## More than two digits

With $D$ digits we join the $D$ least likely letters. Each join lowers the number of letters by $D - 1$. For the last join to have exactly $D$ letters, the number $m$ of letters must satisfy $m \equiv 1 \pmod{D - 1}$. If it does not, we first fill the alphabet with letters of the chance 0. At most $D - 2$ of them are needed. For $D = 2$ none is needed.

Why at the start and not at the end? A join with fewer than $D$ letters leaves places of the tree empty. An empty place near the root is a short word that no letter uses, while other letters have long words. The filled letters have the least chance, so we can take them all into the first join. There the empty places lie at the largest depth and do no harm.

::: example ex:srcd-ternary (Six letters and three digits)
The chances are 0.25, 0.25, 0.2, 0.15, 0.1, 0.05. Since 6 is even and $D - 1 = 2$, we add one letter with the chance 0. The first join takes 0, 0.05 and 0.1 and gives 0.15. The second takes 0.15, 0.15 and 0.2 and gives 0.5. The third takes 0.25, 0.25 and 0.5. The lengths are 1, 1, 2, 2, 3, 3, and $L = 0.15 + 0.5 + 1 = 1.65$. The entropy to the base 3 is $H_3 = 1.529$.

Without the filled letter the joins would be $0.05 + 0.1 + 0.15 = 0.3$, then $0.2 + 0.25 + 0.25 = 0.7$, and then only two letters for the root. This code has $L = 0.3 + 0.7 + 1 = 2$, and one word of length 1 is not used.
:::

## The proof

A code is best for $p$ if no uniquely decodable code for $\mathcal{X}$ has a smaller mean length. By @thm:srcd-mcmillan and @thm:srcd-kraft we may compare prefix-free codes only. A best code exists. Only the lengths of the letters with $p(x) > 0$ matter, and they satisfy $\ell_x \le L/p(x)$, so finitely many choices of these lengths compete with a given code.

We draw a prefix-free code as a tree in which the code words are the leaves. An inner node is a proper start of a code word. It has $D$ places below it, and a place is empty if it holds neither a leaf nor an inner node.

::: lemma lem:srcd-brothers (The least likely letters are brothers) {lean="none: not in Mathlib"}
Let $m \ge D$ letters have the law $p$, where chances 0 are allowed, and let $m \equiv 1 \pmod{D-1}$. Choose $D$ letters such that no other letter is less likely than a chosen one. Then some best prefix-free code gives the chosen letters words that differ only in the last digit.
:::

::: proof
Among the best codes take one with the least sum $\sum_x \ell_x$ over all letters. Let $l$ be the largest length. *We show that its tree has no empty place.*

An empty place of a depth less than $l$ could take a leaf from the depth $l$. This does not raise $L$ and lowers the sum of the lengths, which is impossible. So all empty places have the depth $l$, and they lie below inner nodes of the depth $l - 1$. All children of these nodes are leaves. If such a node had only one child, we could move this leaf up to the node, which again lowers the sum. (The node is not the root, because there are at least two letters.) So each of these nodes has at least two children.

Let there be $i$ inner nodes and $M$ empty places. Then there are $iD$ places, and they hold $m$ leaves, $i - 1$ inner nodes and $M$ gaps. So
$$ m = 1 + i(D - 1) - M . $$ {#eq:srcd-places}
Hence $M$ is a multiple of $D - 1$. Suppose that $M \ge D - 1$. Let a node $v$ of the depth $l - 1$ have $e \ge 1$ empty places. It has $D - e \ge 2$ children, and the other nodes have at least $D - 1 - e$ empty places, all of the depth $l$. Move $D - 1 - e$ of the children of $v$ there, without a change of a length. Then $v$ has one child, and we move it up to $v$. The sum of the lengths falls, which is impossible. So $M = 0$.

Now take a leaf of the largest depth. The node above it has $D$ children, and all are leaves of the depth $l$. Let $Z$ be the set of their letters and $Y$ the set of the chosen letters. Pair the letters of $Y$ that are not in $Z$ with those of $Z$ that are not in $Y$, one to one, and exchange the code words in each pair. If $y$ and $z$ are such a pair, then $p(y) \le p(z)$ and $\ell_y \le \ell_z = l$. The exchange changes $L$ by
$$ p(y) \ell_z + p(z) \ell_y - p(y) \ell_y - p(z) \ell_z = -\big(p(z) - p(y)\big)(\ell_z - \ell_y) \le 0 . $$
So the new code is best too, and the chosen letters have the words of one node.
:::

::: theorem thm:srcd-huffman (Huffman's code is best) {lean="none: not in Mathlib"}
Let $p$ be a law on a finite alphabet with $m \ge 2$ letters. Fill the alphabet with letters of the chance 0 until the number of letters is $\equiv 1 \pmod{D-1}$. Join $D$ least likely letters, again and again, until one letter is left. The tree of the joins gives a prefix-free code with the least $L$ among all uniquely decodable codes. For $m = 1$ a word of one digit is best.
:::

::: proof
*No filling is needed.* Let $m \equiv 1 \pmod{D-1}$, and use induction on the number of joins. For one join, $m = D$, all words have one digit, and $L = 1$ is the least possible. Now let there be more joins, so $m > D$. Let $Y$ be the set of the letters of the first join. Let $p'$ be the law in which one new letter $y'$ with $p'(y') = \sum_{y \in Y} p(y)$ replaces them.

Take a prefix-free code for $p'$ with the mean $L'$. Put each of the $D$ digits after the word of $y'$, and give the new words to the letters in $Y$. This is a prefix-free code for $p$, and it has the mean
$$ L = L' + p'(y') . $$ {#eq:srcd-join}
Conversely, take the best code for $p$ from @lem:srcd-brothers with $Y$ as the chosen letters. Let their words be $w0, w1, \ldots$ with the same $w$. This $w$ is not empty, because there are other letters. Give $w$ to $y'$. The $D$ words use all digits after $w$, so no other word starts with $w$. No other word is a start of $w$, since it would be a start of $w0$ too. So the result is a prefix-free code for $p'$, and again @eq:srcd-join holds. So the least mean for $p$ is the least mean for $p'$ plus $p'(y')$. By induction the later joins give a best code for $p'$. So all joins together give a best code for $p$.

*With filling.* Let $f \ge 1$ letters of the chance 0 be added. A code for the larger alphabet gives a code for $\mathcal{X}$ with the same mean. So the best mean $L_0$ for $\mathcal{X}$ is at most the best mean for the larger alphabet. We must show that it is not smaller. Take a best prefix-free code for $\mathcal{X}$ with the largest length $l$. If its sum of Kraft were 1, then $\sum_x D^{l - \ell_x} = D^l$. All powers of $D$ are $\equiv 1 \pmod{D - 1}$, so $m \equiv 1$, and no letter would be added. So the sum is less than 1, and then at most $1 - D^{-l}$. Give each added letter the length $l + f$. This adds $f D^{-l-f} \le D^{-l}$, because $f \le D^f$. By @thm:srcd-kraft there is a prefix-free code with all these lengths, and it has the mean $L_0$.
:::

If we add @eq:srcd-join over all joins, we find that $L$ is the sum of the chances of all new letters. With @thm:srcd-entropy-bound, the best mean satisfies $H_D(X) \le L < H_D(X) + 1$ if there are at least two letters and all chances are positive.

## How large is the loss?

The bound $L - H < 1$ is far too careful for most laws. If the largest chance is small, the loss is small. Robert Gallager proved for two digits that
$$ L - H \le p_1 + \log \frac{2 \log e}{e} , \qquad \log \frac{2 \log e}{e} = 0.0861 , $$ {#eq:srcd-gallager}
where $p_1$ is the chance of the most likely letter [@gallager1978]. We do not prove this here. For the ten letters of @ex:srcd-ten the bound is 0.326, and the true loss is $3.05 - 3.015 = 0.035$.

The bound shows where Huffman's code is weak: when one letter has a chance near 1. A picture with white and black points or a file with long runs is of this kind. Then the code spends a whole bit on a letter that carries nearly no information. Blocks help, as in @ex:srcd-blocks, but the alphabet of the blocks grows fast. Another weak point is a change of the law. If the chances depend on the letters before, we need a new tree for each past. Arithmetic codes have neither problem.

::: check chk:srcd-huffman
1. Find Huffman's code for the chances 0.5, 0.2, 0.2, 0.1, and compute $L$ in two ways.
2. How many letters of the chance 0 must be added for $m = 10$ and $D = 4$? How many joins are there?
3. Can a code from Huffman's algorithm with $D = 2$ have a Kraft sum below 1?
:::
