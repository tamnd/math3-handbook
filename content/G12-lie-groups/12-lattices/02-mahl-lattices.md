---
title: Lattices
---

Let $\Gamma$ be a discrete subgroup of a Lie group $G$. It is closed. For if elements of $\Gamma$ converge in $G$, then the quotients of neighbors tend to $e$, so they are finally $e$. The counting measure is a left and a right Haar measure on $\Gamma$, so $\Delta_\Gamma = 1$. By @thm:lhaa-quotient-measure the space $G/\Gamma$ has an invariant Radon measure other than $0$ exactly if $\Delta_G = 1$ on $\Gamma$.

::: definition def:mahl-lattice (Lattice in a Lie group)
A discrete subgroup $\Gamma$ of a Lie group $G$ is a **lattice in $G$** if $G/\Gamma$ has a $G$-invariant Radon measure $\lambda$ with $0 < \lambda(G/\Gamma) < \infty$. The lattice is *cocompact* if $G/\Gamma$ is compact.
:::

::: lean def:mahl-lattice
:::

In words, a [[lattice-in-lie-group|lattice in a Lie group]] is a discrete subgroup with a quotient of finite volume.

::: proposition prop:mahl-unimodular (A group with a lattice is unimodular) {lean="none: Mathlib has the modular function, but not this result for groups with a lattice"}
If $G$ has a lattice, then $\Delta_G = 1$.
:::

::: proof
Let $\Gamma$ be a lattice with the measure $\lambda$. Then $\Delta_G = 1$ on $\Gamma$, so $D(g\Gamma) = \Delta_G(g)$ is a continuous function on $G/\Gamma$. Suppose that $c = \Delta_G(h) > 1$ for some $h \in G$. For $k \in \mathbb{Z}$ let $E_k = \{ x \in G/\Gamma : c^k \le D(x) < c^{k + 1} \}$. These sets are disjoint and cover $G/\Gamma$. Since $D(hx) = c\,D(x)$, we have $hE_k = E_{k + 1}$, and all $E_k$ have the same measure. As $\lambda(G/\Gamma)$ is finite, this measure is $0$. Then $\lambda(G/\Gamma) = 0$, which is a contradiction.
:::

So let $G$ be unimodular with a Haar measure $\mu_G$. For a discrete subgroup $\Gamma$ we scale $\lambda$ by Weil's formula @eq:lhaa-weil with the counting measure on $\Gamma$. For each Borel function $f \ge 0$ on $G$
$$ \int_G f \, d\mu_G = \int_{G/\Gamma} \Big( \sum_{\gamma \in \Gamma} f(g\gamma) \Big) d\lambda(g\Gamma) . $$ {#eq:mahl-unfold}
The number $\operatorname{covol}(\Gamma) = \lambda(G/\Gamma) \in (0, \infty]$ is the **covolume of a discrete subgroup** $\Gamma$. It depends on the choice of $\mu_G$. The subgroup $\Gamma$ is a lattice if and only if its covolume is finite.

::: lemma lem:mahl-count (Volume of a set of representatives) {lean="none: the proof is long and is left to a later pass"}
Let $\Gamma$ be a discrete subgroup of a unimodular Lie group $G$, and let $F \subseteq G$ be a Borel set.

1. $\mu_G(F) = \int_{G/\Gamma} n_F \, d\lambda$, where $n_F(g\Gamma)$ is the number of elements in $g\Gamma \cap F$.
2. If $F$ meets each coset $g\Gamma$, then $\operatorname{covol}(\Gamma) \le \mu_G(F)$.
3. If $F$ meets almost each coset in exactly $m$ points, then $\operatorname{covol}(\Gamma) = \mu_G(F)/m$.
:::

::: proof
Part 1 is @eq:mahl-unfold for $f = \mathbf{1}_F$. In part 2 we have $n_F \ge 1$ everywhere, and in part 3 $n_F = m$ almost everywhere.
:::

::: example ex:mahl-rn (Lattices in the group $\mathbb{R}^n$)
By @lem:gexp-discrete a discrete subgroup of $\mathbb{R}^n$ is $\Gamma = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_k$ with independent vectors. For $k = n$ the cell meets each coset once, so $\Gamma$ is a lattice with the covolume $|\det(v_1, \dots, v_n)|$ for Lebesgue measure. This is the number of Section 12.1. For $k < n$ extend the vectors to a basis. The set of the $\sum x_iv_i$ with $0 \le x_i < 1$ for $i \le k$ meets each coset once and has infinite volume, so $\Gamma$ is not a lattice in the group $\mathbb{R}^n$. For $G = \mathbb{R}^n$ the two meanings of the word agree.
:::

::: example ex:mahl-heisenberg (The integer points of the Heisenberg group)
In $\mathrm{Heis}$ with the product @eq:gliea-heisenberg let $\Gamma$ be the subgroup of the points with integer coordinates. We have
$$ (x, y, z)(a, b, c) = (x + a, \, y + b, \, z + c + xb) . $$ {#eq:mahl-heis-coset}
Choose integers $a$ and $b$ with $0 \le x + a < 1$ and $0 \le y + b < 1$, and then $c$ with $0 \le z + c + xb < 1$. All three choices are unique. So the box $[0, 1)^3$ meets each coset once. By @ex:lhaa-three-groups the measure $dx \, dy \, dz$ is a Haar measure, so $\operatorname{covol}(\Gamma) = 1$. The closed box is compact and maps onto $\mathrm{Heis}/\Gamma$, so $\Gamma$ is cocompact.

The box looks like the cell of $\mathbb{Z}^3$, but its faces are glued in another way (@fig:mahl-heisenberg). By @eq:mahl-heis-coset the point $(x, 0, z)$ is in the same coset as $(x, 1, z + x)$.
:::

::: figure fig:mahl-heisenberg {fig=g12-mahl-heisenberg width=0.62}
A box that meets each coset of the integer points of $\mathrm{Heis}$ once. The front face $y = 0$ is glued to the back face $y = 1$ by $(x, 0, z) \mapsto (x, 1, z + x)$: the horizontal lines in front become the sloped lines behind.
:::

::: example ex:mahl-axb-none (A group with no lattice)
The group of the maps $x \mapsto ax + b$ with $a > 0$ is not unimodular (@ex:lhaa-axb). So it has no lattice, by @prop:mahl-unimodular. This may surprise, because the box $Q$ of @ex:lhaa-axb has translates that cover the group. The elements $(2^k, 2^km)$ that move $Q$ are not a subgroup. For example, $(2, 0)^{-1}(1, 1)(2, 0) = (1, \frac12)$ is not one of them.
:::

::: pitfall pit:mahl-finite-not-compact
A cocompact discrete subgroup is a lattice (@exr:mahl-cocompact), but a lattice need not be cocompact. In the next section $SL(2, \mathbb{Z})$ is a lattice in $SL(2, \mathbb{R})$, and the quotient is not compact.
:::

::: check chk:mahl-lattices
1. Which subgroups of $\mathbb{Z}$ are lattices in $\mathbb{Z}$, and which are lattices in $\mathbb{R}$?
2. Show that each discrete subgroup of a compact Lie group is a lattice. What is its covolume if $\mu_G(G) = 1$?
3. Let $\mu_G$ be replaced by $5\mu_G$. How does $\operatorname{covol}(\Gamma)$ change?
:::
