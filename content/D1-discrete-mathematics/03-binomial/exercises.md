---
title: Exercises
---

::: exercise exr:bin-evaluate-sums {level=1}
Evaluate each sum without adding the terms one by one.

1. $\binom{9}{0} + \binom{9}{1} + \dots + \binom{9}{9}$.
2. $\binom{2}{2} + \binom{3}{2} + \dots + \binom{10}{2}$.
3. $\sum_{k=0}^{6} k \binom{6}{k}$.
4. $\sum_{k=0}^{5} 3^k \binom{5}{k}$.
5. $\binom{10}{0} - \binom{10}{1} + \binom{10}{2} - \binom{10}{3} + \binom{10}{4}$.
:::

::: exercise exr:bin-row-small {level=1}
1. Write rows 0 to 8 of Pascal's triangle.
2. Check on row 8 the symmetry, the row sum $2^8$, the alternating sum 0, and @eq:bin-sum-squares.
3. Find the two largest entries of row 7 and the largest entry of row 8, and compare with @prop:bin-unimodal.
:::

::: exercise exr:bin-lucas-small {level=1}
1. Which entries of row 12 are odd? ($12 = 1100$ in binary.)
2. Find $\binom{20}{7}$ modulo 3 with Lucas's theorem.
3. Find $\binom{30}{12}$ modulo 5 with Lucas's theorem, and check with $\binom{30}{12} = 86\,493\,225$.
:::

::: exercise exr:bin-vandermonde-two-ways {level=2}
1. Prove Vandermonde's identity @eq:bin-vandermonde by algebra: expand both sides of $(1 + x)^m (1 + x)^n = (1 + x)^{m+n}$ with @prop:bin-expansion and compare the coefficients of $x^k$.
2. Prove it a third time with lattice paths, as in @ex:bin-paths-midline: which set do both sides count?
3. Use the identity to show $\sum_{j} \binom{m}{j}\binom{n}{j} = \binom{m+n}{m}$.
:::

::: exercise exr:bin-sum-squares {level=2}
1. Prove @eq:bin-sum-squares, $\sum_{j=0}^{n} \binom{n}{j}^2 = \binom{2n}{n}$, by lattice paths: sort the paths from $(0, 0)$ to $(n, n)$ by the point where they cross the line $x + y = n$.
2. Show that $\sum_{j} j \binom{n}{j}^2 = \frac{n}{2}\binom{2n}{n}$. (Hint: use the symmetry $j \mapsto n - j$.)
:::

::: exercise exr:bin-absorption {level=2}
1. Prove $\frac{1}{k+1}\binom{n}{k} = \frac{1}{n+1}\binom{n+1}{k+1}$ for $0 \le k \le n$.
2. Deduce that $\sum_{k=0}^{n} \frac{1}{k+1}\binom{n}{k} = \frac{2^{n+1} - 1}{n+1}$.
3. Prove the result of part 2 again by integrating @eq:bin-expansion from 0 to 1.
:::

::: exercise exr:bin-hockey-algebra {level=2}
1. Prove @thm:hockey-stick by induction on $n$, with Pascal's rule.
2. Prove the second hockey stick, $\sum_{j=0}^{k} \binom{n + j}{j} = \binom{n + k + 1}{k}$, from the first one and symmetry. Where does it lie in Pascal's triangle?
3. Use the hockey stick to find $\sum_{j=1}^{n} j(j+1)(j+2)$.
:::

::: exercise exr:bin-even-subsets {level=2}
1. Show that $\binom{n}{0} + \binom{n}{2} + \binom{n}{4} + \dots = 2^{n-1}$ for $n \ge 1$, by a bijection between the subsets of even size of $[n]$ and all subsets of $[n - 1]$.
2. Let $n \ge 1$. Put $x = i$, a number with $i^2 = -1$, in @eq:bin-expansion, and find $\binom{n}{0} - \binom{n}{2} + \binom{n}{4} - \dots$ for $n = 4$ and $n = 8$.
:::

