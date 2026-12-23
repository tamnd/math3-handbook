---
title: The tree of Perron
---

## One step

Take a triangle with a horizontal base of length $2b$ and divide it by the median from the opposite vertex. The two halves have bases of length $b$. We slide the right half to the left by $2(1 - \alpha) b$, where $\frac12 \le \alpha < 1$. The left panel of @fig:hkk-step shows the result.

::: figure fig:hkk-step {fig=n13-hkk-step width=0.95}
Left: one step with $\alpha = \frac34$. The union of the two halves consists of the heart (dark), which is the first triangle made smaller by the factor $\frac34$, and of two ears. Right: the tree for $k = 3$, and the reflection of each thin triangle at its own vertex. Below the vertices the triangles overlap, and above them the reflections are disjoint.
:::

::: lemma lem:hkk-step (One step of the tree) {lean="none: new; Mathlib has no such construction"}
Let $T$ be the first triangle. The union of the left half and of the moved right half consists of a triangle similar to $T$ with the ratio $\alpha$, the *heart*, and of two *ears* with the total area $2(1 - \alpha)^2 \, |T|$. The base of the heart is the union of the two bases. So the union has the area
$$ \big( \alpha^2 + 2(1 - \alpha)^2 \big) \, |T| . $$ {#eq:hkk-step}
:::

::: proof
A linear map that keeps horizontal lines horizontal multiplies all areas by one factor, and it keeps the ratios of lengths on these lines. So we may take the height $1$. Let $T$ have the vertices $(0, 0)$, $(2b, 0)$ and $(a, 1)$. We compute the length of the union on the line of height $y$. Each half gives an interval of length $\ell = b(1 - y)$. At first the right interval begins where the left one ends. After the slide it begins $\ell - s$ to the right of the start of the left one, with $s = 2(1 - \alpha) b$.

- For $0 \le y \le 2\alpha - 1$ we have $\ell \ge s$. The union is one interval of length $2\ell - s$.
- For $2\alpha - 1 \le y \le \alpha$ we have $\frac s2 \le \ell \le s$. The two intervals still meet, but the right one begins first. The union is one interval of length $s$.
- For $\alpha \le y \le 1$ the two intervals have no common interior point. The total length is $2\ell$.

The heart is bounded by the base, the left side of the left half and the moved right side of the right half. On the line of height $y \le \alpha$ it has the length $2\ell - s = 2b(\alpha - y)$, so it is a triangle with the base $2\alpha b$ and the height $\alpha$, similar to $T$. It is part of the union. The rest of the union has the length $s - (2\ell - s) = 2b(y - 2\alpha + 1)$ for $2\alpha - 1 \le y \le \alpha$ and $2b(1 - y)$ for $\alpha \le y \le 1$. Both functions have the maximum $2b(1 - \alpha)$ at $y = \alpha$. So the rest has the area $2b(1 - \alpha)^2 = 2(1 - \alpha)^2 |T|$, because $|T| = b$.
:::

For $\alpha = \frac23$ the area is least, namely $\frac23 |T|$. One step cannot do more. But the heart is again a triangle, so we can continue with hearts.

## Many steps

::: theorem thm:hkk-perron (The tree of Perron) {lean="none: new; Mathlib has no such construction"}
Let $T$ be a triangle, $k \ge 1$ and $\frac12 < \alpha < 1$. Divide the base of $T$ into $2^k$ equal parts, and join the points of division to the opposite vertex. The $2^k$ thin triangles have translates $T_1, \dots, T_{2^k}$ with bases inside the base of $T$ and
$$ \Big| \bigcup_{j=1}^{2^k} T_j \Big| \le \big( \alpha^{2k} + 2(1 - \alpha) \big) \, |T| . $$ {#eq:hkk-perron}
:::

The union is a **Perron tree**. In step $i$ we join pairs of neighbor groups, and get groups of $2^i$ thin triangles. The hearts of two neighbor groups are two halves of one triangle, so the lemma applies to them.

::: proof
Let $T_m^{(i)}$, $m = 1, \dots, 2^{k-i}$, be the triangles over the parts of the base of $T$ that we get by a division into $2^{k-i}$ equal parts. Each of them is the union of $2^i$ thin triangles. We show by induction on $i$: the thin triangles of $T_m^{(i)}$ can be translated so that their union contains a translate $H_m^{(i)}$ of $\alpha^i \, T_m^{(i)}$. All their bases are in the base of this heart, and the left end of this base is the left end of the base of $T_m^{(i)}$. The total area outside the hearts $H_1^{(i)}, H_2^{(i)}, \dots$ is at most
$$ \sum_{l=0}^{i-1} 2(1 - \alpha)^2 \, \alpha^{2l} \, |T| . $$ {#eq:hkk-ears}
For $i = 0$ the hearts are the thin triangles, and nothing is outside.

*The step from $i$ to $i + 1$.* Let $m$ be odd. The triangles $T_m^{(i)}$ and $T_{m+1}^{(i)}$ are the halves of a triangle $T' = T_{(m+1)/2}^{(i+1)}$. So $\alpha^i T_m^{(i)}$ and $\alpha^i T_{m+1}^{(i)}$ are, up to translations, the two halves of $\alpha^i T'$. We keep the group of $T_m^{(i)}$ fixed and move the group of $T_{m+1}^{(i)}$ to the left, until its heart has the place that @lem:hkk-step gives to the moved right half. The union of the two hearts then contains a new heart, a translate of $\alpha \cdot \alpha^i T'$. Its base is the union of the two old bases, and its left end has not moved. The ears have the area $2(1 - \alpha)^2 \alpha^{2i} |T'|$. The sum of these areas over all pairs is $2(1 - \alpha)^2 \alpha^{2i} |T|$. The parts outside the old hearts only move, so their area does not grow. This proves @eq:hkk-ears for $i + 1$.

*The end.* For $i = k$ there is one heart, with the area $\alpha^{2k} |T|$. Since $\sum_l \alpha^{2l} \le \frac{1}{1 - \alpha^2}$, the rest has at most the area
$$ \frac{2(1 - \alpha)^2}{1 - \alpha^2} \, |T| = \frac{2(1 - \alpha)}{1 + \alpha} \, |T| \le 2(1 - \alpha) \, |T| . $$
:::

The proof gives the smaller bound $\alpha^{2k} + \frac{2(1 - \alpha)}{1 + \alpha}$, but the simple form shows how to choose $\alpha$. We want $\alpha$ near $1$ and $\alpha^{2k}$ small. With $\alpha = 1 - \frac{\log k}{k}$ we have $\alpha^{2k} \le e^{-2\log k} = k^{-2}$. So the bound is at most $k^{-2} + \frac{2\log k}{k}$, which tends to $0$. The tree has the $2^k$ directions of the thin triangles, and an area as small as we like (@fig:hkk-tree).

::: figure fig:hkk-tree {fig=n13-hkk-tree width=0.95}
Trees for $k = 2$, $4$ and $6$ from an equilateral triangle, with the ratio $\alpha_k = k^{-1/(2k-1)}$ of @ex:hkk-bound. Their areas are $0.534$, $0.360$ and $0.280$ times the area of the triangle.
:::

::: example ex:hkk-bound (The bound and the area)
The bound @eq:hkk-perron is least for $\alpha_k = k^{-1/(2k-1)}$ (@exr:hkk-best-ratio). The table has this ratio, the bound and the smaller bound of the proof. For $k \le 10$ it also has the exact area of the tree, computed as in Section 12.9. All areas are multiples of $|T|$.

| $k$ | $\alpha_k$ | bound @eq:hkk-perron | bound of the proof | area |
| --- | --- | --- | --- | --- |
| $5$ | $0.8363$ | $0.495$ | $0.346$ | $0.314$ |
| $10$ | $0.8859$ | $0.317$ | $0.210$ | $0.198$ |
| $20$ | $0.9261$ | $0.194$ | $0.123$ | |
| $50$ | $0.9613$ | $0.0967$ | $0.0587$ | |
| $100$ | $0.9771$ | $0.0555$ | $0.0329$ | |
| $1000$ | $0.9966$ | $0.0079$ | $0.0045$ | |

The numbers fall slowly. A tree with $k = 1000$ would need $2^{1000}$ triangles. With a different ratio in each step the bound becomes $\frac{2}{k+2}$ (@exr:hkk-best-ratio), and Section 12.5 shows that no way to slide the triangles gives less than $\frac ck$.
:::

## Above the vertices

Below the vertices the thin triangles overlap strongly. What do their extensions beyond the vertices do? The slides give a clear order.

::: lemma lem:hkk-reach (Disjoint reflections) {lean="none: new; Mathlib has no such construction"}
Let $T_1, \dots, T_{2^k}$ be the triangles that the proof of @thm:hkk-perron constructs, numbered from left to right as in $T$. The steps may have different ratios, if all of them are in $[\frac12, 1)$. Let $R_j$ be the reflection of $T_j$ at the vertex $V_j$ of $T_j$ opposite to the base. Then $R_1, \dots, R_{2^k}$ are pairwise disjoint.
:::

::: proof
Let the base be horizontal, let the height be $1$, and let $V = (a, 1)$ be the vertex of $T$. Let $V_j = V + (t_j, 0)$. We show that $t_{i} > t_{j}$ for $i < j$.

*The order of the translations.* We show by induction on the steps that in each group the translations decrease strictly from left to right. At first each group has one triangle. Let the groups before a step stand on parts of the base of length $L$, and let their hearts have bases of length $\beta$. The heart of a group begins at the left end of its part, and it ends where the base of the last triangle ends. So in each group the first triangle has not moved, and the last one has moved to the left by $L - \beta$. By the induction hypothesis all translations inside a group are in $[-(L - \beta), 0]$. If the step has the ratio $\alpha$, it moves the right group to the left by $(L - \beta) + 2(1 - \alpha)\beta$, which is more than $L - \beta$. So all translations of the right group are now less than $-(L - \beta)$, and those of the left group are not. Hence the translations decrease strictly in the new group. At the end there is one group.

*The intervals.* Let $x_0 < x_1 < \dots$ be the points of division of the base, so that $T_j$ has the base $[x_{j-1}, x_j] + t_j$. At the height $1 + y$ with $0 \le y \le 1$, the set $R_j$ is the interval
$$ \big[ \, a + t_j + y (a - x_j) , \ a + t_j + y (a - x_{j-1}) \, \big] . $$
Let $i < j$. Then $x_i \le x_{j-1}$ and $t_j < t_i$. So the right end of the interval of $R_j$ is less than $a + t_i + y(a - x_i)$, the left end of the interval of $R_i$.
:::

So the $2^k$ sets $R_j$ have the full area $|T|$ together, while the $T_j$ lie in a small set. We will use this contrast twice: for means over rectangles, and for the disc as a multiplier.

::: check chk:hkk-perron
1. Compute the area of @eq:hkk-step for $\alpha = \frac12$, $\frac23$ and $\frac34$.
2. Why must the hearts of two neighbor groups have the same height?
3. In which order are the vertices $V_1, \dots, V_{2^k}$ on their line?
4. Let the $T_j$ be the thin triangles without slides. Are the sets $R_j$ disjoint?
:::
