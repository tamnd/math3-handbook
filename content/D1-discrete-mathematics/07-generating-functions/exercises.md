---
title: Exercises
---

::: exercise exr:gf-simple-series {level=1}
Write the ordinary generating function of each sequence $(a_n)_{n \ge 0}$ as a fraction of polynomials.

1. $1, 0, 1, 0, 1, 0, \dots$
2. $a_n = 3^n$.
3. $a_n = n + 2$.
4. $0, 0, 1, 1, 1, \dots$
5. $a_n = (-1)^n (n + 1)$.
:::

::: exercise exr:gf-read-coefficients {level=1}
Find the coefficient of $x^n$ in each series, for each $n \ge 0$.

1. $\frac{1}{1 - 5x}$.
2. $\frac{x^3}{(1 - x)^2}$.
3. $\frac{(1 + x)^2}{1 - x}$.
4. $\frac{1}{1 - x^3}$.
:::

::: exercise exr:gf-small-catalan {level=1}
1. Compute $C_5$, $C_6$ and $C_7$ from $C_0, \dots, C_4$ by the rule @eq:gf-catalan-rule.
2. Draw the two binary trees with two nodes, and find their Dyck paths by the map $w$ of Section 4.
3. Draw the five triangulations of a convex pentagon.
:::

::: exercise exr:gf-small-partitions {level=1}
1. List the 11 partitions of 6.
2. Mark the partitions of 6 into distinct parts and those into odd parts, and check @thm:odd-equals-distinct for $n = 6$.
3. How many partitions of 8 have all parts equal to 1 or 2? Check your answer with the formula of Section 3.
:::

::: exercise exr:gf-solve-recurrences {level=2}
Solve each recurrence with generating functions and partial fractions.

1. $a_n = 5a_{n-1} - 6a_{n-2}$ for $n \ge 2$, with $a_0 = 0$ and $a_1 = 1$.
2. $a_n = 6a_{n-1} - 9a_{n-2}$ for $n \ge 2$, with $a_0 = 1$ and $a_1 = 6$.
3. $a_n = a_{n-1} + 2^n$ for $n \ge 1$, with $a_0 = 1$.
:::

::: exercise exr:gf-change {level=2}
1. Write the generating function for the number $c_n$ of ways to pay $n$ cents with coins of 2 and 3 cents.
2. Compute $c_0, \dots, c_{12}$ from the product of the two series.
3. Show that $c_n$ is the number of integers $e$ with $0 \le e \le n/3$ and $n - 3e$ even.
4. In how many ways can you pay 20 cents with coins of 1, 5 and 10 cents?
:::

::: exercise exr:gf-sum-of-squares {level=2}
For a series $A(x)$, the series $x A'(x)$ has the coefficients $n a_n$.

1. Use this twice, starting from $\frac{1}{1 - x}$, to show that $\sum_{n \ge 0} n^2 x^n = \frac{x(1 + x)}{(1 - x)^3}$.
2. Divide by $1 - x$ and use @eq:gf-negative-powers to show that $1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$.
:::

::: exercise exr:gf-egf-basics {level=2}
1. Find the exponential generating functions of the sequences $2^n$, $n$ and $(n + 1)!$.
2. Let $w_n$ be the number of words of length $n$ over the alphabet $\{a, b, c\}$ with an even number of letters $a$. Explain why the exponential generating function of $(w_n)$ is $\frac{E(x) + E(-x)}{2} \cdot E(2x)$, and deduce $w_n = \frac{3^n + 1}{2}$.
:::

::: exercise exr:gf-partitions-compute {level=2 compute=true}
Write a program that computes $p(0), \dots, p(1000)$ with big integers in two ways: by @alg:partition-numbers, and by the pentagonal recurrence
$$ p(n) = \sum_{j \ge 1} (-1)^{j+1} \Bigl( p\bigl(n - \tfrac{j(3j - 1)}{2}\bigr) + p\bigl(n - \tfrac{j(3j + 1)}{2}\bigr) \Bigr) , $$
where $p(m) = 0$ for $m < 0$. @exr:gf-pentagonal proves this recurrence.

