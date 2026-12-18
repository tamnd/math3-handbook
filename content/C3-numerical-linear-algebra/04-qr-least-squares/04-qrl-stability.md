---
title: Householder QR is backward stable
---

A2 stated that Householder QR is backward stable (@prop:nla-householder-stable) and left the proof to this volume. The proof has three steps, each a lemma: the computed reflection is close to an exact one, one computed reflection applied to a vector is an exact reflection of a nearby vector, and errors of a sequence of reflections add up. We follow [@higham2002], Chapter 19.

## Constants that we do not track

The constants in these bounds depend on details such as the way the norm is computed. They do not matter for the conclusion, so we hide them. For an integer $k$ let
$$ \tilde{\gamma}_k = \frac{c k u}{1 - c k u} , $$ {#eq:qrl-gamma-tilde}
where $c$ is a small integer constant whose value we do not state, and which may change from one line to the next. The rules of @lem:bks-gamma-rules hold for $\tilde{\gamma}_k$ as for $\gamma_k$, with $c$ enlarged where needed. In particular $(1 + \tilde{\gamma}_k)(1 + \tilde{\gamma}_j) \le 1 + \tilde{\gamma}_{k + j}$ and $j \tilde{\gamma}_k \le \tilde{\gamma}_{jk}$. Throughout, the reflection for a vector $x \in \mathbb{R}^m$ is $P = I - \beta v v^{\mathsf T}$ with $v = x - \alpha e_1$, $\alpha = -\operatorname{sign}(x_1) \lVert x \rVert_2$ and $\beta = 2/(v^{\mathsf T} v)$. Scaling $v$ to $v_1 = 1$, as `House` does, adds one rounding to each entry and changes nothing below.

## One reflection

::: lemma lem:qrl-house-computed (The computed reflection)
Let $\hat{v}$ and $\hat{\beta}$ be the vector and the number computed for $x \in \mathbb{R}^m$ under @eq:bks-model. Then $\hat{v} = v + \Delta v$ with $\lvert \Delta v \rvert \le \tilde{\gamma}_m \lvert v \rvert$ entry by entry, and $\hat{\beta} = \beta (1 + \tilde{\theta}_m)$ with $\lvert \tilde{\theta}_m \rvert \le \tilde{\gamma}_m$.
:::

::: proof
The entries $v_i = x_i$ for $i \ge 2$ are exact. The norm $\lVert x \rVert_2$ is a sum of $m$ squares followed by a square root, so by @lem:bks-gamma-rules it is computed with relative error at most $\gamma_{m + 2}$. Then $\hat{\alpha} = \alpha (1 + \theta_{m + 2})$. The entry $v_1 = x_1 - \alpha$ is a sum of two numbers of the same sign, so the relative error of each term carries over to the sum: $\hat{v}_1 = v_1 (1 + \theta_{m + 3})$. Finally $v^{\mathsf T} v = 2 \lVert x \rVert_2 (\lVert x \rVert_2 + \lvert x_1 \rvert)$ by the computation of @eq:qrl-beta, so $\beta = 1/(\lVert x \rVert_2 (\lVert x \rVert_2 + \lvert x_1 \rvert))$. This is formed from the computed norm by an addition of two positive numbers, a product and a quotient, so $\hat{\beta} = \beta (1 + \theta_{2m + 8})$, which is of the form claimed.
:::

The next lemma is the heart of the proof. It compares the computed result with the exact reflection $P$ for the vector $x$, not with the computed $\hat{P}$, which is not orthogonal.

::: lemma lem:qrl-apply-reflection (Applying a computed reflection)
Let $b \in \mathbb{R}^m$, and let $\hat{y}$ be the result of computing $b - \hat{\beta} (\hat{v}^{\mathsf T} b) \hat{v}$ under @eq:bks-model, with $\hat{v}$ and $\hat{\beta}$ as in @lem:qrl-house-computed. Then
$$ \hat{y} = P b + f , \qquad \lVert f \rVert_2 \le \tilde{\gamma}_m \lVert b \rVert_2 . $$ {#eq:qrl-apply}
The same holds when $b = x$ and the program sets the first entry of $\hat{y}$ to $\hat{\alpha}$ and the others to zero, instead of computing them.
:::

::: proof
By @prop:bks-dot-order the computed inner product is $(\hat{v} + \Delta)^{\mathsf T} b$ with $\lvert \Delta \rvert \le \gamma_m \lvert \hat{v} \rvert$. With @lem:qrl-house-computed and the rules for $\tilde{\gamma}$, the computed number $\hat{s} = \operatorname{fl}(\hat{\beta} \, \hat{v}^{\mathsf T} b)$ and the vector $\hat{s} \hat{v}$ satisfy
$$ \lvert \operatorname{fl}(\hat{s} \hat{v}) - \beta (v^{\mathsf T} b) v \rvert \le \tilde{\gamma}_m \, \beta \, (\lvert v \rvert^{\mathsf T} \lvert b \rvert) \, \lvert v \rvert $$
entry by entry. The 2-norm of the right side is at most $\tilde{\gamma}_m \beta \lVert v \rVert_2^{2} \lVert b \rVert_2 = 2 \tilde{\gamma}_m \lVert b \rVert_2$, by the Cauchy-Schwarz inequality and $\beta \lVert v \rVert_2^{2} = 2$. The last subtraction $b_i - (\cdot)_i$ adds a relative error of at most $u$ to each entry, so it adds at most $u (\lVert P b \rVert_2 + 2 \tilde{\gamma}_m \lVert b \rVert_2)$ to the error, and $\lVert P b \rVert_2 = \lVert b \rVert_2$. The total is at most $\tilde{\gamma}_m \lVert b \rVert_2$ after an increase of $c$.

For $b = x$ the exact vector $P x$ is $\alpha e_1$. The program stores $\hat{\alpha} e_1$, and $\lvert \hat{\alpha} - \alpha \rvert \le \gamma_{m + 2} \lvert \alpha \rvert = \gamma_{m + 2} \lVert x \rVert_2$ by the proof of @lem:qrl-house-computed. So $f = (\hat{\alpha} - \alpha) e_1$ satisfies the bound.
:::

## A sequence of reflections

::: lemma lem:qrl-sequence (A sequence of reflections)
Let $P_1, \dots, P_r$ be exact reflections of order $m$, and let $b_0 = b$ and $\hat{b}_k = P_k \hat{b}_{k - 1} + f_k$ with $\lVert f_k \rVert_2 \le \tilde{\gamma}_m \lVert \hat{b}_{k - 1} \rVert_2$. Then
$$ \hat{b}_r = P_r \cdots P_1 (b + \Delta b) , \qquad \lVert \Delta b \rVert_2 \le \bigl( (1 + \tilde{\gamma}_m)^{r} - 1 \bigr) \lVert b \rVert_2 \le \tilde{\gamma}_{rm} \lVert b \rVert_2 . $$ {#eq:qrl-sequence}
:::

::: proof
Since $P_k$ is orthogonal, $\lVert \hat{b}_k \rVert_2 \le (1 + \tilde{\gamma}_m) \lVert \hat{b}_{k - 1} \rVert_2$, so $\lVert \hat{b}_{k - 1} \rVert_2 \le (1 + \tilde{\gamma}_m)^{k - 1} \lVert b \rVert_2$. Unrolling the recurrence gives
$$ \hat{b}_r = P_r \cdots P_1 b + \sum_{k = 1}^{r} P_r \cdots P_{k + 1} f_k = P_r \cdots P_1 \Bigl( b + \sum_{k = 1}^{r} P_1 \cdots P_k f_k \Bigr) , $$
because each $P_i$ is its own inverse. The sum is $\Delta b$. Its norm is at most $\sum_{k} \tilde{\gamma}_m (1 + \tilde{\gamma}_m)^{k - 1} \lVert b \rVert_2 = ((1 + \tilde{\gamma}_m)^{r} - 1) \lVert b \rVert_2$, and $(1 + \tilde{\gamma}_m)^{r} \le 1 + \tilde{\gamma}_{rm}$ by the product rule for $\tilde{\gamma}$, applied $r - 1$ times.
:::

The orthogonal factor in @eq:qrl-sequence does not depend on $b$. This is what makes the bound columnwise in the theorem.

## The theorem

::: theorem thm:qrl-householder-stable (Householder QR is backward stable)
Let $A \in \mathbb{R}^{m \times n}$ with $m \ge n$, and let $\hat{R}$ be the upper triangular factor that @alg:qrl-householder-qr computes under @eq:bks-model. There is an orthogonal matrix $Q \in \mathbb{R}^{m \times m}$ with
$$ A + \Delta A = Q \begin{bmatrix} \hat{R} \\ 0 \end{bmatrix} , \qquad \lVert \Delta a_j \rVert_2 \le \tilde{\gamma}_{mn} \lVert a_j \rVert_2 \quad (j = 1, \dots, n) . $$ {#eq:qrl-householder-stable}
Each column $\hat{q}_j$ that the program forms from the stored reflections satisfies $\lVert \hat{q}_j - Q e_j \rVert_2 \le \tilde{\gamma}_{mn}$. So the $m \times n$ matrix $\hat{Q}$ of the first $n$ columns differs from the first $n$ columns of $Q$ by at most $\sqrt{n} \, \tilde{\gamma}_{mn}$ in the Frobenius norm.
:::

::: proof
Step $k$ of the algorithm computes $\hat{v}_k$ and $\hat{\beta}_k$ from column $k$ of the computed matrix $\hat{A}^{(k)}$. Let $P_k$ be the exact reflection, of order $m$, for that computed column: the identity in the first $k - 1$ coordinates and $I - \beta v v^{\mathsf T}$ for the exact $v$ and $\beta$ of the vector $\hat{A}^{(k)}(k \colon m, k)$. The matrices $P_1, \dots, P_n$ depend on the rounding errors, but they are fixed once the program has run, and they are exact reflections. Let $Q = P_1 P_2 \cdots P_n$.

Column $j$ of $A$ passes through the steps $1, \dots, n$. At step $k$ it is changed only in the rows $k$ to $m$, by the computed reflection, so by @lem:qrl-apply-reflection the new column is $P_k$ times the old one plus a vector $f_k$ with $\lVert f_k \rVert_2 \le \tilde{\gamma}_m$ times the norm of the old column. For $k = j$ the entries that the program sets, $\hat{\alpha}$ and the zeros, are covered by the second part of that lemma. For $k > j$ the column is not changed, and $f_k = 0$ is consistent with $P_k$, which leaves the zero entries below row $j$ alone. So @lem:qrl-sequence applies with $r = n$, and column $j$ of the final matrix is $\hat{r}_j = Q^{\mathsf T} (a_j + \Delta a_j)$ with $\lVert \Delta a_j \rVert_2 \le \tilde{\gamma}_{nm} \lVert a_j \rVert_2$. Multiplying by $Q$ gives @eq:qrl-householder-stable.

The program forms $\hat{Q}$ by applying the stored reflections in the order $n, \dots, 1$ to the columns $e_j$ of the identity. The same argument with the order reversed gives $\hat{q}_j = P_1 \cdots P_n (e_j + \Delta e_j) = Q (e_j + \Delta e_j)$ with $\lVert \Delta e_j \rVert_2 \le \tilde{\gamma}_{mn}$. The bound in the Frobenius norm follows by summing the squares over the $n$ columns.
:::

Two consequences matter in practice. First, $\hat{Q}$ is orthogonal to working accuracy: $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert$ is of order $\tilde{\gamma}_{mn}$, whatever the condition of $A$. Second, the residual is small: with $Q_1$ the first $n$ columns of $Q$, $\hat{Q} \hat{R} = Q_1 \hat{R} + (\hat{Q} - Q_1) \hat{R}$ differs from $A$ by $\Delta A$ plus a term of order $\sqrt{n} \, \tilde{\gamma}_{mn} \lVert A \rVert_F$. Neither statement says that $\hat{R}$ is close to the exact $R$. That error depends on the condition of $A$, as for any backward stable method (@thm:bks-forward-from-backward).

The bound $\tilde{\gamma}_{mn}$ is a worst case. The test `TestHouseholderQR` factors 10 random Gaussian matrices, from $30 \times 10$ to $75 \times 28$, and finds at most
$$ \frac{\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2}{n u} = 0.68 , \qquad \frac{\lVert A - \hat{Q} \hat{R} \rVert_F}{n u \lVert A \rVert_F} = 0.28 , $$
where $\hat{Q}$ is the $m \times n$ matrix of the first $n$ columns. The test fails if either ratio is above 10. The constants $c m n$ of the bound are far larger, because rounding errors of random sign partly cancel, as @prop:bks-probabilistic explains.

## Givens QR

The proof uses only three facts: each computed transformation is an exact orthogonal map of the vector plus a small error, the exact maps do not depend on the column, and the errors add up as in @lem:qrl-sequence. All three hold for rotations. A computed rotation changes two entries, and the error is $c u$ times the norm of those two entries for a small $c$. So Givens QR is backward stable as well, with a constant that grows with the number of rotations that touch a column. Grouping rotations that act on disjoint pairs of rows lowers the count, and with it the constant [@higham2002, Chapter 19]. For a Hessenberg matrix each entry is changed by at most two rotations, and the test of @sec:qrl-givens found a residual of $1.7 \cdot 10^{-16}$.

::: check chk:qrl-stability
1. Why does @lem:qrl-apply-reflection compare $\hat{y}$ with the exact $P$ for $x$, and not with the matrix $\hat{P}$ built from $\hat{v}$ and $\hat{\beta}$?
2. In the proof of @thm:qrl-householder-stable, why is $Q$ the same for every column $j$?
3. Does @thm:qrl-householder-stable say that $\lVert \hat{R} - R \rVert$ is small?
:::
