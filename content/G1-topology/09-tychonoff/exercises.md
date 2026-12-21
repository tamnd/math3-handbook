---
title: Exercises
---

::: exercise exr:tych-basic-open {level=1}
In $[0, 1]^{\mathbb{N}}$ with the product topology, which of these sets are open?

1. $\{ x : x_0 < \tfrac12 \text{ and } x_3 > \tfrac13 \}$.
2. $\{ x : x_n < \tfrac12 \text{ for all } n \}$.
3. $\{ x : x_n > 0 \text{ for some } n \}$.
:::

::: exercise exr:tych-no-subcover {level=1}
Give an open cover of $\mathbb{R}^{\mathbb{N}}$ with no finite subcover. Which factor causes the failure?
:::

::: exercise exr:tych-cantor-words {level=1}
In $\{ 0, 1 \}^{\mathbb{N}}$, how many basic open sets fix the coordinates $a_0, a_1, a_2, a_3$ and no others? Show that each of them is also closed. Find the image under the map $h$ of @thm:tych-cantor-cube of the set with $a_0 = 0$, $a_1 = 1$, $a_2 = 1$ and $a_3 = 0$.
:::

::: exercise exr:tych-factors-compact {level=2}
Let $\prod_i X_i$ be a compact product of nonempty spaces. Show that each $X_i$ is compact. Where does your proof use that the product is not empty?
:::

::: exercise exr:tych-cantor-set {level=2}
Complete the proof of @thm:tych-cantor-cube. Show that $h$ is continuous and that it is a bijection onto the Cantor set $C$.
:::

::: exercise exr:tych-decreasing {level=2}
Show that the set of the decreasing sequences, $\{ x \in [0, 1]^{\mathbb{N}} : x_n \ge x_{n + 1} \text{ for all } n \}$, is compact.
:::

::: exercise exr:tych-pointwise {level=2}
A net in a product converges exactly when each coordinate net converges, by part 1 of @thm:fil-nets-filters and @lem:tych-projection. So convergence in $[0, 1]^{[0, 1]}$ is pointwise convergence of functions. Let $f_n(x) = x^n$. Find the limit of $(f_n)$ in $[0, 1]^{[0, 1]}$, and show that the set of continuous functions is not closed there.
:::

::: exercise exr:tych-hausdorff-needed {level=2}
Give two continuous maps from $[0, 1]$ to the Sierpiński space $\{ 0, 1 \}$, with the open sets $\varnothing$, $\{ 1 \}$ and $\{ 0, 1 \}$, that agree on a dense set and are not equal. Which step of the proof of @thm:tych-stone-cech needs the Hausdorff property?
:::

::: exercise exr:tych-lean {level=2 lean=true}
In Lean with Mathlib, state and prove Tychonoff's theorem for a product of compact subsets: if $s_i \subseteq X_i$ is compact for each $i$, then the set $\prod_i s_i$ is compact. Then show that the product of compact spaces is a compact space, and print the axioms that the proof uses.
:::

::: lean exr:tych-lean
:::

::: exercise exr:tych-alexander-proof {level=3}
Prove @thm:tych-alexander. Assume that $X$ is not compact.

1. Use Zorn's lemma to find a maximal open cover $\mathcal{C}$ with no finite subcover.
2. Show that $\mathcal{C} \cap \mathcal{S}$ does not cover $X$. If it did, it would have a finite subcover.
3. Take $x$ outside all members of $\mathcal{C} \cap \mathcal{S}$, and $U \in \mathcal{C}$ with $x \in U$. Choose $S_1, \dots, S_n \in \mathcal{S}$ with $x \in S_1 \cap \dots \cap S_n \subseteq U$. Use maximality to find a contradiction.
:::

::: exercise exr:tych-beta-n-extension {level=3}
Prove that the map $\bar{f}$ in part 3 of @thm:tych-beta-n is continuous. Use a closed neighbourhood $W$ of $\bar{f}(\mathcal{U})$ inside a given open set (@prop:sax-regular-nbhd), and the basic open set $\hat{A}$ with $A = f^{-1}(W)$.
:::

::: exercise exr:tych-linear-extension {level=3}
Prove @thm:cho-szpilrajn again with compactness: each partial order $\le$ on a set $P$ extends to a linear order. Work in $\{ 0, 1 \}^{P \times P}$, and use that each partial order on a finite set has a linear extension.
:::

::: exercise exr:tych-not-sequential {level=3}
Let $X = \{ 0, 1 \}^{\mathcal{P}(\mathbb{N})}$, and let $f_n \in X$ be the function with $f_n(A) = 1$ when $n \in A$ and $f_n(A) = 0$ otherwise. Show that no subsequence of $(f_n)$ converges. So $X$ is compact but not sequentially compact.
:::

::: exercise exr:tych-bounded-sequences {level=3}
Show that each continuous function $\beta \mathbb{N} \to \mathbb{R}$ is bounded and that its restriction to $\mathbb{N}$ is a bounded sequence. Show that this gives a bijection between the continuous functions $\beta \mathbb{N} \to \mathbb{R}$ and the bounded sequences of real numbers.
:::

::: exercise exr:tych-tychonoff-papers {level=4 source=tychonoff1935}
Read Tychonoff's paper of 1935. Find the place where he states the theorem for products of arbitrary compact spaces, and state it in the words of this chapter. Then say which space of functions the paper studies, and why it is compact.
:::

::: exercise exr:tych-kelley-note {level=4 source=kelley1950}
Read Kelley's note. Compare his topology on the sets $X_i \cup \{ \infty \}$ with the one in the proof of @thm:tych-kelley, and check that his proof works with each of them.
:::

::: exercise exr:tych-cech {level=4 source=cech1937}
Čech builds $\beta X$ as a closure in a cube, as in the proof of @thm:tych-stone-cech. Read the first part of his paper. Then prove that when $X$ is locally compact and a Hausdorff space, the image of $X$ is open in $\beta X$.
:::
