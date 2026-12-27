---
title: The Jacobi symbol
---

The method of @sec:rcp-statement factors the top number at every step. For numbers with hundreds of digits that is not possible. Jacobi's extension of the symbol removes the factoring: the law holds for odd tops and bottoms that are not prime, so we can flip without factoring.

::: definition def:rcp-jacobi
Let $n$ be an odd positive integer with prime factors $n = p_1 p_2 \cdots p_r$, repeated as often as they divide $n$. For an integer $a$, the **Jacobi symbol** is
$$
\left(\frac{a}{n}\right) = \left(\frac{a}{p_1}\right) \left(\frac{a}{p_2}\right) \cdots \left(\frac{a}{p_r}\right),
$$
a product of Legendre symbols, with $\left(\frac{a}{1}\right) = 1$.
:::

::: lean def:rcp-jacobi
:::

For a prime $n$ it is the Legendre symbol. For example, $\left(\frac{2}{15}\right) = \left(\frac{2}{3}\right)\left(\frac{2}{5}\right) = (-1)(-1) = 1$.

::: pitfall pit:rcp-jacobi-not-square (A Jacobi symbol 1 does not give a square)
If $\left(\frac{a}{n}\right) = -1$, then $a$ is a nonresidue modulo some $p_i$, so it is not a square modulo $n$. But $\left(\frac{a}{n}\right) = 1$ does not make $a$ a square. The squares of units modulo 15 are 1 and 4, so 2 is not a square modulo 15, although $\left(\frac{2}{15}\right) = 1$. Two minus signs cancel.
:::

## The rules

Two facts about odd numbers $u$ and $v$ carry the rules from primes to all odd numbers:
$$
\frac{uv - 1}{2} \equiv \frac{u - 1}{2} + \frac{v - 1}{2}, \qquad \frac{u^2 v^2 - 1}{8} \equiv \frac{u^2 - 1}{8} + \frac{v^2 - 1}{8} \pmod 2.
$$
For the first, $(uv - 1) - (u - 1) - (v - 1) = (u - 1)(v - 1)$ is divisible by 4. For the second, $(u^2 - 1)(v^2 - 1)$ is divisible by $8 \cdot 8$. By induction, $\frac{n - 1}{2} \equiv \sum_i \frac{p_i - 1}{2}$ and $\frac{n^2 - 1}{8} \equiv \sum_i \frac{p_i^2 - 1}{8}$ modulo 2.

::: proposition prop:rcp-jacobi-rules (Rules for the Jacobi symbol)
Let $m$ and $n$ be odd positive integers, and $a$, $b$ integers.

1. $\left(\frac{a}{n}\right)$ depends only on $a$ modulo $n$. It is 0 when $\gcd(a, n) > 1$, and $\pm 1$ otherwise.
2. $\left(\frac{ab}{n}\right) = \left(\frac{a}{n}\right)\left(\frac{b}{n}\right)$ and $\left(\frac{a}{mn}\right) = \left(\frac{a}{m}\right)\left(\frac{a}{n}\right)$.
3. $\left(\frac{-1}{n}\right) = (-1)^{(n-1)/2}$ and $\left(\frac{2}{n}\right) = (-1)^{(n^2-1)/8}$.
:::

::: proof
Parts 1 and 2 follow from the same rules for each Legendre symbol and from the definition. For part 3, $\left(\frac{-1}{n}\right) = \prod_i (-1)^{(p_i-1)/2} = (-1)^{\sum_i (p_i - 1)/2} = (-1)^{(n-1)/2}$, by @thm:qres-supplements and the first fact. The second fact gives the formula for 2 in the same way.
:::

::: lean prop:rcp-jacobi-rules
:::

::: theorem thm:rcp-jacobi-reciprocity (Reciprocity for the Jacobi symbol)
Let $m$ and $n$ be odd positive integers with $\gcd(m, n) = 1$. Then
$$
\left(\frac{m}{n}\right) \left(\frac{n}{m}\right) = (-1)^{\frac{m-1}{2} \cdot \frac{n-1}{2}}.
$$
:::

::: proof
Write $m = p_1 \cdots p_r$ and $n = q_1 \cdots q_s$ with primes, all $p_i \neq q_j$. By part 2 of @prop:rcp-jacobi-rules and @thm:rcp-reciprocity,
$$
\left(\frac{m}{n}\right) \left(\frac{n}{m}\right) = \prod_{i,j} \left(\frac{p_i}{q_j}\right)\left(\frac{q_j}{p_i}\right) = (-1)^{E}, \qquad E = \sum_{i,j} \frac{p_i - 1}{2} \cdot \frac{q_j - 1}{2} = \Bigl(\sum_i \frac{p_i - 1}{2}\Bigr) \Bigl(\sum_j \frac{q_j - 1}{2}\Bigr).
$$
By the first fact, $E \equiv \frac{m-1}{2} \cdot \frac{n-1}{2} \pmod 2$.
:::

