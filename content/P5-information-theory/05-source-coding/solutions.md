---
title: Solutions
---

## Check yourself

::: answer chk:srcd-opening
1. Code A gives 00 01 00 10 00 110, which is 13 bits. Code B gives 0 10 0 110 0 1110, which is 12 bits.
2. The words are 1110, 10, 0, 1111, so the text is $dbae$.
3. He uses three signs: 0, 1 and the comma. A letter needs $1.4 + 1 = 2.4$ signs in the mean. That is more than the 2.2 of codes A and B, and each sign is now one of three.
:::

::: answer chk:srcd-codes
1. A first rest $r$ is nonempty with $c \, r = c'$. Then $c$ is a start of the other code word $c'$, and this does not happen in a prefix-free code. Without first rests there are no further rests.
2. The first rest is 10, from $011 \cdot 10 = 01110$. Then $1 \cdot 0 = 10$ gives 0, and $0 \cdot 11 = 011$ gives 11. From $1 \cdot 1 = 11$ we get the rest 1, which is a code word. The text 0111011 has the readings $011 \cdot 1 \cdot 011$ and $01110 \cdot 1 \cdot 1$.
3. No. If $w$ has one digit, it is equal to one of the three words. If it is longer, its digits, read one by one, are a second reading.
:::

::: answer chk:srcd-kraft
1. The sum of the five words is $2 \cdot \frac14 + 3 \cdot \frac18 = \frac78$. The rest $\frac18$ is $2 \cdot \frac1{16}$, so there are two words of length 4.
2. The lengths are 1, 1, 2, 2, 2. Let $n_1$ words have the length 1. Three of them have the sum 1 and leave no room, so $n_1 \le 2$. The other $5 - n_1$ words give at most $\frac{5 - n_1}9$. The sum can reach 1 only for $n_1 = 2$, and then all three others have the length 2.
3. The square of $x + 2x^2$ is $x^2 + 4x^3 + 4x^4$. So $N_2 = 1$, $N_3 = 4$ and $N_4 = 4$.
:::

::: answer chk:srcd-bounds
1. It gets $\lceil 0.1 \rceil = 1$ bit. Its part of the loss is $2^{-0.1} \cdot (1 - 0.1) = 0.840$. A likely letter can cause nearly the whole loss of one bit.
2. Only for the uniform law, since equality needs $p(x) = 2^{-2}$ for each letter.
3. The $2^{1000}$ files would have different code words with at most 999 bits. If the code is uniquely decodable, its Kraft sum is at least $2^{1000} \cdot 2^{-999} = 2$, and this contradicts McMillan's inequality. Even without this condition it fails, since there are only $2^{1000} - 2$ nonempty words with at most 999 bits.
:::

::: answer chk:srcd-huffman
1. The joins give 0.3, 0.5 and 1. The lengths are 1, 2, 3, 3, so $L = 0.5 + 0.4 + 0.6 + 0.3 = 1.8$. The sum of the chances of the new letters is $0.3 + 0.5 + 1 = 1.8$ too.
2. We need $m \equiv 1$ modulo 3, and $10 \equiv 1$. So no letter is added. Each join takes away three nodes, so there are 3 joins.
3. Not with two or more letters. Each inner node has exactly two children, so no place of the tree is empty and the sum is 1. Only the code of one letter, with the word 0, has the sum $\frac12$.
:::

::: answer chk:srcd-elias
1. The middles are $\frac14$, $\frac58$ and $\frac78$, and the lengths are 2, 3, 3. The words are 01, 101 and 111. All three can lose their last digit: 0, 10, 11 is still prefix-free.
2. Cutting off digits makes a number smaller. The cut left end can lie to the left of the piece, and then the interval of the word is not inside the piece. From the middle there is a way of $\frac12 p(x)$ to both ends.
:::

