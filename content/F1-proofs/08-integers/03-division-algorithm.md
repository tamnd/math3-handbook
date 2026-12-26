---
title: The division algorithm
---

Not every integer divides every other, so we cannot always divide. But we can always divide with a remainder. Mark the multiples of 5 on the number line: $\dots, -10, -5, 0, 5, 10, 15, 20, 25, \dots$. They cut the line into pieces of length 5. Each integer $a$ lies in one of the pieces: it is a multiple $5q$ plus a step $r$ of 0, 1, 2, 3 or 4. For $a = 23$ the piece starts at 20, and $23 = 4 \cdot 5 + 3$. For $a = -7$ the piece starts at $-10$, and $-7 = (-2) \cdot 5 + 3$. @fig:division-line, at the start of the chapter, shows both.

## The theorem

::: theorem thm:division-algorithm (The division algorithm)
Let $a$ and $b$ be integers with $b > 0$. There are unique integers $q$ and $r$ with
$$ a = qb + r \quad \text{and} \quad 0 \leq r < b . $$
:::

::: lean thm:division-algorithm
:::

The integer $q$ is the **quotient** and $r$ is the **remainder** of $a$ on division by $b$. We write $a \bmod b$ for the remainder. So $23 \bmod 5 = 3$, $-7 \bmod 5 = 3$, and $20 \bmod 5 = 0$. The name "algorithm" is a tradition: the theorem says that $q$ and $r$ exist, and the proof shows how to find them.

The theorem has two parts, existence and uniqueness, and the proof has two parts too. For the existence we use the picture: $r$ is the distance from $a$ down to the nearest multiple of $b$, that is, the least of the numbers $a - qb$ that are not negative. The well-ordering principle says that such a least number exists.

::: proof
Existence. Let
$$ S = \{ a - qb \mid q \in \mathbb{Z} \text{ and } a - qb \geq 0 \} , $$
a set of natural numbers. It is not empty: take $q = -\lvert a \rvert$. Then $a - qb = a + \lvert a \rvert b \geq a + \lvert a \rvert \geq 0$, since $b \geq 1$. By the well-ordering principle (@thm:well-ordering), $S$ has a least element $r$, and $r = a - qb$ for some integer $q$. Then $a = qb + r$ and $r \geq 0$. Suppose that $r \geq b$. Then $r - b = a - (q + 1) b$ is not negative, so it is an element of $S$, and it is less than $r$. This contradicts the choice of $r$ as the least element. So $r < b$.

Uniqueness. Suppose $a = qb + r = q'b + r'$ with $0 \leq r < b$ and $0 \leq r' < b$. Then $(q - q') b = r' - r$. The right side lies strictly between $-b$ and $b$, so $\lvert q - q' \rvert b < b$, and $\lvert q - q' \rvert < 1$. The only integer with absolute value less than 1 is 0. So $q = q'$, and then $r = a - qb = r'$.
:::

Both parts matter. The existence says that each integer has a remainder. The uniqueness says that the remainder is well defined: two people who divide $a$ by $b$ correctly get the same $q$ and $r$. Without the condition $0 \leq r < b$, uniqueness fails: $23 = 4 \cdot 5 + 3 = 3 \cdot 5 + 8 = 5 \cdot 5 + (-2)$.

::: example ex:div-quotients (Some divisions)
1. $a = 47$, $b = 6$: $47 = 7 \cdot 6 + 5$, so $q = 7$ and $r = 5$.
2. $a = -47$, $b = 6$: the multiples of 6 at most $-47$ are $-48, -54, \dots$, and the largest is $-48 = (-8) \cdot 6$. So $-47 = (-8) \cdot 6 + 1$, with $q = -8$ and $r = 1$.
3. $a = 6$, $b = 47$: $6 = 0 \cdot 47 + 6$. When $0 \leq a < b$, the quotient is 0 and the remainder is $a$.
4. $a = 0$: $0 = 0 \cdot b + 0$ for each $b > 0$.
:::

