---
title: Three Laplacians
---

A1 defined the Laplacian $D - A$ of a graph without weights (@def:graph-laplacian). With weights we put $W$ in place of $A$. Two normalized forms of it give the method of @sec:spc-algorithm and the bound of @sec:spc-cheeger.

::: definition def:spc-normalized-laplacian (Normalized Laplacians)
Let $W$ be a similarity graph with all degrees positive. Its Laplacian is $L = D - W$. Its **normalized Laplacian** and its **random walk Laplacian** are
$$ L_{\mathrm{sym}} = D^{-1/2} L D^{-1/2} = I - D^{-1/2} W D^{-1/2}, \qquad L_{\mathrm{rw}} = D^{-1} L = I - D^{-1} W . $$
:::

::: lean def:spc-normalized-laplacian
:::

$L$ and $L_{\mathrm{sym}}$ are symmetric. $L_{\mathrm{rw}}$ is not, in general. The matrix $P = D^{-1} W$ has nonnegative entries, and its rows sum to 1, so its transpose $P^{\mathsf T}$ is stochastic in the sense of @def:stochastic-matrix. It moves a random walker from $i$ to $j$ with probability $w_{ij} / d_i$, and $L_{\mathrm{rw}} = I - P$. When all degrees equal $d$, as on a $d$-regular graph, $L_{\mathrm{sym}} = L_{\mathrm{rw}} = L / d$.

::: proposition prop:spc-quadratic-forms (Quadratic forms)
For each $f \in \mathbb{R}^n$,
$$ f^{\mathsf T} L f = \frac12 \sum_{i, j = 1}^n w_{ij} (f_i - f_j)^2, \qquad f^{\mathsf T} L_{\mathrm{sym}} f = \frac12 \sum_{i, j = 1}^n w_{ij} \Big( \frac{f_i}{\sqrt{d_i}} - \frac{f_j}{\sqrt{d_j}} \Big)^2 . $$
:::

::: proof
Write $f^{\mathsf T} L f = \sum_i d_i f_i^2 - \sum_{i, j} w_{ij} f_i f_j$. Since $d_i = \sum_j w_{ij}$ and $W$ is symmetric, $\sum_i d_i f_i^2 = \sum_{i, j} w_{ij} f_i^2 = \sum_{i, j} w_{ij} f_j^2$. So
$$ f^{\mathsf T} L f = \frac12 \sum_{i, j} w_{ij} \big( f_i^2 - 2 f_i f_j + f_j^2 \big) = \frac12 \sum_{i, j} w_{ij} (f_i - f_j)^2 . $$
For the second form, $f^{\mathsf T} L_{\mathrm{sym}} f = g^{\mathsf T} L g$ with $g = D^{-1/2} f$, and the first form applies to $g$.
:::

::: lean prop:spc-quadratic-forms
:::

Each pair appears twice in the double sum, so the first form is also $\sum_{i < j} w_{ij} (f_i - f_j)^2$. For a graph without weights it is the form of @prop:laplacian-form. The form is small when $f$ takes close values at the two ends of each heavy edge.

## The spectra

::: theorem thm:spc-laplacians (Properties of the three Laplacians)
Let $W$ be a similarity graph with all degrees positive.

1. $L$ and $L_{\mathrm{sym}}$ are positive semidefinite.
2. For $\lambda \in \mathbb{R}$ and $u \ne 0$, these are equivalent: $L_{\mathrm{rw}} u = \lambda u$; $L_{\mathrm{sym}} (D^{1/2} u) = \lambda D^{1/2} u$; $L u = \lambda D u$. So $L_{\mathrm{rw}}$ has the eigenvalues of $L_{\mathrm{sym}}$, all real and nonnegative.
3. $L \mathbf{1} = 0$, $L_{\mathrm{rw}} \mathbf{1} = 0$ and $L_{\mathrm{sym}} D^{1/2} \mathbf{1} = 0$.
4. Let the graph have the connected components $A_1, \dots, A_k$. Then 0 is an eigenvalue of each of the three matrices with multiplicity $k$. The null space of $L$ and of $L_{\mathrm{rw}}$ is spanned by the indicator vectors $\mathbf{1}_{A_1}, \dots, \mathbf{1}_{A_k}$, and that of $L_{\mathrm{sym}}$ by $D^{1/2} \mathbf{1}_{A_1}, \dots, D^{1/2} \mathbf{1}_{A_k}$.
:::

