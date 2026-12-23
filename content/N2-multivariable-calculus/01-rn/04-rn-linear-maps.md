---
title: Linear maps and their norm
---

In N1 the derivative of $f$ at $a$ is a number $f'(a)$, and the tangent line changes by $f'(a) h$ when $x$ changes by $h$. Chapter 4 shows that for a function from $\mathbb{R}^n$ to $\mathbb{R}^m$ the derivative is a linear map. To bound errors we then need the size of a linear map: how much can it stretch a vector? This section gives this size and bounds it by the entries of the matrix.

By A1, each linear map $T \colon \mathbb{R}^n \to \mathbb{R}^m$ is multiplication by an $m \times n$ matrix $A$, whose column $j$ is $T(\mathbf{e}_j)$ (@thm:matrix-of-map). We often use the same letter for the map and its matrix, and write $A\mathbf{x}$ for $T(\mathbf{x})$.

Look at the shear $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$. It maps $\mathbf{e}_1$ to $(1, 0)$, of length 1, and $\mathbf{e}_2$ to $(1, 1)$, of length $\sqrt 2 \approx 1.414$. The unit vector $(1, 1)/\sqrt 2$ goes to $(2, 1)/\sqrt 2$, of length $\sqrt{5/2} \approx 1.581$. Some unit vectors are stretched more than others, and the largest factor is the size we want. First we show that the factors are bounded.

