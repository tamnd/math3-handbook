---
title: Solutions
---

## Check yourself

::: answer chk:hgol-opening
1. Length 6 is not possible, since $1 + 6 = 7$ does not divide $2^6$. For length 31 the balls have 32 words, and $\operatorname{Ham}(5, 2)$ of the next section is such a code. It has $2^{31}/2^5 = 2^{26}$ words.
2. $2 V_2(9, t) = 2^9$ gives $V_2(9, t) = 256$, which is half of the space, so $t = 4$ and $d = 9$. The code is equivalent to the repetition code.
3. Take $t$ letters 0, $t$ letters 1 and one letter 2. No letter occurs more than $t$ times, since $t \ge 1$. So the word differs from each $aa \dots a$ in at least $t + 1$ places.
:::

::: answer chk:hgol-hamming
1. $\operatorname{Ham}(2, 7)$ is an $[8, 6, 3]_7$ code, and a ball has $1 + 8 \cdot 6 = 49$ words. $\operatorname{Ham}(5, 2)$ is a $[31, 26, 3]$ code, and a ball has 32 words.
2. $15 \cdot 14/6 = 35$.
3. The syndrome is $(2 + 0 + 1 + 0, \ 0 + 0 + 1 + 0) = (0, 1)$. This is the second column with $a = 1$, so 1 is subtracted from the letter 0 at position 2. The result is $2210$. Its syndrome is $(2 + 0 + 1, \ 2 + 1) = (0, 0)$.
:::

::: answer chk:hgol-modify
1. $[6, 1, 6]$ and $[4, 1, 4]$. The shortened code is $\{0000\}$, with no minimum distance, because $k = 1$.
2. A $[16, 7, 6]$ code.
3. At position 3 the words become $00$ and $11$, so the dimension drops to 1, because $001$ is a codeword of weight 1. At position 1 they become $00$, $01$, $10$, $11$, and the dimension stays 2.
:::

::: answer chk:hgol-simplex
1. $[13, 3, 9]_3$. It corrects $4$ errors.
2. $aH = (1, 1, 2, 0)$, of weight $3 = q^{r-1}$.
3. A $[6, 3, 3]$ code. The four words with a 1 at the position get weight 3, and the other three keep weight 4, so it is not equidistant.
:::

::: answer chk:hgol-golay
1. The residues $j - 2$ must lie in $D$. So $j = 2, 3, 5, 6, 7$ and $j \equiv 11$, that is, $j = 2, 3, 5, 6, 7, 11$.
2. $2^{12} = 4096$, the number of codewords.
3. For $\operatorname{wt}(u) = 3$ and $\operatorname{wt}(v) = 1$ the first matrix would need the sums of all sets of three rows of $B$. The second matrix has $c$ as one row.
:::

::: answer chk:hgol-ternary
1. $1 \cdot 1 + 0 \cdot 1 + 1 \cdot 0 + 2 \cdot 1 + 2 \cdot 2 + 1 \cdot 2 = 9 = 0$.
2. The sum is $(1, 1, 0, 0, 0, 0 \mid 1, 1, 2, 0, 0, 2)$, of weight 6.
3. $3^5 = 243$. The zero syndrome names no error, 22 name an error of weight 1, and 220 name an error of weight 2.
:::

::: answer chk:hgol-perfect
1. The first is that of $\operatorname{Ham}(3, 3)$, and the third is that of the repetition code. The second and the fourth have even $d$, so they are not perfect.
2. Only for $r = 2$, where it is the repetition code of length 3.
3. The 759 words have $759 \cdot 8 = 6072$ ones, and $6072/24 = 253$.
:::

## Exercises

::: solution exr:hgol-decode-seven
Add the numbers of the positions of the 1s in base two without carries. For $1011001$ the positions $1, 3, 4, 7$ give the syndrome 1, so the error is at position 1, and the result is $0011001$. For $0101010$ the positions $2, 4, 6$ give 0, so it is a codeword. For $1111110$ the positions 1 to 6 give 7, so the result is $1111111$.
:::

::: solution exr:hgol-ham-three-three
The columns are $100$; $010$, $110$, $210$; $001$, $101$, $201$, $011$, $111$, $211$, $021$, $121$, $221$. The code has $3^{10}$ words and a ball has $1 + 13 \cdot 2 = 27 = 3^3$ words, and $3^{10} \cdot 3^3 = 3^{13}$. The syndrome of the word is $2 \cdot (1, 0, 0) + (2, 2, 1) = (1, 2, 1)$, which is column 12 with $a = 1$. So 1 is subtracted from the letter 0 at position 12, which becomes 2.
:::

::: solution exr:hgol-simplex-distribution
All 7 nonzero words have weight 4. The weights are even, so the extended code adds a 0 to each word and has the same weights. At position 1 four words have a 1. So the punctured code has one word of weight 0, four of weight 3 and three of weight 4. The shortened code has one word of weight 0 and three of weight 4.
:::