::: proof
Part 1 follows from @prop:spc-quadratic-forms, since both forms are sums of nonnegative terms.

For part 2, multiply $L_{\mathrm{rw}} u = \lambda u$ by the invertible matrix $D$ to get $L u = \lambda D u$. Put $u = D^{-1/2} v$ and multiply by $D^{-1/2}$ to get $D^{-1/2} L D^{-1/2} v = \lambda v$. Each step can be reversed. So $L_{\mathrm{rw}} = D^{-1/2} L_{\mathrm{sym}} D^{1/2}$ is similar to $L_{\mathrm{sym}}$, and it has the same eigenvalues, which are real and nonnegative by part 1.

For part 3, row $i$ of $L \mathbf{1}$ is $d_i - \sum_j w_{ij} = 0$. Then $L_{\mathrm{rw}} \mathbf{1} = D^{-1} L \mathbf{1} = 0$, and part 2 with $u = \mathbf{1}$ gives the third claim.

For part 4, let $L f = 0$. Then $0 = f^{\mathsf T} L f = \frac12 \sum_{i, j} w_{ij} (f_i - f_j)^2$, so $f_i = f_j$ whenever $w_{ij} > 0$. Along a path the value stays the same, so $f$ is constant on each component, and $f$ is a combination of the $\mathbf{1}_{A_m}$. Conversely each $\mathbf{1}_{A_m}$ has $(f_i - f_j)^2 = 0$ on every edge, and a positive semidefinite matrix with $f^{\mathsf T} L f = 0$ has $L f = 0$. The $k$ indicator vectors have disjoint supports, so they are independent. Since $L$ is symmetric, the multiplicity of 0 is the dimension $k$ of its null space. Part 2 carries this null space to $L_{\mathrm{rw}}$ with the same vectors, and to $L_{\mathrm{sym}}$ through $D^{1/2}$. The matrix $L_{\mathrm{rw}}$ is similar to the symmetric $L_{\mathrm{sym}}$, so it is diagonalizable, and its multiplicity of 0 is also $k$.
:::

::: lean thm:spc-laplacians
:::

Part 4 is @thm:laplacian-components with weights. It is the fact behind the whole chapter: the null space knows the groups when no edge joins them.

