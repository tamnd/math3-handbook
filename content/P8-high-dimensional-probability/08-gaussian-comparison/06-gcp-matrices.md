---
title: Gaussian matrices with the right constant
---

Let $G$ be an $m \times n$ matrix with independent $N(0, 1)$ entries. Chapter 6 bounds its singular values by nets, with constants $C$ that are not computed. Comparison gives the constant $1$. The extreme singular values are (@eq:rmn-extreme)
$$ s_1(G) = \max_{\lvert x \rvert = 1} \max_{\lvert y \rvert = 1} \langle G x, y \rangle , \qquad s_n(G) = \min_{\lvert x \rvert = 1} \max_{\lvert y \rvert = 1} \langle G x, y \rangle \quad (m \ge n) , $$ {#eq:gcp-minmax}
with $x \in \mathbb{R}^n$ and $y \in \mathbb{R}^m$. We compare the variables $\langle Gx, y \rangle$, which use $mn$ Gaussian numbers, with variables that use only $n + m$ of them.

::: lemma lem:gcp-product (Two processes on pairs) {lean="none: a computation for the two theorems below"}
Let $G$, $\gamma \sim N(0, 1)$ and the standard Gaussian vectors $g$ in $\mathbb{R}^n$ and $h$ in $\mathbb{R}^m$ be independent. For $x \in \mathbb{R}^n$ and $y \in \mathbb{R}^m$ put
$$ A_{xy} = \langle G x, y \rangle + \lvert x \rvert \lvert y \rvert \gamma , \qquad B_{xy} = \lvert y \rvert \langle g, x \rangle + \lvert x \rvert \langle h, y \rangle . $$ {#eq:gcp-product}
Then $\mathbb{E} A_{xy}^2 = \mathbb{E} B_{xy}^2$ for all $(x, y)$. For all pairs $\mathbb{E} A_{xy} A_{x'y'} \ge \mathbb{E} B_{xy} B_{x'y'}$, with equality if $x = x'$ or $y = y'$.
:::

::: proof
The entries of $G$ give $\mathbb{E} \langle Gx, y \rangle \langle G x', y' \rangle = \sum_{i,j} y_i x_j y'_i x'_j = \langle x, x' \rangle \langle y, y' \rangle$. So
$$ \mathbb{E} A_{xy} A_{x'y'} - \mathbb{E} B_{xy} B_{x'y'} = \big( \lvert x \rvert \lvert x' \rvert - \langle x, x' \rangle \big) \big( \lvert y \rvert \lvert y' \rvert - \langle y, y' \rangle \big) . $$
Both factors are at least $0$ by the inequality of Cauchy and Schwarz. The first is $0$ for $x = x'$ and the second for $y = y'$.
:::

We write $a_k = \mathbb{E} \lvert g^{(k)} \rvert$ for the mean length of a standard Gaussian vector $g^{(k)}$ in $\mathbb{R}^k$. By @eq:rvd-mean-length $a_k = \sqrt2 \, \Gamma(\frac{k+1}2) / \Gamma(\frac k2)$. We have $a_k \le \sqrt k$, and the difference $\sqrt k - a_k$ falls when $k$ grows (@exr:gcp-mean-length).

::: theorem thm:gcp-gaussian-matrix (Singular values of a Gaussian matrix) {lean="none: not in Mathlib"}
Let $G$ be an $m \times n$ matrix with independent $N(0, 1)$ entries. Then $\mathbb{E} s_1(G) \le a_m + a_n \le \sqrt m + \sqrt n$. If $m \ge n$, then
$$ \sqrt m - \sqrt n \le a_m - a_n \le \mathbb{E} s_n(G) \le \mathbb{E} s_1(G) \le \sqrt m + \sqrt n . $$ {#eq:gcp-gaussian-matrix}
Each of the events $s_1(G) \ge \sqrt m + \sqrt n + t$ and, for $m \ge n$, $s_n(G) \le \sqrt m - \sqrt n - t$ has at most the probability $e^{-t^2/2}$ for $t \ge 0$.
:::

::: proof
Let $E \subseteq S^{n-1}$ and $F \subseteq S^{m-1}$ be finite and nonempty. By @lem:gcp-product and @thm:gcp-slepian
$$ \mathbb{E} \max_{x \in E, y \in F} \langle Gx, y \rangle = \mathbb{E} \max_{x \in E, y \in F} A_{xy} \le \mathbb{E} \max_{x \in E, y \in F} B_{xy} \le \mathbb{E} \lvert g \rvert + \mathbb{E} \lvert h \rvert = a_n + a_m . $$
In the first step we removed the common summand $\gamma$, which has mean $0$. Let $E$ and $F$ grow to countable dense subsets of the spheres. By @prop:gcp-suprema the left side tends to $\mathbb{E} s_1(G)$.

For the lower bound we use @thm:gcp-gordon with the rows $x \in E$ and the columns $y \in F$. The table $B$ has the role of $X$ in that theorem, and $A$ has the role of $Y$. The variances agree. Inside a row $x = x'$, and the distances agree. For two rows the covariance of $A$ is at least that of $B$, so the distances of $B$ are at least those of $A$. This is hypothesis 3. Hence
$$ \mathbb{E} \min_{x \in E} \langle g, x \rangle + \mathbb{E} \max_{y \in F} \langle h, y \rangle = \mathbb{E} \min_{x \in E} \max_{y \in F} B_{xy} \le \mathbb{E} \min_{x \in E} \max_{y \in F} \langle Gx, y \rangle . $$ {#eq:gcp-gordon-finite}
Let $E$ and $F$ grow as before. For each matrix $G$ the function $(x, y) \mapsto \langle Gx, y \rangle$ is uniformly continuous on the compact set $S^{n-1} \times S^{m-1}$, so the random variables converge to the ones for the full spheres. They are bounded by $\lVert G \rVert_F$, $\lvert g \rvert$ and $\lvert h \rvert$, and dominated convergence gives $-a_n + a_m \le \mathbb{E} s_n(G)$. Since $\sqrt k - a_k$ falls, $\sqrt m - a_m \le \sqrt n - a_n$, which is the first inequality in @eq:gcp-gaussian-matrix.

For the tails we use $\lvert s_i(G) - s_i(G') \rvert \le \lVert G - G' \rVert \le \lVert G - G' \rVert_F$ (@lem:weyl-singular). So $s_1$ and $s_n$ are $1$-Lipschitz functions of the $mn$ entries, and @thm:lsi-herbst bounds $\mathbb{P}(s_1 \ge \mathbb{E} s_1 + t)$ and $\mathbb{P}(s_n \le \mathbb{E} s_n - t)$ by $e^{-t^2/2}$.
:::

::: figure fig:gcp-matrices {fig=p8-gcp-matrices width=0.85}
The extreme singular values of one Gaussian $m \times 100$ matrix for each of $13$ values of $m$ from $100$ to $1{,}300$. The solid curves are $\sqrt m + \sqrt{100}$ and $\sqrt m - \sqrt{100}$, the dashed curve is $\sqrt m$.
:::

@fig:gcp-matrices shows the singular values near the two bounds. For $m = 1{,}000$ and $n = 100$ the interval from $21.6$ to $41.6$ widened by $3$ on each side holds all singular values with a probability of at least $1 - 2 e^{-9/2} \ge 0.97$.

## Chevet's inequality {#sec:gcp-chevet}

The proof of the upper bound uses only the lengths of the points. So it also works for other sets. For a bounded nonempty set $S$ we write $r(S) = \sup_{y \in S} \lvert y \rvert$.

::: theorem thm:gcp-chevet (Chevet's inequality) {lean="none: not in Mathlib"}
Let $T \subseteq \mathbb{R}^n$ and $S \subseteq \mathbb{R}^m$ be bounded and nonempty. Suppose that both sets hold the point $0$, or that each set lies on a sphere around $0$. Then
$$ \mathbb{E} \sup_{x \in T, \, y \in S} \langle Gx, y \rangle \le r(S) \, \mathbb{E} \sup_{x \in T} \langle g, x \rangle + r(T) \, \mathbb{E} \sup_{y \in S} \langle h, y \rangle . $$ {#eq:gcp-chevet}
:::

This is **Chevet's inequality**. For unit spheres it is the bound for $\mathbb{E} s_1(G)$. For the unit balls of two norms it bounds the mean norm of a random linear map.

::: proof
For finite sets $E \subseteq T$ and $F \subseteq S$ let $M = \max_{E \times F} \langle Gx, y \rangle$ and let $(x^*, y^*)$ be the first pair of a fixed list of $E \times F$ that reaches it. This pair is a function of $G$ and so independent of $\gamma$. Hence $\mathbb{E} \lvert x^* \rvert \lvert y^* \rvert \gamma = 0$ and
$$ \mathbb{E} M = \mathbb{E} \big( \langle G x^*, y^* \rangle + \lvert x^* \rvert \lvert y^* \rvert \gamma \big) \le \mathbb{E} \max_{E \times F} A_{xy} \le \mathbb{E} \max_{E \times F} B_{xy} $$
by @lem:gcp-product and @thm:gcp-slepian. Next, $B_{xy} \le \lvert y \rvert \sup_T \langle g, x \rangle + \lvert x \rvert \sup_S \langle h, y \rangle$. If $0 \in T$ and $0 \in S$, then both suprema are at least $0$, and this is at most $r(S) \sup_T \langle g, x \rangle + r(T) \sup_S \langle h, y \rangle$. If the sets lie on spheres, then $\lvert x \rvert = r(T)$ and $\lvert y \rvert = r(S)$, and the same bound holds. Take the means and then the supremum over $E$ and $F$ (@eq:gcp-sup-finite).
:::

For a set without the point $0$ we can add this point. The suprema on the right are then replaced by their positive parts.

::: check chk:gcp-matrices
1. Which sets $T$ and $S$ in @thm:gcp-chevet give the mean of the largest entry of $G$, and which bound follows?
2. Why does the upper bound in @thm:gcp-gaussian-matrix not need $m \ge n$?
:::
