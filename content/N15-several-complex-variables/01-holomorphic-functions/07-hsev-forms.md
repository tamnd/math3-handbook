---
title: Forms of type (p, q)
---

The equations $\bar\partial_j f = 0$ belong together. Differential forms put them into one equation. We allow forms with complex coefficients: $\omega = \omega_1 + i \omega_2$ with real forms $\omega_1, \omega_2$ as in N2. Wedge products, $d$ and pullbacks extend by linearity over $\mathbb{C}$, and the rules @prop:df-wedge-rules, @prop:df-d-product, @thm:d-squared-zero and @thm:pullback-commutes-d stay true.

## Types

Put $dz_j = dx_j + i \, dy_j$ and $d\bar z_j = dx_j - i \, dy_j$. For $J = \{ j_1 < \cdots < j_p \}$ and $K = \{ k_1 < \cdots < k_q \}$ in $\{1, \ldots, n\}$ put $dz_J = dz_{j_1} \wedge \cdots \wedge dz_{j_p}$ and $d\bar z_K = d\bar z_{k_1} \wedge \cdots \wedge d\bar z_{k_q}$. Since $dx_j = \frac12 (dz_j + d\bar z_j)$ and $dy_j = \frac{1}{2i} (dz_j - d\bar z_j)$, the products with $p + q = k$ generate all $k$-forms. There are $\sum_p \binom np \binom n{k-p} = \binom{2n}{k}$ of them. This is the dimension of the space of $k$-forms at a point, so they are a basis. Each $k$-form on an open set $\Omega \subseteq \mathbb{C}^n$ has a unique expression
$$ \omega = \sum_{p + q = k} \; \sum_{\lvert J \rvert = p, \lvert K \rvert = q} f_{JK} \, dz_J \wedge d\bar z_K . $$ {#eq:hsev-form}

::: definition def:hsev-type (Forms of type (p, q) and the two operators) {lean="none: not in Mathlib"}
A **form of type $(p, q)$** on $\Omega$ is a form @eq:hsev-form with terms for this one pair $(p, q)$ only. For a form of class $C^1$ put
$$ \partial \omega = \sum_{J, K} \sum_{j=1}^n \partial_j f_{JK} \, dz_j \wedge dz_J \wedge d\bar z_K , \qquad \bar\partial \omega = \sum_{J, K} \sum_{j=1}^n \bar\partial_j f_{JK} \, d\bar z_j \wedge dz_J \wedge d\bar z_K . $$ {#eq:hsev-two-operators}
:::

So $\partial$ raises $p$ by one and $\bar\partial$ raises $q$ by one. On functions $\partial f + \bar\partial f = df$ by @eq:hsev-df. @fig:hsev-types shows all types for $n = 2$.

::: figure fig:hsev-types {fig=n15-hsev-types width=0.6}
The types on $\mathbb{C}^2$. An arrow up is $\bar\partial$ and an arrow to the right is $\partial$. The number at $(p, q)$ is the number of basis forms. Two steps in the same direction give 0, and the two ways around a square differ by the sign.
:::

::: proposition prop:hsev-dbar (Rules for the two operators) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open.

1. For forms of class $C^1$ on $\Omega$ we have $d = \partial + \bar\partial$. If $\omega$ has degree $k$, then $\bar\partial (\omega \wedge \eta) = \bar\partial \omega \wedge \eta + (-1)^k \omega \wedge \bar\partial \eta$, and the same holds for $\partial$.
2. For forms of class $C^2$ we have $\partial \partial = 0$, $\bar\partial \bar\partial = 0$ and $\partial \bar\partial = - \bar\partial \partial$.
3. Let $D \subseteq \mathbb{C}^m$ be open, $F \colon D \to \Omega$ holomorphic, and $\omega$ a form of type $(p, q)$ and class $C^1$ on $\Omega$. Then $F^* \omega$ has type $(p, q)$, and $\bar\partial (F^* \omega) = F^* (\bar\partial \omega)$ and $\partial (F^* \omega) = F^* (\partial \omega)$.
4. A function $f$ of class $C^1$ on $\Omega$ is holomorphic exactly if $\bar\partial f = 0$.
:::

::: proof
The proof compares types. A form is 0 exactly if its part of each type is 0.

*Part 1.* The forms $dz_J \wedge d\bar z_K$ have constant coefficients, so $d(f \, dz_J \wedge d\bar z_K) = df \wedge dz_J \wedge d\bar z_K$. Insert $df = \partial f + \bar\partial f$. For the product rule let $\omega$ have type $(p, q)$ and $\eta$ type $(p', q')$. In $d(\omega \wedge \eta) = d\omega \wedge \eta + (-1)^k \omega \wedge d\eta$ take the parts of type $(p + p', q + q' + 1)$ and $(p + p' + 1, q + q')$. The general case follows by adding.

*Part 2.* For $\omega$ of type $(p, q)$, $0 = d d \omega = \partial\partial \omega + (\partial\bar\partial + \bar\partial\partial) \omega + \bar\partial\bar\partial \omega$. The three terms have the types $(p+2, q)$, $(p+1, q+1)$ and $(p, q+2)$. So each is 0.

*Part 3.* We have $F^* dz_j = dF_j = \sum_i \partial_i F_j \, dz_i$, because $\bar\partial F_j = 0$. This has type $(1, 0)$, and its conjugate $F^* d\bar z_j$ has type $(0, 1)$. So $F^* \omega$ has type $(p, q)$. Also $d F^* \omega = F^* d\omega = F^* \partial\omega + F^* \bar\partial\omega$. Take the parts of type $(p + 1, q)$ and $(p, q + 1)$.

*Part 4.* The coefficients of $\bar\partial f$ are the $\bar\partial_j f$. Use @thm:hsev-equivalent.
:::

Part 3 says that types and $\bar\partial$ do not depend on the holomorphic coordinates. Other maps do not keep them. For $F(z) = \bar z$ on $\mathbb{C}$ we have $F^* dz = d\bar z$, so the type changes from $(1, 0)$ to $(0, 1)$. For the function $f(z) = z$, $\bar\partial f = 0$, but $\bar\partial (F^* f) = d\bar z$.

## One unknown function and n equations

Let $f = \sum_j f_j \, d\bar z_j$ be a form of type $(0, 1)$ on $\Omega$. The **$\bar\partial$-equation** $\bar\partial u = f$ asks for a function $u$ with
$$ \bar\partial_j u = f_j \qquad \text{for } j = 1, \ldots, n . $$ {#eq:hsev-dbar-equation}
There are $n$ equations for one function. If $f$ is of class $C^1$ and $u$ is a solution of class $C^2$, then $\bar\partial f = \bar\partial\bar\partial u = 0$. In coordinates this is
$$ \bar\partial_k f_j = \bar\partial_j f_k \qquad \text{for } j < k . $$ {#eq:hsev-compatible}
A form with $\bar\partial f = 0$ is called *$\bar\partial$-closed*. For $n = 1$ there is no condition.

::: example ex:hsev-dbar (Two forms on the space of two variables)
Let $f = \bar z \, d\bar z + \bar w \, d\bar w$. It is $\bar\partial$-closed, and $u = \frac12 (\bar z^2 + \bar w^2)$ is a solution.

Let $f = \bar z \, d\bar w$. Then $\bar\partial f = d\bar z \wedge d\bar w \ne 0$. We show that no open set $\Omega$ that is not empty has a solution, even of class $C^1$. Take a point $(a, b) \in \Omega$ and $\rho > 0$ such that $(z, w) \in \Omega$ for $\lvert z - a \rvert \le \rho$ and $\lvert w - b \rvert < \rho$. Suppose that $\bar\partial_1 u = 0$ and $\bar\partial_2 u = \bar z$. Then $u$ is holomorphic in $z$, and
$$ I(w) = \int_{\lvert z - a \rvert = \rho} u(z, w) \, dz = 0 \qquad \text{for } \lvert w - b \rvert < \rho $$
by @thm:cint-cauchy-disc. Since $u$ is of class $C^1$, we may differentiate under the integral, by @thm:mct-parameter-derivative. This gives
$$ 0 = \bar\partial I(w) = \int_{\lvert z - a \rvert = \rho} \bar z \, dz = 2\pi i \rho^2 . $$
This is false, so there is no solution.
:::

If $u$ is one solution, then the others are $u + h$ with $h \in \mathcal{O}(\Omega)$, by part 4 of @prop:hsev-dbar. So we can build a holomorphic function in two steps: take a smooth function with the wanted values, and subtract a solution that repairs $\bar\partial$. For which $\Omega$ each closed form has a solution is the main question of Chapters 2, 5 and 6.

::: check chk:hsev-forms
1. What are $\partial$ and $\bar\partial$ of $\lvert z \rvert^2 w$ on $\mathbb{C}^2$, where $\lvert z \rvert^2 = z \bar z$?
2. How many basis forms of type $(1, 1)$ are there on $\mathbb{C}^3$, and how many 2-forms?
3. For $f = w \, d\bar z$ on $\mathbb{C}^2$, is there a solution of $\bar\partial u = f$? Give one, or show that there is none.
:::
