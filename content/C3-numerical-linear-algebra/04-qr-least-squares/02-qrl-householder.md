---
title: Householder reflections
---

A1 defined the [[householder-reflection|Householder reflection]] $H = I - 2 v v^{\mathsf T}/(v^{\mathsf T} v)$ with the normal $v$ (@def:householder-reflection). It is symmetric and orthogonal (@prop:orth-householder), and with $v = x - \alpha e_1$ and $\alpha = \pm \lVert x \rVert_2$ it sends $x$ to $\alpha e_1$. A1 also gave Householder QR (@alg:householder-qr). This section adds the scaling of $v$, the cost, and a blocked form.

## The sign and the scaling

The first entry of $v = x - \alpha e_1$ is $x_1 - \alpha$. If $\alpha$ has the sign of $x_1$ and $x$ is close to the direction of $e_1$, this difference cancels. So $\alpha = -\operatorname{sign}(x_1) \lVert x \rVert_2$, and $v_1 = x_1 - \alpha$ is a sum of two numbers of the same sign. @fig:qrl-reflection shows the two choices.

::: figure fig:qrl-reflection {fig=c3-qrl-reflection width=0.9}
The two reflections that send $x = (3, 1)$ to the first axis. The mirror for $+\lVert x \rVert e_1$ (grey) has the normal $x - \lVert x \rVert e_1 = (3 - \sqrt{10}, 1)$, whose first entry is a difference of nearly equal numbers. The mirror for $-\lVert x \rVert e_1$ (accent) has the normal $x + \lVert x \rVert e_1 = (3 + \sqrt{10}, 1)$, formed by an addition. The dashed lines are the mirrors, and the arc of radius $\lVert x \rVert = \sqrt{10}$ joins $x$ to its two images.
:::

