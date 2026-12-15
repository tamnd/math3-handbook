---
title: Solutions
---

## Check yourself

::: answer chk:ie-two-three
1. By @prop:ie-two-sets, $25 + 20 - 10 = 35$ people like tea or coffee, so $40 - 35 = 5$ like neither.
2. There are 15 multiples of 4 and 10 multiples of 6. The common multiples are the multiples of 12, and there are 5 of them. So $15 + 10 - 5 = 20$.
3. By @eq:ie-three, $\lvert A \cup B \cup C \rvert = 30 - 12 + 2 = 20$.
:::

::: answer chk:ie-general
1. For $n = 4$, @eq:ie-general reads $\lvert U \rvert - \sum_i \lvert A_i \rvert + \sum_{i < j} \lvert A_i \cap A_j \rvert - \sum_{i < j < k} \lvert A_i \cap A_j \cap A_k \rvert + \lvert A_1 \cap A_2 \cap A_3 \cap A_4 \rvert$. It has $1 + 4 + 6 + 4 + 1 = 16 = 2^4$ terms.
2. Let $A_i$ be the words without the letter $i$. Then $\lvert A_J \rvert = (3 - \lvert J \rvert)^4$, and @cor:ie-symmetric gives $3^4 - 3 \cdot 2^4 + 3 \cdot 1^4 - 0 = 81 - 48 + 3 = 36$.
3. It lies in $A_J$ for each of the $2^5 = 32$ subsets $J$ of its 5 properties. Its contributions add up to $(1 - 1)^5 = 0$.
:::

::: answer chk:ie-derangements
1. 231 and 312.
2. $D_7 = 7 \cdot D_6 - 1 = 7 \cdot 265 - 1 = 1854$, as in the table.
3. By @ex:ie-fixed-points, $\binom{5}{2} D_3 = 10 \cdot 2 = 20$.
:::

::: answer chk:ie-surjections
1. $\operatorname{Sur}(4, 2) = 2^4 - 2 \cdot 1^4 + 0 = 14$. Directly: of the $2^4 = 16$ functions from $[4]$ to $[2]$, only the two constant functions are not onto.
2. $\operatorname{Sur}(5, 3) = 3^5 - 3 \cdot 2^5 + 3 \cdot 1^5 - 0 = 243 - 96 + 3 = 150$, and $S(5, 3) = 150 / 3! = 25$.
3. A split into named teams is a surjection from the 5 people onto the 3 names, so there are $\operatorname{Sur}(5, 3) = 150$ ways.
:::

::: answer chk:ie-totient
1. $\varphi(36) = 36 \cdot \frac12 \cdot \frac23 = 12$, $\varphi(49) = 49 \cdot \frac67 = 42$, and $\varphi(210) = 210 \cdot \frac12 \cdot \frac23 \cdot \frac45 \cdot \frac67 = 48$.
2. Only for $n = 1$ and $n = 2$, where $\varphi(n) = 1$. Let $q_1, \dots, q_r$ be the primes of $n$. @thm:totient-formula gives $\varphi(n) = \frac{n}{q_1 \cdots q_r} (q_1 - 1) \cdots (q_r - 1)$, and the first factor is an integer. If an odd prime divides $n$, one factor $q_i - 1$ is even. Otherwise $n = 2^a$ and $\varphi(n) = 2^{a-1}$, which is even for $a \ge 2$.
3. The fraction $m/60$ is in lowest terms exactly when $\gcd(m, 60) = 1$, so there are $\varphi(60) = 60 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 16$.
:::

::: answer chk:ie-bonferroni
1. In @ex:ie-none-of-three, $S_0 = 100$, $S_1 = 103$, $S_2 = 32$ and $S_3 = 3$. For $t = 1$ the bound is $100 - 103 = -3 \le 26$, and for $t = 2$ it is $-3 + 32 = 29 \ge 26$.
2. For derangements $S_j = \binom{5}{j} (5 - j)! = 5!/j!$, so the partial sums divided by $5!$ are $\sum_{j \le t} (-1)^j / j!$. For $t = 2$ this is $1 - 1 + \frac12 = \frac12$, an upper bound, and for $t = 3$ it is $\frac12 - \frac16 = \frac13$, a lower bound. Indeed $\frac13 < \frac{44}{120} < \frac12$.
3. For each $t \ge 2$. The error in the proof of @thm:bonferroni is a sum of the numbers $\binom{m(x) - 1}{t}$ with $1 \le m(x) \le 2$, and these are 0 for $t \ge 2$.
:::

## Exercises

::: solution exr:ie-survey
1. By @prop:ie-two-sets, $28 + 20 - 12 = 36$ people drink coffee or tea, so $50 - 36 = 14$ drink neither.
2. $28 - 12 = 16$.
3. Coffee but not tea, 16, plus tea but not coffee, $20 - 12 = 8$, gives 24.
:::

