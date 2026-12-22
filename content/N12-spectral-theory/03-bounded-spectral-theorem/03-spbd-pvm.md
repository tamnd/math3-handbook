---
title: Projection-valued measures
---

For a matrix, $A = \sum_j \lambda_j P_j$, and the projections $P_j$ add up over sets of eigenvalues: $E(\Omega) = \sum_{\lambda_j \in \Omega} P_j$ is the projection onto the sum of the eigenspaces with eigenvalues in $\Omega$. This set function is the object that survives for operators without eigenvectors.

::: definition def:spbd-pvm (Projection-valued measure)
Let $X$ be $\mathbb{R}$ or $\mathbb{C}$. A **projection-valued measure** on $X$ is a map $E$ from the Borel sets of $X$ to the orthogonal projections on $\mathcal{H}$ with $E(\emptyset) = 0$, $E(X) = I$, and
$$ E \Big( \bigcup_{n} \Omega_n \Big) x = \sum_{n} E(\Omega_n) x \qquad \text{for every } x \in \mathcal{H} $$ {#eq:spbd-pvm}
when $\Omega_1, \Omega_2, \dots$ are disjoint. The series converges in the norm of $\mathcal{H}$. It is also called a resolution of the identity. Its support is the complement of the union of the open sets $U$ with $E(U) = 0$.
:::

Two rules follow. First, $E(\Omega \cap \Omega') = E(\Omega) E(\Omega')$, so the values of $E$ commute. For disjoint $\Omega$ and $\Omega'$, $P = E(\Omega)$ and $Q = E(\Omega')$ have the projection $P + Q$ as their sum, so $\lVert P y \rVert^2 + \lVert Q y \rVert^2 = \langle y, (P + Q) y \rangle \le \lVert y \rVert^2$. With $y = Q x$ this gives $\lVert P Q x \rVert^2 \le 0$, so $PQ = 0$. In general write $\Omega$ and $\Omega'$ as disjoint unions of $\Omega \cap \Omega'$ with $\Omega \setminus \Omega'$ and with $\Omega' \setminus \Omega$, and multiply out. Second, for each $x$,
$$ \mu^E_x(\Omega) = \langle x, E(\Omega) x \rangle = \lVert E(\Omega) x \rVert^2 $$
is a finite positive measure of total mass $\lVert x \rVert^2$, countably additive by @eq:spbd-pvm, and $\mu^E_{x, y}(\Omega) = \langle x, E(\Omega) y \rangle$ is a complex measure.

::: proposition prop:spbd-pvm-integral (Integral against a projection-valued measure)
Let $E$ be a projection-valued measure, and let $f$ be a bounded Borel function. There is exactly one operator $\int f \, dE \in B(\mathcal{H})$ with
$$ \Big\langle x, \Big( \int f \, dE \Big) y \Big\rangle = \int f \, d\mu^E_{x, y} \qquad \text{for all } x, y . $$
For a simple function $f = \sum_j c_j \chi_{\Omega_j}$ it is $\sum_j c_j E(\Omega_j)$. The map $f \mapsto \int f \, dE$ is linear and multiplicative, $\int \overline{f} \, dE = (\int f \, dE)^*$, and
$$ \Big\lVert \Big( \int f \, dE \Big) x \Big\rVert^2 = \int |f|^2 \, d\mu^E_x , \qquad \Big\lVert \int f \, dE \Big\rVert \le \sup |f| . $$ {#eq:spbd-pvm-norm}
:::

The proof is @exr:spbd-pvm-integral: check everything for simple functions with the two rules above, and pass to uniform limits.

If the support $L$ of $E$ is bounded, it is compact, and $E(X \setminus L) = 0$, since $X \setminus L$ is a countable union of open sets $U$ with $E(U) = 0$. For a continuous $f$ on $X$, such as $\lambda$ or $z$, the integral $\int f \, dE$ then means $\int f \chi_L \, dE$. By @eq:spbd-pvm-norm the same operator comes from any compact set that carries $E$.

::: example ex:spbd-pvm-multiplication
On $L^2[0, 1]$ let $E(\Omega)$ be the multiplication by $\chi_\Omega$. Each $E(\Omega)$ is an orthogonal projection, and @eq:spbd-pvm holds by dominated convergence in $L^2$. For $f \in L^2[0, 1]$, $\mu^E_f(\Omega) = \int_\Omega |f|^2 \, dx$, and $\int g \, dE = M_g$ for bounded Borel $g$, since the two sides have the same form $\int g \, \overline{u} v \, dx$. In particular $\int \lambda \, dE(\lambda) = M_x$. The support of $E$ is $[0, 1]$, but $E(\{\lambda\}) = 0$ for every $\lambda$.
:::

The function $\lambda \mapsto \langle x, E((-\infty, \lambda]) x \rangle$ is the distribution function of $\mu^E_x$. For a matrix it is a staircase with jumps $\lVert P_j x \rVert^2$ at the eigenvalues, and for @ex:spbd-pvm-multiplication with $f = 1$ it is the ramp $\lambda$ on $[0, 1]$ (@fig:spbd-pvm).

::: figure fig:spbd-pvm {fig=n12-spbd-pvm width=0.95}
The distribution functions $\lambda \mapsto \langle x, E((-\infty, \lambda]) x \rangle$. (a) For $\operatorname{diag}(0.2, 0.5, 0.5, 0.9)$ and $x = \frac12 (1, 1, 1, 1)$: a staircase with jumps $\frac14, \frac12, \frac14$. (b) For $M_x$ on $L^2[0, 1]$ and the function $1$: the ramp $\lambda$, with no jumps.
:::

::: pitfall
The series @eq:spbd-pvm converges for each $x$, not in operator norm. In @ex:spbd-pvm-multiplication, $[0, 1]$ is the disjoint union of $\{0\}$ and the intervals $(2^{-n}, 2^{1-n}]$, but the partial sums differ from $I$ by $E([0, 2^{-N}])$, which has norm $1$ for every $N$.
:::

::: check chk:spbd-pvm
1. Show that $E(\mathbb{R} \setminus \Omega) = I - E(\Omega)$ and that $E(\Omega) \le E(\Omega')$, in the sense of the quadratic forms, when $\Omega \subseteq \Omega'$.
2. For $A = \operatorname{diag}(0, 1, 1)$ and $x = (1, 1, 1)$, find $\langle x, E((-\infty, \lambda]) x \rangle$ for all $\lambda$.
:::