We number the eigenvalues from the smallest, $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$. The number $\lambda_j$ always refers to a named matrix. By part 2, $D^{1/2} \mathbf{1}$ is an eigenvector of $L_{\mathrm{sym}}$ for $\lambda_1 = 0$. The minimax principle (@thm:man-courant-fischer) gives $\lambda_2(L_{\mathrm{sym}})$ as the least value of $v^{\mathsf T} L_{\mathrm{sym}} v / v^{\mathsf T} v$ over $v \ne 0$ orthogonal to $D^{1/2} \mathbf{1}$. Put $v = D^{1/2} g$. Then
$$ \lambda_2(L_{\mathrm{sym}}) = \min \Big\{ R(g) : g \ne 0, \ g^{\mathsf T} D \mathbf{1} = 0 \Big\}, \qquad R(g) = \frac{g^{\mathsf T} L g}{g^{\mathsf T} D g} = \frac{\sum_{i < j} w_{ij} (g_i - g_j)^2}{\sum_i d_i g_i^2} . $$ {#eq:spc-lambda2}

The constraint $g^{\mathsf T} D \mathbf{1} = \sum_i d_i g_i = 0$ says that $g$ has mean 0 when each vertex counts with its degree. The minimum is attained at the eigenvectors of $L_{\mathrm{rw}}$ for $\lambda_2$. We call $R(g)$ the Rayleigh quotient of $g$ for the graph.

::: proposition prop:spc-spectrum-range (The range of the spectra)
The eigenvalues of $L_{\mathrm{sym}}$ and of $L_{\mathrm{rw}}$ lie in $[0, 2]$. The eigenvalues of $L$ lie in $[0, 2 d_{\max}]$, where $d_{\max}$ is the largest degree.
:::

::: proof
For real numbers $(a - b)^2 \le (a - b)^2 + (a + b)^2 = 2a^2 + 2b^2$. Apply this to each term of the first form of @prop:spc-quadratic-forms:
$$ g^{\mathsf T} L g \le \frac12 \sum_{i, j} w_{ij} (2 g_i^2 + 2 g_j^2) = 2 \sum_i d_i g_i^2 = 2 g^{\mathsf T} D g . $$
So $R(g) \le 2$ for each $g \ne 0$. The largest eigenvalue of the symmetric $L_{\mathrm{sym}}$ is the largest value of $v^{\mathsf T} L_{\mathrm{sym}} v / v^{\mathsf T} v = R(D^{-1/2} v)$ (@thm:rayleigh), so it is at most 2. The lower bound is part 1 of @thm:spc-laplacians, and $L_{\mathrm{rw}}$ has the same eigenvalues. For $L$, $g^{\mathsf T} L g \le 2 g^{\mathsf T} D g \le 2 d_{\max} g^{\mathsf T} g$.
:::

::: lean prop:spc-spectrum-range
:::

The bound 2 is attained exactly when some component of the graph is bipartite (@exr:spc-bipartite). For the karate club the eigenvalues of $L_{\mathrm{sym}}$ start with $0$, $0.1323$ and $0.2870$, and the largest is $1.7146$. The largest eigenvalue $18.1367$ of $L$ is far below the bound $2 \cdot 17 = 34$. The eigenvalues of $L$ and $L_{\mathrm{sym}}$ differ, since the degrees of the club range from 1 to 17.

## The spectrum counts the groups

When no edge joins the groups, the number of zero eigenvalues is the number of groups. When a few light edges join them, @sec:spc-perturbation shows that the eigenvalues move a little. So a spectrum with $k$ small eigenvalues and then a jump suggests $k$ groups. @fig:spc-spectrum shows this on 150 simulated points in three groups.

::: figure fig:spc-spectrum {fig=c5-spc-spectrum width=0.95}
The six smallest eigenvalues of $L_{\mathrm{sym}}$ for the Gaussian graph on 150 simulated points, 50 around each of $(0, 0)$, $(4, 0)$ and $(2, 3.4)$ with standard deviation 0.7 (seed 20261902), for four values of $\sigma$. For $\sigma = 0.7$ the eigenvalues are $0$, $0.0025$, $0.0099$ and then $0.4600$. For $\sigma = 2$ the third is $0.3972$ and the fourth $0.9049$, so the jump is smaller.
:::

A small $\sigma$ gives weak edges between the groups, and the gap after $\lambda_3$ is clear. A large $\sigma$ joins the groups more strongly, and $\lambda_2$ and $\lambda_3$ rise. To choose $k$ as the place of the largest jump $\lambda_{k + 1} - \lambda_k$ is the eigengap rule. It works for groups that are well apart, as here, and fails for the digits, whose eigenvalues rise without a clear jump at 10 (@sec:spc-algorithm).

::: check chk:spc-laplacians
1. Show that $L_{\mathrm{rw}} = D^{-1/2} L_{\mathrm{sym}} D^{1/2}$.
2. A graph has three components. What is the dimension of the null space of $L_{\mathrm{sym}}$, and what basis of it does @thm:spc-laplacians give?
3. Why is $\lambda_2(L_{\mathrm{sym}}) > 0$ for a connected graph?
:::
