---
title: Three uses
---

In each use the matrix that we see is a sum of independent matrices, and its mean is the matrix that we want.

*A random graph.* Let the edges $\{i, j\}$ of a graph on $n$ vertices be independent with the probabilities $p_{ij}$, and let $A$ be the [[adjacency-matrix|adjacency matrix]]. For $G(n, p)$ all $p_{ij}$ are $p$, and the expected degree is $d = (n - 1)p$.

::: proposition prop:mci-graph (The adjacency matrix is near its mean) {lean="none: rests on the matrix Bernstein inequality"}
Let $d > 0$ be the largest expected degree, $d = \max_i \sum_j p_{ij}$, and let $0 < \delta \le 1$. Then
$$ \mathbb{P}\big( \lVert A - \mathbb{E} A \rVert \ge \delta d \big) \le 2n \, e^{-3 \delta^2 d/8} . $$ {#eq:mci-graph}
So if $d \ge \frac{16}{3} \delta^{-2} \log n$, then $\lVert A - \mathbb{E} A \rVert < \delta d$ with a probability of at least $1 - \frac2n$.
:::

::: proof
For $i < j$ let $B_{ij} = e_i e_j^{\mathsf T} + e_j e_i^{\mathsf T}$, and let $a_{ij}$ be the entries of $A$. The matrices $X_{ij} = (a_{ij} - p_{ij}) B_{ij}$ are independent with mean $0$, their sum is $A - \mathbb{E} A$, and $\lVert X_{ij} \rVert \le 1$. Since $B_{ij}^2 = e_i e_i^{\mathsf T} + e_j e_j^{\mathsf T}$, the matrix $\sum_{i<j} \mathbb{E} X_{ij}^2$ is diagonal with the entries $\sum_j p_{ij} (1 - p_{ij}) \le d$. So $\sigma^2 \le d$. For $\sigma = 0$ we have $A = \mathbb{E} A$ almost surely. Otherwise @thm:mci-bernstein with $t = \delta d$ has the exponent $-\frac{\delta^2 d}{2(1 + \delta/3)} \le -\frac38 \delta^2 d$.
:::

Some lower bound on $d$ is needed. By @prop:sgv-degrees, for a fixed $d$ and each integer $k \ge 0$ some vertex $i$ of $G(n, p)$ has the degree $k$ with a probability that tends to $1$. Then $\lVert A \rVert \ge \lvert A e_i \rvert = \sqrt k$, although $\lVert \mathbb{E} A \rVert = d$. So $\lVert A - \mathbb{E} A \rVert \ge \sqrt k - d$, which is larger than $\delta d$ for a large $k$. In the simulation of @fig:mci-graph the bound is between $2$ and $2.4$ times the mean.

::: figure fig:mci-graph {fig=p8-mci-graph width=0.85}
The mean of $\lVert A - \mathbb{E} A \rVert / d$ for $20$ random graphs $G(400, p)$ each, against the expected degree $d$ on a logarithmic axis: the dots. The solid line is $2/\sqrt d$. The dashed line is the bound @eq:mci-expectation with $\sigma^2 = d$ and $M = 1$, divided by $d$. It is cut at the top.
:::

*A sampled product.* Let $B$ be an $m \times K$ matrix with the columns $b_k$ and $C$ a $K \times n$ matrix with the rows $c_k^{\mathsf T}$, both not $0$. Then $BC = \sum_k b_k c_k^{\mathsf T}$. For a large $K$ we take a random sample of the $K$ terms, where long vectors get a larger probability,
$$ p_k = \frac12 \Big( \frac{\lvert b_k \rvert^2}{\lVert B \rVert_F^2} + \frac{\lvert c_k \rvert^2}{\lVert C \rVert_F^2} \Big) . $$ {#eq:mci-sampling}

::: proposition prop:mci-product (A product from a sample) {lean="none: rests on the matrix Bernstein inequality"}
Let $J_1, \ldots, J_N$ be independent with $\mathbb{P}(J_i = k) = p_k$, and let $P = \frac1N \sum_{i \le N} b_{J_i} c_{J_i}^{\mathsf T} / p_{J_i}$. Let $r$ be the larger one of $r(BB^{\mathsf T})$ and $r(CC^{\mathsf T})$, and $L = \log(m + n)$. Then $\mathbb{E} P = BC$ and
$$ \mathbb{E} \lVert P - BC \rVert \le \Big( \sqrt{\frac{4rL}{N}} + \frac{2rL}{3N} \Big) \lVert B \rVert \lVert C \rVert . $$ {#eq:mci-product}
:::

::: proof
Let $Z = b_J c_J^{\mathsf T}/p_J$. The mean of $Z$ is $\sum_{p_k > 0} b_k c_k^{\mathsf T} = BC$. By the inequality of the two means $p_k \ge \lvert b_k \rvert \lvert c_k \rvert / (\lVert B \rVert_F \lVert C \rVert_F)$, so $\lVert Z \rVert \le \lVert B \rVert_F \lVert C \rVert_F \le r \lVert B \rVert \lVert C \rVert$. Next, $p_k \ge \lvert c_k \rvert^2/(2 \lVert C \rVert_F^2)$ gives
$$ \mathbb{E} ZZ^{\mathsf T} = \sum_{p_k > 0} \frac{\lvert c_k \rvert^2}{p_k} b_k b_k^{\mathsf T} \preceq 2 \lVert C \rVert_F^2 \, BB^{\mathsf T} , $$
with a norm of at most $2r \lVert B \rVert^2 \lVert C \rVert^2$, and $\mathbb{E} Z^{\mathsf T} Z$ has the same bound. The matrices $X_i = \frac1N (Z_i - BC)$ have $\lVert X_i \rVert \le \frac{2r}{N} \lVert B \rVert \lVert C \rVert$, and $\mathbb{E} X_i X_i^{\mathsf T} \preceq \frac{1}{N^2} \mathbb{E} ZZ^{\mathsf T}$. So $\sigma^2 \le \frac{2r}{N} \lVert B \rVert^2 \lVert C \rVert^2$ in @cor:mci-rectangular.
:::

So if $N$ is at least a constant times $r \log(m + n)/\eta^2$, then the mean error is at most $\eta \lVert B \rVert \lVert C \rVert$ for $0 < \eta \le 1$. The number $K$ does not occur.

::: example ex:mci-columns (A sample of $1{,}000$ columns)
Let $B$ have $100$ rows, $C = B^{\mathsf T}$, and let the effective rank of $BB^{\mathsf T}$ be $5$. For $N = 1{,}000$ and $L = \log 200$ the bound is $0.3255 + 0.0177 = 0.3432$ times $\lVert B \rVert^2$.
:::

@fig:mci-product shows the error of such samples for growing $N$.

::: figure fig:mci-product {fig=p8-mci-product width=0.85}
The error $\lVert P - BB^{\mathsf T} \rVert / \lVert B \rVert^2$ against $N$, both axes logarithmic, for a $100 \times 2{,}000$ matrix $B$ with the effective rank $5$. Dots: the mean of $20$ samples. Dashed: the bound @eq:mci-product.
:::

The bound is larger than these means by a factor between $3.8$ and $4.4$.

*A table with missing entries.* Let $A$ be an $m \times n$ matrix of the rank $r \ge 1$ with entries $\lvert a_{ij} \rvert \le a$. Here $r$ is the rank and not the effective rank. We see each entry with the probability $q$, independently of the others. Let $Y$ have the entry $a_{ij}/q$ at the seen places and $0$ at the others. Then $\mathbb{E} Y = A$. Let $\hat A$ be the sum of the first $r$ terms in the [[svd|singular value decomposition]] of $Y$.

::: proposition prop:mci-completion (A low-rank matrix from some entries) {lean="none: rests on the matrix Bernstein inequality"}
Let $0 < q \le 1$, $L = \log(m + n)$, and let $n \ge m$. Then
$$ \mathbb{E} \lVert \hat A - A \rVert_F \le 2 \sqrt{2r} \, a \Big( \sqrt{\frac{2nL}{q}} + \frac{L}{3q} \Big) . $$ {#eq:mci-completion}
:::

::: proof
The matrices $X_{ij} = (y_{ij} - a_{ij}) e_i e_j^{\mathsf T}$ are independent with mean $0$ and the sum $Y - A$. Their norms are at most $a/q$. The mean of $(y_{ij} - a_{ij})^2$ is $a_{ij}^2 (\frac1q - 1) \le a^2/q$, so $\sum X_{ij} X_{ij}^{\mathsf T}$ and $\sum X_{ij}^{\mathsf T} X_{ij}$ have diagonal means with entries of at most $na^2/q$. By @cor:mci-rectangular $\mathbb{E} \lVert Y - A \rVert$ is at most the number $a(\cdots)$ in @eq:mci-completion. By @thm:eckart-young $\hat A$ is a nearest matrix to $Y$ of a rank of at most $r$, so $\lVert \hat A - A \rVert \le \lVert \hat A - Y \rVert + \lVert Y - A \rVert \le 2 \lVert Y - A \rVert$. The matrix $Y$ has finitely many values, so $\hat A$ is random for any choice of the decomposition. The rank of $\hat A - A$ is at most $2r$, so its Frobenius norm is at most $\sqrt{2r}$ times its norm.
:::

For $m = n$ divide by $n$. For $nq \ge L$ the root of the mean square of the errors of the entries has a mean of at most $Ca \sqrt{rL/(nq)}$. This is small against $a$ when the mean number $qn^2$ of seen entries is large against $rn \log n$. A matrix of rank $r$ has about $2rn$ free parameters. The proposition does not find $A$ exactly. From a few entries no method can find $A = e_1 e_1^{\mathsf T}$, and exact results have hypotheses that exclude such a matrix [@candes2009].

::: check chk:mci-uses
1. Which $M$ and $\sigma^2$ does @thm:mci-bernstein have for $G(n, \frac12)$, and what is $\lVert \mathbb{E} A \rVert$?
2. Why is it no fault that the bound @eq:mci-product does not contain $K$?
3. What are $Y$ and $\hat A$ for $q = 1$? Compare with the bound.
:::
