---
title: Solutions
---

## Check yourself

::: answer chk:bin-meanings
1. The 2-subsets of $\{1, \dots, 5\}$ without 5 are the 2-subsets of $\{1, \dots, 4\}$, and there are $\binom{4}{2} = 6$ of them. Those with 5 are $\{x, 5\}$ with $x \in \{1, \dots, 4\}$, and there are $\binom{4}{1} = 4$ of them. So $\binom{5}{2} = 4 + 6 = 10$.
2. $\binom{10}{0} + \binom{10}{1} + \binom{10}{2} = 1 + 10 + 45 = 56$.
3. $\binom{6}{2} = 15$ is the number of 2-subsets of $[6]$, the number of lattice paths from $(0, 0)$ to $(2, 4)$, and the coefficient of $x^2$ in $(1 + x)^6$.
:::

::: answer chk:bin-counting
1. By @thm:hockey-stick with $k = 3$ and $n = 6$, the sum is $\binom{7}{4} = 35$. By adding, $1 + 4 + 10 + 20 = 35$.
2. $\binom{9}{3} = 84$. By the number $j$ of teas: $\binom{4}{3} + \binom{5}{1}\binom{4}{2} + \binom{5}{2}\binom{4}{1} + \binom{5}{3} = 4 + 30 + 40 + 10 = 84$.
3. $\binom{12}{3} = 220$.
:::

::: answer chk:bin-algebra
1. $2^7 = 128$, then $0$, then $7 \cdot 2^6 = 448$.
2. Directly, $1 - 8 + 28 - 56 = -35$. By @prop:bin-partial-alternating with $n = 8$ and $m = 3$, the sum is $(-1)^3 \binom{7}{3} = -35$.
3. It says $11^n = \sum_k \binom{n}{k} 10^k$. For $n = 4$ the entries $1, 4, 6, 4, 1$ are digits, and $11^4 = 14641$. Row 5 contains 10, which is not a digit, so carries mix the places: $11^5 = 161051$.
:::

::: answer chk:bin-central
1. For $n = 4$: $256/9 \approx 28.4 \le 70 \le 256$.
2. The ratio $\binom{9}{k+1}/\binom{9}{k} = (9 - k)/(k + 1)$ is larger than 1 for $k < 4$ and equal to 1 for $k = 4$. So the largest entries are $\binom{9}{4} = \binom{9}{5} = 126$.
3. $\binom{8}{4} = 4^4 \cdot \frac12 \cdot \frac34 \cdot \frac56 \cdot \frac78 = 256 \cdot \frac{105}{384} = 70$.
:::

::: answer chk:bin-paths
1. By @eq:bin-paths-count, $\binom{3 + 3}{3} = 20$.
2. Here $t = 2$, so $\sigma(3, 0) = (0 - 2, 3 + 2) = (-2, 5)$.
3. $\frac{5 - 3}{5 + 3}\binom{8}{5} = \frac{2}{8} \cdot 56 = 14$.
:::

::: answer chk:bin-mod-p
1. The last binary digit of 37 is 1, and that of 100 is 0. So by Lucas's theorem for $p = 2$, $\binom{100}{37}$ is even.
2. $31 = 11111$ in binary, so row 31 has $2^5 = 32$ odd entries: all of them. $32 = 100000$, so row 32 has $2^1 = 2$ odd entries, at its ends.
3. $14 = 112_3$ and $5 = 012_3$, so $\binom{14}{5} \equiv \binom{1}{0}\binom{1}{1}\binom{2}{2} = 1 \pmod{3}$. Indeed $\binom{14}{5} = 2002 = 3 \cdot 667 + 1$.
:::

## Exercises

::: solution exr:bin-evaluate-sums
1. $2^9 = 512$ by @cor:bin-row-sum.
2. $\binom{11}{3} = 165$ by @thm:hockey-stick.
3. $6 \cdot 2^5 = 192$ by @eq:bin-first-moment.
4. $(1 + 3)^5 = 1024$ by @prop:bin-expansion with $x = 3$.
5. $(-1)^4\binom{9}{4} = 126$ by @prop:bin-partial-alternating. Check: $1 - 10 + 45 - 120 + 210 = 126$.
:::

