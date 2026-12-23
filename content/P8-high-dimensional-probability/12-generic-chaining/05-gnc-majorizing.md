---
title: The theorem of Talagrand
---

The two halves are ready. Generic chaining bounds the supremum from above, and the partitions of Section 12.4 bound it from below.

::: theorem thm:gnc-majorizing (Majorizing measure theorem) {lean="none: far from Mathlib; it needs Slepian's inequality"}
There is a universal constant $c > 0$ such that for each centred Gaussian process $(X_t)_{t \in T}$ with the canonical metric $d$
$$ c \, \gamma_2(T, d) \le \mathbb{E} \sup_{t \in T} X_t \le 5 \, \gamma_2(T, d) . $$ {#eq:gnc-majorizing}
In particular, both numbers are finite or both are infinite.
:::

The mean of the supremum follows the rule @eq:gcp-sup-finite. The theorem is also called the **majorizing measure theorem**, after the older form with a measure that Section 12.8 gives.

::: proof
*Upper bound.* A centred Gaussian process satisfies @eq:chn-exponential for its canonical metric. By @thm:gnc-upper the mean is at most $3.5 \sqrt2 \, \gamma_2(T, d) \le 5 \gamma_2(T, d)$.

*Lower bound.* Let $F$ be the functional @eq:gnc-functional. We may assume that $F(T) < \infty$. For $s, t \in T$ we have $\mathbb{E} \max(X_s, X_t) = \mathbb{E} \max(X_s - X_t, 0) = d(s, t)/\sqrt{2\pi}$, so
$$ \Delta(T) \le \sqrt{2\pi} \, F(T) < \infty . $$
By @prop:gnc-growth $F$ satisfies the growth condition with universal constants $c_0$ and $r$. So @thm:gnc-partition gives an admissible sequence of partitions, and with the left inequality of @prop:gnc-partitions
$$ \gamma_2(T, d) \le \sup_{t \in T} \sum_{n=0}^\infty 2^{n/2} \Delta(A_n(t)) \le \Big( \frac{120 \, r}{c_0} + 6 \sqrt{2\pi} \Big) F(T) . $$
:::

The proof is not a good way to a constant. With the numerical value $c_2 = 0.479$ of Section 12.3 the number in the bracket is about $8{,}000$. In @ex:gnc-equal the ratio of $\gamma_2(T, d)$ to the mean of the supremum is only $3.2$.

## What the theorem says

For a set $T \subseteq \mathbb{R}^n$ and $X_t = \langle g, t \rangle$ the metric is $\lvert s - t \rvert$, and the mean is the Gaussian width of Section 8.6. So $w(T)$ and $\gamma_2(T, \lvert \cdot \rvert)$ are the same number up to a universal factor, in each dimension. The width is an integral over a probability space. The functional $\gamma_2$ is a minimum over finite sets of points. So the size of a Gaussian supremum is a question about distances only.

The theorem makes a lower bound as concrete as an upper bound. To show that $\mathbb{E} \sup X_t$ is at most $M$ it is enough to give one admissible sequence. By the theorem no other method can do better by more than a constant factor, because a sequence of the right size always exists. The proof even builds one, if the functional $F$ is known.

::: example ex:gnc-convex (Convex hull)
Let $T \subseteq \mathbb{R}^n$ be bounded with the convex hull $\operatorname{conv} T$. A linear function has the same supremum on both sets, so $w(\operatorname{conv} T) = w(T)$. By @eq:gnc-majorizing
$$ \gamma_2(\operatorname{conv} T, \lvert \cdot \rvert) \le C \, \gamma_2(T, \lvert \cdot \rvert) . $$
Take $T = \{\pm e_1, \ldots, \pm e_n\}$. An admissible sequence for $T$ is easy to write, and its sum has the order $\sqrt{\log n}$. The hull is the unit ball of $\ell^1$. The theorem gives an admissible sequence with a sum of the order $\sqrt{\log n}$ for this ball too, and it is not easy to write one. The statement is about distances only, but the proof goes through a Gaussian process.
:::

In $\mathbb{R}^n$ the bounds of Dudley and Sudakov together leave a factor of the order $\log n$ open (@prop:chn-two-sided). The functional $\gamma_2$ closes this gap.

::: check chk:gnc-majorizing
1. Let $\mathbb{E} \sup_t X_t < \infty$. Which conclusion about the covering numbers $N(T, d, \varepsilon)$ follows from @thm:gnc-majorizing alone?
2. Let $(X_t)$ and $(Y_t)$ be centred Gaussian processes on $T$ with the metrics $d_X \le 2 d_Y$. Compare the suprema with @thm:gnc-majorizing and with @thm:gcp-sudakov-fernique.
3. Is $\gamma_2(\operatorname{conv} T) \ge c \, \gamma_2(T)$ also true?
:::
