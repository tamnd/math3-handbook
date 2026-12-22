---
title: Exercises
---

::: exercise exr:ptn-small-stirling {level=1}
1. List the 7 partitions of $[4]$ into two blocks and the 6 partitions into three blocks, as words with bars. Compare with @fig:ptn-set-partitions.
2. Compute row 8 of @fig:ptn-stirling-triangle, and check that its sum is $B_8 = 4140$.
:::

::: exercise exr:ptn-small-bell {level=1}
1. Compute row 7 of the Bell triangle and read off $B_7$ and $B_8$.
2. Compute $B_6$ from @eq:ptn-bell-rule and $B_0, \dots, B_5$.
3. How many rhyme schemes does a poem of five lines have? How many of them use exactly two rhymes?
:::

::: exercise exr:ptn-cycle-notation {level=1}
1. Write the permutations $2\,3\,1\,5\,4$ and $6\,5\,4\,3\,2\,1$ in cycles, in the standard form.
2. Write the permutation $(1\,5\,2)(3\,6)(4)$ of $[6]$ as a word.
3. For the $\sigma$ of @fig:ptn-cycles, write $\sigma^{-1}$ and $\sigma^2$ as words and in cycles.
:::

::: exercise exr:ptn-conjugates {level=1}
1. Find the conjugates of $6 + 4 + 1$, $3 + 3 + 3$ and $5 + 1 + 1 + 1 + 1$.
2. Find all self-conjugate partitions of 6 and of 9.
:::

::: exercise exr:ptn-falling-powers {level=2}
1. Write $x^4$ as a sum of falling factorials with @eq:ptn-powers.
2. Use @thm:hockey-stick to find $\sum_{j=0}^{m-1} j^4$ as a sum of falling factorials of $m$. Check the result for $m = 4$.
3. Prove @eq:ptn-powers again by induction on $n$, from @eq:ptn-second-rule and $x \cdot x^{\underline{k}} = x^{\underline{k+1}} + k \, x^{\underline{k}}$.
:::

::: exercise exr:ptn-one-cycle {level=2}
1. Show that $c(n, 1) = (n - 1)!$ for $n \ge 1$ in two ways: by @eq:ptn-first-rule, and by counting the ways to write one cycle of length $n$ in the standard form.
2. Show that $c(n, n - 1) = \binom{n}{2}$ and $S(n, n - 1) = \binom{n}{2}$ for $n \ge 1$, by counting.
3. Show that $c(n, n - 2) = 2\binom{n}{3} + 3\binom{n}{4}$ for $n \ge 2$.
:::

::: exercise exr:ptn-second-column {level=2}
1. Prove $S(n, 2) = 2^{n-1} - 1$ for $n \ge 1$ by induction with @eq:ptn-second-rule.
2. Prove $c(n, 2) = (n - 1)! \bigl( 1 + \frac12 + \dots + \frac{1}{n-1} \bigr)$ for $n \ge 2$. Divide @eq:ptn-first-rule by $(n - 1)!$.
3. Check both formulas against the tables for $n = 5$.
:::

::: exercise exr:ptn-parts-small {level=2}
1. Prove that $p_{n-1}(n) = 1$ for $n \ge 2$ and $p_{n-2}(n) = 2$ for $n \ge 4$.
2. Prove that $p_{n-m}(n) = p(m)$ when $n \ge 2m$. Remove one cell from each row of the diagram.
3. Use @eq:ptn-parts-rule to compute $p_3(n)$ for $n \le 12$, and compare with the integer nearest to $n^2/12$.
:::

::: exercise exr:ptn-no-singletons {level=2}
Let $N_n$ be the number of partitions of $[n]$ with no block of one element, with $N_0 = 1$.

1. Compute $N_n$ for $n \le 5$ by listing the block sizes. A poem has five lines, each of which rhymes with at least one other line. How many rhyme schemes can it have?
2. Show that $B_n = \sum_{j=0}^{n} \binom{n}{j} N_{n-j}$. Choose the blocks of one element first.
:::

::: exercise exr:ptn-compute {level=2 compute=true}
Use the package `examples/D1/stirling`, or write your own program with big integers.

1. Print the triangles of $S(n, k)$ and $c(n, k)$ for $n \le 10$. Check that the row sums are $B_n$ and $n!$.
2. Find the least $n$ with $B_n \ge 2^{64}$, and the least $n$ with $c(n, 2) \ge 2^{64}$.
3. Compute $B_n$ modulo 2 and modulo 3 for $n \le 100$. Find the smallest period of each sequence.
:::

::: exercise exr:ptn-lean {level=2 lean=true}
In Mathlib a permutation of a finite type `α` is `σ : Equiv.Perm α`, and `σ.cycleType : Multiset ℕ` is the multiset of the lengths of the cycles of `σ` of length at least 2. Mathlib leaves out the fixed points. The numbers $S(n, k)$ and $c(n, k)$ are `Nat.stirlingSecond n k` and `Nat.stirlingFirst n k`.

