---
title: Exercises
---

::: exercise exr:rec-solve-distinct {level=1}
Solve each recurrence for $n \ge 2$ with the given start values, and check your formula for $a_2$ and $a_3$.

1. $a_n = 5a_{n-1} - 6a_{n-2}$, with $a_0 = 1$ and $a_1 = 4$.
2. $a_n = a_{n-1} + 2a_{n-2}$, with $a_0 = 2$ and $a_1 = 1$.
3. $a_n = 9a_{n-2}$, with $a_0 = 0$ and $a_1 = 6$.
:::

::: exercise exr:rec-characteristic {level=1}
Write down the characteristic polynomial of each recurrence, find its roots with their multiplicities, and write the form of all solutions that @thm:repeated-roots-solution gives.

1. $a_n = 2a_{n-1} + 3a_{n-2}$.
2. $a_n = 6a_{n-1} - 11a_{n-2} + 6a_{n-3}$. (Hint: 1 is a root.)
3. $a_n = 2a_{n-1} - a_{n-2}$.
4. $a_n = a_{n-1} + a_{n-2} - a_{n-3}$.
:::

::: exercise exr:rec-first-order {level=1}
Solve each recurrence for $n \ge 1$ by @thm:inhomogeneous-solution, and check the first three terms.

1. $a_n = 3a_{n-1} + 2$, with $a_0 = 0$.
2. $a_n = a_{n-1} + 2n - 1$, with $a_0 = 0$.
3. $a_n = -a_{n-1} + 4$, with $a_0 = 1$.
:::

::: exercise exr:rec-hanoi-count {level=1}
Number the discs of the towers of Hanoi $1, \dots, n$ from the smallest to the largest, and follow the solution of @prop:hanoi-moves.

1. Show that disc $n$ moves once and disc $n - 1$ moves twice. How often does disc $j$ move? Check that the counts add up to $2^n - 1$.
2. How many moves does the solution need for 10 discs, and how often does the smallest disc move?
3. In which moves does the smallest disc move? Compare with @fig:rec-hanoi.
:::

::: exercise exr:rec-domino-strip {level=2}
Let $d_n$ be the number of tilings of a strip of $2 \times n$ cells by dominoes, as in @fig:rec-dominoes, with $d_0 = 1$.

1. Show that $d_n = d_{n-1} + d_{n-2}$ for $n \ge 2$, and deduce $d_n = F_{n+1}$. (Look at the cells of the first column.)
2. Find a bijection between the tilings of the $2 \times n$ strip by dominoes and the tilings of the $1 \times n$ strip by squares and dominoes of @prop:rec-square-domino.
:::

::: exercise exr:rec-no-adjacent-ones {level=2}
Let $w_n$ be the number of [[word|words]] of length $n$ over $\{0, 1\}$ with no two 1s next to each other. For instance $w_3 = 5$: 000, 001, 010, 100 and 101.

1. Show that $w_n = w_{n-1} + w_{n-2}$ for $n \ge 2$, and that $w_n = F_{n+2}$.
2. Deduce the number of subsets of $[n]$ that contain no two consecutive numbers. How many subsets of $[10]$ are there of this kind?
3. Find the number of words of length $n$ over $\{0, 1, 2\}$ in which no two nonzero letters are next to each other, by setting up and solving a recurrence.
:::

::: exercise exr:rec-hanoi-adjacent {level=2}
In a variant of the towers of Hanoi, the pegs stand in a row. A disc may move only between neighbouring pegs: from peg 1 to peg 2, from peg 2 to peg 3, or back. The tower must go from peg 1 to peg 3.

1. Show that the least number of moves $a_n$ obeys $a_n = 3a_{n-1} + 2$, with $a_0 = 0$.
2. Solve the recurrence.
3. Show that this solution passes through every arrangement of the $n$ discs on the three pegs with no disc on a smaller one. (There are $3^n$ such arrangements.)
:::

::: exercise exr:rec-inhomogeneous {level=2}
Use @prop:rec-particular to find a particular solution, and then solve each recurrence for $n \ge 1$.

1. $a_n = 2a_{n-1} + n$, with $a_0 = 0$.
2. $a_n = 2a_{n-1} + 2^n$, with $a_0 = 1$.
3. $a_n = 4a_{n-1} - 4a_{n-2} + 2^n$, for $n \ge 2$, with $a_0 = a_1 = 0$.
:::

::: exercise exr:rec-divide-conquer {level=2}
An algorithm multiplies two numbers of $n$ digits by three multiplications of numbers of $n/2$ digits, and some additions. Let $K(n)$ be the number of steps, for $n$ a power of 2, with
$$ K(n) = 3K(n/2) + n , \qquad K(1) = 1 . $$
Put $n = 2^j$ and solve the recurrence for $k_j = K(2^j)$. Write the answer in terms of $n$, with $3^j = n^{\log_2 3}$, and compare it with the $n^2$ steps of the school method of multiplication.
:::

::: exercise exr:rec-fibonacci-compute {level=2 compute=true}
Write a program that computes $F_n$ in three ways: by the loop of @alg:fib-iter with 64-bit integers, by @alg:fast-doubling with big integers, and by @prop:rec-fib-nearest in double precision floating point.

1. Find the least $n$ for which the floating point value is wrong, and the least $n$ for which the 64-bit loop overflows.
2. Compare the run times of the loop with big integers and of fast doubling for $n = 10^4$, $10^5$ and $10^6$.
3. Check Cassini's identity $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$ for $n \le 1000$.
:::

