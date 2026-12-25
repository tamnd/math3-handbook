---
title: The inequalities of FKG and Holley
---

In physics the points of $[n]$ are sites, and neighboring sites tend to be in the same state. Then the points are not independent, and Harris's inequality does not apply. This section proves positive correlation for such measures.

Take the path with the vertices $1, 2, 3$ and the edges $12$ and $23$. Give each set $S \subseteq [3]$ the weight $w(S) = 2^{e(S)}$, where $e(S)$ is the number of edges with both ends in $S$, and let $\mu(S) = w(S)/13$.

The measure of @fig:corr-fkg is not a product measure, since $w(\{1\}) \, w(\{2\}) = 1 < 2 = w(\{1, 2\}) \, w(\emptyset)$, while a product measure gives equality in @eq:corr-lsm. But it is log-supermodular. An edge with both ends in $S$ or in $T$ has both ends in $S \cup T$, and an edge with both ends in $S$ and in $T$ has both ends in $S \cap T$. So $e(S \cup T) + e(S \cap T) \ge e(S) + e(T)$, and @eq:corr-lsm holds for $w$. The events $1 \in S$ and $3 \in S$ are increasing, with $\mu = 8/13$ each, and they are positively correlated: $5/13 = 65/169 \ge 64/169$.

::: figure fig:corr-fkg {fig=d4-corr-fkg width=1}
(a) The path $1, 2, 3$. (b) The weights $w(S) = 2^{e(S)}$ on the cube $\mathcal{P}([3])$: $4$ for $123$, $2$ for $12$ and $23$, and $1$ for the other five sets, with the total $13$. The sets $13$ and $123$, which hold both $1$ and $3$, are in the accent color, and $\mu(\text{both}) = 5/13 \ge (8/13)^2$.
:::

## The FKG inequality

The following theorem is the **FKG inequality**, after Fortuin, Kasteleyn and Ginibre.

::: theorem thm:corr-fkg (The FKG inequality)
Let $n \ge 0$, let $\mu$ be a log-supermodular probability measure on $\mathcal{P}([n])$, and let $\mathbb{E}$ be the mean under $\mu$. Let $f, g \colon \mathcal{P}([n]) \to \mathbb{R}$ be both increasing or both decreasing. Then $\mathbb{E}[fg] \ge \mathbb{E}[f] \, \mathbb{E}[g]$.
:::

::: proof
For decreasing $f$ and $g$, apply the increasing case to $-f$ and $-g$. So let $f$ and $g$ be increasing.

First let $f \ge 0$ and $g \ge 0$. Put $\alpha = \mu f$, $\beta = \mu g$, $\gamma = \mu f g$ and $\delta = \mu$. For all $S, T$ we have $\mu(S) \, \mu(T) \le \mu(S \cup T) \, \mu(S \cap T)$ by @eq:corr-lsm, and $0 \le f(S) \le f(S \cup T)$ and $0 \le g(T) \le g(S \cup T)$ since $f$ and $g$ are increasing. The product of these inequalities between numbers at least $0$ is
$$ \alpha(S) \, \beta(T) = \mu(S) \mu(T) f(S) g(T) \le \mu(S \cup T) \mu(S \cap T) f(S \cup T) g(S \cup T) = \gamma(S \cup T) \, \delta(S \cap T) . $$
So @eq:corr-four-hyp holds. Take $\mathcal{A} = \mathcal{B} = \mathcal{P}([n])$ in @thm:corr-four-functions. Then $\mathcal{A} \vee \mathcal{B} = \mathcal{A} \wedge \mathcal{B} = \mathcal{P}([n])$, and @eq:corr-four reads $\mathbb{E}[f] \, \mathbb{E}[g] \le \mathbb{E}[fg] \cdot 1$.

In general, take constants $a, b$ with $f + a \ge 0$ and $g + b \ge 0$; they exist since $\mathcal{P}([n])$ is finite. The functions $f + a$ and $g + b$ are increasing, and
$$ \mathbb{E}[(f + a)(g + b)] - \mathbb{E}[f + a] \, \mathbb{E}[g + b] = \mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g] , $$
since $\mu$ has total mass $1$. The case above gives the result.
:::

::: lean thm:corr-fkg
:::

A product measure is log-supermodular (@sec:corr-four-functions), so @thm:corr-fkg contains @thm:corr-harris. As in @prop:corr-decreasing, an increasing and a decreasing function are negatively correlated under a log-supermodular measure.

