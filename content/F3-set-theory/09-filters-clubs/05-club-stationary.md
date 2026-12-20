---
title: Diagonal intersections and stationary sets
---

By @thm:club-club-filter, fewer than $\kappa$ clubs meet in a club. For $\kappa$ clubs this fails: the tails $\{\xi : \xi > \alpha\}$ for $\alpha < \kappa$ are clubs, and their intersection is empty. A diagonal form of the intersection repairs this. Throughout, $\kappa$ is a regular uncountable cardinal.

::: definition def:club-diagonal-intersection (Diagonal intersection)
Let $X_\alpha \subseteq \kappa$ for each $\alpha < \kappa$. The **diagonal intersection** of the sequence is
$$
\mathop{\Delta}_{\alpha < \kappa} X_\alpha = \{\xi < \kappa : \xi \in X_\alpha \text{ for each } \alpha < \xi\}.
$$ {#eq:club-diagonal}
:::

::: lean def:club-diagonal-intersection
:::

A point $\xi$ is in the diagonal intersection if it is in each set of the sequence whose index is below $\xi$. It need not be in $X_\alpha$ for $\alpha \ge \xi$. For the tails, $\xi > \alpha$ for each $\alpha < \xi$, so the diagonal intersection of the tails is all of $\kappa$. @fig:club-diagonal shows the definition as a table.

::: figure fig:club-diagonal {fig=f3-club-diagonal width=0.75}
A table with a row for each set $X_\alpha$ and a column for each $\xi$. A dot marks $\xi \in X_\alpha$. Only the cells above the diagonal $\alpha < \xi$ count, in the shaded triangle. A column $\xi$ is in the diagonal intersection, in colour, when each of its cells in the triangle has a dot.
:::

::: proposition prop:club-diagonal (Diagonal intersections of clubs)
If $C_\alpha$ is a club in $\kappa$ for each $\alpha < \kappa$, then $\Delta_{\alpha < \kappa} C_\alpha$ is a club in $\kappa$.
:::

::: proof
Let $D_\alpha = \bigcap_{\beta \le \alpha} C_\beta$. It is an intersection of fewer than $\kappa$ clubs, so it is a club by @thm:club-club-filter. The sequence $(D_\alpha)$ decreases, and $\xi \in D_\alpha$ for each $\alpha < \xi$ if and only if $\xi \in C_\beta$ for each $\beta < \xi$. So the two sequences have the same diagonal intersection $C$, and we may assume that $(C_\alpha)$ decreases.

*Closed.* Let $\xi < \kappa$ be a limit with $\sup (C \cap \xi) = \xi$, and let $\alpha < \xi$. Each $\nu \in C$ with $\alpha < \nu < \xi$ is in $C_\alpha$, by the definition of $C$. So $\sup (C_\alpha \cap \xi) = \xi$, and $\xi \in C_\alpha$ since $C_\alpha$ is closed. This holds for each $\alpha < \xi$, so $\xi \in C$.

*Unbounded.* Let $\beta < \kappa$. Let $\beta_0 = \beta$, and let $\beta_{n+1}$ be the least element of $C_{\beta_n}$ above $\beta_n$. Let $\xi = \sup_n \beta_n$. Then $\xi < \kappa$, since $\operatorname{cf} \kappa > \omega$, and $\xi$ is a limit. Let $\alpha < \xi$, and take $n$ with $\alpha < \beta_n$. For each $m \ge n$, $\beta_{m+1} \in C_{\beta_m} \subseteq C_\alpha$, since the sequence decreases. So $\sup (C_\alpha \cap \xi) = \xi$ and $\xi \in C_\alpha$. Thus $\xi \in C$, and $\xi > \beta$.
:::

::: lean prop:club-diagonal
:::

A club meets each other club. The sets with this property are the subject of the rest of the chapter.

::: definition def:club-stationary (Stationary set)
A set $S \subseteq \kappa$ is **stationary** in $\kappa$ if $S \cap C \ne \emptyset$ for each club $C$ in $\kappa$.
:::

::: lean def:club-stationary
:::

Each club is stationary, since two clubs meet in a club. More generally, each set in the club filter is stationary. A set is not stationary exactly when its complement contains a club, so the nonstationary sets form the ideal dual to the club filter, the *nonstationary ideal*. If $S$ is stationary and $C$ is a club, then $S \cap C$ is stationary: for each club $D$, $S \cap C \cap D = S \cap (C \cap D) \ne \emptyset$. If a stationary set is the union of fewer than $\kappa$ sets $S_i$, then some $S_i$ is stationary. If not, take a club $C_i$ disjoint from $S_i$ for each $i$. The club $\bigcap_i C_i$ is disjoint from $S$, a contradiction.

A stationary set need not be a club, nor contain one. On $\omega_2$, the ordinals of cofinality $\omega$ give an example.

::: proposition prop:club-cof-omega-stationary (A stationary set that is not a club)
The set $S = \{\alpha < \omega_2 : \operatorname{cf} \alpha = \omega\}$ is stationary in $\omega_2$, and it is not a club.
:::

::: proof
*Stationary.* Let $C$ be a club in $\omega_2$. As $C$ is unbounded, we can choose $c_0 < c_1 < \dots$ in $C$, each $c_{n+1}$ the least element of $C$ above $c_n$. Let $\alpha = \sup_n c_n$. Then $\alpha < \omega_2$, since $\omega_2$ is regular, and $\alpha \in C$, since $C$ is closed. The set $\{c_n : n \in \omega\}$ is cofinal in $\alpha$ and has order type $\omega$, so $\operatorname{cf} \alpha = \omega$ and $\alpha \in S$.

*Not closed.* For each $\xi < \omega_1$, the ordinal $\omega \cdot (\xi + 1) = \omega \cdot \xi + \omega$ has cofinality $\omega$, so it is in $S$. These ordinals are cofinal in $\omega_1$, so $\sup (S \cap \omega_1) = \omega_1$. But $\operatorname{cf} \omega_1 = \omega_1$, so $\omega_1 \notin S$, and $S$ is not closed.
:::

The same proof, with an increasing sequence of length $\omega_1$ in place of $c_0 < c_1 < \dots$, shows that the ordinals of cofinality $\omega_1$ form a stationary set in $\omega_2$ (@exr:club-stationary-unbounded). This set is disjoint from $S$. So neither $S$ nor its complement contains a club, and the club filter on $\omega_2$ is not an ultrafilter.

::: check chk:club-stationary
1. Find $\Delta_{\alpha < \omega_1} X_\alpha$ for $X_\alpha = \{\xi : \xi > \alpha + 1\}$.
2. Is the set of the successor ordinals stationary in $\omega_1$?
3. Let $S \subseteq \omega_1$ be stationary. Show that $S \setminus A$ is stationary for each countable set $A$.
:::
