---
title: The ring of integers is a Dedekind domain
---

A7 did the main work for a whole class of rings. In this section we apply it to number fields and look at the primes that appear. $K$ is a number field of degree $n$.

## Primes of a number field

The ring $\mathcal{O}_K$ is the [[integral-closure|integral closure]] of $\mathbb{Z}$ in $K$, and $\mathbb{Z}$ is a [[dedekind-domain|Dedekind domain]]. So $\mathcal{O}_K$ is a Dedekind domain by A7, @prop:dede-closure. By A7, @thm:dede-factorization, every nonzero ideal of $\mathcal{O}_K$ is a product of nonzero prime ideals, and the factors are unique up to order. This is Dedekind's theorem, which A4 stated for all rings of algebraic integers.

::: definition def:idfn-prime (Prime of a number field)
A **prime of a number field** $K$ is a nonzero prime ideal of $\mathcal{O}_K$.
:::

::: lean def:idfn-prime
:::

So a prime $\mathfrak{p}$ of $\mathbb{Q}$ is an ideal $p\mathbb{Z}$. A "prime number" is always a positive prime of $\mathbb{Z}$.

::: proposition prop:idfn-primes (Primes and prime numbers)
Let $\mathfrak{p}$ be a prime of $K$.

1. $\mathfrak{p}$ contains exactly one prime number $p$, and $\mathfrak{p} \cap \mathbb{Z} = p\mathbb{Z}$.
2. $\mathfrak{p}$ is maximal, and $\mathcal{O}_K/\mathfrak{p}$ is a finite field with $p^f$ elements, where $1 \leq f \leq n$.
3. For each prime number $p$, the primes of $K$ that contain $p$ are the prime factors of the ideal $p\mathcal{O}_K$. There is at least one, and there are finitely many.
:::

::: lean prop:idfn-primes
:::

The proof is @exr:idfn-primes. We say that the primes in part 3 lie over $p$. In $\mathbb{Z}[\sqrt{-5}]$ the ideal $\mathfrak{p}_2$ is the only prime over $2$, and $\mathfrak{p}_3$ and $\mathfrak{p}_3'$ are the two primes over $3$. Chapter 4 finds the primes over $p$ in any number field.

## Containing is dividing

