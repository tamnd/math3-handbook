---
title: Bézout's identity
---

A shop has a balance and two kinds of weights, of 5 grams and of 3 grams, as many as it needs. Can it weigh 1 gram of saffron? Put two weights of 5 grams on one pan and three weights of 3 grams on the other: the difference is $2 \cdot 5 - 3 \cdot 3 = 1$ gram. With weights of 4 grams and 6 grams it cannot: each sum or difference of such weights is even. The question is which integers can be written as $ax + by$ with integers $x$ and $y$, negative ones allowed. The answer is: exactly the multiples of $\gcd(a, b)$. This section proves it and gives an algorithm that finds $x$ and $y$.

## The identity

::: theorem thm:bezout (Bézout's identity)
Let $a$ and $b$ be integers, not both 0. There are integers $x$ and $y$ with
$$ ax + by = \gcd(a, b) . $$
Moreover, $\gcd(a, b)$ is the least positive integer of the form $ax + by$ with $x, y \in \mathbb{Z}$.
:::

::: lean thm:bezout
:::

The equation $ax + by = \gcd(a, b)$ is **Bézout's identity**, and $x$ and $y$ are Bézout coefficients. For example, $\gcd(5, 3) = 1 = 5 \cdot 2 + 3 \cdot (-1)$, which is the saffron weighing, and $\gcd(30, 12) = 6 = 30 \cdot 1 + 12 \cdot (-2)$.

The proof uses the well-ordering principle again, as the proof of @thm:division-algorithm did. We take the least positive integer combination of $a$ and $b$ and show that it is the gcd.

::: proof
Let $S = \{ax + by \mid x, y \in \mathbb{Z} \text{ and } ax + by \geq 1\}$, a set of natural numbers. It is not empty: with $x = a$ and $y = b$ we get $a^2 + b^2 \geq 1$, since $a$ and $b$ are not both 0. By @thm:well-ordering, $S$ has a least element $d = ax_0 + by_0$.

First, $d$ divides $a$. Divide: $a = qd + r$ with $0 \leq r < d$. Then
$$ r = a - q(ax_0 + by_0) = a(1 - qx_0) + b(-qy_0) $$
is an integer combination of $a$ and $b$. If $r \geq 1$, then $r \in S$ and $r < d$, which contradicts the choice of $d$. So $r = 0$, and $d \mid a$. In the same way $d \mid b$. So $d$ is a common divisor, and $d \leq \gcd(a, b)$.

Second, $g = \gcd(a, b)$ divides $a$ and $b$, so it divides $ax_0 + by_0 = d$, by @prop:divides-rules, part 3. Both $g$ and $d$ are positive, so $g \leq d$ by part 4. Hence $d = g$.
:::

The proof shows that a gcd exists in the form $ax + by$, but it does not say how to find $x$ and $y$. We come to that below. First, a consequence: the gcd is greatest not only in size, but also for divisibility.

::: corollary cor:div-divides-gcd (Common divisors divide the gcd)
Each common divisor of $a$ and $b$ divides $\gcd(a, b)$.
:::

::: proof
If $a = b = 0$, then $\gcd(a, b) = 0$, and each integer divides 0. Otherwise write $\gcd(a, b) = ax + by$. A common divisor of $a$ and $b$ divides $ax + by$, by @prop:divides-rules, part 3.
:::

::: lean cor:div-divides-gcd
:::

## The extended algorithm

To find $x$ and $y$, run Euclid's algorithm and keep track of each remainder as an integer combination of $a$ and $b$. The first two numbers are $a = a \cdot 1 + b \cdot 0$ and $b = a \cdot 0 + b \cdot 1$. Each new remainder is $r_{k+1} = r_{k-1} - q r_k$, so its coefficients are the coefficients of $r_{k-1}$ minus $q$ times those of $r_k$. This is the **extended Euclidean algorithm**. Here it is for $a = 252$ and $b = 198$, whose gcd we found in @sec:gcd:

| remainder | quotient | $x$ | $y$ | check |
| --- | --- | --- | --- | --- |
| 252 | | 1 | 0 | $252 = 252 \cdot 1 + 198 \cdot 0$ |
| 198 | 1 | 0 | 1 | $198 = 252 \cdot 0 + 198 \cdot 1$ |
| 54 | 3 | 1 | $-1$ | $54 = 252 - 198$ |
| 36 | 1 | $-3$ | 4 | $36 = 198 - 3 \cdot 54$ |
| 18 | 2 | 4 | $-5$ | $18 = 54 - 36$ |
| 0 | | $-11$ | 14 | $0 = 36 - 2 \cdot 18$ |

The quotient in a row is the quotient of the remainder in the row before on division by the remainder in this row, and it gives the next row. The row of the last nonzero remainder gives $18 = 252 \cdot 4 + 198 \cdot (-5)$. Check: $1008 - 990 = 18$.

::: algorithm alg:extended-euclid (The extended Euclidean algorithm)
1. given $a, b \in \mathbb{N}$
2. set $(r_0, x_0, y_0) = (a, 1, 0)$ and $(r_1, x_1, y_1) = (b, 0, 1)$
3. while $r_1 \neq 0$
4. | set $q$ to the quotient of $r_0$ on division by $r_1$
5. | set $(r_0, x_0, y_0, r_1, x_1, y_1) = (r_1, x_1, y_1, r_0 - q r_1, x_0 - q x_1, y_0 - q y_1)$
6. return $(r_0, x_0, y_0)$
:::

::: lean alg:extended-euclid
:::

The numbers $r_0$ and $r_1$ change as in @alg:euclid, so the algorithm stops, and $r_0 = \gcd(a, b)$ at the end. The loop invariant is $r_0 = a x_0 + b y_0$ and $r_1 = a x_1 + b y_1$. It holds at the start, and one round keeps it, since
$$ r_0 - q r_1 = (a x_0 + b y_0) - q (a x_1 + b y_1) = a (x_0 - q x_1) + b (y_0 - q y_1) . $$
So at the end $\gcd(a, b) = a x_0 + b y_0$. This proves @thm:bezout a second time, for natural numbers, with a method that computes $x$ and $y$. The same lines in Go:

```go file=examples/F1/euclid/euclid.go region=extended
// Invariant: r0 = a*x0 + b*y0 and r1 = a*x1 + b*y1.
r0, x0, y0 := a, int64(1), int64(0)
r1, x1, y1 := b, int64(0), int64(1)
for r1 != 0 {
    q := r0 / r1
    r0, r1 = r1, r0-q*r1
    x0, x1 = x1, x0-q*x1
    y0, y1 = y1, y0-q*y1
}
return r0, x0, y0
```

The Bézout coefficients are not unique. From $18 = 252 \cdot 4 + 198 \cdot (-5)$ and $0 = 252 \cdot (-11) + 198 \cdot 14$ we get $18 = 252 \cdot (4 - 11t) + 198 \cdot (-5 + 14t)$ for each integer $t$. @exr:div-all-solutions shows that these are all of them.

## Which equations have solutions

::: proposition prop:div-linear-solvable (Integer solutions of a linear equation)
Let $a$ and $b$ be integers, not both 0, and let $c$ be an integer. The equation $ax + by = c$ has a solution in integers $x$ and $y$ if and only if $\gcd(a, b) \mid c$.
:::

::: proof
Let $g = \gcd(a, b)$. If $ax + by = c$, then $g$ divides $c$, since it divides $a$ and $b$. Conversely, let $c = gk$. By @thm:bezout, $g = ax_0 + by_0$. Then $c = a(kx_0) + b(ky_0)$.
:::

::: lean prop:div-linear-solvable
:::

@fig:bezout-line shows the solutions as points. The equation $ax + by = c$ is a line in the plane, and an integer solution is a point of the line with integer coordinates. The line $3x + 5y = 1$ passes through such points, one step $(5, -3)$ apart. The line $4x + 6y = 1$ passes through none of them, since $\gcd(4, 6) = 2$ does not divide 1.

::: figure fig:bezout-line {fig=f1-bezout-line width=1.0}
Integer points on lines. (a) The line $3x + 5y = 1$ passes through the integer points $(-3, 2)$, $(2, -1)$ and $(7, -4)$. (b) The line $4x + 6y = 1$ passes between the integer points and meets none of them; the dashed line $4x + 6y = 2$ passes through the hollow points $(-1, 1)$ and $(2, -1)$.
:::

## Coprime integers

::: definition def:coprime (Coprime integers)
Two integers $a$ and $b$ are **coprime**, or relatively prime, if $\gcd(a, b) = 1$.
:::

::: lean def:coprime
:::

So 15 and 28 are coprime, while 12 and 18 are not. Two consecutive integers are coprime (@ex:div-consecutive), and consecutive Fibonacci numbers are too (@exr:div-fibonacci-coprime). By @thm:bezout and @prop:div-linear-solvable, $a$ and $b$ are coprime if and only if $ax + by = 1$ has an integer solution. @fig:visible-points gives a picture: a point $(x, y)$ with positive integer coordinates has $\gcd(x, y) = 1$ exactly when no other integer point lies on the segment from the origin to it.

::: figure fig:visible-points {fig=f1-visible-points width=0.5}
The integer points $(x, y)$ with $1 \leq x, y \leq 12$. The filled points have $\gcd(x, y) = 1$, and the hollow ones do not. The ray through $(6, 4)$ meets $(3, 2)$ first; seen from the origin, $(3, 2)$ hides $(6, 4)$, $(9, 6)$ and $(12, 8)$.
:::

The next lemma is the main use of coprime numbers. It is the tool that Chapter 9 needs for the uniqueness of the factorization into primes.

::: lemma lem:div-coprime-divides (Cancelling a coprime factor)
Let $a$, $b$ and $c$ be integers with $a \mid bc$ and $\gcd(a, b) = 1$. Then $a \mid c$.
:::

::: proof
By @thm:bezout there are $x$ and $y$ with $ax + by = 1$. Multiply by $c$: $c = acx + bcy$. Now $a$ divides $acx$, and $a$ divides $bcy$ because $a \mid bc$. So $a$ divides their sum, $c$.
:::

::: lean lem:div-coprime-divides
:::

This completes @ex:div-combination. We had $7 \mid 2(5n + 4)$, and $\gcd(7, 2) = 1$, so $7 \mid 5n + 4$. The hypothesis $\gcd(a, b) = 1$ is needed: $6 \mid 4 \cdot 3$, but $6 \nmid 3$.

::: corollary cor:div-coprime-product (Coprime divisors)
If $a \mid c$, $b \mid c$ and $\gcd(a, b) = 1$, then $ab \mid c$.
:::

::: proof
Write $c = ak$. Then $b \mid ak$ and $\gcd(b, a) = 1$, so $b \mid k$ by @lem:div-coprime-divides. Write $k = bl$. Then $c = abl$.
:::

::: lean cor:div-coprime-product
:::

For example, an integer that is divisible by 3 and by 4 is divisible by 12. The corollary fails without the hypothesis: 12 is divisible by 4 and by 6, but not by 24.

## The least common multiple

::: definition def:lcm (Least common multiple)
Let $a$ and $b$ be integers. An integer $m$ with $a \mid m$ and $b \mid m$ is a **common multiple** of $a$ and $b$. If $a$ and $b$ are both nonzero, the **least common multiple** $\operatorname{lcm}(a, b)$ is the least positive common multiple. We also set $\operatorname{lcm}(a, 0) = \operatorname{lcm}(0, b) = 0$.
:::

::: lean def:lcm
:::

The positive common multiples of $a$ and $b$ include $\lvert ab \rvert$, so by well-ordering there is a least one. For example, the multiples of 4 are $4, 8, 12, 16, 20, 24, \dots$ and those of 6 are $6, 12, 18, 24, \dots$, so $\operatorname{lcm}(4, 6) = 12$. The least common multiple is the common denominator that you use to add fractions: $\frac14 + \frac16 = \frac{3}{12} + \frac{2}{12} = \frac{5}{12}$.

::: proposition prop:div-lcm-divides (Common multiples are multiples of the lcm)
Each common multiple of $a$ and $b$ is a multiple of $\operatorname{lcm}(a, b)$.
:::

::: proof
If $a$ or $b$ is 0, the only common multiple is 0, which is a multiple of 0. Otherwise let $l = \operatorname{lcm}(a, b)$, let $m$ be a common multiple, and divide: $m = ql + r$ with $0 \leq r < l$. Then $r = m - ql$ is a common multiple, since $a$ and $b$ divide both $m$ and $l$. If $r \geq 1$, it is a positive common multiple less than $l$, which is not possible. So $r = 0$, and $l \mid m$.
:::

::: lean prop:div-lcm-divides
:::

The gcd and the lcm are linked by one formula.

::: proposition prop:gcd-times-lcm (The product of the gcd and the lcm)
For positive integers $a$ and $b$, $\gcd(a, b) \cdot \operatorname{lcm}(a, b) = ab$.
:::

::: proof
Let $d = \gcd(a, b)$, and write $a = da'$ and $b = db'$. From $d = ax + by$ we get $d = d(a'x + b'y)$, so $a'x + b'y = 1$, and $a'$ and $b'$ are coprime. Let $L = da'b'$. Then $L = ab' = a'b$ is a common multiple of $a$ and $b$.

Let $m$ be a positive common multiple, $m = ak = da'k$. Since $b = db'$ divides $m = da'k$, cancelling $d$ gives $b' \mid a'k$. As $\gcd(b', a') = 1$, @lem:div-coprime-divides gives $b' \mid k$, say $k = b't$ with $t \geq 1$. Then $m = da'b't = Lt \geq L$. So $L$ is the least positive common multiple: $L = \operatorname{lcm}(a, b)$. Finally $d \cdot L = da' \cdot db' = ab$.
:::

::: lean prop:gcd-times-lcm
:::

For $a = 252$ and $b = 198$ this gives $\operatorname{lcm}(252, 198) = 252 \cdot 198 / 18 = 14 \cdot 198 = 2772$. To compute an lcm, compute the gcd with Euclid's algorithm and divide; this needs no list of multiples.

The gcd and the lcm are also the two bounds of Chapter 6. Order the positive divisors of 60 by divisibility, as in the Hasse diagram of @fig:hasse-divisors-12. In @fig:divisor-lattice-60 the common divisors of 12 and 20 are the divisors below both, and by @cor:div-divides-gcd the greatest of them in this order is $\gcd(12, 20) = 4$. The common multiples are the elements above both, and by @prop:div-lcm-divides the least of them is $\operatorname{lcm}(12, 20) = 60$. In the words of Chapter 6, the lcm is the least upper bound (@def:least-upper-bound) of $\{a, b\}$ for divisibility, and the gcd is the greatest lower bound.

::: figure fig:divisor-lattice-60 {fig=f1-divisor-lattice-60 width=0.5}
The twelve positive divisors of 60, ordered by divisibility: a line goes from $d$ to $pd$ for a prime $p$. The divisors 12 and 20 are marked. Their gcd 4 is the highest divisor below both, and their lcm 60 is the lowest one above both.
:::

::: pitfall pit:div-bezout-converse
From $ax + by = c$ you may conclude that $\gcd(a, b)$ divides $c$, but not that $\gcd(a, b) = c$. For example, $3 \cdot 2 + 4 \cdot (-1) = 2$, but $\gcd(3, 4) = 1$. The converse holds only for $c = 1$: if $ax + by = 1$, then $\gcd(a, b)$ divides 1, so it is 1. To prove that $d = \gcd(a, b)$, show that $d$ is a common divisor and that $d = ax + by$ for some integers $x$ and $y$.
:::

::: check chk:div-bezout
1. Find integers $x$ and $y$ with $21x + 13y = 1$, with the extended algorithm.
2. Does $6x + 15y = 9$ have an integer solution? Does $6x + 15y = 10$?
3. Compute $\operatorname{lcm}(21, 6)$ with @prop:gcd-times-lcm.
4. Prove that if $\gcd(a, b) = 1$, then $\gcd(a, a + b) = 1$.
:::