1. The theorem `Equiv.Perm.card_fixedPoints` says `Fintype.card (Function.fixedPoints σ) = Fintype.card α - σ.cycleType.sum`. Explain how to get the cycle type of this chapter from `σ.cycleType` and `Fintype.card α`. Do it for the $\sigma$ of @fig:ptn-cycles.
2. Prove `(1 : Equiv.Perm (Fin 5)).cycleType = 0` with `Equiv.Perm.cycleType_one`, and say what it means.
3. State @thm:stirling-second-recurrence in Lean with `Nat.stirlingSecond_succ_succ`, and prove `Nat.stirlingSecond 6 3 = 90` and `Nat.stirlingFirst 5 2 = 50`.
4. The theorem `Equiv.Perm.isConj_iff_cycleType_eq` says that $\sigma$ and $\tau$ have the same cycle type exactly when $\tau = \pi \sigma \pi^{-1}$ for some permutation $\pi$. Prove one direction on paper: if $\tau = \pi \sigma \pi^{-1}$ and $(a_1 \; \cdots \; a_\ell)$ is a cycle of $\sigma$, then $(\pi(a_1) \; \cdots \; \pi(a_\ell))$ is a cycle of $\tau$.
:::

::: lean exr:ptn-lean
:::

::: exercise exr:ptn-stirling-binomial {level=3}
1. Prove $S(n + 1, k + 1) = \sum_{j=0}^{n} \binom{n}{j} S(j, k)$ by counting. Look at the block of $n + 1$.
2. Prove $c(n + 1, k + 1) = \sum_{j=0}^{n} \binom{n}{j} (n - j)! \, c(j, k)$ in the same way.
3. Sum the first identity over $k$ and compare with @eq:ptn-bell-rule.
:::

::: exercise exr:ptn-at-most {level=3}
1. Give a bijection between the partitions of $n$ into exactly $k$ parts and the partitions of $n - k$ into at most $k$ parts.
2. Deduce @eq:ptn-parts-series again from this bijection, part 3 of @thm:conjugate-partition and @eq:gf-partitions-at-most.
3. Prove that the partitions of $n$ into $k$ distinct parts are as many as the partitions of $n - \binom{k}{2}$ into $k$ parts.
:::

::: exercise exr:ptn-self-conjugate {level=3}
Prove that the self-conjugate partitions of $n$ are as many as the partitions of $n$ into distinct odd parts. Use the hooks of @ex:ptn-self-conjugate: the hook of the cell $(i, i)$ of a symmetric diagram is the set of cells $(i, j)$ with $j \ge i$ and $(j, i)$ with $j \ge i$. Check the result for $n = 8$ and $n = 12$.
:::

::: exercise exr:ptn-cycle-types {level=3}
Let $m_1, m_2, \dots, m_n \ge 0$ with $\sum_i i \, m_i = n$.

1. Prove that the permutations of $[n]$ with $m_i$ cycles of length $i$ for each $i$ number
$$ \frac{n!}{\prod_{i} i^{m_i} \, m_i!} . $$
Write the cycles in a fixed pattern of brackets and fill in a word of length $n$.
2. List the five cycle types for $n = 4$, count each, and check that the counts add up to $4! = 24$.
3. A derangement (@def:derangement) is a permutation with $m_1 = 0$. Add the counts of part 1 over these types for $n = 4$, and check that the sum is $D_4 = 9$.
:::

::: exercise exr:ptn-dobinski {level=4 source=dobinski1877}
This exercise proves the formula of G. Dobiński [@dobinski1877]
$$ B_n = \frac{1}{e} \sum_{m \ge 0} \frac{m^n}{m!} . $$
It uses the series $e = \sum_{m \ge 0} \frac{1}{m!}$ from N1 Calculus, and the fact that two convergent series may be added term by term.

1. Show that $\sum_{m \ge 0} \frac{m^{\underline{k}}}{m!} = e$ for each $k \ge 0$.
2. Put $x = m$ in @eq:ptn-powers, divide by $m!$ and sum over $m$. Show that the result is $e \sum_k S(n, k)$.
3. Check the formula numerically for $n = 5$ with 30 terms of the series.
4. Show that $B_n$ is the $n$th moment $\sum_m m^n \, \frac{e^{-1}}{m!}$ of the Poisson law with mean 1. Find the moments of order 1 and 2 of this law from the formula.
:::

## Talk about it

- The recurrences for $S(n, k)$, $c(n, k)$ and $p_k(n)$ all come from one question: what happens to the last element, or to the smallest part? Find a fourth count that yields to the same question.
- A set partition of $[n]$ has a list of block sizes, which is an integer partition of $n$. Which integer partitions of $n$ come from the most set partitions? Try $n = 6$.
- The proof of @prop:powers-by-falling-factorials checks a polynomial identity at the positive integers only. Where else in mathematics does a statement about all numbers follow from the integers?
- In the twelvefold way, which cells have a closed formula and which only a recurrence or a table? Does this say something about the questions themselves?
- A shop sells boxes with no labels. Find a daily question for each of the four cells of this chapter.
