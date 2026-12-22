---
title: Exercises
---

::: exercise exr:pig-direct {level=1}
For each part, name the objects and the boxes.

1. A drawer holds 10 black, 10 white and 10 red socks. How many socks must you take in the dark to be sure of two of one colour? To be sure of two black socks?
2. In a test, 30 students each get a score from 0 to 10 points. Show that some score is shared by at least 3 students.
3. Show that among any 5 integers, two have a difference divisible by 4.
4. Show that among any 3 integers, two have an even sum.
:::

::: exercise exr:pig-ceiling {level=1}
1. Compute $\lceil 5/5 \rceil$, $\lceil 26/5 \rceil$, $\lceil -0.5 \rceil$ and $\lceil \pi \rceil$.
2. Show that $\lceil x \rceil = -\lfloor -x \rfloor$ for each real number $x$.
3. Show that $\lceil m/n \rceil = \lfloor (m + n - 1)/n \rfloor$ for integers $m \ge 0$ and $n \ge 1$.
4. Show that $\lceil m/n \rceil$ is the least integer $k$ with $kn \ge m$. Explain why this is the form in which @thm:pigeonhole-general is used.
:::

::: exercise exr:pig-patience-hand {level=1}
1. Deal the sequence $5, 2, 8, 6, 3, 6, 9, 7, 1, 4$ into piles by @alg:patience-sorting. Write the piles, and follow the back links to get a longest increasing subsequence.
2. Change the sign of each term and deal again. What does the number of piles tell you about the first sequence?
3. Which permutations of $1, \dots, N$ give one pile? Which give $N$ piles?
:::

::: exercise exr:pig-party {level=2}
At a party of $n \ge 2$ people, some pairs of people are friends, and friendship is mutual. Show that two people at the party have the same number of friends at the party. (Hint: the numbers lie in $\{0, 1, \dots, n - 1\}$, but 0 and $n - 1$ cannot both occur.)
:::

::: exercise exr:pig-sum-pairs {level=2}
1. Show that among any $n + 1$ numbers from $\{1, \dots, 2n\}$, two have the sum $2n + 1$. Show that $n$ numbers are not enough.
2. Show that among any $n + 2$ numbers from $\{1, \dots, 2n\}$, two have the sum $2n$. Show that $n + 1$ numbers are not enough.
3. Show that among any 7 integers, two have a sum or a difference divisible by 10. (Hint: put the remainders $r$ and $10 - r$ into one box.)
:::

::: exercise exr:pig-triangle-points {level=2}
1. Put 5 points into an equilateral triangle of side 1. Show that two of them are at distance at most $1/2$.
2. Show more generally that among $n^2 + 1$ points in the triangle, two are at distance at most $1/n$.
3. Is 5 the least number of points that forces a distance of at most $1/2$? (Hint: look at the three corners and the centre.)
:::

::: exercise exr:pig-lattice-midpoint {level=2}
A lattice point of the plane is a point with integer coordinates.

1. Show that among any 5 lattice points, two have a midpoint that is also a lattice point.
2. Give 4 lattice points for which no midpoint of two of them is a lattice point.
3. How many lattice points of space force such a pair?
:::

::: exercise exr:pig-decimal-period {level=2}
Let $0 < a < b$ be integers. Long division of $a$ by $b$ produces remainders $r_0 = a$ and $r_{k+1}$, the remainder of $10 r_k$ on division by $b$, and the digits $d_{k+1} = \lfloor 10 r_k / b \rfloor$ of $a/b = 0.d_1 d_2 d_3 \ldots$.

1. Show that if no remainder is 0, two of $r_0, \dots, r_{b-1}$ are equal.
2. Deduce that the decimal expansion of $a/b$ ends or repeats a block of at most $b - 1$ digits from some place on.
3. Find the repeated block of $1/7$ and of $1/13$. Show that the bound $b - 1$ is attained for $b = 7$.
:::

::: exercise exr:pig-rational-dirichlet {level=2}
Let $\alpha = a/b$ be a rational number with $b \ge 1$.

1. Show that for a fraction $p/q \ne a/b$ with $q \ge 1$, $\lvert \alpha - p/q \rvert \ge 1/(bq)$.
2. Deduce that only finitely many rational numbers $p/q$, in lowest terms, satisfy $\lvert \alpha - p/q \rvert < 1/q^2$.
3. Use part 2 and @cor:pig-dirichlet-infinite to show that a real number $\alpha$ is irrational if and only if infinitely many rational numbers $p/q$ satisfy $\lvert \alpha - p/q \rvert < 1/q^2$.
:::

::: exercise exr:pig-patience-code {level=2 compute=true}
Write a program for @alg:patience-sorting, as `Patience` in `examples/D1/lis` does.

1. Test it against the $O(N^2)$ rule of Seidenberg's labels on all permutations of $1, \dots, 7$ and on random sequences.
2. Change one comparison so that the program finds a longest subsequence that does not decrease, for sequences with repeated terms.
3. Time it on random permutations of $10^6$ numbers. Compare the length with $2\sqrt{10^6} = 2000$.
:::

