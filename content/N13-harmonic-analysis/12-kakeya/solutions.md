---
title: Solutions
---

## Check your understanding

::: answer chk:hkk-opening
1. Through $\frac\pi3$, the angle of the triangle. The sector of radius $1$ at a vertex reaches the opposite side only at its midpoint.
2. The diameter in the direction $e$ is a unit segment. Two points of a disc of diameter $d < 1$ have a distance of at most $d$.
3. The union of $K$ and of its rotation by $\frac\pi2$. The second set has the directions with an angle in $[\frac\pi2, \pi]$.
:::

::: answer chk:hkk-perron
1. The factors are $\frac34$, $\frac23$ and $\frac{11}{16}$.
2. The lemma is for the two halves of one triangle, which have the same height and equal bases. If the heights differ, the sides are not parallel in the right way, and the union has no heart similar to the whole triangle.
3. From right to left: $V_1$ is the first from the right, because $t_1 > t_2 > \dots$.
4. All $R_j$ contain the common vertex, so they are not disjoint.
:::

::: answer chk:hkk-besicovitch
1. The limit of the segments $I + v_i$ must be in each $\overline{U_m}$. The segment $I + v_i$ is in $U_m$ for all $i \ge m$ because the sets are nested, and the limit is in $\overline{U_m}$ because this set is closed.
2. The thin triangles move by less than the length of the base of the triangle that we cut. So they stay in the neighborhood $U$ if this base is short.
3. It is $\frac{1}{\sin 0.001} = 1000$.
4. Yes. The sets $\overline{U_i}$ are then compact and connected, and the intersection of a decreasing sequence of compact connected sets is connected.
:::

::: answer chk:hkk-rectangles
1. It is $1$: a mean of $|f|$ is at most $\lVert f \rVert_\infty$, and constants give equality.
2. For $f = 1_E$ and $\beta = \frac17$ the left side is at least $|T| = \frac12$, and the right side is at most $C 7^p \varepsilon$.
3. The rectangle around $T_j \cup R_j$ has an area of at most $3w$, so $T_j$ is a fixed part of it. Around a wide triangle there is such a rectangle too, but without thin triangles we have no tree with a small area.
:::

::: answer chk:hkk-maximal
1. Each mean of $|f|$ is at most $\lVert f \rVert_\infty$.
2. It is $\delta^2$, the area of a square.
3. Here $K_\delta 1_{E_\delta} = 1$, so $2\pi \le C^2 \log \frac1\delta \, |E_\delta|$. If $|E_\delta| = \infty$, nothing is to prove.
4. In the bound for the sum of the overlaps. In $\mathbb{R}^n$ there are about $m^{n-2}$ directions at an angle of about $m\delta$ to a given one, and the sum becomes a power of $\frac1\delta$ times $|T_j|$.
:::

::: answer chk:hkk-dimension
1. The sets $E_k$ of balls of one size contain only a part of each segment, of a length that is as small as $\frac{1}{2k^2}$. So we need the bound for tubes that are filled only in part.
2. As in @eq:hkk-restricted, $\lambda^2 \sigma(S) \le C \delta^{-1/2} |E|$. So $n - s_0 = \frac12$, and the dimension is at least $\frac32$.
3. It is $3$: at least $2 + 1$ by the two facts, and at most $3$ in $\mathbb{R}^3$.
:::
