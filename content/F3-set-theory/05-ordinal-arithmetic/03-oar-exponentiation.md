---
title: Exponentiation
---

A power is a repeated product, with a supremum at each limit. The powers of $\omega$ are the most important ones: the next sections write each ordinal as a sum of powers of $\omega$. This section defines the powers, gives them an order type, and proves their laws.

## The definition

::: definition def:oar-exponentiation (Ordinal exponentiation)
For ordinals $\alpha$ and $\beta$, the power $\alpha^\beta$ is defined by recursion on $\beta$:

1. $\alpha^0 = 1$;
2. $\alpha^{\beta + 1} = \alpha^\beta \cdot \alpha$;
3. for a limit ordinal $\lambda$, $\alpha^\lambda = \sup \{\alpha^\beta : \beta < \lambda\}$ if $\alpha > 0$, and $0^\lambda = 0$.

This operation is **ordinal exponentiation**.
:::

::: lean def:oar-exponentiation
:::

The case $\alpha = 0$ is special in case 3. With the supremum, $0^\omega$ would be $\sup \{1, 0, 0, \dots\} = 1$, and the definition sets it to $0$ instead, so that $0^\beta = 0$ for each $\beta > 0$.

For natural numbers this is the usual power. Case 3 gives a first surprise:

$$
2^\omega = \sup \{2^n : n < \omega\} = \omega .
$$

The same holds for each natural number $n \ge 2$: $n^\omega = \omega$. The powers of $\omega$ itself grow: $\omega^2 = \omega \cdot \omega$, $\omega^3 = \omega^2 \cdot \omega$, and $\omega^\omega = \sup \{\omega^n : n < \omega\}$. The type of $\mathbb{N} \times \mathbb{N}$ in the lexicographic order, which Chapter 3 named $\omega^2$, is $\omega \cdot \omega$ by @prop:oar-mul-type. So that name is a true equation too.

## Powers as order types

The type of a power is a set of functions. Let $\alpha$ and $\beta$ be ordinals. A function $f : \beta \to \alpha$ has *finite support* if $f(x) \ne 0$ for only finitely many $x \in \beta$. Let $F(\beta, \alpha)$ be the set of these functions. For $f \ne g$ in $F(\beta, \alpha)$ the set $\{x : f(x) \ne g(x)\}$ is finite and nonempty, so it has a greatest element $x$. Put