::: exercise exr:pig-lean {level=2 lean=true}
In Lean with Mathlib, `Fintype.exists_ne_map_eq_of_card_lt` says that for `f : α → β` with `Fintype.card β < Fintype.card α` there are `x ≠ y` with `f x = f y`. The theorem `Fintype.card_le_of_injective` says that an injective `f` has `Fintype.card α ≤ Fintype.card β`. The theorem `Finite.exists_infinite_fiber` says that a map from an infinite type to a finite type has an infinite fiber.

1. State and prove in Lean that for each `f : Fin 13 → Fin 12` there are `a ≠ b` with `f a = f b`: among 13 people, two have their birthday in the same month.
2. State and prove that no `f : Fin (n + 1) → Fin n` is injective.
3. State and prove that for each `f : ℕ → Fin 10` some fiber `f ⁻¹' {d}` is infinite, as for the digits of $\pi$ in Section 6.
:::

::: lean exr:pig-lean
:::

::: exercise exr:pig-erdos-szekeres-full {level=3 source=erdos1935}
1. Let $a_1, \dots, a_N$ be real numbers, not necessarily distinct, with $N = rs + 1$. Show that there is a subsequence of length $r + 1$ that does not decrease, or a strictly decreasing subsequence of length $s + 1$.
2. Let $a_1, \dots, a_{rs}$ be distinct numbers with no increasing subsequence of length $r + 1$ and no decreasing subsequence of length $s + 1$. Show that each pair $(u, d)$ with $1 \le u \le r$ and $1 \le d \le s$ is the label of exactly one place.
3. Show that a sequence of 101 distinct numbers has a monotone subsequence of length 11. Give a sequence of 100 distinct numbers with no monotone subsequence of length 11.
4. Take $rs + 1$ points in the plane, no two with the same $x$-coordinate or the same $y$-coordinate. Show that there are $r + 1$ points on the graph of an increasing function or $s + 1$ points on the graph of a decreasing function.
:::

::: exercise exr:pig-dirichlet-full {level=3 source=hardy2008}
1. Show that if $\alpha$ is irrational, the inequality of @thm:dirichlet-approximation is strict: $\lvert q\alpha - p \rvert < 1/(n + 1)$.
2. Show that the bound $1/(n + 1)$ cannot be improved: for $\alpha = 1/(n + 1)$, each $q$ with $1 \le q \le n$ and each integer $p$ give $\lvert q\alpha - p \rvert \ge 1/(n + 1)$.
3. Let $\alpha$ and $\beta$ be real numbers and $n \ge 1$. Show that there is an integer $q$ with $1 \le q \le n^2$ and integers $p$ and $p'$ with $\lvert q\alpha - p \rvert < 1/n$ and $\lvert q\beta - p' \rvert < 1/n$. (Hint: use the points $(k\alpha - \lfloor k\alpha \rfloor, k\beta - \lfloor k\beta \rfloor)$ in a unit square, as in @ex:pig-square-points.)
:::

::: exercise exr:pig-random-lis {level=4 source=vershik1977}
Let $\pi$ be a random permutation of $1, \dots, n$, with all $n!$ permutations equally likely. Let $L_n$ be the length of a longest increasing subsequence of $\pi$, and $D_n$ that of a longest decreasing one. Use the expected value $\mathbb{E}$ of a count, as in P1 Probability: the mean of a sum of counts is the sum of their means.

1. Let $X_k$ be the number of increasing subsequences of length $k$. Show that $\mathbb{E} X_k = \binom{n}{k}/k!$.
2. Show that $\Pr(L_n \ge k) \le \mathbb{E} X_k \le (e^2 n / k^2)^k$. (Hint: $\binom{n}{k} \le n^k/k!$, and $k! \ge (k/e)^k$ since $k^k/k!$ is one term of the series for $e^k$.) Deduce that for each $\varepsilon > 0$, $\mathbb{E} L_n \le (1 + \varepsilon) e \sqrt{n}$ for all large $n$.
3. Show that $L_n$ and $D_n$ have the same distribution, and that $L_n D_n \ge n$ by @thm:erdos-szekeres. Deduce that $\mathbb{E} L_n \ge \sqrt{n}$.
4. Run `MeanLongest` of `examples/D1/lis`, or your program of @exr:pig-patience-code, for $n = 10^2, 10^3, 10^4, 10^5$, and compare $\mathbb{E} L_n / \sqrt{n}$ with the limit 2 of Logan, Shepp, Vershik and Kerov.
:::

## Talk about it

- The pigeonhole principle proves that two people in a city have the same number of hairs, but it cannot name them. Is a proof that names nothing a full proof? Compare with a proof that gives an algorithm, as in Section 4.
- In each use of this chapter, the hard step was the choice of boxes: remainders, odd parts, small squares, pair labels, piles. Pick two uses and discuss how someone could have found the boxes.
- Patience sorting is a card game and also one of the fastest algorithms for its problem. Discuss other games or puzzles that hide an algorithm.
- @fig:monotone-subsequence and @exr:pig-random-lis show that a typical permutation has much longer monotone subsequences than the worst case. When does the worst case matter, and when does the typical case?
- The infinite pigeonhole principle says that some digit occurs infinitely often in $\pi$, but no one knows which. Discuss what we know and what we do not know about the digits of $\pi$.
