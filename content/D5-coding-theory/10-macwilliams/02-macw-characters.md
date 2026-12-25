---
title: Additive characters
---

A sum over $C$ can test the condition $v \in C^{\perp}$. For $q = 2$ take the numbers $(-1)^{u \cdot v}$ with $u \in C$: they cancel in pairs unless all are 1. For larger $q$ we replace $-1$ by other roots of unity.

Let $q = p^m$ with $p$ prime, and let $\omega = e^{2\pi i/p}$. From now on $p$ is the characteristic, and the crossover probability does not occur.

::: definition def:macw-character (Additive character)
An **additive character of a finite field** $\mathbb{F}_q$ is a map $\chi$ from $\mathbb{F}_q$ to the nonzero complex numbers with $\chi(a + b) = \chi(a) \chi(b)$ for all $a, b \in \mathbb{F}_q$. It is trivial if $\chi(a) = 1$ for all $a$.
:::

::: lean def:macw-character
:::

From $\chi(0) = \chi(0)^2$ we get $\chi(0) = 1$. Let $\operatorname{Tr}$ be the trace from $\mathbb{F}_q$ to $\mathbb{F}_p$. For $a, x \in \mathbb{F}_q$ put $\chi_a(x) = \omega^{\operatorname{Tr}(ax)}$. The exponent is an element of $\mathbb{F}_p$, which makes sense because $\omega^p = 1$.

::: proposition prop:macw-characters-all (All additive characters)
The maps $\chi_a$ with $a \in \mathbb{F}_q$ are $q$ different additive characters of $\mathbb{F}_q$, and there are no others. Only $\chi_0$ is trivial.
:::

::: proof
The trace is additive, so each $\chi_a$ is an additive character. Now let $\chi$ be any additive character. In $\mathbb{F}_q$ the sum of $p$ copies of $x$ is 0, so $\chi(x)^p = \chi(0) = 1$. So $\chi(x) = \omega^{\lambda(x)}$ with exactly one $\lambda(x) \in \mathbb{F}_p$. The rule for $\chi$ gives $\lambda(x + y) = \lambda(x) + \lambda(y)$. So $\lambda$ is $\mathbb{F}_p$-linear, since a multiple by an element of $\mathbb{F}_p$ is a repeated sum. By @thm:ffc-trace-functionals there is exactly one $a$ with $\lambda(x) = \operatorname{Tr}(ax)$ for all $x$, that is, with $\chi = \chi_a$. The trivial character has $\lambda = 0$ and $a = 0$.
:::

::: lean prop:macw-characters-all
:::

For $q = p$ the trace is the identity, and $\chi_a(x) = \omega^{ax}$. These are the vectors of the discrete Fourier transform (@def:cip-dft), up to the sign of the exponent and a factor. @fig:macw-characters shows them for $q = 5$. For $q = 2$ there is one nontrivial character, $\chi_1(x) = (-1)^x$. For $\mathbb{F}_4 = \{0, 1, \beta, \beta + 1\}$ with $\beta^2 = \beta + 1$ the trace is $x + x^2$, and $\chi_1$ has the values $1, 1, -1, -1$.

::: figure fig:macw-characters {fig=d5-macw-characters width=1}
The five additive characters of $\mathbb{F}_5$. Each circle is the unit circle of the complex plane, and the label $x$ stands at the point $\chi_a(x)$. For $a \ne 0$ the points are the corners of a regular pentagon, so their sum is 0.
:::

::: proposition prop:macw-character-sum (The sum of a character)
Let $\chi$ be an additive character of $\mathbb{F}_q$. Then $\sum_{x \in \mathbb{F}_q} \chi(x)$ is $q$ if $\chi$ is trivial, and 0 if not.
:::

::: proof
Let $S$ be the sum. If $\chi$ is trivial, $S = q$. Otherwise there is some $b$ with $\chi(b) \ne 1$. Then $\chi(b) S = \sum_x \chi(b + x) = S$, since $b + x$ runs through $\mathbb{F}_q$ with $x$. So $S = 0$.
:::

::: lean prop:macw-character-sum
:::

::: proposition prop:macw-code-sum (The sum over a code)
Let $C$ be a linear code of length $n$ over $\mathbb{F}_q$, let $v \in \mathbb{F}_q^n$, and let $\chi$ be a nontrivial additive character of $\mathbb{F}_q$. Then
$$ \sum_{u \in C} \chi(u \cdot v) = \begin{cases} |C| & \text{if } v \in C^{\perp} , \\ 0 & \text{if } v \notin C^{\perp} . \end{cases} $$ {#eq:macw-code-sum}
:::

::: proof
If $v \in C^{\perp}$, every term is $\chi(0) = 1$. If $v \notin C^{\perp}$, the linear map $u \mapsto u \cdot v$ from $C$ to $\mathbb{F}_q$ is not 0, so it is onto. It takes each value equally often, $|C|/q$ times. So the sum is $|C|/q$ times the sum in @prop:macw-character-sum, which is 0.
:::

::: lean prop:macw-code-sum
:::

The proof uses that $C$ is linear. For the set $C = \{00, 01, 10\}$ and $v = 11$ the sum is $1 - 1 - 1 = -1$.

## Characters of finite groups {#sec:macw-link-a8 link=A8}

The definition and @prop:macw-character-sum work for any finite commutative group in place of $(\mathbb{F}_q, +)$. A8 studies all finite groups. There a [[group-character]] is the trace of a representation, and for a commutative group it is a sum of maps as in our definition.

::: check chk:macw-characters
1. Let $\chi = \chi_2$ for $q = 5$. Compute $\chi(4)$ as a power of $\omega$. Which $x$ has $\chi(x) = \omega$?
2. How many additive characters has $\mathbb{F}_8$, and which values do they take?
3. Let $C$ be the binary repetition code of length 3. What is the sum in @prop:macw-code-sum for $v = 110$ and for $v = 100$?
:::
