---
title: Exercises
---

::: exercise exr:ie-survey {level=1}
In a survey of 50 people, 28 drink coffee, 20 drink tea and 12 drink both.

1. How many drink neither?
2. How many drink coffee but not tea?
3. How many drink exactly one of the two?
:::

::: exercise exr:ie-divisible-120 {level=1}
Among the numbers $1, \dots, 120$:

1. How many are divisible by 2, 3 or 5?
2. How many are divisible by 4 or 6?
3. How many are divisible by 6, 10 or 15? (Find each intersection first, as in @pit:ie-intersections.)
:::

::: exercise exr:ie-small-derangements {level=1}
1. List the permutations of $[4]$ with exactly one fixed point, and check that there are $4 D_3$ of them.
2. Compute $D_9$ and $D_{10}$ by @prop:ie-derangement-step, starting from $D_8 = 14833$.
3. Check $D_5$ with @eq:ie-derangements.
:::

::: exercise exr:ie-totient-values {level=1}
Compute $\varphi(45)$, $\varphi(97)$, $\varphi(360)$, $\varphi(1001)$ and $\varphi(1024)$ with @thm:totient-formula. (Note that $1001 = 7 \cdot 11 \cdot 13$.)
:::

::: exercise exr:ie-none-of-235 {level=2}
Among the numbers $1, \dots, 1000$:

1. How many are divisible by none of 2, 3 and 5?
2. How many are divisible by 2 or 3, but not by 5?
3. How many are divisible by exactly one of 2, 3 and 5?
:::

::: exercise exr:ie-derangement-recurrence {level=2}
Prove that $D_n = (n - 1)(D_{n-1} + D_{n-2})$ for $n \ge 2$ by counting, without @eq:ie-derangements. (Hint: let $\sigma$ be a derangement of $[n]$ and $i = \sigma(n)$. Split into the case $\sigma(i) = n$ and the case $\sigma(i) \ne n$.)
:::

::: exercise exr:ie-secret-santa {level=2}
Six friends each write their name on a card, and each then draws one card at random, all orders being equally likely.

1. What is the chance that nobody draws their own name?
2. What is the chance that exactly one person draws their own name?
3. Show that for $n \ge 1$ friends the two chances differ by $1/n!$.
:::

::: exercise exr:ie-digit-strings {level=2}
1. How many strings of 6 decimal digits contain each of the digits 1, 2 and 3 at least once?
2. How many contain at least one of the digits 1, 2 and 3?
:::

::: exercise exr:ie-surjection-small {level=2}
1. Compute $\operatorname{Sur}(7, 3)$ by @eq:ie-surjections.
2. A partition of $[7]$ into three nonempty blocks has blocks of sizes 5, 1, 1 or 4, 2, 1 or 3, 3, 1 or 3, 2, 2. Count the partitions of each type, and check that they give $S(7, 3) = \operatorname{Sur}(7, 3) / 3!$.
3. In how many ways can 7 different jobs go to 4 workers so that each worker gets at least one job?
:::

::: exercise exr:ie-derangements-compute {level=2 compute=true}
Write a program that counts the derangements of $[n]$ for $n \le 9$ by listing all permutations, for instance with the next permutation rule of Chapter 2.

1. Compare the counts with @eq:ie-derangements and with @prop:ie-derangement-step.
2. Count also the permutations of $[n]$ with exactly $k$ fixed points, and compare with @ex:ie-fixed-points.
3. How long does your program take for $n = 9$, $10$ and $11$? Explain the growth.
:::

::: exercise exr:ie-totient-lean {level=2 lean=true}
In Lean with Mathlib, `Nat.totient n` is $\varphi(n)$, and `Nat.totient_prime_pow` says that for a prime `p` and `0 < n`, `φ (p ^ n) = p ^ (n - 1) * (p - 1)`.

1. Prove `Nat.totient 8 = 4` from `Nat.totient_prime_pow` and `Nat.prime_two`.
2. State the formula $\varphi(p^a) = p^a - p^{a-1}$ of @ex:ie-totient-values in Lean, for a prime $p$ and $a \ge 1$, and prove it from `Nat.totient_prime_pow`.
:::

::: exercise exr:ie-exactly-k {level=3}
Keep the notation of Section 6, and let $N_k$ be the number of elements of $U$ with exactly $k$ of the properties.

1. Prove that $N_k = \sum_{j=k}^{n} (-1)^{j-k} \binom{j}{k} S_j$. (Hint: an element with $m$ properties is counted $\sum_j (-1)^{j-k} \binom{j}{k} \binom{m}{j}$ times; use $\binom{m}{j} \binom{j}{k} = \binom{m}{k} \binom{m-k}{j-k}$.)
2. Apply it to the permutations of $[n]$ with $A_i$ the permutations that fix $i$, and recover the count $\binom{n}{k} D_{n-k}$ of @ex:ie-fixed-points.
:::

