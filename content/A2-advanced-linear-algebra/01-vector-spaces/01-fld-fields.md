---
title: Fields
---

A1 defined a field in Section 4.7 (@def:field). It is a set $F$ with an addition and a multiplication that obey the usual rules, and in which each nonzero element has an inverse. The fields of A1 were $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{F}_2$. This section builds a finite field for each prime, and some fields between $\mathbb{Q}$ and $\mathbb{C}$. It then looks at the one number that tells two kinds of fields apart, the characteristic.

## The integers modulo n

Fix a whole number $n \ge 2$. Two integers are congruent modulo $n$ when their difference is a multiple of $n$ (@def:congruence). Each integer is congruent to exactly one of the remainders $0, 1, \dots, n - 1$. Let $\mathbb{Z}/n\mathbb{Z}$ be the set of these remainders. To add or multiply two remainders, add or multiply them as integers and keep the remainder of the result. For $n = 5$, we get $3 + 4 = 2$ and $3 \cdot 4 = 2$, since $7$ and $12$ both leave the remainder 2.

The rules of a field that do not involve inverses hold in $\mathbb{Z}/n\mathbb{Z}$. They hold in $\mathbb{Z}$, and the remainder of a sum or a product depends only on the remainders of the terms (F1, Chapter 9). The remainder 0 is the zero, 1 is the one, and the negative of $a \neq 0$ is $n - a$. Only the inverses can fail, and the next theorem says exactly when they do.

::: theorem thm:fld-fp-field (The integers modulo n)
The set $\mathbb{Z}/n\mathbb{Z}$ is a field exactly when $n$ is a prime.
:::

::: proof
Suppose first that $n$ is not a prime, so $n = ab$ with $1 < a, b < n$. Then $a$ and $b$ are nonzero elements of $\mathbb{Z}/n\mathbb{Z}$, and $ab = 0$. If $a$ had an inverse $c$, then $b = (ca)b = c(ab) = c \cdot 0 = 0$, which is false. So $a$ has no inverse, and $\mathbb{Z}/n\mathbb{Z}$ is not a field.

Suppose now that $n = p$ is a prime, and let $a$ be one of $1, \dots, p - 1$. The only positive divisors of $p$ are 1 and $p$, and $p$ does not divide $a$, so $\gcd(a, p) = 1$. Bézout's identity (@thm:bezout) gives integers $s$ and $t$ with $sa + tp = 1$. Modulo $p$ this says $sa = 1$, so the remainder of $s$ is an inverse of $a$.
:::

::: lean thm:fld-fp-field
:::

For a prime $p$ we write $\mathbb{F}_p$ for the field $\mathbb{Z}/p\mathbb{Z}$. @fig:fld-f5-tables shows the two tables of $\mathbb{F}_5$. Each row of the addition table holds each element once, since $x \mapsto a + x$ has the inverse $x \mapsto x - a$. The same holds for the rows $a \neq 0$ of the multiplication table, and this is the existence of inverses in another form: the 1 appears once in each such row.

::: figure fig:fld-f5-tables {fig=a2-fld-f5-tables width=0.9}
The field $\mathbb{F}_5$. (a) The sum $a + b$ in row $a$ and column $b$. (b) The product $ab$. Each value has its own colour. Each row except the row of 0 in (b) holds each value once, and the 1 in each nonzero row of (b), circled, marks the inverse: $2 \cdot 3 = 1$ and $4 \cdot 4 = 1$.
:::

The proof of @thm:fld-fp-field also computes inverses, and the method works for any modulus $n$. The extended Euclidean algorithm of F1 finds $s$ and $t$ with $sa + tn = \gcd(a, n)$, and we keep only $s$. When $\gcd(a, n) = 1$, the remainder of $s$ is the inverse of $a$ modulo $n$. For a prime $n = p$ this holds for every $a$ from 1 to $p - 1$. The algorithm keeps two remainders $r_0$ and $r_1$, and numbers $s_0$, $s_1$ with $r_i \equiv s_i a \pmod n$. At the start $r_0 = n = 0 \cdot a$ and $r_1 = a = 1 \cdot a$. Each step replaces the pair by $r_1$ and the remainder $r_0 - qr_1$, and the same combination of $s_0$ and $s_1$ keeps the relation true.

