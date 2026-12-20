---
title: Beth numbers and the sizes of analysis
---

The alephs list the infinite cardinals in order, one after another. The power set gives another list, which climbs by the steps $\kappa \mapsto 2^\kappa$. This section defines that list, the beth numbers, and finds the sizes of the sets of analysis on its first rungs.

## The beth numbers

::: definition def:crd-beth (Beth number)
By recursion on the ordinal $\alpha$, let

1. $\beth_0 = \aleph_0$;
2. $\beth_{\alpha + 1} = 2^{\beth_\alpha}$;
3. $\beth_\lambda = \sup \{\beth_\alpha : \alpha < \lambda\}$ for a limit ordinal $\lambda$.

The cardinal $\beth_\alpha$ is the **beth number** with index $\alpha$.
:::

::: lean def:crd-beth
:::

So $\beth_1 = 2^{\aleph_0} = \mathfrak{c}$, and $\beth_2 = 2^{\mathfrak{c}}$. The letter $\beth$ is the second letter of the Hebrew alphabet, after $\aleph$. By Cantor's theorem, $\beth_\alpha < \beth_{\alpha + 1}$, and the map $\alpha \mapsto \beth_\alpha$ is a normal function, as with the alephs.

By induction on $\alpha$, $\aleph_\alpha \le \beth_\alpha$. The case $\alpha = 0$ is an equation. If $\aleph_\alpha \le \beth_\alpha$, then $\aleph_{\alpha + 1}$ is the least cardinal larger than $\aleph_\alpha$, and $\beth_{\alpha + 1} > \beth_\alpha \ge \aleph_\alpha$. So $\aleph_{\alpha + 1} \le \beth_{\alpha + 1}$. Limits take suprema on both sides.

The *generalized continuum hypothesis* says that $\aleph_\alpha = \beth_\alpha$ for each $\alpha$, that is, $2^{\aleph_\alpha} = \aleph_{\alpha + 1}$. ZFC proves neither this statement nor its negation. Chapter 8 says what ZFC does prove about the powers $2^\kappa$.

## The sizes of analysis

The sets of analysis sit on the first three rungs of the beth ladder, as @fig:crd-beth-ladder shows. We have $|\mathbb{N}| = |\mathbb{Q}| = \beth_0$, and $|\mathbb{R}| = |\mathbb{R}^n| = \beth_1$, by @prop:crd-continuum. The sets of the next rung are the sets of all functions and of all subsets.

::: figure fig:crd-beth-ladder {fig=f3-crd-beth-ladder width=1}
The beth numbers $\beth_0$, $\beth_1$ and $\beth_2$, each with sets of analysis of that size. Each rung is the power set of the rung below it.
:::

::: proposition prop:crd-continuous-functions (The continuous functions)
The set $C(\mathbb{R})$ of the continuous functions from $\mathbb{R}$ to $\mathbb{R}$ has size $\mathfrak{c}$. The set $\mathbb{R}^{\mathbb{R}}$ of all functions from $\mathbb{R}$ to $\mathbb{R}$ has size $2^{\mathfrak{c}}$.
:::

::: proof
Two continuous functions that agree on $\mathbb{Q}$ agree everywhere. Each real $x$ is the limit of a sequence of rationals $q_n$, and $f(x) = \lim f(q_n) = \lim g(q_n) = g(x)$. So the map $f \mapsto f \restriction \mathbb{Q}$ is an injection from $C(\mathbb{R})$ into ${}^{\mathbb{Q}}\mathbb{R}$, and

$$
|C(\mathbb{R})| \le \mathfrak{c}^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0 \cdot \aleph_0} = \mathfrak{c}.
$$

The constant functions give $\mathfrak{c}$ continuous functions, so $|C(\mathbb{R})| = \mathfrak{c}$. For all functions, $|\mathbb{R}^{\mathbb{R}}| = \mathfrak{c}^{\mathfrak{c}}$, and

$$
2^{\mathfrak{c}} \le \mathfrak{c}^{\mathfrak{c}} \le (2^{\mathfrak{c}})^{\mathfrak{c}} = 2^{\mathfrak{c} \cdot \mathfrak{c}} = 2^{\mathfrak{c}},
$$

by @prop:crd-power-laws and @thm:crd-hessenberg.
:::

::: lean prop:crd-continuous-functions
:::

So $C(\mathbb{R})$ lies on the rung $\beth_1$ and $\mathbb{R}^{\mathbb{R}}$ on the rung $\beth_2$. Most functions from $\mathbb{R}$ to $\mathbb{R}$ are not continuous, in the sense of size: the continuous ones form a set of the smaller cardinal $\mathfrak{c} < 2^{\mathfrak{c}}$.

::: example ex:crd-open-sets (The open sets of $\mathbb{R}$)
Each open set $U$ of $\mathbb{R}$ is the union of the open intervals $(p, q)$ with rational ends that lie in $U$. So $U$ is fixed by the set $\{(p, q) \in \mathbb{Q}^2 : (p, q) \subseteq U\}$. This gives an injection from the open sets into $\mathcal{P}(\mathbb{Q}^2)$, a set of size $2^{\aleph_0} = \mathfrak{c}$. The open sets $(x, \infty)$ for $x \in \mathbb{R}$ are all different, so there are exactly $\mathfrak{c}$ open sets. Their complements show that there are $\mathfrak{c}$ closed sets.
:::

There are $2^{\mathfrak{c}}$ subsets of $\mathbb{R}$, so most subsets of $\mathbb{R}$ are not open, and not closed. The same count shows that there are only $\mathfrak{c}$ countable subsets of $\mathbb{R}$: each one is the range of a sequence, and there are $\mathfrak{c}^{\aleph_0} = \mathfrak{c}$ sequences.

::: check chk:crd-beth
1. Which beth number is the size of $\mathcal{P}(\mathcal{P}(\mathbb{N}))$?
2. Is $|C([0, 1])|$ smaller than, equal to or larger than $\mathfrak{c}$?
3. Under the generalized continuum hypothesis, what is $\beth_3$ as an aleph?
:::
