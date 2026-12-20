---
title: Gauss's lemma
---

The opening of this chapter multiplied two primitive polynomials and got a primitive product. This section proves that this always happens, and it draws the main consequence: a polynomial over $R$ that factors over $K$ already factors over $R$. As in @sec:pring-content, $R$ is a UFD and $K = \operatorname{Frac} R$.

## The lemma

::: theorem thm:pring-gauss-lemma (Gauss's lemma)
Let $R$ be a UFD. The product of two primitive polynomials in $R[x]$ is primitive.
:::

::: proof
Let $f$ and $g$ be primitive, and assume that $fg$ is not. Then a prime element $p$ of $R$ divides every coefficient of $fg$. The ideal $(p)$ is prime (@prop:ufd-prime-ideal), so $R/(p)$ is a domain (@thm:rquo-prime-maximal). Let $f \mapsto \bar f$ be the homomorphism $R[x] \to (R/(p))[x]$ that reduces each coefficient modulo $p$ (@prop:pring-universal). Then
$$ \bar f \, \bar g = \overline{fg} = 0 . $$
The ring $(R/(p))[x]$ is a domain by @prop:pring-degree, so $\bar f = 0$ or $\bar g = 0$. That is, $p$ divides all coefficients of $f$ or all coefficients of $g$. This contradicts the assumption that $f$ and $g$ are primitive.
:::

::: lean thm:pring-gauss-lemma
:::

The statement is called **Gauss's lemma for polynomials**, to tell it from Gauss's lemma on quadratic residues in number theory. The proof turns a question about divisibility in $R$ into the fact that a polynomial ring over a domain has no zero divisors. @fig:pring-mod-p shows the step for two polynomials that are not primitive.

::: figure fig:pring-mod-p {fig=a4-pring-mod-p width=0.9}
The product $(4x + 6)(3x + 3) = 12x^2 + 30x + 18$, whose content is $6$, read modulo the two primes that divide it. Left: modulo $2$, the first factor becomes $0$ and the second becomes $x + 1$. Right: modulo $3$, the first factor becomes $x$ and the second becomes $0$. Each prime that divides all coefficients of the product divides all coefficients of one factor.
:::

The lemma gives the content of a product.

::: proposition prop:pring-content-product (The content of a product)
For nonzero $f$ and $g$ in $R[x]$, $\operatorname{cont}(fg) \sim \operatorname{cont}(f) \operatorname{cont}(g)$.
:::

::: proof
Write $f = c f_1$ and $g = d g_1$ with $c = \operatorname{cont}(f)$, $d = \operatorname{cont}(g)$ and $f_1$, $g_1$ primitive. Then $fg = cd \, (f_1 g_1)$, and $f_1 g_1$ is primitive by @thm:pring-gauss-lemma. By the uniqueness in @prop:pring-content-primitive, $cd$ is a content of $fg$.
:::

::: lean prop:pring-content-product
:::

::: example ex:pring-content-product (The content of a product over the integers)
Let $f = 4x + 6$ and $g = 3x + 3$. Then $\operatorname{cont}(f) = 2$ and $\operatorname{cont}(g) = 3$, and the product $12x^2 + 30x + 18$ has content $6$. For $f = 6x^2 + 10x + 15$ and $g = 10x + 3$, both contents are $1$, and the opening found the product $60x^3 + 118x^2 + 180x + 45$ with content $1$.
:::

## Irreducible over R and over K

A polynomial with integer coefficients may factor over $\mathbb{Q}$ with fractions in the factors. For example,
$$ 6x^2 + 5x + 1 = (x + \tfrac12)(6x + 2) . $$
Move the factor $2$ from the second factor to the first, and both factors have integer coefficients: $6x^2 + 5x + 1 = (2x + 1)(3x + 1)$. Gauss's lemma says that this repair always works.

::: lemma lem:pring-divides-primitive (Division by a primitive polynomial)
Let $f$ be primitive in $R[x]$ and let $g \in R[x]$. If $f$ divides $g$ in $K[x]$, then $f$ divides $g$ in $R[x]$.
:::

::: proof
If $g = 0$, then $g = f \cdot 0$. Let $g \neq 0$, and let $g = fh$ with $h \in K[x]$. Write $h = c h_1$ with $c \in K$ and $h_1$ primitive in $R[x]$ (@prop:pring-content-fraction). Then $g = c \, (f h_1)$, and $f h_1$ is primitive by @thm:pring-gauss-lemma. Also $g = \operatorname{cont}(g) g_1$ with $g_1$ primitive. The uniqueness in @prop:pring-content-fraction gives $c = u \operatorname{cont}(g)$ for a unit $u$ of $R$, so $c \in R$. Then $h = c h_1$ lies in $R[x]$.
:::

::: lean lem:pring-divides-primitive
:::

::: proposition prop:pring-irreducible-over-fraction-field (Irreducible over R and over K)
Let $f$ be a primitive polynomial in $R[x]$ of degree at least $1$.

1. If $f = GH$ in $K[x]$ with $\deg G = m$ and $\deg H = n$, then $f = gh$ in $R[x]$ with $\deg g = m$ and $\deg h = n$. In fact $g = aG$ and $h = a^{-1}H$ for some $a \in K$.
2. $f$ is irreducible in $R[x]$ exactly when it is irreducible in $K[x]$.
:::

::: proof
1. Write $G = a^{-1} g$ with $a \in K$ and $g$ primitive in $R[x]$ (@prop:pring-content-fraction). Then $g$ divides $f$ in $K[x]$, so by @lem:pring-divides-primitive, $f = gh$ with $h \in R[x]$. Since $gh = (aG)h = f = GH$, we get $h = a^{-1}H$, and the degrees are right.

2. The units of $K[x]$ are the nonzero constants and the units of $R[x]$ are the units of $R$ (@prop:pring-units). Let $f$ be irreducible in $K[x]$, and let $f = gh$ in $R[x]$. In $K[x]$ one factor is a unit, so it has degree $0$, say $g = b \in R$. Then $b$ divides every coefficient of $f$, so $b$ is a unit of $R$, since $f$ is primitive. So $f$ is irreducible in $R[x]$. Conversely, let $f$ be reducible in $K[x]$. Then $f = GH$ with $\deg G, \deg H \geq 1$, since $f$ is not a unit of $K[x]$. Part 1 gives $f = gh$ in $R[x]$ with $\deg g, \deg h \geq 1$. Neither factor is a unit, so $f$ is reducible in $R[x]$.
:::

::: lean prop:pring-irreducible-over-fraction-field
:::

The word primitive is needed in part 2. The polynomial $2x + 2$ is irreducible in $\mathbb{Q}[x]$, since it has degree $1$. In $\mathbb{Z}[x]$ it is $2 \cdot (x + 1)$, and neither factor is a unit.

::: example ex:pring-gauss-tests (Tests over the integers)
1. Is $x^3 - 3x + 1$ irreducible in $\mathbb{Q}[x]$? A factorization over $\mathbb{Q}$ would have a factor of degree $1$, so a rational root. By part 1 it would have a factor $bx + a$ in $\mathbb{Z}[x]$, and comparing the leading and constant terms gives $b = \pm 1$ and $a = \pm 1$. The values at $\pm 1$ are $-1$ and $3$, so there is no root. The polynomial is irreducible over $\mathbb{Q}$.
2. The polynomial $x^4 + 1$ has no rational root. Over $\mathbb{Q}$ it might be a product of two quadratics. By part 1 we may take them monic in $\mathbb{Z}[x]$: $(x^2 + ax + b)(x^2 + cx + d)$. Then $bd = 1$, $a + c = 0$ and $b + d + ac = 0$. So $b = d = \pm 1$ and $a^2 = \pm 2$, which has no integer solution. So $x^4 + 1$ is irreducible over $\mathbb{Q}$. @exr:pring-x4-plus-1 fills in the steps.
:::

The search in part 2 of the example is finite because the factors have integer coefficients. Over $\mathbb{Q}$ there would be infinitely many candidates. Chapter 6 builds faster tests on the same idea.

::: check chk:pring-gauss-lemma
1. Find the content of $(6x + 4)(15x^2 + 10)$ without multiplying out.
2. Factor $\tfrac14(8x^2 + 2x - 3)$ in $\mathbb{Q}[x]$ into two factors of degree $1$, then rescale them to get a factorization of $8x^2 + 2x - 3$ in $\mathbb{Z}[x]$.
3. Is $3x + 6$ irreducible in $\mathbb{Z}[x]$? In $\mathbb{Q}[x]$?
:::
