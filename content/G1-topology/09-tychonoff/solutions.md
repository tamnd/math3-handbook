---
title: Solutions
---

## Check yourself

::: answer chk:tych-statement
1. Not with the product topology: each basic open set about a point leaves some coordinate $n$ free, so it holds a point with $x_n = 0$, which is outside $\prod_n (0, 1)$. With the box topology it is open, since it is a box.
2. Writing $[0, 1]^{\mathbb{N}} = [0, 1] \times Y$ needs $Y$ to be compact, and $Y$ is again a product of countably many intervals. So the step uses the statement that it should prove.
3. No. A nonempty basic open set fixes only finitely many coordinates, so it holds infinitely many points, and no point set is open.
:::

::: answer chk:tych-proof
1. In the converse: the basic open set $B$ is the intersection of the $n$ sets $p_{i_k}^{-1}(U_{i_k})$, and a filter is closed under finite intersections. An intersection of infinitely many members need not be in the filter.
2. In an indiscrete space each filter converges to each point. So each point of $X_i$ is a limit of $p_i(\mathcal{U})$, and the proof can choose any point $x$ of the product.
3. A filter on a Hausdorff space has at most one limit, by part 3 of @thm:fil-closure-filters. So each $x_i$ is unique, and so is $x$.
:::

::: answer chk:tych-choice
1. The proof chooses $x_i$ in $X_i \setminus \bigcup \mathcal{C}_i$ for all $i$ at once. These sets are nonempty, but no rule picks a point in each, so the choice is a choice function for an infinite family.
2. There are only $n$ of them. The rules of logic choose one element from one nonempty set, and induction on $n$ gives finitely many choices.
3. The closed sets are the complements of the open sets: the complement of $\varnothing$ is $Y_i$, that of $\{ \infty \}$ is $X_i$, and those of the sets with a finite complement are the finite sets. Each point set is finite, so it is closed.
:::

::: answer chk:tych-uses
1. The sets that contain $0$ and do not contain $2$, for example $\{ 0 \}$ and $\{ 0, 1 \}$.
2. By assumption the subgraph on $F$ has a $k$-colouring, and any values outside $F$ extend it to a point of $C_F$.
3. The set $F$ of the three vertices: two of them get the same colour.
:::

::: answer chk:tych-stone-cech
1. The space $X$ itself, with the identity map. It is completely regular by @thm:sax-compact-normal, and for $f \colon X \to K$ the map $\bar{f} = f$ has the property. By the uniqueness part of @thm:tych-stone-cech, each Stone-Čech compactification of $X$ is homeomorphic to $X$.
2. Yes. An ultrafilter that contains $\{ 0 \} \cup \{ 1 \} \cup \{ 2 \}$ contains one of the three parts, so it is principal. Thus $\hat{A} = \{ \iota(0), \iota(1), \iota(2) \}$.
3. The image ultrafilter $x(\mathcal{U})$ contains the image of the even numbers, the set $\{ 1 \}$. So it is the principal ultrafilter at $1$, and $\bar{x}(\mathcal{U}) = 1$.
:::

## Exercises

::: solution exr:tych-basic-open
1. Open: it is the basic open set $p_0^{-1}([0, \tfrac12)) \cap p_3^{-1}((\tfrac13, 1])$.
2. Not open. It holds the point $0$, and each basic open set about $0$ leaves some coordinate $n$ free, so it holds a point with $x_n = 1$.
3. Open: it is the union of the sets $p_n^{-1}((0, 1])$.
:::

::: solution exr:tych-no-subcover
Let $U_k = p_0^{-1}((-k, k))$ for $k = 1, 2, \dots$. These open sets cover $\mathbb{R}^{\mathbb{N}}$. A finite family of them has a largest $k$, and it misses the point with $x_0 = k$ and all other coordinates $0$. The failure comes from the factor $\mathbb{R}$ at coordinate $0$, which is not compact. Each factor works in the same way.
:::

::: solution exr:tych-cantor-words
There are $2^4 = 16$ such sets, one for each word of length 4. Each is closed, since its complement is the union of the other 15, which is open. For the word $0110$, $h(a) = \tfrac29 + \tfrac{2}{27} + \sum_{k \ge 4} 2 a_k 3^{-(k + 1)}$. The first part is $\tfrac{8}{27} = \tfrac{24}{81}$, and the sum takes the values of $C$ scaled into $[0, 3^{-4}]$. So the image is $C \cap [\tfrac{24}{81}, \tfrac{25}{81}]$.
:::

::: solution exr:tych-factors-compact
The projection $p_i$ is continuous. It is onto: given $t \in X_i$, take a point $y$ of the product and change its coordinate $i$ to $t$. So $X_i = p_i(\prod_j X_j)$ is compact by @thm:tcpt-image. The point $y$ exists because the product is not empty. Without it, the argument fails: if some other factor is empty, the product is empty, and so compact, for any $X_i$.
:::

