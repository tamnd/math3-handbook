---
title: Sums of exponentials as a ring
---

We want to multiply a relation by its conjugates. After this, does the new relation still say something? The product of two nonzero numbers is not zero, but one of our factors is a number that we suppose to be zero. All terms of the expanded product could cancel, and we would have only $0 = 0$. To exclude this we need to look at the sums before they have a value.

## Formal sums and their values

::: definition def:dlwt-ring (Formal sums of exponentials)
For a complex number $\alpha$ we take a symbol $[\alpha]$. A *formal sum* is a finite sum
$$ A = \beta_1[\alpha_1] + \dots + \beta_n[\alpha_n] $$
with distinct exponents $\alpha_i \in \mathbb{C}$ and coefficients $\beta_i \in \mathbb{C}$. Terms with the coefficient $0$ may be added or left out. Two formal sums are equal if each exponent has the same coefficient in both. The set $\mathcal{E}$ of the formal sums is a ring with the addition of coefficients and the product $[\alpha][\alpha'] = [\alpha + \alpha']$, extended to sums by the distributive law. The *value* of $A$ is the complex number
$$ \operatorname{ev}(A) = \beta_1e^{\alpha_1} + \dots + \beta_ne^{\alpha_n} . $$
:::

The unit of $\mathcal{E}$ is $[0]$, and we write $\beta$ for $\beta[0]$. The ring axioms follow from the rules for addition in $\mathbb{C}$. In algebra $\mathcal{E}$ is called the group ring of the additive group $\mathbb{C}$. The coefficient of $\gamma$ in a product $AA'$ is the sum of all $\beta_i\beta'_j$ with $\alpha_i + \alpha'_j = \gamma$.

