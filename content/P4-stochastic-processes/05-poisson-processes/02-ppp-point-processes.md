---
title: Point processes
---

A list of points has an order, which has no meaning here. The counts $N(A)$ of the points in the sets $A$ keep what matters. They also handle two points at the same place.

::: definition def:ppp-point-process (Point process)
Let $S$ be a nonempty Polish space with the Borel sets $\mathcal{B}(S)$. Let $\kappa$ be a random variable with values in $\{0, 1, 2, \ldots\} \cup \{\infty\}$, and let $X_1, X_2, \ldots$ be random elements of $S$ on the same probability space. Put
$$ N(A) = \sum_{i=1}^{\kappa} \mathbf{1}_A(X_i) , \qquad A \in \mathcal{B}(S) . $$ {#eq:ppp-counts}
Suppose that there are Borel sets $S_1 \subseteq S_2 \subseteq \cdots$ with $\bigcup_n S_n = S$ and $N(S_n) < \infty$ almost surely for each $n$. Then the family $N = (N(A))_{A \in \mathcal{B}(S)}$ is a **point process** on $S$, and $X_1, \ldots, X_\kappa$ are its points.
:::

::: lean def:ppp-point-process
:::

For each $\omega$, the map $A \mapsto N(A)$ is a sum of unit point masses $\sum_{i \le \kappa} \delta_{X_i}$, so it is a measure. A point process is a random counting measure. For a measurable $f \colon S \to [0, \infty]$ the integral is the sum over the points,
$$ \int f \, dN = \sum_{i=1}^{\kappa} f(X_i) , $$ {#eq:ppp-integral}
and it is a random variable with values in $[0, \infty]$. The sets $S_n$ allow infinitely many points in all, for example on $\mathbb{R}$, but finitely many in each piece.

## The counts fix the law

In the language of Chapter 1, $N$ is a stochastic process. Its index set is not a set of times but the family $\mathcal{B}(S)$, and its state space is $E = \{0, 1, 2, \ldots\} \cup \{\infty\}$. So its law is a probability on $E^{\mathcal{B}(S)}$. The Laplace functional of $N$ is the map
$$ L_N(f) = \mathbb{E}\Big[\exp\Big(-\int f \, dN\Big)\Big] , \qquad f \colon S \to [0, \infty] \text{ measurable} , $$ {#eq:ppp-laplace-functional}
with $e^{-\infty} = 0$.

::: proposition prop:ppp-law (The counts of disjoint sets fix the law) {lean="none: the proof that the counts on finitely many sets fix the law needs a pi-system argument on the space of measures, a long argument that is not in Lean yet"}
Let $N$ and $N'$ be point processes on $S$, perhaps on different probability spaces. The following are equivalent:

1. $N$ and $N'$ have the same law;
2. for all $k$ and all disjoint Borel sets $A_1, \ldots, A_k$, the vectors $(N(A_1), \ldots, N(A_k))$ and $(N'(A_1), \ldots, N'(A_k))$ have the same law;
3. $L_N(f) = L_{N'}(f)$ for each measurable $f \ge 0$.

In this case $\int f \, dN$ and $\int f \, dN'$ have the same law for each measurable $f \ge 0$.
:::

::: proof
*From 1 to 3, and the last claim.* If $f = \sum_j a_j \mathbf{1}_{A_j}$ is simple, then $\int f \, dN = \sum_j a_j N(A_j)$ is a function of finitely many counts, so its law is the same for $N'$. For a general $f$ take simple $f_n \uparrow f$ (@thm:mfn-simple-approx). For each $\omega$, $\int f_n \, dN \uparrow \int f \, dN$ by monotone convergence (@thm:mct-monotone). So for each real $t$ the events $\{\int f_n \, dN > t\}$ increase to $\{\int f \, dN > t\}$, and $\mathbb{P}(\int f \, dN > t)$ is the same for $N'$. The laws of the integrals agree, and hence so do the values of $L_N$ and $L_{N'}$.

*From 3 to 2.* Let $A_1, \ldots, A_k$ be disjoint, let $s_1, \ldots, s_k \in (0, 1)$, and take $f = \sum_j (-\ln s_j) \mathbf{1}_{A_j}$. Then
$$ L_N(f) = \mathbb{E}\big[s_1^{N(A_1)} \cdots s_k^{N(A_k)}\big] = \sum_{n_1, \ldots, n_k} \mathbb{P}(N(A_1) = n_1, \ldots, N(A_k) = n_k) \, s_1^{n_1} \cdots s_k^{n_k} , $$
with the sum over finite $n_j$, since $s_j^\infty = 0$. A power series that vanishes on $(0, 1)$ has the coefficients $0$. Use this for one variable at a time. So the probabilities of finite values agree for $N$ and $N'$. The same holds for each part of the list $A_1, \ldots, A_k$. The probability that some counts have given finite values and the others are infinite is a combination of such terms. For example, $\mathbb{P}(N(A_1) = n, N(A_2) = \infty) = \mathbb{P}(N(A_1) = n) - \sum_m \mathbb{P}(N(A_1) = n, N(A_2) = m)$.

*From 2 to 1.* Let $B_1, \ldots, B_m$ be any Borel sets. They cut $S$ into at most $2^m$ disjoint pieces, the nonempty intersections of the sets $B_i$ or their complements. Each $N(B_i)$ is the sum of the counts of the pieces in $B_i$. So $(N(B_1), \ldots, N(B_m))$ is a fixed function of the counts of disjoint sets, and its law is the same for $N'$. The finite-dimensional distributions agree, and @prop:kext-fdd-determine gives $\mu_N = \mu_{N'}$.
:::

## The mean count

::: definition def:ppp-intensity (Intensity measure)
The **intensity measure** of a point process $N$ on $S$ is $\Lambda(A) = \mathbb{E}[N(A)] \in [0, \infty]$, for $A \in \mathcal{B}(S)$.
:::

::: lean def:ppp-intensity
:::

It is a measure: for disjoint $A_1, A_2, \ldots$ we have $N(\bigcup_j A_j) = \sum_j N(A_j)$ for each $\omega$, and the expectation of a sum of nonnegative variables is the sum of the expectations. When $S = \mathbb{R}^d$ and $\Lambda$ has a density $\lambda(x)$, the value $\lambda(x) \, dx$ is the mean number of points in a small cell $dx$ at $x$. Clarke's squares suggest the constant density $537/144 \approx 3.73$ hits for each square kilometre.

::: example ex:ppp-binomial-process (A fixed number of points)
Let $X_1, \ldots, X_n$ be independent with the law $\mu$, and let $\kappa = n$. Then $N(A) \sim \operatorname{Bin}(n, \mu(A))$, so $\Lambda = n \mu$. For disjoint sets $A_1, \ldots, A_k$ that cover $S$, the counts have the multinomial law
$$ \mathbb{P}(N(A_1) = n_1, \ldots, N(A_k) = n_k) = \frac{n!}{n_1! \cdots n_k!} \, \mu(A_1)^{n_1} \cdots \mu(A_k)^{n_k} , \qquad n_1 + \cdots + n_k = n . $$ {#eq:ppp-multinomial}
:::

The intensity does not fix the law. Take $n = 2$ and a law $\mu$ that is not a point mass, and compare the points $X_1, X_2$ with the points $X_1, X_1$. Both processes have $\Lambda = 2\mu$. In the first, $N(A) = 1$ has positive probability when $0 < \mu(A) < 1$. In the second, $N(A)$ is always $0$ or $2$.

::: check chk:ppp-point-processes
1. Let $N$ be a point process. Show that $\mathbb{P}(N(A) = 0) = \lim_{t \to \infty} L_N(t \mathbf{1}_A)$ for each Borel set $A$.
2. Find $L_N(f)$ for the process of @ex:ppp-binomial-process.
3. Let $U$ be uniform on $[0, 1)$, and let the points of $N$ be $U + n$ for $n \in \mathbb{Z}$. Show that the intensity is Lebesgue measure. Are the counts in $[0, \frac12)$ and $[1, \frac32)$ independent?
:::