For a negative divisor $b$ there is a version with $0 \leq r < \lvert b \rvert$: apply the theorem to $-b$, and change the sign of the quotient. @exr:div-division-practice uses it.

## Consequences

The first consequence connects the remainder with divisibility.

::: corollary cor:div-remainder-zero (Divisibility and the remainder)
Let $b > 0$. Then $b \mid a$ if and only if $a \bmod b = 0$.
:::

::: proof
If $a \bmod b = 0$, then $a = qb$, so $b \mid a$. Conversely, if $a = kb$, then $a = kb + 0$ with $0 \leq 0 < b$. By the uniqueness in @thm:division-algorithm, the remainder is 0.
:::

::: lean cor:div-remainder-zero
:::

The second consequence sorts the integers by their remainders. For $b = 2$ the remainders are 0 and 1, so each integer is $2k$ or $2k + 1$, that is, even or odd, and not both. Chapter 3 used this fact as @prop:even-or-odd without proof; now it is proved. For $b = 3$, each integer is of exactly one of the forms $3k$, $3k + 1$ and $3k + 2$. A proof by cases over these forms is a common method.

::: example ex:div-square-mod-three (Squares and 3)
We prove that $n^2 \bmod 3$ is 0 or 1 for each integer $n$, never 2. Divide $n$ by 3: $n = 3k + r$ with $r \in \{0, 1, 2\}$.

- If $r = 0$, then $n^2 = 9k^2 = 3(3k^2)$, with remainder 0.
- If $r = 1$, then $n^2 = 9k^2 + 6k + 1 = 3(3k^2 + 2k) + 1$, with remainder 1.
- If $r = 2$, then $n^2 = 9k^2 + 12k + 4 = 3(3k^2 + 4k + 1) + 1$, with remainder 1.

So no square leaves the remainder 2 on division by 3. For example, $n^2 = 3m + 2$ has no integer solution, and so the number $3 \cdot 10^{100} + 2$ is not a square.
:::

The squares on division by 4 behave in the same way: their remainders are 0 and 1 (@ex:pf-squares-mod-four).

## Division in a program

Programming languages have operators for the quotient and the remainder. In Go, `a / b` and `a % b` give a quotient and a remainder with `a == (a/b)*b + a%b`. But Go rounds the quotient toward 0, so for $a = -7$ and $b = 5$ it gives `-7 / 5 == -1` and `-7 % 5 == -2`. This remainder is negative, so it is not the remainder of @thm:division-algorithm. The function `DivMod` corrects it: when the remainder of Go is negative, it moves the quotient one step down and adds $\lvert b \rvert$ to the remainder.

```go file=examples/F1/euclid/euclid.go region=divmod
q, r = a/b, a%b // Go: a = q*b + r, but r < 0 when a < 0
if r < 0 {
    if b > 0 {
        q, r = q-1, r+b
    } else {
        q, r = q+1, r-b
    }
}
return q, r
```

The test file checks `DivMod` on all pairs with $-50 \leq a \leq 50$ and $-9 \leq b \leq 9$, $b \neq 0$: in each case $a = qb + r$ and $0 \leq r < \lvert b \rvert$.

::: pitfall pit:div-negative-remainder
Different languages and calculators give different answers for the remainder of a negative number. Go, C and Java give `-7 % 5 == -2`; Python gives `-7 % 5 == 3`. In this book, as in @thm:division-algorithm, the remainder of $a$ on division by $b > 0$ is always in $\{0, 1, \dots, b - 1\}$. When a program tests whether a number is odd with `n % 2 == 1`, it fails for negative odd numbers in Go, since `-3 % 2 == -1`. Write `n % 2 != 0` instead.
:::

::: check chk:div-division
1. Find $q$ and $r$ for $a = 100$, $b = 7$ and for $a = -100$, $b = 7$.
2. In the existence part of the proof, why is the set $S$ not empty when $a$ is negative? Check it for $a = -7$ and $b = 5$.
3. Prove that the product of two consecutive integers leaves the remainder 0 on division by 2, by cases over $n \bmod 2$.
:::