::: solution exr:ie-divisible-120
1. There are 60, 40 and 24 multiples of 2, 3 and 5; 20, 12 and 8 multiples of 6, 10 and 15; and 4 multiples of 30. By @eq:ie-three, $(60 + 40 + 24) - (20 + 12 + 8) + 4 = 88$.
2. There are 30 multiples of 4 and 20 of 6. The common multiples are the multiples of 12, and there are 10. So $30 + 20 - 10 = 40$.
3. There are 20, 12 and 8 multiples of 6, 10 and 15. The least common multiple of any two of 6, 10 and 15 is 30, and so is that of all three. So each intersection is the set of the 4 multiples of 30, and the count is $(20 + 12 + 8) - (4 + 4 + 4) + 4 = 32$.
:::

::: solution exr:ie-small-derangements
1. Choose the fixed point, then derange the other three: 1342, 1423, 3241, 4213, 2431, 4132, 2314 and 3124. There are $8 = 4 \cdot D_3$, as in @ex:ie-fixed-points.
2. $D_9 = 9 \cdot 14833 - 1 = 133496$ and $D_{10} = 10 \cdot 133496 + 1 = 1334961$, as in the output of the program.
3. $D_5 = 120 - 120 + 60 - 20 + 5 - 1 = 44$.
:::

::: solution exr:ie-totient-values
- $45 = 3^2 \cdot 5$, so $\varphi(45) = 45 \cdot \frac23 \cdot \frac45 = 24$.
- 97 is a prime, so $\varphi(97) = 96$.
- $360 = 2^3 \cdot 3^2 \cdot 5$, so $\varphi(360) = 360 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 96$.
- $\varphi(1001) = 1001 \cdot \frac67 \cdot \frac{10}{11} \cdot \frac{12}{13} = 6 \cdot 10 \cdot 12 = 720$.
- $1024 = 2^{10}$, so $\varphi(1024) = 512$.
:::

::: solution exr:ie-none-of-235
Let $A$, $B$, $C$ be the multiples of 2, 3 and 5 in $[1000]$. Then $\lvert A \rvert = 500$, $\lvert B \rvert = 333$, $\lvert C \rvert = 200$, $\lvert A \cap B \rvert = 166$, $\lvert A \cap C \rvert = 100$, $\lvert B \cap C \rvert = 66$ and $\lvert A \cap B \cap C \rvert = 33$.

1. $\lvert A \cup B \cup C \rvert = 1033 - 332 + 33 = 734$, so $1000 - 734 = 266$. This is the count of the program in Section 2.
2. $\lvert A \cup B \rvert = 500 + 333 - 166 = 667$. The numbers of $A \cup B$ that are divisible by 5 form $(A \cap C) \cup (B \cap C)$, with $100 + 66 - 33 = 133$ elements. So the answer is $667 - 133 = 534$.
3. The numbers in $A$ only number $500 - 166 - 100 + 33 = 267$. In the same way $B$ only has $333 - 166 - 66 + 33 = 134$, and $C$ only has $200 - 100 - 66 + 33 = 67$. The total is $267 + 134 + 67 = 468$.
:::

::: solution exr:ie-derangement-recurrence
Let $\sigma$ be a derangement of $[n]$ and $i = \sigma(n)$. Then $i \ne n$, so there are $n - 1$ choices for $i$. Fix $i$.

If $\sigma(i) = n$, then $\sigma$ swaps $i$ and $n$, and it is a derangement of the other $n - 2$ elements. Each derangement of those elements gives such a $\sigma$, so this case has $D_{n-2}$ members.

If $\sigma(i) \ne n$, let $k = \sigma^{-1}(n)$, so $k \ne i$ and $k \ne n$. Define $\tau$ on $[n-1]$ by $\tau(k) = i$ and $\tau(j) = \sigma(j)$ for $j \ne k$. Then $\tau$ is a bijection of $[n-1]$: the value $n$ of $\sigma$ on $[n-1]$ is replaced by the value $i$, which $\sigma$ takes only at $n$. It has no fixed point, since $\tau(k) = i \ne k$. Conversely, from a derangement $\tau$ of $[n-1]$ we get $\sigma$ back: let $k = \tau^{-1}(i)$ and set $\sigma(k) = n$, $\sigma(n) = i$ and $\sigma(j) = \tau(j)$ otherwise. Then $\sigma(i) = \tau(i) \ne n$. So this case has $D_{n-1}$ members.

The sum over the $n - 1$ choices of $i$ gives $D_n = (n - 1)(D_{n-1} + D_{n-2})$. For instance $D_5 = 4 (9 + 2) = 44$.
:::

