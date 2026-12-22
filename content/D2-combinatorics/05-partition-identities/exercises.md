---
title: Exercises
---

::: exercise exr:ptid-partitions-of-seven {level=1}
1. List the partitions of 7 into distinct parts and the partitions of 7 into odd parts.
2. Apply Glaisher's map $G_2$ and Sylvester's map to each partition into odd parts. Do the two maps agree on any of them?
3. For each image of Sylvester's map, count the runs, and compare with the number of different parts.
:::

::: exercise exr:ptid-small-numbers {level=1 compute=true}
1. Compute $p(n)$ for $n \le 15$ by @eq:ptid-euler-recurrence, starting from $p(0) = 1$.
2. Run `Numbers` of `examples/D2/partitions` with $n = 15$ and compare.
3. How many additions and subtractions did part 1 need? Compare with the number for @alg:partition-numbers.
:::

::: exercise exr:ptid-durfee-small {level=1}
1. Find the Durfee squares of $5 + 5 + 2$, $4 + 4 + 4 + 4$, $7 + 1 + 1 + 1$ and $3 + 3 + 2 + 1$.
2. Use the proof of @thm:ptid-durfee to count the partitions of 9 whose Durfee square has side 2.
:::

::: exercise exr:ptid-at-most-k {level=2 lean=true}
Let $p_{\le k}(n)$ be the number of partitions of $n$ into at most $k$ parts.

1. Prove $p_{\le 2}(n) = \lfloor n/2 \rfloor + 1$.
2. Compute $p_{\le 3}(n)$ for $n \le 12$ from @eq:ptid-at-most-k-parts.
3. Check that $p_{\le 3}(n)$ is the integer nearest to $(n + 3)^2/12$ for $n \le 12$.
:::

::: lean exr:ptid-at-most-k
:::

::: exercise exr:ptid-twice {level=2}
1. Prove that the partitions of $n$ in which no part occurs more than twice are as many as the partitions of $n$ with no part divisible by 3.
2. List both kinds for $n = 6$, and apply $G_3$ of @thm:ptid-glaisher to each partition with no part divisible by 3.
3. Find the generating function of the partitions in which no part occurs more than twice, as a product of factors $1 + q^j + q^{2j}$ and as a quotient of $q$-Pochhammer symbols.
:::

::: exercise exr:ptid-franklin-twelve {level=2 compute=true}
1. List the 15 partitions of 12 into distinct parts.
2. Apply Franklin's involution $\varphi$ to each, and pair them. Which partition is fixed?
3. Check the result with `Franklin` of `examples/D2/partitions`, and with the coefficient of $q^{12}$ in @eq:ptid-pentagonal.
:::

::: exercise exr:ptid-sigma-small {level=2 compute=true}
1. Compute $\sigma(n)$ for $n \le 10$ by @eq:ptid-sigma-recurrence.
2. Check each value by listing the divisors.
3. Write a program that computes $\sigma(n)$ for $n \le 1000$ by the recurrence, and compare it with the sums of divisors.
:::

::: exercise exr:ptid-pentagonal-dots {level=2}
1. Prove that $n$ is a generalized pentagonal number exactly when $24n + 1$ is the square of an integer prime to 6.
2. Use part 1 to decide whether 70, 80 and 100 are generalized pentagonal numbers.
3. Count the dots of @fig:ptid-pentagonal-numbers layer by layer, and prove that the pentagon with index $k$ adds $3k - 2$ dots.
:::

::: exercise exr:ptid-franklin-full {level=3 lean=true}
Complete the proof of @prop:ptid-franklin-involution. Let $\lambda$ have distinct parts, with $s > t$, and not $t = r$ and $s = t + 1$. Let $\mu$ be the result of move B.

1. Show that $\mu$ has distinct parts, that its base is $t$ and that its slope is at least $t$.
2. Show that move A applies to $\mu$ and gives $\lambda$ back.
3. Conclude that $\varphi$ is an involution, and prove @thm:ptid-pentagonal from it.
:::

::: exercise exr:ptid-gauss {level=3 lean=true}
1. Derive both identities of @cor:ptid-gauss-identities from @thm:ptid-triple-product, checking each step of the proof.
2. Read the first identity as a statement on partitions: the coefficient of $q^n$ in $(q; q)_\infty / (-q; q)_\infty$ is a signed count of pairs of partitions. Describe the pairs and the signs.
3. Put $x = q$ in @eq:ptid-triple-product, and show that the result is the second identity of @eq:ptid-gauss with $q^2$ in place of $q$.
:::

::: exercise exr:ptid-sylvester-bijection {level=3}
Let $d_1 > d_2 > \dots > d_r \ge 1$ be a partition into distinct parts.