::: solution exr:bin-row-small
1. The rows are $1$; $1, 1$; $1, 2, 1$; $1, 3, 3, 1$; $1, 4, 6, 4, 1$; $1, 5, 10, 10, 5, 1$; $1, 6, 15, 20, 15, 6, 1$; $1, 7, 21, 35, 35, 21, 7, 1$; $1, 8, 28, 56, 70, 56, 28, 8, 1$.
2. Row 8 reads the same from both ends. Its sum is $2 (1 + 8 + 28 + 56) + 70 = 256$. Its alternating sum is $2 (1 - 8 + 28 - 56) + 70 = 0$. The sum of the squares of row 4 is $1 + 16 + 36 + 16 + 1 = 70 = \binom{8}{4}$.
3. Row 7 has the two largest entries $\binom{7}{3} = \binom{7}{4} = 35$, at $k = 3 = (7 - 1)/2$ and $k = 4$. Row 8 has the single largest entry $\binom{8}{4} = 70$, at the middle.
:::

::: solution exr:bin-lucas-small
1. $\binom{12}{k}$ is odd exactly when the binary digits 1 of $k$ lie among the places of the digits 1 of $1100$, so $k \in \{0, 4, 8, 12\}$. The entries are $1, 495, 495, 1$.
2. $20 = 202_3$ and $7 = 021_3$. The middle digit of 7 is 2 and that of 20 is 0, so $\binom{20}{7} \equiv 0 \pmod{3}$.
3. $30 = 110_5$ and $12 = 022_5$. The middle digit of 12 is 2, larger than the digit 1 of 30, so $\binom{30}{12} \equiv 0 \pmod{5}$. Indeed $86\,493\,225$ ends in 5.
:::

::: solution exr:bin-vandermonde-two-ways
1. By @prop:bin-expansion, $(1+x)^m (1+x)^n = \bigl(\sum_i \binom{m}{i} x^i\bigr)\bigl(\sum_l \binom{n}{l} x^l\bigr)$. The coefficient of $x^k$ in this product collects the pairs $(i, l)$ with $i + l = k$, so it is $\sum_j \binom{m}{j}\binom{n}{k-j}$. The coefficient of $x^k$ in $(1 + x)^{m+n}$ is $\binom{m+n}{k}$. Two equal polynomials have equal coefficients.
2. Both sides count the lattice paths from $(0, 0)$ to $(k, m + n - k)$. Each such path crosses the line $x + y = m$ at one point $(j, m - j)$, after $m$ steps. It gets there in $\binom{m}{j}$ ways and then makes $n$ more steps, $k - j$ of them E, in $\binom{n}{k-j}$ ways. The total number of paths is $\binom{m+n}{k}$.
3. By symmetry $\binom{n}{j} = \binom{n}{n-j}$, so the sum is $\sum_j \binom{m}{j}\binom{n}{n-j} = \binom{m+n}{n} = \binom{m+n}{m}$ by @thm:vandermonde with $k = n$.
:::

::: solution exr:bin-sum-squares
1. Each path from $(0, 0)$ to $(n, n)$ meets the line $x + y = n$ at one point $(j, n - j)$, after $n$ steps. There are $\binom{n}{j}$ paths from $(0, 0)$ to $(j, n - j)$, and $\binom{n}{n - j} = \binom{n}{j}$ paths from there to $(n, n)$. So $\binom{2n}{n} = \sum_j \binom{n}{j}^2$.
2. Let $S = \sum_j j \binom{n}{j}^2$. Replace $j$ by $n - j$: by symmetry $S = \sum_j (n - j)\binom{n}{j}^2$. Add the two forms: $2S = n \sum_j \binom{n}{j}^2 = n \binom{2n}{n}$.
:::

::: solution exr:bin-absorption
1. $\frac{1}{k+1}\binom{n}{k} = \frac{n!}{(k+1)!\,(n-k)!} = \frac{1}{n+1} \cdot \frac{(n+1)!}{(k+1)!\,(n-k)!} = \frac{1}{n+1}\binom{n+1}{k+1}$.
2. Sum part 1 over $k$: $\frac{1}{n+1}\sum_{k=0}^{n}\binom{n+1}{k+1} = \frac{1}{n+1}\bigl(2^{n+1} - \binom{n+1}{0}\bigr) = \frac{2^{n+1} - 1}{n+1}$.
3. $\int_0^1 (1+x)^n \, dx = \frac{2^{n+1} - 1}{n + 1}$, and $\int_0^1 \sum_k \binom{n}{k} x^k \, dx = \sum_k \binom{n}{k}\frac{1}{k+1}$.
:::

