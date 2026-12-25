---
title: Collapsing cardinals
---

So far a lost cardinal was an accident. Now we remove cardinals on purpose, and we want to know exactly which ones.

## One cardinal

::: definition def:pcar-collapse (Collapse of λ to κ)
Let $\kappa$ be a regular infinite cardinal, and let $\lambda > \kappa$ be a cardinal. The **collapsing poset** for $\lambda$ and $\kappa$ is $\operatorname{Fn}(\kappa, \lambda, \kappa)$: its conditions are the functions with fewer than $\kappa$ elements from a part of $\kappa$ to $\lambda$.
:::

::: proposition prop:pcar-collapse (What the collapse removes)
Let $\kappa < \lambda$ be infinite cardinals of $M$, with $\kappa$ regular in $M$. Let $\rho$ be the cardinal $\lambda^{<\kappa}$, computed in $M$. Let $G$ be generic on $\operatorname{Fn}(\kappa, \lambda, \kappa)^M$ over $M$. Then the cardinals of $M[G]$ are exactly the cardinals $\mu$ of $M$ with $\mu \le \kappa$ or $\mu > \rho$. For each cardinal $\mu < \kappa$ of $M$ the models have the same subsets of $\mu$.
:::

::: proof
The poset is $\kappa$-closed by @lem:pcar-fn-closed. So @thm:pcar-closed gives the last sentence, and it shows that the cardinals up to $\kappa$ survive.

We count the conditions in $M$. Since $\kappa$ is regular, the domain of a condition is a subset of some $\beta < \kappa$. So there are at most $\kappa \cdot (\lambda + 1)^{<\kappa} = \rho$ conditions. By @prop:pcar-small the poset has the $\rho^+$-cc, and by @thm:pcar-cc all cardinals above $\rho$ survive.

Let $\mu < \kappa$ be a cardinal of $M$, and let $s: \mu \to \lambda$ be a function in $M$. Let $p$ be a condition. Its domain is bounded in $\kappa$ by some $\gamma$, so $p \cup \{(\gamma + \xi, s(\xi)) : \xi < \mu\}$ is a condition. So by genericity there is a $\gamma < \kappa$ with $g(\gamma + \xi) = s(\xi)$ for all $\xi < \mu$, where $g = \bigcup G$. So in $M[G]$ the ordinal $\kappa$ can be mapped onto the set of all functions from $\mu$ to $\lambda$ in $M$. Therefore the ordinal $(\lambda^\mu)^M$ has size at most $\kappa$ in $M[G]$. The ordinal $\rho$ is the supremum of these ordinals for $\mu < \kappa$, so its size is at most $\kappa \cdot \kappa = \kappa$. Hence no ordinal $\alpha$ with $\kappa < \alpha \le \rho$ is a cardinal of $M[G]$.
:::