::: solution exr:ie-secret-santa
1. The draws are the $6! = 720$ permutations, and nobody draws their own name in a derangement. The chance is $D_6 / 6! = 265/720 \approx 0.368$.
2. By @ex:ie-fixed-points, $6 D_5 = 264$ permutations have exactly one fixed point. The chance is $264/720 \approx 0.367$.
3. The chances are $D_n / n!$ and $n D_{n-1} / n!$. By @prop:ie-derangement-step, $D_n - n D_{n-1} = (-1)^n$, so the chances differ by $1/n!$. The first is the larger one when $n$ is even.
:::

::: solution exr:ie-digit-strings
1. As in @ex:ie-digits, with $A_i$ the strings without the digit $i$: $10^6 - 3 \cdot 9^6 + 3 \cdot 8^6 - 7^6 = 1\,000\,000 - 1\,594\,323 + 786\,432 - 117\,649 = 74\,460$.
2. The strings with none of the three digits use the 7 others, so $10^6 - 7^6 = 882\,351$ contain at least one of them.
:::

::: solution exr:ie-surjection-small
1. $\operatorname{Sur}(7, 3) = 3^7 - 3 \cdot 2^7 + 3 \cdot 1^7 - 0 = 2187 - 384 + 3 = 1806$.
2. Sizes 5, 1, 1: choose the block of 5, in $\binom{7}{5} = 21$ ways. Sizes 4, 2, 1: $\frac{7!}{4! \, 2! \, 1!} = 105$, since the blocks have different sizes. Sizes 3, 3, 1: $\frac{7!}{3! \, 3! \, 1!} = 140$ ordered choices, and the two blocks of size 3 can swap, so 70. Sizes 3, 2, 2: $\frac{7!}{3! \, 2! \, 2!} / 2 = 105$. The sum is $21 + 105 + 70 + 105 = 301$, and $1806 / 6 = 301$.
3. An assignment is a surjection from the 7 jobs onto the 4 workers, so there are $\operatorname{Sur}(7, 4) = 4^7 - 4 \cdot 3^7 + 6 \cdot 2^7 - 4 = 16384 - 8748 + 768 - 4 = 8400$ ways.
:::

::: solution exr:ie-derangements-compute
The tests of `examples/D1/sieve` do part 1 in Go: they list all permutations of $[n]$ for $n \le 9$, count those without a fixed point, and compare with `Derangements`. To count by the number $k$ of fixed points, keep an array of $n + 1$ counters and add 1 to the counter of $k$ for each permutation. For $n = 5$ the counts for $k = 0, \dots, 5$ are 44, 45, 20, 10, 0 and 1, which are the numbers $\binom{5}{k} D_{5-k}$ of @ex:ie-fixed-points.

The program does a constant amount of work per permutation on average, so its time grows like $n!$. Going from $n = 9$ to $n = 11$ multiplies the time by $10 \cdot 11 = 110$. The formula needs only $n$ steps.
:::

::: solution exr:ie-totient-lean
One proof is the following.

```lean
import Mathlib

example : Nat.totient 8 = 4 := by
  simpa using Nat.totient_prime_pow Nat.prime_two (show 0 < 3 by norm_num)

example (p a : ℕ) (hp : p.Prime) (ha : 1 ≤ a) :
    Nat.totient (p ^ a) = p ^ a - p ^ (a - 1) := by
  rw [Nat.totient_prime_pow hp ha, Nat.mul_sub_one, pow_sub_one_mul (by omega : a ≠ 0)]
```

In the first proof the lemma gives `φ (2 ^ 3) = 2 ^ (3 - 1) * (2 - 1)`, and `simpa` computes both sides to `φ 8 = 4`. In the second, the rewrites turn `p ^ (a - 1) * (p - 1)` into `p ^ (a - 1) * p - p ^ (a - 1)` and then into `p ^ a - p ^ (a - 1)`.
:::

::: solution exr:ie-exactly-k
1. Hint: an element with $m$ properties lies in $\binom{m}{j}$ sets $A_J$ with $\lvert J \rvert = j$. So it adds $\sum_j (-1)^{j-k} \binom{j}{k} \binom{m}{j} = \binom{m}{k} \sum_{i} (-1)^i \binom{m-k}{i}$ to the right side, with $i = j - k$. This is $\binom{m}{k} (1 - 1)^{m-k}$, which is 1 when $m = k$ and 0 otherwise.
2. Here $S_j = \binom{n}{j} (n - j)! = n!/j!$. Then $N_k = \sum_{j \ge k} (-1)^{j-k} \frac{j!}{k! \, (j-k)!} \cdot \frac{n!}{j!} = \frac{n!}{k!} \sum_{i=0}^{n-k} \frac{(-1)^i}{i!}$, and by @eq:ie-derangements this is $\frac{n!}{k! \, (n-k)!} D_{n-k} = \binom{n}{k} D_{n-k}$.
:::