::: answer chk:srcd-arithmetic
1. The letter $c$ has the piece $[0.9, 1)$, and $ca$ has $[0.9, 0.96)$. The width is 0.06 and $\log(1/0.06) = 4.06$, so $\ell = 6$. Now $64 \cdot 0.9 = 57.6$, and 58 has the bits 111010.
2. The interval of the text is empty. Its width is 0 and $\log \frac10$ is infinite. No code word belongs to it, so a model must give each possible letter a positive chance.
3. The interval of $x^n$ is $J(x^n)$, with the width $2^{-n}$. So $\ell = n + 1$, and the left end is already a multiple of $2^{-n-1}$. The code word is $x^n$ followed by 0.
:::

::: answer chk:srcd-precision
1. The width becomes 3. Three doublings give 6, 12 and 24, so $A = 24$.
2. For $c_a = 0$ we get $A_a = 0$, and the doublings never end. The condition $T \le 2^{w-2}$ gives $\frac{A c_a}T \ge 2$. So $A_a > 1$, and each letter keeps a piece.
3. The four ones at the end become 0, and the 0 before them becomes 1. The new output is 0110000.
:::

## Exercises

::: solution exr:srcd-read
Code A gives 00 110 01 111 110, so the text is $adbed$. Code B gives 0 110 1110 0 10, so the text is $acdab$. With the first bit changed we read 1110 1110 0 10, which is $ddab$. The two letters $a$ and $c$ at the front became one letter $d$, and after them the text is right again. But one letter is missing, so all later letters are at a wrong place.
:::

::: solution exr:srcd-lists
By @thm:srcd-mcmillan and @thm:srcd-kraft a list belongs to a uniquely decodable code exactly if its Kraft sum is at most 1.

1. $\frac12 + \frac48 = 1$. The words are 0, 100, 101, 110, 111.
2. $\frac34 + \frac38 = \frac98 > 1$. There is no such code.
3. $\frac12 + \frac28 + \frac4{16} = 1$. The words are 0, 100, 101, 1100, 1101, 1110, 1111.
:::

::: solution exr:srcd-horses
The four letters with $\frac1{64}$ join to two nodes with $\frac1{32}$, and these to $\frac1{16}$. Then the joins give $\frac18$, $\frac14$, $\frac12$ and 1. So the lengths are 1, 2, 3, 4, 6, 6, 6, 6. The mean is
$$ L = \tfrac12 + \tfrac24 + \tfrac38 + \tfrac4{16} + 4 \cdot \tfrac6{64} = 2 . $$
The entropy is 2 as well, since each chance is $2^{-\ell_x}$. The Shannon code has the same lengths, because no logarithm needs rounding.
:::

::: solution exr:srcd-equality
1. Take the lengths 1, 1, 2, 2, 2 and the chances $3^{-\ell_x}$, so $\frac13, \frac13, \frac19, \frac19, \frac19$. The code is 0, 1, 20, 21, 22. Then $L = \frac23 + \frac69 = \frac43 = H_3(X)$, and $H(X) = \frac43 \log 3 = 2.113$ bits.
2. Equality needs $\frac1m = 2^{-\ell_x}$, so $m$ is a power of 2, with $m \ge 2$. Then all words of length $\log m$ are such a code. For $m = 1$ we have $L \ge 1 > 0 = H(X)$.
:::

::: solution exr:srcd-uniform
1. Let $y$ be a letter of the largest length in Huffman's code, and let $z$ be its brother, also a leaf. Suppose that a letter $x$ has $\ell_x \le \ell_y - 2$. Move $x$ and $y$ below the old place of $x$, and move $z$ up to its parent. The lengths change by $+1$ for $x$, by at most $-1$ for $y$ and by $-1$ for $z$. All chances are equal, so $L$ gets smaller. But the code is a best one. So all lengths are $j$ or $j + 1$ for some $j$, and we let $j$ be the least length. Let $u \ge 1$ words have the length $j$ and $v$ words the length $j + 1$. Then $u + v = m$. Each inner node has two children, so the Kraft sum is 1 and $2u + v = 2^{j+1}$. This gives $u = 2^{j+1} - m$ and $v = 2(m - 2^j)$. From $u \ge 1$ and $v \ge 0$ we get $2^j \le m < 2^{j+1}$, so $j = k$.
2. The mean is $L = k + \frac vm = k + \frac{2m - 2^{k+1}}m = k + 2 - \frac{2^{k+1}}m$. The means are $\frac53$, $\frac{12}5$ and $\frac83$. The differences $L - \log m$ are 0.082 for $m = 3$, 0.078 for $m = 5$ and 0.082 for $m = 6$.
:::

