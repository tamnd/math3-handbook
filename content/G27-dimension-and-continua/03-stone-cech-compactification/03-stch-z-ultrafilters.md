---
title: Points from zero sets
---

This section builds $\beta X$ again from the zero sets of $X$, as Gillman and Jerison do [@gillmanjerison1960]. A point is a maximal family of zero sets.

In this section $X$ is a Tychonoff space and $\mathcal{Z}(X)$ is the family of its zero sets. For $x \in X$ we put $p_x = \{ Z \in \mathcal{Z}(X) : x \in Z \}$.

## Z-filters

::: definition def:stch-z-filter (Z-filter, z-ultrafilter) {lean="none: the filters of Mathlib are filters of sets, and z-filters are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
A **z-filter** on $X$ is a nonempty family $\mathcal{F} \subseteq \mathcal{Z}(X)$ with three properties.

1. $\varnothing \notin \mathcal{F}$.
2. If $Z_1, Z_2 \in \mathcal{F}$, then $Z_1 \cap Z_2 \in \mathcal{F}$.
3. If $Z \in \mathcal{F}$ and $Z \subseteq Z'$ with $Z' \in \mathcal{Z}(X)$, then $Z' \in \mathcal{F}$.

A **z-ultrafilter** is a z-filter that is not a proper subset of another z-filter. A z-filter $\mathcal{F}$ is prime when $Z_1 \cup Z_2 \in \mathcal{F}$ implies $Z_1 \in \mathcal{F}$ or $Z_2 \in \mathcal{F}$.
:::

This is the definition of a filter (@def:club-filter) with zero sets in place of all subsets. For a discrete $X$ the two agree (@exr:stch-discrete-z).

The family $p_x$ is a z-ultrafilter. Let $\mathcal{F} \supseteq p_x$ be a z-filter and $Z \in \mathcal{F}$. If $x \notin Z$, the function $f$ of the proof of @lem:stch-zero-sets, part 5, with $F = Z$ gives the zero set $W = \{ f \le \tfrac12 \}$, which contains $x$ and misses $Z$. Then $W \in p_x$ and $\varnothing = W \cap Z \in \mathcal{F}$, which is false. So $\mathcal{F} = p_x$.

::: lemma lem:stch-z-ultra (Z-ultrafilters) {lean="none: the filters of Mathlib are filters of sets, and z-filters are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. Each family $\mathcal{S} \subseteq \mathcal{Z}(X)$ with the finite intersection property is a subset of a z-ultrafilter.
2. A z-filter $p$ is a z-ultrafilter exactly when each zero set that meets every member of $p$ is in $p$.
3. Each z-ultrafilter is prime.
4. Each prime z-filter is a subset of exactly one z-ultrafilter.
5. If $X$ is compact, then each z-ultrafilter is $p_x$ for exactly one $x \in X$.
:::

::: proof
1. The zero sets that contain a finite intersection of members of $\mathcal{S}$ form a z-filter (@lem:stch-zero-sets). Order the z-filters that contain $\mathcal{S}$ by inclusion. The union of a nonempty chain of them is a z-filter, since two members lie in one filter of the chain. The empty chain has the upper bound of the first sentence. Zorn's lemma (@thm:cho-zorn) gives a maximal one, $p$. Each z-filter that contains $p$ contains $\mathcal{S}$, so it is $p$.

2. Let $p$ be a z-ultrafilter, and let $Z$ meet each member of $p$. The zero sets that contain a set $Z \cap A$ with $A \in p$ form a z-filter that contains $p$ and $Z$. By maximality it is $p$, so $Z \in p$. Conversely, let $p$ have the property, and let $q \supseteq p$ be a z-filter. Each $Z \in q$ meets each $A \in p$, since $Z \cap A \in q$. So $Z \in p$, and $q = p$.

3. Let $Z_1 \cup Z_2 \in p$ with $Z_1, Z_2 \notin p$. By part 2 there are $A_1, A_2 \in p$ with $Z_1 \cap A_1 = Z_2 \cap A_2 = \varnothing$. Then $(Z_1 \cup Z_2) \cap A_1 \cap A_2 = \varnothing$ is in $p$, which is false.

4. A prime z-filter $\mathcal{F}$ lies in a z-ultrafilter $p$ by part 1. Let $q \ne p$ be a second one. There is $A \in p$ with $A \notin q$, and by part 2 there is $B \in q$ with $A \cap B = \varnothing$. By @lem:stch-zero-sets, part 4, there are zero sets $W_1, W_2$ with $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ and $W_2 \cap B = \varnothing$. As $X \in \mathcal{F}$, one of $W_1, W_2$ is in $\mathcal{F}$. It is not $W_1$, since $W_1 \cap A = \varnothing$ and $A \in p \supseteq \mathcal{F}$. So $W_2 \in \mathcal{F}$, and $W_2 \notin q$ since $W_2 \cap B = \varnothing$. So $q \not\supseteq \mathcal{F}$.

5. By @thm:tcpt-fip there is $x \in \bigcap p$. Then $p \subseteq p_x$, so $p = p_x$. For $x \ne y$, @lem:stch-zero-sets, part 5, gives a zero set that contains $y$ and not $x$, so $p_x \ne p_y$.
:::

::: example ex:stch-z-interval (The z-ultrafilters of two intervals)
By part 5 the z-ultrafilters of $[0, 1]$ are the families $p_x$. The space $(0, 1]$ has more. The zero sets $(0, \frac1n] = Z(\max(t - \frac1n, 0))$ have the finite intersection property and an empty intersection. By part 1 they lie in a z-ultrafilter $p$, and $p \ne p_x$ for each $x$, since $(0, \frac1n] \notin p_x$ when $\frac1n < x$.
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

::: proof
*Step 1: the topology.* By @lem:stch-z-ultra, part 3, and the properties of a z-filter, $\hat{Z}_1 \cup \hat{Z}_2 = (Z_1 \cup Z_2)^{\wedge}$ and $\hat{Z}_1 \cap \hat{Z}_2 = (Z_1 \cap Z_2)^{\wedge}$. Also $\hat{\varnothing} = \varnothing$ and $\hat{X} = \beta_z X$. Let the closed sets be the intersections of families of sets $\hat{Z}$. They are closed under finite unions, since $\bigcap_i \hat{Z}_i \cup \bigcap_j \hat{W}_j = \bigcap_{i, j} (Z_i \cup W_j)^{\wedge}$, so they are the closed sets of a topology.

*Step 2: compactness.* Each closed set is an intersection of basic closed sets, so by @thm:tcpt-fip it is enough to take a family $\{ \hat{Z}_i : i \in I \}$ of basic closed sets with the finite intersection property. Indeed, if closed sets $C_j$ have the finite intersection property and $C_j = \bigcap_i \hat{Z}_{j,i}$, then the family of all $\hat{Z}_{j,i}$ has the finite intersection property and the same intersection. As $\hat{Z}_1 \cap \dots \cap \hat{Z}_n = (Z_1 \cap \dots \cap Z_n)^{\wedge} \ne \varnothing$, the family $\{ Z_i \}$ has the finite intersection property. By @lem:stch-z-ultra, part 1, a z-ultrafilter $p$ contains all $Z_i$, and $p \in \bigcap_i \hat{Z}_i$.

*Step 3: the Hausdorff property.* Let $p \ne q$. As in the proof of @lem:stch-z-ultra, part 4, there are $A \in p$, $B \in q$ and zero sets $W_1, W_2$ with $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ and $W_2 \cap B = \varnothing$. Then $W_1 \notin p$ and $W_2 \notin q$. So $U = \beta_z X \setminus \hat{W}_1$ and $V = \beta_z X \setminus \hat{W}_2$ are open neighbourhoods of $p$ and $q$, and $U \cap V$ is the complement of $(W_1 \cup W_2)^{\wedge} = \beta_z X$.

*Step 4: the embedding.* The map $\iota$ is injective by @lem:stch-z-ultra, part 5, and its proof. For each zero set, $\iota^{-1}(\hat{Z}) = Z$, so $\iota$ is continuous, and $\iota(Z) = \hat{Z} \cap \iota(X)$. Each closed set of $X$ is an intersection $\bigcap_i Z_i$ of zero sets (@lem:stch-zero-sets, part 5), so its image is the closed set $\bigcap_i \hat{Z}_i \cap \iota(X)$ of $\iota(X)$. So $\iota$ is an embedding.

The closed set $\hat{Z}$ contains $\iota(Z)$. If $p \in \hat{Z}$ and $\hat{W} \supseteq \iota(Z)$, then $Z \subseteq W$, so $W \in p$ and $p \in \hat{W}$. So $\hat{Z} = \overline{\iota(Z)}$, and for $Z = X$ this says that $\iota(X)$ is dense.

*Step 5: the extension.* For $p \in \beta_z X$ let $p_f = \{ Z' \in \mathcal{Z}([a, b]) : f^{-1}(Z') \in p \}$. As $f^{-1}(Z(g)) = Z(g \circ f)$ and preimages keep intersections, unions and inclusions, $p_f$ is a prime z-filter on $[a, b]$. By @lem:stch-z-ultra, parts 4 and 5, it lies in exactly one z-ultrafilter, which is $p_r$ for one $r \in [a, b]$.

For $s \in [a, b]$ and $\varepsilon > 0$ let $J_\varepsilon(s) = \{ t \in [a, b] : \lvert t - s \rvert \le \varepsilon \}$ and $K_\varepsilon(s) = \{ t \in [a, b] : \lvert t - s \rvert \ge \varepsilon \}$. They are zero sets (@lem:stch-zero-sets, part 3) with union $[a, b] \in p_f$. As $p_f \subseteq p_r$ and $r \notin K_\varepsilon(r)$, primeness gives $J_\varepsilon(r) \in p_f$, that is, $f^{-1}(J_\varepsilon(r)) \in p$. Conversely, if $J_\varepsilon(s) \in p_f \subseteq p_r$ for each $\varepsilon$, then $r \in J_\varepsilon(s)$ for each $\varepsilon$, and $s = r$. As $x \in f^{-1}(J_\varepsilon(f(x)))$ for each $\varepsilon$, $\bar{f}(p_x) = f(x)$.

For the continuity at $p$, let $r = \bar{f}(p)$ and $\varepsilon > 0$. The zero set $W = f^{-1}(K_\varepsilon(r))$ misses $f^{-1}(J_{\varepsilon/2}(r)) \in p$, so $W \notin p$, and $U = \beta_z X \setminus \hat{W}$ is an open neighbourhood of $p$. Let $q \in U$ and $s = \bar{f}(q)$ with $\lvert s - r \rvert > \varepsilon$. For $\delta = \lvert s - r \rvert - \varepsilon$ we get $J_\delta(s) \subseteq K_\varepsilon(r)$, so $W \supseteq f^{-1}(J_\delta(s)) \in q$, and $q \notin U$. So $\lvert \bar{f} - r \rvert \le \varepsilon$ on $U$.

*Step 6: the identification.* A bounded continuous $g$ on $\iota(X)$ has the extension $\bar{f}$ for $f = g \circ \iota$. So $\iota(X)$ is C*-embedded in $\beta_z X$, and @prop:stch-c-star-criterion and @thm:tych-stone-cech give part 4.
:::

So we may take $\beta X = \beta_z X$, and the $p$ of @ex:stch-z-interval is a point of the remainder of $(0, 1]$.

::: check chk:stch-z-ultrafilters
1. Show directly that $p_x$ is a prime z-filter.
2. Let $X = (0, 1]$ and $f(t) = \sin(1/t)$. Let $p$ be a z-ultrafilter that contains the sets $\{ 1/(2 \pi n + \pi/2) : n \ge k \}$ for all $k \ge 1$. Find $\bar{f}(p)$.
3. Let $X$ be discrete. Show that each set $\hat{Z}$ is open as well as closed in $\beta_z X$.
:::
