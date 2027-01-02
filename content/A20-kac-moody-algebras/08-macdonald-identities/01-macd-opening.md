---
title: Signs that cancel
---

Multiply out $(1 - q)(1 - q^2)(1 - q^3)\cdots$ by hand. Almost every coefficient is $0$, and the others are $\pm 1$. The cube shows a second pattern.

## Euler's product

We work in the ring $\mathbb{Z}[\![q]\!]$ of formal power series. Put
$$ \varphi(q) = \prod_{n \ge 1} (1 - q^n) . $$ {#eq:macd-phi}
The product is defined. For $n > N$ the factor $1 - q^n$ is $1$ modulo $q^{N+1}$. So up to $q^N$ the infinite product agrees with the finite product of the factors with $n \le N$, and we take its coefficients as the coefficients of $\varphi$. We use this rule for every infinite product in this chapter: each coefficient must come from finitely many factors.

To expand $\prod_{n \le k}(1 - q^n)$, choose from each factor either $1$ or $-q^n$. A choice with the product $\pm q^k$ is a set of distinct numbers $n_1 > n_2 > \dots > n_s$ with the sum $k$, and its sign is $(-1)^s$. So the coefficient of $q^k$ in $\varphi$ is
$$ E(k) - O(k) , $$
where $E(k)$ and $O(k)$ count the partitions of $k$ into an even and into an odd number of distinct parts. The table lists these partitions for $k \le 7$.

| $k$ | One part | Two parts | Three parts | Coefficient |
| --- | --- | --- | --- | --- |
| $1$ | $1$ | | | $-1$ |
| $2$ | $2$ | | | $-1$ |
| $3$ | $3$ | $2 + 1$ | | $0$ |
| $4$ | $4$ | $3 + 1$ | | $0$ |
| $5$ | $5$ | $4 + 1$, $3 + 2$ | | $1$ |
| $6$ | $6$ | $5 + 1$, $4 + 2$ | $3 + 2 + 1$ | $0$ |
| $7$ | $7$ | $6 + 1$, $5 + 2$, $4 + 3$ | $4 + 2 + 1$ | $1$ |

If we go on in the same way, we get
$$ \varphi(q) = 1 - q - q^2 + q^5 + q^7 - q^{12} - q^{15} + q^{22} + q^{26} - q^{35} - q^{40} + \cdots , $$ {#eq:macd-euler-expansion}
where every power of $q$ below $q^{40}$ that is not shown has the coefficient $0$. The exponents come in pairs $1, 2$, then $5, 7$, then $12, 15$, then $22, 26$, and the signs of the pairs alternate. The differences inside the pairs are $1, 2, 3, 4$. Partitions into distinct parts are many: there are $10$ for $k = 10$, and $E(10) = O(10) = 5$. So the near balance of $E(k)$ and $O(k)$ needs a reason.

## The cube

Now take $\varphi(q)^3$. Its coefficient of $q^k$ is the sum of $c_a c_b c_d$ over the ordered triples with $a + b + d = k$, where $c_0, c_1, c_2, \dots = 1, -1, -1, 0, 0, 1, \dots$ are the coefficients of $\varphi$. For $k = 2$ the triples are the $3$ orders of $(2, 0, 0)$, with the value $c_2 = -1$, and the $3$ orders of $(1, 1, 0)$, with the value $c_1^2 = 1$. So the coefficient is $-3 + 3 = 0$. For $k = 3$ the $6$ orders of $(2, 1, 0)$ give $6c_2c_1 = 6$, the triple $(1, 1, 1)$ gives $c_1^3 = -1$, and $(3, 0, 0)$ gives $0$, since $c_3 = 0$. So the coefficient is $5$. In the same way,
$$ \varphi(q)^3 = 1 - 3q + 5q^3 - 7q^6 + 9q^{10} - 11q^{15} + 13q^{21} - 15q^{28} + \cdots , $$ {#eq:macd-cube-expansion}
where every power below $q^{36}$ that is not shown has the coefficient $0$. The exponents $0, 1, 3, 6, 10, \dots$ are the triangular numbers $j(j + 1)/2$, and the coefficients are the odd numbers with alternating signs. @fig:macd-opening shows both series up to $q^{30}$.

Where do these numbers come from? Both patterns come from one identity with two variables, the denominator identity of $\widehat{\mathfrak{sl}}_2$ (@eq:wkch-opening). The exponents of its sum lie on a parabola (@fig:wkch-opening). Euler's exponents are the values of $a + 2b$ at the points $(a, b)$ of this parabola, and the triangular numbers are the values of $a$.

The program `examples/A20/macdonald` computes both sides of each identity of this chapter as truncated series with exact integer coefficients. Its function `Euler` multiplies the factors of @eq:macd-phi one at a time.

```go file=examples/A20/macdonald/macdonald.go region=euler
// Euler returns φ(q) = Π_{n>=1} (1 - q^n) up to q^N.
func Euler(n int) Series {
    s := One(n)
    for k := 1; k <= n; k++ {
        s.MulBinom(-1, k)
    }
    return s
}

// Pentagonal returns Σ_{j in Z} (-1)^j q^{j(3j-1)/2} up to q^N.
func Pentagonal(n int) Series {
    s := make(Series, n+1)
    for j := -n; j <= n; j++ {
        if e := j * (3*j - 1) / 2; e <= n {
            s[e] = add(s[e], sign(j))
        }
    }
    return s
}

```

::: check chk:macd-opening
1. List the partitions of $8$ into distinct parts, and find the coefficient of $q^8$ in $\varphi(q)$.
2. Find the coefficient of $q^4$ in $\varphi(q)^3$ from the coefficients $c_0, \dots, c_4$ of $\varphi$.
:::