::: solution exr:bin-hockey-algebra
1. For $n = k$ both sides are 1. If the identity holds for $n$, then $\sum_{j=k}^{n+1}\binom{j}{k} = \binom{n+1}{k+1} + \binom{n+1}{k} = \binom{n+2}{k+1}$ by Pascal's rule.
2. By symmetry $\binom{n+j}{j} = \binom{n+j}{n}$, so the sum is $\sum_{i=n}^{n+k}\binom{i}{n} = \binom{n+k+1}{n+1} = \binom{n+k+1}{k}$, by the first hockey stick and symmetry. In the triangle it runs down the other diagonal, from $\binom{n}{0}$ at the left edge, and ends above and to the right of $\binom{n+k+1}{k}$; it is the mirror image of the first stick.
3. $j(j+1)(j+2) = 6\binom{j+2}{3}$, so the sum is $6\sum_{i=3}^{n+2}\binom{i}{3} = 6\binom{n+3}{4} = \frac{n(n+1)(n+2)(n+3)}{4}$.
:::

::: solution exr:bin-even-subsets
1. Map an even subset $S$ of $[n]$ to $S \setminus \{n\}$, a subset of $[n-1]$. The inverse takes $T \subseteq [n-1]$ to $T$ if $\lvert T \rvert$ is even and to $T \cup \{n\}$ if it is odd. So there are $2^{n-1}$ even subsets, and their number is $\sum_j \binom{n}{2j}$.
2. Since $i^{2j} = (-1)^j$ and $i^{2j+1} = (-1)^j i$, the real part of $(1 + i)^n = \sum_k \binom{n}{k} i^k$ is $\binom{n}{0} - \binom{n}{2} + \binom{n}{4} - \dots$. Now $(1+i)^2 = 2i$, so $(1+i)^4 = -4$ and $(1+i)^8 = 16$. Check: $1 - 6 + 1 = -4$ and $1 - 28 + 70 - 28 + 1 = 16$.
:::

::: solution exr:bin-chains
1. A maximal chain adds one element at each step. The first step has $n$ choices, the next $n - 1$, and so on, so there are $n!$ chains by the product rule. The chain matches the permutation that lists the elements in the order they are added.
2. A chain through $S$ adds the $k$ elements of $S$ first, in one of $k!$ orders, and then the other $n - k$ elements, in one of $(n-k)!$ orders.
3. Each of the $n!$ chains has exactly one $k$-subset on it. Each of the $\binom{n}{k}$ $k$-subsets lies on $k!\,(n-k)!$ chains. So $n! = \binom{n}{k}\,k!\,(n-k)!$.
:::

::: solution exr:bin-catalan-paths
1. The words are EEENNN, EENENN, EENNEN, ENEENN and ENENEN. @cor:bin-paths-below gives $\frac{1}{4}\binom{6}{3} = 5$.
2. $\frac{5 - 3 + 1}{6}\binom{8}{3} = \frac{3}{6} \cdot 56 = 28$.
3. $\binom{2n}{n+1} = \frac{n}{n+1}\binom{2n}{n}$ by @prop:bin-unimodal with $k = n$, so $\binom{2n}{n} - \binom{2n}{n+1} = \frac{1}{n+1}\binom{2n}{n}$. A difference of integers is an integer.
:::

::: solution exr:bin-odd-entries
1. $13 = 1101$ in binary, so $k$ may use the places of value 8, 4 and 1: $k \in \{0, 1, 4, 5, 8, 9, 12, 13\}$, eight values, $2^3$.
2. By @cor:bin-odd-entries, all $n + 1$ entries are odd exactly when $2^{s(n)} = n + 1$. Let $n \ge 1$ have $b$ binary digits, so that $2^{b-1} \le n < 2^b$ and $s(n) \le b$. If $2^{s(n)} = n + 1 > 2^{b-1}$, then $s(n) = b$: all digits are 1, and $n = 2^b - 1$. Conversely $n = 2^b - 1$ has $s(n) = b$ and $2^b = n + 1$. The case $n = 0 = 2^0 - 1$ holds too.
3. By induction on $j$, with part 3 of @prop:pascal-mod-2: rows $2^j$ to $2^{j+1} - 1$ hold two copies of rows 0 to $2^j - 1$, so the count triples from $3^j$ to $3^{j+1}$. These rows hold $2^j(2^j + 1)/2$ entries in all, so the share of odd entries is $2 \cdot 3^j / (2^j (2^j + 1))$, which is less than $2 (3/4)^j$ and tends to 0.
:::

