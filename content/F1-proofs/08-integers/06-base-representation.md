---
title: Representation in base b
---

When you write 2026, you mean two thousands, no hundreds, two tens and six ones:
$$ 2026 = 2 \cdot 10^3 + 0 \cdot 10^2 + 2 \cdot 10 + 6 . $$
Each digit is one of $0, 1, \dots, 9$, and its place says which power of 10 it counts. Nothing in this idea needs the number 10. A computer uses powers of 2 and only the digits 0 and 1; a clock uses 60 for the minutes and the seconds. This section proves that every base $b \geq 2$ works, and that the digits are unique, with the division algorithm as the tool.

## Digits in base b

::: definition def:base-representation (Representation in base b)
Let $b \geq 2$ be an integer, and let $n \geq 1$. A **base representation** of $n$ in base $b$ is an equation
$$ n = d_k b^k + d_{k-1} b^{k-1} + \dots + d_1 b + d_0 $$
with integers $d_i$, the digits, such that $0 \leq d_i < b$ for each $i$ and $d_k \neq 0$. We write $n = (d_k d_{k-1} \dots d_0)_b$.
:::

::: lean def:base-representation
:::

The condition $d_k \neq 0$ excludes leading zeros, which would make the digits not unique. In base 10 we drop the subscript and write 2026. In base 2 the digits are 0 and 1, the bits. @fig:base-two-blocks shows 13 in base 2: as blocks of 8, 4, 2 and 1, it uses the 8, the 4 and the 1, so $13 = (1101)_2$.

::: figure fig:base-two-blocks {fig=f1-base-two-blocks width=0.6}
Thirteen in base 2. The blocks have $2^3 = 8$, $2^2 = 4$, 2 and 1 squares; the dashed block is not used. The digits, from the left, are 1, 1, 0 and 1, so $13 = 1 \cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = (1101)_2$.
:::

How do you find the digits? Look at the last one. All terms of the sum except $d_0$ are multiples of $b$:
$$ n = (d_k b^{k-1} + \dots + d_1) \, b + d_0 , \qquad 0 \leq d_0 < b . $$
This is a division of $n$ by $b$, so by @thm:division-algorithm the last digit $d_0$ is the remainder $n \bmod b$, and the quotient is the number $(d_k \dots d_1)_b$ with the last digit removed. Divide the quotient by $b$ again to get $d_1$, and so on, until the quotient is 0.

::: example ex:div-to-base (Changing the base)
1. 13 in base 2: $13 = 6 \cdot 2 + 1$, $6 = 3 \cdot 2 + 0$, $3 = 1 \cdot 2 + 1$, $1 = 0 \cdot 2 + 1$. The remainders, from the last to the first, give $13 = (1101)_2$.
2. 100 in base 3: $100 = 33 \cdot 3 + 1$, $33 = 11 \cdot 3 + 0$, $11 = 3 \cdot 3 + 2$, $3 = 1 \cdot 3 + 0$, $1 = 0 \cdot 3 + 1$. So $100 = (10201)_3$. Check: $81 + 0 + 18 + 0 + 1 = 100$.
3. 255 in base 16, with the digits $0, \dots, 9, A, \dots, F$ for 0 to 15: $255 = 15 \cdot 16 + 15$, so $255 = (FF)_{16}$.
4. 1000 in base 7: $1000 = 142 \cdot 7 + 6$, $142 = 20 \cdot 7 + 2$, $20 = 2 \cdot 7 + 6$, $2 = 0 \cdot 7 + 2$. So $1000 = (2626)_7$.
:::

::: algorithm alg:to-base (Digits in base b)
1. given $n \in \mathbb{N}$ and a base $b \geq 2$
2. set $d_0 = n \bmod b$, replace $n$ with the quotient of $n$ on division by $b$, and set $i = 0$
3. while $n \neq 0$
4. | set $i = i + 1$ and $d_i = n \bmod b$, and replace $n$ with the quotient of $n$ on division by $b$
5. return the digits $d_i, d_{i-1}, \dots, d_0$
:::

::: lean alg:to-base
:::

The Go function `ToBase` follows the algorithm. It collects the digits from the right and reverses them at the end.

```go file=examples/F1/base/base.go region=to-base
digits := []uint64{n % b}
for n >= b {
    n /= b
    digits = append(digits, n%b) // the next digit, from the right
}
// reverse, so that the most significant digit comes first
for i, j := 0, len(digits)-1; i < j; i, j = i+1, j-1 {
    digits[i], digits[j] = digits[j], digits[i]
}
return digits
```

