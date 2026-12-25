---
title: Cuts and their relaxations
---

A good split of a graph into two groups cuts little weight. The least cut is easy to find with a maximum flow, but it often cuts off a single vertex. This section balances the cut against the sizes of the groups and shows that the eigenvectors of @sec:spc-laplacians solve a relaxed form of the balanced problem.

## Balanced cuts

@fig:spc-cuts shows a small graph without weights. Two complete graphs on five vertices are joined by two edges, and a leaf hangs on one of them. The least cut, of weight 1, cuts off the leaf. The split that we see cuts 2 edges.

::: definition def:spc-ratio-cut (Ratio cut)
For a partition of $V$ into nonempty sets $A_1, \dots, A_k$, the **ratio cut** is
$$ \operatorname{RatioCut}(A_1, \dots, A_k) = \sum_{j = 1}^k \frac{w(A_j, \bar A_j)}{\lvert A_j \rvert} . $$
:::

::: lean def:spc-ratio-cut
:::

::: definition def:spc-normalized-cut (Normalized cut)
For a partition of $V$ into sets $A_1, \dots, A_k$ of positive volume, the **normalized cut** is
$$ \operatorname{Ncut}(A_1, \dots, A_k) = \sum_{j = 1}^k \frac{w(A_j, \bar A_j)}{\operatorname{vol} A_j} . $$
:::

::: lean def:spc-normalized-cut
:::

For two groups both are the cut times a penalty: $\operatorname{RatioCut}(A, \bar A) = w(A, \bar A) (1 / \lvert A \rvert + 1 / \lvert \bar A \rvert)$, and the same with volumes for $\operatorname{Ncut}$. For a fixed sum $\lvert A \rvert + \lvert \bar A \rvert = n$ the penalty is least when the two sizes are equal, so small groups pay. The ratio cut measures the size of a group by its vertices and the normalized cut by its edges.

::: figure fig:spc-cuts {fig=c5-spc-cuts width=0.95}
Two complete graphs on five vertices, joined by two edges, with a leaf on the left one. Left: the least cut, of weight 1, cuts off the leaf, with ratio cut 1.1 and normalized cut $46/45 = 1.0222$. Right: the two groups, with a cut of weight 2, ratio cut $11/15 = 0.7333$ and normalized cut $23/132 = 0.1742$. Both balanced cuts prefer the right split.
:::

To find the least normalized cut is NP-hard, even on grid graphs [@shimalik2000], and the least ratio cut is NP-hard too [@vonluxburg2007]. We relax the problem instead: we write the cut as a quadratic form in a vector that takes two values, and then we let the vector take any values.

## The relaxations for two groups

::: theorem thm:spc-ratio-cut-relaxation (Ratio cut relaxation)
Let $A \subset V$ with $A \ne \emptyset$ and $\bar A \ne \emptyset$, and let
$$ f_i = \sqrt{\lvert \bar A \rvert / \lvert A \rvert} \ \text{ for } i \in A, \qquad f_i = - \sqrt{\lvert A \rvert / \lvert \bar A \rvert} \ \text{ for } i \in \bar A . $$
Then $f^{\mathsf T} \mathbf{1} = 0$, $\lVert f \rVert^2 = n$ and $f^{\mathsf T} L f = n \operatorname{RatioCut}(A, \bar A)$. So $\operatorname{RatioCut}(A, \bar A) \ge \lambda_2(L)$ for every such $A$.
:::

::: proof
Write $a = \lvert A \rvert$ and $b = \lvert \bar A \rvert$, so $a + b = n$. Then $f^{\mathsf T} \mathbf{1} = a \sqrt{b / a} - b \sqrt{a / b} = \sqrt{ab} - \sqrt{ab} = 0$ and $\lVert f \rVert^2 = a (b / a) + b (a / b) = n$. In @prop:spc-quadratic-forms the edges inside $A$ or inside $\bar A$ give 0. Each edge between them gives
$$ \Big( \sqrt{b / a} + \sqrt{a / b} \Big)^2 = \frac{b}{a} + 2 + \frac{a}{b} = \frac{n}{a} + \frac{n}{b} . $$
So $f^{\mathsf T} L f = w(A, \bar A) \, n \, (1/a + 1/b) = n \operatorname{RatioCut}(A, \bar A)$. The vector $\mathbf{1}$ is an eigenvector of $L$ for $\lambda_1 = 0$, and $f$ is orthogonal to it. The minimax principle (@thm:man-courant-fischer) gives $\lambda_2(L) \le f^{\mathsf T} L f / f^{\mathsf T} f = \operatorname{RatioCut}(A, \bar A)$.
:::

::: lean thm:spc-ratio-cut-relaxation
:::

::: theorem thm:spc-ncut-relaxation (Normalized cut relaxation)
Let $A \subset V$ with $\operatorname{vol} A > 0$ and $\operatorname{vol} \bar A > 0$, and let
$$ f_i = \sqrt{\operatorname{vol} \bar A / \operatorname{vol} A} \ \text{ for } i \in A, \qquad f_i = - \sqrt{\operatorname{vol} A / \operatorname{vol} \bar A} \ \text{ for } i \in \bar A . $$
Then $f^{\mathsf T} D \mathbf{1} = 0$, $f^{\mathsf T} D f = \operatorname{vol} V$ and $f^{\mathsf T} L f = \operatorname{vol} V \operatorname{Ncut}(A, \bar A)$. So $\operatorname{Ncut}(A, \bar A) \ge \lambda_2(L_{\mathrm{sym}})$ for every such $A$.
:::

