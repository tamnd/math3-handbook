---
title: Systems of linear forms
---

One denominator for many numbers is one problem. A small value of one linear form in many integers is another. Both are cases of one theorem on a matrix.

## The theorem

::: theorem thm:dgeo-dirichlet (Dirichlet's theorem for a system) {lean="none: Mathlib has Dirichlet's theorem only for one number"}
Let $A$ be a real matrix with $n$ rows and $m$ columns, and let $Q \geq 1$ be a real number. There are $q \in \mathbb{Z}^m$ with $q \neq 0$ and $p \in \mathbb{Z}^n$ such that
$$ |q|_\infty \leq Q, \qquad |Aq - p|_\infty < Q^{-m/n} . $$ {#eq:dgeo-dirichlet}
:::

::: proof
Take the $m + n$ linear forms $q_j$ and $(Aq)_i - p_i$ in the $m + n$ variables $q_j$ and $p_i$. Their matrix is triangular with the diagonal entries $\pm1$, so its determinant is $\pm1$. Take the bound $Q$ for each of the first $m$ forms and $Q^{-m/n}$ for each of the last $n$ forms. The product of the bounds is $1$. By Minkowski's [[linear-forms-theorem|theorem on linear forms]] (T2, @prop:geon-linear-forms) there are integers $q_j$ and $p_i$, not all $0$, that satisfy all bounds. Only the first form has a weak inequality. If $q = 0$, then $|p_i| < Q^{-m/n} \leq 1$ for all $i$. So $p = 0$, a contradiction.
:::

Only the second inequality is strict. Both cannot be strict: for $m = n = 1$, an integer $Q \geq 2$ and $A = \frac1Q$, each $q$ with $1 \leq q < Q$ has $\lVert \frac qQ \rVert \geq \frac1Q$. The number $Q$ need not be an integer. The first bound says $|q|_\infty \leq \lfloor Q \rfloor$, but the second bound has $Q$ itself, which is better. @fig:dgeo-box shows the theorem for $\sqrt2$ and $Q = 6$.

::: figure fig:dgeo-box {fig=t8-dgeo-box width=0.95}
The points $(q, q\sqrt2 - p)$ with integers $q$ and $p$ are a lattice of covolume $1$. The box $|x| \leq 6$, $|y| \leq \frac16$ has the area $4 = 2^2$. It contains the lattice points $\pm(5, 0.071\ldots)$.
:::

::: corollary cor:dgeo-infinitely-many (Infinitely many approximations) {lean="none: Mathlib has no such theorem for systems"}
For every real $n \times m$ matrix $A$ there are infinitely many pairs $(q, p)$ in $\mathbb{Z}^m \times \mathbb{Z}^n$ with $q \neq 0$ and
$$ |Aq - p|_\infty < |q|_\infty^{-m/n} . $$ {#eq:dgeo-infinitely-many}
:::

::: proof
A pair as in @thm:dgeo-dirichlet satisfies @eq:dgeo-infinitely-many, since $Q^{-m/n} \leq |q|_\infty^{-m/n}$. If $Aq = p$ for some pair with $q \neq 0$, then all pairs $(kq, kp)$ with $k \geq 1$ satisfy it too. Otherwise finitely many pairs have a smallest error $\varepsilon > 0$. The theorem for $Q$ with $Q^{-m/n} < \varepsilon$ gives a new pair.
:::

## The two extreme cases

Let $\alpha = (\alpha_1, \dots, \alpha_n) \in \mathbb{R}^n$.

- Let $A$ be the column $\alpha$. We get one denominator $q \leq Q$ for $n$ numbers, with all errors $\lVert q\alpha_i \rVert$ below $Q^{-1/n}$.
- Let $A$ be the row $\alpha$. We get $a \in \mathbb{Z}^n$, $a \neq 0$, with $|a|_\infty \leq Q$ and $\lVert a \cdot \alpha \rVert < Q^{-n}$.

::: example ex:dgeo-forms (Small values of a form)
Let $\alpha = (\sqrt2, \sqrt3)$. For $a = (5, 4)$ we get $5\sqrt2 + 4\sqrt3 - 14 = -0.000728\ldots$, and the theorem with $Q = 5$ promises only an error below $\frac1{25}$. For $a = (58, 71)$ we get $58\sqrt2 + 71\sqrt3 - 205 = -0.00000604\ldots$. The numbers $58$ and $71$ are the numerators of @ex:dgeo-41, and $58^2 + 71^2 = 5 \cdot 41^2$. So with the errors $\varepsilon_1 = 58 - 41\sqrt2$ and $\varepsilon_2 = 71 - 41\sqrt3$ the value is $-\frac1{82}(\varepsilon_1^2 + \varepsilon_2^2)$.
:::

## Exponents

::: definition def:dgeo-exponents (Exponents of approximation) {lean="none: Mathlib has no exponents for a point of n-space"}
Let $\alpha \in \mathbb{R}^n$.

1. $\omega(\alpha)$ is the supremum of all $w > 0$ such that $\lVert a \cdot \alpha \rVert \leq |a|_\infty^{-w}$ for infinitely many $a \in \mathbb{Z}^n$ with $a \neq 0$.
2. $\lambda(\alpha)$ is the supremum of all $l > 0$ such that $\max_i\lVert q\alpha_i \rVert \leq q^{-l}$ for infinitely many integers $q \geq 1$.

Both numbers are in $(0, \infty]$.
:::

A constant factor does not change the exponents, because $Cq^{-l} \leq q^{-l'}$ for $l' < l$ and all large $q$.

::: proposition prop:dgeo-exponents (First facts on the exponents) {lean="none: Mathlib has no exponents for a point of n-space"}
Let $\alpha \in \mathbb{R}^n$.

1. $\omega(\alpha) \geq n$ and $\lambda(\alpha) \geq \frac1n$.
2. If $1, \alpha_1, \dots, \alpha_n$ are linearly dependent over $\mathbb{Q}$, then $\omega(\alpha) = \infty$.
3. If all $\alpha_i$ are rational, then also $\lambda(\alpha) = \infty$.
4. For $n = 1$ we have $\omega(\alpha) = \lambda(\alpha)$.
:::

::: proof
1. This is @cor:dgeo-infinitely-many for the row and for the column $\alpha$. Infinitely many different $q$ occur, since each $q$ has finitely many $p$ with an error of at most $1$.
2. There are integers $a_1, \dots, a_n, r$, not all $0$, with $a \cdot \alpha = r$. If $a = 0$, then $r = 0$, which is excluded. So $\lVert ka \cdot \alpha \rVert = 0$ for all $k \geq 1$.
3. Let $d \geq 1$ be a common denominator. Then $\lVert kd\alpha_i \rVert = 0$ for all $k \geq 1$ and all $i$.
4. For $n = 1$ the two conditions are the same, since $\lVert -x \rVert = \lVert x \rVert$.
:::

For example $\lambda(\sqrt2) = 1$. For an integer $p \geq 1$ near $q\sqrt2$ we have $|q\sqrt2 - p| = \frac{|2q^2 - p^2|}{q\sqrt2 + p} \geq \frac1{4q}$, since $2q^2 - p^2$ is an integer that is not $0$.

::: check chk:dgeo-systems
1. Write @thm:dgeo-dirichlet for a matrix with $2$ rows and $3$ columns and $Q = 8$.
2. Find $\omega(\alpha)$ for $\alpha = (\sqrt2, 3\sqrt2)$.
3. Find the smallest $q \geq 1$ with $\lVert q\sqrt2 \rVert < \frac1{20}$. Which bound for $q$ does the theorem give?
:::