The other direction, from digits to the number, is Horner's rule. Read the digits from the left. Start with 0, and for each digit multiply by $b$ and add the digit. For $(1101)_2$ this gives $0 \to 1 \to 3 \to 6 \to 13$. The rule uses $k$ multiplications for $k + 1$ digits, and no powers of $b$.

```go file=examples/F1/base/base.go region=from-base
var n uint64
for _, d := range digits {
    n = n*b + d // shift one place left, then add the digit
}
return n
```

## Existence and uniqueness

Chapter 7 proved that each $n \geq 1$ is a sum of distinct powers of 2 (@ex:ind-powers-of-two). That is the existence of the base 2 representation. Here is the full theorem, for each base.

::: proposition prop:base-representation-unique (Base representation)
Let $b \geq 2$. Each integer $n \geq 1$ has exactly one base representation in base $b$.
:::

::: proof
We use strong induction on $n$ (@thm:strong-induction), from $n = 1$. Let $P(n)$ say that $n$ has exactly one representation in base $b$.

Let $n \geq 1$, and assume $P(m)$ for each $m$ with $1 \leq m < n$. Divide: $n = qb + r$ with $0 \leq r < b$. Since $b \geq 2$, we have $0 \leq q \leq n/2 < n$.

Existence. If $q = 0$, then $n = r$ with $1 \leq r < b$, and $n = (r)_b$ is a representation with one digit. If $q \geq 1$, then by the induction hypothesis $q = (e_j \dots e_0)_b$, and
$$ n = qb + r = e_j b^{j+1} + \dots + e_0 b + r , $$
which is a representation $n = (e_j \dots e_0 r)_b$, since $0 \leq r < b$ and $e_j \neq 0$.

Uniqueness. Let $n = (d_k \dots d_0)_b$ be any representation. As we saw above the theorem, $n = (d_k b^{k-1} + \dots + d_1) b + d_0$ with $0 \leq d_0 < b$, so by the uniqueness in @thm:division-algorithm, $d_0 = r$, and $d_k b^{k-1} + \dots + d_1 = q$. If $k = 0$, then $q = 0$. If $k \geq 1$, then $q = (d_k \dots d_1)_b$ is a representation of $q$, so $q \geq 1$. By the induction hypothesis $q$ has one representation, so the digits $d_k, \dots, d_1$ are determined by $q$. In both cases all the digits are determined by $n$, so $n$ has only one representation.
:::

::: lean prop:base-representation-unique
:::

The proof has no separate base case. For $n = 1$, or any $n < b$, the induction hypothesis is not used: the quotient is 0, and the argument works directly.

A consequence is a count of the digits. The number $n$ has $k + 1$ digits in base $b$ exactly when $b^k \leq n < b^{k+1}$. The largest number with $k + 1$ digits is $(b - 1)(b^k + \dots + b + 1) = b^{k+1} - 1$ by the geometric sum (@prop:finite-geometric-sum), and the smallest is $(10 \dots 0)_b = b^k$. So a number with 30 decimal digits has about $30 / \log_{10} 2 \approx 100$ binary digits. Euclid's algorithm on numbers with $k$ digits makes at most about $2 \log_2 10 \cdot k < 7k$ divisions by @prop:div-euclid-halving: its cost grows with the number of digits, not with the size of the numbers.

::: example ex:div-parity-last-digit (Reading divisibility from the digits)
In base 10, $n = 10 m + d_0$ with $m$ the number without its last digit. Since $2 \mid 10$ and $5 \mid 10$, the number $n$ is divisible by 2 if and only if $d_0$ is, by @prop:divides-rules, part 3; the same holds for 5 and for 10. In base 2, the last digit is $n \bmod 2$, so $n$ is even exactly when its last bit is 0. Chapter 9 finds the tests for 3, 9 and 11 with congruences.
:::

::: pitfall pit:div-digit-order
The repeated divisions of @alg:to-base produce the digits from the right: the first remainder is the last digit. Writing them in the order in which they appear gives the digits in reverse, and $13$ would become $(1011)_2 = 11$. Also check that each digit is less than $b$: "$(132)_3$" is not a representation in base 3, since 3 is not a digit in base 3.
:::

::: check chk:div-bases
1. Write 45 in base 2 and in base 5.
2. Convert $(2101)_3$ and $(777)_8$ to base 10 with Horner's rule.
3. How many digits does $2^{20}$ have in base 2? In base 4?
:::
