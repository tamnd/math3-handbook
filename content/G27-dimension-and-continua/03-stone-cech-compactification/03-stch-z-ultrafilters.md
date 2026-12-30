---
title: Points from zero sets
---

This section builds $\beta X$ a second time, from the zero sets of $X$ only, as Gillman and Jerison do [@gillmanjerison1960]. A point is a maximal family of zero sets.

In this section $X$ is a Tychonoff space and $\mathcal{Z}(X)$ is the family of its zero sets. For $x \in X$ we put $p_x = \{ Z \in \mathcal{Z}(X) : x \in Z \}$.

## Z-filters

::: definition def:stch-z-filter (Z-filter, z-ultrafilter) {lean="none: the filters of Mathlib are filters of sets, and z-filters are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
A **z-filter** on $X$ is a nonempty family $\mathcal{F} \subseteq \mathcal{Z}(X)$ with three properties.

1. $\varnothing \notin \mathcal{F}$.
2. If $Z_1, Z_2 \in \mathcal{F}$, then $Z_1 \cap Z_2 \in \mathcal{F}$.
3. If $Z \in \mathcal{F}$ and $Z \subseteq Z'$ with $Z' \in \mathcal{Z}(X)$, then $Z' \in \mathcal{F}$.

A **z-ultrafilter** is a z-filter that is not a proper subset of another z-filter. A z-filter $\mathcal{F}$ is prime when $Z_1 \cup Z_2 \in \mathcal{F}$ implies $Z_1 \in \mathcal{F}$ or $Z_2 \in \mathcal{F}$.
:::

This is the definition of a filter (@def:club-filter) with the subsets of $X$ replaced by the zero sets. When $X$ is discrete, each set $A$ is the zero set of the indicator function of $X \setminus A$, so the z-filters are the filters and the z-ultrafilters are the ultrafilters.

The family $p_x$ is a z-filter. It is a z-ultrafilter. Let $\mathcal{F} \supseteq p_x$ be a z-filter and $Z \in \mathcal{F}$. If $x \notin Z$, then by @def:ury-completely-regular there is a continuous $f \colon X \to [0, 1]$ with $f(x) = 0$ and $f = 1$ on $Z$. The zero set $W = \{ f \le \tfrac12 \}$ is in $p_x$ and $W \cap Z = \varnothing$. Then $\varnothing \in \mathcal{F}$, which is false. So $x \in Z$, and $\mathcal{F} = p_x$.

::: lemma lem:stch-z-ultra (Z-ultrafilters) {lean="none: the filters of Mathlib are filters of sets, and z-filters are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. Each family $\mathcal{S} \subseteq \mathcal{Z}(X)$ with the finite intersection property is a subset of a z-ultrafilter.
2. A z-filter $p$ is a z-ultrafilter exactly when each zero set that meets every member of $p$ is in $p$.
3. Each z-ultrafilter is prime.
4. Each prime z-filter is a subset of exactly one z-ultrafilter.
5. If $X$ is compact, then each z-ultrafilter is $p_x$ for exactly one $x \in X$.
:::

::: proof
1. Let $\mathcal{F}_0$ be the family of the zero sets that contain a finite intersection $S_1 \cap \dots \cap S_n$ of members of $\mathcal{S}$. Finite intersections of zero sets are zero sets (@lem:stch-zero-sets), so $\mathcal{F}_0$ is a z-filter. Order the z-filters that contain $\mathcal{S}$ by inclusion. The union of a nonempty chain of them is a z-filter: two members lie in one filter of the chain, so their intersection is in the union. Zorn's lemma (@thm:cho-zorn) gives a maximal z-filter $p \supseteq \mathcal{S}$. Each z-filter that contains $p$ contains $\mathcal{S}$, so it is $p$.

2. Let $p$ be a z-ultrafilter, and let $Z$ meet each member of $p$. The zero sets that contain a set $Z \cap A$ with $A \in p$ form a z-filter, since $(Z \cap A_1) \cap (Z \cap A_2) = Z \cap (A_1 \cap A_2)$. It contains $p$ and $Z$. By maximality it is $p$, so $Z \in p$. Conversely, suppose that $p$ has the property, and let $q \supseteq p$ be a z-filter. Each $Z \in q$ meets each $A \in p$, since $Z \cap A \in q$. So $Z \in p$, and $q = p$.

3. Let $Z_1 \cup Z_2 \in p$ with $Z_1, Z_2 \notin p$. By part 2 there are $A_1, A_2 \in p$ with $Z_1 \cap A_1 = \varnothing$ and $Z_2 \cap A_2 = \varnothing$. Then $(Z_1 \cup Z_2) \cap A_1 \cap A_2 = \varnothing$ is in $p$, which is false.

4. Let $\mathcal{F}$ be a prime z-filter. It has the finite intersection property, so part 1 gives a z-ultrafilter $p \supseteq \mathcal{F}$. Let $q \ne p$ be a second one. Since $p \not\subseteq q$, there is $A \in p$ with $A \notin q$. By part 2 there is $B \in q$ with $A \cap B = \varnothing$. By @lem:stch-zero-sets, part 4, there are zero sets $W_1, W_2$ with $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ and $W_2 \cap B = \varnothing$. Now $X \in \mathcal{F}$, so $W_1 \in \mathcal{F}$ or $W_2 \in \mathcal{F}$. In the first case $W_1$ and $A$ are disjoint members of $p$. In the second case $W_2$ and $B$ are disjoint members of $q$. Both are false, so $q \not\supseteq \mathcal{F}$.

5. A z-ultrafilter $p$ is a family of closed sets with the finite intersection property. By @thm:tcpt-fip there is $x \in \bigcap p$. Then $p \subseteq p_x$, so $p = p_x$ by maximality. If $x \ne y$, then @lem:stch-zero-sets, part 5, gives a zero set $W$ with $x \in W$ and $y \notin W$, so $p_x \ne p_y$.
:::

::: example ex:stch-z-interval (The z-ultrafilters of two intervals)
The space $[0, 1]$ is compact, so its z-ultrafilters are the families $p_x$, one for each point, by part 5. The space $(0, 1]$ has more. The zero sets
$$ (0, \tfrac{1}{n}] = Z\bigl(\max(t - \tfrac{1}{n}, 0)\bigr), \qquad n \ge 1, $$
have the finite intersection property, and their intersection is empty. By part 1 they lie in a z-ultrafilter $p$. It is not $p_x$ for an $x \in (0, 1]$, since $(0, \frac1n] \notin p_x$ when $\frac1n < x$. Such a $p$ is a point of the remainder of the Stone-Čech compactification of $(0, 1]$, and Section 3.6 shows that there are $2^{\mathfrak{c}}$ of them.
:::

## The construction

For $Z \in \mathcal{Z}(X)$ put $\hat{Z} = \{ p \in \beta_z X : Z \in p \}$, where $\beta_z X$ is the set of the z-ultrafilters on $X$. For a discrete space this is the set $\hat{A}$ of @thm:tych-beta-n.

::: theorem thm:stch-z-construction (Stone-Čech compactification from z-ultrafilters) {lean="none: Mathlib builds StoneCech from ultrafilters of sets, not of zero sets; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a Tychonoff space.

1. The sets $\hat{Z}$ with $Z \in \mathcal{Z}(X)$ are a base of the closed sets of a topology on $\beta_z X$, and with it $\beta_z X$ is a compact Hausdorff space.
2. The map $\iota \colon X \to \beta_z X$, $\iota(x) = p_x$, is an embedding with dense image, and $\overline{\iota(Z)} = \hat{Z}$ for each zero set $Z$.
3. Let $f \colon X \to [a, b]$ be continuous. For each $p \in \beta_z X$ there is exactly one $r \in [a, b]$ with $f^{-1}([r - \varepsilon, r + \varepsilon]) \in p$ for all $\varepsilon > 0$. Put $\bar{f}(p) = r$. Then $\bar{f}$ is continuous and $\bar{f} \circ \iota = f$.
4. $(\beta_z X, \iota)$ is a Stone-Čech compactification of $X$. If $(\beta X, \iota')$ is one, then there is a homeomorphism $h \colon \beta_z X \to \beta X$ with $h \circ \iota = \iota'$.
:::

Before the proof, here is its plan. The zero sets are closed under finite unions and intersections, and z-ultrafilters exist by Zorn's lemma. The sets $\hat{Z}$ give a compact space by the finite intersection property. It is a Hausdorff space because disjoint zero sets lie in complements of zero sets that are disjoint. A bounded function extends by its limit along the z-ultrafilter, and this needs the uniqueness in @lem:stch-z-ultra, part 4. The criterion @prop:stch-c-star-criterion then finishes the proof.

::: proof
*Step 1: the topology.* If $Z_1 \in p$, then $Z_1 \cup Z_2 \in p$; and if $Z_1 \cup Z_2 \in p$, then $Z_1 \in p$ or $Z_2 \in p$, by @lem:stch-z-ultra, part 3. So
$$ \hat{Z}_1 \cup \hat{Z}_2 = (Z_1 \cup Z_2)^{\wedge}, \qquad \hat{Z}_1 \cap \hat{Z}_2 = (Z_1 \cap Z_2)^{\wedge}, $$
the second by the properties 2 and 3 of a z-filter. Also $\hat{\varnothing} = \varnothing$ and $\hat{X} = \beta_z X$. Let the closed sets be the intersections of families of sets $\hat{Z}$. They are closed under all intersections. They are closed under finite unions, since $\bigcap_i \hat{Z}_i \cup \bigcap_j \hat{W}_j = \bigcap_{i, j} (Z_i \cup W_j)^{\wedge}$. So they are the closed sets of a topology.

*Step 2: compactness.* Let $\mathcal{C}$ be a family of closed sets with the finite intersection property. Replace each member by the sets $\hat{Z}$ whose intersection it is. The new family $\{ \hat{Z}_i : i \in I \}$ has the finite intersection property and the same intersection. A finite intersection $\hat{Z}_1 \cap \dots \cap \hat{Z}_n = (Z_1 \cap \dots \cap Z_n)^{\wedge}$ is not empty, so $Z_1 \cap \dots \cap Z_n \ne \varnothing$. So the family $\{ Z_i \}$ has the finite intersection property, and by @lem:stch-z-ultra, part 1, a z-ultrafilter $p$ contains all $Z_i$. Then $p \in \bigcap_i \hat{Z}_i$. So $\beta_z X$ is compact by @thm:tcpt-fip.

*Step 3: the Hausdorff property.* Let $p \ne q$. As in the proof of @lem:stch-z-ultra, part 4, there are $A \in p$ and $B \in q$ with $A \cap B = \varnothing$, and zero sets $W_1, W_2$ with $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ and $W_2 \cap B = \varnothing$. Then $W_1 \notin p$ and $W_2 \notin q$. So $U = \beta_z X \setminus \hat{W}_1$ and $V = \beta_z X \setminus \hat{W}_2$ are open sets with $p \in U$ and $q \in V$. Their intersection is the complement of $(W_1 \cup W_2)^{\wedge} = \beta_z X$, so it is empty.

*Step 4: the embedding.* The family $p_x$ is a z-ultrafilter, as we saw before the lemma, and $\iota$ is injective by the proof of @lem:stch-z-ultra, part 5. For each zero set, $\iota^{-1}(\hat{Z}) = \{ x : Z \in p_x \} = Z$. So the preimages of the basic closed sets are closed, and $\iota$ is continuous. Also $\iota(Z) = \hat{Z} \cap \iota(X)$. Each closed set of $X$ is an intersection $\bigcap_i Z_i$ of zero sets (@lem:stch-zero-sets, part 5), and $\iota$ is injective, so its image is $\bigcap_i \hat{Z}_i \cap \iota(X)$, a closed set of $\iota(X)$. So $\iota$ is an embedding.

The closed set $\hat{Z}$ contains $\iota(Z)$. Conversely, let $p \in \hat{Z}$ and let $\hat{W}$ be a basic closed set that contains $\iota(Z)$. Then $Z \subseteq \iota^{-1}(\hat{W}) = W$, so $W \in p$ and $p \in \hat{W}$. The closure of $\iota(Z)$ is the intersection of the basic closed sets that contain it, so $p$ is in the closure. For $Z = X$ we get that $\iota(X)$ is dense.

*Step 5: the extension.* For $p \in \beta_z X$ let
$$ p_f = \{ Z' \in \mathcal{Z}([a, b]) : f^{-1}(Z') \in p \} . $$
The preimage of a zero set $Z(g)$ is the zero set $Z(g \circ f)$, and preimages keep intersections, unions and inclusions. So $p_f$ is a z-filter on $[a, b]$, and it is prime because $p$ is prime. By @lem:stch-z-ultra, parts 4 and 5, it lies in exactly one z-ultrafilter of $[a, b]$, and this one is $p_r$ for exactly one $r \in [a, b]$.

For $s \in [a, b]$ and $\varepsilon > 0$ let $J_\varepsilon(s) = \{ t \in [a, b] : \lvert t - s \rvert \le \varepsilon \}$ and $K_\varepsilon(s) = \{ t \in [a, b] : \lvert t - s \rvert \ge \varepsilon \}$. They are zero sets of $[a, b]$ (@lem:stch-zero-sets, part 3), and their union is $[a, b] \in p_f$. Since $p_f \subseteq p_r$ and $r \notin K_\varepsilon(r)$, primeness gives $J_\varepsilon(r) \in p_f$, that is, $f^{-1}(J_\varepsilon(r)) \in p$. Conversely, let $s$ have this property for each $\varepsilon$. Then $J_\varepsilon(s) \in p_f \subseteq p_r$, so $r \in J_\varepsilon(s)$ for each $\varepsilon$, and $s = r$. This proves the claim of part 3 on $r$.

If $p = p_x$, then $x \in f^{-1}(J_\varepsilon(f(x)))$ for each $\varepsilon$, so $\bar{f}(p_x) = f(x)$.

For the continuity at $p$, let $r = \bar{f}(p)$ and $\varepsilon > 0$. The zero set $W = f^{-1}(K_\varepsilon(r))$ does not meet $f^{-1}(J_{\varepsilon/2}(r)) \in p$, so $W \notin p$. Thus $U = \beta_z X \setminus \hat{W}$ is an open neighbourhood of $p$. Let $q \in U$ and $s = \bar{f}(q)$, and suppose that $\lvert s - r \rvert > \varepsilon$. Choose $\delta > 0$ with $\lvert s - r \rvert - \delta \ge \varepsilon$. Then $J_\delta(s) \subseteq K_\varepsilon(r)$, so $W \supseteq f^{-1}(J_\delta(s)) \in q$ and $W \in q$, which is false. So $\lvert \bar{f} - r \rvert \le \varepsilon$ on $U$.

*Step 6: the identification.* Let $g$ be a bounded continuous function on $\iota(X)$. Then $f = g \circ \iota$ is continuous with values in an interval $[a, b]$, and $\bar{f} \circ \iota = f$ says that $\bar{f}$ extends $g$. So $\iota(X)$ is C*-embedded in $\beta_z X$, and $(\beta_z X, \iota)$ is a Stone-Čech compactification by @prop:stch-c-star-criterion. The homeomorphism $h$ is given by @thm:tych-stone-cech.
:::

So we may take $\beta X = \beta_z X$ and $\iota(x) = p_x$. A point $p$ of $\beta X$ is then the family of the zero sets $Z$ with $p \in \overline{Z}$, by part 2. Section 3.4 uses this form.

::: check chk:stch-z-ultrafilters
1. Show directly that $p_x$ is a prime z-filter.
2. Let $X = (0, 1]$ and $f(t) = \sin(1/t)$. Let $p$ be a z-ultrafilter that contains the sets $\{ 1/(2 \pi n + \pi/2) : n \ge k \}$ for all $k \ge 1$. These sets are zero sets, since they are closed in a metric space. Find $\bar{f}(p)$.
3. Let $X$ be discrete. Show that each set $\hat{Z}$ is open as well as closed in $\beta_z X$.
:::
