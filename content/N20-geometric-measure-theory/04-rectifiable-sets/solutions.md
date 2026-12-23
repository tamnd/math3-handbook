---
title: Answers and solutions
---

## Check yourself

::: answer chk:rcfb-opening
1. There are $4^k$ squares with the side $4^{-k}$. The sum of the sides is $1$ for every $k$.
2. The map $h$ can stretch distances by the factor $\sqrt5$. So we get only $\sqrt5 \, \mathcal{H}^1(F) \ge 3$.
3. The $x$-axis works. The projection is $C$, which $2^k$ intervals of the length $4^{-k}$ cover for each $k$. The $y$-axis works too, and so does the diagonal, as we see in @sec:rcfb-unrectifiable.
:::

::: answer chk:rcfb-definition
1. The set $\mathbb{Q}^2$ is countable, so $\mathcal{H}^1(\mathbb{Q}^2) = 0$, and it is $1$-rectifiable. The plane is not. Its measure $\mathcal{H}^1$ is not σ-finite, because a set with $\mathcal{H}^1(A) < \infty$ has area $0$.
2. All of them. Take $f_1$ as the identity of $\mathbb{R}^n$.
3. It uses @thm:lipf-lusin, and it uses that $f$ maps the null set $Z$ to a null set. A continuous map can map a null set onto a square.
:::

::: answer chk:rcfb-tangent
1. The line through $0$ with the direction of $E$. One point has length $0$, and the point $x$ need not lie in $E$.
2. The integral of $\varphi$ over the ray from $0$ in the direction of the segment. So there is no approximate tangent line at an end point. The density there is $\frac12$.
3. The function $1$ does not have compact support. The integral over $T$ would be infinite, and the left side would be $r^{-m} \mathcal{H}^m(E)$, which does not look at the points near $x$.
:::

::: answer chk:rcfb-area
1. The tangential derivative maps the unit vector $(\cos \alpha, \sin \alpha)$ to $\cos \alpha$. So $J^E f = |\cos \alpha|$.
2. At the two poles, where $x_3 = \pm 1$. There the tangent plane is orthogonal to $e_3$.
3. For the coarea formula we compare the slices of $E$ with the slices in $\mathbb{R}^m$, and the map $g_i$ changes the measure $\mathcal{H}^{m-k}$ of a slice by a factor. This factor is close to $1$ only for small $\varepsilon$. The area formula is an exact identity for $g$ and for $f \circ g$ with any $\varepsilon$.
:::

::: answer chk:rcfb-cones
1. For $m = n$ we have $T = \mathbb{R}^n$ and $T^\perp = \{0\}$, so $X(x, T, a) = \mathbb{R}^n$. The lemma says that $E$ lies in the graph of the function from $\mathbb{R}^n$ to $\{0\}$, which is $\mathbb{R}^n$.
2. On one graph. For $x, y \in E$ the condition says $|P_{T^\perp}(y - x)| \le |P_T(y - x)|$. So $E$ is the graph of a function on $P_T(E)$ with the Lipschitz constant $1$, and this function extends to $T$.
3. The bound $\mu(\overline{B}(y_i, \frac{\rho_i}{4})) \ge \frac1j (\frac{\rho_i}{4})^m$ needs one $j$ for all $i$. For $y_i \in E'$ the number $j$ could grow with $i$.
:::

::: answer chk:rcfb-unrectifiable
1. $R$ is the segment and $U$ is $F$ without the points of the segment, up to null sets. The set $F$ meets the segment in $C \times \{0\}$, which is a null set.
2. Yes. If $U' \subset U$, then $\mathcal{H}^m(U' \cap f(\mathbb{R}^m)) \le \mathcal{H}^m(U \cap f(\mathbb{R}^m)) = 0$.
3. The theorem speaks about almost every $\theta$. The exceptional directions form a null set, and $\arctan 2$ is one of them.
:::

