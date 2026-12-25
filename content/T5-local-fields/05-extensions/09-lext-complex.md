---
title: The algebraic closure is not complete
---

The absolute value of $\mathbb{Q}_p$ extends to $\bar{\mathbb{Q}}_p$ in exactly one way. Each finite extension in $\bar{\mathbb{Q}}_p$ is complete. Their union is not.

::: proposition prop:lext-not-complete (A series without a limit) {lean="none: the proof needs the roots of unity of order prime to p in finite extensions of the p-adic numbers, which this library has not stated yet"}
For $n \geq 1$ let $a_n \in \bar{\mathbb{Q}}_p$ be a root of unity of order $p^{n!} - 1$. The series $\sum_{n \geq 1} a_np^n$ has no limit in $\bar{\mathbb{Q}}_p$. So $\bar{\mathbb{Q}}_p$ is not complete.
:::

::: proof
The terms go to $0$, so the partial sums are a Cauchy sequence. Suppose that they have a limit $\alpha \in \bar{\mathbb{Q}}_p$. Let $E = \mathbb{Q}_p(\alpha)$ and $d = [E : \mathbb{Q}_p]$.

**All $a_n$ are in $E$.** Let $\sigma$ be an automorphism of $\bar{\mathbb{Q}}_p$ over $E$. It keeps the absolute value, so it is continuous, and
$$ 0 = \sigma(\alpha) - \alpha = \sum_{n \geq 1} \bigl( \sigma(a_n) - a_n \bigr)p^n . $$
Suppose that $\sigma(a_n) \neq a_n$ for some $n$, and let $m$ be the smallest one. The numbers $\sigma(a_m)$ and $a_m$ are different roots of $x^N - 1$ with $N = p^{m!} - 1$, and this polynomial is separable modulo $p$. So they have different classes in the residue field, and $\lvert \sigma(a_m) - a_m \rvert = 1$. Then the term with $n = m$ has the size $p^{-m}$, and all other terms are smaller. So the sum is not $0$, a contradiction. Hence every $\sigma$ fixes all $a_n$. Since $\mathbb{Q}_p$ has characteristic $0$, it follows that $a_n \in E$.

**The residue field is too large.** The class of $a_n$ in the residue field of $E$ has order $p^{n!} - 1$ too. So the residue field has at least $p^{n!}$ elements, and $n! \leq f(E/\mathbb{Q}_p) \leq d$ for all $n$. This is impossible.
:::

The proof uses the fast growth only in the last step. Any sequence of roots of unity whose orders are prime to $p$ and not bounded works as well.

So we complete once more. Is the completion algebraically closed, or must we start again? The next theorem says that the process ends here.

::: theorem thm:lext-complex (Completion of an algebraically closed field) {lean="none: this library has the statement only in characteristic zero"}
Let $M$ be an algebraically closed field with a nonarchimedean absolute value. Then its completion $\hat M$ is algebraically closed.
:::

::: proof
Let $g \in \hat M[x]$ be monic and irreducible of degree $n \geq 1$. Let $\alpha$ be a root of $g(x)$ in an extension of $\hat M$ of finite degree, with the absolute value from @thm:lext-extension. Since $M$ is dense in $\hat M$, there are monic polynomials $g_j \in M[x]$ of degree $n$ with $\lVert g - g_j \rVert \to 0$. Each $g_j(x)$ is a product of linear factors over $M$. By @lem:lext-continuity it has a root $\beta_j \in M$ with
$$ \lvert \alpha - \beta_j \rvert \leq \bigl( \lVert g - g_j \rVert \cdot \max(1, \lvert \alpha \rvert)^{n - 1} \bigr)^{1/n} \to 0 . $$
So $\alpha$ is the limit of a sequence in $M$. The complete field $\hat M$ is closed in $\hat M(\alpha)$, so $\alpha \in \hat M$ and $n = 1$.
:::

::: definition def:lext-complex (The field $\mathbb{C}_p$)
The field $\mathbb{C}_p$ of **p-adic complex numbers** is the completion of $\bar{\mathbb{Q}}_p$ for its absolute value.
:::

::: lean def:lext-complex
:::

So $\mathbb{C}_p$ is complete and algebraically closed, and $\bar{\mathbb{Q}}_p$ is dense in it. It has the same value group and residue field as $\bar{\mathbb{Q}}_p$ (@prop:lcmp-invariants). The value group is $p^{\mathbb{Q}}$ and the residue field is $\bar{\mathbb{F}}_p$. @fig:lext-complex shows the three steps from $\mathbb{Q}$ to $\mathbb{C}_p$.

::: figure fig:lext-complex {fig=t5-lext-complex width=0.95}
From $\mathbb{Q}$ to $\mathbb{C}_p$. A completion adds limits and keeps the value group and the residue field. The algebraic closure adds roots, and it makes both larger. After the second completion the field is complete and algebraically closed.
:::

The step has a price, as the table shows. It compares the four fields with $\mathbb{R}$ and $\mathbb{C}$.

| Field | complete | algebraically closed | value group | residue field | locally compact |
|---|---|---|---|---|---|
| $\mathbb{Q}$, $p$-adic | no | no | $p^{\mathbb{Z}}$ | $\mathbb{F}_p$ | no |
| $\mathbb{Q}_p$ | yes | no | $p^{\mathbb{Z}}$ | $\mathbb{F}_p$ | yes |
| $\bar{\mathbb{Q}}_p$ | no | yes | $p^{\mathbb{Q}}$ | $\bar{\mathbb{F}}_p$ | no |
| $\mathbb{C}_p$ | yes | yes | $p^{\mathbb{Q}}$ | $\bar{\mathbb{F}}_p$ | no |
| $\mathbb{R}$ | yes | no | | | yes |
| $\mathbb{C}$ | yes | yes | | | yes |

The field $\mathbb{C}$ has the degree $2$ over $\mathbb{R}$. But $\mathbb{C}_p$ has infinite degree over $\mathbb{Q}_p$, and it is not a local field. The residue field is infinite, so the unit ball is not compact (@thm:lcmp-locally-compact). In $\mathbb{C}_p$ one can do analysis with power series, and Chapter 4 began it with the logarithm. The rest of this volume uses mostly finite extensions of $\mathbb{Q}_p$, and each of them is complete.

::: check chk:lext-complex
1. Let $s_m = \sum_{n = 1}^{m} a_np^n$ in @prop:lext-not-complete. Which field is $\mathbb{Q}_p(s_m)$, and what is its degree?
2. The proof of @thm:lext-complex does not use that $g(x)$ is separable. In which characteristic is this important?
3. Is $\mathbb{C}_p$ the union of the completions of countably many finite extensions of $\mathbb{Q}_p$?
:::
