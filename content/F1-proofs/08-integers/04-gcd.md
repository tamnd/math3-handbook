---
title: The greatest common divisor
---

You want to cover a floor of 30 by 12 units with square tiles, all of one size, without cutting a tile. The side of a tile must divide 30, so that a row of tiles fits the long wall, and it must divide 12, so that a column fits the short wall. The sizes that divide both are 1, 2, 3 and 6, and the largest tile has side 6. This number, the largest common divisor of 30 and 12, is the subject of this section. For small numbers you can list the divisors. For numbers with fifty digits no one can list them, and we need a better method. Euclid described one around 300 BC, and it is still the method that computers use.

## Common divisors

::: definition def:gcd (Greatest common divisor)
Let $a$ and $b$ be integers. An integer $d$ with $d \mid a$ and $d \mid b$ is a **common divisor** of $a$ and $b$. If $a$ and $b$ are not both 0, the **greatest common divisor** $\gcd(a, b)$ is the largest of their common divisors. We also set $\gcd(0, 0) = 0$.
:::

::: lean def:gcd
:::

The largest common divisor exists. The number 1 is a common divisor, so the set of common divisors is not empty. If, say, $a \neq 0$, each common divisor $d$ has $d \leq \lvert a \rvert$ by @prop:divides-rules, part 4, so the set is finite, and a finite nonempty set of integers has a largest element. Since 1 is a common divisor, $\gcd(a, b) \geq 1$ when $a$ and $b$ are not both 0. Every integer divides 0, so $0$ and $0$ have no largest common divisor; the value $\gcd(0, 0) = 0$ is a convention that makes the later theorems hold without exceptions.

::: example ex:div-gcd-small (Some greatest common divisors)
1. The positive divisors of 12 are 1, 2, 3, 4, 6, 12, and those of 18 are 1, 2, 3, 6, 9, 18. The common ones are 1, 2, 3, 6, so $\gcd(12, 18) = 6$.
2. $\gcd(-12, 18) = 6$ too, since $d \mid -12$ if and only if $d \mid 12$. In general $\gcd(a, b) = \gcd(\lvert a \rvert, \lvert b \rvert)$, so we may assume $a, b \geq 0$.
3. $\gcd(7, 0) = 7$, since each divisor of 7 divides 0. In general $\gcd(a, 0) = \lvert a \rvert$.
4. $\gcd(1, b) = 1$ and $\gcd(a, a) = \lvert a \rvert$.
5. $\gcd(15, 28) = 1$: the positive divisors of 15 are 1, 3, 5, 15, and of these only 1 divides 28.
:::

## Euclid's step

Euclid's method rests on one observation. If you subtract a multiple of $b$ from $a$, the common divisors with $b$ do not change.

