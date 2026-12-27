---
title: Euclid's algorithm as a continued fraction
---

Euclid's algorithm on 67 and 29 runs as follows:
$$
\begin{aligned} 67 &= 2 \cdot 29 + 9, & 29 &= 3 \cdot 9 + 2, & 9 &= 4 \cdot 2 + 1, & 2 &= 2 \cdot 1 + 0 . \end{aligned}
$$
Each step gives $\frac{a}{b} = q + \frac{r}{b} = q + 1 \big/ \frac{b}{r}$. So $\frac{67}{29} = 2 + 1 \big/ \frac{29}{9}$, then $\frac{29}{9} = 3 + 1 \big/ \frac{9}{2}$, then $\frac{9}{2} = 4 + \frac{1}{2}$. Put together, these give the expansion in the chapter opening.

::: definition def:cfr-continued-fraction (Continued fraction)
Let $a_0$ be a real number and let $a_1, \dots, a_n$ be real numbers with $a_i \geq 1$. The value of the **continued fraction** $[a_0; a_1, \dots, a_n]$ is defined by recursion on $n$:
$$
[a_0] = a_0, \qquad [a_0; a_1, \dots, a_n] = a_0 + \frac{1}{[a_1; a_2, \dots, a_n]} .
$$
It is a simple continued fraction if all the $a_i$ are integers.
:::

::: lean def:cfr-continued-fraction
:::

The recursion also gives $[a_0; a_1, \dots, a_n] = [a_0; \dots, a_{n-2}, a_{n-1} + 1/a_n]$, by induction on $n$. So $67/29 = [2; 3, 4, 2]$. A continued fraction with integer entries is a rational number. Conversely, each real number has an expansion, found by taking the integer part and turning the rest upside down.

::: definition def:cfr-partial-quotient (Partial quotients)
Let $x$ be a real number. Put $x_0 = x$. For $k \geq 0$, let $a_k = \lfloor x_k \rfloor$, and if $x_k \neq a_k$, let $x_{k+1} = 1/(x_k - a_k)$. The integers $a_k$ are the **partial quotients** of $x$, and the numbers $x_k$ are its complete quotients. If some $x_n$ is an integer, the process stops there.
:::

::: lean def:cfr-partial-quotient
:::

Since $0 < x_k - a_k < 1$, each $x_{k+1} > 1$, so $a_k \geq 1$ for $k \geq 1$. The definition gives $x_k = a_k + 1/x_{k+1}$, so
$$
x = [a_0; a_1, \dots, a_{k-1}, x_k]
$$
for each $k$ for which $x_k$ is defined. For a rational $x = a/b$ with $b > 0$, the steps are the steps of Euclid's algorithm. The integer part of $a/b$ is the quotient $q$ of the division $a = qb + r$, and $1/(a/b - q) = b/r$.

::: algorithm alg:cfr-expand (The expansion of a rational number)
1. given integers $a$ and $b > 0$
2. while $b \neq 0$
3. | let $q = \lfloor a/b \rfloor$ and $r = a - qb$
4. | output $q$
5. | replace $(a, b)$ with $(b, r)$
:::

The floor matters for negative numbers: $-7/3 = -3 + 2/3$, so $-7/3 = [-3; 1, 2]$. The Go package `contfrac` follows the algorithm. Go rounds integer division toward zero, so the code corrects the quotient of a negative $a$.

```go file=examples/T1/contfrac/contfrac.go region=expand
// Expand returns the partial quotients of a/b for b > 0, by Euclid's
// algorithm. The last partial quotient is at least 2 unless a/b is an integer.
func Expand(a, b int64) []int64 {
    var out []int64
    for b != 0 {
        q := a / b
        if a%b != 0 && a < 0 {
            q-- // Go rounds toward zero; we want the floor
        }
        out = append(out, q)
        a, b = b, a-q*b
    }
    return out
}
```

::: proposition prop:cfr-rational-finite (Finite expansions are the rationals)
The expansion of a real number $x$ stops if and only if $x$ is rational. A rational number has exactly two expansions as a finite simple continued fraction. The expansion of @def:cfr-partial-quotient ends with $a_n \geq 2$ or has $n = 0$, and the other one is $[a_0; a_1, \dots, a_n - 1, 1]$.
:::

::: proof
If $x = a/b$ is rational, the steps are Euclid's algorithm on $a$ and $b$, and the remainders decrease, so they reach 0. If $x$ is irrational, then each $x_k$ is irrational, since $x_k = a_k + 1/x_{k+1}$. So no $x_k$ is an integer, and the expansion never stops. If it stops at $x_n = a_n$ with $n \geq 1$, then $a_n = x_n > 1$, so $a_n \geq 2$. The identity $a_n = (a_n - 1) + 1/1$ gives the second expansion.

For uniqueness, let $x = [b_0; b_1, \dots, b_m]$ with integers $b_i$, $b_i \geq 1$ for $i \geq 1$, and $b_m \geq 2$ if $m \geq 1$. Then $y = [b_1; \dots, b_m] > 1$, by induction on $m$. So $x = b_0 + 1/y$ with $0 < 1/y < 1$, and $b_0 = \lfloor x \rfloor = a_0$ and $y = x_1$. By induction on $m$, $(b_1, \dots, b_m) = (a_1, \dots, a_n)$. An expansion ending in 1 becomes one ending in an entry $\geq 2$ when we merge its last two entries, so there are no others.
:::

::: lean prop:cfr-rational-finite
:::

::: check chk:cfr-finite
1. Expand $43/19$ and $19/43$ as continued fractions. How do the two expansions differ?
2. Compute the value of $[1; 2, 3, 4]$.
3. Give both finite expansions of $5/3$.
:::
