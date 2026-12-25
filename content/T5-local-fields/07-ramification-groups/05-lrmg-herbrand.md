---
title: Quotient groups and Herbrand's function
---

Let $H$ be a normal subgroup of $G$ with the fixed field $M$. So $H = \operatorname{Gal}(L/M)$ and $G/H = \operatorname{Gal}(M/K)$. For the subgroup we have $H_i = H \cap G_i$. For the quotient one could hope that $(G/H)_i$ is the image of $G_i$. This is false.

::: example ex:lrmg-quotient-fails (The number of the quotient is different)
Let $L = \mathbb{Q}_2(\zeta_8)$ and $M = \mathbb{Q}_2(\sqrt2)$, with $\sqrt2 = \zeta + \zeta^{-1}$. Then $H = \{1, \sigma_7\}$. The group $G_3 = \{1, \sigma_5\}$ of @ex:lrmg-zeta-eight has the image $G/H$ in $\operatorname{Gal}(M/\mathbb{Q}_2)$, because $\sigma_5(\sqrt2) = -\sqrt2$. But by @ex:lrmg-quadratic-two the break of $\mathbb{Q}_2(\sqrt2)$ is $2$, so $(G/H)_3 = 1$. The break $3$ of $L$ becomes the break $2$ of $M$.
:::

We look for the rule that changes $3$ to $2$. The first step is a formula for the function $i_{G/H}$ of $M/K$.