::: algorithm alg:fld-inverse-mod-p (Inverse modulo n)
1. set $(r_0, r_1) = (n, a)$ and $(s_0, s_1) = (0, 1)$
2. while $r_1 \neq 0$
3. | let $q$ be the quotient of $r_0$ by $r_1$
4. | replace $(r_0, r_1)$ by $(r_1, r_0 - qr_1)$ and $(s_0, s_1)$ by $(s_1, s_0 - qs_1)$
5. if $r_0 \neq 1$, report that $a$ has no inverse
6. return the remainder of $s_0$ modulo $n$
:::

::: lean alg:fld-inverse-mod-p
:::

```go file=examples/A2/field/field.go region=inverse
r0, r1 := n, ((a%n)+n)%n     // remainders
s0, s1 := int64(0), int64(1) // r_i = s_i a modulo n
for r1 != 0 {
    q := r0 / r1
    r0, r1 = r1, r0-q*r1
    s0, s1 = s1, s0-q*s1
}
if r0 != 1 { // r0 is gcd(a, n)
    return 0, ErrNotInvertible
}
return ((s0 % n) + n) % n, nil
```

::: example ex:fld-inverse-3-mod-7 (The inverse of 3 in the field with seven elements)
Take $n = 7$ and $a = 3$. The remainders are $7, 3, 1, 0$ with the quotients $2$ and $3$. The coefficients are $s_0 = 0$, $s_1 = 1$, then $0 - 2 \cdot 1 = -2$, then $1 - 3 \cdot (-2) = 7$. The loop stops with $r_0 = 1$ and $s_0 = -2$, so the inverse is $-2 \equiv 5$. Check: $3 \cdot 5 = 15 = 2 \cdot 7 + 1$.
:::

As in F1, the number of steps is at most a constant times the number of digits of $n$, so inverses are cheap even modulo primes with hundreds of digits.

## Fields inside the complex numbers

A subset of a field that contains 0 and 1 and is closed under the four operations is a field by itself, a subfield. Here are two examples that we use again in this chapter.

