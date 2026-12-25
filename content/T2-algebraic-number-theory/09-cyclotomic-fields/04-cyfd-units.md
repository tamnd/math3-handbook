---
title: Units
---

From now on $p$ is an odd prime, $\zeta = \zeta_p$ and $\lambda = 1 - \zeta$. The proof of 1847 needs information about the units of $\mathbb{Z}[\zeta]$. In this section we first write down many units. Then we prove that every unit is a power of $\zeta$ times a real number.

## Units that one can write down

For $p \nmid a$ the quotient $(1 - \zeta^a)/(1 - \zeta)$ is a unit by @eq:cyfd-ratio, and by the same formula the quotient $(1 - \zeta^a)/(1 - \zeta^b)$ is a unit for $p \nmid ab$. For $a = 2$ and $b = 1$ this is $1 + \zeta$.

::: definition def:cyfd-cyclotomic-unit (Cyclotomic unit)
A **cyclotomic unit** of $\mathbb{Q}(\zeta_p)$ is a product of numbers $\pm\zeta^k$ and of numbers $(1 - \zeta^a)/(1 - \zeta)$ with $p \nmid a$, and of their inverses.
:::

::: lean def:cyfd-cyclotomic-unit
:::

::: example ex:cyfd-units-five (Units for $p = 5$)
Let $\gamma = \frac{1 + \sqrt5}{2}$. We have $1 + e^{it} = 2\cos\frac t2 \, e^{it/2}$. With $t = \frac{2\pi}{5}$ and $2\cos\frac{\pi}{5} = \gamma$ we get $1 + \zeta_5 = \gamma e^{i\pi/5}$. Also $e^{i\pi/5} = -e^{6\pi i/5} = -\zeta_5^3$. So
$$ 1 + \zeta_5 = -\zeta_5^3 \, \gamma . $$ {#eq:cyfd-one-plus-zeta}
The unit $1 + \zeta_5$ is a root of unity times the real unit $\gamma$. The powers of $\gamma$ are all different, so $\mathbb{Z}[\zeta_5]$ has infinitely many units. If we choose another primitive fifth root of unity for $\zeta_5$, then $\gamma$ can change to its conjugate $\frac{1 - \sqrt5}{2}$.
:::

For every odd $p$ we can multiply the unit $(1 - \zeta^a)/(1 - \zeta)$ by a power of $\zeta$ and get a real number. Let $s$ be an integer with $2s \equiv 1 - a \pmod p$. Then
$$ \varepsilon_a = \zeta^s \, \frac{1 - \zeta^a}{1 - \zeta} $$ {#eq:cyfd-real-unit}
is real. Indeed $\frac{1 - \zeta^{-a}}{1 - \zeta^{-1}} = \zeta^{1-a}\,\frac{1 - \zeta^a}{1 - \zeta}$, so $\bar\varepsilon_a = \zeta^{-s + 1 - a}\,\frac{1 - \zeta^a}{1 - \zeta} = \varepsilon_a$. Up to the sign, $\varepsilon_a$ is $\sin\frac{\pi a}{p}/\sin\frac{\pi}{p}$.

## Kummer's lemma

Now let $u$ be any unit. It can be far from a cyclotomic unit, but the quotient $u/\bar u$ is always on the unit circle, and all its conjugates are there too. This is the idea of the proof, and @fig:cyfd-units shows an example.

::: lemma lem:cyfd-kummer-units (Kummer's lemma on units) {lean="none: the lemma of Kummer on units needs the real subfield and an argument of Kronecker on conjugates, a long proof that Mathlib does not have"}
Let $u$ be a unit of $\mathbb{Z}[\zeta]$. Then $u/\bar u = \zeta^k$ for some integer $k$. There are an integer $r$ and a real unit $\varepsilon$ of $\mathbb{Z}[\zeta]$ with $u = \zeta^r\varepsilon$.
:::

::: proof
Complex conjugation is the automorphism $\sigma_{-1}$. So $\bar u$ is a unit of $\mathbb{Z}[\zeta]$, and $v = u/\bar u$ is an integer. The Galois group is abelian, so for each $\sigma_a$ we have $\sigma_a(\bar u) = \overline{\sigma_a(u)}$. Hence $\sigma_a(v)$ is a complex number divided by its conjugate, and its absolute value is $1$. By Kronecker's theorem (@thm:nfld-kronecker) $v$ is a root of unity. The roots of unity in $\mathbb{Q}(\zeta)$ are the numbers $\pm\zeta^k$ (@ex:nfld-cyclotomic-w). So $u = \zeta^k\bar u$ or $u = -\zeta^k\bar u$.

We exclude the second case. Write $u = \sum a_i\zeta^i$ with integers $a_i$. Since $\zeta \equiv 1 \pmod\lambda$, both $u$ and $\bar u = \sum a_i\zeta^{-i}$ are congruent to $\sum a_i$ modulo $\lambda$. So $u \equiv \bar u \pmod\lambda$. If $u = -\zeta^k\bar u$, then $u \equiv -\bar u \equiv -u$, and $\lambda$ divides $2u$. Then $\lambda$ divides $2$, and $\operatorname{N}(\lambda) = p$ divides $\operatorname{N}(2) = 2^{p-1}$. This is false for odd $p$.

So $u = \zeta^k\bar u$. Since $p$ is odd, there is $r$ with $2r \equiv k \pmod p$. Put $\varepsilon = \zeta^{-r}u$. Then $\bar\varepsilon = \zeta^r\bar u = \zeta^{r-k}u = \zeta^{-r}u = \varepsilon$.
:::

This is **Kummer's lemma on units**. There is a second statement with a similar name, which says when a unit is a $p$-th power. We state it in Section 8, where the second case needs it.

::: figure fig:cyfd-units {fig=t2-cyfd-units width=0.95}
The unit $u = 1 + \zeta - \zeta^3$ of $\mathbb{Z}[\zeta_5]$ and its image $\sigma_2(u)$, with their complex conjugates. The quotient $u/\bar u$ is $\zeta$, and its image $\sigma_2(u)/\sigma_2(\bar u)$ is $\zeta^2$. Both are on the unit circle.
:::

A number that is not a unit need not have this property. For $x = 2 + \zeta_5$ the quotient $x/\bar x$ has the absolute value $1$, but it is not an integer, because $x$ and $\bar x$ generate different primes of norm $11$.

::: remark rem:cyfd-hypothesis (Where the hypotheses enter)
In $\mathbb{Z}[i]$ the step that excludes the sign fails, because the prime $1 - i$ divides $2$. For composite $n$ the conclusion can also fail. The number $u = 1 - \zeta_{15}$ is a unit with $u/\bar u = -\zeta_{15}$, and this is not the square of a root of unity of the field. The proof also uses that complex conjugation commutes with all automorphisms. In the field $\mathbb{Q}(\sqrt[3]{2}, \zeta_3)$ this is false, and there a unit $u$ can have a quotient $u/\bar u$ that is not a root of unity.
:::

## The real subfield

The real elements of $\mathbb{Q}(\zeta)$ form the field $K^+ = \mathbb{Q}(\zeta + \zeta^{-1})$ of degree $\frac{p-1}{2}$. The lemma says that the units of $\mathbb{Z}[\zeta]$ are the products of a power of $\zeta$ and a unit of $K^+$. For $p = 3$ the real field is $\mathbb{Q}$, and the units are the six numbers $\pm\zeta_3^j$.

For $p = 5$ the field $K^+$ is $\mathbb{Q}(\sqrt5)$. Let $\varepsilon = \frac{a + b\sqrt5}{2} > 1$ be a unit of it, with integers $a$ and $b$. Its conjugate $\varepsilon'$ is $\pm1/\varepsilon$, so $a = \varepsilon + \varepsilon' > 0$ and $b\sqrt5 = \varepsilon - \varepsilon' > 0$. Hence $a, b \geq 1$ and $\varepsilon \geq \gamma$. So $\gamma$ is the smallest unit that is larger than $1$. For any unit $\varepsilon > 0$ choose $k$ with $\gamma^k \leq \varepsilon < \gamma^{k+1}$. Then $\varepsilon\gamma^{-k}$ is a unit in $[1, \gamma)$, so it is $1$. So the units of $\mathbb{Z}[\zeta_5]$ are exactly the numbers $\pm\zeta_5^j\gamma^k$, and all of them are cyclotomic units.

::: corollary cor:cyfd-units-integer (A congruence with the conjugate) {lean="none: the proof uses the lemma of Kummer on units, which Mathlib does not have"}
Let $x$ and $y$ be integers, let $\alpha \in \mathbb{Z}[\zeta]$, and let $u$ be a unit with $x + \zeta y = u\alpha^p$. Then there is an integer $k$ with
$$ x + \zeta y \equiv \zeta^k(x + \zeta^{-1}y) \pmod p . $$ {#eq:cyfd-conjugate-congruence}
:::

::: proof
Write $\alpha = \sum a_i\zeta^i$. Modulo $p$ the $p$-th power is additive, so $\alpha^p \equiv \sum a_i^p\zeta^{ip} = \sum a_i^p$. This is an integer $c$. So also $\bar\alpha^p \equiv c$. With $u = \zeta^k\bar u$ we get $x + \zeta y \equiv \zeta^k\bar u c \equiv \zeta^k\bar u\bar\alpha^p$, and $\bar u\bar\alpha^p$ is the conjugate of $x + \zeta y$.
:::

The congruence @eq:cyfd-conjugate-congruence has four terms with integer coefficients, and this will be the contradiction in the first case. The unit $u$ has gone. The proof used only one bit of information about it, the exponent $k$.

::: check chk:cyfd-units
1. Write the unit $1 + \zeta_7$ of $\mathbb{Z}[\zeta_7]$ as $\zeta_7^r\varepsilon$ with a real unit $\varepsilon$ and $0 \leq r < 7$.
2. Is $1 - \zeta$ equal to a power of $\zeta$ times a real number? Why does this not contradict the lemma?
3. Find $r$ and a real unit $\varepsilon$ for $u = \zeta_5 + \zeta_5^2$.
:::
