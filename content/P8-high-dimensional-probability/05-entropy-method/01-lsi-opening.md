---
title: One coordinate at a time
---

Let $f$ be a measurable real function on the product $S_1 \times \cdots \times S_n$. Fix all coordinates of $X$ except $X_i$. The mean and the variance of $f(X)$ over $X_i$ only are written $\mathbb{E}^{(i)} f(X)$ and $\operatorname{Var}^{(i)} f(X)$. They are functions of the other coordinates. Let $X^{(i)}$ be the vector $X$ in which $X_i$ is replaced by an independent copy.

In @fig:lsi-opening the function is $\lvert \varepsilon_1 + \varepsilon_2 + \varepsilon_3 \rvert$ on the cube $\{-1, 1\}^3$. The mean in one direction is the mean of the two ends of an edge.

::: figure fig:lsi-opening {fig=p8-lsi-opening width=0.95 panels=2}
The function $\lvert \varepsilon_1 + \varepsilon_2 + \varepsilon_3 \rvert$ on the cube. Left: its values at the vertices. Right: its means over one coordinate, at the middle of each edge. On the thick edges the two values differ, and there the variance over the coordinate is $1$. On the thin edges it is $0$.
:::

::: theorem thm:lsi-efron-stein (Efron-Stein inequality) {lean="none: planned for two variables; the general form is not in Mathlib"}
Let $Z = f(X)$ be square integrable. Then
$$ \operatorname{Var} Z \le \sum_{i=1}^n \mathbb{E} \operatorname{Var}^{(i)} Z = \frac12 \sum_{i=1}^n \mathbb{E} \big( f(X) - f(X^{(i)}) \big)^2 . $$ {#eq:lsi-efron-stein}
If $Z_i$ is a square integrable function of the coordinates $X_j$ with $j \ne i$, then also
$$ \operatorname{Var} Z \le \sum_{i=1}^n \mathbb{E} ( Z - Z_i )^2 . $$ {#eq:lsi-leave-out}
:::

The proof of this **Efron-Stein inequality** lets the coordinates be known one after another. It writes $Z - \mathbb{E}Z$ as a sum of $n$ steps that are orthogonal, and compares each step with one variance.

::: proof
Let $\mathbb{E}_k$ be the mean over $X_{k+1}, \ldots, X_n$, with $X_1, \ldots, X_k$ fixed. So $\mathbb{E}_n Z = Z$ and $\mathbb{E}_0 Z = \mathbb{E}Z$. Put $D_k = \mathbb{E}_k Z - \mathbb{E}_{k-1} Z$. Then $Z - \mathbb{E}Z = D_1 + \cdots + D_n$. The mean of $D_k$ over $X_k$ is $0$, and $D_j$ does not contain $X_k$ if $j < k$. So $\mathbb{E} D_j D_k = 0$ for $j < k$, and $\operatorname{Var} Z = \sum \mathbb{E} D_k^2$.

By Fubini's theorem $\mathbb{E}_{k-1} Z = \mathbb{E}_k \mathbb{E}^{(k)} Z$, so $D_k = \mathbb{E}_k ( Z - \mathbb{E}^{(k)} Z )$. The square of a mean is at most the mean of the square. Therefore
$$ \mathbb{E} D_k^2 \le \mathbb{E} \big( Z - \mathbb{E}^{(k)} Z \big)^2 = \mathbb{E} \operatorname{Var}^{(k)} Z , $$
which is the inequality in @eq:lsi-efron-stein. For independent $U$ and $U'$ with the same law, $\operatorname{Var} U = \frac12 \mathbb{E} (U - U')^2$. Use this for fixed $X_j$, $j \ne i$. Finally $\operatorname{Var}^{(i)} Z \le \mathbb{E}^{(i)} (Z - z)^2$ for each number $z$. With $z = Z_i$ this gives @eq:lsi-leave-out.
:::

In @fig:lsi-opening the variance is $\frac34$ and the sum is $\frac32$. For a sum $u_1(X_1) + \cdots + u_n(X_n)$ the two sides are equal (@exr:lsi-sum).

::: example ex:lsi-eigenvalue (The largest eigenvalue)
Let $R$ be a random symmetric matrix. Its entries $r_{ij}$ with $i \le j$ are independent with values in $[-K, K]$. Let $Z = \lambda_1(R)$ be the largest eigenvalue, the maximum of $v^{\mathsf T} R v$ over the unit vectors $v$ (@thm:spectral-real). Replace $r_{ij}$ by a copy $r_{ij}'$ and call the new matrix $R'$. If $v$ is a unit eigenvector for $\lambda_1(R)$, then
$$ \lambda_1(R) - \lambda_1(R') \le v^{\mathsf T} (R - R') v = \begin{cases} 2 (r_{ij} - r_{ij}') v_i v_j & (i < j) , \\ (r_{ii} - r_{ii}') v_i^2 & (i = j) . \end{cases} $$
By symmetry $\frac12 \mathbb{E} (Z - Z')^2 = \mathbb{E} \big( (Z - Z')^+ \big)^2$, where $a^+ = \max(a, 0)$. Since $\lvert r_{ij} - r_{ij}' \rvert \le 2K$, the sum in @eq:lsi-efron-stein is at most
$$ \mathbb{E} \Big( \sum_{i < j} 16 K^2 v_i^2 v_j^2 + \sum_i 4K^2 v_i^4 \Big) \le 8K^2 \, \mathbb{E} \Big( \sum_i v_i^2 \Big)^2 = 8K^2 . $$
So $\operatorname{Var} \lambda_1(R) \le 8K^2$ for matrices of every size.
:::

Now take $n$ independent uniform points in the unit square. An increasing chain is a set of these points in which, of any two points, one has both coordinates larger. Let $L_n$ be the largest size of an increasing chain, and let $Z_i$ be this size without the point $i$. Then $L_n - Z_i$ is $0$ or $1$, and it can be $1$ only if the point $i$ is in a fixed largest chain. So
$$ \sum_{i=1}^n (L_n - Z_i) \le L_n , \qquad \operatorname{Var} L_n \le \sum_{i=1}^n \mathbb{E} (L_n - Z_i)^2 \le \mathbb{E} L_n . $$ {#eq:lsi-chain}
For $n = 10^4$ the mean in $2{,}000$ samples was $192$. So the standard deviation is about $14$ at most, and in the samples it was $4.0$.

A bound for the variance gives only $\mathbb{P}(\lvert Z - \mathbb{E}Z \rvert \ge t) \le t^{-2} \operatorname{Var} Z$. For exponential tails we need a bound for $\mathbb{E} e^{\lambda Z}$. Is there a quantity like the variance that is also at most the sum of its means over single coordinates, and that controls $\mathbb{E} e^{\lambda Z}$?

::: check chk:lsi-opening
1. Let $f(X) = X_1 X_2$ with independent random signs $X_1$, $X_2$. Compute both sides of @eq:lsi-efron-stein.
2. Why can the point $i$ be in a largest chain although $L_n - Z_i = 0$?
:::