::: solution exr:srcd-delay
1. If the text starts with 1, the first letter is $c$. If it starts with 0, count the ones that come next, up to the next 0 or to the end. Let there be $r$ of them. If $r$ is even, the first letter is $a$ and then come $\frac r2$ letters $c$. If $r$ is odd, the first letter is $b$ and then come $\frac{r-1}2$ letters $c$. Go on after them. For a given $k$ the words $01^{2k}$ and $01^{2k+1}$ agree in the first $k$ bits. They belong to $a c^k$ and to $b c^k$, with different first letters. So $k$ bits are not enough, for any $k$.
2. The first rest is 01, from $0 \cdot 01 = 001$. No code word starts with 01, and $0 \cdot 1 = 01$ gives the rest 1. From $1 \cdot 1 = 11$ we get 1 again. The rests 01 and 1 are no code words, so the code is uniquely decodable. The waiting time has no bound: $001^{2k}$ is $0 \cdot 0 \cdot 11 \cdots 11$, and $001^{2k+1}$ is $001 \cdot 11 \cdots 11$.
:::

::: solution exr:srcd-places
1. Let $x^n \ne y^n$, and let $i$ be the first place where they differ. The words for the places before $i$ are the same. At the place $i$ both use the same prefix-free code, since the past is the same. So the words of $x_i$ and $y_i$ differ at some digit that both have. Then the two long words differ there too, and neither is a start of the other.
2. A code word has at least one digit, so the mean length is at least $n$. By part 1 and @thm:srcd-entropy-bound the mean length is at least $H(X^n)$. Equality holds exactly if the word of each $x^n$ of positive chance has the length $\log(1/p(x^n))$. This is so if all chances $p(x_i \mid x^{i-1})$ are $2^{-\ell}$ with the length $\ell$ of the word of $x_i$ after this past. No other case gives equality. The entropy bound holds for each past, the chain rule makes $H(X^n)$ the sum of the means of these bounds, and one strict bound makes the sum strict.
:::

::: solution exr:srcd-near-one
1. Let two letters have the chances $1 - \delta$ and $\delta$. The best code has $L = 1$, and $H = h(\delta)$ tends to 0 for $\delta \to 0$. Choose $\delta$ with $h(\delta) < \varepsilon$.
2. From $0.9 \le L - H \le p_1 + 0.0861$ we get $p_1 \ge 0.8139$. So a large loss needs a letter that is much more likely than all others together.
:::

::: solution exr:srcd-fibonacci
1. Let a join take the nodes with the counts $u \le v$. All other nodes have counts of at least $v$, and so has the new node, since $u + v \ge v$. The next join takes two of these nodes, so its count is at least $2v \ge u + v$.
2. For $i \ge 1$ the node with the count $w_i$ came from a join of the node with $w_{i-1}$. At that time each other node had a count of at least $w_{i-1}$. Let $s$ be the count of the brother of the node with $w_i$. This brother was there at that time, or it was made later from nodes that were there. So $s \ge w_{i-1}$, and $w_{i+1} = w_i + s \ge w_i + w_{i-1}$. We have $w_0 \ge 1 = F_2$ and $w_1 \ge 2 = F_3$. By induction $w_i \ge F_{i+2}$, and $N = w_k \ge F_{k+2}$.
3. Take the counts $1, F_1, F_2, \ldots, F_k$. Their sum is $F_{k+2}$, by induction on $k$. The first join gives $1 + F_1 = F_3$. If the way at step $i$ has the count $F_{i+1}$, the least other counts are $F_i, F_{i+1}, \ldots$. So the way can join the letter with $F_i$ and gets $F_{i+2}$. After $k$ joins the way has the depth $k$. A word with more than 32 bits needs $k \ge 33$, so $N \ge F_{35}$, and this number is 9,227,465. A file with fewer letters has no such word.
:::