::: exercise exr:bin-chains {level=2}
A maximal chain of subsets of $[n]$ is a sequence $\varnothing = S_0 \subset S_1 \subset \dots \subset S_n = [n]$ with $\lvert S_i \rvert = i$. In @fig:subset-layers it is a path along the edges from the bottom corner to the top corner.

1. Show that $[n]$ has $n!$ maximal chains.
2. Let $S$ be a $k$-subset of $[n]$. Show that exactly $k!\,(n-k)!$ maximal chains pass through $S$.
3. Deduce @eq:bin-factorial-formula once more, by counting the pairs (maximal chain, $k$-subset on it) in two ways.
:::

::: exercise exr:bin-catalan-paths {level=2}
1. Draw the five lattice paths from $(0, 0)$ to $(3, 3)$ that never go above the diagonal, and check @cor:bin-paths-below for $m = n = 3$.
2. Count the paths from $(0, 0)$ to $(5, 3)$ that never go above the diagonal.
3. Show that $\frac{1}{n+1}\binom{2n}{n} = \binom{2n}{n} - \binom{2n}{n+1}$, so that the Catalan numbers are integers.
:::

::: exercise exr:bin-odd-entries {level=2}
1. Use Lucas's theorem for $p = 2$ to list the $k$ with $\binom{13}{k}$ odd.
2. Show that all entries of row $n$ are odd exactly when $n = 2^j - 1$ for some $j \ge 0$.
3. Show that the rows 0 to $2^j - 1$ together hold $3^j$ odd entries. What share of all entries of these rows is odd, and what happens to this share as $j$ grows?
:::

::: exercise exr:bin-pascal-image {level=2 compute=true}
Write a program that prints rows 0 to $N - 1$ of Pascal's triangle modulo $p$. Use a dark mark for an entry that is not divisible by $p$ and a light mark for an entry that is. Use additions modulo $p$ only, as `PascalMod` in `examples/D1/binomial` does.

1. Draw the triangle for $p = 2$ and $N = 64$, and compare with @fig:sierpinski-pascal.
2. Draw it for $p = 3$ and $N = 81$. Describe the pattern, and explain it with Lucas's theorem.
3. Count the entries not divisible by 3 in rows 0 to $3^j - 1$ for $j = 1, 2, 3, 4$. Guess a formula and prove it.
:::

::: exercise exr:bin-lean {level=2 lean=true}
In Lean with Mathlib, `Nat.choose n k` is $\binom{n}{k}$ and `Nat.centralBinom n` is $\binom{2n}{n}$. The theorem `Nat.add_choose_eq` says that `(m + n).choose k = ∑ ij ∈ Finset.antidiagonal k, m.choose ij.1 * n.choose ij.2`. Here the sum runs over the pairs `(i, j)` with `i + j = k`. The theorem `Nat.four_pow_le_two_mul_self_mul_centralBinom` says that `4 ^ n ≤ 2 * n * n.centralBinom` for `0 < n`.

1. State @thm:vandermonde in Lean with the antidiagonal sum, and prove it.
2. State the bound $4^n \le 2n \binom{2n}{n}$ for $n > 0$ with `(2 * n).choose n`, and prove it. (The lemma `Nat.centralBinom_eq_two_mul_choose` says that `n.centralBinom = (2 * n).choose n`.)
3. Is the bound of part 2 stronger or weaker than the lower bound of @prop:central-binomial-bounds?
:::

::: lean exr:bin-lean
:::

::: exercise exr:bin-ballot {level=3 source=feller1968}
Let $a \ge b \ge 0$. In this exercise $A$ must never be behind, but may be level with $B$.

1. Show that the orders of counting in which $A$ is never behind are the lattice paths from $(0, 0)$ to $(a, b)$ that never touch the line $y = x + 1$.
2. Use the reflection principle to show that there are $\frac{a - b + 1}{a + 1}\binom{a + b}{a}$ such orders.
3. Show that the orders in which $A$ is strictly ahead after each vote match the orders in which $A$ is never behind for $a - 1$ and $b$ votes. Use this to prove @thm:ballot again from part 2.
4. In the opening election, 6 votes against 4, find the chance that $A$ is never behind.
:::

