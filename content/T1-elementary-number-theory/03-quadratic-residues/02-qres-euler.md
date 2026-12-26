---
title: The Legendre symbol and Euler's criterion
---

Legendre wrote the answer to the question "is $a$ a square modulo $p$?" as a number.

::: definition def:qres-legendre (Legendre symbol)
Let $p$ be an odd prime and $a$ an integer. The **Legendre symbol** of $a$ modulo $p$ is
$$
\left(\frac{a}{p}\right) = \begin{cases} 1 & \text{if } a \text{ is a quadratic residue modulo } p, \\ -1 & \text{if } a \text{ is a quadratic nonresidue modulo } p, \\ 0 & \text{if } p \mid a. \end{cases}
$$
:::

::: lean def:qres-legendre
:::

The symbol is not a fraction, and it is read "$a$ on $p$". It depends only on $a \bmod p$. With it, the congruence $x^2 \equiv a \pmod p$ has exactly $1 + \left(\frac{a}{p}\right)$ solutions modulo $p$, by @prop:qres-half: two for a residue, none for a nonresidue, and one, $x \equiv 0$, when $p \mid a$.

To compute a symbol from the definition, we must search for a square root. Euler found a test with a single power, now called **Euler's criterion**.

::: theorem thm:qres-euler-criterion (Euler's criterion)
Let $p$ be an odd prime and $a$ an integer. Then
$$
\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p.
$$
:::

::: proof
If $p \mid a$, both sides are $\equiv 0$. Let $p \nmid a$ and $b = a^{(p-1)/2}$. Then $b^2 = a^{p-1} \equiv 1$ by Fermat's little theorem, so $b \equiv 1$ or $b \equiv -1$ by @prop:qres-half. If $a \equiv x^2$ is a residue, then $b \equiv x^{p-1} \equiv 1$. So the $(p - 1)/2$ residues are roots of $x^{(p-1)/2} - 1$. By @thm:zn-lagrange this polynomial has at most $(p - 1)/2$ roots modulo $p$, so no nonresidue is a root. For a nonresidue $a$, then, $b \not\equiv 1$, and $b \equiv -1$.
:::

::: lean thm:qres-euler-criterion
:::

The proof used no primitive root. With a primitive root $g$ the criterion is also clear: $g^{(p-1)/2} \equiv -1$, since its square is 1 and it is not 1, so $(g^k)^{(p-1)/2} \equiv (-1)^k$. This is $1$ for even $k$ and $-1$ for odd $k$, as @prop:qres-even-index says. @fig:qres-euler shows the criterion modulo 11.

::: figure fig:qres-euler {fig=t1-qres-euler width=0.7}
Euler's criterion modulo 11. For each $a$, the stem shows $a^5 \bmod 11$, which is $1$ or $10 \equiv -1$. The stems go up at 1, 3, 4, 5 and 9, the squares modulo 11.
:::

::: example ex:qres-euler-19 (Is 5 a square modulo 19?)
We compute $5^9 \bmod 19$ by repeated squaring: $5^2 = 25 \equiv 6$, $5^4 \equiv 36 \equiv 17$ and $5^8 \equiv 289 \equiv 4$. So $5^9 = 5^8 \cdot 5 \equiv 20 \equiv 1$, and $\left(\frac{5}{19}\right) = 1$. Indeed $9^2 = 81 = 4 \cdot 19 + 5$. Euler's criterion says that a root exists, but it does not give the root; @sec:qres-roots finds it.
:::

The rules of @prop:qres-even-index become one formula.

::: proposition prop:qres-multiplicative (The Legendre symbol is multiplicative)
Let $p$ be an odd prime and $a$, $b$ integers. Then
$$
\left(\frac{ab}{p}\right) = \left(\frac{a}{p}\right) \left(\frac{b}{p}\right),
$$
and $\left(\frac{a}{p}\right) = \left(\frac{b}{p}\right)$ when $a \equiv b \pmod p$. Also $\sum_{a=0}^{p-1} \left(\frac{a}{p}\right) = 0$.
:::

::: proof
By Euler's criterion, both sides of the formula are $\equiv (ab)^{(p-1)/2} = a^{(p-1)/2} b^{(p-1)/2}$ modulo $p$. Both are among $0, 1, -1$, and two of these that are congruent modulo $p \geq 3$ are equal. The second claim holds since the symbol depends on the class of $a$. The sum has $(p - 1)/2$ terms equal to 1 and $(p - 1)/2$ equal to $-1$, by @prop:qres-half.
:::

::: lean prop:qres-multiplicative
:::

So the symbol of a product is the product of the symbols, and it is enough to know $\left(\frac{q}{p}\right)$ for $q = -1$ and the primes $q$. For example, $\left(\frac{12}{13}\right) = \left(\frac{4}{13}\right) \left(\frac{3}{13}\right) = \left(\frac{3}{13}\right)$, since $\left(\frac{b^2}{p}\right) = 1$ for $p \nmid b$. And $\left(\frac{3}{13}\right) = 1$, since $3^6 = 729 = 56 \cdot 13 + 1$. Chapter 4 computes $\left(\frac{q}{p}\right)$ for primes $q$ with the law of quadratic reciprocity. In terms of [[unit-mod-n|units]], the proposition says that $a \mapsto \left(\frac{a}{p}\right)$ maps the units modulo $p$ onto $\{1, -1\}$ and keeps products.

## An algorithm

Euler's criterion gives an algorithm that needs no table and no search.

::: algorithm alg:qres-legendre (The Legendre symbol by Euler's criterion)
1. given an odd prime $p$ and an integer $a$
2. compute $r = a^{(p-1)/2} \bmod p$ by repeated squaring
3. if $r = 0$, return 0; if $r = 1$, return 1; otherwise $r = p - 1$, and return $-1$
:::

It costs one power, about $2 \log_2 p$ multiplications modulo $p$ (@prop:zn-power-cost). The package `qres` implements it with `PowMod` of the package `modarith`.

```go file=examples/T1/qres/qres.go region=legendre
    r := modarith.PowMod(a%p, (p-1)/2, p) // Euler's criterion
    switch r {
    case 0:
        return 0
    case 1:
        return 1
    }
    return -1 // r = p - 1
```

The tests check `Legendre` against `big.Jacobi` of the Go library for all $a$ and all primes $p < 2000$, and check that half of the units are residues. Chapter 4 gives a faster method, which needs no power and works like Euclid's algorithm.

::: check chk:qres-euler
1. Use Euler's criterion to compute $\left(\frac{2}{7}\right)$, $\left(\frac{3}{7}\right)$ and $\left(\frac{6}{7}\right)$, and check the product rule.
2. Compute $\left(\frac{10}{13}\right)$ from $\left(\frac{2}{13}\right) = -1$ and $\left(\frac{5}{13}\right) = -1$.
3. Compute $\left(\frac{50}{13}\right)$ and $\left(\frac{-36}{17}\right)$ with as little work as you can.
:::