From $e^{\alpha+\alpha'} = e^\alpha e^{\alpha'}$ (@thm:cps-exp-add) we get
$$ \operatorname{ev}(A + A') = \operatorname{ev}(A) + \operatorname{ev}(A'), \qquad \operatorname{ev}(AA') = \operatorname{ev}(A)\operatorname{ev}(A') . $$ {#eq:dlwt-value}
So $\operatorname{ev} \colon \mathcal{E} \to \mathbb{C}$ is a homomorphism of rings.

An **exponential sum with algebraic coefficients** is the value of a formal sum whose coefficients and exponents are all algebraic. The formal sums with this property form a ring too, because $\overline{\mathbb{Q}}$ is a field. On this smaller ring @thm:dlwt-linear says that $\operatorname{ev}(A) = 0$ only for $A = 0$. This is a statement on numbers, and it needs analysis. The lemma that we prove now is a statement on formal sums, and it is easy.

::: example ex:dlwt-product (A product with cancellation)
Multiply $[0] + [\sqrt2] + [-\sqrt2]$ by $[\sqrt2] - [0]$. The six products are in @fig:dlwt-product. Two pairs of cells cancel, and the result is $[2\sqrt2] - [-\sqrt2]$. The values are $5.3563\ldots$, $3.1132\ldots$ and their product $16.6757\ldots = e^{2\sqrt2} - e^{-\sqrt2}$.
:::

::: figure fig:dlwt-product {fig=t8-dlwt-product width=0.8}
The product of two formal sums as a table. A row and a column give the sum of their exponents and the product of their coefficients. Cells with the same mark cancel. The two shaded cells are left.
:::

::: pitfall pit:dlwt-value-zero (A nonzero formal sum can have the value zero)
The formal sum $[i\pi] + [0]$ is not zero, because it has the coefficient $1$ at two exponents. Its value is $e^{i\pi} + 1 = 0$. So $\operatorname{ev}$ is not injective on all of $\mathcal{E}$. The theorem says that it is injective if the exponents and the coefficients are algebraic. From "the value is zero" we may not conclude "the formal sum is zero", and to do so would assume the theorem.
:::

## An order that agrees with addition

A product of two nonzero polynomials is not zero, because the product of the leading terms has no partner. To use the same argument here we need to say which exponent is the leading one.

::: lemma lem:dlwt-order (An order of the complex numbers) {lean="none: Mathlib has the order as the lexicographic order of a product"}
For complex numbers let $z \prec w$ mean that $\operatorname{Re}z < \operatorname{Re}w$, or that $\operatorname{Re}z = \operatorname{Re}w$ and $\operatorname{Im}z < \operatorname{Im}w$.

1. For all $z, w$ exactly one of $z \prec w$, $z = w$, $w \prec z$ holds, and $z \prec w \prec u$ implies $z \prec u$.
2. If $z \prec w$, then $z + u \prec w + u$ for every $u$.
3. If $z \preceq w$ and $z' \preceq w'$, then $z + z' \preceq w + w'$, with equality only if $z = w$ and $z' = w'$.
:::

Here $z \preceq w$ means that $z \prec w$ or $z = w$.

::: proof
(1) Compare the real parts, and if they are equal compare the imaginary parts. Both comparisons are comparisons of real numbers, where these rules hold. (2) Adding $u$ adds the same real number to both real parts and the same real number to both imaginary parts. So each of the two comparisons has the same result as before. (3) By part 2, $z + z' \preceq w + z' \preceq w + w'$. If $z \prec w$ or $z' \prec w'$, then one of the two steps is strict, and by part 1 the sums are different.
:::

This order is made for sums. It does not agree with products: $0 \prec i$, but $i \cdot i = -1 \prec 0$. The field $\mathbb{C}$ has no order that agrees with both operations, and we do not need one.

For $A \neq 0$ let the *leading exponent* of $A$ be the largest exponent with a nonzero coefficient, in the order $\prec$. It exists because $A$ has finitely many terms.

::: lemma lem:dlwt-no-zero-divisors (No zero divisors) {lean="none: exercise exr:dlwt-lean proves it"}
Let $A, A' \in \mathcal{E}$ be nonzero, with the leading exponents $\lambda$ and $\lambda'$. Then $AA' \neq 0$, and its leading exponent is $\lambda + \lambda'$. So a product of finitely many nonzero formal sums is not zero.
:::

::: proof
Let $\alpha$ be an exponent of $A$ and $\alpha'$ an exponent of $A'$, both with nonzero coefficients. Then $\alpha \preceq \lambda$ and $\alpha' \preceq \lambda'$. By @lem:dlwt-order, $\alpha + \alpha' \preceq \lambda + \lambda'$, with equality only for $\alpha = \lambda$ and $\alpha' = \lambda'$. So exactly one product of terms contributes to the exponent $\lambda + \lambda'$. Its coefficient is the product of two nonzero complex numbers. All other exponents of $AA'$ are smaller. The last sentence follows by induction.
:::

@fig:dlwt-order shows the lemma for two formal sums. Two pairs of exponents can have the same sum, and then coefficients can cancel. The leading exponent is safe from this.

::: figure fig:dlwt-order {fig=t8-dlwt-order width=0.9}
Left: the exponents of $A$ (dots) and of $A'$ (squares) in @ex:dlwt-leading, with the leading exponents in color. Right: the sums of one exponent of each. The hollow point is reached twice. The colored point leads in $AA'$ and is reached once. Of two points with the largest real part the upper one leads.
:::

::: example ex:dlwt-leading (The sums of the figure)
Let $A = [1+i] - [1-i] + [0]$ and $A' = [i] + [-i]$. The leading exponents are $1 + i$ and $i$. The exponent $1$ is reached as $(1+i) + (-i)$ with the coefficient $1$ and as $(1-i) + i$ with the coefficient $-1$, so it cancels. We get $AA' = [1+2i] - [1-2i] + [i] + [-i]$. The leading exponent is $1 + 2i = (1+i) + i$, with the coefficient $1 \cdot 1$.
:::

::: check chk:dlwt-ring
1. Compute $([\sqrt2] - [0])([\sqrt2] + [0])$, and compare the values of both sides.
2. Order $2$, $1 + 5i$, $2 - i$, $1 - 5i$ from the smallest to the largest.
3. Let $AA' = [0]$. Show that $A$ has only one term. (Look at the smallest exponents also.)
:::
