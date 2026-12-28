---
title: Huang's theorem
---

Now we answer the question of @sec:dsen-opening. Take a set $H$ of $2^{n-1} + 1$ vertices of $Q_n$, and the principal submatrix of $A_n$ on $H$. On one side, it is too large to avoid the eigenvalue $\sqrt{n}$, which fills half of the spectrum of $A_n$. On the other side, an eigenvalue of a matrix with entries $0$ and $\pm 1$ is at most the number of nonzero entries in some row. In the submatrix, that number is the degree of a vertex in the subgraph that $H$ induces.

## Interlacing

For a real symmetric matrix $A$ of size $N$ we write $\lambda_1(A) \ge \lambda_2(A) \ge \dots \ge \lambda_N(A)$ for its eigenvalues, counted with multiplicity. For a set $H$ of indices, the *principal submatrix* $A_H$ keeps the rows and columns with indices in $H$.

::: lemma lem:dsen-interlacing (Interlacing for the largest eigenvalue) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $A$ be a real symmetric matrix of size $N$, and let $H$ be a set of $m$ indices, with $1 \le m \le N$. Then $\lambda_1(A_H) \ge \lambda_{N - m + 1}(A)$.
:::

::: proof
Plan: find a nonzero vector that is supported on $H$ and lies in the span of the first $N - m + 1$ eigenvectors of $A$. Then compare its Rayleigh quotients for $A$ and for $A_H$.

By @thm:spectral-real there is an orthonormal basis $q_1, \dots, q_N$ with $A q_i = \lambda_i(A) q_i$. Let $W$ be the span of $q_1, \dots, q_{N-m+1}$, and let $V$ be the space of the vectors $x$ with $x_j = 0$ for $j \notin H$. Then $\dim W + \dim V = N + 1 > N$. By the dimension formula for two subspaces, $\dim (W \cap V) \ge 1$, so some $x \ne 0$ lies in both.

Write $x = \sum_{i \le N-m+1} c_i q_i$. Then

$$ x^{\mathsf{T}} A x = \sum_{i \le N-m+1} \lambda_i(A) \, c_i^2 \ge \lambda_{N-m+1}(A) \sum_i c_i^2 = \lambda_{N-m+1}(A) \, |x|^2 . $$

Let $y$ be the vector of the entries $x_j$ with $j \in H$. Since $x$ is $0$ outside $H$, we get $x^{\mathsf{T}} A x = y^{\mathsf{T}} A_H y$ and $|y| = |x| > 0$. By @thm:rayleigh for $A_H$, $y^{\mathsf{T}} A_H y \le \lambda_1(A_H) |y|^2$. Here $|x|$ is the Euclidean length. The two bounds give $\lambda_1(A_H) \ge \lambda_{N-m+1}(A)$.
:::

The full interlacing theorem has $\lambda_i(A) \ge \lambda_i(A_H) \ge \lambda_{i + N - m}(A)$ for each $i \le m$. We need only the case $i = 1$ of the second inequality. @thm:gmx-interlacing states the full form for adjacency matrices of graphs, but $A_n$ has negative entries.

## The theorem

::: theorem thm:dsen-huang (Huang) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean; the Mathlib Archive has it as huang_degree_theorem in Archive/Sensitivity.lean"}
Let $n \ge 1$ and let $H$ be a set of $2^{n-1} + 1$ vertices of $Q_n$. Then some vertex of $H$ has at least $\sqrt{n}$ neighbours in $H$.
:::

::: proof
Plan: the principal submatrix of $A_n$ on $H$ has an eigenvalue of at least $\sqrt{n}$ by interlacing. Take an eigenvector, and look at its largest entry. The row of that entry bounds the eigenvalue by a degree in $H$.

Let $N = 2^n$ and $m = 2^{n-1} + 1$, and let $B$ be the principal submatrix of $A_n$ on the numbers of the points of $H$. Here $N - m + 1 = 2^{n-1}$. By @lem:dsen-signed-matrix the $2^{n-1}$ largest eigenvalues of $A_n$ are all $\sqrt{n}$, so $\lambda_{2^{n-1}}(A_n) = \sqrt{n}$. Then @lem:dsen-interlacing gives $\theta = \lambda_1(B) \ge \sqrt{n}$.

