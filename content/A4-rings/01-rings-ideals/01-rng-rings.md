---
title: Rings
---

The integers have two operations. Addition makes them an abelian group, as A3 showed, and multiplication ties into addition through the distributive law $a(b + c) = ab + ac$. A ring is any set with two operations that behave in this way.

## The axioms

::: definition def:rng-ring (Ring)
A **ring** is a set $R$ with two binary operations, an addition $(a, b) \mapsto a + b$ and a multiplication $(a, b) \mapsto ab$, such that:

1. $(R, +)$ is an abelian group, with identity $0$ and with $-a$ as the inverse of $a$;
2. the multiplication is associative: $(ab)c = a(bc)$ for all $a, b, c$;
3. there is an element $1$ with $1a = a1 = a$ for all $a$;
4. the distributive laws hold: $a(b + c) = ab + ac$ and $(a + b)c = ac + bc$ for all $a, b, c$.
:::

::: lean def:rng-ring
:::

The first axiom is the definition of an [[abelian-group|abelian group]] from A3 (@def:grp-abelian), and the additive group of $R$ is that group. The multiplication does not make $R$ a group, since $0$ has no inverse (except in one small ring below). The two distributive laws are the only axioms that connect the two operations. Without them, a ring would be two unrelated structures on one set.

The element $1$ is unique: if $1'$ is a second one, then $1 = 1 \cdot 1' = 1'$. We call it the identity of $R$. Some books do not ask for an identity, and for them the even integers $2\mathbb{Z}$ are a ring. In this volume every ring has a $1$, and so $2\mathbb{Z}$ is not a ring.

::: definition def:rng-commutative (Commutative ring)
A ring $R$ is a **commutative ring** when $ab = ba$ for all $a, b$ in $R$.
:::

::: lean def:rng-commutative
:::

::: example ex:rng-number-rings (Rings of numbers)
1. The integers $\mathbb{Z}$, the rationals $\mathbb{Q}$, the reals $\mathbb{R}$ and the complex numbers $\mathbb{C}$ are commutative rings with the usual operations. The axioms are the rules of arithmetic.
2. Each [[field]] of A1 (@def:field) is a commutative ring. A field asks for more: every nonzero element has an inverse.
3. The ring $\mathbb{Z}/n$ for $n \geq 1$ is the set $\{0, 1, \dots, n - 1\}$ of [[residue-class|residue classes]] modulo $n$, with addition and multiplication modulo $n$. These operations are well defined by @prop:pc-congruence-arithmetic of the companion volume on proofs. The axioms hold in $\mathbb{Z}/n$ because they hold in $\mathbb{Z}$.
:::

@fig:rng-two-tables writes out the two tables of $\mathbb{Z}/6$. The addition table is the table of a cyclic group: each row is the row above it moved one place. The multiplication table has no such pattern. Its row of $0$ is all $0$, its row of $1$ copies the headings, and the rows of $2$, $3$ and $4$ repeat some values and miss others.

::: figure fig:rng-two-tables {fig=a4-rng-two-tables width=0.95}
The two tables of $\mathbb{Z}/6$, with the cells that hold $0$ dark. Left: the addition table, in which every row holds each element once. Right: the multiplication table, with the cells that hold $1$ ringed. The rows of $1$ and $5$ hold each element once. The rows of $2$, $3$ and $4$ hold $0$ away from the first column, and they miss some elements.
:::

## The zero ring

The set $\{0\}$ with $0 + 0 = 0$ and $0 \cdot 0 = 0$ is a ring. Its identity is $0$, so $1 = 0$ in it. This is the zero ring, and it is the ring $\mathbb{Z}/1$. It is the only ring in which $1 = 0$, as part 5 of @prop:rng-basic-rules shows. Most theorems of this volume exclude it with the words "a ring with $1 \neq 0$".

## Rules from the axioms

The rules of signs that we use for numbers follow from the axioms. So they hold in every ring, including the rings of matrices and of functions in the next section.

::: proposition prop:rng-basic-rules (Rules of signs)
Let $R$ be a ring and let $a, b, c \in R$. Then:

1. $0a = a0 = 0$;
2. $(-a)b = a(-b) = -(ab)$;
3. $(-a)(-b) = ab$;
4. $(-1)a = -a$;
5. if $1 = 0$, then $R = \{0\}$;
6. $a(b - c) = ab - ac$ and $(a - b)c = ac - bc$.
:::

::: proof
1. By the distributive law, $0a = (0 + 0)a = 0a + 0a$. Add $-(0a)$ to both sides to get $0 = 0a$. The proof of $a0 = 0$ is the same with the other distributive law.
2. By part 1, $ab + (-a)b = (a + (-a))b = 0b = 0$. So $(-a)b$ is the additive inverse of $ab$, which is unique in the group $(R, +)$. Thus $(-a)b = -(ab)$. In the same way $a(-b) = -(ab)$.
3. By part 2 twice, $(-a)(-b) = -(a(-b)) = -(-(ab)) = ab$.
4. By part 2, $(-1)a = -(1a) = -a$.
5. If $1 = 0$, then $a = 1a = 0a = 0$ for every $a$, by part 1.
6. By the distributive law and part 2, $a(b - c) = ab + a(-c) = ab - ac$. The second rule is similar.
:::

::: lean prop:rng-basic-rules
:::

The proof of part 1 is the reason why $0$ has no inverse in a ring with $1 \neq 0$: if $0b = 1$, then $1 = 0$. So "division by zero" is impossible in every ring other than the zero ring.

Multiples and powers are defined as in A3. For an integer $k \geq 1$, $ka$ is the sum $a + a + \dots + a$ of $k$ terms, $0a$ is $0$, and $(-k)a$ is $-(ka)$. These are the multiples of $a$ in the group $(R, +)$. The power $a^k$ is the product of $k$ copies of $a$, with $a^0 = 1$. The laws $a^j a^k = a^{j+k}$ and $(a^j)^k = a^{jk}$ hold by associativity, and $(ka)b = k(ab) = a(kb)$ holds by the distributive laws.

::: example ex:rng-binomial (The square of a sum)
In every ring, $(a + b)^2 = (a + b)a + (a + b)b = a^2 + ba + ab + b^2$. When $ab = ba$, this is $a^2 + 2ab + b^2$. In a commutative ring, the binomial theorem holds by the usual proof, since that proof uses only the distributive laws and $ab = ba$. In a ring that is not commutative, the term $ab + ba$ need not be $2ab$. @exr:rng-square-of-sum finds two matrices with $(A + B)^2 \neq A^2 + 2AB + B^2$.
:::

::: pitfall pit:rng-cancel (Cancellation can fail)
From $ab = ac$ with $a \neq 0$ we cannot conclude $b = c$. In $\mathbb{Z}/6$ we have $3 \cdot 1 = 3 \cdot 5 = 3$, but $1 \neq 5$. The rule $ab = ac \Rightarrow b = c$ needs an inverse of $a$, or at least the property that $a$ is not a zero divisor. @sec:rng-units studies both conditions.
:::

::: check chk:rng-rings
1. Is the set of odd integers with the usual operations a ring? Is the set of integers with the usual addition and the product $a * b = 0$?
2. Prove that $(a - b)(a + b) = a^2 - b^2$ in a commutative ring. Which step uses $ab = ba$?
3. In $\mathbb{Z}/6$, find $(-2)(-3)$ in two ways: with part 3 of @prop:rng-basic-rules, and by computing $-2$ and $-3$ first.
:::
