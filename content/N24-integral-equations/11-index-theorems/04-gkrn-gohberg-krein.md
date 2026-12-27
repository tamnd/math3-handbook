---
title: The theorem of Gohberg and Krein
---

We now find the index of $T(a)$ for each continuous symbol. The answer uses only the curve $a(\mathbb{T})$. The operator is a Fredholm operator if the curve does not meet 0, and the index counts the turns around 0.

## The theorem

::: theorem thm:gkrn-gohberg-krein (Index theorem of Gohberg and Krein) {lean="none: the library has no Toeplitz operators on the Hardy space"}
Let $a \in C(\mathbb{T})$, and let $K$ be a compact operator on $H^2$.

1. $T(a) + K$ is a Fredholm operator if and only if $a$ has no zero on $\mathbb{T}$.
2. If $a$ has no zero on $\mathbb{T}$, then
$$ \operatorname{ind}(T(a) + K) = - \operatorname{wind} a . $$ {#eq:gkrn-gohberg-krein}
:::

The plan of the proof has four lines.

- Compact operators change neither the Fredholm property nor the index, so we can take $K = 0$.
- If $a$ has no zero, then $T(\frac1a)$ is an inverse of $T(a)$ up to compact operators.
- If $T(a)$ is a Fredholm operator, the shifted test functions of @lem:gkrn-translates give a positive lower bound for $|a|$.
- The symbol $a = z^\kappa e^b$ is joined to $z^\kappa$ by the path $z^\kappa e^{sb}$. So the index is that of a power of the shift.

::: proof
By @thm:fred-index-stable we may assume $K = 0$.

*Step 1. No zero gives a Fredholm operator.* Let $a$ have no zero on $\mathbb{T}$. Then $c = \frac1a$ is continuous. By @prop:gkrn-semicommutator the operators $I - T(c) T(a) = T(ca) - T(c) T(a)$ and $I - T(a) T(c)$ are compact. So $T(a)$ is a Fredholm operator by @thm:gkrn-atkinson.

*Step 2. A Fredholm operator has a symbol without zeros.* Let $T(a)$ be a Fredholm operator. By @thm:gkrn-atkinson there are $B \in B(H^2)$ and a compact operator $L$ with $B T(a) = I + L$. Let $q$ be a trigonometric polynomial. For large $n$ the function $q_n = z^n q$ is in $H^2$, and
$$ \lVert q \rVert_2 = \lVert q_n \rVert_2 \le \lVert B \rVert \, \lVert T(a) q_n \rVert_2 + \lVert L q_n \rVert_2 . $$ {#eq:gkrn-lower-bound}
Let $n \to \infty$. By @lem:gkrn-translates the right side tends to $\lVert B \rVert \, \lVert aq \rVert_2$. So $\lVert aq \rVert_2 \ge \lVert B \rVert^{-1} \lVert q \rVert_2$ for each $q$. By part 2 of @lem:tplz-multiplication $|a| \ge \lVert B \rVert^{-1}$ almost everywhere, and since $a$ is continuous, this holds at each point.

*Step 3. The index.* Let $a$ have no zero, and let $\kappa = \operatorname{wind} a$. The function $z^{-\kappa} a$ has the winding number 0 (@prop:rhpr-index, part 1). By part 5 of the same proposition there is a continuous function $b$ on $\mathbb{T}$ with
$$ a = z^\kappa e^b . $$ {#eq:gkrn-power-times-exponential}
Let $a_s = z^\kappa e^{sb}$ for $0 \le s \le 1$. The functions $a_s$ have no zeros, so each $T(a_s)$ is a Fredholm operator by Step 1. Moreover
$$ \lVert T(a_s) - T(a_t) \rVert \le \lVert e^{sb} - e^{tb} \rVert_\infty \longrightarrow 0 \qquad (s \to t) . $$
So the index does not change along the path (@cor:gkrn-calkin, part 3), and $\operatorname{ind} T(a) = \operatorname{ind} T(z^\kappa)$. For $\kappa \ge 0$ we have $T(z^\kappa) = T(z)^\kappa$. The index of the right shift is $-1$ (@prop:fred-shift-index), so this power has the index $-\kappa$ (@prop:fred-index-product). For $\kappa < 0$ we have $T(z^\kappa) = T(z^{-1})^{|\kappa|}$. The left shift has the index 1, and the index is $|\kappa| = -\kappa$.
:::

This is the **Gohberg-Krein index theorem** for Toeplitz operators. The left side of @eq:gkrn-gohberg-krein is a statement about an equation: the free constants minus the conditions. The right side needs only a drawing of the curve. The formula also explains the table of @ex:gkrn-opening, where the symbol is $a - \lambda$. For the symbol of that example, @fig:gkrn-homotopy shows the path of the proof.

::: figure fig:gkrn-homotopy {fig=n24-gkrn-homotopy width=0.62}
The path of Step 3 for $a(z) = z^2 + \frac12 z = z^2 \big( 1 + \frac{1}{2z} \big)$. The curves belong to $a_s(z) = z^2 \big( 1 + \frac{1}{2z} \big)^s$ for $s = 1$, $s = \frac12$ and $s = 0$. The last one is the circle, run twice. No curve of the path meets 0, so the number of turns and the index stay the same.
:::

::: example ex:gkrn-two-symbols (Two symbols with one zero)
The function $a(z) = z - \frac12$ has its zero in the disc. The curve is a circle around $-\frac12$ with the radius 1, and it goes once around 0. So $\operatorname{ind} T(a) = -1$. By @eq:gkrn-opening-kernel the adjoint operator has the null vector $\sum_j 2^{-j} z^j$. So $T(a) f = g$ has a solution exactly when
$$ \sum_{j \ge 0} 2^{-j} g_j = 0 , $$
that is, when $g(\frac12) = 0$. Then $f = \frac{g}{z - 1/2}$.

The function $a(z) = 1 - \frac z2$ has its zero at 2. The curve is a circle around 1 with the radius $\frac12$, and it does not go around 0. The index is 0. Here $T(a)$ is invertible, and the inverse is $T\big( \frac{1}{1 - z/2} \big)$ by @prop:tplz-product, because both symbols are in $H^\infty$.
:::

## Consequences

For $T(a) + K$ the dimension of the null space and the codimension of the range also depend on $K$. Only their difference is fixed by the curve. For $K = 0$ the curve gives both numbers, as @sec:gkrn-spectrum shows. Three consequences are used often.

1. *A small change of the symbol keeps the index.* If $b$ is continuous and $|b - a| < |a|$ on $\mathbb{T}$, then $\operatorname{wind} b = \operatorname{wind} a$ (@prop:rhpr-index, part 2).
2. *Products.* For continuous $a$ and $b$ without zeros the index of $T(a) T(b)$ is $-\operatorname{wind} a - \operatorname{wind} b$. This is also the index of $T(ab)$, in agreement with @prop:gkrn-semicommutator.
3. *Each integer occurs.* The operators $T(z^\kappa)$, $\kappa \in \mathbb{Z}$, have all integers as their indices. If $a$ and $b$ are continuous without zeros and $\operatorname{ind} T(a) = \operatorname{ind} T(b)$, then $\frac ba = e^h$ with a continuous $h$, and $a e^{sh}$ joins $a$ to $b$. So the index tells us exactly when $T(a)$ and $T(b)$ can be joined by Fredholm operators with continuous symbols.

::: algorithm alg:gkrn-index (Index of a Toeplitz operator)
Input: a continuous function $a$ on $\mathbb{T}$. Output: the index of $T(a)$, or the statement that $T(a)$ is not a Fredholm operator.

1. Compute $m = \min |a|$. If $m = 0$, stop: $T(a)$ is not a Fredholm operator.
2. Choose points $z_0, z_1, \dots, z_N = z_0$ around the circle, so close that $|a(z) - a(z_{j-1})| < m$ on the arc from $z_{j-1}$ to $z_j$.
3. Add the angles of $\frac{a(z_j)}{a(z_{j-1})}$, each one between $-\frac\pi2$ and $\frac\pi2$. Divide the sum by $2\pi$, and change the sign.
:::

The steps are those of @alg:rhpr-index with a minus sign at the end. The function `Toeplitz` of `examples/N24/index` does it. Its input is the symbol as a program function and the number of points.

::: pitfall pit:gkrn-direction (The direction of the curve)
The number of turns has a sign. The symbols $z$ and $z^{-1}$ have the same curve, the unit circle, but it is run in opposite directions. The operator $T(z)$ is injective with one condition, and $T(z^{-1})$ is onto with one null vector. A picture of the curve without an arrow gives only the absolute value of the index.
:::

::: check chk:gkrn-gohberg-krein
1. Find the index of $T(a)$ for $a(z) = 3z + z^{-1}$ and for $a(z) = z + 3z^{-1}$.
2. For which numbers $\lambda$ is $T(z + z^{-1}) - \lambda$ a Fredholm operator? What is its index?
3. In Step 2 of the proof we used only that $B T(a) - I$ is compact. Which operators $T(a)$, $a$ continuous, have such a $B$?
:::