1. Build a partition $\lambda$ into odd parts with $S(\lambda) = d$, by induction on $r$, without the count of @thm:odd-equals-distinct. Use the formulas in the proof of @thm:ptid-sylvester, and check that they give odd parts in decreasing order.
2. Deduce a second proof of @thm:odd-equals-distinct.
3. Find all partitions into odd parts whose image under $S$ has one run.
:::

::: exercise exr:ptid-self-conjugate {level=3}
A partition is self-conjugate when $\lambda' = \lambda$ (@ex:ptn-self-conjugate).

1. Cut a self-conjugate partition at its Durfee square of side $d$, and prove that the self-conjugate partitions have the series $\sum_{d \ge 0} q^{d^2} / (q^2; q^2)_d$.
2. Use the bijection of @exr:ptn-self-conjugate to prove that the same series is $(-q; q^2)_\infty$.
3. Count the self-conjugate partitions of $n$ for $n \le 12$.
:::

::: exercise exr:ptid-durfee-rectangle {level=3}
Let $k \ge 0$. The Durfee rectangle of a partition $\lambda$ is the largest rectangle of $b$ rows and $b + k$ columns in the upper left corner of its diagram.

1. Prove @eq:ptid-durfee-rectangle by cutting each partition at its Durfee rectangle, as in the proof of @thm:ptid-durfee.
2. Compare the cut with Wright's map for the same $k$, and show that they give the same $b$.
3. Check @eq:ptid-durfee-rectangle for $k = 1$ up to $q^{10}$.
:::

::: exercise exr:ptid-no-part-one {level=4 source=franklin1881}
Franklin's note proves @thm:ptid-pentagonal with the moves of @sec:ptid-pentagonal [@franklin1881].

1. Let $c_n$ be the number of partitions of $n$ into an even number of distinct parts, all at least 2, minus the number into an odd number of such parts. Prove that $\sum_n c_n q^n = (q; q)_\infty / (1 - q)$.
2. Deduce that $c_n = (-1)^k$ when $k(3k + 1)/2 \le n < (k + 1)(3k + 2)/2$ for some $k \ge 0$, and $c_n = 0$ for the other $n$.
3. Franklin's involution does not map these partitions to themselves. Find the partitions with distinct parts, all at least 2, that $\varphi$ sends to a partition with a part 1.
:::

::: exercise exr:ptid-wright-proof {level=4 source=wright1965}
Wright's paper gives the bijection of @lem:ptid-wright in one page [@wright1965].

1. Prove that the inverse map in the proof of @lem:ptid-wright gives sets $A$ and $B$ of the right sizes, and that the two maps undo each other.
2. For $k = 0$, show that the pair $(A, B)$ is the pair of rows of the Frobenius notation. Let $d$ be the side of the Durfee square and $i \le d$. Show that $B_i$ is the number of cells to the right of the cell $(i, i)$ in its row, and $A_i - 1$ is the number of cells below it in its column.
3. Check both sides of @eq:ptid-triple-wright at $x = -1$.
:::

::: exercise exr:ptid-sudler {level=4 source=sudler1966}
Sudler gave two more proofs of the triple product by counting partitions [@sudler1966].

1. Expand the product $\prod_{n \ge 1} (1 + x q^{2n-1})(1 + x^{-1} q^{2n-1})$ as a sum over pairs $(A, B)$ of sets of odd numbers, and find the weight of each pair.
2. Prove @eq:ptid-triple-product directly. Find a bijection from the pairs with $|A| - |B| = k$ to the partitions $\mu$ into even parts, such that $\Sigma A + \Sigma B = |\mu| + k^2$.
3. Compare your map with one of Sudler's.
:::

::: exercise exr:ptid-rogers {level=4 compute=true source=rogers1893}
Rogers proved the identities of @thm:ptid-rogers-ramanujan in 1893 [@rogers1893]. Let $F(x) = \sum_{k \ge 0} x^k q^{k^2} / (q)_k$, so that the left sides are $F(1)$ and $F(q)$.

1. Prove $F(x) - F(xq) = x q F(x q^2)$.
2. Deduce $F(1) - F(q) = q F(q^2)$, and read it as a statement about partitions whose parts differ by at least 2.
3. Run `RogersRamanujan` of `examples/D2/partitions` with $N = 200$, and extend the check to $N = 500$ with integers of 64 bits. Do they suffice?
:::

::: exercise exr:ptid-macmahon-mod-six {level=4 compute=true source=pak2006}
1. Prove that the partitions of $n$ in which no part occurs exactly once are as many as the partitions of $n$ into parts not congruent to $\pm 1$ modulo 6.
2. Check part 1 by machine for $n \le 30$.
3. Find a bijection between the two classes. The survey [@pak2006] describes many bijections of this kind and the methods behind them.
:::
