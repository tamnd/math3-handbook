---
title: Reduction to integers and full sets of conjugates
---

Suppose that $e^{\sqrt2} + e^{\sqrt3} = 0$. The numbers $\sqrt2$ and $-\sqrt2$ have the same algebraic properties, so we would like to use the relation $e^{-\sqrt2} + e^{\sqrt3} = 0$ too. We are not allowed to do this. An automorphism of a number field that sends $\sqrt2$ to $-\sqrt2$ is not continuous, and it does not respect $e^x$. But we can multiply the relation by the conjugate sums, as in Section 4.1. One factor has the value zero, and this is enough.

## The reduced relation

::: definition def:dlwt-complete (Complete formal sums)
A formal sum $C$ is *complete* if its coefficients are rational integers, its exponents are algebraic, and conjugate exponents have equal coefficients. The last condition says: if $\alpha$ is an exponent of $C$ and $\alpha'$ is a conjugate of $\alpha$ over $\mathbb{Q}$, then $\alpha'$ is an exponent of $C$ with the same coefficient.
:::

For example, $5 - 2[2\sqrt2] - 2[-2\sqrt2]$ is complete, and $[\sqrt2] - [-\sqrt2]$ is not. The exponent $0$ is allowed. It is its own only conjugate, so its coefficient may be any integer.

::: proposition prop:dlwt-reduction (Reduction to a complete sum) {lean="none: a step of the proof on paper"}
Let $A \neq 0$ be a formal sum with algebraic coefficients and exponents, and with $\operatorname{ev}(A) = 0$. Then there is a complete formal sum $C = \beta_1[\alpha_1] + \dots + \beta_n[\alpha_n]$ with $\operatorname{ev}(C) = 0$, with $n \geq 2$ distinct exponents, and with integers $\beta_i \neq 0$.
:::

The proof multiplies twice: first over the conjugates of the coefficients, then over the conjugates of the exponents. After each product we check three things: the formal sum is not zero, its value is zero, and its coefficients are rational.