::: exercise exr:rec-binet-lean {level=2 lean=true}
In Lean with Mathlib, `Real.goldenRatio` is $\phi$ and `Real.goldenConj` is $\psi$; the symbols `φ` and `ψ` work after `open scoped goldenRatio`. The theorem `Real.goldenRatio_sq` says `φ ^ 2 = φ + 1`, and `Real.coe_fib_eq` says that for each `n : ℕ`, `(Nat.fib n : ℝ) = (φ ^ n - ψ ^ n) / √5`.

1. State @thm:binet for $n = 10$ in Lean, and prove it from `Real.coe_fib_eq`.
2. Prove `φ ^ 3 = 2 * φ + 1` from `Real.goldenRatio_sq` with `ring` or `linear_combination`.
3. Use `Nat.fib_add_two` to prove `Nat.fib 12 = 144` step by step, and compare with `decide`.
:::

::: lean exr:rec-binet-lean
:::

::: exercise exr:rec-repeated-root {level=3}
1. Solve $a_n = 4a_{n-1} - 4a_{n-2}$ with $a_0 = 1$ and $a_1 = 4$.
2. Let $s_n = 0^2 + 1^2 + \dots + n^2$. Show that $(s_n)$ obeys the polynomial $(x - 1)^4$, in the sense of Section 3. Deduce that $s_n$ is a polynomial in $n$ of degree at most 3, and find it from $s_0, s_1, s_2, s_3$.
3. Show more generally that $n^j r^n$ obeys $(x - r)^m$ whenever $j < m$, without @thm:repeated-roots-solution: use @lem:rec-peel and @lem:rec-step.
:::

::: exercise exr:rec-binet-identities {level=3}
Use @thm:binet and @eq:rec-phi-facts to prove, for each $n \ge 1$:

1. Cassini's identity $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$.
2. $F_n^2 + F_{n+1}^2 = F_{2n+1}$.
3. Let $L_n = \phi^n + \psi^n$. Show that $L_0 = 2$, $L_1 = 1$ and $L_n = L_{n-1} + L_{n-2}$, so that each $L_n$ is an integer. These are the Lucas numbers. Then prove $L_n = F_{n-1} + F_{n+1}$ and $F_{2n} = F_n L_n$.
:::

::: exercise exr:rec-fibonacci-gcd {level=3}
1. Show that $\gcd(F_n, F_{n+1}) = 1$ for each $n \ge 0$.
2. Use @prop:rec-doubling to show that $F_m$ divides $F_{km}$ for all $k, m \ge 1$.
3. Show that $\gcd(F_m, F_n) = F_{\gcd(m, n)}$. (Hint: show that $\gcd(F_{m+n}, F_m) = \gcd(F_n, F_m)$, and follow the steps of the Euclidean algorithm on $m$ and $n$.)
:::

::: exercise exr:rec-regions-space {level=3}
1. Draw $n$ circles in the plane so that each two meet in two points and no three pass through one point. Set up a recurrence for the number of regions, and show that it is $n^2 - n + 2$ for $n \ge 1$.
2. Planes in space are in general position when each three meet in one point, no four meet in one point, and no two are parallel. Show that $n$ such planes cut space into $P_n = P_{n-1} + L_{n-1}$ regions, where $L_{n-1}$ is the count of @prop:lines-regions. Deduce $P_n = \frac{n^3 + 5n + 6}{6}$.
:::

::: exercise exr:rec-squaring-lucas {level=3}
Let $a_0 = 3$ and $a_{n+1} = a_n^2 - 2$.

1. Compute $a_1$, $a_2$ and $a_3$.
2. Let $x = \phi^2$. Show that $x + 1/x = 3$, and prove by induction that $a_n = x^{2^n} + x^{-2^n}$.
3. Deduce $a_n = L_{2^{n+1}}$, with the Lucas numbers of @exr:rec-binet-identities, and show that $a_n$ is the integer nearest to $\phi^{2^{n+1}}$.
:::

::: exercise exr:rec-pisano {level=4 source=wall1960}
Let $m \ge 2$. This exercise studies the remainders of the Fibonacci numbers on division by $m$, as D. D. Wall did in 1960 [@wall1960].

1. Show that the pairs $(F_n \bmod m, F_{n+1} \bmod m)$ for $n \ge 0$ take at most $m^2$ values, so two of them are equal. Use the rule backwards, $F_{n-1} = F_{n+1} - F_n$, to show that the sequence $(F_n \bmod m)$ is periodic from its start: there is a $p \ge 1$ with $F_{n+p} \equiv F_n \pmod m$ for each $n$. Let $\pi(m)$ be the least such $p$.
2. Show that $\pi(2) = 3$ and $\pi(5) = 20$.
3. Show that $\pi(10)$ is the least common multiple of $\pi(2)$ and $\pi(5)$, and deduce $\pi(10) = 60$. So the last digits of the Fibonacci numbers repeat with the period 60.
4. Show that $F_{\pi(m)} \equiv 0$ and $F_{\pi(m)+1} \equiv 1 \pmod m$, and that $\pi(m) \le m^2$.
:::

## Talk about it

- In each problem of Section 1 we cut an object of size $n$ into a smaller object and a small part. Choose a counting problem of Chapter 1 or 2 and find such a cut for it with a partner.
- Binet's formula has square roots of 5 in it, and its value is always an integer. Discuss why this is not a contradiction, and what $\psi^n$ does in it.
- The theorems of Sections 2 and 3 reduce a question about infinite sequences to a question about a polynomial of degree $k$. Discuss which part of the work is still hard in practice.
- When is a formula for $F_n$ more useful than a fast program, and when is it the other way round? Use the result of the Go program in Section 5.
- A guess from the first terms can fail, as in @pit:rec-guess. Discuss what makes you trust a guess, and what makes you prove it.