$$
f < g \iff f(x) < g(x) \text{ at the greatest } x \text{ with } f(x) \ne g(x).
$$ {#eq:oar-finite-support}

This is a strict linear order. Compare a number written with digits: the digit of the highest place where two numbers differ decides which is larger. Here $\beta$ gives the places and $\alpha$ the digits.

::: proposition prop:oar-finite-support (Powers as functions of finite support)
For ordinals $\alpha$ and $\beta$, the set $F(\beta, \alpha)$ with the order @eq:oar-finite-support is a well-order of type $\alpha^\beta$.
:::

::: proof
A linear order that is isomorphic to an ordinal is a well-order, so it is enough to find the type. For $\alpha = 0$, the set $F(\beta, 0)$ has one element, the empty function, when $\beta = 0$, and no element when $\beta > 0$. This agrees with $0^0 = 1$ and $0^\beta = 0$. Let $\alpha > 0$. We use induction on $\beta$.

1. The set $F(0, \alpha)$ has one element, and $\alpha^0 = 1$.
2. A function $f \in F(\beta + 1, \alpha)$ is a pair: its value $f(\beta)$ and its restriction to $\beta$. The order @eq:oar-finite-support compares $f(\beta)$ first and then the restrictions. So $F(\beta + 1, \alpha)$ is isomorphic to $F(\beta, \alpha) \otimes \alpha$, of type $\alpha^\beta \cdot \alpha = \alpha^{\beta + 1}$ by @prop:oar-mul-type.
3. Let $\lambda$ be a limit. For $\gamma < \lambda$, let $I_\gamma$ be the set of $f \in F(\lambda, \alpha)$ with $f(x) = 0$ for each $x \ge \gamma$; restriction to $\gamma$ is an isomorphism of $I_\gamma$ onto $F(\gamma, \alpha)$. The set $I_\gamma$ is an initial segment. For let $g < f$ with $f \in I_\gamma$, and let $x$ be the greatest place where they differ. Then $f(x) > g(x) \ge 0$, so $x < \gamma$, and above $x$ the function $g$ equals $f$, which is $0$ from $\gamma$ on. Each $f$ lies in some $I_\gamma$: its support is finite, so it has a greatest element $m$, and $m + 1 < \lambda$. By @lem:oar-union the type is $\sup \{\alpha^\gamma : \gamma < \lambda\} = \alpha^\lambda$.
:::

For $\beta = n$ finite, a function in $F(n, \omega)$ is a list $(k_0, \dots, k_{n - 1})$ of natural numbers, compared from the last entry back. So $\omega^n$ is the type of $\mathbb{N}^n$ in this order. @fig:oar-finite-support draws $\omega^3$. For $\beta = \omega$, the set $F(\omega, \omega)$ holds the sequences of natural numbers that are $0$ from some place on, and its type is $\omega^\omega$.

::: figure fig:oar-finite-support {fig=f3-oar-finite-support width=0.95}
The ordinal $\omega^3$ as the lists $(k_0, k_1, k_2)$ of natural numbers, compared by $k_2$ first, then $k_1$, then $k_0$. Each block holds the lists with one value of $k_2$; inside a block, each row holds the lists with one value of $k_1$; along a row, $k_0$ counts up. Only the first values are drawn.
:::

## The laws of exponentiation

::: proposition prop:oar-exp-laws (Laws of exponentiation)
For all ordinals $\alpha$, $\beta$ and $\gamma$:

1. $\alpha^1 = \alpha$, $1^\beta = 1$, and $0^\beta = 0$ for $\beta > 0$;
2. $\alpha^{\beta + \gamma} = \alpha^\beta \cdot \alpha^\gamma$;
3. $(\alpha^\beta)^\gamma = \alpha^{\beta \cdot \gamma}$;
4. if $\alpha > 1$ and $\beta < \gamma$, then $\alpha^\beta < \alpha^\gamma$;
5. if $\alpha \le \alpha'$, then $\alpha^\beta \le \alpha'^\beta$;
6. if $\alpha > 1$, then $\beta \le \alpha^\beta$;
7. if $\alpha > 0$, then $\alpha^{\sup S} = \sup \{\alpha^\beta : \beta \in S\}$ for a nonempty set $S$ of ordinals.
:::

::: proof
Part 1 is a short induction on $\beta$. For part 4, case 2 of the definition and part 4 of @prop:oar-mul-laws give $\alpha^{\delta + 1} = \alpha^\delta \cdot \alpha > \alpha^\delta \cdot 1 = \alpha^\delta$. Now prove that $\beta < \gamma$ implies $\alpha^\beta < \alpha^\gamma$ by induction on $\gamma$. If $\gamma = \delta + 1$, then $\beta \le \delta$, and $\alpha^\beta \le \alpha^\delta < \alpha^{\delta + 1}$, by the hypothesis when $\beta < \delta$. If $\gamma$ is a limit, then $\beta + 1 < \gamma$, and $\alpha^\beta < \alpha^{\beta + 1} \le \alpha^\gamma$.

Part 7 follows from part 4 as part 7 of @prop:oar-add-laws follows from its part 3; for $\alpha = 1$ both sides are $1$. Part 6 is an induction on $\beta$: if $\beta \le \alpha^\beta$, then $\beta < \alpha^{\beta + 1}$ by part 4, so $\beta + 1 \le \alpha^{\beta + 1}$; and for a limit $\lambda$, each $\xi < \lambda$ has $\xi \le \alpha^\xi \le \alpha^\lambda$, so $\lambda \le \alpha^\lambda$. Part 5 is an induction on $\beta$ that uses parts 4 and 6 of @prop:oar-mul-laws.

For part 2, fix $\alpha > 0$ and $\beta$, and use induction on $\gamma$. For $\gamma = 0$ both sides are $\alpha^\beta$. For the successor step,

$$
\alpha^{\beta + \gamma + 1} = \alpha^{\beta + \gamma} \cdot \alpha = \alpha^\beta \cdot \alpha^\gamma \cdot \alpha = \alpha^\beta \cdot \alpha^{\gamma + 1} ,
$$

by associativity of multiplication. For a limit $\lambda$, the ordinal $\beta + \lambda$ is the supremum of the $\beta + \xi$ with $\xi < \lambda$, by part 7 of @prop:oar-add-laws. Then parts 7 of this proposition and 8 of @prop:oar-mul-laws give

$$
\alpha^{\beta + \lambda} = \sup_{\xi < \lambda} \alpha^{\beta + \xi} = \sup_{\xi < \lambda} \alpha^\beta \cdot \alpha^\xi = \alpha^\beta \cdot \sup_{\xi < \lambda} \alpha^\xi = \alpha^\beta \cdot \alpha^\lambda .
$$

For $\alpha = 0$, both sides of part 2 are $0$ unless $\beta = \gamma = 0$, when both are $1$. Part 3 is an induction on $\gamma$ in the same way, with part 2 in the successor step: $(\alpha^\beta)^{\gamma + 1} = \alpha^{\beta \cdot \gamma} \cdot \alpha^\beta = \alpha^{\beta \cdot \gamma + \beta} = \alpha^{\beta \cdot (\gamma + 1)}$.
:::

::: lean prop:oar-exp-laws
:::

By parts 4 and 7, the map $\beta \mapsto \alpha^\beta$ is a normal function for $\alpha > 1$. One law of the natural numbers fails: $(\alpha \cdot \beta)^\gamma$ need not be $\alpha^\gamma \cdot \beta^\gamma$. For

$$
(\omega \cdot 2)^2 = \omega \cdot 2 \cdot \omega \cdot 2 = \omega \cdot (2 \cdot \omega) \cdot 2 = \omega \cdot \omega \cdot 2 = \omega^2 \cdot 2 ,
$$

while $\omega^2 \cdot 2^2 = \omega^2 \cdot 4$.

::: check chk:oar-exponentiation
1. Compute $3^\omega$, $3^{\omega + 1}$ and $\omega^{1 + \omega}$.
2. Which function in $F(3, \omega)$ stands for the ordinal $\omega^2 \cdot 4 + \omega \cdot 7 + 1$?
3. Is $(\omega^\omega)^\omega$ equal to $\omega^{\omega^2}$ or to $\omega^{\omega^\omega}$?
:::
