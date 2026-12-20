---
title: Prime and maximal ideals
---

From here to the end of the chapter, all rings are [[commutative-ring|commutative]]. We ask what kind of ring a quotient is. Two answers matter most: a quotient with no zero divisors, and a quotient that is a field. In both cases a property of the ideal decides the answer.

A commutative ring $R$ is a domain if $1 \neq 0$ in $R$ and $ab = 0$ implies $a = 0$ or $b = 0$. So a domain is a commutative ring with $1 \neq 0$ and no [[zero-divisor|zero divisors]]. The rings $\mathbb{Z}$, $\mathbb{Z}[i]$ and $F[x]$ over a field $F$ are domains, and every field is a domain: if $ab = 0$ and $a \neq 0$, then $b = a^{-1}ab = 0$. Chapter 3 studies domains in detail.

## Two kinds of ideals

::: definition def:rquo-prime-ideal (Prime ideal)
An ideal $P$ of a commutative ring $R$ is a **prime ideal** if $P \neq R$, and $ab \in P$ implies $a \in P$ or $b \in P$ for all $a$, $b$ in $R$.
:::

::: lean def:rquo-prime-ideal
:::

::: definition def:rquo-maximal-ideal (Maximal ideal)
An ideal $M$ of a commutative ring $R$ is a **maximal ideal** if $M \neq R$ and the only ideals $J$ with $M \subseteq J \subseteq R$ are $J = M$ and $J = R$.
:::

::: lean def:rquo-maximal-ideal
:::

::: theorem thm:rquo-prime-maximal (Prime and maximal ideals by their quotients)
Let $I$ be an ideal of a commutative ring $R$.

1. $I$ is prime exactly when $R/I$ is a domain.
2. $I$ is maximal exactly when $R/I$ is a field.
:::

::: proof
1. In $R/I$ we have $\bar 1 \neq \bar 0$ exactly when $1 \notin I$, that is, when $I \neq R$. A class $\bar a$ is zero exactly when $a \in I$, and $\bar a \bar b = \overline{ab}$. So the condition "$\bar a \bar b = \bar 0$ implies $\bar a = \bar 0$ or $\bar b = \bar 0$" is the condition "$ab \in I$ implies $a \in I$ or $b \in I$".
2. By @thm:rquo-correspondence the ideals of $R/I$ match the ideals of $R$ that contain $I$. The ideal $I$ itself matches the zero ideal, and $R$ matches all of $R/I$. So $I$ is maximal exactly when $R/I \neq \{\bar 0\}$ and $R/I$ has no ideals other than $\{\bar 0\}$ and $R/I$. By @thm:rng-field-ideals this happens exactly when $R/I$ is a field.
:::

::: lean thm:rquo-prime-maximal
:::

@exr:rquo-prime-maximal-proof asks for a second proof of part 2 with elements in place of the correspondence theorem.

::: proposition prop:rquo-maximal-is-prime (Maximal ideals are prime)
In a commutative ring every maximal ideal is prime.
:::

::: proof
If $M$ is maximal, then $R/M$ is a field, so it is a domain, and $M$ is prime by @thm:rquo-prime-maximal.
:::

::: lean prop:rquo-maximal-is-prime
:::

::: corollary cor:rquo-zn-field (When the integers modulo n form a field)
Let $n \geq 2$. The ring $\mathbb{Z}/n$ is a field exactly when it is a domain, exactly when $n$ is prime.
:::

::: proof
For $n$ prime, $n\mathbb{Z}$ is maximal, so $\mathbb{Z}/n$ is a field. For $n = ab$ with $1 < a, b < n$, the classes $\bar a$ and $\bar b$ are not zero but $\bar a \bar b = \bar 0$, so $\mathbb{Z}/n$ is not a domain.
:::

::: lean cor:rquo-zn-field
:::

## The prime ideals of the integers

The ideals of $\mathbb{Z}$ are the sets $n\mathbb{Z}$ with $n \geq 0$. The ideal $\{0\}$ is prime, since $\mathbb{Z}/\{0\} \cong \mathbb{Z}$ is a domain, but it is not maximal, since $\{0\} \subsetneq 2\mathbb{Z} \subsetneq \mathbb{Z}$. The ideal $\mathbb{Z}$ is neither. For $n \geq 2$ the ideal $n\mathbb{Z}$ is prime exactly when it is maximal, exactly when $n$ is prime. So the prime ideals of $\mathbb{Z}$ are $(0)$ and the ideals $(p)$, and the maximal ideals are the ideals $(p)$ (@fig:rquo-spec-z).

