---
title: Approximation by rationals with one denominator
---

The subspace theorem answers the two questions of @sec:dgeo-systems for algebraic numbers. Dirichlet's theorem (@thm:dgeo-dirichlet) gives approximations of a certain quality to every point. For algebraic points nothing much better exists. Throughout, $\alpha = (\alpha_1, \dots, \alpha_n)$ is a point with real algebraic coordinates, and $\lVert t\rVert$ is the distance from $t$ to the nearest integer.

## One denominator

::: corollary cor:dsub-simultaneous (Simultaneous approximation) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Let $1, \alpha_1, \dots, \alpha_n$ be linearly independent over $\mathbb{Q}$, and let $\delta > 0$. Then only finitely many integers $q \geq 1$ satisfy
$$ q^{1+\delta}\,\lVert q\alpha_1\rVert\cdots\lVert q\alpha_n\rVert < 1 . $$ {#eq:dsub-simultaneous}
:::

::: proof
Let $p_i$ be the integer nearest to $q\alpha_i$, and $x = (q, p_1, \dots, p_n) \in \mathbb{Z}^{n+1}$. Take the $n + 1$ forms $L_0(x) = x_0$ and $L_i(x) = \alpha_ix_0 - x_i$ for $1 \leq i \leq n$. Their matrix is triangular with the diagonal entries $1, -1, \dots, -1$, so they are independent. With $A = 1 + \max_i\lvert\alpha_i\rvert$ we have $\lvert p_i\rvert \leq q\lvert\alpha_i\rvert + \frac12$, so $\lvert x\rvert \leq Aq$, and
$$ \lvert L_0(x)\cdots L_n(x)\rvert = q\,\lVert q\alpha_1\rVert\cdots\lVert q\alpha_n\rVert < q^{-\delta} \leq A^\delta\lvert x\rvert^{-\delta} . $$
For $\lvert x\rvert > A^2$ the right side is less than $\lvert x\rvert^{-\delta/2}$. By @thm:dsub-subspace with $\frac\delta2$, all these points $x$ lie in finitely many proper subspaces.

Let $a_0x_0 + a_1x_1 + \dots + a_nx_n = 0$ be one of them, with integers $a_i$ that are not all $0$. Then $a_0q + \sum a_ip_i = 0$, so
$$ q\,(a_0 + a_1\alpha_1 + \dots + a_n\alpha_n) = \sum_{i=1}^na_i(q\alpha_i - p_i) . $$
The factor on the left is not $0$, since $1, \alpha_1, \dots, \alpha_n$ are independent. The right side is at most $\frac12\sum\lvert a_i\rvert$ in absolute value. So $q$ is bounded in each subspace, and each $q$ gives one point $x$.
:::

The corollary rests on @thm:dsub-subspace in $n + 1$ variables. So it is proved for $n \leq 2$: for $n = 1$ it is Roth's theorem, and for $n = 2$ it rests on @thm:dsub-three. For $n \geq 3$ it rests on the stated part. Schmidt proved it in 1970 [@schmidt1970], two years before the general theorem.

The corollary says $\lambda(\alpha) = \frac1n$ in the notation of @def:dgeo-exponents: if all $\lVert q\alpha_i\rVert$ are less than $q^{-1/n-\delta}$, then $q\prod\lVert q\alpha_i\rVert < q^{-n\delta}$, which is @eq:dsub-simultaneous with $n\delta$ for $\delta$. Dirichlet's theorem shows that $\delta = 0$ is not allowed: by @cor:dgeo-infinitely-many, infinitely many $q$ have all $\lVert q\alpha_i\rVert < q^{-1/n}$, and so $q\prod\lVert q\alpha_i\rVert < 1$.

::: example ex:dsub-two-roots (The numbers $\sqrt2$ and $\sqrt3$)
Let $\alpha = (\sqrt2, \sqrt3)$ and $\delta = \frac12$. A program finds $20$ integers $q \leq 2\cdot10^6$ with $q^{3/2}\lVert q\sqrt2\rVert\lVert q\sqrt3\rVert < 1$:
$$ 1, 2, 3, 4, 5, 7, 11, 12, 15, 19, 29, 41, 56, 70, 82, 239, 362, 780, 985, 10864 . $$
The corollary says that the list is finite, but it gives no bound for the largest $q$. On 2026-12-25 we do not know whether $10864$ is the last one.
:::

## One linear form

The second question asks for small values of $q \cdot \alpha = q_1\alpha_1 + \dots + q_n\alpha_n$ at integer points $q$.

::: corollary cor:dsub-linear-form (Small values of a linear form) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Let $1, \alpha_1, \dots, \alpha_n$ be linearly independent over $\mathbb{Q}$, and let $\delta > 0$. Then only finitely many $q \in \mathbb{Z}^n$, $q \neq 0$, satisfy
$$ \lvert q\rvert^{n+\delta}\,\lVert q \cdot \alpha\rVert < 1 . $$ {#eq:dsub-linear-form}
:::

::: proof
We use induction on $n$; for $n = 1$ this is Roth's theorem. Let $p$ be the integer nearest to $q \cdot \alpha$, and $x = (p, q_1, \dots, q_n)$. The forms $x_1, \dots, x_n$ and $\alpha_1x_1 + \dots + \alpha_nx_n - x_0$ are independent, $\lvert x\rvert \leq A\lvert q\rvert$ with $A = 1 + n\max\lvert\alpha_i\rvert$, and their product is at most $\lvert q\rvert^n\lVert q \cdot \alpha\rVert < A^\delta\lvert x\rvert^{-\delta}$. As in the proof of @cor:dsub-simultaneous, these $x$ lie in finitely many proper subspaces $a_0x_0 + \dots + a_nx_n = 0$.

In one of them, renumber so that $a_n \neq 0$ if $a_0 = 0$. Let $q' = (q_1, \dots, q_{n-1})$. If $a_0 = 0$, put $\beta_i = a_n\alpha_i - a_i\alpha_n$; then $a_n(q \cdot \alpha) = q' \cdot \beta$. If $a_0 \neq 0$, put $\gamma_i = a_0\alpha_i + a_i$ and $\beta_i = \gamma_i/\gamma_n$; then $q \cdot \gamma = a_0(q \cdot \alpha - p)$, so $q_n$ is the integer nearest to $-q' \cdot \beta$. In both cases $1, \beta_1, \dots, \beta_{n-1}$ are independent, since a relation between them is a relation between $1, \alpha_1, \dots, \alpha_n$. Also $q' \neq 0$ for large $\lvert q\rvert$, $q'$ determines $q$, and $\lVert q' \cdot \beta\rVert < C\lvert q'\rvert^{-n-\delta}$ with a constant $C$. So $\lvert q'\rvert^{n-1+\delta}\lVert q' \cdot \beta\rVert < 1$ for $\lvert q'\rvert > C$, and by induction finitely many $q'$ occur.
:::

Like @cor:dsub-simultaneous, it is proved for $n \leq 2$. It says $\omega(\alpha) = n$. For $\alpha = (\sqrt2, \sqrt3)$ it gives $\lVert q_1\sqrt2 + q_2\sqrt3\rVert > \lvert q\rvert^{-2-\delta}$ for all but finitely many $q$. By Khinchin's transference (@thm:dgeo-khinchin-transference), $\omega(\alpha) = n$ exactly when $\lambda(\alpha) = \frac1n$. @exr:dsub-two-forms compares the two corollaries for $n = 2$.

::: check chk:dsub-approximation
1. In the proof of @cor:dsub-simultaneous, why does each $q$ give only one point $x$?
2. Which hypothesis of @cor:dsub-linear-form fails for $\alpha = (\sqrt2, \sqrt8)$, and what goes wrong?
3. For $n = 1$, what do the two corollaries say?
:::