::: solution exr:tych-cantor-set
The digits of $h(a)$ in base 3 are $2 a_0, 2 a_1, \dots$, all in $\{ 0, 2 \}$. By part 2 of @prop:cpt-cantor-digits, the points of $C$ are exactly the sums of this form, with unique digits. So $h$ is a bijection onto $C$. If $a$ and $b$ agree in the coordinates $0, \dots, n - 1$, then $|h(a) - h(b)| \le \sum_{k \ge n} 2 \cdot 3^{-(k + 1)} = 3^{-n}$. Given $\varepsilon > 0$, choose $n$ with $3^{-n} < \varepsilon$. The basic open set of the points that agree with $a$ in the first $n$ coordinates maps into $(h(a) - \varepsilon, h(a) + \varepsilon)$, so $h$ is continuous. The cube is compact and $C$ is a Hausdorff space, so $h$ is a homeomorphism by @thm:tcpt-homeomorphism.
:::

::: solution exr:tych-decreasing
For each $n$ the map $x \mapsto x_n - x_{n + 1}$ is continuous, since $p_n$ and $p_{n + 1}$ are continuous. So $\{ x : x_n \ge x_{n + 1} \}$ is closed, as the inverse image of $[0, \infty)$. The set of decreasing sequences is the intersection of these closed sets, so it is closed in the cube. The cube is compact by @thm:tych-tychonoff, so the set is compact by @thm:tcpt-closed-subset.
:::

::: solution exr:tych-pointwise
For $x < 1$, $x^n \to 0$, and $1^n = 1$. So $(f_n)$ converges pointwise, and so in $[0, 1]^{[0, 1]}$, to the function $f$ with $f(x) = 0$ for $x < 1$ and $f(1) = 1$. Each $f_n$ is continuous and $f$ is not. A limit of a sequence of points of a set lies in its closure (@thm:fil-closure-nets), so the set of continuous functions is not closed.
:::

::: solution exr:tych-hausdorff-needed
Let $g_1$ be the constant $1$, and let $g_2(0) = 0$ and $g_2(x) = 1$ for $x > 0$. The inverse image of $\{ 1 \}$ under $g_2$ is $(0, 1]$, which is open in $[0, 1]$, so $g_2$ is continuous. The two maps agree on the dense set $(0, 1]$ and differ at $0$. The proof of @thm:tych-stone-cech needs the Hausdorff property in its first remark, which makes the set where two maps agree closed. That remark gives the uniqueness of $\bar{f}$ and the uniqueness of $\beta X$.
:::

::: solution exr:tych-lean
```lean
import Mathlib

theorem tychonoff_univ {ι : Type*} {X : ι → Type*} [∀ i, TopologicalSpace (X i)]
    {s : ∀ i, Set (X i)} (h : ∀ i, IsCompact (s i)) : IsCompact (Set.pi Set.univ s) :=
  isCompact_univ_pi h

example {ι : Type*} {X : ι → Type*} [∀ i, TopologicalSpace (X i)] [∀ i, CompactSpace (X i)] :
    CompactSpace (∀ i, X i) := inferInstance

#print axioms tychonoff_univ
```

The last line prints:

