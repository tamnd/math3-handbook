---
title: Peterson, Gorenstein and Zierler
---

For $1 \le \nu \le t$ let $H_\nu$ be the $\nu \times \nu$ matrix with the entry $S_{i+j-1}$ in row $i$ and column $j$. A matrix whose entries depend only on $i + j$ is a Hankel matrix. The recurrence @eq:bwd-recurrence is linear in the unknowns $\Lambda_1, \dots, \Lambda_w$. Its first $w$ equations are
$$ H_w \, (\Lambda_w, \dots, \Lambda_1)^{\mathsf T} = -(S_{w+1}, \dots, S_{2w})^{\mathsf T} . $$ {#eq:bwd-pgz}
We do not know $w$, but the matrices tell us.

::: theorem thm:bwd-pgz (The number of errors) {lean="none: needs the factorization of the Hankel matrix of the syndromes by Vandermonde matrices; the proof is long"}
Let $w \le t$. If $w \ge 1$, then $H_w$ is invertible. For $w < \nu \le t$ the matrix $H_\nu$ is singular.
:::

::: proof
Let $V_\nu$ be the $\nu \times w$ matrix with the entry $X_l^{i-1}$ in row $i$ and column $l$, and let $D$ be the diagonal matrix with the entries $Y_1 X_1, \dots, Y_w X_w$. Then
$$ H_\nu = V_\nu D V_\nu^{\mathsf T} , $$ {#eq:bwd-hankel}
since the entry in row $i$ and column $j$ on the right is $\sum_l X_l^{i-1} \, Y_l X_l \, X_l^{j-1} = S_{i+j-1}$. The rank of a product is at most the rank of $D$, which is $w$. So $H_\nu$ is singular for $\nu > w$. For $\nu = w$ the matrix $V_w$ is a square Vandermonde matrix with distinct $X_l$, so it is invertible (@prop:rsb-vandermonde). The entries of $D$ are not 0. So $H_w$ is a product of invertible matrices.
:::

For $w = 0$ all $H_\nu$ are 0. @fig:bwd-hankel shows the factorization.

::: figure fig:bwd-hankel {fig=d5-bwd-hankel width=1}
The factorization $H_3 = V_3 D V_3^{\mathsf T}$ for a word of $\operatorname{RS}_{16}[15, 9]$ with $t = 3$ and two errors. A number $e$ stands for $\alpha^e$, and an empty cell is 0. The middle matrix has size 2, so $H_3$ is singular. The shaded block is $H_2$, and it is invertible.
:::

::: algorithm alg:bwd-pgz (Locator by Peterson, Gorenstein and Zierler)
1. input: syndromes $S_1, \dots, S_{2t}$
2. for $\nu = t, t - 1, \dots, 1$:
3. | if $H_\nu$ is invertible: solve @eq:bwd-pgz with $w = \nu$, and output $\Lambda = 1 + \Lambda_1 x + \dots + \Lambda_\nu x^\nu$
4. output $\Lambda = 1$
:::

By the theorem, the first invertible $H_\nu$ has $\nu = w$, and then @eq:bwd-pgz has only one solution. One elimination takes $O(t^3)$ operations, and there are at most $t$ of them.

In @ex:bwd-key we have $H_2 = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ with determinant 1. The equations $\Lambda_2 + \Lambda_1 = -2$ and $\Lambda_2 + 2\Lambda_1 = -2$ give $\Lambda_1 = 0$ and $\Lambda_2 = 5$, as before.

## From the locator to the word

The decoders of Sections 8.4 to 8.6 end with the same three steps. Find the zeros of $\Lambda$ by Chien search (@alg:ffc-roots). Compute $\Omega$ as $\Lambda S$ modulo $x^{2t}$. Then compute the error values from the [[formal-derivative|formal derivative]] $\Lambda'$.

::: theorem thm:bwd-forney (Forney's formula)
Let $w \ge 1$. For $1 \le l \le w$,
$$ Y_l = - \frac{\Omega(X_l^{-1})}{\Lambda'(X_l^{-1})} . $$ {#eq:bwd-forney}
:::

::: proof
The product rule (@prop:sepn-derivative-rules) gives $\Lambda' = -\sum_r X_r \prod_{m \ne r} (1 - X_m x)$. At $x = X_l^{-1}$ only the term with $r = l$ is left, so $\Lambda'(X_l^{-1}) = -X_l \prod_{m \ne l} (1 - X_m X_l^{-1})$. This is not 0, and the quotient of @eq:bwd-omega-value by it is $-Y_l$.
:::

::: lean thm:bwd-forney
:::

A common constant factor of $\Lambda$ and $\Omega$ does not matter. In @ex:bwd-key we have $\Lambda' = 10x = 3x$. For $X_1 = 3$ the inverse is 5, and $Y_1 = -\Omega(5)/\Lambda'(5) = -6/1 = 1$. For $X_2 = 4$ the inverse is 2, and $Y_2 = -3/6 = 3$.

::: algorithm alg:bwd-forney (Correction by Chien search and Forney's formula)
1. input: $y$ and polynomials $\Lambda$, $\Omega$, right up to a common constant factor
2. if $\Lambda(0) = 0$ or $\deg \Lambda > t$: report a failure
3. for $i = 0, \dots, n - 1$: if $\Lambda(\alpha^{-i}) = 0$, subtract $-\Omega(\alpha^{-i})/\Lambda'(\alpha^{-i})$ from $y_i$
4. if fewer than $\deg \Lambda$ zeros were found, or if some $\Lambda'(\alpha^{-i})$ was 0: report a failure
5. compute the $n - k$ syndromes of the new word; if one is not 0, report a failure
6. output the new word
:::

::: lean alg:bwd-forney
:::

The new word differs from $y$ in at most $\deg \Lambda \le t$ positions. So a word that passes the step 5 is the codeword at distance at most $t$.

::: check chk:bwd-pgz
1. Let $w \le t$ and let $H_t$ be invertible. How many errors are there?
2. Over $\mathbb{F}_7$ with $t = 2$ the syndromes are $1, 2, 4, 1$. Assume $w \le 2$. Find $w$, $\Lambda$ and the error.
3. Why is $\Lambda'(X_l^{-1}) \ne 0$, in terms of multiple roots?
:::
