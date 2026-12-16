---
title: Overspill
---

In a nonstandard model the standard part contains $0$ and is closed under $S$, but it is not the whole model. By the induction schema, no formula can define it. This section turns that remark into a tool for finding nonstandard elements.

::: theorem thm:pa-overspill (Overspill)
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$, let $\varphi(x, y_1, \dots, y_m)$ be a formula, and let $b_1, \dots, b_m \in M$. If $\mathfrak{M} \models \varphi[\bar{n}^{\mathfrak{M}}, \bar{b}]$ for each $n \in \mathbb{N}$, then there is a nonstandard $c$ such that $\mathfrak{M} \models \varphi[a, \bar{b}]$ for each $a \leq c$.
:::

::: proof
Let $\psi(x)$ be $\forall z \, (z \leq x \to \varphi(z, \bar{b}))$, with the parameters $\bar{b}$. Each standard element satisfies $\psi$, since the elements below it are standard (@prop:pa-standard-initial). If each element of $M$ satisfies $\psi$, any nonstandard $c$ will do. Otherwise, by the least number principle (@prop:pa-least-number), there is a least element $e$ with $\neg \psi(e)$. Then $e$ is nonstandard, and $e \neq 0$, so $e = S(c)$ for some $c$ by Q3. The element $c$ is nonstandard too, since $S$ maps standard elements to standard elements. And $\psi(c)$ holds, because $c < e$ and $e$ is least. So $\varphi$ holds at each $a \leq c$.
:::

This property of nonstandard models is called **overspill**. The name says that the formula, true on the whole standard part, spills over into the nonstandard part. @fig:pa-overspill shows the picture.

::: figure fig:pa-overspill {fig=f2-pa-overspill width=0.95}
Overspill. The formula $\varphi$ holds at each standard number $0, 1, 2, \dots$, drawn as filled points. In a model of $\mathsf{PA}$ it cannot stop exactly at the end of the standard part, so it holds on an interval that reaches a nonstandard element $c$.
:::

::: proposition prop:pa-standard-not-definable (The standard part is not definable)
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$. The standard part of $\mathfrak{M}$ is not definable in $\mathfrak{M}$, even with parameters. Neither is the set of nonstandard elements.
:::

::: proof
If $\varphi(x, \bar{b})$ were true exactly at the standard elements, then by @thm:pa-overspill it would be true at some nonstandard element. If $\varphi(x, \bar{b})$ defined the set of nonstandard elements, then $\neg \varphi(x, \bar{b})$ would define the standard part.
:::

The set of nonstandard elements is not empty and has no least element, by @lem:pa-blocks. This does not contradict the least number principle, which speaks only about definable sets. In the same way, the standard part is bounded by each nonstandard element, but it has no least upper bound (@exr:pa-no-sup). @fig:pa-standard-cut shows the cut between the standard part and the rest.

::: figure fig:pa-standard-cut {fig=f2-pa-standard-cut width=0.95}
The standard part as an initial segment. The numbers $0, 1, 2, \dots$ go on without end on the left. On the right, each nonstandard element $c$ has a predecessor $c - 1$ that is again nonstandard, so there is no first element after the cut, and no formula marks it.
:::

## Finding elements with overspill

Overspill turns a family of finite facts into one nonstandard element. The finite facts are usually true $\Sigma_1$ sentences, which hold in each model of $\mathsf{PA}$ by @prop:pa-delta-zero-absolute.

::: proposition prop:pa-divisible-element (An element divisible by all standard numbers)
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$. There is a nonstandard $d \in M$ such that $\bar{n}^{\mathfrak{M}}$ divides $d$ for each $n \geq 1$.
:::

::: proof
Let $\varphi(x)$ be the formula
$$ \exists y \, \bigl( y \neq 0 \wedge \forall z < S(x) \; (z \neq 0 \to \exists w < S(y) \; (z \cdot w = y)) \bigr) , $$
which says that some $y \neq 0$ is divisible by $1, 2, \dots, x$. For each $n \in \mathbb{N}$, the sentence $\varphi(\bar{n})$ is true in $\mathfrak{N}$, with $y = n!$. It is $\Sigma_1$, so $\mathfrak{M} \models \varphi(\bar{n})$. By @thm:pa-overspill, $\mathfrak{M} \models \varphi[c]$ for some nonstandard $c$. Let $d$ be a witness for $y$. Each standard $\bar{n}$ with $n \geq 1$ lies below $c$, so it divides $d$. And $d$ is nonstandard: if $d = \bar{m}^{\mathfrak{M}}$, then $\overline{m + 1}$ divides $\bar{m}$ in $\mathfrak{M}$, and by @prop:pa-delta-zero-absolute $m + 1$ divides $m \neq 0$ in $\mathbb{N}$, which is false.
:::

The element $d + \bar{1}$ then has no standard divisor other than $\bar{1}$: if $\bar{n}$ with $n \geq 2$ divided both $d$ and $d + \bar{1}$, it would divide $\bar{1}$. So a nonstandard model has nonstandard numbers with no small prime factors. @exr:pa-nonstandard-prime finds a nonstandard prime in the same way.

::: check chk:pa-overspill
1. Let $\mathfrak{M}$ be nonstandard, and let $d \in M$ be nonstandard. Use overspill to show that some nonstandard $c$ satisfies $c \cdot c < d$.
2. Why is $d \neq 0$ needed in the proof of @prop:pa-divisible-element?
3. Is the set of even elements definable in a nonstandard model? Is the set of standard even elements?
:::
