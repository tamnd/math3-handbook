---
title: Matrices from functions and distances
---

Many positive semidefinite matrices come from a function of two variables, evaluated at $n$ points. This section gives three such families, and then it answers a question on distances. Which matrices hold the squared distances of $n$ points in a Euclidean space?

## Gram matrices

Let $v_1, \dots, v_n \in \mathbb{C}^k$, and let $V$ be the $k \times n$ matrix with these columns. The Gram matrix $G = [v_i^*v_j]$ equals $V^*V$. So $G \succeq 0$ by @lem:psdm-basics, and $G \succ 0$ if and only if $V$ has rank $n$, that is, the vectors are linearly independent. Conversely each positive semidefinite $A$ is a Gram matrix, since $A = X^*X$ with the columns of $X$ as the vectors.

The same holds for functions. For real continuous functions $f_1, \dots, f_n$ on $[0, 1]$, the matrix $[\int_0^1 f_if_j]$ is positive semidefinite, since for $c \in \mathbb{C}^n$
$$ \sum_{i, j} \bar c_ic_j \int_0^1 f_if_j = \int_0^1 \Bigl\lvert \sum_j c_jf_j \Bigr\rvert^2 \ge 0 . $$

::: example ex:psdm-min-matrix (The matrix of minima)
Let $0 = x_0 \le x_1 \le x_2 \le \dots \le x_n$. For $k = 1, \dots, n$ let $f_k \in \mathbb{R}^n$ have the entries $0$ in the places $1, \dots, k - 1$ and $1$ in the places $k, \dots, n$. The entry $(i, j)$ of $f_kf_k^{\mathsf T}$ is $1$ when $k \le \min(i, j)$ and $0$ otherwise. So
$$ [\min(x_i, x_j)] = \sum_{k = 1}^n (x_k - x_{k - 1}) f_kf_k^{\mathsf T} , $$
since the sum of $x_k - x_{k - 1}$ over $k \le \min(i, j)$ is $x_{\min(i, j)} = \min(x_i, x_j)$. The coefficients are at least $0$, so the matrix of minima is positive semidefinite. If $0 < x_1 < \dots < x_n$, all coefficients are positive and the $f_k$ are linearly independent, so the matrix is positive definite by @lem:psdm-basics.
:::

## Cauchy matrices

::: definition def:psdm-cauchy-matrix (Cauchy matrix) {lean="none: Mathlib has no Cauchy matrices"}
Let $x_1, \dots, x_n$ and $y_1, \dots, y_n$ be complex numbers with $x_i + y_j \neq 0$ for all $i, j$. The **Cauchy matrix** of these numbers is $C = [1/(x_i + y_j)]$.
:::