::: solution exr:bin-pascal-image
The function `Art` of `examples/D1/binomial` prints the triangle with `#` and `.`, and its test prints rows 0 to 7 modulo 2.

1. The picture for $p = 2$ is @fig:sierpinski-pascal.
2. For $p = 3$, rows 0 to 8 hold six copies of rows 0 to 2 in three levels: one copy on top, two below it, three at the bottom, with empty triangles between. Rows 0 to 26 hold six copies of rows 0 to 8 in the same layout, and so on. By Lucas's theorem, $\binom{n}{k} \not\equiv 0$ exactly when each base 3 digit of $k$ is at most that of $n$. Rows $3^j a + r$ with $a \in \{0, 1, 2\}$ and $r < 3^j$ get the factor $\binom{a}{b}$ for the leading digit, so they repeat the top $3^j$ rows $a + 1$ times.
3. The counts are 6, 36, 216, 1296, so the formula is $6^j$. Proof: by Lucas's theorem the pairs $(n, k)$ with $n < 3^j$ and $\binom{n}{k} \not\equiv 0$ are those whose digits satisfy $k_i \le n_i$ at each of the $j$ places. Each place has $1 + 2 + 3 = 6$ pairs $(n_i, k_i)$ with $k_i \le n_i \le 2$, and the places are free, so there are $6^j$ such pairs.
:::

::: solution exr:bin-lean
```lean
import Mathlib

open Finset

theorem vandermonde (m n k : ℕ) :
    (m + n).choose k = ∑ ij ∈ antidiagonal k, m.choose ij.1 * n.choose ij.2 :=
  Nat.add_choose_eq m n k

theorem four_pow_le (n : ℕ) (hn : 0 < n) : 4 ^ n ≤ 2 * n * (2 * n).choose n := by
  rw [← Nat.centralBinom_eq_two_mul_choose]
  exact Nat.four_pow_le_two_mul_self_mul_centralBinom n hn
```
3. The bound of part 2 says $\binom{2n}{n} \ge 4^n/(2n)$. Since $2n < 2n + 1$, this is stronger than $4^n/(2n + 1)$. The bound of @exr:bin-central-sharp is stronger still.
:::

::: solution exr:bin-ballot
1. After $i$ votes the path is at $(x, y)$, with $x$ votes for $A$ and $y$ for $B$. $A$ is never behind when $y \le x$ at each point, that is, $y < x + 1$, and since the coordinates are integers this means that no point lies on or above $y = x + 1$. A path that goes above the line must touch it, since $y - x$ changes by 1 at each step.
2. The points $(0, 0)$ and $(a, b)$ are below $y = x + 1$, since $b \le a$. The mirror image of $(0, 0)$ is $(-1, 1)$. By @thm:reflection-principle and @eq:bin-paths-count the paths that touch the line number $\binom{a+b}{a+1}$, so the good paths number $\binom{a+b}{a} - \binom{a+b}{a+1} = \bigl(1 - \frac{b}{a+1}\bigr)\binom{a+b}{a} = \frac{a - b + 1}{a+1}\binom{a+b}{a}$.
3. An order in which $A$ is strictly ahead begins with a vote for $A$. Remove it. After $i$ more votes $A$ had $x + 1 > y$ of them in the old count, where $x$ and $y$ are the votes in the new count; that is, $x \ge y$. So the rest is an order of $a - 1$ and $b$ votes in which $A$ is never behind, and the map is a bijection. By part 2 with $a - 1 \ge b$, the number is $\frac{a - b}{a}\binom{a+b-1}{a-1} = \frac{a - b}{a} \cdot \frac{a}{a+b}\binom{a+b}{a} = \frac{a-b}{a+b}\binom{a+b}{a}$.
4. $\frac{6 - 4 + 1}{7} = \frac{3}{7}$, so 90 of the 210 orders.
:::

