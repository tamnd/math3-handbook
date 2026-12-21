---
title: The metrization question
---

Chapter 1 met topologies that come from a metric and topologies that do not (@ex:tsp-not-metrizable). We now give the property a name.

::: definition def:metz-metrizable (Metrizable space)
A topological space $(X, \mathcal{T})$ is **metrizable** when there is a metric $d$ on $X$ whose open sets are exactly the sets of $\mathcal{T}$. Such a metric is compatible with $\mathcal{T}$.
:::

::: lean def:metz-metrizable
:::

A metrizable space has many compatible metrics. If $d$ is one, then $2d$ and $\min(d, 1)$ are others, since they have the same open sets. So a metric is extra structure, and metrizability is a property of the topology. A homeomorphism carries a compatible metric to a compatible metric, so a space homeomorphic to a metrizable space is metrizable.

::: example ex:metz-first (Metrizable spaces)
1. The space $\mathbb{R}^n$ is metrizable, with the Euclidean metric or with the metric $\max_i |x_i - y_i|$.
2. A discrete space is metrizable with the discrete metric, in which each ball $B(x, 1)$ is $\{ x \}$.
3. A subspace $A$ of a metrizable space $X$ is metrizable. If $d$ is compatible with $X$, then the restriction of $d$ to $A$ is compatible with $A$, since $B_A(a, r) = B(a, r) \cap A$.
4. The cube $[0, 1]^{\mathbb{N}}$ with the product topology is metrizable. Chapter 9 showed that it is homeomorphic to the Hilbert cube of N3, which is a metric space.
:::

## What a metrizable space must be

The properties of metric spaces that depend only on the open sets pass to each metrizable space.

::: proposition prop:metz-necessary (Necessary conditions)
A metrizable space $X$ is Hausdorff, normal and first countable. Also these three properties are equivalent for $X$: it is second countable, it is separable, it is a Lindelöf space.
:::

::: proof
Fix a compatible metric $d$. For $x \ne y$ put $r = d(x, y)$; the balls $B(x, r/2)$ and $B(y, r/2)$ are disjoint, so $X$ is Hausdorff. It is normal by @thm:sax-metric-normal. Each open set $U$ that contains $x$ contains a ball $B(x, r)$, and so contains $B(x, 2^{-n})$ when $2^{-n} < r$. So the balls $B(x, 2^{-n})$ form a countable neighbourhood basis at $x$. The last statement is part 2 of @thm:sax-second-countable.
:::

::: lean prop:metz-necessary
:::

Each property in @prop:metz-necessary gives a test. A space that fails one of them is not metrizable. @fig:metz-necessary places three such spaces.

::: figure fig:metz-necessary {fig=g1-metz-necessary width=0.85}
Hausdorff spaces, with the normal spaces and the first countable spaces as two overlapping regions. The metrizable spaces lie in both regions. The Sorgenfrey line $\mathbb{R}_\ell$ lies in both and is not metrizable. The spaces $[0, \omega_1]$ and $[0, 1]^{\mathbb{R}}$ are normal and not first countable, and the Moore plane is first countable and not normal.
:::

::: example ex:metz-not-metrizable (Spaces that are not metrizable)
1. The Sorgenfrey line is separable and not second countable (@prop:sax-sorgenfrey). A separable metrizable space is second countable, so the Sorgenfrey line is not metrizable. It still passes the other tests: it is normal and first countable.
2. The space $[0, \omega_1]$ of ordinals is compact and Hausdorff, so it is normal. It is not first countable at $\omega_1$. Suppose that $W_1, W_2, \dots$ are neighbourhoods of $\omega_1$. Each $W_n$ contains an interval $(\gamma_n, \omega_1]$ with $\gamma_n$ countable. The supremum $\gamma$ of the ordinals $\gamma_n$ is countable, so $(\gamma + 1, \omega_1]$ is a neighbourhood of $\omega_1$ that contains no $W_n$.
3. The product $[0, 1]^{\mathbb{R}}$ is compact by @thm:tych-tychonoff and Hausdorff, so it is normal. It is not first countable, by the argument of @exr:sax-rr-not-first. Section 3 proves this for each uncountable product.
4. The Moore plane is first countable and not normal (@prop:sax-moore-plane).
:::

The subspace $[0, \omega_1)$ of item 2 is first countable and normal, and it is still not metrizable. It is sequentially compact and not compact (@prop:tcpt-omega-one). In a metric space the two properties are equivalent by @thm:cpt-sequential-equivalence, so no metric gives its topology.

So the conditions of @prop:metz-necessary are not enough. The next sections find conditions that are enough. The first one is a countable basis.

::: check chk:metz-question
1. Is a finite $T_1$ space metrizable? Give a compatible metric.
2. A space $X$ is first countable and normal, and it has a countable dense set and no countable basis. Can $X$ be metrizable?
3. Is the subspace $\mathbb{Q}$ of the Sorgenfrey line metrizable? (A countable regular space has a countable basis when it is first countable.)
:::