::: answer chk:rcfb-continua
1. One example is the closure $E$ of the graph of $\sin \frac1x$ over $(0, 1]$. It is compact and connected. Any two points in the image of $[0, 1]$ under a continuous map are joined by a path in the image, and no path in $E$ joins the points $(0, 0)$ and $(1, \sin 1)$. It has infinite length by @thm:rcfb-continua.
2. In @lem:rcfb-growth for the lower bound on the length in small balls. Then in Step 3, where a gap between two missing points would split $E_j$. And @lem:rcfb-blaschke needs it to show that $E$ is connected.
3. Yes. If the parts are $A_j$ and $B_j$ for all large $j$, then for a subsequence along which $\mathcal{H}^1(E_j)$ tends to its lower limit $A_j \to A$ and $B_j \to B$ by @lem:rcfb-blaschke, with $E = A \cup B$. Then $\mathcal{H}^1(E) \le \mathcal{H}^1(A) + \mathcal{H}^1(B) \le \liminf_j (\mathcal{H}^1(A_j) + \mathcal{H}^1(B_j))$. If $E_j$ is connected for infinitely many $j$ of the subsequence, use the theorem for these $j$.
:::

::: answer chk:rcfb-beta
1. For the subsets of a line. If $E$ is not contained in a line, then $E$ contains three points that are not on one line. For a cube $Q$ that is large enough $3Q$ contains them, if we take the $2^n$ large cubes at $0$: the union $3Q$ of $Q = [0, 2^k)^n$ contains $[-2^k, 2^k]^n$. Then $\beta_E(Q) > 0$.
2. For small cubes $3Q$ contains at most one point of $E$, so $\beta_E(Q) = 0$. For large cubes we have the bound of the text, whose sum over all levels is finite. Between them there are finitely many cubes with $E \cap 3Q \ne \emptyset$.
3. Yes. The set lies on the union of two segments, which is a continuum of finite length.
:::

::: answer chk:rcfb-computing
1. A point $y$ of the square $Q'$ lies in $3Q$ if and only if $Q$ is $Q'$ or one of its eight neighbors.
2. The sets $p_\theta(F_k)$ are compact and decrease. Their intersection is $p_\theta(F)$: if $t$ lies in all of them, then the compact sets $\{ x \in F_k : p_\theta(x) = t \}$ are nonempty and decrease, so they have a common point. The length of the intersection is the limit of the lengths.
3. The last sentence. All four points lie on one line, so the hull has only two corners.
:::

## Exercises

::: solution exr:rcfb-union
Let $E = \bigcup_j E_j$, and let the maps $f_{j,i}$ cover $E_j$ up to a null set $Z_j$. All $f_{j,i}$ together are countably many maps, and they cover $E$ up to the null set $\bigcup_j Z_j$. The set $E$ is measurable as a countable union of measurable sets. For a measurable subset $E' \subset E$ the maps of $E$ work too, because $E' \setminus \bigcup_i f_i(\mathbb{R}^m) \subset E \setminus \bigcup_i f_i(\mathbb{R}^m)$.
:::

::: solution exr:rcfb-koch-length
The length is $4^k \cdot 3^{-k} = (\frac43)^k$. We need $k > \frac{\log 100}{\log (4/3)} = 16.007\ldots$ So $k = 17$. Indeed $(\frac43)^{16} = 99.77$ and $(\frac43)^{17} = 133.03$.
:::

::: solution exr:rcfb-circle-tangent
Let $x = (\cos \alpha, \sin \alpha)$. Near $x$ the circle is the graph of a $C^1$ function over the line $T = \{ v : v \cdot x = 0 \}$, and the derivative at the point below $x$ is $0$. The other half of the circle has a positive distance from $x$, so it does not matter in the limit. By Step 1 in the proof of @thm:rcfb-tangent the approximate tangent line exists at every $x \in E$. It is $T_xE = T$, the set of the vectors orthogonal to $x$.

If $x \notin E$, then a ball $B(x, \delta)$ does not meet $E$. If $\varphi = 0$ outside $B(0, R)$, then the integral in @eq:rcfb-tangent is $0$ for $Rr < \delta$. The limit is $0$, and this is not the integral over a line for each $\varphi$. So there is no approximate tangent line.
:::

