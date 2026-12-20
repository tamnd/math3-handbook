---
title: The Frobenius map
---

In $\mathbb{Z}$, $(a + b)^2 = a^2 + 2ab + b^2$, and the middle term is a nuisance. In a ring of characteristic $2$ it is $0$, so $(a + b)^2 = a^2 + b^2$. The same happens for every prime $p$: in characteristic $p$, the $p$-th power respects sums. This section studies the map $x \mapsto x^p$ and gets Fermat's little theorem as a corollary.

## The binomial coefficients modulo p

The binomial theorem of the companion volume (@thm:binomial-theorem) holds in every commutative ring $R$, with the same proof by induction:
$$ (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k} , $$
where the integer [[binomial-coefficient|binomial coefficient]] $\binom{n}{k}$ acts as the multiple $\binom{n}{k} \cdot 1$ of $1$. The proof uses $ab = ba$ to collect the terms. In $M_2(\mathbb{R})$ the formula is false for $n = 2$.

::: lemma lem:idom-binomial-mod-p (The middle coefficients)
Let $p$ be a prime and $0 < k < p$. Then $p$ divides $\binom{p}{k}$.
:::

::: proof
We have $p! = \binom{p}{k} \, k! \, (p - k)!$. The prime $p$ divides the left side. It does not divide $k!$ or $(p - k)!$, which are products of numbers less than $p$, by Euclid's lemma (@thm:euclid-lemma). So, by Euclid's lemma again, $p$ divides $\binom{p}{k}$.
:::

::: lean lem:idom-binomial-mod-p
:::

For $p = 5$ the coefficients are $1, 5, 10, 10, 5, 1$, and the middle four are multiples of $5$. For $n = 4$, which is not prime, they are $1, 4, 6, 4, 1$, and $6$ is not a multiple of $4$.

## The Frobenius map

