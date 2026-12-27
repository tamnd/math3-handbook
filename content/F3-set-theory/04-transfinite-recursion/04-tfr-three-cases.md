---
title: Recursion with three cases
---

Most definitions by transfinite recursion do not use the whole of $F \restriction \alpha$ at each step. They give $F(0)$, they give $F(\alpha + 1)$ from $F(\alpha)$, and they give $F(\lambda)$ at a limit $\lambda$ from all the earlier values, often as their supremum. This section shows that such a definition is a case of @thm:tfr-recursion.

## The three cases

::: proposition prop:tfr-three-cases (Recursion with three cases)
Let $a$ be a set, and let $G_1$ and $G_2$ be class functions on all sets. There is exactly one class function $F$ on the ordinals such that

1. $F(0) = a$;
2. $F(\alpha + 1) = G_1(F(\alpha))$ for each ordinal $\alpha$;
3. $F(\lambda) = G_2(F \restriction \lambda)$ for each limit ordinal $\lambda$.
:::

::: proof
Define a class function $G$ by cases on a set $g$:
$$ G(g) = \begin{cases} a & \text{if } g = \emptyset , \\ G_1(g(\beta)) & \text{if } g \text{ is a function with domain } \beta + 1 , \\ G_2(g) & \text{if } g \text{ is a function with domain a limit ordinal} , \\ \emptyset & \text{otherwise} . \end{cases} $$
The cases do not overlap, by @prop:wo-three-kinds, so a formula of set theory defines $G$. Let $F$ be the function of @thm:tfr-recursion for $G$. Then $F \restriction 0 = \emptyset$, so $F(0) = a$. The function $F \restriction (\alpha + 1)$ has domain $\alpha + 1$, so $F(\alpha + 1) = G_1(F(\alpha))$. For a limit $\lambda$, $F(\lambda) = G_2(F \restriction \lambda)$. Uniqueness follows from @prop:tfr-induction-three, as in @prop:tfr-recursion-unique.
:::

::: lean prop:tfr-three-cases
:::

@fig:tfr-three-cases shows the most common limit rule, $G_2(g) = \sup \operatorname{ran} g$, for a function whose values are ordinals. Then $F(\lambda) = \sup_{\beta < \lambda} F(\beta)$, the least ordinal at or above all the earlier values.

::: figure fig:tfr-three-cases {fig=f3-tfr-three-cases width=0.7}
A function $F$ defined with three cases, over the ordinals up to $\omega + 2$. The values $F(0), F(1), F(2), \dots$ rise. At the limit $\omega$ the value is their supremum, in colour, and it uses all the earlier values at once. After the limit, each value again comes from the one before it.
:::

## Examples

::: example ex:tfr-iterates (Iterates of a function)
Let $f$ be a class function from the ordinals to the ordinals, and let $\alpha_0$ be an ordinal. By @prop:tfr-three-cases there is exactly one $F$ with
$$ F(0) = \alpha_0 , \qquad F(\beta + 1) = f(F(\beta)) , \qquad F(\lambda) = \sup_{\beta < \lambda} F(\beta) . $$
For a natural number $n$, $F(n) = f^n(\alpha_0)$, the result of applying $f$ to $\alpha_0$ $n$ times. The value $F(\omega)$ is the supremum of all of them. The iteration continues past $\omega$: $F(\omega + 1) = f(F(\omega))$, and so on. Section 4.5 uses the first $\omega$ steps.
:::

::: example ex:tfr-ordinal-sum (The sum of ordinals)
Fix an ordinal $\alpha$. With $a = \alpha$, $G_1(\gamma) = \gamma + 1$ and $G_2$ the supremum of the range, @prop:tfr-three-cases gives the function $\beta \mapsto \alpha + \beta$:
$$ \alpha + 0 = \alpha , \qquad \alpha + (\beta + 1) = (\alpha + \beta) + 1 , \qquad \alpha + \lambda = \sup_{\beta < \lambda} (\alpha + \beta) . $$
The second rule agrees with the successor of @def:wo-successor for $\beta = 0$, since $\alpha + 1 = (\alpha + 0) + 1$. Here are two sums. First, $1 + n = n + 1$ for each natural $n$, by induction, so $1 + \omega = \sup_{n < \omega} (n + 1) = \omega$. Second, $\omega + 1$ is the successor of $\omega$, so $\omega + 1 > \omega$. Thus $1 + \omega \ne \omega + 1$, and the sum of ordinals is not commutative. Chapter 5 studies this sum and proves that it is the order type of one well-order placed after another.
:::

::: example ex:tfr-stages (The stages of the universe)
With $a = \emptyset$, $G_1(x) = \mathcal{P}(x)$ and $G_2(g) = \bigcup \operatorname{ran} g$, the proposition gives the sets
$$ V_0 = \emptyset , \qquad V_{\alpha + 1} = \mathcal{P}(V_\alpha) , \qquad V_\lambda = \bigcup_{\beta < \lambda} V_\beta . $$
For a natural $n$, $V_n$ is the set $H_n$ of @sec:zfc-hereditarily-finite, and $V_\omega$ is the set $\mathrm{HF}$ of the hereditarily finite sets. Chapter 10 proves that each set is in some $V_\alpha$.
:::

::: pitfall
The limit rule must be given. The rules $F(0) = 0$ and $F(\alpha + 1) = F(\alpha) + 1$ define $F$ only on $\omega$, since no rule reaches $\omega$. Two choices of the limit rule give two different functions: with the supremum, $F(\omega) = \omega$; with $F(\lambda) = 0$ at each limit, $F(\omega) = 0$ and $F(\omega + 1) = 1$.
:::

::: check chk:tfr-three-cases
1. Let $F(0) = 0$, $F(\alpha + 1) = F(\alpha) + 1$ and $F(\lambda) = \sup_{\beta < \lambda} F(\beta)$. Prove that $F(\alpha) = \alpha$ for each $\alpha$.
2. Compute $2 + \omega$ and $\omega + 2$ with the rules of @ex:tfr-ordinal-sum. Are they equal?
3. In the proof of @prop:tfr-three-cases, what is $G(g)$ for $g = \{(0, 5)\}$, the function with domain $1$ and value $5$?
:::
