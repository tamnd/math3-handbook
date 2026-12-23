---
title: The inequality of Sudakov and Fernique
---

The mean of a maximum depends only on the canonical metric, by @eq:gcp-polar. So a comparison of means should need no hypothesis on the variances. This is true, and the proof uses a smooth function in place of the maximum.

For $\beta > 0$ and $x \in \mathbb{R}^n$ let
$$ F_\beta(x) = \frac1\beta \log \sum_{i=1}^n e^{\beta x_i} , \qquad \max_i x_i \le F_\beta(x) \le \max_i x_i + \frac{\log n}{\beta} . $$ {#eq:gcp-smooth}
The two bounds hold since the sum is at least its largest term and at most $n$ times this term. @fig:gcp-smooth shows $F_\beta$ for two numbers.

::: figure fig:gcp-smooth {fig=p8-gcp-smooth width=0.8}
The maximum of $x$ and $0$ (solid line) and the functions $F_\beta(x, 0) = \frac1\beta \log(e^{\beta x} + 1)$ for $\beta = 1$ (dashed curve) and $\beta = 3$ (dotted curve). The distance is largest at $x = 0$, where it is $(\log 2)/\beta$.
:::

::: theorem thm:gcp-sudakov-fernique (Sudakov-Fernique inequality) {lean="none: not in Mathlib"}
Let $X$ and $Y$ be centred Gaussian vectors in $\mathbb{R}^n$ with $\lVert X_i - X_j \rVert_{L^2} \le \lVert Y_i - Y_j \rVert_{L^2}$ for all $i$ and $j$. Then
$$ \mathbb{E} \max_i X_i \le \mathbb{E} \max_i Y_i . $$ {#eq:gcp-sudakov-fernique}
If $(X_t)_{t \in T}$ and $(Y_t)_{t \in T}$ are centred Gaussian processes on a nonempty set $T$ with $d_X \le d_Y$, then $\mathbb{E} \sup_T X_t \le \mathbb{E} \sup_T Y_t$. Both sides can be infinite.
:::

This is the **Sudakov-Fernique inequality**.

::: proof
We may take $X$ and $Y$ independent. Put $p_i(x) = e^{\beta x_i} / \sum_l e^{\beta x_l}$, so that $p_i > 0$ and $\sum_i p_i = 1$. The derivatives of $F_\beta$ are
$$ \partial_i F_\beta = p_i , \qquad \partial_i \partial_i F_\beta = \beta (p_i - p_i^2) , \qquad \partial_i \partial_j F_\beta = - \beta p_i p_j \quad (i \ne j) . $$
They are bounded, and $\lvert F_\beta(x) \rvert \le \lvert x \rvert + (\log n)/\beta$. So we can use @lem:gcp-interpolation for $\phi(u) = \mathbb{E} F_\beta(Z_u)$. With $D = \Sigma^X - \Sigma^Y$ and $p_i = \sum_j p_i p_j$ we get
$$ \sum_{i,j} D_{ij} \, \partial_i \partial_j F_\beta = \beta \Big( \sum_i D_{ii} p_i - \sum_{i,j} D_{ij} p_i p_j \Big) = \frac\beta2 \sum_{i,j} ( D_{ii} + D_{jj} - 2 D_{ij} ) \, p_i p_j . $$
The last bracket is $\lVert X_i - X_j \rVert_{L^2}^2 - \lVert Y_i - Y_j \rVert_{L^2}^2 \le 0$. So $\phi' \le 0$ on $(0, 1)$, and $\mathbb{E} F_\beta(X) \le \mathbb{E} F_\beta(Y)$. By @eq:gcp-smooth
$$ \mathbb{E} \max_i X_i \le \mathbb{E} F_\beta(X) \le \mathbb{E} F_\beta(Y) \le \mathbb{E} \max_i Y_i + \frac{\log n}\beta , $$
and $\beta \to \infty$ gives @eq:gcp-sudakov-fernique. For processes the inequality holds for each finite $F \subseteq T$, and @eq:gcp-sup-finite gives the claim.
:::

The theorem compares only means. If all variables $X_i$ are equal to $2 g_1$, then all distances of $X$ are $0$. But for large $\tau$ the event $\{ 2 g_1 > \tau \}$ is more probable than $\{ \max(g_1, g_2) > \tau \}$. So there is no comparison in law.

::: example ex:gcp-contraction (Contractions of the coordinates)
Let $T \subseteq \mathbb{R}^n$ be nonempty, and let $\psi_i : \mathbb{R} \to \mathbb{R}$ satisfy $\lvert \psi_i(a) - \psi_i(b) \rvert \le \lvert a - b \rvert$. Then
$$ \mathbb{E} \sup_{t \in T} \sum_{i=1}^n g_i \psi_i(t_i) \le \mathbb{E} \sup_{t \in T} \sum_{i=1}^n g_i t_i . $$ {#eq:gcp-contraction}
Indeed the square of the distance of $s$ and $t$ on the left is $\sum_i (\psi_i(s_i) - \psi_i(t_i))^2 \le \lvert s - t \rvert^2$. For instance we may replace each coordinate $t_i$ by $\lvert t_i \rvert$ or by $\min(t_i, 1)$.
:::

::: check chk:gcp-sudakov-fernique
1. All distances of a centred Gaussian vector $X$ in $\mathbb{R}^n$ are at most $a$. Bound $\mathbb{E} \max_i X_i$ by the mean of the maximum of $n$ independent standard variables.
2. Where does the proof use that $\sum_i p_i = 1$?
:::
