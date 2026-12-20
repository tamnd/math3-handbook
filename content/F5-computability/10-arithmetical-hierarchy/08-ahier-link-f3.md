---
title: "Link: jumps along the ordinals"
---

The jumps $\emptyset, \emptyset', \emptyset'', \dots$ go on past the finite levels, along the ordinals of F3. Later chapters of this volume do not depend on this section.

## Beyond the arithmetical sets {#sec:ahier-link-ordinals link=F3}

Put the finite jumps together into one set,
$$ \emptyset^{(\omega)} = \{ \pi(n, x) : x \in \emptyset^{(n)} \} . $$
Since $x \mapsto \pi(n, x)$ reduces $\emptyset^{(n)}$ to it, $\emptyset^{(\omega)}$ is not arithmetical (@thm:ahier-proper, @thm:ahier-closure). Its jump is $\emptyset^{(\omega + 1)}$, indexed by an ordinal (@def:wo-ordinal). To go on, a program needs names for larger ordinals.

A computable well-order is a well-order (@def:wo-well-order) with a decidable field and relation. The lexicographic order on $\mathbb{N} \times \mathbb{N}$ is a well-order by @prop:wo-lex-product, of order type (@def:wo-order-type) $\omega^2$: the pairs $(0, b)$ form a copy of $\omega$, then the pairs $(1, b)$, and so on. Via the pairing function (@alg:rgm-pair) it is computable (@fig:ahier-ordinals).

::: figure fig:ahier-ordinals {fig=f5-ahier-ordinals width=1.0}
The lexicographic order on $\mathbb{N} \times \mathbb{N}$. Each column is a copy of $\omega$, and the columns follow each other, so the type is $\omega^2$. Each point is labelled with its code $\pi(a, b)$.
:::

Along a computable well-order one iterates the jump, with a sum as above at limits. Kleene's $\mathcal{O}$ names the ordinals of such orders [@kleene1938], and the recursion theorem (@thm:cenum-recursion) defines the jump along a name. The sets computable in such iterated jumps are the hyperarithmetical sets. Kleene proved that they are the $\Delta^1_1$ sets of the analytical hierarchy, whose quantifiers also range over sets [@kleene1955]. F13 measures theories by computable ordinals.

::: check chk:ahier-link-ordinals
1. Is $\emptyset^{(\omega)}$ computable in $\emptyset^{(n)}$ for some $n$?
2. Which pair is the least element above all pairs $(0, b)$ in the order of @fig:ahier-ordinals?
3. Give a computable well-order of type $\omega + 1$ on $\mathbb{N}$.
:::