Only the direction of $v$ matters, so a library scales it to $v_1 = 1$. Then the vector fits below the diagonal in the place of the entries it makes zero, and only the number
$$ \beta = \frac{2}{v^{\mathsf T} v} = \frac{x_1 - \alpha}{-\alpha} $$ {#eq:qrl-beta}
is stored apart. The second form holds because $\lVert x - \alpha e_1 \rVert^{2} = 2 \alpha (\alpha - x_1)$ before the scaling by $1/(x_1 - \alpha)$. Since $\alpha$ has the sign opposite to $x_1$, $\beta = 1 + \lvert x_1 \rvert / \lVert x \rVert_2$, so $1 \le \beta \le 2$. The function `House` computes $v$, $\beta$ and $\alpha$ in this way. For $x = (3, 4)$ it returns $\alpha = -5$, $v = (1, \tfrac12)$ and $\beta = \tfrac85$.

A reflection is applied without forming it. For a vector $y$,
$$ H y = y - \beta v (v^{\mathsf T} y) , $$
an inner product and an update, $4m$ flops for vectors of length $m$. For a matrix $C$ with $p$ columns, $H C = C - \beta v (v^{\mathsf T} C)$ costs $4mp$ flops.

## Householder QR and its cost

::: algorithm alg:qrl-householder-qr (Householder QR)
1. for $k = 1, \dots, n$:
2. | $(v_k, \beta_k, \alpha_k) \leftarrow \operatorname{House}(A(k{:}m, k))$
3. | $A(k{:}m, k{+}1{:}n) \leftarrow A(k{:}m, k{+}1{:}n) - \beta_k v_k (v_k^{\mathsf T} A(k{:}m, k{+}1{:}n))$
4. | $a_{kk} \leftarrow \alpha_k$, and $A(k{+}1{:}m, k) \leftarrow$ the entries $2, \dots, m - k + 1$ of $v_k$
:::

After the loop the upper triangle of $A$ holds $R$, and the part below the diagonal holds the vectors $v_k$ without their leading 1. The matrix $Q = H_1 H_2 \cdots H_n$ is not formed: $Q^{\mathsf T} b = H_n \cdots H_1 b$ and $Q y$ apply the reflections in turn. The function `HouseholderQR` keeps the vectors in a list. @fig:qrl-householder-steps shows the entries that each reflection changes.

::: figure fig:qrl-householder-steps {fig=c3-qrl-householder-steps width=0.95}
Householder QR of a $6 \times 4$ matrix. Each panel shows the matrix after one more reflection. The entries that the reflection changed are shaded (accent), the zeros it made are open and marked 0, the zeros made earlier are open, and the entries it did not touch are grey. Reflection $k$ changes rows $k$ to 6 of columns $k$ to 4.
:::

::: proposition prop:qrl-householder-cost (Cost of Householder QR) {lean="none: a count of flops to leading order, and the book has no model of the cost of an algorithm in Lean"}
Householder QR of an $m \times n$ matrix, $m \ge n$, takes $2 m n^{2} - \tfrac{2}{3} n^{3}$ flops to leading order. Forming the first $n$ columns of $Q$ from the stored vectors takes another $2 m n^{2} - \tfrac{2}{3} n^{3}$ flops.
:::

::: proof
Step $k$ applies a reflection of length $m - k + 1$ to $n - k$ columns, at $4 (m - k + 1)$ flops per column. The vector itself costs $O(m)$ flops. Put $j = k - 1$; to leading order the sum is
$$ \sum_{j = 0}^{n - 1} 4 (m - j)(n - j) = 4 \sum_{j = 0}^{n - 1} \bigl( m n - (m + n) j + j^{2} \bigr) \approx 4 \Bigl( m n^{2} - (m + n) \frac{n^{2}}{2} + \frac{n^{3}}{3} \Bigr) = 2 m n^{2} - \frac{2}{3} n^{3} . $$
To form $Q(:, 1{:}n)$, start from the first $n$ columns of $I_m$ and apply $H_n, \dots, H_1$ in this order. When $H_k$ is applied, the columns $1, \dots, k - 1$ are still those of $I_m$ in the rows $k, \dots, m$, where they are 0, and $H_k$ does not change them. So $H_k$ acts on $n - k + 1$ columns of length $m - k + 1$, and the same sum results.
:::

For a square matrix, $R$ costs $\tfrac43 n^{3}$ flops, twice the cost of LU. Gram-Schmidt costs $2 m n^{2}$ flops for $Q$ and $R$ together. When $m \gg n$, Householder QR costs about as much for $R$ without $Q$.

## The WY form

Each reflection is a level 2 operation, with 4 flops for each entry it reads, and Chapter 3 explained why such operations run far below the peak speed (@prop:luc-blas-ratio). As for LU, the remedy is to collect $b$ reflections and apply them together as matrix products.

::: definition def:qrl-wy (WY form)
Let $Q = H_1 H_2 \cdots H_b$ be a product of Householder reflections $H_k = I - \beta_k v_k v_k^{\mathsf T}$ of order $m$. A **WY representation** of $Q$ is a pair of $m \times b$ matrices $W$ and $Y$ with $Q = I - W Y^{\mathsf T}$. The compact WY form is $Q = I - Y T Y^{\mathsf T}$ with $Y = [v_1 \; \cdots \; v_b]$ and $T$ upper triangular of order $b$.
:::

::: lean def:qrl-wy
:::

::: proposition prop:qrl-wy (The compact WY form)
Let $Y_1 = [v_1]$ and $T_1 = [\beta_1]$. For $k = 2, \dots, b$ let $Y_k = [Y_{k - 1} \; v_k]$ and
$$ T_k = \begin{pmatrix} T_{k - 1} & -\beta_k T_{k - 1} Y_{k - 1}^{\mathsf T} v_k \\ 0 & \beta_k \end{pmatrix} . $$ {#eq:qrl-wy}
Then $H_1 \cdots H_k = I - Y_k T_k Y_k^{\mathsf T}$ for every $k$. If $v_k$ has zeros in its first $k - 1$ entries and a 1 in entry $k$, as in Householder QR, then $Y_b$ is unit lower trapezoidal.
:::

::: proof
For $k = 1$, $I - Y_1 T_1 Y_1^{\mathsf T} = I - \beta_1 v_1 v_1^{\mathsf T} = H_1$. Assume the claim for $k - 1$, and write $Q_{k - 1} = I - Y T Y^{\mathsf T}$ with $Y = Y_{k - 1}$ and $T = T_{k - 1}$. Then
$$ Q_{k - 1} H_k = (I - Y T Y^{\mathsf T})(I - \beta_k v_k v_k^{\mathsf T}) = I - Y T Y^{\mathsf T} - \beta_k v_k v_k^{\mathsf T} + \beta_k Y T Y^{\mathsf T} v_k v_k^{\mathsf T} . $$
Put $z = -\beta_k T Y^{\mathsf T} v_k$. The block product
$$ \begin{pmatrix} Y & v_k \end{pmatrix} \begin{pmatrix} T & z \\ 0 & \beta_k \end{pmatrix} \begin{pmatrix} Y^{\mathsf T} \\ v_k^{\mathsf T} \end{pmatrix} = Y T Y^{\mathsf T} + Y z v_k^{\mathsf T} + \beta_k v_k v_k^{\mathsf T} $$
has $Y z v_k^{\mathsf T} = -\beta_k Y T Y^{\mathsf T} v_k v_k^{\mathsf T}$. So $I$ minus this product is $Q_{k - 1} H_k$. The zero pattern of $Y_b$ is that of its columns.
:::

::: lean prop:qrl-wy
:::

To apply $Q^{\mathsf T} = I - Y T^{\mathsf T} Y^{\mathsf T}$ to the trailing block $C$ of size $m \times p$, compute $Y^{\mathsf T} C$, then $T^{\mathsf T}$ times the result, then $C - Y(\cdot)$. These are three matrix products with about $4 m b p$ flops, the count of $b$ separate reflections. Blocked QR in LAPACK factors a panel of $b$ columns, builds $T$ by @eq:qrl-wy, and updates the rest by these products. For $b = 4$ reflections of order 12, $Y$ and $T$ hold $38 + 10 = 48$ numbers in place of the 144 entries of $Q$.

For a random $12 \times 4$ matrix the test `TestWY` finds $I - Y T Y^{\mathsf T}$ within $1.5 \cdot 10^{-16}$ of $Q$.

::: check chk:qrl-householder
1. Compute $v$, $\beta$ and $\alpha$ of `House` for $x = (-3, 4)$.
2. Why is $1 \le \beta \le 2$?
3. How many flops does Householder QR of a $1000 \times 1000$ matrix take, and how many does LU take?
:::