::: solution exr:srcd-order
Suppose $c(b)$ has one digit. If $c(b) = 0$, then $c(a)$ must come before 0 in the dictionary, but no nonempty word does. If $c(b) = 1$, then $c(c)$ comes after 1, so it starts with 1. Then $c(b)$ is a start of $c(c)$, and the code is not prefix-free. So $\ell_b \ge 2$, and
$$ L \ge 2 (1 - 2 \varepsilon) + \varepsilon + \varepsilon = 2 - 2 \varepsilon . $$
The entropy tends to 0 for $\varepsilon \to 0$. So for each $C < 2$ there is an $\varepsilon$ with $H + C < 2 - 2 \varepsilon \le L$, and $C$ is not good. By @thm:srcd-elias the constant 2 is good.
:::

::: solution exr:srcd-inner
A leaf $x$ at the depth $\ell_x$ lies below $\ell_x$ inner nodes: the nodes on the way from the root to $x$, with the root and without $x$. In the sum of the chances of all inner nodes, $p(x)$ occurs once for each of them. So the sum is $\sum_x p(x) \, \ell_x = L$.

The inner nodes of code B, from the bottom to the top, have the chances 0.2, 0.4, 0.6 and 1. The sum is 2.2.
:::

::: solution exr:srcd-markov
1. The letter $a$ has the interval $[0, 0.8)$. After $a$ the letter $b$ gets the last tenth, $[0.72, 0.8)$. After $b$ the letter $b$ gets the last 0.6 of this, $[0.752, 0.8)$. The width is $0.8 \cdot 0.1 \cdot 0.6 = 0.048$, and $\log(1/0.048) = 4.38$, so $\ell = 6$. Now $64 \cdot 0.752 = 48.1$, and 49 has the bits 110001. Its interval is $[0.7656, 0.78125)$, inside $[0.752, 0.8)$.
2. The law $(0.8, 0.2)$ is stationary, since $0.8 \cdot 0.9 + 0.2 \cdot 0.4 = 0.8$. So each step has the entropy $0.8 \, h(0.1) + 0.2 \, h(0.4) = 0.5694$. With $h(0.2) = 0.7219$ we get $H(X^{1000}) = 0.7219 + 999 \cdot 0.5694 = 569.5$. By @thm:srcd-arithmetic the mean length lies between 569.5 and 571.6 bits. A code with at least one bit for each letter needs 1000.
:::

::: solution exr:srcd-two-fifths
1. For two letters all words have the length 1, and for one letter too. Let there be at least three letters, and suppose that no letter with the chance $p_1$ has a word of length 1. Let $x$ be such a letter. The algorithm joins $x$ with a node $y$ while there are other nodes. Each of these has at least the chance $p_1 > \frac25$, since it was not chosen. Two of them and $x$ would have more than 1 together. So there is only one other node $z$, and $y$ has less than $1 - \frac45 = \frac15$. If $z$ is a leaf, its chance is $p_1$. The next join is the last one, so $z$ has a word of length 1, against our assumption. If $z$ is an inner node, it came from two nodes, and the larger one has more than $\frac15$. At the time of this join a node was present that is $y$ or a part of $y$. It has less than $\frac15$, and it was not chosen, although it is smaller than a chosen node. This is a contradiction.
2. The letters of the opening have $p_1 = \frac25$. Code A comes from Huffman's algorithm, and all its words have at least two digits. So for each number $c < \frac25$ the condition $p_1 > c$ is not enough.
3. Suppose that $x$ has a word of length 1. Then the last join takes $x$ and a node $z$ with more than $\frac23$. Since $p_1 < \frac13$, this $z$ is not a leaf. It came from two nodes $u$ and $v$, and the larger one has more than $\frac13$. At that time $x$ was present with less than $\frac13$. So the two least nodes were not $u$ and $v$, a contradiction.
:::

::: solution exr:srcd-rare
Put $H_n = n h(p)$, the entropy of the block. For $0 < p < 1$ the bounds are $\max(1, H_n) \le L_n(p) < H_n + 1$.

