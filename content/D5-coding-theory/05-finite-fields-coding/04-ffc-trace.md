---
title: The trace
---

The trace brings an element of $\mathbb{F}_{q^m}$ down to $\mathbb{F}_q$. With it, codes over bytes give codes over bits. In this section $F = \mathbb{F}_{q^m}$.

## Values in the small field

The [[field-trace|field trace]] $\operatorname{Tr}(a)$ of $a \in F$ is the trace of the linear map $x \mapsto ax$ on $F$ over $\mathbb{F}_q$. The automorphisms of $F$ over $\mathbb{F}_q$ are the powers of $a \mapsto a^q$ (@thm:ffld-galois-cyclic). So @prop:kumm-norm-product gives
$$ \operatorname{Tr}(a) = a + a^q + a^{q^2} + \dots + a^{q^{m-1}} . $$ {#eq:ffc-trace}

::: proposition prop:ffc-trace-onto (The trace is linear and onto)
The trace $\operatorname{Tr} \colon F \to \mathbb{F}_q$ is $\mathbb{F}_q$-linear, and it takes each value in $\mathbb{F}_q$ exactly $q^{m-1}$ times. For every $a$, $\operatorname{Tr}(a^q) = \operatorname{Tr}(a)$.
:::

::: proof
The trace of a linear map is linear, and so is the map from $a$ to the multiplication by $a$. Since $a^{q^m} = a$, replacing $a$ by $a^q$ only permutes the terms of @eq:ffc-trace. That sum is a polynomial in $a$ of degree $q^{m-1} < q^m$, so it is not zero at every $a$. A linear map to a space of dimension 1 that is not zero is onto. Its kernel has dimension $m - 1$, and each value is taken on one coset of the kernel.
:::

::: lean prop:ffc-trace-onto
:::

The element 1 need not have a nonzero trace. We have $\operatorname{Tr}(1) = m$ in $\mathbb{F}_q$, and this is 0 when the characteristic divides $m$, as in $\mathbb{F}_{16}$ over $\mathbb{F}_2$ (@fig:ffc-trace).

::: figure fig:ffc-trace {fig=d5-ffc-trace width=0.75}
The trace from $\mathbb{F}_{16}$ to $\mathbb{F}_2$ of the elements $\alpha^k$ of @ex:ffld-f16 and of 0, in the center. The filled points have trace 1. They are the conjugates of $\alpha^3$ and of $\alpha^7$.
:::

## Every linear functional is a trace

::: theorem thm:ffc-trace-functionals (Functionals and the trace)
For every $\mathbb{F}_q$-linear map $\lambda \colon F \to \mathbb{F}_q$ there is exactly one $a \in F$ with $\lambda(x) = \operatorname{Tr}(ax)$ for all $x \in F$.
:::

::: proof
For $a \in F$ let $\lambda_a(x) = \operatorname{Tr}(ax)$. The map $a \mapsto \lambda_a$ goes from $F$ to its [[dual-space|dual space]] over $\mathbb{F}_q$, and it is linear. If $a \ne 0$, then $ax$ runs through all of $F$, so by @prop:ffc-trace-onto some $\lambda_a(x)$ is not 0. So the map is one to one. Both spaces have dimension $m$, so it is a bijection.
:::

::: lean thm:ffc-trace-functionals
:::

::: definition def:ffc-trace-dual (Trace dual basis)
Let $\beta_1, \dots, \beta_m$ be a basis of $F$ over $\mathbb{F}_q$. A **trace dual basis** of it is a list $\gamma_1, \dots, \gamma_m$ in $F$ where $\operatorname{Tr}(\gamma_i \beta_j)$ is 1 for $i = j$ and 0 for $i \ne j$.
:::

::: lean def:ffc-trace-dual
:::

::: proposition prop:ffc-trace-dual (Trace dual bases exist and are unique)
Each basis $\beta_1, \dots, \beta_m$ of $F$ over $\mathbb{F}_q$ has exactly one trace dual basis $\gamma_1, \dots, \gamma_m$. It is a basis of $F$ over $\mathbb{F}_q$, and for all $x \in F$
$$ x = \operatorname{Tr}(\gamma_1 x)\, \beta_1 + \dots + \operatorname{Tr}(\gamma_m x)\, \beta_m . $$ {#eq:ffc-trace-coordinates}
:::

::: proof
The condition says that the functional $x \mapsto \operatorname{Tr}(\gamma_i x)$ takes the value 1 at $\beta_i$ and 0 at the other $\beta_j$. There is one such functional, the $i$-th element of the [[dual-basis|dual basis]] in the dual space (@thm:dual-basis). By @thm:ffc-trace-functionals it comes from exactly one $\gamma_i$. The bijection $a \mapsto \lambda_a$ is linear, so the $\gamma_i$ form a basis. The value of the $i$-th dual functional at $x$ is the $i$-th coordinate of $x$, which is @eq:ffc-trace-coordinates.
:::

::: lean prop:ffc-trace-dual
:::

::: example ex:ffc-dual-f4 (Trace dual bases of the field with four elements)
Let $\mathbb{F}_4 = \{0, 1, \alpha, \alpha^2\}$ with $\alpha^2 = \alpha + 1$, over $\mathbb{F}_2$. Then 1 has trace 0, and $\alpha$ and $\alpha^2$ have trace 1. The trace dual basis of $1, \alpha$ is $\alpha^2, 1$. The basis $\alpha, \alpha^2$ is its own trace dual basis, since $\alpha \cdot \alpha^2 = 1$ has trace 0, and the squares $\alpha^2$ and $\alpha^4 = \alpha$ have trace 1.
:::

Chapter 7 uses @thm:ffc-trace-functionals to prove Delsarte's theorem on codes over a smaller field.

::: check chk:ffc-trace
1. How many elements of $\mathbb{F}_{256}$ have trace 1 over $\mathbb{F}_2$, and how many have trace 1 over $\mathbb{F}_{16}$?
2. For which $a$ is $\operatorname{Tr}(ax) = 0$ for all $x$?
3. What is the trace from $\mathbb{F}_9$ to $\mathbb{F}_3$ of $1$ and of $i$, where $i^2 = -1$?
:::
