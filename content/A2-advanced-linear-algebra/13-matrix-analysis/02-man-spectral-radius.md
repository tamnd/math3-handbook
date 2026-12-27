---
title: The spectral radius
---

For a diagonalizable matrix $A = V \Lambda V^{-1}$ the powers are $A^k = V \Lambda^k V^{-1}$, and the eigenvalue of largest size decides how they grow. This section shows that the same number decides the growth of $A^k$ for every matrix, in the limit $k \to \infty$, and uses it to sum the series $I + A + A^2 + \cdots$. We work with complex matrices, and a real matrix is a complex matrix with real entries.

::: definition def:man-spectral-radius (Spectral radius)
The **spectral radius** of a complex $n \times n$ matrix $A$ is
$$ \rho(A) = \max \{ |\lambda| : \lambda \text{ is an eigenvalue of } A \} . $$
:::

::: lean def:man-spectral-radius
:::

The rotation $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ has the eigenvalues $\pm i$ and $\rho = 1$. The matrix $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has $\rho = 0$, but it is not 0, so $\rho$ is not a norm. It is a lower bound for every operator norm.

::: proposition prop:man-rho-norm (The spectral radius and the norms)
Let $\lVert \cdot \rVert$ be a norm on $\mathbb{C}^n$. For each $n \times n$ matrix $A$, $\rho(A) \le \lVert A \rVert$ in the operator norm.
:::

::: proof
Let $Ax = \lambda x$ with $x \ne 0$. Then $|\lambda| \, \lVert x \rVert = \lVert Ax \rVert \le \lVert A \rVert \, \lVert x \rVert$, so $|\lambda| \le \lVert A \rVert$.
:::

::: lean prop:man-rho-norm
:::

The bound can be poor, as for the matrix $\begin{bmatrix} 0 & 100 \\ 0 & 0 \end{bmatrix}$. But for each matrix there is a norm that comes close.

::: lemma lem:man-norm-near-rho (A norm near the spectral radius) {lean="none: the proof needs the Schur triangular form and a scaling by a diagonal matrix, and it is long"}
Let $A$ be a complex $n \times n$ matrix and $\varepsilon > 0$. There is a norm on $\mathbb{C}^n$ whose operator norm has $\lVert A \rVert \le \rho(A) + \varepsilon$.
:::

::: proof
By @thm:spec-schur, $A = U T U^*$ with $U$ unitary and $T$ upper triangular, and the diagonal entries of $T$ are the eigenvalues of $A$. For $t > 0$ let $D = \operatorname{diag}(1, t, \dots, t^{n-1})$. The entry $(i, j)$ of $D^{-1} T D$ is $t^{j-i} t_{ij}$. So $D^{-1} T D$ has the diagonal of $T$, and its entries above the diagonal tend to 0 as $t \to 0$. Choose $t$ so small that their sizes add up to less than $\varepsilon$ in each row. Then $\lVert D^{-1} T D \rVert_\infty \le \rho(A) + \varepsilon$ by @eq:man-norm-formulas. Put $S = U D$ and $\lVert x \rVert = \lVert S^{-1} x \rVert_\infty$, which is a norm. Since $S^{-1} A S = D^{-1} T D$,
$$ \lVert A x \rVert = \lVert D^{-1} T D \, S^{-1} x \rVert_\infty \le (\rho(A) + \varepsilon) \lVert x \rVert . $$
:::

## Gelfand's formula