::: solution exr:hgol-football
The tetracode $\operatorname{Ham}(2, 3)$ has 9 words, and its balls of radius 1 fill $\mathbb{F}_3^4$. So the true result differs from some bet in at most one match. $\operatorname{Ham}(3, 3)$ gives $3^{10} = 59049$ bets for 13 matches. $\mathcal{G}_{11}$ gives $3^6 = 729$ bets for 11 matches with at most 2 wrong.
:::

::: solution exr:hgol-hamming-order
Let $y$ have the syndrome $s$. The words at distance at most 1 from $y$ are $y$ and $y - a e_j$ with $a \ne 0$, with the syndromes $s$ and $s - a h_j$. If $s = 0$, then only $y$ is a codeword, since $a h_j \ne 0$. If $s \ne 0$, then $s = a h_j$ for exactly one pair $(j, a)$, by the choice of the columns. So each word lies in exactly one ball, and the code is perfect with radius 1. A ball has $1 + n(q - 1) = q^r$ words, so there are $q^{n-r}$ codewords. There are at least two, since $n > r$, so $d = 2 \cdot 1 + 1 = 3$ by @sec:hgol-opening.
:::

::: solution exr:hgol-modify-many
A codeword that is zero outside the $s$ deleted positions has weight at most $s < d$, so it is 0. So the deletion is one to one on $C$, and the dimension stays $k$. The weight of a nonzero word drops by at most $s$.

The codewords that are zero at $s$ given positions are the solutions in $C$ of $s$ linear equations, so their dimension is at least $k - s \ge 1$. The deleted letters are 0, so the map is one to one and keeps each weight. The words are codewords of $C$, so their nonzero weights are at least $d$. For $s = 1$ these are the main parts of @prop:hgol-modify. Part 1 and the cases of equality follow as in the text.
:::

::: solution exr:hgol-simplex-induction
Start at $r = 1$ with the matrix $[\, 1 \,]$, where each nonzero word has weight $1 = q^0$. The matrix with $r + 1$ rows has one column from each class: a class with last entry 0 comes from the first kind, and any other class has one vector with last entry 1. Let $(a, b) \ne 0$ with $a \in \mathbb{F}_q^r$. If $a \ne 0$, the first kind gives the weight $q^{r-1}$ by induction. In the second kind, $a \cdot v + b = 0$ has $q^{r-1}$ solutions $v$, so it gives the weight $q^r - q^{r-1}$. The sum is $q^r$. If $a = 0$, then $b \ne 0$, the first kind gives 0, and the second kind gives $q^r$. So all nonzero weights are $q^r$. In particular the rows are independent, and the dimension is $r + 1$.
:::

::: solution exr:hgol-extend-converse
The parity bit makes each weight even and adds at most 1. So a word of odd weight $d$ gets weight $d + 1$, and every other nonzero word has weight at least $d$ and even, so at least $d + 1$. If $d$ is even, a word of weight $d$ keeps its weight. This proves the proposition, and one direction of the claim. For the other direction, take an $[n + 1, k, d + 1]$ code and a codeword of weight $d + 1$. Puncture at a position where it has a 1. By @prop:hgol-modify the result is an $[n, k, d]$ code, since $d + 1 \ge 2$.
:::

::: solution exr:hgol-shorten-dual
Let $x$ have length $n - 1$, and let $x^0$ be $x$ with a letter 0 put in at position $i$. Then $x$ is orthogonal to all words of the punctured code exactly when $x^0 \cdot c = 0$ for all $c \in C$, that is, when $x^0 \in C^{\perp}$. This says that $x$ is in the shortened code of $C^{\perp}$. Use this for $C^{\perp}$ in place of $C$, and take duals on both sides. This gives the second claim. The shortened $[7, 3, 4]$ code has the three nonzero words of weight 4, so it is a $[6, 2, 4]$ code. The punctured $[7, 4]$ code is a $[6, 4, 2]$ code, and $2 + 4 = 6$.
:::

::: solution exr:hgol-hats
Number the players by the positions of $\operatorname{Ham}(r, 2)$. The hats form a word $y$. If one of the two values of the own hat would make $y$ a codeword, the player says the other value. Otherwise the player passes. If $y$ is not a codeword, exactly one codeword is at distance 1, so exactly one player speaks, and is right. If $y$ is a codeword, all are wrong. The group loses with probability $2^{n-r}/2^n = 1/(n + 1)$.

For any strategy, pair the words that differ only in the hat of one player who speaks. The player says the same thing for both and is right for one of them. So over all words there are as many right as wrong answers. Let $W$ words win. They have at least $W$ right answers, and the other words have at most $n(2^n - W)$ wrong ones. So $W \le n (2^n - W)$, and $W/2^n \le n/(n + 1)$.
:::

