---
title: Solutions
---

## Check yourself

::: answer chk:pst-statistics
1. There are 9 derangements of $[4]$, and 8 permutations with one fixed point: 4 choices of the point times 2 derangements of the other 3. There are 6 with two fixed points, none with three, and the identity. So the polynomial is $q^4 + 6q^2 + 8q + 9$.
2. The derivative of $q(q + 1)(q + 2)(q + 3)$ divided by the polynomial is $1/q + 1/(q + 1) + 1/(q + 2) + 1/(q + 3)$. At $q = 1$ this gives the average $1 + 1/2 + 1/3 + 1/4 = 25/12$.
:::

::: answer chk:pst-inversions
1. $c_1 = 1$ (the 1 after the 2), $c_2 = 2$ (the 1 and the 3 after the 4), $c_3 = c_4 = 0$. So $L(2413) = (1, 2, 0, 0)$, and the inversions $(1, 3)$, $(2, 3)$, $(2, 4)$ are $3 = 1 + 2$.
2. Take the 5th, 1st, 3rd, 1st and 1st smallest of the unused values in turn: $w = 51423$, with $4 + 0 + 2 = 6$ inversions.
3. $2413$ is the one cycle $(1 \; 2 \; 4 \; 3)$, so $(-1)^{4 - 1} = -1$, and $(-1)^{\operatorname{inv}(w)} = (-1)^3 = -1$.
:::

::: answer chk:pst-major-index
1. $\operatorname{Des}(41532) = \{1, 3, 4\}$, so $\operatorname{des} = 3$ and $\operatorname{maj} = 8$. The inversions are the 3 pairs from the 4, the 2 from the 5 and the one $(3, 2)$, so $\operatorname{inv} = 6$.
2. Start with $u = 2$. For $x = 4$, the block is $2$ and $u = 24$. For $x = 3$, the last letter 4 is larger, the block is $24$, and the move gives $42$, so $u = 423$. For $x = 1$, the last letter 3 is larger, the blocks are $4$, $2$, $3$, and $u = 4231$. Then $\operatorname{inv}(4231) = 5$ and $\operatorname{maj}(2431) = 2 + 3 = 5$.
:::

::: answer chk:pst-eulerian
1. $A(5, 1) = 1$, $A(5, 2) = 2 \cdot 11 + 4 \cdot 1 = 26$, $A(5, 3) = 3 \cdot 11 + 3 \cdot 11 = 66$, and by symmetry the row is $1, 26, 66, 26, 1$, with the sum $120$.
2. $2^3 = 8$, and $1 \cdot \binom{2}{3} + 4 \cdot \binom{3}{3} + 1 \cdot \binom{4}{3} = 0 + 4 + 4 = 8$.
:::

::: answer chk:pst-fundamental-bijection
1. $w = 2431$ maps $1 \to 2 \to 4 \to 1$ and fixes 3. The standard form is $(3)(4 \; 1 \; 2)$, so $\hat{w} = 3412$. It has the 2 records 3 and 4, and $\operatorname{cyc}(w) = 2$. It has 1 descent, and $w$ has the one deficiency $4$, with $w_4 = 1 < 4$.
2. Cut $21534$ before its records 2 and 5: $(2 \; 1)(5 \; 3 \; 4)$. So $w$ maps $1 \to 2 \to 1$ and $3 \to 4 \to 5 \to 3$, and $w = 21453$.
:::

::: answer chk:pst-patterns
1. Yes: $4, 5, 3$ has the shape $231$. No: the increasing pairs are $4 < 5$, $1 < 5$, $1 < 3$ and $1 < 2$, and no larger entry comes after the second entry of any of them.
2. For $4213$: push 4, 2, 1; at 3 pop 1 and 2, push 3; then pop 3 and 4. The output is $1234$, so $4213$ is stack-sortable. For $2341$: at 3 pop 2, at 4 pop 3, then 1 is pushed on 4 and both are popped. The output is $2314$, so $2341$ is not stack-sortable. It contains $231$, as $2, 3, 1$.
:::

## Exercises

::: solution exr:pst-small-stats
| $w$ | $\operatorname{inv}$ | $\operatorname{des}$ | $\operatorname{maj}$ | $\operatorname{exc}$ | $\operatorname{cyc}$ | $\operatorname{rec}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $31524$ | 4 | 2 | 4 | 2 | 1 | 2 |
| $2413$ | 3 | 1 | 2 | 2 | 1 | 2 |
| $54321$ | 10 | 4 | 10 | 2 | 3 | 1 |

For example, $31524$ has the descents 1 and 3, the excedances 1 and 3, the one cycle $(1 \; 3 \; 5 \; 4 \; 2)$, and the records 3 and 5.
:::

::: solution exr:pst-lehmer-codes
1. $L(3412) = (2, 2, 0, 0)$ and $L(54321) = (4, 3, 2, 1, 0)$.
2. $(1, 2, 0, 0)$ gives $2413$, with $1 + 2 = 3$ inversions. $(3, 1, 1, 0, 0)$ gives $42315$, with $3 + 1 + 1 = 5$ inversions.
:::