::: exercise exr:ie-surjection-formula {level=3}
1. Sort the $k^n$ functions from $[n]$ to $[k]$ by their image, and prove that $k^n = \sum_{j=0}^{k} \binom{k}{j} \operatorname{Sur}(n, j)$.
2. Use part 1 to compute $\operatorname{Sur}(n, 1)$, $\operatorname{Sur}(n, 2)$ and $\operatorname{Sur}(n, 3)$ one after the other, and compare with @eq:ie-surjections.
3. Prove by counting that $S(n, n - 1) = \binom{n}{2}$ for $n \ge 2$, and check it against @prop:ie-stirling-formula for $n = 4$.
:::

::: exercise exr:ie-totient-product {level=3}
1. Prove from @thm:totient-formula that $\varphi(mn) = \varphi(m) \varphi(n)$ when $\gcd(m, n) = 1$. Give an example that shows the condition is needed.
2. Prove that $\sum_{d \mid n} \varphi(d) = n$, the sum over the positive divisors $d$ of $n$. (Hint: sort the numbers $m \in [n]$ by $d = \gcd(m, n)$, and show that there are $\varphi(n/d)$ of them for each $d$.)
3. Check part 2 for $n = 12$, and explain it with the fractions $m/12$ in lowest terms.
:::

::: exercise exr:ie-no-successions {level=3}
How many permutations of $[n]$, written as words, have no place where $i$ is followed directly by $i + 1$? For instance 2143 has none, and 3124 has one, the 1 followed by 2.

1. Let $A_i$ be the set of permutations in which $i + 1$ follows $i$ directly, for $1 \le i \le n - 1$. Show that $\lvert A_J \rvert = (n - \lvert J \rvert)!$.
2. Deduce that the answer is $\sum_{j=0}^{n-1} (-1)^j \binom{n-1}{j} (n-j)!$, and compute it for $n = 4$ and $n = 5$.
:::

::: exercise exr:ie-union-bounds {level=3}
1. Prove the union bound $\lvert A_1 \cup \dots \cup A_n \rvert \le \sum_i \lvert A_i \rvert$ by induction on $n$, with @prop:ie-two-sets.
2. Prove $\lvert A_1 \cup \dots \cup A_n \rvert \ge \sum_i \lvert A_i \rvert - \sum_{i < j} \lvert A_i \cap A_j \rvert$ by induction as well, and compare with @thm:bonferroni for $t = 2$.
3. Show that for three sets the bound of part 2 is exact when no element lies in all three. Find four sets for which the bound is negative.
:::

::: exercise exr:ie-menage {level=4 source=touchard1934}
The ménage problem of E. Lucas [@lucas1891]: $n$ married couples, $n \ge 2$, sit at a round table with $2n$ numbered chairs, men and women in turn, and nobody next to their own partner. Let $M_n$ be the number of seatings.

1. Seat the women first, in $2 \cdot n!$ ways. Show that the men can then be seated in $U_n$ ways, where $U_n$ counts the permutations $\sigma$ of $[n]$ with $\sigma(i) \ne i$ and $\sigma(i) \ne i + 1$ for each $i$, with $n + 1$ read as 1.
2. Show that $k$ pairwise disjoint pairs can be chosen among $2n$ points on a circle, each pair two neighbours, in $\frac{2n}{2n - k} \binom{2n - k}{k}$ ways.
3. Deduce Touchard's formula
$$ U_n = \sum_{k=0}^{n} (-1)^k \frac{2n}{2n - k} \binom{2n - k}{k} (n - k)! , $$
and compute $U_3$, $U_4$, $U_5$ and $M_4$.
:::

## Talk about it

- Explain to a friend why the signs in @eq:ie-general alternate, with one element and its sets as in @fig:ie-count, before you show the formula.
- The formula for $D_n$ has signs, but $D_n$ counts something. Discuss other counts in this chapter where a sum with signs gives a positive integer, and how you could see that without the formula.
- In @thm:totient-formula the universe is $[n]$ and the properties are "divisible by $p_i$". Choose another problem of this chapter and name its universe and its properties to a partner, who then writes down $\lvert A_J \rvert$.
- When is it better to stop the sum early, as in Section 6, than to compute all $2^n$ terms? Discuss with an example where the sets are large.
- The chance that no guest gets their own hat hardly changes with the number of guests. Discuss why this is less strange than it first looks.