1. For fixed $n$ we have $H_n \to 0$, so $L_n(p) \to 1$. The quotient is at least $\frac1{H_n}$, and this tends to infinity.
2. If $H_n \to \infty$, then $1 \le \frac{L_n}{H_n} < 1 + \frac1{H_n} \to 1$. Now suppose that $H_n$ does not tend to infinity. Then there is a sequence $p \to 0$ with $H_n \le C$ for some number $C$. From $n p \log \frac1p \le H_n \le C$ we get $np \to 0$. So the block of $n$ zeros has a chance $q \ge 1 - np$ that tends to 1. Let its word have the length $\ell \ge 1$. The other words have a Kraft sum of at most 1. We sum over the other words with @lem:mutu-log-sum:
$$ L_n - H_n = \sum_x p(x) \log \frac{p(x)}{2^{-\ell_x}} \ge q \log \frac q{2^{-\ell}} + (1 - q) \log (1 - q) \ge q - h(q) . $$
The right side tends to 1. So $\frac{L_n}{H_n} \ge 1 + \frac{q - h(q)}C$ does not tend to 1 along this sequence.
3. The extra cost is at most $\frac1{H_n}$, so $H_n \ge 100$ is enough. With $h(0.001) = 0.011408$ this means $n \ge 8766$. A list of $2^{8766}$ blocks is out of reach, but an arithmetic coder has no trouble with such blocks.
:::

::: solution exr:srcd-carry
1. Write $S = (m + U) 2^{-s}$ with a whole number $m$ and $0 \le U < 1$. The digits of $m$ and the number $U$ are independent, the digits are fair bits, and $U$ is uniform. A carry goes to the place $s$ exactly if $U + \theta \ge 1$, and this has the probability $\theta$. The last $k$ digits of $m$ are all 1 with the probability $2^{-k}$. The product is $\theta \, 2^{-k}$.
2. Given a carry, let $K$ be the number of ones that it finds. The carry changes these $K$ digits and the 0 before them. By part 1 the probability of $K \ge k$ is $2^{-k}$, so for large $s$ the mean of $K$ is about $\sum_{k \ge 1} 2^{-k} = 1$. In the mean the carry changes two digits.
3. The letter $b$ has the piece $[\frac13, \frac23)$ in the middle. So the interval of $b^k$ has the width $3^{-k}$ and the middle $\frac12$. Its left end is $\frac12 - \frac12 3^{-k}$. The letter $c$ adds $\frac23 \cdot 3^{-k}$, and the new left end is $\frac12 + \frac16 3^{-k}$. The old number starts with $0.011 \ldots 1$, where the ones go up to the last place $j$ with $2^{-j} \ge \frac12 3^{-k}$. So $j = 1 + \lfloor k \log 3 \rfloor$, and there are $\lfloor k \log 3 \rfloor$ ones. The new number starts with $0.10$. The carry has changed all these ones to 0.
:::

::: solution exr:srcd-morse
1. Give the empty word the interval $[0, 1)$. If $u$ has the interval $[z, z + \delta)$, give $u$ with a dot the interval $[z, z + r \delta)$ and $u$ with a dash the interval $[z + r \delta, z + \delta)$. The second one has the length $(1 - r) \delta = r^2 \delta$. So the interval of $u$ has the length $r^{t(u)}$. As in @lem:srcd-intervals, two intervals have a common point only if one word is a start of the other. The intervals of a prefix-free code lie side by side in $[0, 1)$, and the sum of their lengths is at most 1.
2. Put $q(x) = r^{t(c(x))}$. The sum of these numbers is at most 1, so Gibbs' inequality gives
$$ H(X) \le \sum_x p(x) \log \frac1{q(x)} = \mathbb{E}[t(c(X))] \, \log \frac1r . $$
Here $\log \frac1r = 0.6942$ and $1/0.6942 = 1.440$.
3. Take the pieces $I(x)$ of the unit interval as in @sec:srcd-elias, and let $m_x$ be the middle of $I(x)$. Start with the empty word. Add a dot or a dash, such that $m_x$ stays in the interval, until the length of the interval is at most $\frac12 p(x)$. This interval contains $m_x$, so it lies in $I(x)$. The pieces have no common points, so the code is prefix-free. Before the last sign the length was more than $\frac12 p(x)$, and the last sign multiplies it by $r$ or $r^2$. So $r^{t(c(x))} > \frac12 r^2 p(x)$. Take logarithms and divide by $\log \frac1r$:
$$ t(c(x)) < 2 + \frac{\log \frac1{p(x)} + 1}{\log \frac1r} . $$
The mean over $p$ is the claim. Shannon studied such signs with different times in the first part of his paper. The number $\log \frac1r$ is the largest number of bits that dots and dashes can carry in one second.
:::