By the same theorem of A7, each nonzero [[fractional-ideal|fractional ideal]] $\mathfrak{a}$ of $\mathcal{O}_K$ has a unique factorization
$$ \mathfrak{a} = \prod_{\mathfrak{p}} \mathfrak{p}^{v_{\mathfrak{p}}(\mathfrak{a})} $$ {#eq:idfn-factorization}
with exponents in $\mathbb{Z}$, almost all of them $0$. For $\alpha \in K$, $\alpha \neq 0$, we write $v_{\mathfrak{p}}(\alpha)$ for the exponent $v_{\mathfrak{p}}(\alpha\mathcal{O}_K)$. In $\mathbb{Z}[\sqrt{-26}]$, for example, @eq:idfn-27 gives $v_{\mathfrak{q}}(3) = 1$ and $v_{\mathfrak{q}}(\beta) = 3$ and $v_{\mathfrak{q}}(\beta') = 0$. So $v_{\mathfrak{q}}(\beta/3) = 2$ and $v_{\mathfrak{q}'}(\beta/3) = -1$, and $\beta/3$ is not an integer.

::: proposition prop:idfn-divides (Containing is dividing) {lean="none: this library has it only for integral ideals, not for fractional ideals"}
For nonzero fractional ideals $\mathfrak{a}$ and $\mathfrak{b}$ of $\mathcal{O}_K$ the following are equivalent:

1. $\mathfrak{a} \subseteq \mathfrak{b}$;
2. $\mathfrak{a} = \mathfrak{b}\mathfrak{c}$ for an ideal $\mathfrak{c}$ of $\mathcal{O}_K$;
3. $v_{\mathfrak{p}}(\mathfrak{a}) \geq v_{\mathfrak{p}}(\mathfrak{b})$ for all primes $\mathfrak{p}$ of $K$.

In particular $\alpha \in \mathfrak{b}$ exactly when $v_{\mathfrak{p}}(\alpha) \geq v_{\mathfrak{p}}(\mathfrak{b})$ for all $\mathfrak{p}$, for every nonzero $\alpha \in K$.
:::

::: proof
Let $\mathfrak{c} = \mathfrak{a}\mathfrak{b}^{-1}$. If $\mathfrak{a} \subseteq \mathfrak{b}$, then $\mathfrak{c} \subseteq \mathfrak{b}\mathfrak{b}^{-1} = \mathcal{O}_K$, so $\mathfrak{c}$ is an ideal of $\mathcal{O}_K$ and $\mathfrak{a} = \mathfrak{b}\mathfrak{c}$. Conversely $\mathfrak{b}\mathfrak{c} \subseteq \mathfrak{b}$. So 1 and 2 are equivalent. An ideal $\mathfrak{c}$ of $\mathcal{O}_K$ has exponents at least $0$ by the first part of A7, @thm:dede-factorization, and a product with such exponents is an ideal of $\mathcal{O}_K$. This gives the equivalence of 2 and 3. The last statement is the case $\mathfrak{a} = \alpha\mathcal{O}_K$.
:::

So we say that $\mathfrak{b}$ divides $\mathfrak{a}$ when $\mathfrak{a} \subseteq \mathfrak{b}$. The larger ideal is the divisor. The rules A7, @eq:dede-exponents, now read as in $\mathbb{Z}$: products add exponents, the sum $\mathfrak{a} + \mathfrak{b}$ is the greatest common divisor, and the intersection $\mathfrak{a} \cap \mathfrak{b}$ is the least common multiple. Two ideals are [[coprime-ideals|coprime]], $\mathfrak{a} + \mathfrak{b} = \mathcal{O}_K$, exactly when no prime divides both.

::: example ex:idfn-divisors-six (All divisors of 6)
In $\mathbb{Z}[\sqrt{-5}]$ we have $(6) = \mathfrak{p}_2^2\,\mathfrak{p}_3\,\mathfrak{p}_3'$ by @ex:idfn-six. So exactly $3 \cdot 2 \cdot 2 = 12$ ideals contain $6$, one for each choice of exponents. @fig:idfn-lattice shows them. Six of them have a generator, namely $1, 2, 3, 6, \alpha, \alpha'$. The number $6$ has only these divisors, up to sign.
:::

::: figure fig:idfn-lattice {fig=t2-idfn-lattice width=0.8}
The $12$ ideals of $\mathbb{Z}[\sqrt{-5}]$ that divide $(6)$. A line joins two ideals when one is the other times a prime, and the larger ideal is above. The marked ideals are the principal ones.
:::

Unique factorization of ideals repairs one step of @sec:idfn-opening.

::: proposition prop:idfn-product-power (A product that is a power)
Let $\mathfrak{a}$ and $\mathfrak{b}$ be coprime nonzero ideals of $\mathcal{O}_K$, and let $\mathfrak{a}\mathfrak{b} = \mathfrak{c}^m$ for an ideal $\mathfrak{c}$ and $m \geq 1$. Then $\mathfrak{a}$ and $\mathfrak{b}$ are $m$-th powers of ideals.
:::

::: proof
For each prime $\mathfrak{p}$ one of $v_{\mathfrak{p}}(\mathfrak{a})$ and $v_{\mathfrak{p}}(\mathfrak{b})$ is $0$, and their sum is $m\,v_{\mathfrak{p}}(\mathfrak{c})$. So both exponents are divisible by $m$ for every $\mathfrak{p}$.
:::

::: lean prop:idfn-product-power
:::

For numbers the statement has two obstacles. A coprime product $\beta\gamma = \delta^m$ gives $(\beta) = \mathfrak{a}^m$ by the proposition. But $\mathfrak{a}$ may have no generator, and if $\mathfrak{a} = (\varepsilon)$, then $\beta$ is $\varepsilon^m$ only up to a unit. The class group of @sec:idfn-classes measures the first obstacle, and Chapter 7 studies the second.

::: check chk:idfn-dedekind
1. Which ideals of $\mathbb{Z}[\sqrt{-5}]$ contain $2$? Which contain $1 + \sqrt{-5}$?
2. Find $\mathfrak{p}_2^2 + \mathfrak{p}_2\mathfrak{p}_3$ and $\mathfrak{p}_2^2 \cap \mathfrak{p}_2\mathfrak{p}_3$ as products of primes. Is one of them principal?
3. In $\mathbb{Z}$ the equation $ab = c^2$ with coprime $a$ and $b$ does not say that $a$ is a square. Which obstacle is this?
:::
