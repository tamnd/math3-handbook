---
title: Covers that can be made small
---

A compact space lets you replace an open cover by a finite one. A paracompact space lets you replace it by a locally finite one. This section shows two spaces where this fails.

G1 proved that each metric space is paracompact (@thm:metz-stone). So the spaces of this section are not metric.

## The countable ordinals and the long line

Let $\omega_1$ be the first uncountable ordinal. G1 proved that the space $[0, \omega_1)$ with its order topology is sequentially compact and not compact (@prop:tcpt-omega-one). The sets $[0, \alpha)$ with $\alpha < \omega_1$ are open and cover it, since each countable ordinal $\beta$ lies in $[0, \beta + 1)$.

::: proposition prop:pcpt-omega-one (The countable ordinals are not paracompact) {lean="none: Mathlib has the order topology on ordinals but not this cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
No refinement of the cover $\{ [0, \alpha) : \alpha < \omega_1 \}$ of $[0, \omega_1)$ is locally finite. So $[0, \omega_1)$ is not paracompact, and neither is the long line $L$.
:::

::: proof
First we show that in a sequentially compact space $X$ each locally finite family of nonempty sets is finite. Suppose that $A_1, A_2, \dots$ are distinct members of such a family, and choose $x_n \in A_n$. A subsequence of $(x_n)$ converges to some $p \in X$. Each neighbourhood of $p$ contains $x_n$ for infinitely many $n$, so it meets infinitely many members. This contradicts local finiteness at $p$.

Now let $\mathcal{V}$ be a locally finite refinement of the cover, and remove the empty set from it. By the first step $\mathcal{V}$ is finite, say $\mathcal{V} = \{ V_1, \dots, V_k \}$ with $V_i \subseteq [0, \alpha_i)$. Let $\alpha$ be the largest $\alpha_i$. Then $\bigcup \mathcal{V} \subseteq [0, \alpha)$, so $\mathcal{V}$ does not cover the point $\alpha$. This is a contradiction.

For $L$, recall from @fig:metz-long-line that the points $(\alpha, 0)$ form a closed subspace $C$ of $L$ homeomorphic to $[0, \omega_1)$. The open sets $L_\alpha = \{ p \in L : p < (\alpha, 0) \}$ cover $L$ (@fig:pcpt-opening). If $\mathcal{V}$ were a locally finite open refinement of this cover, the sets $V \cap C$ would form a locally finite refinement of the cover of $C$ by the sets $L_\alpha \cap C$, which correspond to the sets $[0, \alpha)$. The first part forbids this.
:::

## The Sorgenfrey plane

The Sorgenfrey plane $\mathbb{R}_{\ell}^2$ is Hausdorff and regular, and it is not normal (@prop:sax-sorgenfrey-plane). By Dieudonné's theorem (@thm:metz-paracompact-normal) a paracompact Hausdorff space is normal. So $\mathbb{R}_{\ell}^2$ is not paracompact.

The cover that fails is explicit. The antidiagonal $A = \{ (x, -x) \}$ is closed and discrete in $\mathbb{R}_{\ell}^2$. Each point $(x, -x)$ has the open box $[x, x + 1) \times [-x, -x + 1)$, which meets $A$ only in that point. These boxes and the set $\mathbb{R}_{\ell}^2 \setminus A$ form an open cover. Suppose that $\mathcal{V}$ is a locally finite open refinement, and let $C \subseteq A$. Each member of $\mathcal{V}$ that meets $C$ lies in a box, and each box is also closed. So the union $W$ of these members is an open set about $C$, and by @lem:metz-closure-union its closure meets $A$ only in $C$. Then $C$ and $A \setminus C$ have disjoint neighbourhoods for each $C$, and the counting in the proof of Jones's lemma (@thm:sax-jones) shows that some $C$ has none.

## Why partitions of unity need local finiteness

A partition of unity $(\varphi_i)_{i \in I}$ has a locally finite family of supports, and near each point the sum $\sum_i \varphi_i$ has only finitely many terms that are not zero. Conversely, a partition of unity gives a locally finite open cover.

Suppose that each open cover $(U_i)_{i \in I}$ of $X$ has a partition of unity $(\varphi_i)_{i \in I}$ dominated by it. Put $V_i = \{ x : \varphi_i(x) > 0 \}$. Each $V_i$ is open and lies in $\operatorname{supp} \varphi_i \subseteq U_i$. The sets $V_i$ cover $X$, since the values at $x$ have the sum $1$. They form a locally finite family, since the supports do. So $X$ is paracompact.

So for a Hausdorff space, partitions of unity dominated by all open covers exist exactly when the space is paracompact. On $[0, \omega_1)$ and on $\mathbb{R}_{\ell}^2$ some open cover has no partition of unity dominated by it.

::: check chk:pcpt-opening
1. Why does the cover $\{ [0, n) : n \in \mathbb{N} \}$ of $[0, \omega)$ have a locally finite open refinement, although no finite subcover?
2. Which step of the proof of @prop:pcpt-omega-one uses that $\omega_1$ is not a countable union of countable ordinals?
3. Is the space $[0, \omega_1]$ paracompact?
:::
