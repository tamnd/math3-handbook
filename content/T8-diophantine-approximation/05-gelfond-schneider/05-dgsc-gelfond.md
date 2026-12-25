---
title: Gelfond's auxiliary function
---

Now let $\alpha$ and $\beta$ be complex numbers. The count of real zeros is no longer possible, so we need another reason why something is not zero. Gelfond found one in the derivatives of the exponential function.

In this section and the next one we fix the following data. Let $\lambda \neq 0$ be a complex number such that $\alpha = e^\lambda$ is algebraic, and let $\beta$ be algebraic and irrational. Suppose that $\gamma = e^{\beta\lambda}$ is algebraic too. By @prop:dgsc-logarithms the theorem says that this is impossible. Let $K = \mathbb{Q}(\alpha, \beta, \gamma)$ and $d = [K : \mathbb{Q}]$. The proof has four steps.

1. Siegel's lemma gives a function $R$, a sum of exponentials, with zeros of high order at $1, \dots, m$.
2. The function is not zero everywhere. So some derivative $R^{(r)}(l_0)$ is not zero, and we take the least such $r$.
3. The integral formula of Cauchy shows that this derivative is small.
4. Up to a power of $\lambda$ it is an element of $K$. So Liouville's inequality shows that it is not that small.

## The function and its derivatives