::: solution exr:pst-eulerian-five
1. As in the answer to @chk:pst-eulerian, the row is $1, 26, 66, 26, 1$, and $1 + 26 + 66 + 26 + 1 = 120 = 5!$.
2. Let the one descent be at place $k$, and let $S = \{w_1, \dots, w_k\}$. Both parts increase, so $w$ lists $S$ in increasing order and then the rest in increasing order. Conversely, each set $S$ with $\emptyset \ne S \ne [n]$ gives such a word, and it has a descent unless $S = [k]$ for its size $k$. There are $2^n - 2$ such sets, and $n - 1$ of them are of the form $[k]$. So $A(n, 2) = 2^n - 2 - (n - 1) = 2^n - n - 1$.
:::

::: solution exr:pst-distributions
On $S_5$, $\operatorname{inv}$ and $\operatorname{maj}$ both give $1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1$, the coefficients of $(1 + q)(1 + q + q^2)(1 + q + q^2 + q^3)(1 + \dots + q^4)$. On $S_6$ both give $1, 5, 14, 29, 49, 71, 90, 101, 101, 90, 71, 49, 29, 14, 5, 1$. The statistic $\operatorname{des}$ gives $1, 26, 66, 26, 1$ on $S_5$ and $1, 57, 302, 302, 57, 1$ on $S_6$, rows 5 and 6 of the Eulerian triangle.
:::

::: solution exr:pst-inverse-inversions
Let $(i, j)$ be an inversion of $w$, so $i < j$ and $w_i > w_j$. Put $a = w_j$ and $b = w_i$. Then $a < b$ and $w^{-1}(a) = j > i = w^{-1}(b)$, so $(a, b)$ is an inversion of $w^{-1}$. The map $(i, j) \mapsto (w_j, w_i)$ has the inverse $(a, b) \mapsto (w^{-1}(b), w^{-1}(a))$, by the same argument for $w^{-1}$. So $\operatorname{inv}(w^{-1}) = \operatorname{inv}(w)$. The plot of $w^{-1}$ is the plot of $w$ reflected in the diagonal, and a segment that falls from left to right still falls after the reflection.
:::

::: solution exr:pst-average-inversions
1. Fix places $i < j$. The exchange of the values in places $i$ and $j$ is a bijection of $S_n$ that takes the $w$ with $w_i > w_j$ to those with $w_i < w_j$. So $(i, j)$ is an inversion of exactly $n!/2$ permutations. Add over the $\binom{n}{2}$ pairs: the sum of $\operatorname{inv}(w)$ is $\binom{n}{2} n!/2$, and the average is $n (n - 1)/4$.
2. The derivative of a product divided by the product is the sum of $f_i'/f_i$. For $f_i = 1 + q + \dots + q^{i-1}$, at $q = 1$, $f_i'(1)/f_i(1) = (0 + 1 + \dots + (i - 1))/i = (i - 1)/2$. The sum over $i = 1, \dots, n$ is $n (n - 1)/4$.
:::

::: solution exr:pst-sign-sum
For $n \ge 2$ the product @eq:pst-inversion-gf has the factor $1 + q$, which is 0 at $q = -1$. So $\sum_{w \in S_n} (-1)^{\operatorname{inv}(w)} = 0$: the even permutations and the odd permutations are equal in number, $n!/2$ each. By @eq:pst-macmahon the polynomial of $\operatorname{maj}$ is the same product, so the same holds for the parity of the major index.
:::

::: solution exr:pst-des-gf
Multiply @eq:pst-eulerian-rec by $x^k$ and add over $k$. The first term gives $\sum_k k \, A(n - 1, k) x^k = x A_{n-1}'(x)$. In the second, put $j = k - 1$: $\sum_j (n - j) A(n - 1, j) x^{j+1} = n x A_{n-1}(x) - x^2 A_{n-1}'(x)$. The sum is $n x A_{n-1}(x) + x (1 - x) A_{n-1}'(x)$. The steps can be read backwards, since the coefficients of the polynomials fix them. For $n = 4$: $4x (x + 4x^2 + x^3) = 4x^2 + 16x^3 + 4x^4$ and $x (1 - x)(1 + 8x + 3x^2) = x + 7x^2 - 5x^3 - 3x^4$, with the sum $A_4(x) = x + 11x^2 + 11x^3 + x^4$.
:::

::: solution exr:pst-squares
1. With $A_2(x) = x + x^2$ and $A_3(x) = x + 4x^2 + x^3$, $\sum_m m^2 x^m = (x + x^2)/(1 - x)^3$ and $\sum_m m^3 x^m = (x + 4x^2 + x^3)/(1 - x)^4$. By @prop:gf-negative-powers, $1/(1 - x)^4 = \sum_j \binom{j + 3}{3} x^j$, so the coefficient of $x^3$ is $\binom{5}{3} + 4 \binom{4}{3} + \binom{3}{3} = 10 + 16 + 1 = 27 = 3^3$.
2. Multiplication by $1/(1 - x)$ turns a series into the series of its partial sums. So $\sum_m \bigl(\sum_{k \le m} k^2\bigr) x^m = (x + x^2)/(1 - x)^4$. The coefficient of $x^m$ is $\binom{m + 2}{3} + \binom{m + 1}{3}$. For $m = 3$: $10 + 4 = 14 = 1 + 4 + 9$.
:::

