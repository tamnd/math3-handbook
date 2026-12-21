---
title: A proof with ultrafilters
---

The proof tests compactness with ultrafilters (@thm:fil-compact-ultrafilters): a space is compact exactly when each ultrafilter on it converges. For a product it needs one more fact, that convergence in a product is convergence in each coordinate. Write $p_i \colon \prod_j X_j \to X_i$ for the projections, and $p_i(\mathcal{F})$ for the image filter of @eq:fil-image-filter.

::: lemma lem:tych-projection (Convergence in a product)
A filter $\mathcal{F}$ on $\prod_i X_i$ converges to $x$ exactly when $p_i(\mathcal{F}) \to x_i$ for each $i$.
:::

::: proof
Each $p_i$ is continuous, so $\mathcal{F} \to x$ gives $p_i(\mathcal{F}) \to x_i$ by part 2 of @thm:fil-closure-filters. For the converse, let $N$ be a neighbourhood of $x$. It contains a basic open set $B = \prod_i U_i$ about $x$, with $U_i = X_i$ for $i$ outside a finite set $\{ i_1, \dots, i_n \}$. Each $U_{i_k}$ is a neighbourhood of $x_{i_k}$, so it is in $p_{i_k}(\mathcal{F})$, and $p_{i_k}^{-1}(U_{i_k}) \in \mathcal{F}$. The intersection of these $n$ sets is $B$, so $B \in \mathcal{F}$, and then $N \in \mathcal{F}$. Thus $\mathcal{F} \to x$.
:::

::: lean lem:tych-projection
:::

The finiteness of the basic open sets is the point of the proof: a filter is closed under finite intersections, not under infinite ones. With the box topology the lemma fails, and so does the theorem (@prop:tych-box).

## The proof

::: proof (Proof of @thm:tych-tychonoff)
Let $X = \prod_i X_i$ with each $X_i$ compact, and let $\mathcal{U}$ be an ultrafilter on $X$. For each $i$ the image $p_i(\mathcal{U})$ is an ultrafilter on $X_i$ by @prop:fil-image-ultrafilter. The space $X_i$ is compact, so $p_i(\mathcal{U})$ converges by @thm:fil-compact-ultrafilters. Choose a limit $x_i$ of $p_i(\mathcal{U})$ for each $i$, and let $x = (x_i)_{i \in I}$. Then $p_i(\mathcal{U}) \to x_i$ for each $i$, so $\mathcal{U} \to x$ by @lem:tych-projection. Each ultrafilter on $X$ converges, so $X$ is compact by @thm:fil-compact-ultrafilters.
:::

@fig:tych-projections shows the proof for three factors. The ultrafilter on the product is drawn as a few of its sets, which shrink toward the point $x$. Each projection sends these sets to sets of the image ultrafilter, which shrink toward $x_i$.

::: figure fig:tych-projections {fig=g1-tych-projections width=0.9}
An ultrafilter $\mathcal{U}$ on a product of three intervals, drawn as a nest of its boxes. The projections send them to nests of intervals on the factors, which close in on the limits $x_1$, $x_2$ and $x_3$. The point $x = (x_1, x_2, x_3)$ is the limit of $\mathcal{U}$.
:::

## Where choice enters

The proof uses the axiom of choice in two places, as @fig:tych-proof-map marks.

1. The test of @thm:fil-compact-ultrafilters: a space in which each ultrafilter converges is compact. Its proof extends a filter to an ultrafilter by the ultrafilter lemma (@thm:club-ultrafilter-exists), which F3 proved with Zorn's lemma.
2. The choice of the limits $x_i$. A compact space need not be Hausdorff, so $p_i(\mathcal{U})$ can have many limits, and the proof chooses one in each of the factors at once. This is a choice function for a family of nonempty sets.

::: figure fig:tych-proof-map {fig=g1-tych-proof-map width=0.95}
The steps of the proof of Tychonoff's theorem. The two steps in colour use the axiom of choice: the ultrafilter lemma in the test for compactness, and the choice of one limit in each factor. When the factors are Hausdorff, the limits are unique, and the second step needs no choice.
:::

When each $X_i$ is a Hausdorff space, each $p_i(\mathcal{U})$ has exactly one limit by part 3 of @thm:fil-closure-filters, so the point $x$ is defined without a choice. The product is then a Hausdorff space too.

::: proposition prop:tych-hausdorff-product (Products of Hausdorff spaces)
A product of Hausdorff spaces is a Hausdorff space.
:::

::: proof
Let $x \ne y$ in $\prod_i X_i$. Then $x_i \ne y_i$ for some $i$. Take disjoint open sets $U \ni x_i$ and $V \ni y_i$ in $X_i$. The sets $p_i^{-1}(U)$ and $p_i^{-1}(V)$ are open, disjoint, and contain $x$ and $y$.
:::

::: lean prop:tych-hausdorff-product
:::

So for compact Hausdorff spaces the proof uses only the ultrafilter lemma. This is a weaker principle than the axiom of choice, and Section 3 states that this case of the theorem is equivalent to it.

::: check chk:tych-proof
1. Where does the proof of @lem:tych-projection use that a basic open set restricts only finitely many coordinates?
2. Let each $X_i$ have the indiscrete topology. What are the limits of $p_i(\mathcal{U})$, and how many points $x$ can the proof choose?
3. Why is the limit point $x$ of the proof unique when each $X_i$ is a Hausdorff space?
:::
