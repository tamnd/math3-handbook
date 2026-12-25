---
title: The multiplicative group
---

In each example of @sec:ffld-order one element had all the nonzero elements as its powers. A3 proved the reason: a finite subgroup of the multiplicative group of a field is cyclic (@prop:fab-field-cyclic). This section turns that fact into a way to compute.

## The group is cyclic

::: definition def:ffld-generator (Generator and discrete logarithm)
Let $\mathbb{F}_q$ be a finite field. A **generator of the multiplicative group** is an element $g$ whose powers $g^0, g^1, \dots, g^{q-2}$ are all the elements of $\mathbb{F}_q^\times$. For such $g$ and $a \in \mathbb{F}_q^\times$, the **discrete logarithm in a finite field** of $a$ to the base $g$ is the unique $k$ with $0 \leq k < q - 1$ and $g^k = a$. We write it $\operatorname{ind}_g(a)$, as T1 does modulo a prime.
:::

::: lean def:ffld-generator
:::

::: proposition prop:ffld-generators (Generators of the multiplicative group)
Let $q$ be a prime power.

1. The group $\mathbb{F}_q^\times$ is cyclic of order $q - 1$.
2. If $g$ is a generator, then $g^k$ is a generator exactly when $\gcd(k, q - 1) = 1$. So there are $\varphi(q - 1)$ generators, where $\varphi$ is Euler's function.
3. An element $a \neq 0$ is a generator exactly when $a^{(q-1)/\ell} \neq 1$ for every prime $\ell$ that divides $q - 1$.
:::

::: proof
1. $\mathbb{F}_q^\times$ is a finite subgroup of itself, so it is cyclic by @prop:fab-field-cyclic. It has $q - 1$ elements.
2. In a cyclic group of order $m$ with generator $g$, the element $g^k$ has order $m/\gcd(k, m)$. So $g^k$ has order $m$ exactly when $\gcd(k, m) = 1$, and there are $\varphi(m)$ such $k$ with $0 \leq k < m$.
3. Let $m = q - 1$ and let $d$ be the order of $a$, which divides $m$. If $d < m$, then $m/d > 1$ has a prime factor $\ell$, and $d$ divides $m/\ell$. Then $a^{m/\ell} = 1$. Conversely, if $a^{m/\ell} = 1$ for some $\ell$, then $d \leq m/\ell < m$.
:::

::: lean prop:ffld-generators
:::

The test in part 3 needs only the primes that divide $q - 1$, and one power for each. A random element is a generator with probability $\varphi(q - 1)/(q - 1)$, which is at least $1/3$ for every field of this chapter. So a search over the elements ends after a few tries.

::: algorithm alg:ffld-generator (A generator of the multiplicative group)
1. factor $m = q - 1$ and list its distinct primes $\ell_1, \dots, \ell_r$
2. for each nonzero element $a$ in turn:
3. | if $a^{m/\ell_i} \neq 1$ for $i = 1, \dots, r$: return $a$
:::

```go file=examples/A5/gf/gf.go region=generator
for _, l := range PrimeFactors(m) {
    if q.Pow(a, m/l).Equal(one) {
        return false // the order of a divides m/l
    }
}
return true
```

For $\mathbb{F}_{11}$, $m = 10 = 2 \cdot 5$. The element 2 has $2^5 = 32 = -1$ and $2^2 = 4$, neither equal to 1, so 2 is a generator. For $\mathbb{F}_{16}$, $m = 15 = 3 \cdot 5$, and the next example tests $\alpha$.

## The field with sixteen elements

