---
title: Exercises
---

::: exercise exr:cplt-which-gdelta {level=1}
Which of these subsets of $\mathbb{R}$ are $G_\delta$ sets? Which are completely metrizable?

1. $[0, 1)$.
2. $\mathbb{Z}$.
3. $\{ 1/n : n \ge 1 \}$.
4. $\mathbb{Q} \cap [0, 1]$.
:::

::: exercise exr:cplt-sqrt2 {level=1}
Find the first three partial quotients of $\sqrt{2} - 1$, and the point $x \in \mathcal{N}$ with $\Phi(x) = \sqrt{2} - 1$ in @thm:cplt-nn-irrationals.
:::

::: exercise exr:cplt-discrete-uniformity {level=1}
Let $X$ be a set with the uniform structure of all sets that contain $\Delta_X$. Which filters on $X$ are Cauchy filters? Is $X$ complete?
:::

::: exercise exr:cplt-interval-metric {level=2}
Let $U = (0, 1)$ in $\mathbb{R}$. Write the metric $\rho$ of @thm:cplt-open-subset, and compute $\rho(2^{-n}, 2^{-n - 1})$. Show that the sequence $2^{-n}$ is not a Cauchy sequence for $\rho$.
:::

::: exercise exr:cplt-closed-polish {level=2}
Show that a closed subset and an open subset of a Polish space are Polish. Show that a nonempty Polish space with no isolated point is uncountable.
:::

::: exercise exr:cplt-product-polish {level=2}
Let $X_1, X_2, \dots$ be Polish spaces. Show that the metric $D$ of @thm:metz-countable-product is complete when each $d_n$ is complete, and that $\prod_n X_n$ is Polish.
:::

::: exercise exr:cplt-open-baire {level=2}
Show that an open subspace of a Baire space is a Baire space. Is a closed subspace of a Baire space always a Baire space? Consider $\mathbb{Q} \times \{ 0 \}$ in the space $(\mathbb{Q} \times \{ 0 \}) \cup (\mathbb{R} \times (0, 1))$, a subspace of $\mathbb{R}^2$.
:::

::: exercise exr:cplt-lean {level=2 lean=true}
In Lean with Mathlib, prove that in a Baire space a countable intersection of dense open sets is dense, and that a $G_\delta$ subset of a Polish space is Polish. Print the axioms that the proofs use.
:::

::: lean exr:cplt-lean
:::

::: exercise exr:cplt-uniform-topology {level=3}
Let $X$ be a uniform space. Call $N$ a neighbourhood of $x$ when $U[x] \subseteq N$ for an entourage $U$.

1. Show that the sets $O$ that are neighbourhoods of each of their points form a topology.
2. Show that for each entourage $U$, the point $x$ lies in the interior of $U[x]$. (Take $V$ with $V \circ V \subseteq U$.)
3. Conclude that the neighbourhoods of $x$ in this topology are the sets defined above.
:::

::: exercise exr:cplt-nn-sigma-compact {level=3}
1. Show that a set $K \subseteq \mathcal{N}$ is compact exactly when it is closed and there is a $b \in \mathcal{N}$ with $x_n \le b_n$ for all $x \in K$ and all $n$.
2. Show that $\mathcal{N}$ is not a countable union of compact sets. (Show that a compact set has empty interior, and use @cor:cplt-baire.)
:::

::: exercise exr:cplt-irrationals-nn {level=3}
Show that $\mathbb{P}$ is homeomorphic to $\mathbb{Z} \times (\mathbb{P} \cap (0, 1))$ and to $\mathcal{N}$. Hint: $x \mapsto (\lfloor x \rfloor, x - \lfloor x \rfloor)$.
:::

::: exercise exr:cplt-cantor-nn {level=3}
Let $C = \{ 0, 1 \}^{\mathbb{N}}$, and let $C_\infty$ be its subset of the sequences with infinitely many terms $1$. Show that $C_\infty$ is a $G_\delta$ set of $C$, and that the map that sends $x \in \mathcal{N}$ to the sequence $0^{x_0} 1 \, 0^{x_1} 1 \, 0^{x_2} 1 \dots$ is a homeomorphism from $\mathcal{N}$ onto $C_\infty$. Here $0^k$ is a block of $k$ zeros.
:::

::: exercise exr:cplt-alexandroff-paper {level=4 source=alexandroff1924cr}
Alexandroff's note of 1924 proves @thm:cplt-alexandrov for separable spaces, and Hausdorff's paper of the same year removes this condition [@hausdorff1924]. State the result of the note in the terms of this chapter. Does the proof of @thm:cplt-alexandrov use separability? Show that the result fails for $F_\sigma$ sets: give an $F_\sigma$ subset of a Polish space that is not completely metrizable.
:::

::: exercise exr:cplt-weil-paper {level=4 source=weil1937}
Weil's book proves for uniform spaces results that earlier authors had proved only with a metric. Prove two of them. A closed subset of a complete uniform space is complete. A complete subset of a uniform space whose topology is Hausdorff is closed.
:::

::: exercise exr:cplt-baire-thesis {level=4 source=baire1899}
Baire's thesis shows that a pointwise limit of continuous functions on an interval is continuous at the points of a dense set. Prove this for a Baire space $X$. Let $f_n \colon X \to \mathbb{R}$ be continuous with $f_n(x) \to f(x)$ for each $x$.

1. For $\varepsilon > 0$ and $N$, show that $F_N = \{ x : |f_m(x) - f_n(x)| \le \varepsilon \text{ for all } m, n \ge N \}$ is closed, and that the sets $F_N$ cover $X$.
2. Show that the union $O_\varepsilon$ of the interiors of the sets $F_N$ is dense and open, and that each point of $O_\varepsilon$ has a neighbourhood on which $f$ varies by at most $3 \varepsilon$.
3. Conclude that $f$ is continuous at each point of $\bigcap_k O_{1/k}$.
:::
