---
title: The Cantor normal form
---

Each natural number has exactly one notation in base 10, and in each other base $b \ge 2$. The same is true of ordinals, with any ordinal base $b \ge 2$. In base $\omega$ the digits are natural numbers, and the notation is the Cantor normal form.

## Normal forms

::: definition def:oar-normal-form (Normal form)
Let $b \ge 2$ be an ordinal. A *base-$b$ normal form* of an ordinal $\alpha$ is an expression

$$
\alpha = b^{\beta_1} \cdot \gamma_1 + b^{\beta_2} \cdot \gamma_2 + \dots + b^{\beta_k} \cdot \gamma_k
$$ {#eq:oar-normal-form}

with $k \ge 0$, exponents $\beta_1 > \beta_2 > \dots > \beta_k$, and digits $0 < \gamma_i < b$. For $k = 0$ the sum is empty and $\alpha = 0$. For $b = \omega$ the digits are natural numbers $c_i > 0$, and the expression is the **Cantor normal form** of $\alpha$:

$$
\alpha = \omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k .
$$
:::

::: lean def:oar-normal-form
:::

For a natural number $b$ and a natural number $\alpha$, the exponents are natural numbers too, and the base-$b$ normal form is the usual notation in base $b$, with the digits $0$ left out. For example $35 = 2^5 + 2^1 + 2^0$ in base 2.

The first lemma bounds a normal form by its leading term.

::: lemma lem:oar-normal-bound (A normal form is below its next power)
If $\beta_1 > \dots > \beta_k$ and $0 < \gamma_i < b$, with $k \ge 1$, then

$$
b^{\beta_1} \le b^{\beta_1} \cdot \gamma_1 + \dots + b^{\beta_k} \cdot \gamma_k < b^{\beta_1} \cdot (\gamma_1 + 1) \le b^{\beta_1 + 1} .
$$
:::

::: proof
The first inequality holds as $\gamma_1 \ge 1$. The last holds as $\gamma_1 + 1 \le b$. For the middle one we use induction on $k$. For $k = 1$, the term $b^{\beta_1} \cdot \gamma_1$ is less than $b^{\beta_1} \cdot \gamma_1 + b^{\beta_1} = b^{\beta_1} \cdot (\gamma_1 + 1)$. For $k > 1$, the tail $b^{\beta_2} \cdot \gamma_2 + \dots$ is less than $b^{\beta_2 + 1} \le b^{\beta_1}$, by the hypothesis. Add $b^{\beta_1} \cdot \gamma_1$ on the left, and use part 3 of @prop:oar-add-laws.
:::

::: lean lem:oar-normal-bound
:::

## Existence and uniqueness

::: theorem thm:oar-cantor-normal-form (Cantor normal form)
Let $b \ge 2$. Each ordinal $\alpha$ has exactly one base-$b$ normal form. In particular, each ordinal $\alpha > 0$ can be written in one way only as

$$
\alpha = \omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k
$$

with $\beta_1 > \dots > \beta_k$ and natural numbers $c_i > 0$.
:::

::: proof
*Existence.* We use induction on $\alpha$. For $\alpha = 0$ take $k = 0$. Let $\alpha > 0$, and let $S = \{\beta : b^\beta \le \alpha\}$. It contains $0$, and each element is at most $\alpha$, by part 6 of @prop:oar-exp-laws. Let $\beta_1 = \sup S$. By part 7 of @prop:oar-exp-laws, $b^{\beta_1} = \sup \{b^\beta : \beta \in S\} \le \alpha$, so $\beta_1$ is the greatest element of $S$. Divide by @thm:oar-division:

$$
\alpha = b^{\beta_1} \cdot \gamma_1 + \rho , \qquad \rho < b^{\beta_1} .
$$

Here $\gamma_1 > 0$, since otherwise $\alpha = \rho < b^{\beta_1}$. And $\gamma_1 < b$, since otherwise $\alpha \ge b^{\beta_1} \cdot b = b^{\beta_1 + 1}$, and $\beta_1 + 1 \in S$. Now $\rho < b^{\beta_1} \le \alpha$, so $\rho$ has a normal form by the hypothesis. If $\rho > 0$, its leading exponent $\beta_2$ has $b^{\beta_2} \le \rho < b^{\beta_1}$, so $\beta_2 < \beta_1$ by part 4 of @prop:oar-exp-laws. Put the term $b^{\beta_1} \cdot \gamma_1$ in front of the normal form of $\rho$.

*Uniqueness.* Again by induction on $\alpha$. Take a normal form @eq:oar-normal-form of $\alpha > 0$. By @lem:oar-normal-bound, $b^{\beta_1} \le \alpha < b^{\beta_1 + 1}$, so $\beta_1$ is the greatest $\beta$ with $b^\beta \le \alpha$. The tail $\rho = b^{\beta_2} \cdot \gamma_2 + \dots$ is less than $b^{\beta_2 + 1} \le b^{\beta_1}$, so $\alpha = b^{\beta_1} \cdot \gamma_1 + \rho$ is a division of $\alpha$ by $b^{\beta_1}$, and $\gamma_1$ and $\rho$ are the quotient and the remainder of @thm:oar-division. So $\beta_1$, $\gamma_1$ and $\rho$ depend only on $\alpha$. As $\rho < \alpha$, the hypothesis says that $\rho$ has only one normal form.
:::

::: lean thm:oar-cantor-normal-form
:::

The proof is an algorithm, if you can compute with the ordinals involved: take the greatest power $b^{\beta_1}$ that is at most $\alpha$, divide, and repeat with the remainder. For the natural numbers in base 10, this is the usual way to find the digits.

::: example ex:oar-normal-forms (Normal forms)
1. $(\omega + 1) \cdot 2 = \omega \cdot 2 + 1 = \omega^1 \cdot 2 + \omega^0 \cdot 1$, by @sec:oar-multiplication.
2. $\omega \cdot 3 + \omega^2 = \omega^2$: the leading power of $\alpha = \omega \cdot 3 + \omega^2$ is $\omega^2$, the quotient by $\omega^2$ is $1$, and the remainder is $0$. The small term on the left is absorbed.
3. $2^{\omega + 1} = 2^\omega \cdot 2 = \omega \cdot 2$. In base 2 this ordinal is the single term $2^{\omega + 1}$, and in base $\omega$ it is $\omega \cdot 2$.
4. The ordinal $\omega^{\omega + 1} \cdot 2 + \omega^3 + 5$ is in Cantor normal form. Its exponents $\omega + 1$, $3$ and $0$ have normal forms too: $\omega + 1 = \omega^1 + \omega^0$, $3 = \omega^0 \cdot 3$, and the exponent $1$ of $\omega^1$ is $\omega^0$.
:::

## Normal forms as trees

Part 4 of the example writes the exponents in normal form too, and then their exponents, and so on. The result is a tree, drawn in @fig:oar-cnf-tree. Each node is a term $\omega^\beta \cdot c$; it holds the coefficient $c$, and its children are the terms of the normal form of $\beta$. The leaves are the terms $\omega^0 \cdot c = c$.

::: figure fig:oar-cnf-tree {fig=f3-oar-cnf-tree width=0.85}
The Cantor normal form of $\omega^{\omega + 1} \cdot 2 + \omega^3 + 5$ as a tree. The root has one child for each term. Below a term $\omega^\beta \cdot c$ hang the terms of the normal form of the exponent $\beta$. A term with exponent $0$ is a leaf.
:::

The exponents need not be smaller than $\alpha$. Part 6 of @prop:oar-exp-laws gives $\beta_1 \le \omega^{\beta_1} \le \alpha$, but equality can hold: if $\omega^\varepsilon = \varepsilon$, then the normal form of $\varepsilon$ is $\omega^\varepsilon$, and its tree is not finite. The next section shows that this does not happen below the ordinal $\varepsilon_0$.

::: check chk:oar-cantor-normal-form
1. Write $\omega \cdot 2 + 3 + \omega$ and $(\omega^2 + 1) \cdot \omega$ in Cantor normal form.
2. Write the natural number $100$ in base-$3$ normal form.
3. Write $\omega^\omega$ in base-$2$ normal form. (Use $2^\omega = \omega$.)
:::
