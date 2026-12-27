---
title: Proper maps
---

For a finite map the direct image of a coherent sheaf is coherent. For a proper map with fibers of positive dimension this is still true, and it holds for more sheaves. Let $F : X \to Y$ be a holomorphic map and $\mathcal{F}$ a coherent sheaf on $X$. For $q \ge 0$ let $R^qF_\ast\mathcal{F}$ be the sheaf on $Y$ that is associated with

$$ V \mapsto H^q(F^{-1}(V), \mathcal{F}) , $$ {#eq:ochr-higher}

the [[sheaf-cohomology|cohomology]] of $\mathcal{F}$ over $F^{-1}(V)$ (@def:drvf-sheaf-cohomology). For $q = 0$ this is $F_\ast\mathcal{F}$.

::: theorem thm:ochr-grauert (Direct images under proper maps) {lean="none: stated without proof, Mathlib has no coherent analytic sheaves"}
Let $F : X \to Y$ be a proper holomorphic map of complex spaces, and let $\mathcal{F}$ be a coherent sheaf on $X$. Then all sheaves $R^qF_\ast\mathcal{F}$ with $q \ge 0$ are coherent on $Y$.
:::

This is a theorem of Grauert [@grauert1960], stated without proof. We proved one case: for finite $F$ and $q = 0$ it is @thm:ochr-finite. The general proof uses estimates for power series and limits in spaces of infinite dimension.

Let $Y$ be a point. Then $\mathcal{O}_Y = \mathbb{C}$, a coherent sheaf is a vector space of finite dimension, and $F$ is proper exactly if $X$ is compact. So the theorem contains an earlier result.

::: theorem thm:ochr-cartan-serre (Finite dimension) {lean="none: stated without proof, a case of thm:ochr-grauert"}
Let $X$ be a compact complex space, and let $\mathcal{F}$ be a coherent sheaf on $X$. Then $\dim_{\mathbb{C}} H^q(X, \mathcal{F}) < \infty$ for all $q \ge 0$.
:::

This is the theorem of Cartan and Serre. It is stated without proof too; you find both theorems in Demailly [@demailly2012, Chapter IX]. Compactness is necessary: $H^0(\mathbb{C}, \mathcal{O}) = \mathcal{O}(\mathbb{C})$ has infinite dimension.

No proof in this volume uses these two theorems. In Chapter 10 we compute the cohomology of coherent sheaves on polydiscs and on pseudoconvex domains, where it vanishes for $q \ge 1$.

::: check chk:ochr-grauert
1. What do the two theorems say for a finite set $X$ of simple points?
2. The projection $F : \mathbb{C} \times \mathbb{C} \to \mathbb{C}$, $F(y, x) = y$, is not proper. Show that $F_\ast\mathcal{O}$ is not of finite type.
:::