::: solution exr:rcfb-countable
We have $\mathcal{H}^1(D) = 0$. So $D$ is measurable, and it is $1$-rectifiable with any map $f_1$. Also $\mathcal{H}^1(D \cap f(\mathbb{R})) = 0$ for each $f$, so $D$ is purely $1$-unrectifiable. At every $x \in \mathbb{R}^n$ the integral in @eq:rcfb-tangent is $0$ for all $r$ and $\varphi$. The integral of $\varphi$ over a line $T$ through $0$ is positive if $\varphi \ge 0$ and $\varphi(0) > 0$. So $D$ has an approximate tangent line at no point.
:::

::: solution exr:rcfb-product
*Null sets.* Let $\mathcal{H}^m(Z) = 0$ and $\varepsilon > 0$, $\delta \in (0, 1)$. There are sets $Z_j$ that cover $Z$ and numbers $d_j \in (0, \delta)$ with $\operatorname{diam} Z_j \le d_j$ and $\sum_j d_j^m < \varepsilon$. (Take a cover with diameters that are small enough, and add a small number to each diameter.) Cut $[0, 1]$ into at most $\frac{1}{d_j} + 1 \le \frac{2}{d_j}$ intervals $I$ of length at most $d_j$. The sets $Z_j \times I$ cover $Z \times [0, 1]$ and have diameters of at most $\sqrt2 \, d_j$. The sum of the powers is at most
$$ \sum_j \frac{2}{d_j} (\sqrt2 \, d_j)^{m+1} = 2^{(m+3)/2} \sum_j d_j^m < 2^{(m+3)/2} \varepsilon . $$
Here $\delta$ and $\varepsilon$ are arbitrary. So $\mathcal{H}^{m+1}(Z \times [0, 1]) = 0$.

*The set $E \times [0, 1]$.* By @lem:rcfb-pieces $E = Z \cup \bigcup_i K_i$ with compact $K_i$ and a null set $Z$. So $E \times [0, 1]$ is the union of the compact sets $K_i \times [0, 1]$ and a null set, and it is measurable. If the Lipschitz maps $f_i$ cover $E$ up to a null set $Z'$, then the maps $(u, t) \mapsto (f_i(u), t)$ from $\mathbb{R}^{m+1}$ to $\mathbb{R}^{n+1}$ are Lipschitz. They cover $E \times [0, 1]$ up to a subset of $Z' \times [0, 1]$, which is a null set.
:::

::: solution exr:rcfb-image
Let $E = Z \cup \bigcup_i K_i$ as in @lem:rcfb-pieces. Then $f(E) = f(Z) \cup \bigcup_i f(K_i)$. The sets $f(K_i)$ are compact, and $\mathcal{H}^m(f(Z)) \le \operatorname{Lip}(f)^m \mathcal{H}^m(Z) = 0$. So $f(E)$ is measurable. If the maps $f_i$ cover $E$ up to a null set $Z'$, then the Lipschitz maps $f \circ f_i$ cover $f(E)$ up to a subset of the null set $f(Z')$.

The answer to the question is no. By @thm:rcfb-four-corner $F$ is purely $1$-unrectifiable. The Lipschitz map $(x, y) \mapsto (x + 2y, 0)$ sends it onto the segment $[0, 3] \times \{0\}$, which is $1$-rectifiable and has the length $3$.
:::

::: solution exr:rcfb-infinite
The set $E$ is the union of the lines $\mathbb{R} \times \{q\}$, $q \in \mathbb{Q}$. Each is the image of $\mathbb{R}$ under the Lipschitz map $t \mapsto (t, q)$. So $E$ is $1$-rectifiable.

Let $x = (x_1, x_2)$ and $r > 0$. For each of the infinitely many rational $q$ with $|q - x_2| < \frac r2$, the line $\mathbb{R} \times \{q\}$ meets $B(x, r)$ in a segment of the length $2\sqrt{r^2 - (q - x_2)^2} > \sqrt3 \, r$. So $\mathcal{H}^1(E \cap B(x, r)) = \infty$. Let $\varphi \in C_c(\mathbb{R}^2)$ with $\varphi \ge 0$ and $\varphi = 1$ on $B(0, 1)$. The integral of $\varphi(\frac{y - x}{r})$ over $E$ is at least $\mathcal{H}^1(E \cap B(x, r)) = \infty$.
:::