::: solution exr:pst-avoiders-four
1. $1234$, $2134$, $2314$, $2341$, $3124$, $3214$, $3241$, $3412$, $3421$, $4123$, $4213$, $4231$, $4312$, $4321$.
2. $3412 = L \, 4 \, R$ with $L = 3$ and $R = 12$. $L$ standardizes to $1$, with the path $UD$. $R = 12 = L' \, 2$ with $L' = 1$, so $D(R) = U \, UD \, D$. So $D(3412) = U \, UD \, D \, UUDD = UUDDUUDD$.
:::

::: hint exr:pst-last-letter
By @thm:pst-foata, $F$ is a bijection of $S_n$ that keeps the last letter. So it restricts to a bijection of the set of $w$ with $w_n = k$, and it takes $\operatorname{maj}$ to $\operatorname{inv}$. For $k = n$, the last place is no descent and adds no inversion. So both polynomials are $(1)(1 + q) \cdots (1 + q + \dots + q^{n-2})$. For general $k$, the last letter adds the $n - k$ inversions with the larger letters before it, which gives $q^{n-k}$ times the same product.
:::

::: hint exr:pst-foata-inverse
1. $F^{-1}(2143) = 2413$, with $\operatorname{maj} = 2 = \operatorname{inv}(2143)$. $F^{-1}(534126) = 315426$, with $\operatorname{maj} = 8$, the example of @fig:pst-foata.
2. After a forward step in the first case, each block starts with its letter larger than $x$ and goes on with letters smaller than $x$. So the cuts before the letters larger than $x$ find the same blocks. The second case is the same with the sides exchanged.
:::

::: hint exr:pst-worpitzky-induction
Check the identity by writing both binomial coefficients with the factor $(x + k - 1) \cdots (x + k - n + 1)/n!$. Then multiply @eq:pst-worpitzky for $n - 1$ by $x$, and use the identity on each term. The coefficient of $\binom{x + k - 1}{n}$ becomes $k \, A(n - 1, k) + (n - k + 1) \, A(n - 1, k - 1)$, from the first term with $k$ and the second term with $k - 1$. By @eq:pst-eulerian-rec this is $A(n, k)$.
:::

::: hint exr:pst-k-excedances
Each $w \in S_n$ comes from one $v \in S_{n-1}$: remove $n$ from its cycle. Insert $n$ as a fixed point: $\operatorname{exc}$ stays. Insert $n$ after $i$, so $i \to n \to v(i)$: the place $i$ becomes an excedance and $n$ is no excedance. If $i$ was an excedance of $v$, $\operatorname{exc}$ stays; else it rises by 1. So the $w$ with $k - 1$ excedances come from $v$ with $k - 1$ excedances in $1 + (k - 1) = k$ ways, and from $v$ with $k - 2$ excedances in $(n - 1) - (k - 2) = n - k + 1$ ways.
:::

::: hint exr:pst-maj-q-binomial
1. Sort the words by the last letter. A last 1 adds no inversion, and a last 0 adds one inversion for each of the $k$ ones before it. So the polynomial $G(n, k)$ satisfies $G(n, k) = G(n - 1, k - 1) + q^k \, G(n - 1, k)$. Show that the quotient of products satisfies the same recurrence, with the same values at $k = 0$ and $k = n$.
2. Use the bijection of @exr:pst-foata-words, which keeps the letters of the word.
:::

::: hint exr:pst-foata-words
Follow the proof of @thm:pst-foata. If the last letter of $u$ is larger than $x$, there is a descent at place $i - 1$. Each block is a run of letters at most $x$ followed by one letter larger than $x$, and every pair (larger letter, letter at most $x$) is an inversion. Letters equal to $x$ add no inversion with $x$. Otherwise there is no descent, and the same count as in the proof shows that $\operatorname{inv}$ stays. On $1122$: the words $1122$, $1212$, $1221$, $2112$, $2121$, $2211$ have $\operatorname{inv} = 0, 1, 2, 2, 3, 4$ and $\operatorname{maj} = 0, 2, 3, 1, 4, 2$.
:::

::: hint exr:pst-avoid-1342
1. The counts are $1, 2, 6, 23, 103, 512, 2740, 15485$.
2. The entries $1, 4, 2$ of $1342$ form the pattern $132$. So a permutation that contains $1342$ contains $132$.
3. The ratios are $2, 3, 3.83, 4.48, 4.97, 5.35, 5.65$. They grow, but slowly, and they are still far from 8 at $n = 8$.
:::

::: hint exr:pst-simion-schmidt
In an avoider of $123$, the entries that are not left-to-right minima decrease: two of them in increasing order, with the last left-to-right minimum before the first, would form $123$. So they are fixed by the set of their values. In an avoider of $132$, each entry that is not a left-to-right minimum is the smallest unused value larger than the last left-to-right minimum before it. For the bijection, keep the minima and refill the other places by the second rule.
:::