Let $R$ be a commutative ring of prime characteristic $p$. Then $\binom{p}{k} \cdot a = 0$ for $0 < k < p$, so all the middle terms of the binomial theorem vanish:
$$ (a + b)^p = a^p + b^p . $$ {#eq:idom-freshman}
Also $(ab)^p = a^p b^p$, since $R$ is commutative, and $1^p = 1$.

::: definition def:idom-frobenius (Frobenius map)
Let $R$ be a commutative ring of prime characteristic $p$. The **Frobenius map** of $R$ is the map $\operatorname{Fr} : R \to R$ with $\operatorname{Fr}(x) = x^p$.
:::

::: lean def:idom-frobenius
:::

::: proposition prop:idom-frobenius-hom (The Frobenius map is a homomorphism)
Let $R$ be a commutative ring of prime characteristic $p$.

1. $\operatorname{Fr}$ is a ring homomorphism from $R$ to $R$.
2. If $R$ is a domain, then $\operatorname{Fr}$ is one to one.
3. If $R$ is a finite field, then $\operatorname{Fr}$ is an isomorphism from $R$ onto $R$, an [[automorphism]] of $R$.
:::

::: proof
1. This is @eq:idom-freshman together with $(ab)^p = a^p b^p$ and $1^p = 1$.
2. The kernel of $\operatorname{Fr}$ is the set of the $x$ with $x^p = 0$. In a domain, $x^p = 0$ gives $x = 0$, by induction on the exponent. A homomorphism with kernel $0$ is one to one.
3. A field is a domain, so $\operatorname{Fr}$ is one to one by part 2. A one to one map from a finite set to itself is onto.
:::

::: lean prop:idom-frobenius-hom
:::

By induction, $(a + b)^{p^k} = a^{p^k} + b^{p^k}$ for all $k \geq 1$: the map $x \mapsto x^{p^k}$ is the power $\operatorname{Fr}^k$ of $\operatorname{Fr}$. Also $(a - b)^p = a^p - b^p$, since $\operatorname{Fr}$ respects differences. In characteristic $0$ there is no such rule: in $\mathbb{Z}$, $(1 + 1)^2 = 4 \neq 2$.

## Fermat's little theorem

On $\mathbb{F}_p$ the Frobenius map is the identity. This is Fermat's little theorem.

::: corollary cor:idom-fermat (Fermat's little theorem)
Let $p$ be a prime. Then $a^p = a$ for every $a$ in $\mathbb{F}_p$. So $a^p \equiv a \pmod p$ for every integer $a$.
:::

::: proof
The Frobenius map of $\mathbb{F}_p$ is a homomorphism, so it fixes $1$ and respects sums. So for $m \geq 0$, $\operatorname{Fr}(m \cdot 1) = \operatorname{Fr}(1 + \dots + 1) = \operatorname{Fr}(1) + \dots + \operatorname{Fr}(1) = m \cdot 1$. Every element of $\mathbb{F}_p$ is such a multiple $m \cdot 1$.
:::

::: lean cor:idom-fermat
:::

Written as an induction on $a$, the proof says $(a + 1)^p = a^p + 1 = a + 1$. The companion volume proved the same theorem in the form $a^{p-1} \equiv 1$ for $p \nmid a$ (@thm:fermat-little), by a permutation of the nonzero classes. The two forms are the same: multiply by $a$, or cancel $a$ in the domain $\mathbb{F}_p$. So [[fermat-little-theorem|Fermat's little theorem]] is a fact about the Frobenius map, and @exr:idom-gauss-fermat gives Gauss's version of the proof above.

In a field $F$ of characteristic $p$, the elements that $\operatorname{Fr}$ fixes are the roots of $x^p - x$. The $p$ elements of the prime field $\mathbb{F}_p$ are roots by @cor:idom-fermat. By @prop:idom-roots there are no other roots. So the elements of $F$ that the Frobenius map fixes form exactly the prime field.

::: example ex:idom-frobenius-f9 (The Frobenius map of $\mathbb{F}_9$)
Let $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ as in @ex:rquo-f9, with $\alpha^2 = -1$. Then $\alpha^3 = \alpha^2 \alpha = -\alpha$, and for $a$, $b$ in $\mathbb{F}_3$,
$$ \operatorname{Fr}(a + b\alpha) = a^3 + b^3 \alpha^3 = a - b\alpha , $$
by @eq:idom-freshman and @cor:idom-fermat. So $\operatorname{Fr}$ fixes $0$, $1$ and $2$, and it swaps $\alpha$ with $2\alpha$, $1 + \alpha$ with $1 + 2\alpha$, and $2 + \alpha$ with $2 + 2\alpha$ (@fig:idom-frobenius). It is a permutation, as @prop:idom-frobenius-hom says, and $\operatorname{Fr}^2$ is the identity. For $\beta = 1 + \alpha$, $\beta^3 = 1 - \alpha = 1 + 2\alpha$. Indeed $\beta^3 = \beta \cdot \beta^2 = (1 + \alpha) \cdot 2\alpha = 2\alpha + 2\alpha^2 = 1 + 2\alpha$.
:::

::: figure fig:idom-frobenius {fig=a4-idom-frobenius width=0.6}
The nine elements $a + b\alpha$ of $\mathbb{F}_9$, with $a$ for the column and $b$ for the row. The Frobenius map $x \mapsto x^3$ fixes the shaded lowest row, which is the prime field $\mathbb{F}_3$. It swaps the two upper rows, as the double arrows show.
:::

The Frobenius map is like complex conjugation. Both are automorphisms of order $2$ here: $\mathbb{F}_9$ is obtained from $\mathbb{F}_3$, as $\mathbb{C}$ is obtained from $\mathbb{R}$, by a square root of $-1$. Both fix the smaller field and change the sign of the root.

::: pitfall pit:idom-frobenius-not-onto (The Frobenius map need not be onto)
For an infinite domain of characteristic $p$, the Frobenius map can miss elements. In $\mathbb{F}_p[x]$, @cor:idom-fermat gives
$$ \operatorname{Fr}(a_0 + a_1 x + \dots + a_n x^n) = a_0 + a_1 x^p + \dots + a_n x^{np} . $$
So the image of $\operatorname{Fr}$ is the set of the polynomials in $x^p$, and $x$ is not in it. @exr:idom-frobenius-onto shows that the same happens in the field $\mathbb{F}_p(x)$ of @sec:idom-fractions.
:::

::: check chk:idom-frobenius
1. Expand $(a + b)^3$ in a commutative ring of characteristic $3$, and $(a + b)^4$ in one of characteristic $2$.
2. Compute $3^{13}$ modulo $13$ and $2^{100}$ modulo $7$ without a calculator.
3. In $\mathbb{F}_9$ of @ex:idom-frobenius-f9, find $\operatorname{Fr}(2 + \alpha)$ and $(1 + \alpha)^9$.
4. In $\mathbb{Z}/6$, is the map $x \mapsto x^2$ a ring homomorphism? Is $x \mapsto x^3$?
:::
