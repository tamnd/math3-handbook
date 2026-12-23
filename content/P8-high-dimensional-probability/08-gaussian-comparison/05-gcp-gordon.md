---
title: Gordon's inequality
---

The smallest singular value of a matrix is a minimum over $x$ of a maximum over $y$ (Section 8.6). So we want to compare such numbers too. Let $X = (X_{ij})$ be a table of random variables with $m$ rows and $n$ columns, that together form a centred Gaussian vector in $\mathbb{R}^{mn}$. In each row we take the maximum, and then the minimum over the rows. The number $\min_i \max_j X_{ij}$ grows when the entries of a row move apart, and it falls when the rows move apart. **Gordon's inequality** makes this exact.

::: theorem thm:gcp-gordon (Gordon's inequality) {lean="none: not in Mathlib"}
Let $X$ and $Y$ be centred Gaussian tables with $m$ rows and $n$ columns such that for all $i, k \le m$ and $j, l \le n$

1. $\mathbb{E} X_{ij}^2 = \mathbb{E} Y_{ij}^2$;
2. $\lVert X_{ij} - X_{il} \rVert_{L^2} \le \lVert Y_{ij} - Y_{il} \rVert_{L^2}$ inside a row;
3. $\lVert X_{ij} - X_{kl} \rVert_{L^2} \ge \lVert Y_{ij} - Y_{kl} \rVert_{L^2}$ for two rows $i \ne k$.

Then $\min_i \max_j X_{ij}$ is below $\min_i \max_j Y_{ij}$ in law, and
$$ \mathbb{E} \min_i \max_j X_{ij} \le \mathbb{E} \min_i \max_j Y_{ij} . $$ {#eq:gcp-gordon}
:::

::: proof
We may take $X$ and $Y$ independent. Fix $\tau \in \mathbb{R}$, let $\chi$ be the function in the proof of @thm:gcp-slepian, and put $\chi_r(s) = \chi(r(s - \tau))$ for $r > 0$. For a table $x$ of numbers let
$$ q_i(x) = 1 - \prod_{j=1}^n \chi_r(x_{ij}) , \qquad f(x) = \prod_{i=1}^m q_i(x) . $$
Then $0 \le q_i \le 1$, and $f$ and its derivatives of the orders $1$ and $2$ are bounded. Since $\chi_r \ge 0$ and $\chi_r' \le 0$, each $\partial_{ij} q_i$ is at least $0$, where $\partial_{ij}$ is the derivative in $x_{ij}$. The signs of the second derivatives are:

- Inside a row, for $j \ne l$, the derivative $\partial_{ij} \partial_{il} q_i = - \chi_r'(x_{ij}) \, \chi_r'(x_{il}) \prod_{h \ne j, l} \chi_r(x_{ih})$ is at most $0$. The other factors of $f$ are at least $0$, so $\partial_{ij} \partial_{il} f \le 0$.
- For two rows $i \ne k$ the derivative $\partial_{ij} \partial_{kl} f$ is the product of $\partial_{ij} q_i \ge 0$, $\partial_{kl} q_k \ge 0$ and the other $q_h \ge 0$. So it is at least $0$.

Since the variances agree, hypotheses 2 and 3 say that $\mathbb{E} X_{ij} X_{il} \ge \mathbb{E} Y_{ij} Y_{il}$ and $\mathbb{E} X_{ij} X_{kl} \le \mathbb{E} Y_{ij} Y_{kl}$ for $i \ne k$. So each term of the sum in @eq:gcp-interpolation is at most $0$, and the terms with the same entry twice are $0$. Hence $\mathbb{E} f(X) \le \mathbb{E} f(Y)$.

For $r \to \infty$ the product $\prod_j \chi_r(x_{ij})$ tends to $1$ if $\max_j x_{ij} \le \tau$ and to $0$ otherwise. So $f$ tends to the indicator function of $\{ \min_i \max_j x_{ij} > \tau \}$, and dominated convergence gives
$$ \mathbb{P}\big( \min_i \max_j X_{ij} > \tau \big) \le \mathbb{P}\big( \min_i \max_j Y_{ij} > \tau \big) . $$ {#eq:gcp-gordon-law}
The means exist, since the absolute value of each side of @eq:gcp-gordon is at most the sum of all $\mathbb{E} \lvert X_{ij} \rvert$ or $\mathbb{E} \lvert Y_{ij} \rvert$.
:::

A table with one row has no hypothesis 3, and the theorem is then the statement of @thm:gcp-slepian on the law of the maximum. A table with one column has no real hypothesis 2. There the minimum is smaller when the variables are farther apart, which is Slepian's inequality for $-X$ and $-Y$.

::: example ex:gcp-table (Three tables of two rows and two columns)
Let $g_1, \ldots, g_4$ be independent standard Gaussian variables. Take the tables
$$ X = \begin{pmatrix} g_1 & g_1 \\ g_2 & g_2 \end{pmatrix} , \qquad Y = \begin{pmatrix} g_1 & g_2 \\ g_3 & g_4 \end{pmatrix} , \qquad W = \begin{pmatrix} g_1 & g_2 \\ g_1 & g_2 \end{pmatrix} . $$
From $X$ to $Y$ the entries of a row move apart and nothing changes between rows. So $X$ and $Y$ satisfy the hypotheses. From $Y$ to $W$ the entries of a column come together, so $Y$ and $W$ satisfy them too. The means of $\min_i \max_j$ are $\mathbb{E} \min(g_1, g_2) = -0.564$ for $X$, $0.099$ for $Y$ by a numerical integration, and $\mathbb{E} \max(g_1, g_2) = 0.564$ for $W$.
:::

::: pitfall pit:gcp-rows (The direction of the hypotheses)
The direction in hypothesis 3 is opposite to the one in hypothesis 2. If all distances of $X$ are at most those of $Y$, then nothing follows for the minimum of the maxima. In @ex:gcp-table the distances of $X$ are at most those of $Y$, and the distances of $W$ are too. But the number for $X$ is smaller than the one for $Y$, and the number for $W$ is larger.
:::

::: check chk:gcp-gordon
1. What do we get from @thm:gcp-gordon for $\mathbb{E} \max_i \min_j X_{ij}$, if we use the tables $-X$ and $-Y$?
2. Tables with one entry satisfy hypotheses 2 and 3. Show that @eq:gcp-gordon-law fails for them if the variances are different.
:::