::: proof
*The product for the coefficients.* Let $K \subset \mathbb{C}$ be a number field that is Galois over $\mathbb{Q}$ and contains the coefficients of $A$. Such a field exists: adjoin the coefficients and all their conjugates. Let $G$ be its Galois group. For $\sigma \in G$ and a formal sum $E$ with coefficients in $K$, let $E^\sigma$ be the formal sum in which $\sigma$ is applied to the coefficients and the exponents are not changed. Since $\sigma$ is an automorphism of $K$, we have $(EE')^\sigma = E^\sigma E'^\sigma$. Put
$$ B_0 = \prod_{\sigma \in G}A^\sigma . $$

- $B_0 \neq 0$. Each $A^\sigma$ is not zero, because $\sigma(\beta) \neq 0$ for $\beta \neq 0$. Now use @lem:dlwt-no-zero-divisors.
- $\operatorname{ev}(B_0) = 0$. By @eq:dlwt-value the value of $B_0$ is the product of the values of the factors. For $\sigma = \operatorname{id}$ the factor is $A$, with the value zero.
- The coefficients of $B_0$ are rational. For $\tau \in G$ we have $B_0^\tau = \prod_\sigma A^{\tau\sigma} = B_0$, because $\tau\sigma$ runs over $G$ if $\sigma$ does. So each coefficient of $B_0$ is fixed by $G$, and it is rational by @thm:ftgt-galois-equiv.

Let $B$ be $B_0$ times a common denominator of its coefficients. Then $B \neq 0$ has integer coefficients and the value zero.

*The product for the exponents.* Let $L \subset \mathbb{C}$ be a number field that is Galois over $\mathbb{Q}$ and contains the exponents of $B$. Let $H$ be its Galois group. For $\rho \in H$ and a formal sum $E$ with exponents in $L$, let $E_\rho$ be the formal sum in which each exponent $\alpha$ is replaced by $\rho(\alpha)$, and the coefficients are not changed. Since $\rho$ is injective, different exponents stay different. Since $\rho(\alpha + \alpha') = \rho(\alpha) + \rho(\alpha')$, we have $(EE')_\rho = E_\rho E'_\rho$. Put
$$ C = \prod_{\rho \in H}B_\rho . $$

- $C \neq 0$, because each $B_\rho$ has the same nonzero coefficients as $B$, and there are no zero divisors.
- $\operatorname{ev}(C) = 0$, because the factor for $\rho = \operatorname{id}$ is $B$.
- The coefficients of $C$ are integers, because those of all factors are.

*$C$ is complete.* For $\tau \in H$ we have $C_\tau = \prod_\rho B_{\tau\rho} = C$. The coefficient of $\tau(\alpha)$ in $C_\tau$ is the coefficient of $\alpha$ in $C$. So $\alpha$ and $\tau(\alpha)$ have the same coefficient in $C$. By @prop:ftgt-orbit-minpoly the conjugates of $\alpha$ over $\mathbb{Q}$ are the numbers $\tau(\alpha)$ with $\tau \in H$. Hence conjugate exponents have equal coefficients.

*At least two terms.* $C$ has a term, because $C \neq 0$. If $C = \beta[\alpha]$ with $\beta \neq 0$, then its value is $\beta e^\alpha \neq 0$. So $n \geq 2$.
:::

Only the factors for $\sigma = \operatorname{id}$ and $\rho = \operatorname{id}$ are known to have the value zero. We make no claim on the values of the others. The first product may change the exponents: they become sums of the old ones. Therefore the field $L$ is chosen after the first product. @fig:dlwt-reduction shows both products for one formal sum.

::: figure fig:dlwt-reduction {fig=t8-dlwt-reduction width=0.95}
The two products for $A = 1 - \sqrt2[\sqrt2]$. The first one makes the coefficients rational, the second one makes the set of exponents complete.
:::

::: example ex:dlwt-both-products (Both products for one sum)
Let $A = 1 - \sqrt2[\sqrt2]$. The coefficients lie in $K = \mathbb{Q}(\sqrt2)$, with two automorphisms. The first product is $B = (1 - \sqrt2[\sqrt2])(1 + \sqrt2[\sqrt2]) = 1 - 2[2\sqrt2]$. Now the exponents $0$ and $2\sqrt2$ lie in $L = \mathbb{Q}(\sqrt2)$. The second product is $C = (1 - 2[2\sqrt2])(1 - 2[-2\sqrt2]) = 5 - 2[2\sqrt2] - 2[-2\sqrt2]$. The conjugates $2\sqrt2$ and $-2\sqrt2$ have the same coefficient $-2$. The values of $A$, $B$ and $C$ are $-4.8170\ldots$, $-32.8376\ldots$ and $-28.9558\ldots$ None of them is zero. If $\operatorname{ev}(A)$ were zero, then all three would be.
:::

::: example ex:dlwt-four-sums (Four conjugate sums)
Let $A = [\sqrt2] + [\sqrt3]$. The coefficients are integers, so $B = A$. The field $L = \mathbb{Q}(\sqrt2, \sqrt3)$ has four automorphisms, given by the signs of the two roots. The four factors and their values are
$$ \begin{aligned} [\sqrt2] + [\sqrt3]&: \quad 9.7654\ldots, & [\sqrt2] + [-\sqrt3]&: \quad 4.2901\ldots, \\ [-\sqrt2] + [\sqrt3]&: \quad 5.8953\ldots, & [-\sqrt2] + [-\sqrt3]&: \quad 0.4200\ldots \end{aligned} $$
Their product is
$$ C = 4 + [2\sqrt2] + [-2\sqrt2] + [2\sqrt3] + [-2\sqrt3] + 2\sum[\pm\sqrt2 \pm \sqrt3] , $$
where the sum has four terms, one for each choice of the signs. There are $n = 9$ exponents in four sets of conjugates: $\{0\}$, two sets of two numbers and one set of four. The coefficients have the sum $4 + 4 + 8 = 16 = 2^4$. The value is $103.7448\ldots$, the product of the four values.
:::

The reduction is explicit, but the new relation can be long. If $A$ has $r$ terms and the groups have $g$ and $h$ elements, then $C$ has at most $r^{gh}$ terms. For the proof only finiteness matters.

::: pitfall pit:dlwt-conjugate-value (A conjugate sum is not a conjugate number)
It is tempting to say that $e^{-\sqrt2}$ is a conjugate of $e^{\sqrt2}$. But $e^{\sqrt2}$ is transcendental, as we shall prove, so it has no minimal polynomial. The conjugates in this section belong to the exponents and coefficients of formal sums. The map $\operatorname{ev}$ is applied only after the algebra is done.
:::

::: check chk:dlwt-reduction
1. Find a complete formal sum from $A = 2 - [\sqrt5]$. What are $n$ and the coefficients?
2. Which of these are complete: $3[\frac12] + [i] + [-i]$, $\ [\sqrt[3]{2}]$, $\ 1 + \sqrt2[1]$?
3. Where does the proof use that $\operatorname{ev}$ is multiplicative?
:::
