---
title: The approximation constant
---

By Hurwitz's theorem each irrational $\xi$ has infinitely many fractions with $\lvert\xi - p/q\rvert < \frac{1}{\sqrt5\,q^2}$ (@prop:cfr-hurwitz). For many numbers a larger constant is possible. The best one is a limit, and the partial quotients give it.

Recall that $\lVert x\rVert$ is the distance from $x$ to the nearest integer. For $q \geq 1$ the best numerator gives $\lvert\xi - p/q\rvert = \lVert q\xi\rVert/q$, so $q\lVert q\xi\rVert$ is the size of the error in units of $1/q^2$.

::: definition def:dcfr-constant (Approximation constant)
The approximation constant of a real number $\xi$ is $k(\xi) = \liminf_{q \to \infty} q\lVert q\xi\rVert$.
:::

If $\xi$ is rational, then $k(\xi) = 0$, because $\lVert q\xi\rVert = 0$ for every multiple $q$ of the denominator. For irrational $\xi$ and each $c > k(\xi)$ there are infinitely many $q$ with $\lVert q\xi\rVert < c/q$. For $c < k(\xi)$ there are finitely many. So $1/k(\xi)$ is the best constant in place of $\sqrt5$. @fig:dcfr-constant shows two examples.

::: figure fig:dcfr-constant {fig=t8-dcfr-constant width=0.95}
The numbers $q\lVert q\xi\rVert$ for $\xi = \frac{1+\sqrt5}{2}$ (left) and $\xi = \sqrt2$ (right). The dark points belong to the denominators of the convergents. They approach the dashed lines $1/\sqrt5 = 0.447\ldots$ and $1/\sqrt8 = 0.353\ldots$.
:::

In the figure the smallest values belong to convergents. We prove this first.

::: proposition prop:dcfr-constant (The constant from the partial quotients) {lean="none: Mathlib has no approximation constant"}
Let $\xi$ be irrational with the convergents $p_n/q_n$ and the complete quotients $x_n$. Then
$$ \frac{1}{k(\xi)} = \limsup_{n\to\infty}\Bigl(x_{n+1} + \frac{q_{n-1}}{q_n}\Bigr) = \limsup_{n\to\infty}\bigl([a_{n+1}; a_{n+2}, \dots] + [0; a_n, a_{n-1}, \dots, a_1]\bigr), $$
where $1/0$ means $\infty$.
:::

::: proof
The lower limit runs over all $q$. We first show that the denominators $q_n$ are enough. Let $n \geq 1$ and $q_n \leq q < q_{n+1}$, and let $p$ be the integer nearest to $q\xi$.

