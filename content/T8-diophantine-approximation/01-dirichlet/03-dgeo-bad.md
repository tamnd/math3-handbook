---
title: Badly approximable systems
---

Is there a matrix for which Dirichlet's error $|q|_\infty^{-m/n}$ is the best possible? This section finds such matrices with one row. The reason is the first tool of the volume: an integer that is not $0$ has an absolute value of at least $1$.

::: definition def:dgeo-bad (Badly approximable systems) {lean="none: Mathlib has no badly approximable matrices"}
A real $n \times m$ matrix $A$ is *badly approximable* if there is a number $c > 0$ with
$$ |Aq - p|_\infty \geq c\,|q|_\infty^{-m/n} \quad \text{for all } q \in \mathbb{Z}^m, \ q \neq 0, \text{ and all } p \in \mathbb{Z}^n . $$ {#eq:dgeo-bad}
A point $\alpha \in \mathbb{R}^n$ is a **badly approximable vector** if the column $\alpha$ is badly approximable. This means that $\max_i\lVert q\alpha_i \rVert \geq cq^{-1/n}$ for all integers $q \geq 1$.
:::

If the column $\alpha$ is badly approximable, then $\lambda(\alpha) = \frac1n$. If the row $\alpha$ is, then $\omega(\alpha) = n$. For $m = n = 1$ the condition is $q\lVert q\alpha \rVert \geq c$. This holds for an irrational number exactly when its partial quotients are bounded (T1, @thm:cfr-error). For more numbers we get examples from number fields.

::: theorem thm:dgeo-perron (Bases of a real number field) {lean="none: Mathlib has no such lower bound for a linear form"}
Let $F \subset \mathbb{R}$ be a number field of degree $n + 1 \geq 2$, and let $1, \alpha_1, \dots, \alpha_n$ be a basis of $F$ over $\mathbb{Q}$. There is a number $c > 0$ such that
$$ |q_1\alpha_1 + \dots + q_n\alpha_n - p| \geq \frac{c}{|q|_\infty^n} $$ {#eq:dgeo-perron}
for all $q \in \mathbb{Z}^n$ with $q \neq 0$ and all $p \in \mathbb{Z}$. So the row $(\alpha_1, \dots, \alpha_n)$ is badly approximable.
:::

The plan: the norm of $\beta = q \cdot \alpha - p$ is a nonzero rational number with a bounded denominator. It is the product of $\beta$ and its $n$ other conjugates, which have at most the size $|q|_\infty$. So $\beta$ cannot be smaller than about $|q|_\infty^{-n}$.

::: proof
Let $\sigma_0, \sigma_1, \dots, \sigma_n$ be the embeddings of $F$ in $\mathbb{C}$, where $\sigma_0$ is the inclusion $F \subset \mathbb{R}$. Choose an integer $d \geq 1$ such that all $d\alpha_i$ are algebraic integers (T2, @prop:nfld-fractions). Let
$$ C = 1 + \sum_{i=1}^{n} \max_j|\sigma_j(\alpha_i) - \alpha_i| , \qquad c = d^{-(n+1)}C^{-n} . $$ {#eq:dgeo-perron-constant}
Then $C \geq 1$ and $0 < c \leq 1$. Let $\beta = q \cdot \alpha - p$ with $q \neq 0$. Since $1, \alpha_1, \dots, \alpha_n$ is a basis, $\beta \neq 0$. If $|\beta| \geq 1$, then @eq:dgeo-perron holds. Let $|\beta| < 1$. Since $\sigma_j(\beta) - \beta$ is the sum of the $q_i(\sigma_j(\alpha_i) - \alpha_i)$, we get $|\sigma_j(\beta)| \leq C\,|q|_\infty$ for all $j$. The number $d\beta$ is an algebraic integer of $F$ and is not $0$. Its norm is an integer, it is not $0$, and it is the product of the $\sigma_j(d\beta)$ (T2, @prop:nfld-embeddings). So $1 \leq \prod_j|\sigma_j(d\beta)| \leq d^{n+1}\,|\beta|\,(C\,|q|_\infty)^n$, and this is @eq:dgeo-perron.
:::

The constant $c$ depends only on the basis, and it can be computed from the conjugates. For each $n$ there is such a field: the polynomial $x^{n+1} - 2$ is irreducible (A4, @cor:irrt-x-n-minus-p), so $\mathbb{Q}(\sqrt[n+1]{2})$ has the degree $n + 1$. Perron used its powers in 1921 [@perron1921]. So the exponent $n$ in Dirichlet's theorem for one linear form is the best possible for every $n$.

::: example ex:dgeo-cubic (The numbers $\sqrt[3]2$ and $\sqrt[3]4$)
Let $\alpha = (\sqrt[3]2, \sqrt[3]4)$, so $n = 2$. The numbers are algebraic integers, so $d = 1$. A conjugate multiplies $\sqrt[3]2$ by a cube root of unity $\zeta \neq 1$ and $\sqrt[3]4$ by $\zeta^2$. Since $|\zeta - 1| = |\zeta^2 - 1| = \sqrt3$, we get $C = 1 + \sqrt3(\sqrt[3]2 + \sqrt[3]4) = 5.93\ldots$. So $|q|_\infty^2 \, \lVert q \cdot \alpha \rVert \geq C^{-2} = 0.0284\ldots$ for all $q \neq 0$. A search over $|q|_\infty \leq 300$ finds the smallest value $0.0759\ldots$ at $q = (5, 8)$.
:::

::: pitfall pit:dgeo-degree (The numbers must be a basis of the field)
The numbers $1, \sqrt2, \sqrt3$ are no basis of a field. They lie in $\mathbb{Q}(\sqrt2, \sqrt3)$ with the basis $1, \sqrt2, \sqrt3, \sqrt6$. The theorem with $q_3 = 0$ gives $\lVert q_1\sqrt2 + q_2\sqrt3 \rVert \geq c\,|q|_\infty^{-3}$, with the exponent $3$ and not $2$. Chapter 9 brings it down to $2 + \varepsilon$, but without a value for the constant.
:::

@sec:dgeo-transference carries the property from a matrix to its transpose, so @thm:dgeo-perron also gives a column. That step uses the definition in the following form.

::: lemma lem:dgeo-bad-box (Badly approximable by boxes) {lean="none: Mathlib has no badly approximable matrices"}
Let $A$ be a real $n \times m$ matrix. Then $A$ is badly approximable if and only if there is a number $\delta > 0$ such that for every real $T \geq 1$ and all $(q, p) \in \mathbb{Z}^m \times \mathbb{Z}^n$ with $(q, p) \neq (0, 0)$
$$ \max\bigl(T^{-n}|q|_\infty, \ T^m|Aq - p|_\infty\bigr) \geq \delta . $$ {#eq:dgeo-bad-box}
:::

::: proof
Let $A$ satisfy @eq:dgeo-bad with a constant $c \leq 1$, and let $X$ and $Y$ be the two numbers in the maximum. If $q = 0$, then $p \neq 0$ and $Y \geq T^m \geq 1$. If $q \neq 0$, then $\max(X, Y)^{m+n} \geq X^mY^n = |q|_\infty^m \, |Aq - p|_\infty^n \geq c^n$. So $\delta = c^{n/(m+n)}$ is good in both cases.

Conversely let $\delta$ be given. We may assume $\delta \leq 1$. Let $q \neq 0$ and $p$ be given. Choose $T$ with $T^n = 2|q|_\infty/\delta$, so $T \geq 1$. The first number in @eq:dgeo-bad-box is $\frac\delta2 < \delta$, so the second is at least $\delta$. Therefore $|Aq - p|_\infty \geq \delta T^{-m} = \delta\,(\delta/2)^{m/n}\,|q|_\infty^{-m/n}$. This is @eq:dgeo-bad with a constant that depends only on $\delta$, $m$ and $n$.
:::

::: check chk:dgeo-bad
1. Show that a badly approximable point $\alpha \in \mathbb{R}^n$ has at least one irrational coordinate.
2. Find a constant $c$ for the row $(\sqrt2)$ from @eq:dgeo-perron-constant.
3. Is $(\sqrt2, 1 - \sqrt2)$, as a row, badly approximable?
:::
