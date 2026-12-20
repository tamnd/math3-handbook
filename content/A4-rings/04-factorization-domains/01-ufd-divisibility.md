---
title: Divisibility in a domain
---

In this chapter $R$ is always an [[integral-domain|integral domain]]: a commutative ring with $1 \neq 0$ and no zero divisors. The cancellation law of @prop:idom-cancellation holds: if $ab = ac$ and $a \neq 0$, then $b = c$. We use it all the time.

## Divisors and ideals

For $a$ and $b$ in $R$, we say that $b$ [[divides]] $a$, and write $b \mid a$, when $a = bc$ for some $c$ in $R$. This is the definition of F1 for the integers, with $R$ in place of $\mathbb{Z}$. Every unit divides every element, since $a = u(u^{-1}a)$. The elements that divide $1$ are exactly the units.

Divisibility is a statement about [[principal-ideal|principal ideals]]. Recall that $(a) = \{ra : r \in R\}$ is the set of multiples of $a$.

::: proposition prop:ufd-divides-ideal (Divisibility as inclusion of ideals)
For $a$ and $b$ in $R$, $b \mid a$ exactly when $(a) \subseteq (b)$.
:::

::: proof
If $a = bc$, then each multiple $ra = (rc)b$ of $a$ is a multiple of $b$, so $(a) \subseteq (b)$. Conversely, if $(a) \subseteq (b)$, then $a \in (b)$, so $a = cb$ for some $c$.
:::

::: lean prop:ufd-divides-ideal
:::

So a divisor gives a larger ideal. In $\mathbb{Z}$, $2 \mid 6$ and $(6) \subseteq (2)$: the multiples of 6 are among the multiples of 2. The inclusion is the wrong way round at first sight, so read it as "$(6)$ is a smaller set".

## Associates

::: definition def:ufd-associates (Associates)
Two elements $a$ and $b$ of $R$ are **associates**, written $a \sim b$, when $a = ub$ for a unit $u$ of $R$.
:::

::: lean def:ufd-associates
:::

The relation $\sim$ is an equivalence relation, since the units form a group. Associates divide each other: $a = ub$ and $b = u^{-1}a$.

::: proposition prop:ufd-associates-ideal (Associates and ideals)
For $a$ and $b$ in a domain $R$, the following are equivalent: $a \sim b$; $a \mid b$ and $b \mid a$; $(a) = (b)$.
:::

::: proof
We showed that associates divide each other, and by @prop:ufd-divides-ideal the second and third conditions are the same. Suppose that $a = bc$ and $b = ad$. Then $a = adc$. If $a = 0$, then $b = ad = 0$ and $a = 1 \cdot b$. If $a \neq 0$, cancellation gives $dc = 1$, so $c$ is a unit and $a \sim b$.
:::

::: lean prop:ufd-associates-ideal
:::

The proof uses cancellation. In a ring with zero divisors two generators of one ideal need not be associates, but such rings do not appear in this chapter.

::: example ex:ufd-associates (Associates in three rings)
1. In $\mathbb{Z}$ the units are $\pm 1$, so the associates of $n$ are $n$ and $-n$. Each nonzero class has exactly one positive member.
2. In $F[x]$ over a field $F$ the units are the nonzero constants (A2, Chapter 5). So the associates of $f$ are the products $cf$ with $c \neq 0$. Each nonzero class has exactly one monic member.
3. In $\mathbb{Z}[i]$ the units are $1$, $i$, $-1$ and $-i$ (@prop:idom-units-norm). So $z$ has the four associates $z$, $iz$, $-z$ and $-iz$. Multiplication by $i$ turns the plane by a quarter turn, so the four associates form a square around $0$ (@fig:ufd-associates). Exactly one of them lies in the quadrant $\operatorname{Re} z > 0$, $\operatorname{Im} z \geq 0$.
:::

::: figure fig:ufd-associates {fig=a4-ufd-associates width=0.75}
The four associates of $3 + 2i$ in $\mathbb{Z}[i]$: $3 + 2i$, $i(3 + 2i) = -2 + 3i$, $-3 - 2i$ and $2 - 3i$. They are the corners of a square with centre $0$. The shaded quadrant holds exactly one associate of each nonzero Gaussian integer.
:::

In each of these rings we pick a normal form for each class of associates: the positive integer, the monic polynomial, the Gaussian integer in the shaded quadrant. Then a statement such as "the factorization is unique up to associates" becomes "the factorization into normal forms is unique, up to a unit in front".

## Greatest common divisors

::: definition def:ufd-gcd (Greatest common divisor)
Let $a$ and $b$ be elements of $R$. An element $d$ of $R$ is a **greatest common divisor** of $a$ and $b$ when $d \mid a$ and $d \mid b$, and every common divisor $c$ of $a$ and $b$ divides $d$.
:::

::: lean def:ufd-gcd
:::

"Greatest" here means "greatest for divisibility", not "greatest in size". If $d$ and $d'$ are both greatest common divisors, then $d \mid d'$ and $d' \mid d$, so $d \sim d'$ by @prop:ufd-associates-ideal. So a gcd is unique up to associates, and we write $\gcd(a, b)$ for any one of them. In $\mathbb{Z}$, $\gcd(12, 18)$ is $6$ or $-6$, and F1 picks the positive one.

The definition does not say that a gcd exists, and in some domains it does not.

::: example ex:ufd-no-gcd (Two elements with no gcd)
In $\mathbb{Z}[\sqrt{-5}]$ let $a = 6$ and $b = 2(1 + \sqrt{-5})$. Both $2$ and $1 + \sqrt{-5}$ divide $a$ and $b$, since $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. Suppose that $d$ is a gcd of $a$ and $b$. We use the norm $N(x + y\sqrt{-5}) = x^2 + 5y^2$, which is multiplicative (@prop:idom-norm-multiplicative).

- $d$ divides $6$ and $2 + 2\sqrt{-5}$, so $N(d)$ divides $N(6) = 36$ and $N(2 + 2\sqrt{-5}) = 24$. So $N(d)$ divides 12.
- $2 \mid d$ and $(1 + \sqrt{-5}) \mid d$, so $4 \mid N(d)$ and $6 \mid N(d)$. So 12 divides $N(d)$.

Thus $N(d) = 12$. But $x^2 + 5y^2 = 12$ has no solution in integers: $y = 0$ gives $x^2 = 12$, $y = \pm 1$ gives $x^2 = 7$, and $\lvert y \rvert \geq 2$ gives a norm of at least 20. So $6$ and $2 + 2\sqrt{-5}$ have no gcd.
:::

Later sections show that gcds exist in the good rings of this chapter, and in a principal ideal domain they satisfy Bézout's identity.

::: check chk:ufd-divisibility
1. List the associates of $2 - i$ in $\mathbb{Z}[i]$, and find the one in the quadrant $\operatorname{Re} z > 0$, $\operatorname{Im} z \geq 0$.
2. Does $1 + i$ divide $3 + 5i$ in $\mathbb{Z}[i]$? Does $2 + i$ divide it?
3. In $\mathbb{Q}[x]$, which elements are associates of $2x^2 - 4$? Which one is monic?
4. Show that $(1 + i) = (1 - i)$ as ideals of $\mathbb{Z}[i]$.
:::