::: proposition prop:psdm-cauchy (Cauchy's determinant) {lean="none: Mathlib has no Cauchy matrices"}
1. The Cauchy matrix $C$ has the determinant
$$ \det C = \frac{\prod_{i < j} (x_j - x_i)(y_j - y_i)}{\prod_{i, j} (x_i + y_j)} . $$ {#eq:psdm-cauchy-det}
2. If $x_1, \dots, x_n$ are distinct positive numbers, then $[1/(x_i + x_j)]$ is positive definite.
:::

::: proof
Part 1. We use induction on $n$, and $n = 1$ is clear. For $j < n$, subtract the last column from the column $j$. The new entry is
$$ \frac{1}{x_i + y_j} - \frac{1}{x_i + y_n} = \frac{y_n - y_j}{(x_i + y_j)(x_i + y_n)} . $$
Take the factor $y_n - y_j$ out of the column $j$ for $j < n$, and the factor $1/(x_i + y_n)$ out of the row $i$ for every $i$. The last column now has all entries $1$, and the entry $(i, j)$ with $j < n$ is $1/(x_i + y_j)$. Next, for $i < n$, subtract the last row from the row $i$. The last column gets the entries $0$ in the rows $i < n$, and for $j < n$
$$ \frac{1}{x_i + y_j} - \frac{1}{x_n + y_j} = \frac{x_n - x_i}{(x_i + y_j)(x_n + y_j)} . $$
Take the factor $x_n - x_i$ out of the row $i$ for $i < n$, and the factor $1/(x_n + y_j)$ out of the column $j$ for $j < n$. The rows $1, \dots, n - 1$ now hold the Cauchy matrix $C'$ of $x_1, \dots, x_{n - 1}$ and $y_1, \dots, y_{n - 1}$, followed by $0$. The last row has all entries $1$. Expansion along the last column gives
$$ \det C = \frac{\prod_{j < n} (y_n - y_j) \prod_{i < n} (x_n - x_i)}{\prod_{i \le n} (x_i + y_n) \prod_{j < n} (x_n + y_j)} \det C' . $$
The induction hypothesis for $C'$ gives @eq:psdm-cauchy-det. If two of the $x_i$ are equal, then $C$ has two equal rows, and both sides are $0$. The same holds for two equal $y_j$ and two columns.

Part 2. The matrix is real and symmetric. Its leading principal submatrix of size $k$ is the Cauchy matrix of $x_1, \dots, x_k$ and the same numbers again. By part 1 its determinant is $\prod_{i < j \le k} (x_j - x_i)^2$ divided by a product of positive numbers, and this is positive. So the matrix is positive definite by the test of minors in @thm:positive-definite-tests. For $z = u + iv$ with real $u$ and $v$, a real symmetric $C$ gives $z^*Cz = u^{\mathsf T}Cu + v^{\mathsf T}Cv$. So the matrix is also positive definite as a complex matrix.
:::

There is also a proof of positivity by integrals. For $x_i > 0$ we have $1/(x_i + x_j) = \int_0^1 t^{x_i + x_j - 1} \, dt$, so for $c \in \mathbb{C}^n$
$$ \sum_{i, j} \bar c_ic_j \frac{1}{x_i + x_j} = \int_0^1 \Bigl\lvert \sum_j c_jt^{x_j - 1/2} \Bigr\rvert^2 dt \ge 0 . $$

::: example ex:psdm-hilbert (The Hilbert matrix)
Take $x_i = i - \tfrac12$. Then $1/(x_i + x_j) = 1/(i + j - 1)$, and the Cauchy matrix is the matrix $[1/(i + j - 1)]$ of D. Hilbert. It is positive definite by @prop:psdm-cauchy. For $n = 3$ the numbers $x_j - x_i$ with $i < j$ are $1$, $2$ and $1$. The nine numbers $x_i + x_j = i + j - 1$ have the product $1 \cdot 2 \cdot 3 \cdot 2 \cdot 3 \cdot 4 \cdot 3 \cdot 4 \cdot 5 = 8640$. So the determinant is $(1 \cdot 2 \cdot 1)^2/8640 = 1/2160$. As $n$ grows, the smallest eigenvalue of the Hilbert matrix tends to $0$ fast. So the condition number, the largest eigenvalue divided by the smallest, grows fast. This makes linear systems with the Hilbert matrix hard to solve in floating point.
:::

## Conditionally negative definite matrices

::: definition def:psdm-cnd (Conditionally negative definite matrix) {lean="none: Mathlib has no conditionally negative definite matrices"}
We call $D \in H_n$ a **conditionally negative definite matrix** when $x^*Dx \le 0$ for all $x \in \mathbb{C}^n$ with $x_1 + \dots + x_n = 0$.
:::

The name is old, and the inequality is not strict. For example $-A$ is conditionally negative definite for every $A \succeq 0$. The matrix $[a_i + \bar a_j]$ is conditionally negative definite for every $a \in \mathbb{C}^n$. Indeed
$$ x^*[a_i + \bar a_j]x = \Bigl(\sum_i \bar x_ia_i\Bigr)\Bigl(\sum_j x_j\Bigr) + \Bigl(\sum_i \bar x_i\Bigr)\Bigl(\sum_j \bar a_jx_j\Bigr) , $$
and both terms are $0$ when $\sum_i x_i = 0$.

::: theorem thm:psdm-schoenberg (Schoenberg's theorem on exponentials) {lean="none: Mathlib has no conditionally negative definite matrices"}
Let $D \in H_n$. The matrix $E_t = [e^{-td_{ij}}]$ is positive semidefinite for every $t > 0$ if and only if $D$ is conditionally negative definite.
:::

::: proof
Let all $E_t$ be positive semidefinite, and let $\sum_i x_i = 0$. The matrix $J$ with all entries $1$ satisfies $x^*Jx = |\sum_i x_i|^2 = 0$. So
$$ 0 \le \frac{x^*E_tx}{t} = x^*\Bigl(\frac{E_t - J}{t}\Bigr)x . $$
As $t \to 0$, the entry $(e^{-td_{ij}} - 1)/t$ tends to $-d_{ij}$, the derivative of $t \mapsto e^{-td_{ij}}$ at $0$. So $x^*(-D)x \ge 0$, and $D$ is conditionally negative definite.

Conversely, let $D$ be conditionally negative definite. Define $F \in M_n$ by
$$ f_{ij} = d_{in} + d_{nj} - d_{ij} - d_{nn} . $$ {#eq:psdm-f-matrix}
Since $D$ is Hermitian and $d_{nn}$ is real, $F$ is Hermitian. We show $F \succeq 0$. Let $y \in \mathbb{C}^n$, put $s = \sum_i y_i$, and let $x = y - se_n$, so that $\sum_i x_i = 0$. Expand both forms:
$$ \begin{aligned} y^*Fy &= s\,(y^*De_n) + \bar s\,(e_n^*Dy) - y^*Dy - |s|^2d_{nn} , \\ x^*Dx &= y^*Dy - s\,(y^*De_n) - \bar s\,(e_n^*Dy) + |s|^2d_{nn} . \end{aligned} $$
So $y^*Fy = -x^*Dx \ge 0$. Now fix $t > 0$ and put $w_i = e^{-td_{in}}$. Since $d_{nj} = \bar d_{jn}$, we get $e^{-td_{nj}} = \bar w_j$. By @eq:psdm-f-matrix, $-td_{ij} = tf_{ij} - td_{in} - td_{nj} + td_{nn}$, so
$$ E_t = e^{td_{nn}} D_w \bigl[e^{tf_{ij}}\bigr] D_w^* . $$
The matrix $[e^{tf_{ij}}]$ is positive semidefinite by @prop:psdm-power-series, applied to $tF \succeq 0$ and the exponential series. So $E_t \succeq 0$ by @lem:psdm-basics.
:::

## Squared distances

::: corollary cor:psdm-distances (Schoenberg's test for distances) {lean="none: Mathlib has no conditionally negative definite matrices"}
Let $D$ be a real symmetric $n \times n$ matrix with zero diagonal. There are points $p_1, \dots, p_n$ in a Euclidean space $\mathbb{R}^k$ with $d_{ij} = \lvert p_i - p_j \rvert^2$ for all $i, j$ if and only if $D$ is conditionally negative definite. The points can be chosen in $\mathbb{R}^{n - 1}$ with $p_n = 0$.
:::

::: proof
Let $d_{ij} = \lvert p_i - p_j \rvert^2 = \lvert p_i \rvert^2 + \lvert p_j \rvert^2 - 2p_i^{\mathsf T}p_j$, and let $\sum_i x_i = 0$. The first two terms have the form $a_i + \bar a_j$ with the real numbers $a_i = \lvert p_i \rvert^2$, so they give $0$, as shown after @def:psdm-cnd. So
$$ x^*Dx = -2\sum_{i, j} \bar x_ix_j\,p_i^{\mathsf T}p_j = -2 \Bigl\lvert \sum_j x_jp_j \Bigr\rvert^2 \le 0 , $$
where $\sum_j x_jp_j \in \mathbb{C}^k$.

Conversely, let $D$ be conditionally negative definite, and let $F$ be the matrix @eq:psdm-f-matrix. Here $d_{nn} = 0$, so $f_{ij} = d_{in} + d_{jn} - d_{ij}$, and $F$ is real symmetric and positive semidefinite by the proof of @thm:psdm-schoenberg. The last row and column of $F$ are $0$, since $f_{nj} = d_{nn} + d_{jn} - d_{nj} = 0$. Let $G$ be the upper left block of $\tfrac12F$ of size $n - 1$. It is real symmetric with eigenvalues at least $0$. By the spectral theorem (@thm:spectral-real), $G = Q\Lambda Q^{\mathsf T}$ with an orthogonal $Q$. Put $R = \Lambda^{1/2}Q^{\mathsf T}$, so that $G = R^{\mathsf T}R$. Let $p_1, \dots, p_{n - 1} \in \mathbb{R}^{n - 1}$ be the columns of $R$, and $p_n = 0$. Then $p_i^{\mathsf T}p_j = \tfrac12 f_{ij}$ for all $i, j \le n$, also when $i = n$ or $j = n$. So
$$ \lvert p_i - p_j \rvert^2 = \tfrac12(f_{ii} + f_{jj} - 2f_{ij}) = \tfrac12(2d_{in} + 2d_{jn} - 2d_{in} - 2d_{jn} + 2d_{ij}) = d_{ij} , $$
where we used $f_{ii} = 2d_{in}$, since $d_{ii} = 0$.
:::

For a real symmetric $D$ the test needs only real vectors $x$. For $x = u + iv$ with $\sum_i x_i = 0$ we have $\sum_i u_i = \sum_i v_i = 0$ and $x^*Dx = u^{\mathsf T}Du + v^{\mathsf T}Dv$.

::: example ex:psdm-square (The square and the cycle with four points)
Put the corners of the unit square in the order $p_1 = (1, 0)$, $p_2 = (1, 1)$, $p_3 = (0, 1)$ and $p_4 = (0, 0)$. The squared distances are $1$ between neighbors and $2$ across a diagonal, so
$$ D = \begin{pmatrix} 0 & 1 & 2 & 1 \\ 1 & 0 & 1 & 2 \\ 2 & 1 & 0 & 1 \\ 1 & 2 & 1 & 0 \end{pmatrix} . $$
By @cor:psdm-distances, $D$ is conditionally negative definite. The proof of the corollary gives back the points. The matrix @eq:psdm-f-matrix is
$$ F = \begin{pmatrix} 2 & 2 & 0 & 0 \\ 2 & 4 & 2 & 0 \\ 0 & 2 & 2 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix} , $$
with the eigenvalues $6$, $2$, $0$ and $0$. So $\frac12F$ has rank $2$, and the points lie in a plane. Indeed $\frac12F$ is the Gram matrix of $p_1, \dots, p_4$, for example $p_1^{\mathsf T}p_2 = 1$ and $p_1^{\mathsf T}p_3 = 0$.

The same matrix $D$ holds the distances on the cycle with four vertices, where the distance of two vertices is the least number of edges between them. Is this distance the Euclidean distance of four points? Then the matrix $D^{\circ 2}$ of its squares would be conditionally negative definite. It is not. In $D^{\circ 2}$ the entries $1$ of $D$ stay $1$ and the entries $2$ become $4$. For $x = (1, -1, 1, -1)$ we get
$$ x^{\mathsf T}D^{\circ 2}x = 2\bigl(-1 + 4 - 1 - 1 + 4 - 1\bigr) = 8 > 0 . $$
So no four points of any $\mathbb{R}^k$ have these distances. @fig:psdm-square shows the two pictures.
:::

::: figure fig:psdm-square {fig=a17-psdm-square width=0.9}
Left: the unit square. The squared distances are $1$ along the sides and $2$ along the diagonals, and they form the matrix $D$ of @ex:psdm-square. Right: the cycle with four vertices. Its distances $1$ and $2$ form the same matrix $D$. On the left $D$ holds squared distances, and points exist. On the right $D$ would have to hold the distances themselves, and no four points of a Euclidean space realize them.
:::

::: check chk:psdm-kernels
1. Write the matrix $[\min(x_i, x_j)]$ for $x = (1, 2, 3)$ as a sum of three matrices of rank one.
2. Show that $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ is conditionally negative definite, and find two points with these squared distances.
3. Find three points on a line whose squared distances form $\begin{pmatrix} 0 & 1 & 4 \\ 1 & 0 & 1 \\ 4 & 1 & 0 \end{pmatrix}$. What does @cor:psdm-distances say about this matrix?
:::