```text
'tychonoff_univ' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The proof uses `Classical.choice`. By @thm:tych-kelley, no proof of the general statement can avoid the axiom of choice.
:::

::: solution exr:tych-alexander-proof
1. Let $\mathcal{P}$ be the set of the open covers of $X$ with no finite subcover, ordered by inclusion. It is not empty, since $X$ is not compact. The union of a chain in $\mathcal{P}$ is an open cover. If it had a finite subcover, then its finitely many members would all lie in one cover of the chain, which has no finite subcover. So the union is in $\mathcal{P}$, and Zorn's lemma gives a maximal $\mathcal{C} \in \mathcal{P}$.
2. If $\mathcal{C} \cap \mathcal{S}$ covered $X$, it would be a cover by members of $\mathcal{S}$. By assumption it would have a finite subcover, which is also a finite subcover of $\mathcal{C}$.
3. The sets of $\mathcal{S}$ that hold $x$ are not in $\mathcal{C}$, so no $S_k$ is in $\mathcal{C}$. By maximality $\mathcal{C} \cup \{ S_k \}$ has a finite subcover, so $X = S_k \cup A_k$ with $A_k$ a finite union of members of $\mathcal{C}$. Then $X = (S_1 \cap \dots \cap S_n) \cup A_1 \cup \dots \cup A_n \subseteq U \cup A_1 \cup \dots \cup A_n$. This is a finite subcover of $\mathcal{C}$, which is false. So $X$ is compact.
:::

::: solution exr:tych-beta-n-extension
Let $\mathcal{U} \in \beta \mathbb{N}$, put $y = \bar{f}(\mathcal{U})$, and let $V$ be open about $y$. The space $K$ is normal by @thm:sax-compact-normal, so it is regular, and @prop:sax-regular-nbhd gives a closed neighbourhood $W$ of $y$ with $W \subseteq V$. Since $f(\mathcal{U}) \to y$, we have $W \in f(\mathcal{U})$, so $A = f^{-1}(W) \in \mathcal{U}$ and $\mathcal{U} \in \hat{A}$. Let $\mathcal{V} \in \hat{A}$, with limit $z = \bar{f}(\mathcal{V})$. Then $W \in f(\mathcal{V})$. If $z \notin W$, then $K \setminus W$ is a neighbourhood of $z$, so it is in $f(\mathcal{V})$, and it is disjoint from $W$, which is false. So $\bar{f}(\hat{A}) \subseteq W \subseteq V$, and $\bar{f}$ is continuous at $\mathcal{U}$.
:::

::: solution exr:tych-linear-extension
A point $R$ of $X = \{ 0, 1 \}^{P \times P}$ is a relation on $P$, with $p \mathrel{R} q$ when $R(p, q) = 1$. The space is compact by @thm:tych-cantor-cube. For a finite set $F \subseteq P$, let $C_F$ be the set of the relations whose restriction to $F$ is a linear order that contains $\le$ on $F$. The condition uses only the coordinates in $F \times F$, so $C_F$ is closed. It is not empty: a partial order on a finite set has a linear extension, built by taking a minimal element again and again, and any values outside $F \times F$ complete it. Since $C_{F_1 \cup \dots \cup F_n} \subseteq C_{F_1} \cap \dots \cap C_{F_n}$, the sets have the finite intersection property. By @thm:tcpt-fip some $R$ lies in all of them. For any $p, q, r \in P$, $R \in C_{\{ p, q, r \}}$ gives the laws of a linear order on these three points, and $p \le q$ gives $p \mathrel{R} q$. So $R$ is a linear order that extends $\le$.
:::

::: solution exr:tych-not-sequential
Let $n_0 < n_1 < \dots$, and let $A = \{ n_k : k \text{ even} \}$. Then $f_{n_k}(A) = 1$ for even $k$ and $0$ for odd $k$. The projection to the coordinate $A$ is continuous, so if $(f_{n_k})$ converged, then so would $(f_{n_k}(A))$ in the discrete space $\{ 0, 1 \}$. It does not, since it takes both values again and again. The space $X$ is compact by @thm:tych-cantor-cube.
:::

::: solution exr:tych-bounded-sequences
Let $g \colon \beta \mathbb{N} \to \mathbb{R}$ be continuous. Its image is compact by @thm:tcpt-image, so it is bounded, and so is $g \circ \iota$. Two continuous functions that agree on the dense set $\iota(\mathbb{N})$ are equal, by the remark in the proof of @thm:tych-stone-cech, so $g \mapsto g \circ \iota$ is injective. For a bounded sequence with $|x_n| \le M$, the map $n \mapsto x_n$ goes into the compact Hausdorff space $[-M, M]$. Part 3 of @thm:tych-beta-n extends it to a continuous $\bar{x} \colon \beta \mathbb{N} \to [-M, M]$, so the map is onto.
:::

::: solution exr:tych-tychonoff-papers
Guide. The paper says "bicompact" for compact, and gives a space of functions a topology that is the product topology. In the words of this chapter, the statement on products is @thm:tych-tychonoff. The space of all functions from a set $J$ to a compact space $K$, with this topology, is the product $K^J$, so it is compact by the theorem. Tychonoff's proof works with the points of the product directly. Compare it with the proof of Section 2, which uses ultrafilters.
:::

::: solution exr:tych-kelley-note
Guide. Write down the open and the closed sets of Kelley's spaces. The proof of @thm:tych-kelley uses three facts: each space $Y_i$ is compact, the set $X_i$ is closed in it, and the product of the spaces $Y_i$ holds a point that needs no choice. Check the three facts for each of the two topologies. Then the rest of the proof is the same.
:::

::: solution exr:tych-cech
Guide. Let $x \in X$. Since $X$ is locally compact, there are an open $U$ and a compact $K$ with $x \in U \subseteq K$. The set $\iota(K)$ is compact, so it is closed in $\beta X$. Since $\iota$ is an embedding, $\iota(U) = V \cap \iota(X)$ for an open set $V$ of $\beta X$. As $\iota(X)$ is dense, each point of $V$ is in the closure of $V \cap \iota(X) \subseteq \iota(K)$, so $V \subseteq \iota(K) \subseteq \iota(X)$. Thus $V$ is an open set of $\beta X$ that holds $\iota(x)$ and lies in $\iota(X)$, and $\iota(X)$ is open.
:::