The measure of @fig:corr-fkg is a small *Ising model* with a positive coupling. In general let $h_1, \dots, h_n$ be real and $J_{ij} \ge 0$ for $i < j$, and let $\mu(S)$ be proportional to $\exp\big(\sum_{i \in S} h_i + \sum_{i < j, \ i, j \in S} J_{ij}\big)$. The argument above for $e(S)$ shows that $\mu$ is log-supermodular, since each $J_{ij}$ is at least $0$. The test of the package draws $1000$ such measures with $n \le 6$, checks @eq:corr-lsm, and checks the gap for random up-sets.

## Holley's inequality

The FKG inequality compares two functions under one measure. Holley's inequality compares one function under two measures.

::: theorem thm:corr-holley (Holley's inequality)
Let $n \ge 0$, and let $\mu_1, \mu_2$ be probability measures on $\mathcal{P}([n])$ with
$$ \mu_1(S) \, \mu_2(T) \le \mu_1(S \cap T) \, \mu_2(S \cup T) \qquad \text{for all } S, T \subseteq [n] . $$ {#eq:corr-holley}
Then $\mu_1(\mathcal{U}) \le \mu_2(\mathcal{U})$ for each up-set $\mathcal{U}$, and $\sum_S \mu_1(S) f(S) \le \sum_S \mu_2(S) f(S)$ for each increasing $f$.
:::

::: proof
Let $\mathcal{U}$ be an up-set. If $\mathcal{U}$ is empty both sides are $0$, so let $\mathcal{U}$ be nonempty; then $[n] \in \mathcal{U}$. Apply @thm:corr-four-functions with $\alpha = \delta = \mu_1$, $\beta = \gamma = \mu_2$, $\mathcal{A} = \mathcal{U}$ and $\mathcal{B} = \mathcal{P}([n])$. The hypothesis @eq:corr-four-hyp is @eq:corr-holley. The joins $S \cup T$ with $S \in \mathcal{U}$ lie in $\mathcal{U}$, and $S = S \cup \emptyset$, so $\mathcal{A} \vee \mathcal{B} = \mathcal{U}$. Each set $T$ is $[n] \cap T$, so $\mathcal{A} \wedge \mathcal{B} = \mathcal{P}([n])$. Then @eq:corr-four reads $\mu_1(\mathcal{U}) \cdot 1 \le \mu_2(\mathcal{U}) \cdot 1$.

Let $f$ be increasing, with the values $t_0 < t_1 < \dots < t_r$. Then
$$ f = t_0 + \sum_{k=1}^{r} (t_k - t_{k-1}) \, \mathbf{1}_{\mathcal{U}_k} , \qquad \mathcal{U}_k = \{ S : f(S) \ge t_k \} , $$
and each $\mathcal{U}_k$ is an up-set since $f$ is increasing. The coefficients $t_k - t_{k-1}$ are positive, so the first part gives the second.
:::

::: lean thm:corr-holley
:::

Holley's inequality gives a second proof of @prop:gnp-monotone-coupling: for $p \le q$ the measures $\mu_p$ and $\mu_q$ satisfy @eq:corr-holley (@exr:corr-holley-monotone). It also gives the FKG inequality again (@exr:corr-holley-to-fkg).

::: pitfall pit:corr-holley-order (The order of the two measures)
The condition @eq:corr-holley is not symmetric: $\mu_2$, which wins on up-sets, sits at the union. On $\mathcal{P}([1])$ let $\mu = (1, 0)$ and $\nu = (1/2, 1/2)$ on $(\emptyset, \{1\})$. The pair $\mu_1 = \mu$, $\mu_2 = \nu$ satisfies the condition, and the pair $\mu_1 = \nu$, $\mu_2 = \mu$ fails it at $S = \{1\}$, $T = \emptyset$.
:::

## Distributive lattices {#sec:corr-link-d2 link=D2}

D2 defines a [[lattice-order|lattice]]: a partial order in which each pair of elements has a least upper bound, the join, and a greatest lower bound, the meet. It is *distributive* when the meet distributes over the join, as $\cap$ over $\cup$ in $\mathcal{P}([n])$. By a theorem of Birkhoff, each finite distributive lattice is isomorphic to a family of sets closed under unions and intersections. So by @exr:corr-four-sublattice the four functions theorem and the FKG inequality hold on every finite distributive lattice, with the join in place of $\cup$ and the meet in place of $\cap$ [@alon2016].

::: check chk:corr-fkg
1. Is the uniform measure on the four sets $\emptyset$, $\{1\}$, $\{2\}$, $[2]$ log-supermodular? Is the uniform measure on $\{1\}$ and $\{2\}$ log-supermodular?
2. In the proof of @thm:corr-fkg, why must $f$ and $g$ be at least $0$ before the product of the inequalities is taken?
3. Let $\mu$ be the measure of @fig:corr-fkg. Are the events $2 \in S$ and $1 \notin S$ positively or negatively correlated?
:::