::: solution exr:bin-central-sharp
1. $P_n^2 = \prod_k \frac{(2k-1)^2}{(2k)^2} < \prod_k \frac{(2k-1)^2}{(2k-1)(2k+1)} = \prod_k \frac{2k-1}{2k+1} = \frac{1}{3} \cdot \frac{3}{5} \cdots \frac{2n-1}{2n+1} = \frac{1}{2n+1}$.
2. $P_n^2 = \frac14 \prod_{k=2}^{n} \frac{(2k-1)^2}{(2k)^2} \ge \frac14 \prod_{k=2}^{n} \frac{(2k-2)\,2k}{(2k)^2} = \frac14 \prod_{k=2}^{n} \frac{2k-2}{2k} = \frac14 \cdot \frac{2}{2n} = \frac{1}{4n}$, where the product telescopes. For $n = 1$ there is equality.
3. Take square roots and multiply by $4^n$. For $n = 10$: $165\,794 \le 184\,756 \le 228\,818$.
4. The chance is $P_n \le 1/\sqrt{2n+1}$, which tends to 0. Also $P_n \ge 1/(2\sqrt{n})$, and $\frac{1/(2\sqrt{n})}{1/n^{0.6}} = n^{0.1}/2$ grows without bound, so $P_n$ is eventually larger than $1/n^{0.6}$.
:::

::: solution exr:bin-primes-product
1. Each prime $p$ with $m + 1 < p \le 2m + 1$ divides $(2m+1)!$ but none of the factors of $m!$ or $(m+1)!$, so as in Section 4 it divides $\binom{2m+1}{m} = \frac{(2m+1)!}{m!\,(m+1)!}$. Then the product of these different primes divides it too (F1 Chapter 9).
2. $\binom{2m+1}{m} = \binom{2m+1}{m+1}$, and both are terms of row $2m + 1$, whose sum is $2^{2m+1}$. So $2\binom{2m+1}{m} \le 2^{2m+1}$.
3. For $x = 1$ and $x = 2$: $1 < 4$ and $2 < 16$. For even $x \ge 4$, $x$ is not prime, so $\Pi(x) = \Pi(x - 1) < 4^{x-1} < 4^x$. For odd $x = 2m + 1 \ge 3$, the primes up to $x$ are those up to $m + 1$ and those in $(m + 1, 2m + 1]$. So $\Pi(x) \le \Pi(m+1)\binom{2m+1}{m} < 4^{m+1} \cdot 4^m = 4^x$, by the induction hypothesis for $m + 1 < x$.
4. Let $N$ be the number of primes in $(x/2, x]$. Each is larger than $x/2$, and their product is at most $\Pi(x) < 4^x$. So $(x/2)^N < 4^x$, that is, $N \log_2(x/2) < 2x$.
:::

::: solution exr:bin-lucas
1. Write $n = \sum_i n_i p^i$. Then $(1 + x)^n = \prod_i \bigl((1+x)^{p^i}\bigr)^{n_i}$, and by @prop:bin-prime-row each $(1+x)^{p^i}$ is congruent to $1 + x^{p^i}$. Products keep congruences.
2. By @prop:bin-expansion, $(1 + x^{p^i})^{n_i} = \sum_{c_i=0}^{n_i}\binom{n_i}{c_i} x^{c_i p^i}$. Multiplying out the product over $i$ picks one term $c_i$ from each factor, and gives $\prod_i \binom{n_i}{c_i} x^{c_i p^i}$.
3. The term of $(c_0, \dots, c_r)$ is a multiple of $x^e$ with $e = \sum_i c_i p^i$. Since $0 \le c_i \le p - 1$, the $c_i$ are the base $p$ digits of $e$. Two numbers with different base $p$ digits are different, by the uniqueness of the base $p$ form.
4. By part 3, the coefficient of $x^k$ on the right comes from at most one choice, the one with $c_i = k_i$ for all $i$. That choice exists when $k_i \le n_i$ for all $i$, and its coefficient is $\prod_i \binom{n_i}{k_i}$. On the left the coefficient is $\binom{n}{k}$, so the two are congruent modulo $p$. If some $k_i > n_i$, no term gives $x^k$, so $\binom{n}{k} \equiv 0$; this agrees with the formula, since $\binom{n_i}{k_i} = 0$.
5. The base $p$ digits of $pn$ are 0 followed by the digits of $n$, and the same holds for $pk$. Lucas's theorem gives $\binom{pn}{pk} \equiv \binom{0}{0}\prod_i\binom{n_i}{k_i} \equiv \binom{n}{k} \pmod{p}$.
:::