::: example ex:fld-q-sqrt2 (The field of the numbers a + b√2)
Let $\mathbb{Q}(\sqrt{2})$ be the set of the real numbers $a + b\sqrt{2}$ with $a$, $b$ in $\mathbb{Q}$. Sums and products stay in the set:
$$ (a + b\sqrt{2})(c + d\sqrt{2}) = (ac + 2bd) + (ad + bc)\sqrt{2} . $$
For the inverse of $a + b\sqrt{2} \neq 0$, multiply above and below by $a - b\sqrt{2}$:
$$ \frac{1}{a + b\sqrt{2}} = \frac{a}{a^2 - 2b^2} - \frac{b}{a^2 - 2b^2}\sqrt{2} . $$ {#eq:fld-inverse-sqrt2}
The denominator is not zero. If $a^2 = 2b^2$ with $b \neq 0$, then $(a/b)^2 = 2$, and $\sqrt{2}$ would be rational, which F1 proved false. So $\mathbb{Q}(\sqrt{2})$ is a subfield of $\mathbb{R}$. For example, $1/(1 + \sqrt{2}) = -1 + \sqrt{2}$.
:::

::: example ex:fld-rational-functions (Rational functions)
For a field $F$, let $F[x]$ be the set of polynomials $a_0 + a_1x + \dots + a_nx^n$ with coefficients in $F$. It is not a field, since $x$ has no inverse in it. The quotients $p/q$ of polynomials with $q \neq 0$ form a field $F(x)$, the field of [rational functions]{.idx}. Two quotients $p/q$ and $r/s$ are equal when $ps = qr$, and they add and multiply as fractions do. In $F(x)$ the inverse of $x$ is $1/x$.
:::

## The characteristic

In $\mathbb{F}_2$ we have $1 + 1 = 0$, and in $\mathbb{F}_5$ we have $1 + 1 + 1 + 1 + 1 = 0$. In $\mathbb{Q}$ no sum of ones is zero. For a positive integer $m$, write $m \cdot 1$ for the sum of $m$ copies of $1$.

::: definition def:fld-characteristic (Characteristic)
The **characteristic** $\operatorname{char} F$ of a field $F$ is the least positive integer $m$ with $m \cdot 1 = 0$. If no such $m$ exists, the characteristic is 0.
:::

::: lean def:fld-characteristic
:::

So $\operatorname{char} \mathbb{F}_p = p$, and $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, $\mathbb{Q}(\sqrt{2})$ and $\mathbb{Q}(x)$ have characteristic 0. The field $\mathbb{F}_p(x)$ is infinite but has characteristic $p$.

::: proposition prop:fld-char-prime (The characteristic is 0 or a prime)
The characteristic of a field is 0 or a prime. If $\operatorname{char} F = p > 0$, then $p \cdot a = 0$ for each $a$ in $F$.
:::

::: proof
Let $m = \operatorname{char} F > 0$. Then $m \ge 2$, since $1 \cdot 1 = 1 \neq 0$. If $m = ab$ with $1 < a, b < m$, then $(a \cdot 1)(b \cdot 1) = m \cdot 1 = 0$, by the distributive law. A product of two elements of a field is zero only when one of them is zero, because we can multiply by the inverse of the other. So $a \cdot 1 = 0$ or $b \cdot 1 = 0$, and both contradict the choice of $m$ as the least. So $m$ is a prime. Finally, $p \cdot a = (p \cdot 1)a = 0$.
:::

::: lean prop:fld-char-prime
:::

In characteristic 2 the rule $1 + 1 = 0$ gives $a + a = 0$ and $-a = a$ for each $a$, so subtraction is addition. This is why the codes of A1 could add and subtract bits with one operation. It also breaks some proofs that divide by 2. Over $\mathbb{R}$, each square matrix is the sum of a symmetric and a skew matrix, $A = \frac12(A + A^{\mathsf T}) + \frac12(A - A^{\mathsf T})$, but over $\mathbb{F}_2$ the fraction $\frac12$ does not exist.

::: pitfall pit:fld-char-not-size (The characteristic is not the size)
A field of characteristic $p$ need not have $p$ elements, and it need not be finite. The field $\mathbb{F}_2(x)$ is infinite with characteristic 2. @sec:fld-change-of-field shows that a finite field of characteristic $p$ has $p^n$ elements for some $n$, and @exr:fld-four-elements builds one with four elements. It is not $\mathbb{Z}/4\mathbb{Z}$, which is no field.
:::

The multiples $m \cdot 1$ form the smallest part of a field. In characteristic $p$ they are $0, 1, \dots, (p - 1) \cdot 1$, and they add and multiply as the remainders modulo $p$ do, so they form a copy of $\mathbb{F}_p$ inside $F$. In characteristic 0 they form a copy of $\mathbb{Z}$, and the quotients $(m \cdot 1)(k \cdot 1)^{-1}$ form a copy of $\mathbb{Q}$.

::: definition def:fld-prime-field (Prime field)
The **prime field** of a field $F$ is the set of the quotients $(m \cdot 1)(k \cdot 1)^{-1}$ with integers $m$, $k$ and $k \cdot 1 \neq 0$. It is the smallest subfield of $F$, and it is a copy of $\mathbb{F}_p$ when $\operatorname{char} F = p$ and a copy of $\mathbb{Q}$ when $\operatorname{char} F = 0$.
:::

::: lean def:fld-prime-field
:::

Each subfield contains 1, and so all these quotients; this is why the prime field is the smallest one. So every field contains a copy of $\mathbb{F}_p$ or of $\mathbb{Q}$, and @sec:fld-change-of-field uses this to count the elements of a finite field.

::: check chk:fld-fields
1. In $\mathbb{F}_7$, compute $5 + 4$, $5 \cdot 4$, $-3$ and $3^{-1}$.
2. Find the inverse of $1 + \sqrt{2}$ and of $3 - 2\sqrt{2}$ in $\mathbb{Q}(\sqrt{2})$.
3. Why does $2$ have no inverse in $\mathbb{Z}/6\mathbb{Z}$? Which elements of $\mathbb{Z}/6\mathbb{Z}$ have inverses?
:::
