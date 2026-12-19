---
title: Regular and singular cardinals
---

By @prop:cof-cof-cof, the cofinality of an infinite cardinal $\kappa$ is an infinite cardinal at most $\kappa$. The cardinals with cofinality equal to themselves are the ones that no shorter path reaches.

::: definition def:cof-regular (Regular cardinal)
An infinite cardinal $\kappa$ is a **regular cardinal** if $\operatorname{cf} \kappa = \kappa$.
:::

::: lean def:cof-regular
:::

::: definition def:cof-singular (Singular cardinal)
An infinite cardinal $\kappa$ is a **singular cardinal** if $\operatorname{cf} \kappa < \kappa$.
:::

::: lean def:cof-singular
:::

Part 3 of @ex:cof-small says that $\aleph_0$ is regular. By @prop:cof-cof-cof, $\operatorname{cf} \alpha$ is a regular cardinal for each limit $\alpha$. In a regular cardinal, each small subset is bounded.

::: lemma lem:cof-bounded (Small subsets are bounded)
Let $\kappa$ be an infinite cardinal. Each subset $X \subseteq \kappa$ with $|X| < \operatorname{cf} \kappa$ is bounded in $\kappa$: some $\beta < \kappa$ lies above each element of $X$.
:::

::: proof
If $X$ were cofinal, its order type would be at least $\operatorname{cf} \kappa$. Then $|X| \ge \operatorname{cf} \kappa$, since $\operatorname{cf} \kappa$ is a cardinal (@prop:cof-cof-cof). So $X$ is not cofinal, and some $\beta < \kappa$ has $\gamma < \beta$ for each $\gamma \in X$.
:::

::: lean lem:cof-bounded
:::

From here on we assume the axiom of choice.

::: theorem thm:cof-successor-regular (Successor cardinals are regular)
For each infinite cardinal $\kappa$, the successor cardinal $\kappa^+$ is regular.
:::

::: proof
Let $X \subseteq \kappa^+$ be cofinal, and suppose that $|X| \le \kappa$. The ordinal $\kappa^+$ is a limit, so each $\beta < \kappa^+$ lies below some $\gamma \in X$, and $\kappa^+ = \bigcup_{\gamma \in X} \gamma$. Each $\gamma \in X$ is an ordinal below $\kappa^+$, so $|\gamma| \le \kappa$. The union bound (@thm:crd-union-bound) and @thm:crd-hessenberg give $\kappa^+ \le |X| \cdot \kappa \le \kappa \cdot \kappa = \kappa$. This is false. So each cofinal subset of $\kappa^+$ has size $\kappa^+$, and $\operatorname{cf} \kappa^+ = \kappa^+$.
:::

::: lean thm:cof-successor-regular
:::

The proof uses choice in the union bound: it picks an injection from each $\gamma \in X$ into $\kappa$. So $\aleph_{\alpha + 1}$ is regular for each ordinal $\alpha$. For a limit index, the cofinality of the aleph is that of the index.

::: proposition prop:cof-aleph-omega (Cofinality of a limit aleph)
For each limit ordinal $\alpha$, $\operatorname{cf} \aleph_\alpha = \operatorname{cf} \alpha$. In particular $\operatorname{cf} \aleph_\omega = \aleph_0$, and $\aleph_\omega$ is singular.
:::

::: proof
For a limit $\alpha$, the initial ordinal $\omega_\alpha$ is the supremum of the $\omega_\xi$ with $\xi < \alpha$. Let $X$ be a cofinal subset of $\alpha$ of type $\operatorname{cf} \alpha$. The map $\xi \mapsto \omega_\xi$ is strictly increasing, so $\{\omega_\xi : \xi \in X\}$ has the same type, and it is cofinal in $\omega_\alpha$. So $\operatorname{cf} \omega_\alpha \le \operatorname{cf} \alpha$.

For the converse, let $Y$ be a cofinal subset of $\omega_\alpha$ of type $\operatorname{cf} \omega_\alpha$. For $y \in Y$, let $h(y)$ be the least $\xi$ with $y < \omega_\xi$, which is below $\alpha$. Let $\xi < \alpha$. Some $y \in Y$ has $y \ge \omega_\xi$, and then $h(y) > \xi$. So $h$ is cofinal in $\alpha$, and @lem:cof-any-map gives $\operatorname{cf} \alpha \le \operatorname{cf} \omega_\alpha$.
:::

::: lean prop:cof-aleph-omega
:::

So $\aleph_\omega$, $\aleph_{\omega \cdot 2}$ and $\aleph_{\omega^2}$ are singular, of cofinality $\aleph_0$. The cardinal $\aleph_{\omega_1}$ is singular too, of cofinality $\aleph_1$. @fig:cof-regular-singular marks the cardinals up to $\aleph_{\omega + 1}$.

::: figure fig:cof-regular-singular {fig=f3-cof-regular-singular width=0.85}
The cardinals $\aleph_0, \aleph_1, \aleph_2, \aleph_3, \dots, \aleph_\omega, \aleph_{\omega+1}$ with their cofinalities. The cardinal $\aleph_0$ and the successor cardinals are regular. The hollow point $\aleph_\omega$ is singular, with cofinality $\aleph_0$.
:::

::: remark rem:cof-weakly-inaccessible (Regular limit cardinals)
Let $\alpha$ be a limit, and suppose that $\aleph_\alpha > \aleph_0$ is regular. Then $\aleph_\alpha = \operatorname{cf} \alpha \le \alpha \le \aleph_\alpha$, so $\alpha = \aleph_\alpha$. Such a cardinal is weakly inaccessible. If ZFC is consistent, then ZFC does not prove that one exists. We do not prove this here.
:::

::: check chk:cof-regular
1. Is $\aleph_{17}$ regular? Is $\aleph_{\omega + 5}$? Is $\aleph_{\omega^2}$?
2. Find $\operatorname{cf} \aleph_{\omega_1 + \omega}$.
3. Where does the proof of @thm:cof-successor-regular use the axiom of choice?
:::