::: example ex:ffld-f16 (Powers of a generator of the field with sixteen elements)
The quartic $x^4 + x + 1$ is irreducible over $\mathbb{F}_2$: it has no root, and it is not $(x^2 + x + 1)^2 = x^4 + x^2 + 1$, the square of the only irreducible quadratic. In $\mathbb{F}_{16} = \mathbb{F}_2[x]/(x^4 + x + 1)$ the class $\alpha$ of $x$ has $\alpha^4 = \alpha + 1$. Then $\alpha^3 \neq 1$ and $\alpha^5 = \alpha^2 + \alpha \neq 1$, so $\alpha$ is a generator by @prop:ffld-generators. Its powers are
$$ \begin{array}{c|l|c|l|c|l} k & \alpha^k & k & \alpha^k & k & \alpha^k \\ \hline 0 & 1 & 5 & \alpha^2 + \alpha & 10 & \alpha^2 + \alpha + 1 \\ 1 & \alpha & 6 & \alpha^3 + \alpha^2 & 11 & \alpha^3 + \alpha^2 + \alpha \\ 2 & \alpha^2 & 7 & \alpha^3 + \alpha + 1 & 12 & \alpha^3 + \alpha^2 + \alpha + 1 \\ 3 & \alpha^3 & 8 & \alpha^2 + 1 & 13 & \alpha^3 + \alpha^2 + 1 \\ 4 & \alpha + 1 & 9 & \alpha^3 + \alpha & 14 & \alpha^3 + 1 \end{array} $$
Each row follows from the one before by multiplying by $\alpha$ and replacing $\alpha^4$ by $\alpha + 1$. The generators are $\alpha^k$ with $\gcd(k, 15) = 1$, that is $k = 1, 2, 4, 7, 8, 11, 13, 14$, and there are $\varphi(15) = 8$ of them.
:::

The table is a table of discrete logarithms. To multiply $\alpha^2 + 1$ by $\alpha^3 + \alpha$, read their logarithms 8 and 9, add them to get $17 \equiv 2 \pmod{15}$, and read the answer $\alpha^2$. Multiplying out confirms this: $(\alpha^2 + 1)(\alpha^3 + \alpha) = \alpha^5 + \alpha = \alpha^2$. @fig:ffld-cyclic draws the fifteen powers around a circle.

::: figure fig:ffld-cyclic {fig=a5-ffld-cyclic width=0.75}
The fifteen elements $\alpha^k$ of $\mathbb{F}_{16}^\times$ around a circle, with the coefficients of each as a vector of 4 bits, constant term first, numbered clockwise from the top. Multiplying by $\alpha$ turns the circle by one step. The triangle joins $1$, $\alpha^5$ and $\alpha^{10}$, the subgroup of order 3, which together with 0 is the subfield $\mathbb{F}_4$.
:::

Finding $\operatorname{ind}_g(a)$ for a given $a$ is the discrete logarithm problem. For $\mathbb{F}_{16}$ the table answers it at once. For a prime field with $p$ of about 600 digits no table fits in any computer, and no fast method is known. Fields $\mathbb{F}_{2^n}$ of small characteristic are much weaker, so the Diffie-Hellman exchange of T1 uses large prime fields.

::: pitfall pit:ffld-generator-words (A generator of the field is not always a generator of the group)
The class $\beta$ of $x$ in $\mathbb{F}_2[x]/(x^4 + x^3 + x^2 + x + 1)$ generates $\mathbb{F}_{16}$ as a field over $\mathbb{F}_2$, since the polynomial is irreducible of degree 4. But $\beta^5 = 1$, because $x^5 - 1 = (x - 1)(x^4 + x^3 + x^2 + x + 1)$. So $\beta$ has order 5, and it does not generate $\mathbb{F}_{16}^\times$. Books on codes call a generator of $\mathbb{F}_q^\times$ a primitive element. Such an element is a primitive element in the sense of Chapter 4 too, but the converse fails, as $\beta$ shows.
:::

::: check chk:ffld-cyclic
1. How many generators does $\mathbb{F}_{9}^\times$ have? List them, using @ex:ffld-f9.
2. In $\mathbb{F}_{16}$ of @ex:ffld-f16, find $\operatorname{ind}_\alpha(\alpha^3 + \alpha^2 + 1)$ and compute $(\alpha^3 + 1)^{-1}$.
3. Is $\alpha^6$ a generator of $\mathbb{F}_{16}^\times$? What is its order?
:::