::: proposition prop:lrmg-quotient-function (The function of the quotient) {lean="none: the proof needs one generator for the ring of integers, which this library has not stated yet"}
For each $s \in G/H$
$$ i_{G/H}(s) = \frac1{e(L/M)} \sum_{\sigma \mapsto s} i_G(\sigma) , $$ {#eq:lrmg-quotient-sum}
where $\sigma$ runs through the elements of $G$ with the image $s$.
:::

::: proof
For $s = 1$ both sides are $\infty$. Let $s \neq 1$. The residue extensions of $L/K$, $L/M$ and $M/K$ are separable. By @thm:lrmg-monogenic there are $x$ and $y$ with $\mathcal{O}_L = \mathcal{O}_K[x]$ and $\mathcal{O}_M = \mathcal{O}_K[y]$. Fix one $\sigma$ with the image $s$. The others are the $\sigma\tau$ with $\tau \in H$. We have $v_L = e(L/M)v_M$ on $M$. So the claim is that the two elements
$$ a = \sigma(y) - y , \qquad b = \prod_{\tau \in H} (\sigma\tau(x) - x) $$
have the same valuation. We show that each divides the other in $\mathcal{O}_L$. Let $g(X) = \prod_{\tau \in H}(X - \tau(x))$ be the minimal polynomial of $x$ over $M$. Its coefficients lie in $\mathcal{O}_M$. We write $\sigma g$ for the polynomial with $\sigma$ applied to the coefficients. So $\sigma g(X) = \prod_\tau (X - \sigma\tau(x))$, and $\sigma g(x) = \pm b$.

*$a$ divides $b$.* Each coefficient $c$ of $g(X)$ is a polynomial in $y$ with coefficients in $\mathcal{O}_K$. So $a$ divides $\sigma(c) - c$, as in the proof of @lem:lrmg-one-element. Hence $a$ divides $\sigma g(x) - g(x) = \pm b$.

*$b$ divides $a$.* Write $y = r(x)$ with $r \in \mathcal{O}_K[X]$. The polynomial $r(X) - y$ has its coefficients in $\mathcal{O}_M$ and the root $x$. We divide it by the monic polynomial $g(X)$ and get $r(X) - y = g(X)h(X)$ with $h \in \mathcal{O}_M[X]$. Now apply $\sigma$ to the coefficients. The coefficients of $r$ do not change, so $r(X) - \sigma(y) = \sigma g(X) \cdot \sigma h(X)$. For $X = x$ this is $y - \sigma(y) = \pm b \cdot \sigma h(x)$.
:::

In the example $e(L/M) = 2$, and the elements with the image $s \neq 1$ are $\sigma_3$ and $\sigma_5$. So $i_{G/H}(s) = \frac{2 + 4}2 = 3$, and the break is $2$ as it should be.

## The function

The sum in @eq:lrmg-quotient-sum is an average, and an integral describes it well.

::: definition def:lrmg-herbrand (Herbrand function)
The **Herbrand function** of $L/K$ is
$$ \varphi_{L/K}(u) = \int_0^u \frac{dt}{[G_0 : G_t]} \quad (u \geq 0) , \qquad \varphi_{L/K}(u) = u \quad (-1 \leq u \leq 0) . $$ {#eq:lrmg-herbrand}
:::

::: lean def:lrmg-herbrand
:::

For $-1 < t \leq 0$ we have $G_t = G_0$, so both parts use the same integrand. The function is continuous and strictly increasing, and its slope only becomes smaller. It maps $[-1, \infty)$ onto $[-1, \infty)$, because the slope is at least $\frac1{\lvert G_0 \rvert}$. For a whole number $m \geq 0$ we have
$$ \varphi_{L/K}(m) = \frac1{\lvert G_0 \rvert} \bigl( \lvert G_1 \rvert + \lvert G_2 \rvert + \dots + \lvert G_m \rvert \bigr) . $$ {#eq:lrmg-herbrand-sum}
We write $\psi_{L/K}$ for the inverse function. Do not mix $\varphi_{L/K}$ with Euler's function $\varphi(m)$ or with a Frobenius automorphism: this one always carries the name of an extension.

::: example ex:lrmg-herbrand-eight (The function of $\mathbb{Q}_2(\zeta_8)$)
The orders of $G_1, G_2, G_3, G_4$ are $4, 2, 2, 1$. So $\varphi_{L/K}(1) = 1$, $\varphi_{L/K}(2) = \frac32$, $\varphi_{L/K}(3) = 2$ and $\varphi_{L/K}(4) = \frac94$. The function has the slopes $1$, $\frac12$ and $\frac14$, and the corners are at the breaks $1$ and $3$, as in @fig:lrmg-herbrand. For the splitting field of $x^3 - 3$ over $\mathbb{Q}_3$ the orders of $G_0, \dots, G_4$ are $6, 3, 3, 3, 1$. So $\varphi(3) = \frac96 = \frac32$.
:::

::: figure fig:lrmg-herbrand {fig=t5-lrmg-herbrand width=0.95}
The Herbrand function of $\mathbb{Q}_2(\zeta_8)/\mathbb{Q}_2$. The slope is $\frac1{[G_0 : G_u]}$. It changes at the breaks $u = 1$ and $u = 3$. The values there are $1$ and $2$.
:::

::: lemma lem:lrmg-herbrand-sum (The function as a sum) {lean="none: the proof is long and is left to a later pass"}
For all $u \geq -1$
$$ \varphi_{L/K}(u) + 1 = \frac1{\lvert G_0 \rvert} \sum_{\sigma \in G} \min\bigl( i_G(\sigma), u + 1 \bigr) . $$ {#eq:lrmg-min-sum}
:::

::: proof
Both sides are continuous functions of $u$. At $u = 0$ the sum counts the $\sigma$ with $i_G(\sigma) \geq 1$. These are the elements of $G_0$, so both sides are $1$. If $u > -1$ is not a whole number, both sides have a derivative there. On the right each $\sigma$ with $i_G(\sigma) > u + 1$ gives $\frac1{\lvert G_0 \rvert}$, and the others give $0$. So the derivative is $\frac{\lvert G_u \rvert}{\lvert G_0 \rvert}$. This is the derivative of the left side.
:::

## Herbrand's theorem

::: theorem thm:lrmg-herbrand (Herbrand's theorem) {lean="none: the proof needs the function of the quotient, which this library has not stated yet"}
Let $H$ be a normal subgroup of $G$ with the fixed field $M$. For all $u \geq -1$ the image of $G_u$ in $G/H$ is
$$ G_uH/H = (G/H)_{\varphi_{L/M}(u)} . $$ {#eq:lrmg-herbrand-theorem}
:::

::: proof
The element $s = 1$ lies in both sides. For $s \in G/H$ with $s \neq 1$ let $m(s)$ be the largest value of $i_G(\sigma)$ for the $\sigma$ with the image $s$. We first show that
$$ i_{G/H}(s) - 1 = \varphi_{L/M}(m(s) - 1) . $$ {#eq:lrmg-largest}
Let $\sigma$ have the image $s$ and $i_G(\sigma) = m = m(s)$. For $\tau \in H$ we claim that $i_G(\sigma\tau) = \min(i_G(\tau), m)$. If $i_G(\tau) \geq m$, then $i_G(\sigma\tau) \geq m$ by part 2 of @prop:lrmg-lower, and it is at most $m$ by the choice of $m$. If $i_G(\tau) < m$, then $i_G(\sigma\tau) \geq i_G(\tau)$. A larger value is not possible, because $\tau = \sigma^{-1} \cdot \sigma\tau$ would then have a larger value too. This proves the claim. Now $i_G(\tau) = i_H(\tau)$, and $e(L/M) = \lvert H_0 \rvert$. So @prop:lrmg-quotient-function and @lem:lrmg-herbrand-sum for the extension $L/M$ give
$$ i_{G/H}(s) = \frac1{\lvert H_0 \rvert} \sum_{\tau \in H} \min(i_H(\tau), m) = \varphi_{L/M}(m - 1) + 1 . $$

The rest is a chain of equivalent statements. The element $s$ lies in the image of $G_u$ exactly if $m(s) \geq u + 1$. Since $\varphi_{L/M}$ is strictly increasing, this means $\varphi_{L/M}(m(s) - 1) \geq \varphi_{L/M}(u)$. By @eq:lrmg-largest this is $i_{G/H}(s) \geq \varphi_{L/M}(u) + 1$. And this is the definition of $s \in (G/H)_{\varphi_{L/M}(u)}$.
:::

In the example $\varphi_{L/M}$ is the function of the group $H = \{1, \sigma_7\}$, with the break $1$. So $\varphi_{L/M}(3) = 1 + \frac12(3 - 1) = 2$. This is the change from $3$ to $2$.

::: proposition prop:lrmg-tower (Towers) {lean="none: the proof needs Herbrand's theorem, which this library has not stated yet"}
Let $H$ be a normal subgroup of $G$ with the fixed field $M$. Then
$$ \varphi_{L/K} = \varphi_{M/K} \circ \varphi_{L/M} , \qquad \psi_{L/K} = \psi_{L/M} \circ \psi_{M/K} . $$ {#eq:lrmg-tower}
:::

::: proof
Both sides of the first formula are continuous with the value $0$ at $0$. So we compare the slopes, for all $u > -1$ except a set without a limit point. Let $w = \varphi_{L/M}(u)$. The slope of the right side is
$$ \frac{\lvert (G/H)_w \rvert}{e(M/K)} \cdot \frac{\lvert H_u \rvert}{e(L/M)} . $$
By Herbrand's theorem $(G/H)_w \cong G_u/(G_u \cap H) = G_u/H_u$. So the product is $\frac{\lvert G_u \rvert}{e(L/K)}$, the slope of the left side. The second formula follows, because $\psi$ is the inverse function.
:::

::: check chk:lrmg-herbrand
1. Compute $\varphi_{L/M}$ for $L = \mathbb{Q}_2(\zeta_8)$ and $M = \mathbb{Q}_2(i)$. Which number does the image of $G_1$ in $\operatorname{Gal}(M/\mathbb{Q}_2)$ have?
2. Let $L/M$ be tame with $e(L/M) = e'$. What is $\varphi_{L/M}(u)$ for $u \geq 0$?
3. Check @eq:lrmg-quotient-sum for $L = \mathbb{Q}_3(\zeta_9)$, $M = \mathbb{Q}_3(\zeta_3)$ and the nontrivial $s$.
:::