By @thm:spectral-real, $B$ has an eigenvector $v \ne 0$ with $B v = \theta v$. Its entries $v_w$ have the indices $w \in H$. Choose $u \in H$ with $|v_u|$ as large as possible, so $|v_u| > 0$. Row $u$ of $B v = \theta v$ is

$$ \theta \, v_u = \sum_{w \in H} (A_n)_{u w} \, v_w . $$

By @lem:dsen-signed-matrix, $(A_n)_{uw}$ is $\pm 1$ when $w$ is a neighbour of $u$, and $0$ else. Let $k$ be the number of neighbours of $u$ in $H$. Since $\theta > 0$,

$$ \theta \, |v_u| \le \sum_{w \in H, \ w \sim u} |v_w| \le k \, |v_u| . $$

Divide by $|v_u|$: then $k \ge \theta \ge \sqrt{n}$.
:::

The proof gives more than the theorem states. A set of more than $2^{n-1}$ vertices contains one of exactly $2^{n-1} + 1$ vertices. A degree in the smaller induced subgraph is at most the degree in the larger one. So every set of more than $2^{n-1}$ vertices has a vertex with at least $\sqrt{n}$ neighbours in it. Together with @sec:dsen-equivalence, the theorem gives **Huang's sensitivity theorem**: $s(f) \ge \sqrt{\deg f}$ for every Boolean function $f$.

The formal proof in the Mathlib Archive avoids interlacing [@mathlib2026]. The eigenspace of $\sqrt{n}$ has the dimension $2^{n-1}$, and the vectors supported on $H$ form a space of dimension $2^{n-1} + 1$. So the two spaces share a vector $z \ne 0$, and the row argument of the proof works for $z$.

::: example ex:dsen-five-test (Five vertices and the test vector)
Take $n = 3$ and the path of @sec:dsen-opening. In the numbers of @sec:dsen-signs its points are $1, 3, 2, 6, 4$, in the order of the path. In this order the submatrix $B$ of $A_3$ has the entries $1, -1, 1, -1$ next to the diagonal and $0$ elsewhere:

$$ B = \begin{pmatrix} 0 & 1 & 0 & 0 & 0 \\ 1 & 0 & -1 & 0 & 0 \\ 0 & -1 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 & -1 \\ 0 & 0 & 0 & -1 & 0 \end{pmatrix} . $$

Its eigenvalues are $-\sqrt{3}, -1, 0, 1, \sqrt{3}$, and @fig:dsen-interlacing compares them with those of $A_3$. The largest is $\sqrt{3}$, as interlacing requires. An eigenvector for $\sqrt{3}$ has the entries $\frac{1}{2}, \frac{\sqrt{3}}{2}, -1, -\frac{\sqrt{3}}{2}, \frac{1}{2}$ at the points $1, 3, 2, 6, 4$. Put $0$ at the other three points, and call the result $z$. At the points $0$, $5$ and $7$ the entries of $A_3 z$ are $z_1 + z_2 + z_4 = 0$, $z_1 - z_4 - z_7 = 0$ and $z_3 - z_5 + z_6 = 0$. So $A_3 z = \sqrt{3} z$, and $z$ is also a common vector as in the route of the Mathlib Archive.

The largest entry of $z$ in absolute value is $z_2 = -1$, at the point $2$. Its row of $A_3$ has the entries $1$ at $0$, $-1$ at $3$ and $1$ at $6$. Since $z_0 = 0$, the entry of $A_3 z$ at the point $2$ is $-z_3 + z_6 = -\frac{\sqrt{3}}{2} - \frac{\sqrt{3}}{2} = -\sqrt{3} = \sqrt{3} \, z_2$. The point $2$ has two neighbours in $H$, the points $3$ and $6$, and indeed $2 \ge \sqrt{3}$.
:::

::: figure fig:dsen-interlacing {fig=d9-dsen-interlacing width=0.8}
Two number lines. The upper line has the eigenvalues of $A_3$: $-\sqrt{3}$ and $\sqrt{3}$, each four times. The lower line has the five eigenvalues of the path matrix $B$. The largest of them, $\sqrt{3}$, is at least $\lambda_4(A_3) = \sqrt{3}$.
:::

## The bound is sharp