So the collapse of $\lambda$ removes $\lambda$, all cardinals between $\kappa$ and $\lambda$, and also the cardinals up to $\lambda^{<\kappa}$. If GCH is true in $M$, then @prop:cof-gch-powers gives
$$ \lambda^{<\kappa} = \begin{cases} \lambda & \text{if } \operatorname{cf} \lambda \ge \kappa , \\ \lambda^+ & \text{if } \operatorname{cf} \lambda < \kappa . \end{cases} $$ {#eq:pcar-gch-collapse}

::: example ex:pcar-collapse-table (Three collapses under GCH)
Let GCH be true in $M$.

- $\operatorname{Fn}(\omega_1, \omega_3, \omega_1)$: here $\operatorname{cf} \omega_3 = \omega_3$, so $\rho = \omega_3$. The cardinals $\omega_2^M$ and $\omega_3^M$ go, and $\omega_4^M$ is the new $\omega_2$.
- $\operatorname{Fn}(\omega, \omega_\omega)$: here $\kappa = \omega$ and $\rho = \omega_\omega$. All $\omega_n^M$ with $n \ge 1$ and $\omega_\omega^M$ become countable. The new $\omega_1$ is $\omega_{\omega + 1}^M$.
- $\operatorname{Fn}(\omega_1, \omega_\omega, \omega_1)$: here $\operatorname{cf} \omega_\omega = \omega < \omega_1$, so $\rho = \omega_{\omega + 1}$. This collapse also removes the *successor* of $\omega_\omega$, and the new $\omega_2$ is $\omega_{\omega + 2}^M$. The reason is that each countable sequence in $\omega_\omega$ occurs as a piece of $g$, and there are $\aleph_{\omega + 1}$ of these sequences.
:::

## All cardinals below θ

Can we collapse all cardinals between $\kappa$ and a cardinal $\theta$, and keep $\theta$? Then $\theta$ becomes $\kappa^+$. For $\theta = \lambda^+$ with $\lambda^{<\kappa} = \lambda$ the poset $\operatorname{Fn}(\kappa, \lambda, \kappa)$ does it. If $\theta$ is a limit cardinal, there is no largest cardinal below $\theta$, and we collapse all of them at the same time.

::: definition def:pcar-levy-collapse (Lévy collapse)
Let $\kappa$ be a regular infinite cardinal, and let $\theta > \kappa$ be an ordinal. The **Lévy collapse** $\operatorname{Col}(\kappa, {<}\theta)$ is the set of all functions $p$ with
$$ \operatorname{dom}(p) \subseteq \theta \times \kappa , \qquad |p| < \kappa , \qquad p(\alpha, \xi) < \alpha \text{ for all } (\alpha, \xi) \in \operatorname{dom}(p) . $$
The order is $p \le q \iff p \supseteq q$.
:::

A condition describes a table with a row for each $\alpha < \theta$ and $\kappa$ columns. The entries in row $\alpha$ are ordinals below $\alpha$. So the generic function maps the places of row $\alpha$ onto $\alpha$.

::: theorem thm:pcar-levy-collapse (Lévy)
Let $\kappa$ be a regular infinite cardinal of $M$, and let $\theta > \kappa$ be inaccessible in $M$. Let $\mathbb{P} = \operatorname{Col}(\kappa, {<}\theta)^M$, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. In $M$ the poset $\mathbb{P}$ is $\kappa$-closed and has the $\theta$-cc.
2. The cardinals of $M[G]$ are exactly the cardinals $\mu$ of $M$ with $\mu \le \kappa$ or $\mu \ge \theta$. So $\theta = \kappa^+$ is true in $M[G]$.
:::

::: proof
*Part 1.* We work in $M$. The poset is $\kappa$-closed by the proof of @lem:pcar-fn-closed: the union of fewer than $\kappa$ conditions of a decreasing sequence is a condition.

For the $\theta$-cc let $(p_i)_{i < \theta}$ be a family of conditions. The cardinal $\theta$ is regular and larger than $\kappa$. Let $\alpha < \theta$, and let $\nu < \theta$ be an infinite cardinal with $|\alpha|, \kappa \le \nu$. Then $|\alpha|^{<\kappa} \le \nu^\nu = 2^\nu < \theta$, since $\theta$ is a strong limit (@def:cum-inaccessible). So @thm:pcar-delta-system gives a set $K \subseteq \theta$ of size $\theta$ such that the domains of the $p_i$ with $i \in K$ form a Δ-system with a root $R$. Here $|R| < \kappa < \theta$. So there is an ordinal $\beta < \theta$ such that $\alpha < \beta$ for all $(\alpha, \xi) \in R$. For each $i \in K$ the function $p_i \restriction R$ has values below $\beta$. There are at most $|\beta|^{|R|} < \theta$ such functions. So there are $i \ne j$ in $K$ with $p_i \restriction R = p_j \restriction R$. Then $p_i \cup p_j$ is a condition, and $p_i$ and $p_j$ are compatible.

*Part 2.* By part 1, @thm:pcar-closed and @thm:pcar-cc, the cardinals of $M$ up to $\kappa$ and from $\theta$ on are cardinals of $M[G]$. Let $\kappa < \alpha < \theta$, and let $g = \bigcup G$. For $\eta < \alpha$ let $D_\eta$ be the set of the conditions $p$ with $p(\alpha, \xi) = \eta$ for some $\xi < \kappa$. It is in $M$, and it is dense, since each condition has fewer than $\kappa$ entries in row $\alpha$. So $\xi \mapsto g(\alpha, \xi)$ takes each value $\eta < \alpha$. Hence $|\alpha| \le \kappa$ in $M[G]$, and $\alpha$ is not a cardinal there.
:::

@fig:pcar-levy-collapse shows what happens to the cardinals.

::: figure fig:pcar-levy-collapse {fig=f9-pcar-levy-collapse width=0.92}
The Lévy collapse for $\kappa = \omega_1$. The upper line shows cardinals of $M$, the lower line cardinals of $M[G]$. All cardinals strictly between $\omega_1$ and the inaccessible $\theta$ fall onto $\omega_1$: they become ordinals of size $\aleph_1$. The cardinal $\theta$ is the new $\omega_2$.
:::

The proof uses two properties of $\theta$: it is regular, and $|\alpha|^{<\kappa} < \theta$ for each $\alpha < \theta$. We cannot omit the second one. If $\lambda < \theta \le \lambda^{<\kappa}$, then the rows of the table collapse $\theta$, as in @prop:pcar-collapse. The hypothesis that an inaccessible cardinal exists cannot be proved in ZFC, if ZFC is consistent (@prop:gchl-inaccessible-strength).

A new subset of $\kappa$ appears already after a small part of the collapse. For $\kappa < \alpha < \theta$ let $G_\alpha = G \cap \operatorname{Col}(\kappa, {<}\alpha)$.

::: lemma lem:pcar-levy-parts (Subsets of κ appear early)
Let $\kappa$, $\theta$ and $G$ be as in @thm:pcar-levy-collapse, and let $A \in M[G]$ be a subset of $\kappa$. Then there is an $\alpha$ with $\kappa < \alpha < \theta$ and $A \in M[G_\alpha]$. The model $M[G]$ is a generic extension of $M[G_\alpha]$ by the part of the poset with rows from $\alpha$ on.
:::

::: proof
Let $\sigma = \bigcup_{\xi < \kappa} \{\check{\xi}\} \times C_\xi$ be a nice name for $A$. In $M$ each antichain $C_\xi$ has size less than $\theta$, and $\theta$ is regular. So the union of all $C_\xi$ has size less than $\theta$, and so has the set of all rows that occur in these conditions. This set of rows is bounded by some $\alpha$ with $\kappa < \alpha < \theta$. Then all $C_\xi$ are subsets of $\operatorname{Col}(\kappa, {<}\alpha)^M$, and $A = \{\xi : C_\xi \cap G_\alpha \ne \emptyset\} \in M[G_\alpha]$. As in @eq:pcar-split, the poset is the product of the part with rows before $\alpha$ and the part with rows from $\alpha$ on. The second sentence is @thm:pcar-product.
:::

The part before $\alpha$ has size less than $\theta$ in $M$. So $\theta$ is still inaccessible in $M[G_\alpha]$ (@prop:pcar-power-bound), and $2^\kappa < \theta$ there. Hence in $M[G]$ the set $\mathcal{P}(\kappa)$ is a union of $\theta = \kappa^+$ sets of size at most $\kappa$, and $2^\kappa = \kappa^+$. Section 11.8 uses the lemma for $\kappa = \omega$, where the subsets of $\omega$ are the reals.

## Kurepa trees

A tree of height $\omega_1$ with countable levels has $\aleph_1$ nodes. How many branches through all levels can it have?

::: definition def:pcar-kurepa (Kurepa tree)
A **Kurepa tree** is a tree of height $\omega_1$ with countable levels and at least $\aleph_2$ cofinal branches.
:::

The full binary tree of height $\omega_1$ has many branches, but its level $\omega$ has $2^{\aleph_0}$ nodes. In $\mathbf{L}$ there is a Kurepa tree, by the theorem of Solovay in @exr:gchl-kurepa. The Lévy collapse gives a model without one.

::: theorem thm:pcar-silver (Silver)
Let $\theta$ be inaccessible in $M$, and let $G$ be generic on $\operatorname{Col}(\omega_1, {<}\theta)^M$ over $M$. Then in $M[G]$ there is no Kurepa tree.
:::

The proof is in [@silver1971a]. Its plan uses the tools of this chapter. Let $T \in M[G]$ be a tree of height $\omega_1$ with countable levels. We can assume that its set of nodes is $\omega_1$. By @lem:pcar-levy-parts, used for a set that codes the order of $T$, the tree is in some $M[G_\alpha]$. The rest of the collapse is $\sigma$-closed in $M[G_\alpha]$, since $M$ and $M[G_\alpha]$ have the same countable sequences of elements of $M$. A $\sigma$-closed poset adds no new cofinal branch to such a tree. (@exr:pcar-suslin-branch proves this when the tree has no cofinal branch, and the general case is similar.) So all cofinal branches of $T$ in $M[G]$ are in $M[G_\alpha]$. There are at most $2^{\aleph_1} < \theta$ of them in that model. In $M[G]$ this is at most $\aleph_1$.

The inaccessible cardinal is needed. Solovay showed that if there is no Kurepa tree, then $\omega_2$ is inaccessible in $\mathbf{L}$ (see [@jech2003]). So "there is no Kurepa tree" is consistent with ZFC if and only if the existence of an inaccessible cardinal is.

::: check chk:pcar-collapse
1. Let GCH be true in $M$. Which cardinals does $\operatorname{Fn}(\omega_2, \omega_{\omega_1}, \omega_2)$ remove?
2. Which poset makes $\omega_5^M$ the first uncountable cardinal of $M[G]$? Use a model of any kind.
3. What is row $0$ of $\operatorname{Col}(\kappa, {<}\theta)$? What is row $1$?
4. Let $\theta$ be inaccessible in $M$, and let $G$ be generic on $\operatorname{Col}(\omega, {<}\theta)^M$. What are $\omega_1$ and $\omega_2$ of $M[G]$?
:::
