---
title: Reciprocity for polynomials
---

By @prop:lpos-quadratic the behavior of $P$ in $F(\sqrt g)$ depends on one question: is $g$ a square modulo $P$? For a fixed $g$ and many $P$ this looks like many separate computations. A law of reciprocity turns it into one computation modulo $g$. In this section $q$ is odd.

## The symbol

::: definition def:lpos-symbol (Quadratic symbol for polynomials)
Let $a \in A$ and let $P$ be monic and irreducible. We set $\left(\frac aP\right) = 0$ if $P \mid a$. Otherwise it is $1$ if $a$ is a square modulo $P$, and $-1$ if not. For a monic polynomial $b = P_1 \cdots P_r$ with monic irreducible factors, which may be equal, we set
$$ \left(\frac ab\right) = \prod_{i = 1}^r \left(\frac a{P_i}\right) , \qquad \left(\frac a1\right) = 1 . $$ {#eq:lpos-jacobi}
:::

::: lean def:lpos-symbol
:::

The group $(A/P)^\times$ is cyclic of order $\lvert P \rvert - 1$. So we have Euler's criterion
$$ \left(\frac aP\right) \equiv a^{(\lvert P \rvert - 1)/2} \pmod P , $$ {#eq:lpos-euler}
and the symbol is multiplicative in $a$. By definition it is multiplicative in $b$ too, and it depends only on the class of $a$ modulo $b$. For $c \in \mathbb{F}_q^\times$ let $\chi(c) = 1$ if $c$ is a square in $\mathbb{F}_q$, and $\chi(c) = -1$ if not.

The analog of the supplement for $-1$ concerns constants. With $d = \deg P$ we have $\frac{q^d - 1}2 = \frac{q - 1}2(1 + q + \dots + q^{d - 1})$ and $c^q = c$. So
$$ \left(\frac cb\right) = \chi(c)^{\deg b} \qquad (c \in \mathbb{F}_q^\times) , $$ {#eq:lpos-constant}
first for $b = P$ and then for all monic $b$. A constant is a square modulo each $P$ of even degree. There is no analog of the supplement for $2$.

## The law

::: theorem thm:lpos-reciprocity (Reciprocity law for polynomials) {lean="none: Mathlib has quadratic reciprocity only for the integers"}
Let $q$ be odd, and let $P$ and $Q$ be different monic irreducible polynomials in $\mathbb{F}_q[t]$. Then
$$ \left(\frac PQ\right)\left(\frac QP\right) = (-1)^{\frac{q - 1}2\deg P\deg Q} . $$ {#eq:lpos-reciprocity}
:::

::: proof
The plan is to write the symbol as a power of the [[resultant|resultant]] $\operatorname{Res}(P, Q)$. The resultant changes only by a sign if we exchange its arguments.

Let $d = \deg P$, and let $\beta$ be a root of $P$ in an algebraic closure of $\mathbb{F}_q$. Then $A/(P) \cong \mathbb{F}_q(\beta)$, and the class of $Q$ goes to $Q(\beta)$. The roots of $P$ are $\beta, \beta^q, \dots, \beta^{q^{d - 1}}$, and $Q(\beta)^{q^i} = Q(\beta^{q^i})$ since $Q$ has its coefficients in $\mathbb{F}_q$. So Euler's criterion gives in this field
$$ \left(\frac QP\right) = Q(\beta)^{\frac{q^d - 1}2} = \Bigl( \prod_{i = 0}^{d - 1} Q(\beta^{q^i}) \Bigr)^{\frac{q - 1}2} = \operatorname{Res}(P, Q)^{\frac{q - 1}2} . $$ {#eq:lpos-resultant}
The last step is @def:splf-resultant for monic $P$. In the same way $\left(\frac PQ\right) = \operatorname{Res}(Q, P)^{\frac{q - 1}2}$. The product formula for the resultant shows
$$ \operatorname{Res}(P, Q) = \prod_{P(\beta) = 0}\ \prod_{Q(\gamma) = 0} (\beta - \gamma) = (-1)^{\deg P\deg Q}\operatorname{Res}(Q, P) . $$
So the two symbols differ by the factor $(-1)^{\frac{q - 1}2\deg P\deg Q}$. This holds in $\mathbb{F}_q$, and there $1 \neq -1$.
:::

We call this the **reciprocity law for polynomials**. In $\mathbb{Z}$ the sign is $(-1)^{\frac{p - 1}2 \cdot \frac{\ell - 1}2}$ (@thm:rcp-reciprocity). The number $\frac{p - 1}2$ is replaced by $\frac{q - 1}2\deg P$, and modulo $2$ this is $\frac{\lvert P \rvert - 1}2$. So both laws have the same form, but none of the proofs for $\mathbb{Z}$ is as short.

::: corollary cor:lpos-jacobi (Reciprocity for all monic polynomials) {lean="none: the proof needs the reciprocity law for polynomials, which this library has not stated yet"}
Let $a, b \in A$ be monic and without a common factor. Then $\left(\frac ab\right)\left(\frac ba\right) = (-1)^{\frac{q - 1}2\deg a\deg b}$.
:::

::: proof
Both sides are multiplicative in $a$ and in $b$, because the degree is additive. For irreducible $a$ and $b$ it is the theorem.
:::

::: example ex:lpos-symbols (Two symbols by hand)
Let $q = 3$, so $\frac{q - 1}2 = 1$ and $\chi(-1) = -1$.

1. Modulo $t + 1$ we have $t \equiv -1$, so $\left(\frac t{t + 1}\right) = \chi(-1) = -1$. Modulo $t$ we have $t + 1 \equiv 1$, so $\left(\frac{t + 1}t\right) = 1$. The product is $-1 = (-1)^{1 \cdot 1 \cdot 1}$.
2. We compute $\left(\frac{t^2 + 1}{t^3 - t + 1}\right)$ like a greatest common divisor. The degrees $2$ and $3$ give the sign $+$. Modulo $t^2 + 1$ the polynomial $t^3 - t + 1$ is $t + 1$. The degrees $2$ and $1$ also give the sign $+$, and $t^2 + 1$ has the value $2 = -1$ at $t = -1$. So
$$ \left(\frac{t^2 + 1}{t^3 - t + 1}\right) = \left(\frac{t^3 - t + 1}{t^2 + 1}\right) = \left(\frac{t + 1}{t^2 + 1}\right) = \left(\frac{t^2 + 1}{t + 1}\right) = \chi(-1) = -1 . $$
This agrees with @ex:lpos-two-cubics, where $t^2 + 1$ is inert.
:::

The table of @fig:lpos-reciprocity has the symbols for all pairs of small degree over $\mathbb{F}_3$.

::: figure fig:lpos-reciprocity {fig=t5-lpos-reciprocity width=0.8}
The symbols $\left(\frac PQ\right)$ over $\mathbb{F}_3$ for the monic irreducible polynomials of degree $1$ and $2$. $P$ gives the row and $Q$ the column. The table is symmetric except in the block of the degrees $1$ and $1$. There a sign changes at the diagonal.
:::

::: pitfall pit:lpos-jacobi (The symbol 1 does not mean a square)
As for the Jacobi symbol in $\mathbb{Z}$, $\left(\frac ab\right) = 1$ does not imply that $a$ is a square modulo $b$ if $b$ is reducible. Take $q = 3$, $a = -1$ and $b = t(t + 1)$. The symbol is $(-1)(-1) = 1$. But $-1$ is not a square modulo $t$.
:::

::: check chk:lpos-reciprocity
1. Let $q \equiv 1 \pmod 4$. What does the theorem say in this case?
2. Compute $\left(\frac{t^2 + t + 1}{t}\right)$ and $\left(\frac t{t^2 + t + 1}\right)$ over $\mathbb{F}_5$. Is $t^2 + t + 1$ irreducible?
3. For which $P$ over $\mathbb{F}_3$ is $t$ a square modulo $P$? Answer with $P(0)$ and $\deg P$.
:::