::: lean thm:rcp-jacobi-reciprocity
:::

## The algorithm

With these rules, a Jacobi symbol is computed like a greatest common divisor: reduce, take out the factors 2, and flip.

::: algorithm alg:rcp-jacobi (The Jacobi symbol by reciprocity)
1. given an odd $n > 0$ and an integer $a$
2. let $a = a \bmod n$ and $t = 1$
3. while $a \neq 0$
4. | while $a$ is even, replace $a$ with $a/2$, and change the sign of $t$ if $n \equiv 3$ or $5 \pmod 8$
5. | exchange $a$ and $n$; change the sign of $t$ if both are $\equiv 3 \pmod 4$
6. | replace $a$ with $a \bmod n$
7. return $t$ if $n = 1$, and 0 otherwise
:::

Step 4 uses $\left(\frac{2}{n}\right)$, step 5 uses @thm:rcp-jacobi-reciprocity, and step 6 uses part 1 of @prop:rcp-jacobi-rules. When the loop ends, $n$ is $\gcd(a, n)$ of the input, so the answer is 0 exactly when this is not 1. The bottom number at least halves in two rounds. Let $n$ be the bottom at the start of a round and $a'$ the odd part of the top. After this round the bottom is $a'$ and the top is $n \bmod a'$. After the next round the bottom is at most $n \bmod a'$, which is less than $a'$ and at most $n - a'$, hence less than $n/2$. So the algorithm needs about $2 \log_2 n$ rounds, like Euclid's algorithm. The package `qres` implements it.

```go file=examples/T1/qres/jacobi.go region=jacobi
    a %= n
    t := 1
    for a != 0 {
        for a%2 == 0 {
            a /= 2
            if r := n % 8; r == 3 || r == 5 {
                t = -t // (2/n) = -1
            }
        }
        a, n = n, a // reciprocity
        if a%4 == 3 && n%4 == 3 {
            t = -t
        }
        a %= n
    }
    if n == 1 {
        return t
    }
    return 0 // gcd(a, n) > 1
```

::: example ex:rcp-jacobi-1001
Compute $\left(\frac{1001}{9907}\right)$, where 9907 is a prime and $1001 = 7 \cdot 11 \cdot 13$. We never use this factorization. Since $1001 \equiv 1 \pmod 4$, flip: $\left(\frac{9907}{1001}\right) = \left(\frac{898}{1001}\right)$. Then $898 = 2 \cdot 449$ and $1001 \equiv 1 \pmod 8$, so this is $\left(\frac{449}{1001}\right)$. The next flips exchange $449$ and $1001$, then $103$ and $449$, then $37$ and $103$, then $29$ and $37$. In each pair at least one number is $\equiv 1 \pmod 4$, so no sign changes:
$$
\left(\frac{449}{1001}\right) = \left(\frac{103}{449}\right) = \left(\frac{37}{103}\right) = \left(\frac{29}{37}\right) = \left(\frac{8}{29}\right) = \left(\frac{2}{29}\right)^3 = -1,
$$
since $29 \equiv 5 \pmod 8$. So 1001 is not a square modulo 9907. @fig:rcp-jacobi-steps compares the steps with Euclid's algorithm for the same pair.
:::

::: figure fig:rcp-jacobi-steps {fig=t1-rcp-jacobi-steps width=0.9}
Left: the pairs of @alg:rcp-jacobi for $\left(\frac{1001}{9907}\right)$, with the sign $t$ after each step. Right: Euclid's algorithm for $\gcd(9907, 1001)$. Both take a handful of steps of the same kind.
:::

The Jacobi symbol is the tool of Chapter 11: for a prime $n$, Euler's criterion gives $a^{(n-1)/2} \equiv \left(\frac{a}{n}\right) \pmod n$, and for most composite $n$ this fails for many $a$. That is the Solovay-Strassen test.

::: check chk:rcp-jacobi
1. Compute $\left(\frac{21}{55}\right)$ with the rules, and with the definition from $55 = 5 \cdot 11$.
2. Compute $\left(\frac{2}{21}\right)$. Is 2 a square modulo 21?
3. Why must the bottom number of a Jacobi symbol be odd and positive?
:::