For an integer $q \geq 1$ and numbers $\eta_{ab} \in \mathcal{O}_K$, $1 \leq a, b \leq q$, we consider the entire function
$$ R(z) = \sum_{a=1}^q\sum_{b=1}^q\eta_{ab}e^{(a + b\beta)\lambda z} . $$ {#eq:dgsc-auxiliary}
It is a polynomial in the two functions $\alpha^z = e^{\lambda z}$ and $\alpha^{\beta z} = e^{\beta\lambda z}$. Each derivative brings a factor $(a + b\beta)\lambda$. At an integer $l$ we get
$$ R^{(r)}(l) = \lambda^r\rho_r(l), \qquad \rho_r(l) = \sum_{a,b}\eta_{ab}(a + b\beta)^r\alpha^{al}\gamma^{bl} . $$ {#eq:dgsc-derivatives}
By @cor:dlwt-functions the number $\lambda$ is transcendental, so the derivative $R^{(r)}(l)$ is in general not in $K$. But $\lambda \neq 0$, and we divide by $\lambda^r$. The number $\rho_r(l)$ is in $K$, and it is zero if and only if $R^{(r)}(l)$ is.

Let $c \geq 1$ be an integer for which $c\alpha$, $c\beta$ and $c\gamma$ are algebraic integers. Let $H \geq 1$ be at least $\operatorname{house}(\alpha)$, $\operatorname{house}(\gamma)$ and $1 + \operatorname{house}(\beta)$. We keep $c$ and $H$ for the rest of the proof.

## The choice of the parameters

Let
$$ m = 2d + 2, \qquad q = 2mk, \qquad n = 2mk^2 \qquad (k = 1, 2, 3, \dots) . $$ {#eq:dgsc-parameters}
Then $q^2 = 4m^2k^2 = 2mn$ and $q \leq n$. The number $m$ is fixed, and $k$ will tend to infinity. We want zeros of order at least $n$ at the $m$ points $1, \dots, m$. These are the $mn$ equations $\rho_r(l) = 0$ for $0 \leq r < n$ and $1 \leq l \leq m$. There are $q^2 = 2mn$ unknowns $\eta_{ab}$, twice as many. So the exponent in Siegel's lemma is $1$. @fig:dgsc-parameters shows the balance.

::: figure fig:dgsc-parameters {fig=t8-dgsc-parameters width=0.8}
The case $d = 1$, $k = 1$, so $m = 4$ and $q = n = 8$. Left: one cell for each unknown $\eta_{ab}$. Right: one cell for each equation, with the order $r$ and the point $l$. There are $64$ unknowns and $32$ equations.
:::

::: proposition prop:dgsc-auxiliary (Gelfond's auxiliary function) {lean="none: a step of the proof on paper"}
There is a constant $C_2 \geq 1$, which depends on $\alpha$, $\beta$, $\gamma$ and an integral basis of $K$, but not on $k$, with the following property. For each $k$ there are $\eta_{ab} \in \mathcal{O}_K$, not all zero, with $\operatorname{house}(\eta_{ab}) \leq C_2^nn^{n/2}$, such that the function $R$ of @eq:dgsc-auxiliary has a zero of order at least $n$ at each of the points $1, \dots, m$.
:::

::: proof
Multiply the equation $\rho_r(l) = 0$ by $c^{n + 2mq}$. The coefficient of $\eta_{ab}$ is then $c^{n + 2mq}(a + b\beta)^r\alpha^{al}\gamma^{bl}$. This is an algebraic integer, because the degree in $\alpha$, $\beta$, $\gamma$ is $r + al + bl \leq n + 2mq$. We have $\operatorname{house}(a + b\beta) \leq qH$. So the house of the coefficient is at most
$$ c^{n+2mq}(qH)^nH^{2mq} \leq (cH)^{(1+2m)n}q^n = (cH)^{(1+2m)n}(2m)^{n/2}n^{n/2} . $$
Here we used $q \leq n$ and $q^2 = 2mn$. Call the right side $C_1^nn^{n/2}$, with $C_1 = (cH)^{1+2m}(2m)^{1/2}$.

Now apply part 2 of @cor:dgsc-siegel-number-field with $mn$ equations and $2mn$ unknowns. The exponent is $1$. There is a solution, not zero, with
$$ \operatorname{house}(\eta_{ab}) \leq c_K \cdot c_K \cdot 2mn \cdot C_1^nn^{n/2} \leq C_2^nn^{n/2}, \qquad C_2 = 4mc_K^2C_1 , $$
because $n \leq 2^n$.
:::

The factor $n^{n/2}$ comes from the powers $(a + b\beta)^r$. It is the reason for the size $q \approx \sqrt n$. With fewer exponents there would not be enough unknowns.

## The function is not zero

::: lemma lem:dgsc-first-order (Some derivative is not zero) {lean="none: a step of the proof on paper"}
Let $\eta_{ab}$ be numbers that are not all zero, and let $l$ be an integer. Then there is an order $r$ with $0 \leq r < q^2$ and $\rho_r(l) \neq 0$.
:::

::: proof
The $q^2$ numbers $a + b\beta$ are distinct, because $\beta$ is irrational: from $a + b\beta = a' + b'\beta$ and $b \neq b'$ we would get $\beta = (a' - a)/(b - b')$. Name them $w_1, \dots, w_{q^2}$, and let $c_1, \dots, c_{q^2}$ be the numbers $\eta_{ab}\alpha^{al}\gamma^{bl}$ in the same order. As $\alpha$ and $\gamma$ are not zero, some $c_i$ is not zero.

Suppose that $\sum_ic_iw_i^r = 0$ for all $r < q^2$. Then $\sum_ic_iP(w_i) = 0$ for each polynomial $P$ of degree less than $q^2$. Fix $j$ and take $P(x) = \prod_{i \neq j}(x - w_i)$. We get $c_jP(w_j) = 0$, and $P(w_j) \neq 0$. So $c_j = 0$ for each $j$, a contradiction.
:::

For the function of @prop:dgsc-auxiliary let $r$ be the least integer such that $\rho_r(l) \neq 0$ for some $l \in \{1, \dots, m\}$. By the lemma it exists, and
$$ n \leq r < q^2 = 2mn . $$ {#eq:dgsc-order}
In what follows we need the first inequality and that $r$ is finite. We choose a point $l_0$ among $1, \dots, m$ with $\rho_r(l_0) \neq 0$ and write $\rho = \rho_r(l_0)$.

::: example ex:dgsc-parameters (The parameters for the square root of two)
Let $\alpha = 2$ and $\beta = \sqrt2$, and suppose that $\gamma = 2^{\sqrt2}$ is quadratic over $\mathbb{Q}(\sqrt2)$. Then $d = 4$ and $m = 10$, and @eq:dgsc-parameters gives $q = 20k$ and $n = 20k^2$. Already for $k = 1$ there are $400$ unknowns in $\mathcal{O}_K$ and $200$ equations. Over $\mathbb{Z}$ these are $1600$ unknowns and $800$ equations. The function $R$ has $400$ terms $\eta_{ab}2^{(a + b\sqrt2)z}$ and zeros of order at least $20$ at $1, \dots, 10$. By @eq:dgsc-order the first order $r$ with a nonzero value satisfies $20 \leq r < 400$.
:::

::: check chk:dgsc-gelfond
1. Let $d = 2$ and $k = 3$. Compute $m$, $q$, $n$, the number of equations and the number of unknowns.
2. Why do we divide by $\lambda^r$ before we use Siegel's lemma?
3. Suppose that $\beta = \frac12$. Which pairs of terms of @eq:dgsc-auxiliary with $1 \leq a, b \leq 3$ have the same exponent?
:::