::: solution exr:srcd-file
We take "Alice's Adventures in Wonderland" by Lewis Carroll, file 11 of Project Gutenberg, without the lines of the publisher. It has 154,483 bytes. The function `ContextEntropy` in `examples/P5/coding/` computes the entropies, and `Compress` is the coder. After each letter it raises the count of this letter by a fixed step. If the sum of the counts of the block is then larger than $2^{16}$, it halves each of them and rounds up. So before each letter each count is at least 1 and the sum is at most $2^{16}$, far below the limit $2^{30}$ of @thm:srcd-finite-precision for $w = 32$. The table gives bits for each byte.

| $k$ | Blocks that occur | Entropy | Coder, step 1 | Coder, step 32 |
| --- | --- | --- | --- | --- |
| 0 | 1 | 4.717 | 4.731 | 4.719 |
| 1 | 79 | 3.288 | 3.624 | 3.350 |
| 2 | 1197 | 2.471 | 3.875 | 2.853 |
| 3 | 6249 | 1.772 | 4.691 | 2.911 |

1. The entropies fall with $k$, since a longer past makes the next letter less uncertain.
2. The entropy counts only the cost with the final frequencies, but the reader does not know them. The coder pays for learning them. Each block of $k$ bytes has its own 256 counts, and at the start they are far from the truth. For $k = 0$ the cost is small, 0.014 bits for each byte. For $k = 2$ there are 1197 lists of counts, and with the step 1 the start values of 1 weigh too much. A step of 32 makes the start values less important. The best result is 55,098 bytes, for $k = 2$.
3. For $k = 3$ the entropy falls again, but the coder gets worse. Many blocks occur a few times only, so their counts never become good. For a long enough $k$ each block occurs once and the entropy is 0, although the text still carries information. Chapter 6 measures this cost of learning.
:::

::: solution exr:srcd-lean-kraft
The theorem in Mathlib is `InformationTheory.IsPrefixFree.finsetSum_one_div_card_pow_length_le_one`. It speaks about a finite set of words. The condition `hc` says that no word is a start of a word of another letter. So the map $c$ is injective, and the sum over the letters is the sum over the set of the words.

```lean
import Mathlib.InformationTheory.Coding.Kraft
import Mathlib.Tactic

theorem kraft_lengths {ι : Type*} [Fintype ι] {D : ℕ} (hD : 0 < D)
    (c : ι → List (Fin D)) (hc : ∀ i j, c i <+: c j → i = j) :
    ∑ i, (1 / (D : ℝ)) ^ (c i).length ≤ 1 := by
  classical
  have : Nonempty (Fin D) := ⟨⟨0, hD⟩⟩
  have hinj : Function.Injective c := fun i j h => hc i j (h ▸ List.prefix_rfl)
  let S : Finset (List (Fin D)) := Finset.univ.image c
  have hS : InformationTheory.IsPrefixFree (S : Set (List (Fin D))) := by
    intro x hx y hy hxy
    obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hx)
    obtain ⟨j, -, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hy)
    rw [hc i j hxy]
  have h := hS.finsetSum_one_div_card_pow_length_le_one
  rw [Fintype.card_fin] at h
  calc ∑ i, (1 / (D : ℝ)) ^ (c i).length
      = ∑ w ∈ S, (1 / (D : ℝ)) ^ w.length :=
        (Finset.sum_image (f := fun w : List (Fin D) => (1 / (D : ℝ)) ^ w.length)
          fun _ _ _ _ hij => hinj hij).symm
    _ ≤ 1 := h
```
:::