::: proposition prop:operator-norm-bound (Bounds from the entries)
Let $A = (a_{ij})$ be an $m \times n$ matrix. For each $\mathbf{x}$ in $\mathbb{R}^n$,
$$ \lVert A\mathbf{x} \rVert \le \Big( \sum_{i=1}^{m} \sum_{j=1}^{n} a_{ij}^2 \Big)^{1/2} \lVert \mathbf{x} \rVert , $$ {#eq:rn-frobenius-bound}
and for each $i$ and $j$ there is a unit vector $\mathbf{x}$ with $\lVert A\mathbf{x} \rVert \ge |a_{ij}|$.
:::

::: proof
Let $\mathbf{r}_i$ be row $i$ of $A$. Coordinate $i$ of $A\mathbf{x}$ is $\mathbf{r}_i \cdot \mathbf{x}$, and by the Cauchy-Schwarz inequality $(\mathbf{r}_i \cdot \mathbf{x})^2 \le \lVert \mathbf{r}_i \rVert^2 \lVert \mathbf{x} \rVert^2$. Adding over $i$ gives
$$ \lVert A\mathbf{x} \rVert^2 \le \big( \lVert \mathbf{r}_1 \rVert^2 + \dots + \lVert \mathbf{r}_m \rVert^2 \big) \lVert \mathbf{x} \rVert^2 , $$
and the sum in brackets is the sum of all $a_{ij}^2$. For the second claim take $\mathbf{x} = \mathbf{e}_j$. Then $A\mathbf{e}_j$ is column $j$ of $A$, and its norm is at least the size $|a_{ij}|$ of its coordinate $i$ by @eq:rn-coordinate-bound.
:::

::: lean prop:operator-norm-bound
:::

The number in brackets in @eq:rn-frobenius-bound is the Frobenius norm $\lVert A \rVert_F$ of A1 (@def:frobenius-norm). So the set of the numbers $\lVert A\mathbf{x} \rVert$ with $\lVert \mathbf{x} \rVert \le 1$ is bounded above by $\lVert A \rVert_F$, and it has a supremum by the completeness of $\mathbb{R}$.

::: definition def:operator-norm (Operator norm)
The **operator norm** of a linear map $T \colon \mathbb{R}^n \to \mathbb{R}^m$ is the number
$$ \lVert T \rVert = \sup \{ \lVert T\mathbf{x} \rVert : \mathbf{x} \in \mathbb{R}^n, \ \lVert \mathbf{x} \rVert \le 1 \} . $$
The operator norm of a matrix is the operator norm of its map.
:::

::: lean def:operator-norm
:::

For each $\mathbf{x} \ne \mathbf{0}$ the vector $\mathbf{x} / \lVert \mathbf{x} \rVert$ has norm 1, so $\lVert T\mathbf{x} \rVert / \lVert \mathbf{x} \rVert \le \lVert T \rVert$. This gives the inequality that we use most:
$$ \lVert T\mathbf{x} \rVert \le \lVert T \rVert \, \lVert \mathbf{x} \rVert \quad \text{for all } \mathbf{x} \text{ in } \mathbb{R}^n . $$ {#eq:rn-operator-inequality}
Conversely, if $\lVert T\mathbf{x} \rVert \le M \lVert \mathbf{x} \rVert$ for all $\mathbf{x}$, then each number in the set of the definition is at most $M$, and $\lVert T \rVert \le M$. So $\lVert T \rVert$ is the smallest number $M$ that makes @eq:rn-operator-inequality true. By @prop:operator-norm-bound,
$$ \max_{i, j} |a_{ij}| \le \lVert A \rVert \le \lVert A \rVert_F . $$ {#eq:rn-entry-bounds}

A1 defined the same number with a maximum in place of the supremum: it is the spectral norm (@def:spectral-norm), and by @thm:norm-sigma it is the largest singular value $\sigma_1$ of $A$. The two definitions agree, because A1 shows that the largest factor $\sigma_1$ is reached at a unit vector. For our needs the bounds @eq:rn-entry-bounds are often enough, and they need no singular values.

::: example ex:rn-shear-norm (The norm of the shear)
For the shear $S$ above, $S^{\mathsf T} S = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ has the eigenvalues $(3 \pm \sqrt 5)/2$. So $\lVert S \rVert = \sigma_1 = \sqrt{(3 + \sqrt 5)/2} = (1 + \sqrt 5)/2 \approx 1.618$, the golden ratio; you can check that $\big((1 + \sqrt 5)/2\big)^2 = (3 + \sqrt 5)/2$. The bounds @eq:rn-entry-bounds give $1 \le \lVert S \rVert \le \sqrt 3 \approx 1.732$. @fig:rn-operator-norm shows the image of the unit circle, an ellipse whose longest radius is $\lVert S \rVert$.
:::

::: figure fig:rn-operator-norm {fig=n2-operator-norm width=0.8}
The shear $S$ maps the unit circle (a) to an ellipse (b). The unit vector $\mathbf{u}$ goes to the longest radius $S\mathbf{u}$ of the ellipse, whose length is the operator norm $\lVert S \rVert = (1 + \sqrt 5)/2 \approx 1.618$. The shortest radius has the length $1/\lVert S \rVert \approx 0.618$, since $\det S = 1$.
:::

::: proposition prop:rn-operator-norm-rules (Rules of the operator norm)
Let $S$ and $T$ be linear maps from $\mathbb{R}^n$ to $\mathbb{R}^m$, let $R$ be a linear map from $\mathbb{R}^m$ to $\mathbb{R}^p$, and let $c$ be a number. Then:

1. $\lVert T \rVert \ge 0$, and $\lVert T \rVert = 0$ only when $T = 0$;
2. $\lVert cT \rVert = |c| \, \lVert T \rVert$;
3. $\lVert S + T \rVert \le \lVert S \rVert + \lVert T \rVert$;
4. $\lVert R \circ T \rVert \le \lVert R \rVert \, \lVert T \rVert$.
:::

::: proof
If $\lVert T \rVert = 0$, then $T\mathbf{x} = \mathbf{0}$ for each $\mathbf{x}$ by @eq:rn-operator-inequality, so $T = 0$. Part 2 holds because $\lVert cT\mathbf{x} \rVert = |c| \, \lVert T\mathbf{x} \rVert$ for each $\mathbf{x}$. For part 3, $\lVert (S + T)\mathbf{x} \rVert \le \lVert S\mathbf{x} \rVert + \lVert T\mathbf{x} \rVert \le (\lVert S \rVert + \lVert T \rVert) \lVert \mathbf{x} \rVert$, and the converse remark after @eq:rn-operator-inequality gives the claim. For part 4, apply @eq:rn-operator-inequality twice: $\lVert R(T\mathbf{x}) \rVert \le \lVert R \rVert \, \lVert T\mathbf{x} \rVert \le \lVert R \rVert \, \lVert T \rVert \, \lVert \mathbf{x} \rVert$.
:::

::: lean prop:rn-operator-norm-rules
:::

Parts 1 to 3 say that the operator norm is a norm on the $m \times n$ matrices, which form the space $\mathbb{R}^{mn}$. By @thm:norms-equivalent it is equivalent to each other norm there, and @eq:rn-entry-bounds gives the constants for the max norm of the entries and for the Frobenius norm. Part 4 has no analogue for most norms of $\mathbb{R}^{mn}$, and it is the reason to prefer the operator norm: Chapter 5 uses it to bound the derivative of a composition.

## Linear maps are continuous

::: proposition prop:linear-maps-continuous (Linear maps are continuous)
Let $T \colon \mathbb{R}^n \to \mathbb{R}^m$ be linear. Then
$$ \lVert T\mathbf{x} - T\mathbf{y} \rVert \le \lVert T \rVert \, \lVert \mathbf{x} - \mathbf{y} \rVert \quad \text{for all } \mathbf{x}, \mathbf{y} \text{ in } \mathbb{R}^n . $$
In particular, if $\lVert \mathbf{x}_k - \mathbf{a} \rVert \to 0$, then $\lVert T\mathbf{x}_k - T\mathbf{a} \rVert \to 0$.
:::

::: proof
By linearity $T\mathbf{x} - T\mathbf{y} = T(\mathbf{x} - \mathbf{y})$, and @eq:rn-operator-inequality bounds its norm. The second claim follows by the squeeze theorem (@thm:squeeze).
:::

::: lean prop:linear-maps-continuous
:::

A function with $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ for a fixed $L$ is called [Lipschitz]{.idx}, with the constant $L$. So each linear map is Lipschitz, with the constant $\lVert T \rVert$. In the language of Chapter 2 it is continuous, even uniformly: for each $\varepsilon > 0$ the number $\delta = \varepsilon / \lVert T \rVert$ works at all points at once, when $T \ne 0$. On spaces of infinite dimension a linear map can fail to be continuous, and this is one more place where the finite dimension of $\mathbb{R}^n$ helps us.

::: pitfall
The largest entry is not the operator norm. For the $n \times n$ matrix $J$ with all entries 1, the largest entry is 1, but $J(1, \dots, 1) = (n, \dots, n)$, so $\lVert J \rVert \ge \lVert (n, \dots, n) \rVert / \lVert (1, \dots, 1) \rVert = n$. The Frobenius norm is also $n$ here, so $\lVert J \rVert = n$. A matrix with small entries can stretch a vector by a large factor when it has many entries.
:::

::: check chk:rn-linear-maps
1. Compute $\lVert A \rVert$ for $A = \begin{bmatrix} 3 & 0 \\ 0 & -5 \end{bmatrix}$ and for a rotation of the plane.
2. Bound $\lVert A \rVert$ above and below with @eq:rn-entry-bounds for $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$, and compare with $\lVert A \rVert = 3$.
3. Let $\lVert T \rVert = 2$. Bound $\lVert T\mathbf{x} - T\mathbf{y} \rVert$ when $\lVert \mathbf{x} - \mathbf{y} \rVert \le 0.01$.
:::
