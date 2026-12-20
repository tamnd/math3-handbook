---
title: The characteristic
---

A2 defined the [[characteristic]] of a field as the least positive $m$ with $m \cdot 1 = 0$, or $0$ if there is no such $m$ (@def:fld-characteristic). It proved that this number is $0$ or a prime (@prop:fld-char-prime). The same definition works for every ring. This section looks at it through the homomorphism from $\mathbb{Z}$, and it shows that domains behave like fields here.

## The homomorphism from Z

Let $R$ be a ring. By @prop:rng-from-z there is exactly one ring homomorphism $\chi : \mathbb{Z} \to R$, and it sends $m$ to $m \cdot 1$. Its kernel is an ideal of $\mathbb{Z}$, so it is $n\mathbb{Z}$ for exactly one integer $n \geq 0$, by @thm:rng-ideals-of-z. For $n > 0$, $n$ is the least positive integer with $n \cdot 1 = 0$. For $n = 0$, no positive multiple of $1$ is $0$. So $n$ is the characteristic of $R$, and we write $n = \operatorname{char} R$:
$$ \ker(\chi : \mathbb{Z} \to R) = (\operatorname{char} R) . $$
By the first isomorphism theorem (@thm:rquo-first-isomorphism), the image of $\chi$ is a subring of $R$ isomorphic to $\mathbb{Z}/n$. For $n = 0$ this is a copy of $\mathbb{Z}$. Every subring of $R$ contains $1$, and so all the multiples $m \cdot 1$. So the image of $\chi$ is the smallest subring of $R$.

If $\operatorname{char} R = n$, then $n \cdot a = 0$ for every $a$ in $R$, since $n \cdot a = (n \cdot 1)a = 0 \cdot a = 0$.

::: example ex:idom-characteristics (Characteristics)
1. $\operatorname{char} \mathbb{Z}/n = n$ for $n \geq 2$, and the image of $\mathbb{Z}$ is the whole ring.
2. $\operatorname{char} \mathbb{Z} = \operatorname{char} \mathbb{Q} = \operatorname{char} \mathbb{R} = \operatorname{char} \mathbb{C} = 0$, and $\operatorname{char} \mathbb{Z}[\sqrt d] = 0$.
3. $\operatorname{char} \mathbb{F}_p[x] = p$, although $\mathbb{F}_p[x]$ is infinite. The image of $\mathbb{Z}$ is the set of the constant polynomials.
4. $\operatorname{char} \mathbb{F}_9 = 3$, since $3 \cdot 1 = 0$ in $\mathbb{F}_3$, and $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ contains $\mathbb{F}_3$.
5. The zero ring has characteristic $1$.
6. $\operatorname{char} M_n(\mathbb{Z}/6) = 6$, and $\operatorname{char}(\mathbb{Z} \times \mathbb{Z}/2) = 0$.
:::

@fig:idom-characteristic shows the multiples of $1$ in three rings. In $\mathbb{Z}/6$ they come back to $0$ after six steps, in $\mathbb{F}_7$ after seven, and in $\mathbb{Q}$ they never come back.

::: figure fig:idom-characteristic {fig=a4-idom-characteristic width=0.9}
The multiples $m \cdot 1$ for $m = 0, 1, 2, \dots$, each arrow one step $+1$. Left: in $\mathbb{Z}/6$ they close up after six steps. The two hollow points are $2 \cdot 1$ and $3 \cdot 1$, with the product $6 \cdot 1 = 0$. Middle: in $\mathbb{F}_7$ they close up after seven steps. Right: in $\mathbb{Q}$ they never close up.
:::

## The characteristic of a domain

The left panel of @fig:idom-characteristic shows why $6$ cannot be the characteristic of a domain. The elements $2 \cdot 1$ and $3 \cdot 1$ are nonzero, but their product is $6 \cdot 1 = 0$.

::: theorem thm:idom-characteristic (The characteristic of a domain)
The characteristic of an integral domain is $0$ or a prime.
:::

::: proof
Let $R$ be a domain with $n = \operatorname{char} R > 0$. Then $n \neq 1$, since $1 \neq 0$ in $R$. Let $n = ab$ with integers $1 \leq a, b \leq n$. Then $(a \cdot 1)(b \cdot 1) = (ab) \cdot 1 = 0$, so $a \cdot 1 = 0$ or $b \cdot 1 = 0$. By the choice of $n$, this gives $a = n$ or $b = n$. So $n$ has no divisors other than $1$ and $n$, and $n$ is prime.
:::

::: lean thm:idom-characteristic
:::

A second proof uses the image of $\chi$. It is a subring of the domain $R$, so it is a domain, and it is isomorphic to $\mathbb{Z}/n$. By @thm:rquo-prime-maximal, $(n)$ is then a prime ideal of $\mathbb{Z}$, so $n = 0$ or $n$ is a prime. The proof for fields in A2 is the first proof. It uses the inverses only to show that a field has no zero divisors.

The theorem fails for rings with zero divisors, as $\mathbb{Z}/6$ shows. Its converse fails too: $\mathbb{Z}/5 \times \mathbb{Z}/5$ has the prime characteristic $5$, but $(1, 0)(0, 1) = (0, 0)$.

::: pitfall pit:idom-char-not-size (The characteristic does not count the elements)
A domain of characteristic $p$ need not be finite, as $\mathbb{F}_p[x]$ shows. A finite ring does have positive characteristic: the map $\chi$ from the infinite ring $\mathbb{Z}$ to a finite ring cannot be one to one.
:::

## The prime subfield

Let $R$ be a domain of characteristic $p > 0$. The image of $\chi$ is a copy of $\mathbb{Z}/p = \mathbb{F}_p$ inside $R$, and it is a field. So every domain of characteristic $p$ contains the field $\mathbb{F}_p$. Every element $a$ of $R$ satisfies $p \cdot a = 0$, and $R$ is a vector space over $\mathbb{F}_p$, with the product $(m \cdot 1)a$ as the scalar multiplication. This is how A2 counted the elements of a finite field (@prop:fld-finite-field-size).

::: corollary cor:idom-finite-domain-size (The size of a finite domain)
A finite integral domain $R$ is a field of characteristic $p$ for some prime $p$, and $\lvert R \rvert = p^k$ for some $k \geq 1$.
:::

::: proof
$R$ is a field by @thm:idom-finite-domain-field. Its characteristic is positive by @pit:idom-char-not-size, so it is a prime $p$ by @thm:idom-characteristic. As a vector space over $\mathbb{F}_p$ of some dimension $k$, $R$ has $p^k$ elements.
:::

::: lean cor:idom-finite-domain-size
:::

So there is no domain with $6$ or $10$ elements. For a field $F$, A2 calls the smallest subfield of $F$ the [[prime-field|prime field]] (@def:fld-prime-field). It is $\mathbb{F}_p$ in characteristic $p$, and $\mathbb{Q}$ in characteristic $0$. A domain $R$ of characteristic $0$ contains a copy of $\mathbb{Z}$, but it need not contain $\mathbb{Q}$: $\mathbb{Z}$ is an example. @sec:idom-universal shows that the field of fractions of such an $R$ contains $\mathbb{Q}$.

::: check chk:idom-characteristic
1. Find the characteristic of $\mathbb{Z}/3 \times \mathbb{Z}/3$, of $\mathbb{Z}/2 \times \mathbb{Z}/3$ and of $\mathbb{Z}[i]/(3)$.
2. Let $R$ be a ring of characteristic $10$. Is $R$ a domain? What is $25 \cdot a$ for $a$ in $R$?
3. Is there a domain with $15$ elements? With $49$ elements?
:::