::: exercise exr:bin-central-sharp {level=3}
Let $P_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$, so that $\binom{2n}{n} = 4^n P_n$ by @eq:bin-central-product.

1. Use $(2k - 1)(2k + 1) < (2k)^2$ to show that $P_n^2 < \prod_{k=1}^{n} \frac{2k-1}{2k+1} = \frac{1}{2n+1}$.
2. Use $(2k - 2)\,2k < (2k - 1)^2$ for $k \ge 2$ to show that $P_n^2 \ge \frac{1}{4n}$ for $n \ge 1$.
3. Conclude that $\frac{4^n}{2\sqrt{n}} \le \binom{2n}{n} \le \frac{4^n}{\sqrt{2n + 1}}$ for $n \ge 1$, and check it for $n = 10$.
4. Show that the chance of exactly $n$ heads in $2n$ tosses of a fair coin tends to 0 as $n$ grows, but more slowly than $1/n^{0.6}$.
:::

::: exercise exr:bin-primes-product {level=3}
For $x \ge 1$ let $\Pi(x)$ be the product of all primes $p \le x$, with $\Pi(1) = 1$.

1. Show that the product of the primes $p$ with $m + 1 < p \le 2m + 1$ divides $\binom{2m+1}{m}$.
2. Show that $\binom{2m+1}{m} \le 4^m$. (Hint: it appears twice in row $2m + 1$.)
3. Prove by strong induction on $x$ that $\Pi(x) < 4^x$ for each integer $x \ge 1$. (Hint: for odd $x = 2m + 1$ split the primes at $m + 1$; for even $x \ge 4$ note that $x$ is not prime.)
4. Deduce that there are fewer than $2x/\log_2 (x/2)$ primes $p$ with $x/2 < p \le x$, for $x \ge 4$.
:::

::: exercise exr:bin-lucas {level=4 source=lucas1878}
This exercise proves @thm:lucas of Lucas. Let $p$ be a prime and let $n$ and $k$ have the base $p$ digits $n_0, \dots, n_r$ and $k_0, \dots, k_r$.

1. Use @prop:bin-prime-row to show that
$$ (1 + x)^n \equiv \prod_{i=0}^{r} \bigl(1 + x^{p^i}\bigr)^{n_i} \pmod{p} . $$
2. Expand each factor of the product with @prop:bin-expansion. Show that each term of the expanded product has the form $\prod_i \binom{n_i}{c_i} x^{c_i p^i}$, with $0 \le c_i \le n_i$ for each $i$.
3. Show that two different choices of $(c_0, \dots, c_r)$ give different powers of $x$. (Hint: each $c_i \le n_i \le p - 1$, so $\sum_i c_i p^i$ is a number written in base $p$, and base $p$ digits are unique.)
4. Compare the coefficients of $x^k$ on both sides and prove the theorem. What happens when some $k_i > n_i$?
5. Use the theorem to show that $\binom{pn}{pk} \equiv \binom{n}{k} \pmod{p}$ for all $n, k \ge 0$.
:::

## Talk about it

- Pick an identity of this chapter that you proved both by counting and by algebra. Which proof would you show a friend who doubts the identity, and why?
- The bound $\binom{2n}{n} \le 4^n$ throws away all entries of row $2n$ but one, and it still gives the right base 4. Discuss why so crude a bound can be so useful.
- A newspaper reports that the winner of an election was ahead during the whole count. With the ballot theorem, discuss when this is surprising and when it is not.
- Look at @fig:sierpinski-pascal and the triangle modulo 3 of @exr:bin-pascal-image. What would you expect for $p = 5$? Explain your guess with Lucas's theorem, then check it.
- Pascal's triangle is older than Pascal. Find out what you can about its history in China, India, Persia and Europe, and compare with the notes.