::: proposition prop:dsen-sharp (Chung, Füredi, Graham and Seymour) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $n \ge 1$. There is a set of $2^{n-1} + 1$ vertices of $Q_n$ in which each vertex has at most $\lceil \sqrt{n} \rceil$ neighbours. So $h(n) = \lceil \sqrt{n} \rceil$.
:::

::: proof
Plan: take the AND of $k = \lceil \sqrt{n} \rceil$ ORs on disjoint blocks. Let $H$ be the set of the points where $f \chi_{[n]}$ has one fixed sign. For $x$ in $H$, a neighbour of $x$ is also in $H$ exactly when the coordinate where they differ is sensitive for $f$ at $x$. The coefficient $\hat{f}([n])$ gives the size of $H$.

Since $1 \le k \le n \le k^2$, we can cut $[n]$ into $k$ blocks $B_1, \dots, B_k$, each with between $1$ and $k$ elements. Let $f(x) = -1$ if each block has a coordinate $x_i = -1$, and $f(x) = 1$ else.

First, $s(f) \le k$. If $f(x) = -1$, a sensitive coordinate is the only $-1$ in its block, so there is at most one in each block. If $f(x) = 1$, some block has no $-1$. If two blocks have no $-1$, no coordinate is sensitive. If one block has no $-1$, only its coordinates can be sensitive, and there are at most $k$ of them.

Next, the top coefficient. Write $f = 1 - 2 \cdot 1_{\{f = -1\}}$. Since $n \ge 1$, the sum of $\chi_{[n]}$ over the cube is $0$. The set $\{f = -1\}$ is a product of the sets "the block has a $-1$" for the $k$ blocks, so

$$ \begin{aligned} \sum_x f(x) \chi_{[n]}(x) &= -2 \prod_{j=1}^k \sum_{y \in \{-1,1\}^{B_j}, \ y \ne (1, \dots, 1)} \chi_{B_j}(y) \\ &= -2 \, (-1)^k . \end{aligned} $$

Each inner sum is $0 - 1 = -1$, since the full sum of $\chi_{B_j}$ over $\{-1, 1\}^{B_j}$ is $0$. So $\hat{f}([n]) = (-1)^{k+1} 2^{1-n}$.

Let $c = (-1)^{k+1}$ and $H = \{x : f(x) \chi_{[n]}(x) = c\}$. The number of points of $H$ is

$$ \begin{aligned} |H| &= \frac{1}{2} \sum_x \big( 1 + c f(x) \chi_{[n]}(x) \big) \\ &= 2^{n-1} + c \, 2^{n-1} \hat{f}([n]) = 2^{n-1} + 1 . \end{aligned} $$

Take $x \in H$ and a neighbour $y = x^{\oplus \{i\}}$. Then $\chi_{[n]}(y) = -\chi_{[n]}(x)$, so $y \in H$ exactly when $f(y) = -f(x)$, that is, when $i$ is sensitive for $f$ at $x$. So $x$ has $s(f, x) \le k$ neighbours in $H$.

So $h(n) \le k$. By @thm:dsen-huang, $h(n) \ge \sqrt{n}$, and $h(n)$ is an integer, so $h(n) \ge k$.
:::

The first set of this kind is due to F. Chung, Z. Füredi, R. Graham and P. Seymour [@chungetal1988]. The set above comes from the function of @ex:dsen-and-or, which Huang names as the case where his bound is sharp [@huang2019]. For $n = 3$ we get $k = 2$ and blocks of sizes 2 and 1. The set $H$ has the 5 points $(-1, 1, 1)$, $(-1, 1, -1)$, $(1, 1, -1)$, $(1, -1, -1)$ and $(1, -1, 1)$. They form a path, like the set of @fig:dsen-five, so each has at most 2 neighbours in it.

::: check chk:dsen-huang

1. For $n = 4$, how many vertices does $H$ have in @thm:dsen-huang, and which degree must some vertex reach?
2. In @lem:dsen-interlacing take $N = 8$ and $m = 5$. Which eigenvalue of $A$ bounds $\lambda_1(A_H)$ from below?
3. Show that the principal submatrix of $A_3$ on the four even points $0, 3, 5, 6$ is the zero matrix. Why does this not contradict @lem:dsen-interlacing?
:::
