---
title: Rings of fractions
---

The field $\mathbb{Q}$ inverts every nonzero integer. We can also invert only some of them. The fractions $a/2^k$ with integers $a$ and $k \geq 0$ form a ring: a sum or a product of two such fractions is again one. The fractions $a/b$ with $b$ odd form a ring too. These rings lie between $\mathbb{Z}$ and $\mathbb{Q}$. This section is a first look at the construction, which A7 develops for all commutative rings.

## Multiplicative sets

A set of denominators must be closed under products, since $\frac{a}{s} \cdot \frac{b}{t} = \frac{ab}{st}$.

::: definition def:idom-multiplicative-set (Multiplicative set)
Let $R$ be a commutative ring. A **multiplicative set** of $R$ is a subset $S$ of $R$ with $1 \in S$ and $st \in S$ for all $s$ and $t$ in $S$.
:::

::: lean def:idom-multiplicative-set
:::

::: example ex:idom-multiplicative-sets (Multiplicative sets)
1. The powers $1, f, f^2, \dots$ of an element $f$. For $f = 2$ in $\mathbb{Z}$ these are the numbers $2^k$.
2. The set $R \setminus \{0\}$, when $R$ is a domain. This is exactly the definition of a domain.
3. The complement $R \setminus P$ of a prime ideal $P$. It contains $1$ since $P \neq R$. If $s, t \notin P$, then $st \notin P$, by the definition of a prime ideal.
4. For a prime $p$, the integers that $p$ does not divide. This is the case $P = p\mathbb{Z}$ of the previous example.
5. The group of units $R^{\times}$.
:::

## The ring S⁻¹R

For the rest of the section, $R$ is a domain and $S$ is a multiplicative set with $0 \notin S$. We take the denominators in $S$ inside the field $\operatorname{Frac} R$.

::: definition def:idom-ring-of-fractions (Ring of fractions)
Let $R$ be an integral domain and $S$ a multiplicative set of $R$ with $0 \notin S$. The **ring of fractions** of $R$ with denominators in $S$ is the set
$$ S^{-1}R = \Big\{ \frac{a}{s} : a \in R, \ s \in S \Big\} \subseteq \operatorname{Frac} R . $$
:::

::: lean def:idom-ring-of-fractions
:::

::: proposition prop:idom-ring-of-fractions (Rings of fractions are rings)
The set $S^{-1}R$ is a subring of $\operatorname{Frac} R$ that contains $R$, and every element of $S$ is a unit of $S^{-1}R$.
:::

::: proof
It contains $1 = 1/1$, and $a = a/1$ for every $a$ in $R$. For $a/s$ and $b/t$ in $S^{-1}R$,
$$ \frac{a}{s} - \frac{b}{t} = \frac{at - bs}{st}, \qquad \frac{a}{s} \cdot \frac{b}{t} = \frac{ab}{st} , $$
and $st \in S$. So $S^{-1}R$ is a subring by @prop:rng-subring-test. For $s$ in $S$, $1/s$ lies in $S^{-1}R$, and $s \cdot (1/s) = 1$.
:::

::: lean prop:idom-ring-of-fractions
:::

A ring of fractions is a domain, as a subring of a field. Its field of fractions is $\operatorname{Frac} R$ again, since every $a/b$ with $b \neq 0$ is a quotient of $a$ and $b$ in $S^{-1}R$.

::: example ex:idom-rings-of-fractions (Rings of fractions)
1. $S = \{1, 2, 4, \dots\}$ in $\mathbb{Z}$ gives the ring $\mathbb{Z}[\tfrac12]$ of the fractions $a/2^k$. Its units are the numbers $\pm 2^k$ with $k \in \mathbb{Z}$.
2. $S = \mathbb{Z} \setminus p\mathbb{Z}$ gives the ring $\mathbb{Z}_{(p)}$ of the fractions $a/b$ with $p \nmid b$. For $p = 3$ it contains $\tfrac12$ and $\tfrac57$, but not $\tfrac13$.
3. $S = R \setminus \{0\}$ gives $S^{-1}R = \operatorname{Frac} R$.
4. $S = R^{\times}$ gives $S^{-1}R = R$, since $a/u = au^{-1}$ lies in $R$ already.
5. For a prime ideal $P$ of $R$, $S = R \setminus P$ gives a ring $R_P$, the localization of $R$ at $P$. So $\mathbb{Z}_{(p)}$ is the localization of $\mathbb{Z}$ at $p\mathbb{Z}$.
:::