::: figure fig:rquo-spec-z {fig=a4-rquo-spec-z width=0.9}
The prime ideals of $\mathbb{Z}$. The ideal $(0)$ is at the top, and the maximal ideals $(2), (3), (5), \dots, (19)$ are on the bottom row. A line joins $(0)$ to each $(p)$, since $(0) \subseteq (p)$. No line joins two ideals $(p)$ and $(q)$.
:::

## Prime but not maximal

In $\mathbb{Z}$ the only prime ideal that is not maximal is $(0)$. In larger rings there are more.

::: example ex:rquo-zx-chain (A chain of prime ideals in $\mathbb{Z}[x]$)
Evaluation at $0$ maps $\mathbb{Z}[x]$ onto $\mathbb{Z}$, and its kernel is $(x)$: a polynomial with constant term $0$ is $x$ times a polynomial. So $\mathbb{Z}[x]/(x) \cong \mathbb{Z}$. This is a domain but not a field, so $(x)$ is prime but not maximal.

Next, let $\varphi : \mathbb{Z}[x] \to \mathbb{F}_2$ be $\varphi(f) = \overline{f(0)}$, evaluation at $0$ followed by reduction modulo 2. It is onto, and its kernel is the set of $f$ with an even constant term. Each such $f$ is $f(0) + xg$ with $f(0) = 2k$, so it lies in the ideal $(2, x)$. Conversely, $2$ and $x$ lie in the kernel. So $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$, and $(2, x)$ is maximal.

The ring $\mathbb{Z}[x]$ is a domain, so $(0)$ is prime too. This gives a chain of three prime ideals,
$$ (0) \subsetneq (x) \subsetneq (2, x), $$
with the quotients $\mathbb{Z}[x]$, $\mathbb{Z}$ and $\mathbb{F}_2$ (@fig:rquo-prime-chain). @exr:rquo-2x-not-principal shows that $(2, x)$ is not a [[principal-ideal|principal ideal]].
:::

::: figure fig:rquo-prime-chain {fig=a4-rquo-prime-chain width=0.9}
Left: the chain of prime ideals $(0) \subset (x) \subset (2, x)$ of $\mathbb{Z}[x]$. Right: the quotient by each ideal, which is $\mathbb{Z}[x]$, $\mathbb{Z}$ and $\mathbb{F}_2$. Only the last quotient is a field, so only $(2, x)$ is maximal.
:::

Over a field $F$, the ideal $(x - a)$ of $F[x]$ is maximal by @ex:rquo-evaluation, and @sec:rquo-adjoin finds all maximal ideals of $F[x]$.

## Preimages

By @prop:rquo-image-preimage the preimage of an ideal is an ideal. The preimage of a prime ideal is prime (@exr:rquo-preimage-prime). The preimage of a maximal ideal need not be maximal: the inclusion $\mathbb{Z} \to \mathbb{Q}$ pulls the maximal ideal $(0)$ of the field $\mathbb{Q}$ back to $(0)$, which is not maximal in $\mathbb{Z}$.

::: pitfall pit:rquo-whole-ring (The whole ring is not prime)
The definitions ask for $P \neq R$ and $M \neq R$. Without this rule the zero ring $R/R$ would count as a domain and as a field, and the theorems would fail. The rule matches the convention that 1 is not a prime number. In the same way, $(0)$ is prime only in a domain: in $\mathbb{Z}/6$ we have $\bar 2 \cdot \bar 3 = \bar 0$, so $(\bar 0)$ is not prime.
:::

::: check chk:rquo-prime-maximal
1. Which of the ideals $(4)$, $(7)$ and $(0)$ of $\mathbb{Z}$ are prime? Which are maximal?
2. Is $(x)$ maximal in $\mathbb{Q}[x]$? Is it maximal in $\mathbb{Z}[x]$?
3. Find the prime ideals of $\mathbb{Z}/12$.
4. Is $(3, x)$ maximal in $\mathbb{Z}[x]$?
:::