1. Check that the two ways agree, and compare their run times.
2. Find the least $n$ for which $p(n)$ does not fit into a signed 64-bit integer.
3. Ramanujan observed that $p(5k + 4)$ is divisible by 5. Check this for $5k + 4 \le 1000$.
4. Compute the number of partitions of 100 into distinct parts, with the factors of @eq:gf-distinct-product.
:::

::: exercise exr:gf-catalan-lean {level=2 lean=true}
In Mathlib, `catalan : ℕ → ℕ` is defined by the rule @eq:gf-catalan-rule, which is the theorem `catalan_succ`. The theorem `catalan_eq_centralBinom_div` says `catalan n = n.centralBinom / (n + 1)` for each `n : ℕ`, where `Nat.centralBinom n` is $\binom{2n}{n}$ and `/` is the division of natural numbers.

1. State @thm:catalan-formula for all $n$ in Lean, and prove it from `catalan_eq_centralBinom_div`.
2. Prove `catalan 4 = 14`.
3. The division in `/` rounds down. Use `succ_mul_catalan_eq_centralBinom`, which says `(n + 1) * catalan n = n.centralBinom`, to explain why the rounding does not matter here.
:::

::: lean exr:gf-catalan-lean
:::

::: exercise exr:gf-catalan-binomial {level=2}
(Link to N1, optional.) Section 7 writes $C_n = -\frac12 \binom{1/2}{n+1} (-4)^{n+1}$ with the coefficient of the binomial series (@def:ps-binomial-series). Compute $\binom{1/2}{m}$ for $m \ge 1$ as a fraction of factorials, and show that the formula gives $\frac{1}{n+1}\binom{2n}{n}$.
:::

::: exercise exr:gf-central-binomial {level=3}
Let $B(x) = \sum_{n \ge 0} \binom{2n}{n} x^n$.

1. Show that $(1 - 4x) B'(x) = 2 B(x)$.
2. Show that the derivative of $(1 - 4x) B(x)^2$ is 0, and deduce that $B(x)^2 = \frac{1}{1 - 4x}$.
3. Deduce that $\sum_{k=0}^{n} \binom{2k}{k} \binom{2n - 2k}{n - k} = 4^n$ for each $n \ge 0$.
:::

::: exercise exr:gf-motzkin {level=3}
A Motzkin path of length $n$ goes from $(0, 0)$ to $(n, 0)$ with steps $(1, 1)$, $(1, -1)$ and $(1, 0)$ and never goes below the axis. Let $M_n$ be their number, with $M_0 = 1$, and $M(x) = \sum M_n x^n$.

1. Cut a path at its first step to show that $M(x) = 1 + x M(x) + x^2 M(x)^2$.
2. Let $D(x) = 1 - x - 2x^2 M(x)$. Show that $D(x)^2 = 1 - 2x - 3x^2$.
3. Follow the proof of @thm:catalan-formula to show that $(n + 2) M_n = (2n + 1) M_{n-1} + 3(n - 1) M_{n-2}$ for $n \ge 2$, and compute $M_0, \dots, M_6$.
:::

::: exercise exr:gf-glaisher-three {level=3}
Let $n \ge 0$. Show that the partitions of $n$ with no part divisible by 3 are as many as the partitions of $n$ in which no part occurs three or more times.

1. Prove it with generating functions, from $1 + x^k + x^{2k} = \frac{1 - x^{3k}}{1 - x^k}$.
2. Prove it with a bijection in the style of Glaisher's proof.
3. List both kinds of partitions for $n = 6$.
:::

::: exercise exr:gf-involutions {level=3}
An involution of $[n]$ is a permutation $\sigma$ with $\sigma(\sigma(i)) = i$ for each $i$. Let $t_n$ be their number, with $t_0 = 1$, and let $\hat{T}(x)$ be the exponential generating function of $(t_n)$.

1. Look at the image of $n$ to show that $t_n = t_{n-1} + (n - 1) t_{n-2}$ for $n \ge 2$.
2. Deduce that $\hat{T}'(x) = (1 + x) \hat{T}(x)$.
3. Let $G(x) = E(x) \cdot \sum_{k \ge 0} \frac{x^{2k}}{2^k k!}$. Show that $G'(x) = (1 + x) G(x)$, and deduce $\hat{T}(x) = G(x)$.
4. Deduce $t_n = \sum_{k} \frac{n!}{k! \, 2^k (n - 2k)!}$, and explain this sum by counting the involutions with $k$ pairs.
:::

