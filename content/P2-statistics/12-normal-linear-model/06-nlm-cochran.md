---
title: Cochran's theorem
---

The total sum of squares $\lVert\mathbf{Z}\rVert^2 = \mathbf{Z}^{\mathsf T}I\mathbf{Z}$ of a standard normal vector is often split into several pieces, one for each source of variation in the data. **Cochran's theorem** gives a test by counting: if the ranks of the pieces add to $n$, the pieces are independent and chi-squared. No matrix products need to be checked.

## The theorem

::: theorem thm:nlm-cochran (Cochran's theorem)
Let $\mathbf{Z}$ be a standard normal vector in $\mathbb{R}^n$, and let $A_1, \dots, A_k$ be symmetric $n \times n$ matrices with
$$ A_1 + A_2 + \dots + A_k = I_n , \qquad r_i = \operatorname{rank} A_i . $$
If $r_1 + r_2 + \dots + r_k = n$, then:

1. each $A_i$ satisfies $A_i^2 = A_i$, and $A_iA_j = 0$ for $i \ne j$;
2. the forms $Q_i = \mathbf{Z}^{\mathsf T}A_i\mathbf{Z}$ are independent, and $Q_i \sim \chi^2(r_i)$.

Conversely, if every $A_i$ satisfies $A_i^2 = A_i$, then $r_1 + \dots + r_k = n$.
:::

::: proof
Let $L_i$ be the column space of $A_i$, a subspace of dimension $r_i$. For every $\mathbf{x} \in \mathbb{R}^n$,
$$ \mathbf{x} = I_n\mathbf{x} = A_1\mathbf{x} + \dots + A_k\mathbf{x} , \qquad A_i\mathbf{x} \in L_i , $$ {#eq:nlm-cochran-split}
so $\mathbb{R}^n = L_1 + \dots + L_k$. The dimensions add to $n = \dim\mathbb{R}^n$, so the sum is direct by @thm:inv-direct-sum-many: every vector has exactly one decomposition $\mathbf{x} = \mathbf{x}_1 + \dots + \mathbf{x}_k$ with $\mathbf{x}_i \in L_i$.

Fix $j$ and a vector $\mathbf{x} \in L_j$. One decomposition of $\mathbf{x}$ has $\mathbf{x}$ in place $j$ and $\mathbf{0}$ elsewhere. Another is @eq:nlm-cochran-split. By uniqueness, $A_j\mathbf{x} = \mathbf{x}$ and $A_i\mathbf{x} = \mathbf{0}$ for $i \ne j$. Now let $\mathbf{y}$ be any vector and apply this to $\mathbf{x} = A_j\mathbf{y} \in L_j$: we get $A_jA_j\mathbf{y} = A_j\mathbf{y}$ and $A_iA_j\mathbf{y} = \mathbf{0}$. This holds for every $\mathbf{y}$, which proves part 1.

By part 1 each $A_i$ is a symmetric matrix with $A_i^2 = A_i$, so $Q_i \sim \chi^2(r_i)$ by @thm:nlm-idempotent-chi-squared. It is also the projection matrix onto $L_i$ (@prop:orth-projection-matrix), and $A_iA_j = 0$ makes $L_j$ orthogonal to $L_i$, as in the proof of @prop:nlm-craig. The vectors $A_1\mathbf{Z}, \dots, A_k\mathbf{Z}$ are then independent by @cor:sdist-independent-projections, and so are the squared lengths $Q_i = \lVert A_i\mathbf{Z}\rVert^2$. This proves part 2.

For the converse, the rank of a projection matrix equals its [[trace]] (@thm:sdist-projection-chi-squared). So $\sum_i r_i = \sum_i \operatorname{tr}A_i = \operatorname{tr}I_n = n$.
:::

::: lean thm:nlm-cochran
:::

The proof uses only linear algebra until the last step. Rank additivity forces the pieces into mutually orthogonal subspaces, and then the normal law makes orthogonal pieces independent. @fig:nlm-cochran draws the split.

::: figure fig:nlm-cochran {fig=p2-nlm-cochran width=1}
Cochran's split for a one-way layout with $k = 3$ groups of 4, so $n = 12$. The space $\mathbb{R}^{12}$ is the orthogonal direct sum of the line of $\mathbf{1}$ (dimension 1), the space of group effects orthogonal to $\mathbf{1}$ (dimension 2) and the space of deviations within groups (dimension 9). The squared length of the data vector splits in the same way into three independent sums of squares.
:::

## The condition on the ranks

The condition $\sum_i r_i = n$ cannot be dropped. Take $k = 2$ and $A_1 = A_2 = \frac12 I_n$. The two matrices add to $I_n$, but each has rank $n$, so the ranks add to $2n$. The forms $Q_1 = Q_2 = \frac12\lVert\mathbf{Z}\rVert^2$ are equal, so they are not independent, and $\frac12\chi^2(n)$ is not a chi-squared law.

The ranks of symmetric matrices that add to $I_n$ always add to at least $n$, because the column spaces must span $\mathbb{R}^n$. The theorem says that the smallest possible total forces the best possible structure.

## The noncentral form

Most applications have data $\mathbf{Y} \sim \mathcal{N}_n(\boldsymbol{\mu}, \sigma^2 I_n)$ rather than a standard normal vector. Put $\mathbf{Y} = \boldsymbol{\mu} + \sigma\mathbf{Z}$. Under the conditions of @thm:nlm-cochran, the vectors $A_i\mathbf{Y} = A_i\boldsymbol{\mu} + \sigma A_i\mathbf{Z}$ are still independent, since they are functions of the independent vectors $A_i\mathbf{Z}$. By part 4 of @prop:nlm-noncentral-mean,
$$ \frac{\mathbf{Y}^{\mathsf T}A_i\mathbf{Y}}{\sigma^2} \sim \chi^2\Big(r_i, \frac{\boldsymbol{\mu}^{\mathsf T}A_i\boldsymbol{\mu}}{\sigma^2}\Big) , \qquad i = 1, \dots, k , $$ {#eq:nlm-cochran-noncentral}
and these forms are independent. A piece is central exactly when $A_i\boldsymbol{\mu} = \mathbf{0}$, that is, when the mean has no component in $L_i$.

## Two splits

For two nested linear models with column spaces $L_0 \subset L$, of dimensions $p_0 < p$, let $P_0$ and $H$ be the hat matrices. Then
$$ I_n = P_0 + (H - P_0) + (I_n - H) , $$ {#eq:nlm-three-pieces}
with the ranks $p_0$, $p - p_0$ and $n - p$, which add to $n$. The middle matrix projects onto the part of $L$ orthogonal to $L_0$, and $\mathbf{Y}^{\mathsf T}(H - P_0)\mathbf{Y} = \lVert\hat{\mathbf{y}} - \hat{\mathbf{y}}_0\rVert^2$ is the leg of the triangle of @fig:nlm-opening. @sec:nlm-f-test builds the $F$ test from this split.

::: example ex:nlm-one-way-cochran (The one-way layout)
Take $k$ groups with $n_i$ observations each, $n = \sum_i n_i$, and $Y_{ij} = \mu_i + \varepsilon_{ij}$ with independent $\mathcal{N}(0, \sigma^2)$ errors. Let $L_0$ be the line of $\mathbf{1}$ and $L$ the span of the $k$ group indicators. Then @eq:nlm-three-pieces is the split
$$ \sum_{i,j} Y_{ij}^2 = n\bar{Y}^2 + \sum_i n_i(\bar{Y}_i - \bar{Y})^2 + \sum_{i,j}(Y_{ij} - \bar{Y}_i)^2 , $$
with the ranks $1$, $k - 1$ and $n - k$. The last piece is always central: $\frac{1}{\sigma^2}\sum_{i,j}(Y_{ij} - \bar Y_i)^2 \sim \chi^2(n - k)$. The middle piece is central when all $\mu_i$ are equal. Otherwise, by @eq:nlm-cochran-noncentral, it has the noncentrality $\frac{1}{\sigma^2}\sum_i n_i(\mu_i - \bar\mu)^2$, where $\bar\mu = \frac1n\sum_i n_i\mu_i$. The ratio of the two pieces, each divided by its rank, is the $F$ statistic of the [[one-way-anova|one-way analysis of variance]], and the split of the last two pieces is @thm:anova-decomposition. Chapter 11 proved their laws directly (@thm:anova-f-null).
:::

William Cochran published the theorem in 1934, in a paper on the laws of quadratic forms in normal variables with applications to the analysis of covariance [@cochran1934]. Fisher had used such splits in the analysis of variance, which had two chapters in his book of 1925 [@fisher1925]. Cochran gave the general reason why they work.

::: check chk:nlm-cochran
1. A split of $\mathbb{R}^{20}$ has three symmetric pieces with the ranks 1, 4 and 15. What laws do the three forms have under a standard normal $\mathbf{Z}$?
2. Can three symmetric matrices with the ranks 2, 2 and 2 add to $I_5$? Can they satisfy the conclusion of the theorem?
3. In @ex:nlm-one-way-cochran with $k = 4$ groups of 6, give the three ranks.
:::
