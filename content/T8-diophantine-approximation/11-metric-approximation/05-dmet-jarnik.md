---
title: Exact dimension
---

For $\tau > 2$ the set $W(\tau)$ has measure $0$, since $\sum q^{1-\tau}$ converges. A number in $W(\tau)$ for some $\tau > 2$ is called **very well approximable**. So almost no number is. But the sets $W(\tau)$ are different from each other, and the [[hausdorff-dimension|Hausdorff dimension]] shows it (@fig:dmet-dimension).

::: theorem thm:dmet-jarnik-besicovitch (Jarník and Besicovitch) {lean="none: Mathlib has dimH but not this theorem"}
For $\tau \geq 2$ the set $W(\tau)$ of the $\xi \in [0, 1)$ with $\lvert\xi - \frac aq\rvert < q^{-\tau}$ for infinitely many reduced fractions has the Hausdorff dimension $\frac2\tau$.
:::

The **Jarník-Besicovitch theorem** is from 1929 [@jarnik1929] and 1934 [@besicovitch1934]. For $\tau = 2$ the set contains every irrational number of $[0, 1)$ (T1, @prop:cfr-dirichlet), so its dimension is $1$. Let $\tau > 2$ from now on.

::: figure fig:dmet-dimension {fig=t8-dmet-dimension width=0.75}
The dimension $\frac2\tau$ of $W(\tau)$. The measure (dashed) falls from $1$ to $0$ at $\tau = 2$, but the dimension is continuous there. It tends to $0$, the dimension of the set of the [[liouville-number|Liouville numbers]].
:::