@fig:idom-tower shows $\mathbb{Z}_{(3)}$ between $\mathbb{Z}$ and $\mathbb{Q}$, beside two domains and their fields of fractions. @fig:idom-localization shows the fractions of $\mathbb{Z}_{(3)}$ with small denominators.

::: figure fig:idom-tower {fig=a4-idom-tower width=0.9}
Left: $\mathbb{Z} \subset \mathbb{Z}_{(3)} \subset \mathbb{Q}$. Middle: $\mathbb{Z}[i] \subset \mathbb{Q}(i)$. Right: $F[x] \subset F(x)$. Each box holds an element that the ring below it does not contain. The shaded boxes are fields.
:::

::: figure fig:idom-localization {fig=a4-idom-localization width=0.9}
The fractions $a/b$ in $[0, 2]$ in lowest terms, with the denominator $b = 1, \dots, 9$ in row $b$. The filled points lie in $\mathbb{Z}_{(3)}$. The hollow points, in the rows $b = 3, 6, 9$, do not.
:::

## The ring Z_(p)

The ring $\mathbb{Z}_{(p)}$ is the simplest ring of fractions after $\mathbb{Q}$. Its ideals are easy to list. Each nonzero element of $\mathbb{Z}_{(p)}$ has the form $a/b$ in lowest terms, with $p \nmid b$. We can write $a = p^k a'$ with $k \geq 0$ and $p \nmid a'$, and then
$$ \frac{a}{b} = p^k \cdot \frac{a'}{b} . $$ {#eq:idom-zp-form}
The second factor is a unit of $\mathbb{Z}_{(p)}$, with inverse $b/a'$.

::: proposition prop:idom-local (The ring Z_(p) has one maximal ideal)
Let $p$ be a prime. The units of $\mathbb{Z}_{(p)}$ are the fractions $a/b$ in lowest terms with $p \nmid a$. The set $M = p\mathbb{Z}_{(p)}$ of the non-units is an ideal, and it is the only maximal ideal of $\mathbb{Z}_{(p)}$.
:::

::: proof
If $p \nmid a$, then $b/a$ lies in $\mathbb{Z}_{(p)}$, and it is the inverse of $a/b$. If $p \mid a$ and $(a/b)(c/e) = 1$ with $p \nmid e$, then $ac = be$, so $p$ divides $be$, and $p \mid b$ or $p \mid e$ by Euclid's lemma. This is false. So the non-units are $0$ and the elements with $k \geq 1$ in @eq:idom-zp-form, which form the set $M = p\mathbb{Z}_{(p)}$. This set is a principal ideal. An ideal $I \neq \mathbb{Z}_{(p)}$ contains no unit, so $I \subseteq M$. So $M$ is maximal, and every ideal other than the whole ring lies in $M$. So $M$ is the only maximal ideal.
:::

::: lean prop:idom-local
:::

A commutative ring with exactly one maximal ideal is called local. The localization $R_P$ is always local, with the maximal ideal $P R_P$, as A7 shows. @exr:idom-zp-ideals shows that the ideals of $\mathbb{Z}_{(p)}$ form the chain
$$ \mathbb{Z}_{(p)} \supset p\mathbb{Z}_{(p)} \supset p^2\mathbb{Z}_{(p)} \supset \dots \supset (0) . $$
In $\mathbb{Z}$ every prime gives a maximal ideal. In $\mathbb{Z}_{(p)}$ the other primes have become units, and only $p$ is left. Localization keeps one prime and forgets the rest. This is why A7 uses it to study a ring one prime at a time.

::: check chk:idom-localization
1. Which of the sets $\{1, 3, 9, 27, \dots\}$, $\{1\} \cup 2\mathbb{Z}$, the odd integers, and $\{1, 2, 3\}$ are multiplicative sets of $\mathbb{Z}$?
2. Is $\tfrac{10}{21}$ in $\mathbb{Z}_{(3)}$? In $\mathbb{Z}_{(5)}$? Is it a unit of either ring?
3. Write $\tfrac{18}{5}$ in the form $p^k u$ of @eq:idom-zp-form in $\mathbb{Z}_{(3)}$.
:::
