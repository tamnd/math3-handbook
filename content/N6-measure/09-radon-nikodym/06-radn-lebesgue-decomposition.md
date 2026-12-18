---
title: The Lebesgue decomposition
---

A measure need not be absolutely continuous with respect to $\mu$, nor singular to it. The measure $\delta_0 + m$ on $\mathbb{R}$ is neither with respect to $m$, but it is the sum of a part that is absolutely continuous and a part that is singular. This always happens.

::: theorem thm:radn-lebesgue-decomposition (Lebesgue decomposition)
Let $\mu$ and $\nu$ be σ-finite measures on $(X, \mathcal{A})$. There are unique measures $\nu_a$ and $\nu_s$ with
$$ \nu = \nu_a + \nu_s , \qquad \nu_a \ll \mu , \qquad \nu_s \perp \mu . $$
:::

::: proof
Let $\rho = \mu + \nu$, a σ-finite measure. Since $\mu \ll \rho$, @thm:radn-radon-nikodym gives $u = \frac{d\mu}{d\rho} \ge 0$. Let $S = \{u = 0\}$, and put $\nu_s(A) = \nu(A \cap S)$ and $\nu_a(A) = \nu(A \setminus S)$. Then $\mu(S) = \int_S u \, d\rho = 0$ and $\nu_s(X \setminus S) = 0$, so $\nu_s \perp \mu$. If $\mu(A) = 0$, then $\int_A u \, d\rho = 0$, so $u = 0$ $\rho$-almost everywhere on $A$ (@prop:lint-zero-ae). As $u > 0$ on $A \setminus S$, this set is $\rho$-null, hence $\nu$-null, and $\nu_a(A) = 0$. So $\nu_a \ll \mu$.

For the uniqueness, let $\nu = \lambda_a + \lambda_s$ be another such sum, with $\mu(S') = 0$ and $\lambda_s(X \setminus S') = 0$. Put $T = S \cup S'$, so $\mu(T) = 0$. For $A \in \mathcal{A}$, $\nu_a(A \cap T) = \lambda_a(A \cap T) = 0$ and $\nu_s(A \setminus T) = \lambda_s(A \setminus T) = 0$. So $\nu_s(A) = \nu(A \cap T) = \lambda_s(A)$ and $\nu_a(A) = \nu(A \setminus T) = \lambda_a(A)$.
:::

The pair $(\nu_a, \nu_s)$ is the **Lebesgue decomposition** of $\nu$ with respect to $\mu$. By @thm:radn-radon-nikodym, $\nu_a = g \cdot \mu$ for some $g \ge 0$, so
$$ \nu(A) = \int_A g \, d\mu + \nu_s(A) . $$ {#eq:radn-lebesgue-decomposition}

On the line, with $\mu = m$, the singular part splits once more. A **singular continuous measure** on $\mathbb{R}$ is a Borel measure $\lambda$ with $\lambda \perp m$ and $\lambda(\{x\}) = 0$ for every point $x$. If it is finite on bounded sets, its distribution function is continuous. The Cantor measure is one (@ex:radn-lebesgue-dirac-cantor).

::: proposition prop:radn-line-decomposition (Three parts of a measure on the line)
Let $\nu$ be a Borel measure on $\mathbb{R}$ that is finite on bounded sets. Then $\nu = \nu_{ac} + \nu_{sc} + \nu_d$, where $\nu_{ac} \ll m$, $\nu_{sc}$ is singular continuous, and $\nu_d = \sum_{x \in D} \nu(\{x\}) \delta_x$ for the countable set $D = \{x : \nu(\{x\}) > 0\}$. The three parts are unique.
:::

::: proof
The measure $\nu$ is σ-finite, since $\nu([-k, k]) < \infty$. The set $D \cap [-k, k]$ has at most $j \nu([-k, k])$ points with mass at least $\frac1j$, so $D$ is countable. Take the Lebesgue decomposition $\nu = \nu_a + \nu_s$ with respect to $m$, and put $\nu_{ac} = \nu_a$. Since $\nu_a$ gives no mass to points, the atoms of $\nu_s$ are those of $\nu$. So $\nu_d(A) = \nu_s(A \cap D)$, and $\nu_{sc}(A) = \nu_s(A \setminus D)$ is singular continuous. For the uniqueness, $\nu_{sc} + \nu_d \perp m$, so $\nu_{ac} = \nu_a$ by @thm:radn-lebesgue-decomposition, and $\nu_d$ is fixed by the masses of the points.
:::

@fig:radn-decomposition draws the three parts of one probability measure on $[0, 1]$ through their distribution functions. The jumps of $F$ give $\nu_d$, the Cantor staircase gives $\nu_{sc}$, and the smooth rest gives $\nu_{ac}$.

::: figure fig:radn-decomposition {fig=n6-radn-decomposition width=0.95}
The distribution function $F(x) = 0.4 x^2 + 0.35 c(x) + 0.15 \cdot \mathbf{1}_{[0.5, 1]}(x) + 0.1 \cdot \mathbf{1}_{[0.8, 1]}(x)$ on $[0, 1]$, with $c$ the Cantor function, and its three parts. The absolutely continuous part has the density $0.8 x$. The singular continuous part is $0.35 \mu_c$. The atomic part has the masses $0.15$ at $0.5$ and $0.1$ at $0.8$.
:::

::: check chk:radn-lebesgue-decomposition
1. Find the Lebesgue decomposition of $\nu = \delta_0 + \delta_1$ with respect to $\mu = \delta_0 + m$.
2. For the measure of @fig:radn-decomposition, find $\nu_{ac}([0, \frac12])$, $\nu_{sc}([0, \frac12])$ and $\nu_d([0, \frac12])$.
3. In the proof of the theorem, why is every $\rho$-null set also $\nu$-null?
:::