::: proof
The proof of @thm:spc-ratio-cut-relaxation applies with $a = \operatorname{vol} A$, $b = \operatorname{vol} \bar A$ and $a + b = \operatorname{vol} V$. Each sum over the vertices of a set now counts vertex $i$ with the weight $d_i$, so $f^{\mathsf T} D \mathbf{1} = a \sqrt{b / a} - b \sqrt{a / b} = 0$ and $f^{\mathsf T} D f = a (b / a) + b (a / b) = \operatorname{vol} V$. The edges between the sets give $f^{\mathsf T} L f = w(A, \bar A) \operatorname{vol} V (1 / a + 1 / b)$. So $R(f) = \operatorname{Ncut}(A, \bar A)$, and @eq:spc-lambda2 gives the bound.
:::

::: lean thm:spc-ncut-relaxation
:::

The two theorems turn a discrete problem into a quotient of quadratic forms. The least ratio cut is the least of $f^{\mathsf T} L f / f^{\mathsf T} f$ over the vectors $f \perp \mathbf{1}$ of the special two-value form. Drop the form, and the least value over all $f \perp \mathbf{1}$ is $\lambda_2(L)$, attained at a Fiedler vector. In the same way the least normalized cut relaxes to @eq:spc-lambda2, whose solution is an eigenvector $u$ of $L_{\mathrm{rw}}$, that is, a solution of $L u = \lambda D u$. This is the method of Shi and Malik [@shimalik2000].

The bound $\mu_2 \le 2 h(G)$ of D3 (@thm:gmx-cheeger) is the same relaxation. For a graph without weights and a set $X$ with $s = \lvert X \rvert \le n/2$, $\operatorname{RatioCut}(X, \bar X) = w(X, \bar X) (1/s + 1/(n - s)) \le 2 w(X, \bar X) / s$, so @thm:spc-ratio-cut-relaxation gives $\mu_2 = \lambda_2(L) \le 2 h(G)$.

The relaxed vector does not take two values, and we must round it to a split. The sign of the entries is the simplest rounding, and @sec:spc-cheeger gives one with a guarantee. The relaxation can be poor: the bounds hold, but the best split can be far above $\lambda_2$.

## The karate club again

The table compares two splits of the club: the sign of the Fiedler vector of $L$ in @sec:spc-opening, and the split that the members chose. The sizes and the volumes list the side of member 1 first.

| split | cut | sizes | volumes | RatioCut | Ncut |
| --- | --- | --- | --- | --- | --- |
| sign of the Fiedler vector | 10 | 15, 19 | 66, 90 | 1.1930 | 0.2626 |
| the clubs | 11 | 17, 17 | 81, 75 | 1.2941 | 0.2825 |

The bounds of the theorems are $\lambda_2(L) = 0.4685$ and $\lambda_2(L_{\mathrm{sym}}) = 0.1323$, well below both. The members did not choose the least cut: their split cuts one more tie than the sign split. The sign split errs on members 3 and 9, and the sweep set of @sec:spc-cheeger on member 9 only; both have many ties to both groups.

## More than two groups

For a partition $A_1, \dots, A_k$ let $H$ be the $n \times k$ matrix with $h_{ij} = 1 / \sqrt{\lvert A_j \rvert}$ for $i \in A_j$ and $h_{ij} = 0$ otherwise. Its columns are orthonormal, and the argument of @thm:spc-ratio-cut-relaxation gives $\operatorname{RatioCut}(A_1, \dots, A_k) = \operatorname{tr}(H^{\mathsf T} L H)$. Let $H$ be any matrix with $H^{\mathsf T} H = I_k$. The least value of the trace is then $\lambda_1 + \dots + \lambda_k$ of $L$, attained when the columns of $H$ are eigenvectors for these eigenvalues (@eq:eym-trace-max for $-L$, and @exr:spc-kway-ratio).

With $h_{ij} = 1 / \sqrt{\operatorname{vol} A_j}$ instead, $H^{\mathsf T} D H = I_k$ and $\operatorname{Ncut}(A_1, \dots, A_k) = \operatorname{tr}(H^{\mathsf T} L H)$. Put $T = D^{1/2} H$. Then $T^{\mathsf T} T = I_k$ and the trace is $\operatorname{tr}(T^{\mathsf T} L_{\mathrm{sym}} T)$. The relaxed problem asks for the $k$ eigenvectors of $L_{\mathrm{sym}}$ for its $k$ least eigenvalues (@exr:spc-kway-ncut). The relaxed $H$ or $T$ is not a matrix of indicator vectors, and @sec:spc-algorithm rounds it by k-means on its rows.

::: check chk:spc-cuts
1. Compute the ratio cut and the normalized cut of the split of a path on four vertices into two halves.
2. Why does the least cut, with no penalty, so often cut off a single vertex?
3. Which eigenvector solves the relaxed normalized cut problem for two groups, and which equation does it satisfy?
:::