::: lemma lem:gcd-step (Euclid's step)
Let $a$, $b$, $q$ and $r$ be integers with $a = qb + r$. Then $a$ and $b$ have the same common divisors as $b$ and $r$. In particular $\gcd(a, b) = \gcd(b, r)$.
:::

::: proof
Let $d$ be a common divisor of $a$ and $b$. Then $d$ divides $r = a - qb$, by @prop:divides-rules, part 3, so $d$ is a common divisor of $b$ and $r$. Conversely, let $d$ be a common divisor of $b$ and $r$. Then $d$ divides $a = qb + r$, by the same rule. So the two pairs have the same set of common divisors, and the same largest element. If $b = r = 0$, then $a = 0$ too, and both sides of the equation are $\gcd(0, 0) = 0$.
:::

::: lean lem:gcd-step
:::

Take $a = 30$ and $b = 12$: $30 = 2 \cdot 12 + 6$, so $\gcd(30, 12) = \gcd(12, 6)$. Then $12 = 2 \cdot 6 + 0$, so $\gcd(12, 6) = \gcd(6, 0) = 6$. Two divisions gave the answer, and we listed no divisors.

## Euclid's algorithm

Repeat the step: replace the pair $(a, b)$ by the pair $(b, a \bmod b)$, until the second number is 0. Then the first number is the answer. This is **Euclid's algorithm**.

::: algorithm alg:euclid (Euclid's algorithm)
1. given $a, b \in \mathbb{N}$
2. while $b \neq 0$
3. | set $(a, b) = (b, a \bmod b)$
4. return $a$
:::

::: lean alg:euclid
:::

@fig:euclid-table shows the algorithm for $a = 252$ and $b = 198$. It makes four divisions, and the last nonzero remainder, 18, is $\gcd(252, 198)$.

::: figure fig:euclid-table {fig=f1-euclid-table width=0.5}
Euclid's algorithm for 252 and 198. Each row is one division $a = q \cdot b + r$. The divisor and the remainder of a row become the two numbers of the next row, as the arrows show. The last nonzero remainder is $\gcd(252, 198) = 18$.
:::

Check the answer: $252 = 18 \cdot 14$ and $198 = 18 \cdot 11$, so 18 is a common divisor. That 18 is the greatest is what the next theorem proves.

::: theorem thm:euclid-algorithm (Euclid's algorithm is correct)
Let $a, b \in \mathbb{N}$. @alg:euclid stops after at most $b$ divisions, and it returns $\gcd(a, b)$.
:::

::: lean thm:euclid-algorithm
:::

A proof that an algorithm is correct has two parts. The first part shows that the algorithm stops. The second shows that the answer is right when it stops. For the second part we use a loop invariant, as in Chapter 7: a statement that is true before the loop and stays true at each round.

::: proof
The algorithm stops. Let $b_0 = b$, and let $b_k$ be the second number of the pair after $k$ rounds. Each round replaces $b_k$ by a remainder on division by $b_k$, so $0 \leq b_{k+1} < b_k$, as long as $b_k \neq 0$. A strictly decreasing list of natural numbers that starts at $b$ reaches 0 after at most $b$ rounds: by induction on $k$, $b_k \leq b - k$ for each round $k$ that takes place. So the loop ends after at most $b$ rounds.

The answer is right. Let $(a_k, b_k)$ be the pair after $k$ rounds, with $(a_0, b_0) = (a, b)$. The invariant is $\gcd(a_k, b_k) = \gcd(a, b)$. It holds for $k = 0$. If it holds after round $k$ and $b_k \neq 0$, then $a_k = q b_k + b_{k+1}$ for the quotient $q$, so by @lem:gcd-step,
$$ \gcd(a_{k+1}, b_{k+1}) = \gcd(b_k, b_{k+1}) = \gcd(a_k, b_k) = \gcd(a, b) . $$
By induction, the invariant holds after each round. When the loop stops, after round $m$, we have $b_m = 0$, and the algorithm returns $a_m = \gcd(a_m, 0) = \gcd(a, b)$. (If $a_m = 0$, then $a = b = 0$, and the answer is $0 = \gcd(0, 0)$.)
:::

The algorithm has a picture. A rectangle of $a$ by $b$ with $a \geq b$ holds $q$ squares of side $b$ along its long side, and a strip of $b$ by $r$ is left over. Repeat the cut with the strip. The side of the last square is the gcd, as in @fig:euclid-rectangle: it tiles each square before it, so it tiles the whole rectangle, and no larger square does.

::: figure fig:euclid-rectangle {fig=f1-euclid-rectangle width=0.95}
Euclid's algorithm as cuts. (a) A rectangle of 30 by 12 holds two squares of side 12, and the strip of 12 by 6 that is left holds two squares of side 6, so $\gcd(30, 12) = 6$. (b) For 21 by 13 the squares have sides 13, 8, 5, 3, 2, 1 and 1, so $\gcd(21, 13) = 1$. The darkest squares have the side of the gcd.
:::

In Go the algorithm is a loop of three lines. The variable `steps` counts the divisions.

```go file=examples/F1/euclid/euclid.go region=gcd
for b != 0 {
    a, b = b, a%b // gcd(a, b) = gcd(b, a mod b)
    steps++
}
return a, steps
```

## How fast is it?

Each division makes the second number smaller, so @thm:euclid-algorithm gives at most $b$ divisions. That bound is poor: for numbers with 50 digits it allows $10^{49}$ divisions, more than any computer can do. The truth is much better, because the numbers shrink fast.

::: proposition prop:div-euclid-halving (Two steps halve the number)
Let $a \geq b \geq 1$. Then $a \bmod b < a / 2$. So, in @alg:euclid, the first number of the pair after two more rounds is less than half of what it is now.
:::

::: proof
Let $r = a \bmod b$. If $b \leq a/2$, then $r < b \leq a/2$. If $b > a/2$, then $a < 2b$, so the quotient is 1 and $r = a - b < a - a/2 = a/2$. For the second claim: after one round the pair is $(b, r)$ and after two rounds it is $(r, s)$, and $r < a/2$.
:::

::: lean prop:div-euclid-halving
:::

After $2k$ rounds the first number is less than $a / 2^k$, and a natural number less than 1 is 0. So the number of divisions is at most about $2 \log_2 a$. For $a$ with 50 digits, $a < 10^{50} < 2^{167}$, and the algorithm makes at most about 334 divisions. @fig:gcd-steps-cost shows the true counts for small numbers.

::: figure fig:gcd-steps-cost {fig=f1-gcd-steps-cost width=1.0}
The number of divisions of Euclid's algorithm. (a) Each cell $(a, b)$ with $1 \leq b < a \leq 40$ is shaded by the number of divisions; the dots mark pairs of consecutive Fibonacci numbers such as $(34, 21)$. (b) The largest number of divisions over the pairs $a > b \geq 1$ with $a \leq n$. It grows by one at each Fibonacci number.
:::

The worst pairs are the consecutive Fibonacci numbers of Chapter 7 (@def:fibonacci). On the pair $(F_{n+1}, F_n)$, each quotient is 1, since $F_{n+1} = 1 \cdot F_n + F_{n-1}$, and the remainders go down the Fibonacci numbers one at a time: $(21, 13) \to (13, 8) \to (8, 5) \to \dots$, as in @fig:euclid-rectangle. Gabriel Lamé proved in 1844 that these pairs are the slowest, and that the number of divisions is at most five times the number of decimal digits of the smaller number. @exr:div-lame leads you through his proof.

::: pitfall pit:div-euclid-wrong-pair
After the division $a = qb + r$, the next pair is $(b, r)$, not $(a, r)$. The pair $(a, r)$ can give a wrong answer. Take $a = 8$ and $b = 3$: $8 = 2 \cdot 3 + 2$, and $\gcd(3, 2) = 1 = \gcd(8, 3)$, but $\gcd(8, 2) = 2$. @lem:gcd-step needs the divisor $b$, because a common divisor of $a$ and $r$ divides $qb$, but it need not divide $b$.
:::

::: check chk:div-gcd
1. Compute $\gcd(84, 36)$ by listing divisors and by @alg:euclid.
2. Run @alg:euclid on $(13, 21)$, with the smaller number first. What happens in the first round?
3. How many divisions does the algorithm make on $(55, 34)$? On $(55, 33)$?
4. Prove that $\gcd(n, n + 1) = 1$ with @lem:gcd-step.
:::