If $p/q \neq p_n/q_n$, then $\lvert q\xi - p\rvert > \lvert q_n\xi - p_n\rvert$ by @thm:cfr-best-approximation. If $p/q = p_n/q_n$, then $q = jq_n$ and $p = jp_n$ with $j \geq 1$, so $\lvert q\xi - p\rvert \geq \lvert q_n\xi - p_n\rvert$. In both cases $q\lVert q\xi\rVert \geq q_n\lvert q_n\xi - p_n\rvert \geq q_n\lVert q_n\xi\rVert$. So the lower limit over all $q$ is the lower limit over the $q_n$. By @thm:cfr-error $\lvert q_n\xi - p_n\rvert < 1/q_{n+1} \leq 1/2$ for $n \geq 1$. So $p_n$ is the nearest integer to $q_n\xi$, and the exact error of the same theorem gives
$$ q_n\lVert q_n\xi\rVert = \frac{q_n}{x_{n+1}q_n + q_{n-1}} = \frac{1}{x_{n+1} + q_{n-1}/q_n} . $$ {#eq:dcfr-local}
The lower limit of these numbers is $1$ over the upper limit of the denominators. Finally $q_n/q_{n-1} = [a_n; a_{n-1}, \dots, a_1]$ (@exr:cfr-reverse).
:::

From the place $n + 1$ the first summand reads the list of partial quotients forward, and the second reads it backward.

::: corollary cor:dcfr-bounded (Bounded partial quotients) {lean="none: Mathlib has no approximation constant"}
Let $\xi$ be irrational and $A = \limsup a_n$. Then $A \leq 1/k(\xi) \leq A + 2$. So $k(\xi) > 0$ if and only if the partial quotients of $\xi$ are bounded.
:::

::: proof
We have $a_{n+1} < x_{n+1} < a_{n+1} + 1$ and $0 \leq q_{n-1}/q_n \leq 1$. Take the upper limits in @prop:dcfr-constant.
:::

::: corollary cor:dcfr-same-constant (Equivalent numbers) {lean="none: Mathlib has no approximation constant"}
Equivalent irrational numbers have the same approximation constant.
:::

::: proof
By @thm:dcfr-serret the partial quotients $a_i$ of $\xi$ and $b_i$ of $\eta$ satisfy $a_{m+i} = b_{k+i}$ for all $i \geq 0$, with fixed $m, k \geq 1$. Compare the sums in @prop:dcfr-constant at the places $m + i$ and $k + i$. The first summands are equal. The second summands are two numbers $[0; c_1, c_2, \dots]$ that share the first $i$ entries. Let $p_j/q_j$ be the convergents of the shared part $[0; c_1, \dots, c_i]$. Each of the two numbers is $\frac{p_it + p_{i-1}}{q_it + q_{i-1}}$ for some $t \in [1, \infty]$ (@thm:cfr-recurrence). So both lie between $\frac{p_i + p_{i-1}}{q_i + q_{i-1}}$ and $\frac{p_i}{q_i}$, and by @prop:cfr-determinant they differ by at most $\frac1{q_i(q_i + q_{i-1})}$. This tends to $0$ when $i \to \infty$, because $q_i$ is at least the Fibonacci number $F_{i+1}$. So the upper limits agree.
:::

## Quadratic numbers

The expansion of a quadratic irrational is periodic (@thm:cfr-lagrange-periodic). Then the upper limit runs over finitely many limits, one for each place in the period.

::: proposition prop:dcfr-period (The constant of a periodic expansion) {lean="none: Mathlib has no periodic continued fractions"}
Let the partial quotients of $\xi$ have the period $c_1, \dots, c_l$ from some place on. For $1 \leq i \leq l$ let $M_i$ be the product of the matrices with rows $(c, 1)$ and $(1, 0)$, for $c = c_i, c_{i+1}, \dots, c_l, c_1, \dots, c_{i-1}$. All $M_i$ have the same trace $t$. Let $s_i$ be the lower left entry of $M_i$, and put $D = t^2 - 4(-1)^l$. Then $1/k(\xi) = \sqrt D/\min(s_1, \dots, s_l)$.
:::

::: proof
By @cor:dcfr-same-constant we may suppose that the expansion of $\xi$ is purely periodic. Let $z_i = [\overline{c_i; c_{i+1}, \dots, c_{i-1}}]$, and let $z_i'$ be its conjugate. In @prop:dcfr-constant let $n + 1$ run through the places where the period is at $c_i$. Then $x_{n+1} = z_i$, and $[0; a_n, \dots, a_1]$ tends to the number whose expansion is $0$ followed by the reversed period. By Galois's theorem (@prop:cfr-galois) this number is $-z_i'$. So $1/k(\xi)$ is the largest of the numbers $z_i - z_i'$.

Let $M_i$ have the rows $(p, p')$ and $(s, s')$. Then $z_i = \frac{pz_i + p'}{sz_i + s'}$ by @eq:dcfr-matrix, so $z_i$ and $z_i'$ are the roots of $sX^2 + (s' - p)X - p' = 0$. The discriminant is $(s'-p)^2 + 4p's = (p + s')^2 - 4(ps' - p's) = D$, so $z_i - z_i' = \sqrt D/s$. The matrices $M_i$ are conjugate to each other, because $M_{i+1} = C^{-1}M_iC$ with the matrix $C$ of $c_i$. So they have the same trace, and the largest difference belongs to the smallest $s$.
:::

::: example ex:dcfr-constants (Four constants)
For the period $1$ the matrix has $t = 1$ and $s = 1$, so $D = 5$ and $1/k = \sqrt5$. This is the golden ratio $\varphi$. For the period $2$ we get $t = 2$, $s = 1$ and $1/k = \sqrt8$. So $k(\sqrt2) = 1/\sqrt8$, and $\frac{3+\sqrt2}{7}$ has the same constant.

For the period $2, 1$ the two products have the rows $(3, 2), (1, 1)$ and $(3, 1), (2, 1)$. So $t = 4$, $D = 12$, the smallest $s$ is $1$, and $1/k = \sqrt{12}$. For the period $2, 2, 1, 1$ we have $t = 15$ and $D = 221$, and the lower left entries are $5, 5, 7, 7$. So $1/k = \sqrt{221}/5 = 2.9732\ldots$.
:::

::: check chk:dcfr-constant
1. Compute $k(\xi)$ for $\xi = [0; 5, 1, 1, 1, \dots]$.
2. The partial quotients of $\xi$ are $1$, except $a_{10} = 100$. What is $k(\xi)$?
3. Why is $k(\xi) = 0$ for the number $e = [2; 1, 2, 1, 1, 4, 1, 1, 6, \dots]$?
:::
