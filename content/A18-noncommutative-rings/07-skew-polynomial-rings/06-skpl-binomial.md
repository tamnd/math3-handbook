---
title: The binomial formula
---

When $y x = q x y$, the coefficients of $(x + y)^n$ are Gaussian binomials evaluated at $q$. For $q$ of order $l \geq 2$ all middle terms of $(x + y)^l$ vanish.

## Gaussian binomials

Volume D2 also treats the Gaussian binomials. Here we define them by a recursion. For integers $n \geq 0$ and $i$, the Gaussian binomial $\binom{n}{i}_{q}$ is the polynomial in $\mathbb{Z}[q]$ with $\binom{0}{0}_{q} = 1$, $\binom{n}{i}_{q} = 0$ for $i < 0$ or $i > n$, and
$$ \binom{n}{i}_{q} = \binom{n-1}{i-1}_{q} + q^i \binom{n-1}{i}_{q} \qquad (n \geq 1) . $$ {#eq:skpl-gauss-recursion}
For example $\binom{n}{0}_{q} = \binom{n}{n}_{q} = 1$, $\binom{3}{1}_{q} = 1 + q + q^2$ and $\binom{4}{2}_{q} = 1 + q + 2 q^2 + q^3 + q^4$. At $q = 1$ the recursion is Pascal's rule, so $\binom{n}{i}_{1}$ is the binomial coefficient. For an element $q$ of a field $k$ we use the value in $k$ of the polynomial at $q$.

We also need the $q$-integers $[m]_q = 1 + q + \dots + q^{m-1}$ and their products $[m]_q! = [1]_q [2]_q \cdots [m]_q$, with $[0]_q! = 1$. Since $[i]_q + q^i [n-i]_q = [n]_q$, induction on $n$ with @eq:skpl-gauss-recursion gives
$$ \binom{n}{i}_{q} [i]_q! \, [n-i]_q! = [n]_q! \qquad (0 \leq i \leq n) $$ {#eq:skpl-gauss-factorial}
in $\mathbb{Z}[q]$. For $0 < i < n$ the step reads
$$ \binom{n}{i}_{q} [i]_q! \, [n-i]_q! = [n-1]_q! \, [i]_q + q^i \, [n-1]_q! \, [n-i]_q = [n]_q! , $$
where the two terms come from the two terms of @eq:skpl-gauss-recursion and the induction hypothesis for $n - 1$. For $i = 0$ and $i = n$ both sides are $[n]_q!$.

## The formula

::: proposition prop:skpl-binomial (The $q$-binomial formula) {lean="none: Mathlib has no q-binomial formula for skew-commuting elements"}
Let $k$ be a field, $q \in k$, and let $x, y$ be elements of a $k$-algebra with $y x = q x y$.

1. For every $n \geq 0$, $(x + y)^n = \sum_{i=0}^{n} \binom{n}{i}_{q} x^i y^{n-i}$.
2. If $q$ has order $l \geq 2$ in $k^\times$, then $(x + y)^l = x^l + y^l$.
:::

::: proof

1. For $n = 0$ both sides are $1$. Let $n \geq 1$. From $y x = q x y$ we get $y x^i = q^i x^i y$. With the formula for $n - 1$,
$$ \begin{aligned} (x + y)^n &= (x + y) \sum_i \binom{n-1}{i}_{q} x^i y^{n-1-i} \\ &= \sum_i \binom{n-1}{i}_{q} x^{i+1} y^{n-1-i} + \sum_i q^i \binom{n-1}{i}_{q} x^i y^{n-i} . \end{aligned} $$
The coefficient of $x^i y^{n-i}$ is $\binom{n-1}{i-1}_{q} + q^i \binom{n-1}{i}_{q} = \binom{n}{i}_{q}$, by @eq:skpl-gauss-recursion.
2. Since $q \neq 1$, we have $[m]_q = (q^m - 1)/(q - 1)$. For $1 \leq m < l$ this is not $0$, since $q^m \neq 1$, and $[l]_q = 0$. Let $0 < i < l$. Evaluate @eq:skpl-gauss-factorial at $q$ with $n = l$. The right side is $[l]_q! = 0$. On the left, $[i]_q!$ and $[l-i]_q!$ are products of factors $[m]_q$ with $1 \leq m < l$, so they are not $0$. Since $k$ is a field, $\binom{l}{i}_{q} = 0$. Only the terms $i = 0$ and $i = l$ of part 1 remain.
:::

For $l = 1$, that is $q = 1$, the formula of part 2 is $x + y = x + y$ and has no content. For $q = 1$ in characteristic $p > 0$ there is another formula. Here $[m]_1 = m$ is $0$ in $k$ for $m = p$, but not for $1 \leq m < p$. So the proof of part 2 gives $(x + y)^p = x^p + y^p$.

::: example ex:skpl-cubes (Cubes)
By part 1, $(x + y)^3 = x^3 + [3]_q \, x^2 y + [3]_q \, x y^2 + y^3$, since $\binom{3}{1}_{q} = \binom{3}{2}_{q} = 1 + q + q^2$.

1. For $q = -1$ we get $1 + q + q^2 = 1$, so $(x + y)^3 = x^3 + x^2 y + x y^2 + y^3$. Here $q$ has order $2$ in characteristic $\neq 2$, and $(x + y)^2 = x^2 + y^2$ by part 2.
2. For $q$ of order $3$ we get $1 + q + q^2 = 0$, so $(x + y)^3 = x^3 + y^3$.
:::

## Words and areas

Expand $(x + y)^n$ without collecting terms. Each word $w$ with $i$ letters $x$ and $n - i$ letters $y$ appears once. A move $y x \to q x y$ lowers by one the number $\operatorname{inv}(w)$ of pairs in which a $y$ stands before an $x$. So $w = q^{\operatorname{inv}(w)} x^i y^{n-i}$. In the quantum plane over the field $\mathbb{Q}(q)$ of rational functions the $x^i y^{n-i}$ are independent, and part 1 gives
$$ \binom{n}{i}_{q} = \sum_{w} q^{\operatorname{inv}(w)} , $$ {#eq:skpl-gauss-words}
the sum over all words with $i$ letters $x$ and $n - i$ letters $y$. Draw $w$ as a path of unit steps, $x$ to the right and $y$ up. Then $\operatorname{inv}(w)$ is the number of unit boxes between the path and the path $x^i y^{n-i}$, as in @fig:skpl-lattice.

::: figure fig:skpl-lattice {fig=a18-skpl-lattice width=0.7}
The word $w = y x x y x y$ as a path, $x$ to the right and $y$ up. The $4$ shaded boxes lie between $w$ and $x^3 y^3$, and $w = q^4 x^3 y^3$.
:::

::: check chk:skpl-binomial

1. Compute $\binom{4}{1}_{q}$ from @eq:skpl-gauss-recursion, and evaluate it at $q = -1$.
2. Use @eq:skpl-gauss-words to find $\binom{3}{1}_{q}$ again.
3. For $q = i$ in $\mathbb{C}$, what is $(x + y)^4$?
:::