::: theorem thm:man-gelfand (Gelfand's formula)
Let $A$ be a complex $n \times n$ matrix, and let $\lVert \cdot \rVert$ be a norm on the $n \times n$ matrices. Then
$$ \rho(A) = \lim_{k \to \infty} \lVert A^k \rVert^{1/k} . $$ {#eq:man-gelfand}
Moreover $A^k \to 0$ as $k \to \infty$ if and only if $\rho(A) < 1$.
:::

::: proof
Let $\varepsilon > 0$, and let $\lVert \cdot \rVert_N$ be the operator norm of @lem:man-norm-near-rho. Two norms on matrices are equivalent, so $c \lVert B \rVert_N \le \lVert B \rVert \le C \lVert B \rVert_N$ for all $B$, with constants $c, C > 0$. The eigenvalues of $A^k$ are the $\lambda^k$, by the triangular form $T^k$, so $\rho(A^k) = \rho(A)^k$. By @prop:man-rho-norm and @prop:man-operator-norm-rules,
$$ c \, \rho(A)^k \le c \lVert A^k \rVert_N \le \lVert A^k \rVert \le C \lVert A \rVert_N^k \le C (\rho(A) + \varepsilon)^k . $$
Take the $k$-th root. Since $c^{1/k} \to 1$ and $C^{1/k} \to 1$, for large $k$ we get $\rho(A) - \varepsilon \le \lVert A^k \rVert^{1/k} \le \rho(A) + 2\varepsilon$. This proves @eq:man-gelfand.

If $\rho(A) < 1$, choose $\varepsilon$ with $\rho(A) + \varepsilon < 1$. Then $\lVert A^k \rVert_N \le (\rho(A) + \varepsilon)^k \to 0$. If $\rho(A) \ge 1$, let $Ax = \lambda x$ with $|\lambda| \ge 1$ and $x \ne 0$. Then $A^k x = \lambda^k x$ does not tend to 0, so $A^k$ does not either.
:::

::: lean thm:man-gelfand
:::

The spectral radius tells you what happens in the end, not at the start. @fig:man-gelfand shows a triangular matrix with $\rho(A) = 0.9$ whose powers first grow to more than five times $\lVert A \rVert_2$ before they decay. Such growth needs a matrix that is not normal. For a normal matrix $\lVert A^k \rVert_2 = \rho(A)^k$ for all $k$, by @exr:man-normal-powers.

::: figure fig:man-gelfand {fig=a2-man-gelfand width=0.95}
The powers of $A = \begin{bmatrix} 0.9 & 2 \\ 0 & 0.8 \end{bmatrix}$, with $\rho(A) = 0.9$ and $\lVert A \rVert_2 = 2.31$. (a) $\lVert A^k \rVert_2$ grows to 5.42 at $k = 6$ and then decays like $0.9^k$ (dashed). (b) $\lVert A^k \rVert_2^{1/k}$ tends to $\rho(A)$ from above, and slowly: it is 1.04 at $k = 20$ and 0.934 at $k = 80$.
:::

## The Neumann series

For a number $a$ with $|a| < 1$ the geometric series gives $1/(1 - a) = 1 + a + a^2 + \cdots$. The same holds for matrices.

::: proposition prop:man-neumann (Neumann series) {lean="none: Lean proves the Neumann series only when the operator norm of A is below 1. Mathlib has no version under the weaker hypothesis that the spectral radius is below 1"}
Let $\rho(A) < 1$. Then $I - A$ is invertible, and
$$ (I - A)^{-1} = \sum_{k=0}^{\infty} A^k , $$ {#eq:man-neumann}
where the series converges entry by entry. If $\lVert A \rVert < 1$ in an operator norm, then $\lVert (I - A)^{-1} \rVert \le 1 / (1 - \lVert A \rVert)$.
:::

::: proof
Let $S_m = I + A + \dots + A^{m-1}$. Then $(I - A) S_m = I - A^m$. Choose $\varepsilon$ and $\lVert \cdot \rVert_N$ as in the proof of @thm:man-gelfand, with $q = \rho(A) + \varepsilon < 1$. Each entry of a matrix $B$ has size at most $C' \lVert B \rVert_N$ for a constant $C'$, so each entry of $A^k$ has size at most $C' q^k$. By comparison with the geometric series, $S_m$ converges entry by entry to a matrix $S$. Since $A^m \to 0$, the limit of $(I - A) S_m = I - A^m$ is $(I - A) S = I$. For the bound, $\lVert S_m \rVert \le \sum_{k < m} \lVert A \rVert^k \le 1 / (1 - \lVert A \rVert)$, and the norm of the limit obeys the same bound.
:::

The series explains when an iteration converges. To solve $x = Bx + c$, a method starts at any $x_0$ and computes $x_{k+1} = B x_k + c$. The error $e_k = x_k - x$ obeys $e_{k+1} = B e_k$, so $e_k = B^k e_0$. By @thm:man-gelfand the method converges from every start if and only if $\rho(B) < 1$, and then $x = (I - B)^{-1} c = \sum_k B^k c$. @exr:man-iteration applies this to the method of Jacobi.

::: check chk:man-spectral-radius
1. Find $\rho(A)$ for $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and for $\begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix}$.
2. Does $A^k \to 0$ for $A = \begin{bmatrix} 0.5 & 100 \\ 0 & 0.5 \end{bmatrix}$? What is $\lVert A \rVert_\infty$?
3. Sum the series $\sum_k A^k$ for $A = \begin{bmatrix} 0 & 0.5 \\ 0.5 & 0 \end{bmatrix}$.
:::