::: solution exr:ie-surjection-formula
1. Hint: a function with an image of size $j$ is a choice of the image, in $\binom{k}{j}$ ways, and a surjection onto it.
2. $\operatorname{Sur}(n, 0) = 0$ for $n \ge 1$ and $\operatorname{Sur}(n, 1) = 1$. Then $2^n = 2 + \operatorname{Sur}(n, 2)$ gives $\operatorname{Sur}(n, 2) = 2^n - 2$, and $3^n = 3 + 3 (2^n - 2) + \operatorname{Sur}(n, 3)$ gives $\operatorname{Sur}(n, 3) = 3^n - 3 \cdot 2^n + 3$.
3. Hint: $n$ elements in $n - 1$ nonempty blocks leave room for only one block of two elements, and that pair decides the partition. For $n = 4$, $\operatorname{Sur}(4, 3) / 3! = 36/6 = 6 = \binom{4}{2}$.
:::

::: solution exr:ie-totient-product
1. Hint: when $\gcd(m, n) = 1$, the primes of $mn$ are those of $m$ and those of $n$, and no prime is in both lists. So the product in @eq:ie-totient splits into a product for $m$ and one for $n$. For $m = n = 2$, $\varphi(4) = 2$ but $\varphi(2)^2 = 1$.
2. Hint: the numbers $m \in [n]$ with $\gcd(m, n) = d$ are the $m = d m'$ with $m' \in [n/d]$ and $\gcd(m', n/d) = 1$. So there are $\varphi(n/d)$ of them, and as $d$ runs over the divisors of $n$, so does $n/d$.
3. $\varphi(1) + \varphi(2) + \varphi(3) + \varphi(4) + \varphi(6) + \varphi(12) = 1 + 1 + 2 + 2 + 2 + 4 = 12$. In lowest terms, the 12 fractions $m/12$ have the denominators 1, 2, 3, 4, 6 and 12, and exactly $\varphi(d)$ of them have the denominator $d$.
:::

::: solution exr:ie-no-successions
1. Hint: in a permutation of $A_J$, each $i \in J$ is glued to $i + 1$. The glued runs of numbers form $n - \lvert J \rvert$ blocks, and the permutations of $A_J$ are the orders of these blocks.
2. By @cor:ie-symmetric the answer is $\sum_j (-1)^j \binom{n-1}{j} (n - j)!$. For $n = 4$: $24 - 3 \cdot 6 + 3 \cdot 2 - 1 = 11$. For $n = 5$: $120 - 4 \cdot 24 + 6 \cdot 6 - 4 \cdot 2 + 1 = 53$.
:::

::: solution exr:ie-union-bounds
1. Hint: $\lvert B \cup A_{n+1} \rvert \le \lvert B \rvert + \lvert A_{n+1} \rvert$ with $B = A_1 \cup \dots \cup A_n$.
2. Hint: write $\lvert B \cup A_{n+1} \rvert = \lvert B \rvert + \lvert A_{n+1} \rvert - \lvert B \cap A_{n+1} \rvert$. Use the induction hypothesis for $\lvert B \rvert$, and part 1 for $B \cap A_{n+1} = \bigcup_{i \le n} (A_i \cap A_{n+1})$.
3. Hint: an element in $m$ of the sets adds $m - \binom{m}{2}$ to the bound, and this is 1 for $m = 1, 2$ and 0 for $m = 3$. Four copies of the set $\{1\}$ give $4 - 6 = -2$.
:::

::: solution exr:ie-menage
1. Hint: once the women sit, the $n$ free chairs are fixed. Number the women $1, \dots, n$ around the table so that the free chairs to the two sides of woman $i$ are chairs $i$ and $i + 1$ for the men. The husband of woman $i$ may sit in neither.
2. Hint: on a line of $r$ points, $k$ disjoint neighbour pairs can be chosen in $\binom{r - k}{k}$ ways: shrink each pair to one point. On the circle, split by whether the pair $\{2n, 1\}$ is used, and add $\binom{2n - k}{k} + \binom{2n - k - 1}{k - 1} = \frac{2n}{2n - k} \binom{2n - k}{k}$.
3. Hint: there are $2n$ forbidden conditions $\sigma(i) = i$ and $\sigma(i) = i + 1$. Place them around a circle in the order $\sigma(1) = 1$, $\sigma(1) = 2$, $\sigma(2) = 2$, $\sigma(2) = 3$, and so on. Two neighbours on this circle cannot hold together, and a set of $k$ conditions with no two neighbours holds for $(n - k)!$ permutations. Such sets correspond to the sets of $k$ disjoint neighbour pairs of part 2, by joining each chosen point to the next one. Then use @thm:inclusion-exclusion. The values are $U_3 = 1$, $U_4 = 2$, $U_5 = 13$, and $M_4 = 2 \cdot 4! \cdot 2 = 96$.
:::