::: exercise exr:gf-sicherman {level=3}
Find two dice with six faces each, other than two ordinary dice, such that each sum from 2 to 12 comes up in as many ways as with two ordinary dice (@ex:gf-dice). Each face shows a positive integer. Use the factorization $x + x^2 + \dots + x^6 = x (1 + x)(1 + x + x^2)(1 - x + x^2)$.
:::

::: exercise exr:gf-bell-egf {level=3}
Let $B_n$ be the number of partitions of $[n]$ into nonempty blocks, with $B_0 = 1$, and let $\hat{B}(x)$ be its exponential generating function.

1. Use @eq:gf-stirling-egf to show that $\hat{B}(x) = \sum_{k \ge 0} \frac{(E(x) - 1)^k}{k!}$.
2. Show that $\hat{B}'(x) = E(x) \hat{B}(x)$.
3. Deduce $B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k$, and compute $B_0, \dots, B_6$. Give a counting proof of this rule as well.
:::

::: exercise exr:gf-partition-radius {level=3}
(Link to N1, optional.) This exercise shows that the series @eq:gf-euler-product has the radius of convergence 1.

1. Let $0 < x < 1$ and $K \ge n$. Show that $p(n) x^n \le \prod_{k=1}^{K} \frac{1}{1 - x^k}$, where the right side is now a number.
2. Show that $-\ln(1 - t) \le \frac{t}{1 - t}$ for $0 \le t < 1$.
3. Deduce that $p(n) \le x^{-n} \exp\bigl( \frac{x}{(1 - x)^2} \bigr)$ for each $0 < x < 1$.
4. Deduce that $\limsup p(n)^{1/n} \le 1$, and that the radius is 1.
:::

::: exercise exr:gf-pentagonal {level=4 source=franklin1881}
This exercise proves Euler's pentagonal number theorem with the bijection of F. Franklin [@franklin1881]:
$$ \prod_{k \ge 1} (1 - x^k) = 1 + \sum_{j \ge 1} (-1)^j \bigl( x^{j(3j-1)/2} + x^{j(3j+1)/2} \bigr) = 1 - x - x^2 + x^5 + x^7 - x^{12} - x^{15} + \dots . $$

1. Show that the coefficient of $x^n$ on the left is $q_e(n) - q_o(n)$, where $q_e(n)$ and $q_o(n)$ count the partitions of $n$ into an even and an odd number of distinct parts.
2. Let $\lambda$ be a partition into distinct parts. Let $s$ be its smallest part, and let $\sigma$ be the largest $r$ such that $\lambda_1, \dots, \lambda_r$ are $\lambda_1, \lambda_1 - 1, \dots, \lambda_1 - r + 1$. If $s \le \sigma$, remove the smallest part and add 1 to each of the $s$ largest parts. If $s > \sigma$, subtract 1 from each of the $\sigma$ largest parts and add a new smallest part $\sigma$. Show that this map changes the number of parts by one and is its own inverse, except for some $\lambda$ where it fails.
3. Show that the map fails only when $n = \frac{j(3j - 1)}{2}$ or $n = \frac{j(3j + 1)}{2}$, for one partition, with $j$ parts. Deduce the theorem.
4. Multiply the theorem by @eq:gf-euler-product to prove the pentagonal recurrence of @exr:gf-partitions-compute.
:::

## Talk about it

- In this chapter $x$ is a symbol and never a number, except in Section 7. Discuss what would go wrong in the proofs of Sections 4 and 5 if $x$ had to be a number.
- Two proofs of @thm:odd-equals-distinct are in Section 5. Which one explains more to you, and which one would be easier to find for a new identity?
- Three families in Section 4 obey the same rule as the binary trees. Find a fourth family with a partner, and find the cut that gives the rule.
- When do you choose an ordinary generating function and when an exponential one? Test your rule on the words of @exr:gf-egf-basics and on the change of @exr:gf-change.
- The partition numbers grow faster than each power of $n$ and slower than each $c^n$ with $c > 1$. Discuss what such growth means for a program that lists all partitions of $n$.