::: solution exr:rcfb-bv
The function $v$ is increasing, so $s$ is strictly increasing. Let $S = s([a, b])$. It is a subset of the interval $[s(a), s(b)] = [a, b + V]$, with the length $b - a + V$. For $x < x'$ the variations add (@prop:bv-additive), so $|u(x') - u(x)| \le v(x') - v(x)$, and
$$ |(x', u(x')) - (x, u(x))| \le (x' - x) + |u(x') - u(x)| \le s(x') - s(x) . $$
So the map $\gamma \colon S \to \mathbb{R}^2$, $\gamma(s(x)) = (x, u(x))$, has the Lipschitz constant $1$, and $\gamma(S) = G$. By @thm:lipf-kirszbraun it extends to a Lipschitz map on $\mathbb{R}$.

The function $u$ is the difference of the two increasing functions $v$ and $v - u$. So it is a Borel function, and its graph $G$ is a Borel set. Hence $G$ is $1$-rectifiable. By @prop:haus-lipschitz $\mathcal{H}^1(G) \le \mathcal{H}^1(S) \le b - a + V$.
:::

::: solution exr:rcfb-touching
Let $T$ be the $x$-axis. Each of the two parabolas is the graph of a $C^1$ function over $T$ with the derivative $0$ at $0$. They meet only in the point $0$. By @eq:rcfb-smooth-blow-up, applied to each of them near $0$, the limit is $2 \int_T \varphi \, d\mathcal{H}^1$. Take $\varphi \ge 0$ with $\varphi(0) > 0$ that depends only on $|x|$. Then all lines through $0$ give the same positive number, and the limit is twice this number. So $E$ has no approximate tangent line at $0$. The density there is $2$.

At every other point of $E$ the tangent line exists. By the corollary the tangent lines of the two parabolas agree at almost every common point. The only common point is $0$, a null set, so the corollary says nothing here. The tangent lines agree anyway.
:::

::: solution exr:rcfb-diagonal
The set $C$ is the union of $\frac14 C$ and $\frac14 C + \frac34$. The two similarities have the ratio $\frac14$, and they map the open interval $(0, 1)$ to the disjoint subintervals $(0, \frac14)$ and $(\frac34, 1)$. By @thm:haus-self-similar the dimension $s$ of $C$ satisfies $2 \cdot 4^{-s} = 1$, so $s = \frac12$.

A point $(t, t)$ lies in $F = C \times C$ if and only if $t \in C$. So the first diagonal meets $F$ in the image of $C$ under the map $t \mapsto (t, t)$, which multiplies distances by $\sqrt2$. This image has the dimension $\frac12$.

The set $C$ satisfies $1 - C = C$: since $\sum_j 3 \cdot 4^{-j} = 1$, the number $1 - \sum_j a_j 4^{-j}$ is $\sum_j (3 - a_j) 4^{-j}$, with digits in $\{0, 3\}$ again. So a point $(t, 1 - t)$ lies in $F$ if and only if $t \in C$, and the second diagonal gives the dimension $\frac12$ in the same way.
:::

::: solution exr:rcfb-arctan2
1. We have $F \subset F_k \subset [0, 1]^2$. So $[0, 3] = h(F) \subset h(F_k) \subset h([0, 1]^2) = [0, 3]$ by @eq:rcfb-onto.
2. A point $z = (x, y) \in F$ has digits $a_j, b_j \in \{0, 3\}$, and they are determined by $z$. Indeed the first digit tells if $x \le \frac14$ or $x \ge \frac34$, and so on. We have $h(z) = 3 \sum_j c_j 4^{-j}$ with $3c_j = a_j + 2b_j$. The map $(a_j, b_j) \mapsto c_j$ is a bijection onto $\{0, 1, 2, 3\}$. If $\frac t3$ has only one expansion in base $4$, then $t$ determines all $c_j$ and so $z$. The numbers in $[0, 1]$ with two expansions are the $i 4^{-k}$ with whole $i$ and $k$, $0 < i < 4^k$. Let $N$ be the countable set of the numbers $3i4^{-k}$.
3. No. Suppose that $A \subset F$ has $\mathcal{H}^1(A) > 0$ and that there is a Lipschitz map $g \colon h(A) \to A$ with $g(h(z)) = z$. By @thm:lipf-kirszbraun it extends to a Lipschitz map $g \colon \mathbb{R} \to \mathbb{R}^2$. Then $A \subset F \cap g(\mathbb{R})$. This is a null set, because $F$ is purely $1$-unrectifiable. This is a contradiction.
:::

::: solution exr:rcfb-circles
There are countably many such circles. The circle with the center $c$ and the radius $\rho > 0$ is the image of $\mathbb{R}$ under the Lipschitz map $t \mapsto c + \rho (\cos t, \sin t)$. So $E$ is $1$-rectifiable.

Let $B(x, r)$ be a ball. Choose a rational center $c$ with $|c - x| < \frac r4$. For each of the infinitely many rational $\rho \in (\frac r4, \frac r2)$ the circle around $c$ with the radius $\rho$ lies in $B(x, r)$, and its length is more than $\frac{\pi r}{2}$. These circles are disjoint. So $\mathcal{H}^1(E \cap B(x, r)) = \infty$.

The points of the parabola on the circle $(x - c_1)^2 + (y - c_2)^2 = \rho^2$ satisfy the equation $(x - c_1)^2 + (x^2 - c_2)^2 = \rho^2$. This is a polynomial equation of degree $4$ for $x$, so there are at most four such points. Hence the parabola meets $E$ in a countable set.
:::

::: solution exr:rcfb-projection-length
The function `Length(6, 1, q)` of the package gives the following numbers.

| $q$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| length | $0.2517$ | $1.3416$ | $0.5040$ | $0.2302$ | $0.3884$ | $0.5712$ | $0.6125$ | $0.7442$ |

For $q = 8$ the length is $0.7442$ at each stage from $1$ to $6$. We find the projection of $F$ in this direction. Let $e_j, f_j \in \{0, 1\}$ and $a_j = 3e_j$, $b_j = 3f_j$. Then
$$ x + 8y = 3 \sum_{j \ge 1} (e_j + 8 f_j) 4^{-j} = 6 f_1 + 3 \sum_{j \ge 1} (e_j + 2 f_{j+1}) 4^{-j} , $$
because $8 \cdot 4^{-j} = 2 \cdot 4^{-(j-1)}$. The digits $e_j + 2f_{j+1}$ take all values in $\{0, 1, 2, 3\}$, and they do not depend on $f_1$. So the image of $F$ is $[0, 3] \cup [6, 9]$, with the length $6$. The projection has the length $\frac{6}{\sqrt{65}} = 0.7442$. The stages have at least this length since $F \subset F_k$, and the stage $1$ has the length $\frac{24}{4 \sqrt{65}} = \frac{6}{\sqrt{65}}$. Since the stages decrease, all stages have this length.
:::

::: solution exr:rcfb-half
Let $L_j = \mathcal{H}^1(E_j)$ and $\ell = \liminf_j L_j$. We may assume $\ell < \infty$, and $L_j \to \ell$ for a subsequence. By @thm:rcfb-continua there are maps $\gamma_j$ of $[0, 1]$ onto $E_j$ with the constants $2L_j$. All $E_j$ lie in one ball. By the theorem of Arzelà and Ascoli a subsequence converges uniformly to a map $\gamma$, and $\gamma$ has the constant $2\ell$.

We show $\gamma([0, 1]) = E$. A point $\gamma(t)$ is the limit of the points $\gamma_j(t) \in E_j$, so its distance from $E$ is $0$. Let $x \in E$. There are $x_j \in E_j$ with $x_j \to x$, and $x_j = \gamma_j(t_j)$. For a subsequence $t_j \to t$, and then $\gamma_j(t_j) \to \gamma(t)$, since the convergence is uniform. So $x = \gamma(t)$. By @prop:haus-lipschitz $\mathcal{H}^1(E) \le 2\ell \, \mathcal{H}^1([0, 1]) = 2\ell$.
:::

::: solution exr:rcfb-normal-cone
1. Let
$$ E = [0, 1] \times \{0\} \; \cup \; \bigcup_{k \ge 1} \Big\{ \Big( \frac{i}{k 2^k}, 2^{-k} \Big) : i = 0, 1, \dots, k 2^k \Big\} . $$
The points outside the segment are countably many, so $E$ is $1$-rectifiable with $\mathcal{H}^1(E) = 1$. It is bounded. It is closed: a sequence of different points in $E$ outside the segment has only finitely many points at each height, so its heights tend to $0$ and its limit points lie in the segment. The approximate tangent line at $x = (t, 0)$ with $0 < t < 1$ is the $x$-axis $T$, because the added points are a null set.

For each $k$ there is an $i$ with $|\frac{i}{k 2^k} - t| \le \frac{1}{k 2^k}$. For this point $y$ we have $|P_T(y - x)| \le \frac1k 2^{-k} = \frac1k |P_{T^\perp}(y - x)|$, and $|y - x| \le 2 \cdot 2^{-k}$. For large $k$ we have $\frac1k \le \varepsilon$ and $|y - x| < r$.

2. Let $E$ be a continuum of finite length. If $E$ is one point, then $\mathcal{H}^1(E) = 0$ and there is nothing to prove in the sense of almost every point; we take $\operatorname{diam} E > 0$. At almost every $x \in E$ the line $T = T_xE$ exists, and Step 2 in the proof of @thm:rcfb-golab shows @eq:rcfb-strip for each $\varepsilon \in (0, \frac14)$ and all $r < r_0(\varepsilon)$. Let $y \in E$ with $0 < |y - x| < 2r_0$, and take $r = \frac12 |y - x|$. Then $|P_{T^\perp}(y - x)| \le \varepsilon r = \frac\varepsilon2 |y - x| < \frac18 |y - x|$. So $|P_T(y - x)| > |P_{T^\perp}(y - x)|$, and the property fails at $x$ for $\varepsilon = 1$ and $r = 2r_0$.
:::

::: solution exr:rcfb-density-set
By @thm:rcfb-tangent the density of $\mathcal{H}^1 \llcorner E$ is $1$ at almost every $x \in E$. So $D(E)$ is a null set.

Let $g(t) = d(t, C)$ for $t \in [0, 1]$, let $S = [0, 1] \times \{0\}$ and let $G$ be the graph of $g$. The function $g$ has the Lipschitz constant $1$ and it is $0$ exactly on $C$. The set $E = S \cup G$ is compact, it is $1$-rectifiable, and $\mathcal{H}^1(E) \le 1 + \sqrt2$. We have $G \cap S = C \times \{0\}$, a null set.

Let $c \in C$ with $0 < c < 1$ and $x = (c, 0)$, and let $r$ be so small that $(c - r, c + r) \subset [0, 1]$. For $|t - c| \le \frac{r}{\sqrt2}$ we have $0 \le g(t) \le |t - c| \le \frac{r}{\sqrt2}$. So the point $(t, g(t))$ lies in $\overline{B}(x, r)$. The projection to the $x$-axis does not increase lengths, so this part of $G$ has at least the length $\sqrt2 \, r$. Together
$$ \frac{\mathcal{H}^1(E \cap \overline{B}(x, r))}{2r} \ge \frac{2r + \sqrt2 \, r}{2r} = 1 + \frac{1}{\sqrt2} . $$
So the density at $x$ is not $1$, if it exists. The set $C$ is not countable, because different sequences of digits in $\{0, 3\}$ give different numbers. So $D(E)$ is not countable.
:::

::: solution exr:rcfb-lean
```lean
import Mathlib.Topology.MetricSpace.HausdorffDimension

open MeasureTheory MeasureTheory.Measure
open scoped NNReal ENNReal

variable {X Y : Type*} [MetricSpace X] [MetricSpace Y] [MeasurableSpace X] [BorelSpace X]
  [MeasurableSpace Y] [BorelSpace Y]

theorem image_null {K d : ℝ≥0} {f : X → Y} (hf : LipschitzWith K f) (s : Set X)
    (hd : dimH s < d) : μH[(d : ℝ)] (f '' s) = 0 := by
  have h0 : μH[(d : ℝ)] s = 0 := hausdorffMeasure_of_dimH_lt hd
  have h := hf.hausdorffMeasure_image_le d.coe_nonneg s
  rw [h0, mul_zero] at h
  exact le_antisymm h (zero_le _)

theorem dim_image_le {K : ℝ≥0} {f : X → Y} (hf : LipschitzWith K f) (s : Set X) :
    dimH (f '' s) ≤ dimH s := by
  by_contra! h
  obtain ⟨d, h1, h2⟩ := ENNReal.lt_iff_exists_nnreal_btwn.mp h
  have h3 : μH[(d : ℝ)] (f '' s) = ⊤ := hausdorffMeasure_of_lt_dimH h2
  rw [image_null hf s h1] at h3
  exact ENNReal.zero_ne_top h3
```

In the first theorem `h0` says that `s` has measure `0` in the dimension `d`. The theorem `hausdorffMeasure_image_le` of the library is @prop:haus-lipschitz: the measure of the image is at most `K ^ d` times the measure of `s`. In the second theorem we suppose that the dimension of the image is larger. Then there is a number `d` strictly between the two dimensions. The image has infinite measure in the dimension `d`, because `d` is below its dimension, and measure `0` by the first theorem.

The measure of the library is the one of N6, without the factor $\omega_s 2^{-s}$. The factor does not change if a measure is $0$ or infinite.
:::

::: solution exr:rcfb-inner
Call a Lipschitz map $\gamma \colon [0, 1] \to E$ from $x$ to $y$ *shortest* if its constant is $d_E(x, y)$. By @lem:rcfb-arcs it exists for $x \ne y$.

1. The number $d_E(x, y)$ is finite, and $|x - y| = |\gamma(1) - \gamma(0)| \le d_E(x, y)$. So $d_E(x, y) = 0$ only for $x = y$. The reversed curve $t \mapsto \gamma(1 - t)$ shows $d_E(y, x) = d_E(x, y)$. For the triangle inequality let $\gamma$ be shortest from $x$ to $y$ and $\sigma$ shortest from $y$ to $z$, for three different points. Let $a = d_E(x, y)$ and $b = d_E(y, z)$. Go along $\gamma$ in the time $\frac{a}{a + b}$ and then along $\sigma$ in the time $\frac{b}{a + b}$. Both parts have the constant $a + b$. So $d_E(x, z) \le a + b$. If two of the points are equal, the inequality follows from the first statements.

2. By part 1 $d_E(x_j, x) \to 0$ implies $|x_j - x| \to 0$. For the converse suppose that $x_j \to x$ but, for a subsequence, $d_E(x_j, x) \ge \delta > 0$. By @thm:rcfb-continua there is a map $\gamma$ of $[0, 1]$ onto $E$ with the constant $2L$. Let $x_j = \gamma(t_j)$. For a further subsequence $t_j \to t$, and $\gamma(t) = \lim_j x_j = x$. The part of $\gamma$ between $t_j$ and $t$, stretched to $[0, 1]$, joins $x_j$ to $x$ with the constant $2L |t_j - t|$. So $d_E(x_j, x) \le 2L |t_j - t| \to 0$, a contradiction.

3. Let $\gamma$ be shortest from $x$ to $y$ with the constant $\ell = d_E(x, y)$, and let $0 \le s < t \le 1$. The part of $\gamma$ on $[s, t]$, stretched to $[0, 1]$, has the constant $\ell(t - s)$. So $d_E(\gamma(s), \gamma(t)) \le \ell (t - s)$, and the same holds on $[0, s]$ and $[t, 1]$. By the triangle inequality
$$ \ell \le d_E(x, \gamma(s)) + d_E(\gamma(s), \gamma(t)) + d_E(\gamma(t), y) \le \ell s + \ell (t - s) + \ell (1 - t) = \ell . $$
So all three inequalities are equalities.
:::
