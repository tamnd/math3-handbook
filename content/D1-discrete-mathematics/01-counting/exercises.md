---
title: Exercises
---

::: exercise exr:cnt-plates {level=1}
A country makes licence plates with 3 letters followed by 3 digits. It does not use the letters I and O, since they look like 1 and 0.

1. How many plates are there?
2. How many are there if the first digit may not be 0?
3. How many plates have three equal letters?
:::

::: exercise exr:cnt-passwords {level=1}
A password is a word over the 36 symbols a to z and 0 to 9.

1. How many passwords of length 6 are there?
2. How many of them contain at least one digit?
3. How many passwords have length 6, 7 or 8?
:::

::: exercise exr:cnt-menu {level=1}
A restaurant has 4 starters, 6 main dishes and 3 desserts.

1. A meal is a main dish, with or without a starter, and with or without a dessert. How many meals are there?
2. How many meals have exactly two courses, one of them a main dish?
3. Which rule did you use in each step?
:::

::: exercise exr:cnt-functions-small {level=1}
1. Write all functions from $[3]$ to $\{a, b\}$ as words of length 3.
2. How many of them take both values $a$ and $b$?
3. How many functions from $[2]$ to $[3]$ take two different values? Draw them as in @fig:function-arrows.
:::

::: exercise exr:cnt-bits {level=1}
Count the binary words of length 8 that

1. start and end with 1;
2. have exactly one 1;
3. read the same from left to right and from right to left.
:::

::: exercise exr:cnt-divisors {level=2}
Let $n = p_1^{a_1} p_2^{a_2} \cdots p_k^{a_k}$, with different primes $p_i$ and exponents $a_i \ge 1$.

1. Show that the number of positive divisors of $n$ is $d(n) = (a_1 + 1)(a_2 + 1) \cdots (a_k + 1)$. Name the bijection that you use.
2. Compute $d(360)$.
3. Find the smallest $n$ with $d(n) = 12$.
:::

::: exercise exr:cnt-even-subsets {level=2}
1. Prove @prop:cnt-even-odd again, this time by induction on $n$.
2. Show that exactly half of the subsets of $[n]$, for $n \ge 1$, have an even sum of elements. (The empty set has the sum 0.)
:::

::: exercise exr:cnt-distinct-digits-four {level=2}
Count the four-digit numbers (from 1000 to 9999) that

1. have four different digits;
2. have four different digits and are even;
3. have four different digits, one of which is 7.
:::

::: exercise exr:cnt-handshake-parity {level=2}
1. Seat 10 people at the places $0, 1, \dots, 9$ of a round table. Each person $i$ shakes hands with the people at $i + 1$, $i - 1$ and $i + 5$, with the places taken modulo 10. Show that each person shakes exactly 3 hands.
2. For which $n \ge 1$ can $n$ people shake hands so that each of them shakes exactly 3 hands? Prove your answer.
:::

::: exercise exr:cnt-divisor-sum {level=2}
Let $\sigma(k)$ be the sum of the positive divisors of $k$. Show by double counting that
$$ \sigma(1) + \sigma(2) + \dots + \sigma(n) = \sum_{j=1}^{n} j \Bigl\lfloor \frac{n}{j} \Bigr\rfloor , $$
and check the formula for $n = 6$.
:::

::: exercise exr:cnt-committee-pairs {level=2}
A club of 9 members has 12 committees of 3 members each, and each pair of members sits together on exactly one committee.

1. Show that each member sits on the same number $r$ of committees, and find $r$. (Hint: fix a member and count the pairs of that member with another member.)
2. Check the count of pairs of members in two ways: there are $9 \cdot 8 / 2 = 36$ of them, and each committee holds 3 of them.
:::

::: exercise exr:cnt-sum-k-subsets {level=3}
Let $s(n, k)$ be the number of $k$-subsets of $[n]$. Prove that
$$ \sum_{k=0}^{n} k \, s(n, k) = n \, 2^{n-1} $$
by double counting of the pairs $(x, S)$ with $x \in S \subseteq [n]$.
:::

::: exercise exr:cnt-onto-two {level=3}
1. Show that there are $2^m - 2$ functions from $[m]$ onto $\{a, b\}$, for $m \ge 1$.
2. How many functions from $[m]$ to $\{a, b, c\}$ take exactly two values?
3. Use the sum rule and parts 1 and 2 to find the number of functions from $[m]$ onto $\{a, b, c\}$.
:::

::: exercise exr:cnt-subset-pairs {level=3}
Show that the number of pairs $(A, B)$ with $A \subseteq B \subseteq [n]$ is $3^n$. (Hint: give for each element one of three labels.) How many pairs $(A, B)$ of subsets of $[n]$ have $A \cap B = \varnothing$?
:::

::: exercise exr:cnt-brute-force {level=3 compute=true}
Write a program that lists all functions from $[m]$ to $[n]$ with the method of @alg:cnt-enumerate-words. For each $m, n \le 6$, count the functions, the functions that take $n$ different values, and the functions that take $m$ different values. Compare the first count with @thm:count-functions and the second with your answer to @exr:cnt-onto-two for $n = 2$ and $n = 3$. The package `examples/D1/enumerate` has the function `Functions(m, n)` to start from.
:::

::: exercise exr:cnt-product-rule-lean {level=3 lean=true}
In Lean with Mathlib, `Fintype.card α` is the number of elements of a finite type `α`, and `α × β` is the type of pairs. The theorem `Fintype.card_prod` says `Fintype.card (α × β) = Fintype.card α * Fintype.card β`.

1. State the product rule for three finite types `α`, `β`, `γ` and prove it with `Fintype.card_prod` two times.
2. The theorem `Fintype.card_fun` says that the type `α → β` of functions has `Fintype.card β ^ Fintype.card α` elements. Use it to state @thm:count-functions for `Fin m → Fin n`, and prove it with `simp`.
:::

::: lean exr:cnt-product-rule-lean
:::

::: exercise exr:cnt-permutation-matrices {level=4 source=anand1966}
Let $a_r(n)$ be the number of $n \times n$ tables of 0s and 1s in which each row and each column has exactly $r$ ones.

1. Show that $a_1(n) = n!$, the number of bijections of $[n]$.
2. Show that $a_2(1) = 0$, $a_2(2) = 1$ and $a_2(3) = 6$.
3. Prove that, with $a_2(0) = 1$,
$$ a_2(n) = \frac{n(n-1)}{2} \bigl( 2 a_2(n-1) + (n-1) a_2(n-2) \bigr) \qquad (n \ge 2) . $$
(Hint: remove the first row, and add the two columns where it had its ones into one column. Look at the entries of that new column.)
4. Compute $a_2(4)$, $a_2(5)$ and $a_2(6)$.
:::

## Talk about it

- Explain to a friend why $2^3 = 8$ counts both the subsets of a set of three elements and the binary words of length 3. Use @fig:subsets-bits.
- Find a count in daily life, such as phone numbers, postcodes or the codes of a lock, and discuss which rule it uses and what it forgets.
- The opening asked how many outfits there are. Discuss with a partner what changes if some shirts do not go with some trousers.
- Is a proof by bijection better than a proof by computation? Discuss with the even and odd subsets of @sec:double-counting as the example.
- Look at @ex:cnt-soccer-ball and try the same count on a die, a pyramid and a prism with a hexagon at each end.