::: solution exr:hgol-golay-from-eight
*Dimension.* If the word is 0, then $x = a \in A \cap A'$ and $x = b$, so $a + b = 0$ and $x = a + b + x = 0$. So $a = b = x = 0$, the map is one to one, and the dimension is $4 + 4 + 4 = 12$.

*Weights.* The words $(a, 0, a)$, $(0, b, b)$ and $(x, x, x)$ generate the code. Their weights are $2 \operatorname{wt}(a)$, $2 \operatorname{wt}(b)$ and $3 \operatorname{wt}(x)$, all divisible by 4. The products of two generators are sums of products in $A$ or in $A'$, or are $a \cdot x$ taken twice. So all are 0. The code is self-dual, and by @prop:lcod-even-weights all weights are divisible by 4.

*No weight 4.* The three parts have even weights, so in a word of weight 4 one part is 0. If $a + x = 0$, $b + x = 0$ or $a + b + x = 0$, then $x \in A$, so $x$ is 0 or $11 \dots 1$. Then all three parts lie in $A$ and have weights 0, 4 or 8. So two parts are 0 and one has weight 4. But the sum of the three parts is $x$, of weight 0 or 8. This is a contradiction. The word $(a, 0, a)$ with $\operatorname{wt}(a) = 4$ has weight 8, so $d = 8$.
:::

::: solution exr:hgol-golay-cover
Let $y \in \mathbb{F}_2^{24}$. Without its last letter it is within distance 3 of a word of $\mathcal{G}_{23}$, so $y$ is within distance 4 of a word of $\mathcal{G}_{24}$. All codewords have even weight, so the distances from $y$ have the parity of $\operatorname{wt}(y)$. For odd weight the distance is at most 3, and only one codeword is so near, since $d = 8$.

Let the weight be even. If a codeword is at distance at most 2, it is the only one, and all others are at distance at least 6. Otherwise some codewords $c$ are at distance 4. The words $y - c$ have weight 4 and pairwise distance at least 8, so their 1s are at disjoint positions. So there are at most $24/4 = 6$ of them. There are $2^{23} - 2^{12}(1 + 276) = 7254016$ such words $y$, and $2^{12} \binom{24}{4} = 43524096 = 6 \cdot 7254016$ pairs $(y, c)$ at distance 4. So the mean number is 6, and each $y$ has exactly 6.
:::

::: solution exr:hgol-golay-size
The number of words is $2^{23}/V_2(23, 3) = 2^{23}/2^{11} = 2^{12}$. Let $0 \in C$. We have $d = 7$, so all other words have weight at least 7. A word $z$ of weight 4 is not in the ball of 0, so it is within distance 3 of exactly one codeword $c \ne 0$. Then $\operatorname{wt}(c) \le 7$, so $\operatorname{wt}(c) = 7$, and all 1s of $z$ are at 1s of $c$. Conversely, a codeword of weight 7 is at distance 3 from the $\binom{7}{4} = 35$ words of weight 4 below it. So there are $\binom{23}{4}/35 = 8855/35 = 253$ codewords of weight 7.
:::

::: hint exr:hgol-golay-note
1. The search finds only $n = 90$ for $t = 2$ and $n = 23$ for $t = 3$.
2. The check matrix has 12 rows and independent rows, so half of the $2^{12}$ syndromes have odd weight. The code would be perfect, so each syndrome belongs to one error of weight at most 2. The sum of two columns has odd weight when exactly one of them has. So $\rho + \rho(90 - \rho) = 2^{11}$, that is, $\rho(91 - \rho) = 2^{11}$. One of the two factors is odd, so it is 1, and the product is 90. This is a contradiction.
3. For length 23 the equation is $\rho + \rho(23 - \rho) + \binom{\rho}{3} + \rho \binom{23 - \rho}{2} = 2^{10}$. It has the solutions 8, 12 and 16.
:::

::: solution exr:hgol-golay-words
`BinaryWeights(Golay24(), 24)` and `BinaryWeights(Golay23(), 23)` in `examples/D5/golay` print the numbers of the table in @sec:hgol-golay. For the last part, go through the 56 sets of five positions of each of the 759 words of weight 8 and count each set in a map. The map has 42504 keys, and every count is 1.
:::

::: solution exr:hgol-lean-ball
```lean
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Nat.Choose.Basic

/-- The ball of radius 3 in the binary words of length 23, by evaluation. -/
example : ∑ i ∈ Finset.range 4, Nat.choose 23 i = 2 ^ 11 := by decide

/-- The same sum, term by term: 1 + 23 + 253 + 1771 = 2048. -/
example : ∑ i ∈ Finset.range 4, Nat.choose 23 i = 2 ^ 11 := by
  rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ,
    Finset.sum_range_one]
  rfl
```
:::
