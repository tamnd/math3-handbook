---
title: Kostant's partition function
---

Freudenthal's formula needs the multiplicities of all higher weights. Kostant's formula gives one multiplicity directly, as an alternating sum of values of the partition function $p$ of @def:hwm-partition-function.

## The formula

::: proposition prop:wchf-kostant (Kostant's multiplicity formula) {lean="none: needs the Weyl character formula and the partition function; Mathlib does not have the formula"}
Let $\lambda \in \Lambda^+$ and $\mu \in \Lambda$. Then
$$ m_\lambda(\mu) = \sum_{w \in W} \varepsilon(w)\, p\bigl(w(\lambda + \rho) - (\mu + \rho)\bigr) . $$ {#eq:wchf-kostant}
:::

::: proof
Work in the ring $\mathcal{E}$ of @sec:wchf-character-formula. By @thm:wchf-character-formula and @lem:wchf-verma-character we can divide by $D$, and @eq:wchf-partition gives
$$ \operatorname{ch} L(\lambda) = D^{-1}A_{\lambda + \rho} = \sum_{w \in W}\sum_{\gamma \in Q^+} \varepsilon(w)p(\gamma)\, e^{w(\lambda + \rho) - \rho - \gamma} . $$
The exponent is $\mu$ exactly for $\gamma = w(\lambda + \rho) - (\mu + \rho)$. If this is not in $Q^+$, then its value under $p$ is $0$. So the coefficient of $e^\mu$ is the right side of @eq:wchf-kostant.
:::

The term for $w = 1$ is $p(\lambda - \mu)$, the multiplicity of $\mu$ in $M(\lambda)$. The other terms correct it. In terms of modules they belong to the other Verma modules in @eq:wchf-verma-sum.

## The case $A_2$

By @eq:hwm-partition-a2, $p(a\alpha_1 + b\alpha_2) = \min(a, b) + 1$ for integers $a, b \geq 0$. So $p(\alpha_1 + \alpha_2) = 2$ and $p(2\alpha_1 + 2\alpha_2) = 3$ (@fig:wchf-kostant).

::: figure fig:wchf-kostant {fig=a9-wchf-kostant width=0.95}
The sums of positive roots of $A_2$ that $p$ counts. On the left, the two ways to write $\alpha_1 + \alpha_2$. On the right, the three ways to write $2\alpha_1 + 2\alpha_2$. Each path goes from $0$ to the sum. The order of the arrows does not matter, so each family is drawn in one order.
:::

::: example ex:wchf-kostant-adjoint (Two weights of the adjoint module)
Let $\mathfrak{g} = \mathfrak{sl}_3$ and $\lambda = (1, 1)$, so $\lambda + \rho = 2\rho$ with $\rho = \alpha_1 + \alpha_2$. The six points $w(2\rho)$ are the doubled roots.

For $\mu = 0$ we need $p(w(2\rho) - \rho)$. For $w = 1$ it is $p(\rho) = 2$. The next points are $2\alpha_1 - \rho = \alpha_1 - \alpha_2$ and $2\alpha_2 - \rho$, which are not in $Q^+$. So only one term is not $0$, and $m_\lambda(0) = 2$.

For $\mu = -\rho$ we need $p(w(2\rho))$. For $w = 1$ this is $p(2\alpha_1 + 2\alpha_2) = 3$. The two reflections $s_1$, $s_2$ give $2\alpha_2$ and $2\alpha_1$, with $p = 1$ and the sign $-$. The other three points are negative. So $m_\lambda(-\rho) = 3 - 1 - 1 = 1$, as it must be by the symmetry under $W$.
:::

The example shows how to use the formula well. The answer depends only on the orbit of $\mu$, and for a dominant $\mu$ few terms are not $0$.

## A recursion for the partition function

Take $\lambda = 0$ in @eq:wchf-kostant, with $\mu = -\gamma$. The module $L(0)$ has only the weight $0$. So for $\gamma \in Q^+$ with $\gamma \neq 0$
$$ p(\gamma) = -\sum_{w \neq 1} \varepsilon(w)\, p\bigl(\gamma - (\rho - w\rho)\bigr) . $$ {#eq:wchf-partition-recursion}
For $A_2$ the five vectors $\rho - w\rho$ with $w \neq 1$ are $\alpha_1$, $\alpha_2$, $2\alpha_1 + \alpha_2$, $\alpha_1 + 2\alpha_2$ and $2\alpha_1 + 2\alpha_2$. The signs of the five terms in @eq:wchf-partition-recursion are $+, +, -, -, +$. For $\gamma = \alpha_1 + \alpha_2$ this gives $p(\gamma) = p(\alpha_2) + p(\alpha_1) = 2$.

The number of terms in Kostant's formula is $\lvert W\rvert$. For $E_8$ this is $696729600$, so Freudenthal's formula is the better tool there. The strength of Kostant's formula is that it is explicit. @exr:wchf-kostant-source uses it to find all multiplicities for $\mathfrak{sl}_3$.

::: check chk:wchf-kostant
1. Write Kostant's formula for $\mathfrak{sl}_2$ and check that $m_\lambda(\mu)$ is $1$ or $0$.
2. Find $m_\lambda(0)$ for $\mathfrak{sl}_3$ and $\lambda = k\rho$ with an integer $k \geq 0$.
:::
