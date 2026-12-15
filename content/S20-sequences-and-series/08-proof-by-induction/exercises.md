---
title: Exercises
---

::: exercise exr:dmn-write {level=1}
For each statement, write $P(1)$, $P(n)$ and $P(n + 1)$ in full. (a) $1 + 5 + 9 + \dots + (4n - 3) = n(2n - 1)$. (b) $7^n - 1$ is divisible by 6. (c) $3^n \ge 2n + 1$.
:::

::: exercise exr:dmn-three-step {level=1}
Prove by induction that $1 + 4 + 7 + \dots + (3n - 2) = \frac{n(3n - 1)}{2}$ for every whole number $n \ge 1$.
:::

::: exercise exr:dmn-product {level=1}
Compute $\left(1 + \frac11\right)\left(1 + \frac12\right)\left(1 + \frac13\right)$, guess a formula for the product of $n$ such factors, and prove it by induction.
:::

::: exercise exr:dmn-find-error {level=1}
Linh wants to prove $2 + 4 + \dots + 2n = n(n + 1)$. Her step reads: "$2 + 4 + \dots + 2n + 2(n + 1) = (n + 1)(n + 2)$. Subtract $2(n + 1)$ from both sides: $2 + 4 + \dots + 2n = (n + 1)(n + 2) - 2(n + 1) = n(n + 1)$, which is true." What is wrong? Write a correct step.
:::

::: exercise exr:dmn-neighbours {level=2}
Prove that $1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}$ for every $n \ge 1$.
:::

::: exercise exr:dmn-guess-thirds {level=2}
Compute $S_n = \frac1{1 \cdot 4} + \frac1{4 \cdot 7} + \dots + \frac1{(3n - 2)(3n + 1)}$ for $n = 1, 2, 3$. Guess a formula, as in @ex:dmn-guess, and prove it by induction.
:::

::: exercise exr:dmn-six {level=2}
Prove that $n^3 + 5n$ is divisible by 6 for every $n \ge 1$. You may use that $n(n + 1)$ is even.
:::

::: exercise exr:dmn-cubes {level=2}
Show that $2^n > n^3$ is false for $n = 9$ and true for $n = 10$. Prove that it is true for every $n \ge 10$. Use $\left(\frac{n + 1}{n}\right)^3 < 2$ for $n \ge 10$.
:::

::: exercise exr:dmn-recursive {level=2}
A sequence has $a_1 = 2$ and $a_{n + 1} = 3a_n - 2$ for $n \ge 1$. Compute $a_2, a_3, a_4$. Guess a formula of the form $a_n = 3^{n - 1} + c$ and prove it by induction.
:::

::: exercise exr:dmn-fib-bound {level=2}
Prove that $F_n < 2^n$ for every $n \ge 1$, where $F_n$ are the Fibonacci numbers. Use two base cases, $n = 1$ and $n = 2$, and a step from $n$ and $n + 1$ to $n + 2$.
:::

::: exercise exr:dmn-lines {level=2}
Draw $n$ straight lines in the plane so that no two are parallel and no three pass through one point. Show that they cut the plane into $1 + \frac{n(n + 1)}{2}$ regions. In the step, count the pieces into which the old lines cut the new line.
:::

::: exercise exr:dmn-coins {level=2}
Coins have the values 3 and 5. Show that every whole amount of 8 or more can be paid with these coins. Use @thm:dmn-strong with three base cases, 8, 9 and 10, and go from $n - 2$ to $n + 1$.
:::

::: exercise exr:dmn-binary {level=3}
Prove that every whole number $n \ge 1$ is a sum of different powers of 2, such as $13 = 8 + 4 + 1$. Use @thm:dmn-strong and the largest power of 2 that is at most $n$.
:::

::: exercise exr:dmn-fib-add {level=3}
Let $m \ge 1$ be fixed, and let $F_0 = 0$. Prove that $F_{m + n} = F_{m - 1}F_n + F_m F_{n + 1}$ for every $n \ge 1$. Check it for $m = 3$ and $n = 4$ first.
:::

::: exercise exr:dmn-all-equal {level=3}
Find the mistake. "Let $P(n)$ be: if $a$ and $b$ are whole numbers $\ge 1$ and the larger of them is $n$, then $a = b$. $P(1)$ is true, since then $a = b = 1$. Assume $P(n)$, and let the larger of $a$ and $b$ be $n + 1$. Then the larger of $a - 1$ and $b - 1$ is $n$, so $a - 1 = b - 1$ by $P(n)$, and $a = b$. So all whole numbers are equal."
:::

::: exercise exr:dmn-squares-bound {level=3}
Try to prove $1 + \frac14 + \frac19 + \dots + \frac1{n^2} < 2$ by induction, and see why the step fails. Then prove the stronger statement $1 + \frac14 + \dots + \frac1{n^2} \le 2 - \frac1n$ for every $n \ge 1$.
:::

## Talk about it

1. Why do the dominoes need both conditions? Make up a row of dominoes for a false statement with a true base case, and for one with a true step.
2. Induction proves a formula but does not find it. Where did the formulas in this chapter come from?
3. In @exr:dmn-squares-bound the stronger statement is easier to prove than the weaker one. How can that be?