::: proof
*The upper half.* Let $s > \frac2\tau$. For each $Q$ the set $W(\tau)$ is covered by the intervals of length $2q^{-\tau}$ round the fractions $\frac aq$ with $q \geq Q$ and $0 \leq a \leq q$. For each $q$ these are at most $2q$ intervals. So
$$ \sum_{q\geq Q}2q\,(2q^{-\tau})^s \leq 2^{1+s}\sum_{q\geq Q}q^{1-\tau s} \to 0 \quad \text{for } Q \to \infty , $$ {#eq:dmet-upper}
because $\tau s > 2$. The lengths tend to $0$, so the $s$-dimensional measure is $0$, and the dimension is at most $s$.

*The lower half.* Below we construct a closed set $E \subseteq W(\tau)$ and a measure $\mu$ with $\mu(E) = 1$ such that $\mu(U) \leq 32\,h(d)$ for each closed interval $U$ of small length $d$, where $h(d) = d^{2/\tau}\log\frac1d$ (@prop:dmet-mass). Let $0 < s < \frac2\tau$. Then $h(d) \leq bd^s$ for a constant $b$ and all $d \leq 1$. A closed set of diameter $d > 0$ lies in a closed interval of length $d$, and a point has the mass $0$. So $\mu(U) \leq 32b(\operatorname{diam}U)^s$ for all closed sets $U$ of small diameter. By the mass distribution principle (N6, @thm:haus-mass-distribution) the dimension of $E$ is at least $s$, and so is the dimension of $W(\tau)$.
:::

::: example ex:dmet-cover (The exponent 4)
Let $\tau = 4$, so $\frac2\tau = \frac12$. The reduced fractions with denominators from $10$ to $100$ and intervals of length $2q^{-4}$ give $\sum\varphi(q)(2q^{-4})^{1/2} = 2.01\ldots$. The denominators from $100$ to $1000$ give $1.98\ldots$. A later start does not make the sum small. For $s = 0.6$ the two sums are $0.56\ldots$ and $0.22\ldots$, and they go on to $0$.
:::

## A Cantor set of well approximable numbers

We use a sequence $n_1 < n_2 < \dots$ of integers that grows fast. For each $k$ let
$$ \rho_k = (2n_k)^{-\tau}, \qquad g_k = \frac1{8n_k^2} . $$ {#eq:dmet-cantor-sizes}
For a reduced fraction $\frac aq$ with $n_k < q \leq 2n_k$ let $J(\frac aq)$ be the closed interval of length $\rho_k$ with center $\frac aq$. Two of these centers have a distance of at least $\frac1{4n_k^2}$. If $n_k$ is so large that $\rho_k \leq g_k$, then the gaps between the intervals $J(\frac aq)$ are at least $g_k$.

::: lemma lem:dmet-cantor (Many intervals inside an interval) {lean="none: Mathlib has no count of fractions in a short interval"}
Let $I \subseteq [0, 1]$ be a closed interval of length $\ell > 0$. If $n_k$ is large, depending on $\ell$ and $\tau$, then $I$ contains at least $\frac12\ell n_k^2$ of the intervals $J(\frac aq)$ with $n_k < q \leq 2n_k$.
:::

::: proof
Write $n$ for $n_k$. It is enough that $\frac aq$ lies in the interval $I'$ with the same center as $I$ and the length $\ell - \rho_k$. By @lem:dmet-count the interval $qI'$ contains at least $(\ell - \rho_k)\varphi(q) - 5q^{1/4}$ integers prime to $q$. Add this over $n < q \leq 2n$. The sum is at least $(\ell - \rho_k)(\Phi(2n) - \Phi(n)) - 10n^{5/4}$. Here $\Phi(2n) - \Phi(n)$ divided by $n^2$ tends to $\frac9{\pi^2} > \frac12$, and $\rho_k$ tends to $0$.
:::

*The set.* Let $E_0 = [0, 1]$ and $\rho_0 = 1$. When $E_{k-1}$ is a finite union of disjoint intervals of length $\rho_{k-1}$, choose $n_k$ so large that three things hold.

1. $n_k > e^\tau$ and $\rho_k \leq g_k$, and $n_k > 2n_{k-1}$ for $k \geq 2$.
2. Each interval of $E_{k-1}$ contains at least $m_k = \lceil\frac12\rho_{k-1}n_k^2\rceil$ of the intervals $J(\frac aq)$.
3. $\log\frac1{\rho_k} \geq 8/\rho_{k-1}$.

Choose exactly $m_k$ of them in each interval of $E_{k-1}$, and let $E_k$ be their union. The set $E = \bigcap E_k$ is closed. @fig:dmet-cantor shows the first levels. If $\xi \in E$, then for each $k \geq 1$ there is a reduced fraction with $n_k < q \leq 2n_k$ and $\lvert\xi - \frac aq\rvert \leq \frac12\rho_k < q^{-\tau}$. So $E \subseteq W(\tau)$.

::: figure fig:dmet-cantor {fig=t8-dmet-cantor width=0.95}
Three levels for $\tau = \frac52$ with the small values $n_1 = 3$, $n_2 = 30$ and $n_3 = 550$. The second and the third row show one interval of the row above, enlarged. Here all intervals are kept, not only $m_k$ of them. In the third row they are thinner than the lines.
:::

*The measure.* Give each of the $m_1\cdots m_k$ intervals of $E_k$ the mass $1/(m_1\cdots m_k)$, spread evenly. The distribution functions $F_k$ of these masses satisfy $\lvert F_{k+1} - F_k\rvert \leq 1/(m_1\cdots m_k)$, and they converge uniformly to a continuous increasing function. In this section $\mu$ is the measure that belongs to it (N6, @thm:omeas-stieltjes). It gives each interval of $E_k$ the mass $1/(m_1\cdots m_k)$, and $\mu(E) = 1$.

::: proposition prop:dmet-mass (The mass of an interval) {lean="none: this is about the Cantor set of the text"}
If $U$ is a closed interval of length $d$ with $0 < d < \rho_1$, then $\mu(U) \leq 32\,h(d)$ with $h(d) = d^{2/\tau}\log\frac1d$.
:::

::: proof
*One interval of the construction.* By the choices 2 and 3, and since $\rho_k^{2/\tau} = (2n_k)^{-2}$, an interval $J$ of $E_k$ satisfies
$$ \mu(J) \leq \frac1{m_k} \leq \frac2{\rho_{k-1}n_k^2} = \frac8{\rho_{k-1}}\,\rho_k^{2/\tau} \leq h(\rho_k) . $$ {#eq:dmet-mass-interval}
*The place of $d$.* Choose $k \geq 2$ with $\rho_k \leq d < \rho_{k-1}$. Since $d < \rho_{k-1} \leq g_{k-1}$, the interval $U$ meets at most one interval of $E_{k-1}$. There are three ranges.

1. $\rho_k \leq d < g_k$. Then $U$ meets at most one interval of $E_k$. So $\mu(U) \leq h(\rho_k)$. The derivative of $h$ is positive where $\log\frac1d > \frac\tau2$. This holds in the whole range, since $\log\frac1d > \log\frac1{g_k} > 2\log n_k > 2\tau$. So $h(\rho_k) \leq h(d)$.
2. $g_k \leq d < \frac1{32}\rho_{k-1}$. Then $U$ meets at most $1 + \frac d{g_k} \leq \frac{2d}{g_k} = 16dn_k^2$ intervals of $E_k$. Each has the part $\frac1{m_k}$ of the mass of its interval of $E_{k-1}$. So
$$ \mu(U) \leq h(\rho_{k-1})\frac{16dn_k^2}{m_k} \leq h(\rho_{k-1})\frac{32d}{\rho_{k-1}} . $$ {#eq:dmet-mass-middle}
With $x = \frac{32d}{\rho_{k-1}} < 1$ and $x \leq x^{2/\tau}$ the right side is at most $(32d)^{2/\tau}\log\frac1{\rho_{k-1}} \leq 32\,h(d)$.
3. $\frac1{32}\rho_{k-1} \leq d < \rho_{k-1}$. Then $\mu(U) \leq h(\rho_{k-1}) \leq (32d)^{2/\tau}\log\frac1{\rho_{k-1}} \leq 32\,h(d)$.
:::

So the proof of @thm:dmet-jarnik-besicovitch is complete. It gives more than the dimension: @exr:dmet-exact-order uses the logarithm in $h$.

## From measure to dimension

The two theorems on $W(\psi)$, on its measure and on its dimension, look different. Beresnevich and Velani found that the first gives the second [@beresnevichvelani2006]. For $s > 0$ let $\mathcal{H}^s$ be the $s$-dimensional Hausdorff measure (N6, @def:haus-measure).

::: theorem thm:dmet-mass-transference (Beresnevich and Velani, stated) {lean="none: the proof is not in Mathlib"}
Let $x_i$ be points of $[0, 1]$, let $r_i > 0$ tend to $0$, and let $0 < s < 1$. Suppose that almost every point of $[0, 1]$ lies in infinitely many of the intervals of radius $r_i^s$ round $x_i$. Let $L$ be the set of the points of $[0, 1]$ that lie in infinitely many of the intervals of radius $r_i$ round $x_i$. Then $\mathcal{H}^s(L) = \infty$.
:::

This is the **mass transference principle** on the line. With $r = q^{-\tau}$ and $s = \frac2\tau$ the longer intervals have the radius $q^{-2}$, and Dirichlet's theorem fills the hypothesis. So $\mathcal{H}^{2/\tau}(W(\tau)) = \infty$ for $\tau > 2$, and the lower half of @thm:dmet-jarnik-besicovitch follows in one line. We do not use this.

::: check chk:dmet-jarnik
1. Find the dimension of $W(3)$ and of $W(200)$.
2. Why does the proof of the lower half not work for $\tau = 2$?
3. Why is the choice 3 of the construction possible?
:::
