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
2. The lemma is for the two halves of one triangle, which have the same height and equal bases. Hearts of different heights are not the two halves of one triangle, so the lemma does not apply to them. Its proof uses that the two intervals on each horizontal line have the same length.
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

::: answer chk:hkk-ball
1. A square is the common part of four half-planes, so it uses only four directions. The contradiction in the proof needs the $2^k$ directions of a tree for all $k$.
2. In @eq:hkk-upper-sum the exponent $1 - \frac2p$ of $|E|$ must be positive. The norms for $p$ and $p'$ are equal by rule 2 of @prop:hml-rules, so a bound for $p < 2$ gives one for $p' > 2$.
3. There $t = 1$ and $s = 0$, and the value is $\frac{1}{2\pi} \log 2 = 0.110$.
4. No. Let $\chi \in C_c^\infty$ be $1$ for $|\xi| \le \frac32$ and $0$ for $|\xi| \ge 2$. It is a multiplier. If $m$ is the given function, then $\chi - \chi m = 1_{\{|\xi| < 1\}}$. So $m$ would give the ball.
:::

::: answer chk:hkk-higher
1. The bush gives $\frac32$, $2$ and $\frac{11}{2}$. The theorem of Wolff gives $2$, $\frac52$ and $6$.
2. In the bound for the overlap: at most $C\lambda^{-(n-1)}$ directions are near the direction of $y - x$. The number $N$ of the directions also enters.
3. The sum of the measures $|T_j|$ is at least $c$, and all tubes can be in a ball of radius $1$. So $\int (\sum_j 1_{T_j})^{s/2} \, dx \ge c$ by Hölder's inequality. For $s < \frac{2n}{n-1}$ the right side of @eq:hkk-square-tubes would tend to $0$. For $s > \frac{2n}{n-1}$ it is a negative power of $\delta$, and the bound becomes weaker.
:::

::: answer chk:hkk-computing
1. Such a side is not on the boundary of the union, and the area is an integral over the boundary only.
2. It has $3 \cdot 1024 = 3072$ sides. Each of them is compared with $1023$ other triangles, which gives at most $3\,142\,656$ intervals.
:::

## Exercises

::: solution exr:hkk-triangle
Let $s$ be the side. The height is $\frac{\sqrt3}{2} s = 1$, so $s = \frac{2}{\sqrt3}$ and the area is $\frac s2 = \frac{1}{\sqrt3}$.

Let the triangle be $ABC$. The distance of a vertex from the opposite side is $1$, so the sector of radius $1$ at each vertex is in the triangle. Place the needle on $AB$ with its first end at $A$. It turns by $\frac\pi3$ around $A$ to the side $AC$, and slides until its second end is at $C$. It turns around $C$ to the side $CB$, and slides until its first end is at $B$. It turns around $B$ to the side $BA$, and slides until its second end is at $A$. Now it is where it was, but the ends have changed places.
:::

::: solution exr:hkk-three-steps
The bound is $(\frac34)^6 + 2 \cdot \frac14 = 0.678$. The ears of the three steps have the areas $\frac18$, $\frac18 \cdot \frac{9}{16}$ and $\frac18 \cdot \frac{81}{256}$ times $|T|$, by @eq:hkk-step. So the sum with the heart is $0.178 + 0.235 = 0.413$.

Let $w$ be an eighth of the base. The hearts before the three steps have the bases $w$, $\frac32 w$ and $\frac94 w$. In each step the right group closes the gap between the hearts, and then moves on by $2 \cdot \frac14$ of the base of a heart. The gaps are $0$, $2w - \frac32 w$ and $4w - \frac94 w$. So the moves are $\frac12 w$, $\frac54 w$ and $\frac{23}{8} w$.

The last triangle is in the right group in each step, so its way is the sum $\frac{37}{8} w$. This is $\frac{37}{64} = 0.578$ of the base. There is a short check: its base ends where the base of the last heart ends, at $(\frac34)^3 = \frac{27}{64}$ of the base of $T$, and $1 - \frac{27}{64} = \frac{37}{64}$.

The sum counts the ears of different steps and groups as if they were disjoint. Some of them overlap, and so the area is smaller.
:::

::: solution exr:hkk-crossing
The common part is a parallelogram. Its two heights are the widths $\delta$ of the strips. A side on the boundary of one strip crosses the other strip at the angle $\theta$, so its length is $\frac{\delta}{\sin\theta}$. The area is $\frac{\delta}{\sin\theta} \cdot \delta = \frac{\delta^2}{\sin\theta}$.
:::

::: solution exr:hkk-product
The set has the measure $|B| \cdot 1 = 0$. Each direction in $\mathbb{R}^n$ is $(re, w)$ with $e \in S^1$, $r \ge 0$, $w \in \mathbb{R}^{n-2}$ and $r^2 + |w|^2 = 1$. The set $B$ contains a segment $\{a + te : 0 \le t \le 1\}$. Let $b_i = 0$ if $w_i \ge 0$, and $b_i = 1$ if $w_i < 0$. Since $r \le 1$ and $|w_i| \le 1$, the points $(a + tre, \, b + tw)$ with $0 \le t \le 1$ are in $B \times [0, 1]^{n-2}$. They form a unit segment in the direction $(re, w)$.
:::

::: solution exr:hkk-deltoid
1. We have $z' = \frac i2 (e^{i\theta} - e^{-2i\theta})$ and $\bar z = \frac12 e^{-i\theta} + \frac14 e^{2i\theta}$. The product is $\frac i2 (\frac12 - \frac14) = \frac i8$ plus multiples of $e^{3i\theta}$ and $e^{-3i\theta}$, whose integrals are $0$. So the area is $\frac12 \cdot 2\pi \cdot \frac18 = \frac\pi8$.

2. Let $D$ be the set of all points $z = \frac14 (u_1 + u_2 + u_3)$ of the hint. Since $\bar u_i = u_i^{-1}$ and $u_1 u_2 u_3 = 1$, we have $u_1 u_2 + u_1 u_3 + u_2 u_3 = 4\bar z$. So the $u_i$ are the roots of $X^3 - 4zX^2 + 4\bar z X - 1$, and $z$ determines them. The curve consists of the points with $u_1 = u_2 = e^{i\theta}$ and $u_3 = e^{-2i\theta}$. The double root is determined by $z$, so the curve does not meet itself.

Let $u_1 = e^{i\theta}$, $u_2 = e^{-i\theta/2 + i\psi}$ and $u_3 = e^{-i\theta/2 - i\psi}$. This is the point $\frac14 e^{i\theta} + \frac12 \cos\psi \, e^{-i\theta/2}$, and all points of the segments have this form. So the segments are in $D$.

The map $(\alpha, \beta) \mapsto \frac14 (e^{i\alpha} + e^{i\beta} + e^{-i(\alpha + \beta)})$ has the partial derivatives $\frac i4 (u_1 - u_3)$ and $\frac i4 (u_2 - u_3)$. They are linearly dependent over $\mathbb{R}$ only if the three points $u_i$ of the unit circle are on one line, that is, if two of them are equal. So each point of $D$ outside the curve is an inner point of $D$. Let $U$ be the unbounded component of the complement of the curve. Then $D \cap U$ is open, and it is closed in $U$, because $D$ is compact. As $U$ is connected and $D$ is bounded, $D \cap U = \varnothing$. So $D$ is in the closed region inside the curve.
:::

::: solution exr:hkk-best-ratio
1. The function is convex in $\alpha > 0$. Its derivative $2k\alpha^{2k-1} - 2$ is $0$ for $\alpha_k^{2k-1} = \frac1k$. The least value is $\frac{\alpha_k}{k} + 2(1 - \alpha_k)$. As $\alpha_k = \exp(-\frac{\log k}{2k-1})$, the second term is $\frac{2\log k}{2k - 1} (1 + o(1))$. The first term is at most $\frac1k$. So the quotient with $\frac{\log k}{k}$ tends to $1$.

2. Before step $i$ the hearts have the ratio $P_{i-1}$ to the triangles that they come from. By @lem:hkk-step the ears of step $i$ have the area $2(1 - \alpha_i)^2 P_{i-1}^2 |T| = 2(P_{i-1} - P_i)^2 |T|$ together. The last heart has the area $P_k^2 |T|$.

3. Let $x = 1 - P_k = \sum_i (P_{i-1} - P_i)$. By the inequality of Cauchy and Schwarz the sum of the squares is at least $\frac{x^2}{k}$, with equality for equal differences. The function $(1 - x)^2 + \frac{2x^2}{k}$ is least for $x = \frac{k}{k+2}$, with the value
$$ \frac{4}{(k+2)^2} + \frac{2k}{(k+2)^2} = \frac{2}{k+2} . $$
So the differences are $\frac{1}{k+2}$, $P_i = \frac{k + 2 - i}{k + 2}$ and $\alpha_i = \frac{k + 2 - i}{k + 3 - i}$. All these ratios are at least $\frac23$, so the lemma applies.
:::

::: solution exr:hkk-pal
1. The area is $\varphi = 0.01$. The needle slides from $A$ to $A'$, over the length $\frac{1}{\sin 0.01} = 100$.

2. We may assume that $K$ is a Borel set. Let the needle at the time $t \in [0, 1]$ be the segment from $a(t)$ to $a(t) + e(t)$, with continuous $a$ and $e$. Fix $t_0$ and choose coordinates with $a(t_0) = 0$ and $e(t_0) = (1, 0)$. For $t$ in an interval $J$ around $t_0$ the segment contains the graph of an affine function $x \mapsto g(x, t)$ over $[\frac14, \frac34]$, and $g$ is continuous. For fixed $x$ the set $\{g(x, t) : t \in J\}$ is an interval, and $K$ contains the points $(x, y)$ with $y$ in this interval. By Fubini's theorem the interval has the length $0$ for almost every $x$. So $g(x, t) = g(x, t_0)$ for these $x$ and all $t \in J$. Two values of $x$ determine the affine function. So the line of the needle is the same for all $t \in J$, and by continuity $e(t) = e(t_0)$. Hence $e$ is locally constant on $[0, 1]$, and so it is constant.
:::

::: solution exr:hkk-kakeya-l1
1. A mean of $|f|$ is at most $\lVert f \rVert_\infty$. It is also at most $|T_\delta^e(a)|^{-1} \lVert f \rVert_1 = C \delta^{-(n-1)} \lVert f \rVert_1$. The integral over the sphere gives the second bound.

2. Let $f$ be the indicator function of the ball of radius $\frac\delta2$ around $0$. The tube $T_\delta^e(0)$ contains the ball for each $e$. So $K_\delta f(e) \ge c \, \delta^{-(n-1)} \lVert f \rVert_1$ for each $e$.
:::

::: solution exr:hkk-lower
In polar coordinates
$$ \lVert f \rVert_2^2 = \pi\delta^2 \cdot \delta^{-2} + 2\pi \int_\delta^1 \frac{dr}{r} = \pi + 2\pi \log \frac1\delta . $$
For $x = te + v$ in $T_\delta^e(0)$ with $|t| \ge \delta$ we have $|x| \le (t^2 + \frac{\delta^2}{4})^{1/2} \le \frac{\sqrt5}{2} |t| \le 1$. So $f(x) \ge \frac{2}{\sqrt5 \, |t|}$, because this number is less than $\frac1\delta$. The mean over the tube gives, for each $e$,
$$ K_\delta f(e) \ge 2 \int_\delta^{1/2} \frac{2}{\sqrt5 \, t} \, dt = \frac{4}{\sqrt5} \log \frac{1}{2\delta} \ge \frac{2}{\sqrt5} \log \frac1\delta , $$
since $2\delta \le \delta^{1/2}$ for $\delta \le \frac14$. So $\lVert K_\delta f \rVert_{L^2(S^1)} \ge c \log \frac1\delta$ and $\lVert f \rVert_2 \le C (\log \frac1\delta)^{1/2}$. The quotient is at least $c (\log \frac1\delta)^{1/2}$.
:::

::: solution exr:hkk-dimension
Let $B$ contain a unit segment in every direction, and let $0 < s < s_0$. We show $\mathcal{H}^s(B) > 0$. Then $\dim_H B \ge s$, and the lemma follows. Let $\varepsilon = \frac{s_0 - s}{3}$, and choose $k_0$ with $2^{-k_0} < \delta_\varepsilon$.

*Balls.* Let $U_1, U_2, \dots$ be nonempty sets that cover $B$, with diameters $d_i \le 2^{-k_0 - 1}$, and let $\eta > 0$. If $d_i > 0$, then $U_i$ is in an open ball of radius $r_i = 2d_i$. If $d_i = 0$, take a radius $r_i \le 2^{-k_0}$ with $r_i^s \le 2^{-i} \eta$. Then $\sum r_i^s \le 2^s \sum d_i^s + \eta$. So it is enough to find $c > 0$ with $\sum r_i^s \ge c$ for each cover of $B$ by open balls $B(x_i, r_i)$ with $r_i \le 2^{-k_0}$.

*One scale.* For $k > k_0$ let $I_k$ be the set of the $i$ with $2^{-k} < r_i \le 2^{-k+1}$. Let $E_k$ be the union of the balls $B(x_i, r_i)$ and $E_k'$ the union of the balls $B(x_i, 2r_i)$ with $i \in I_k$. Let $\lambda_k = \frac{1}{2k^2}$, and let $S_k$ be the set of the $e \in S^{n-1}$ for which some $a$ exists with
$$ |\{ t \in [0, 1] : a + te \in E_k \}| > \lambda_k . $$
For fixed $a$ the left side is lower semicontinuous in $e$, by Fatou's lemma, because $E_k$ is open. So $S_k$ is open. For each $e$ the set $B$ contains a unit segment in this direction, and the $E_k$ cover it. The lengths of its parts in the $E_k$ have a sum of at least $1$, while $\sum_k \lambda_k \le \frac{\pi^2}{12} < 1$. So each $e$ is in some $S_k$. Hence there is a $k$ with $\sigma(S_k) \ge \frac{c}{k^2}$, where $c = \frac{6}{\pi^2} \sigma(S^{n-1})$. We fix this $k$.

*The bound.* Let $\delta = 2^{-k}$, $e \in S_k$ and $a$ as above. If $a + te \in E_k$ and $|v| \le \frac\delta2$, then $a + te + v \in E_k'$, because $\frac\delta2 < r_i$ for $i \in I_k$. So the tube with the center $a + \frac e2$ has at least the part $\lambda_k$ of its measure in $E_k'$, and $K_\delta 1_{E_k'}(e) \ge \lambda_k$. The hypothesis @eq:hkk-dimension gives
$$ |E_k'| \ge c_\varepsilon \, 2^{-k(n - s_0 + \varepsilon)} \, \Big( \frac{1}{2k^2} \Big)^M \Big( \frac{c}{k^2} \Big)^M \ge c' \, 2^{-k(n - s_0 + 2\varepsilon)} , $$
because $2^{\varepsilon k} k^{-4M}$ has a positive lower bound. Let $m$ be the number of elements of $I_k$. Then $|E_k'| \le C m 2^{-kn}$, so $m \ge c \, 2^{k(s_0 - 2\varepsilon)}$. We get
$$ \sum_i r_i^s \ge m \, 2^{-ks} \ge c \, 2^{k(s_0 - 2\varepsilon - s)} = c \, 2^{k\varepsilon} \ge c . $$
The constant $c$ depends on $\varepsilon$, $n$ and $M$, but not on the cover.
:::

::: solution exr:hkk-slices
Let $f, g \in \mathcal{S}(\mathbb{R}^{n-1})$, $\varphi(t) = e^{-t^2/p}$ and $\psi(t) = e^{-t^2/p'}$. For $\varepsilon > 0$ let $F(x) = \varepsilon^{1/p} f(x') \varphi(\varepsilon x_n)$ and $G(x) = \varepsilon^{1/p'} g(x') \psi(\varepsilon x_n)$. Since $\int \varphi^p \, dt = \int \psi^{p'} \, dt = \int e^{-t^2} \, dt = \sqrt\pi$, we have $\lVert F \rVert_p \lVert G \rVert_{p'} = \sqrt\pi \, \lVert f \rVert_p \lVert g \rVert_{p'}$. The transform of $F$ is $\varepsilon^{1/p - 1} \hat f(\xi') \hat\varphi(\frac{\xi_n}{\varepsilon})$. By Plancherel's theorem and the substitution $\xi_n = \varepsilon\eta$
$$ \int T_m F \, \overline{G} \, dx = \int_{\mathbb{R}^{n-1}} \int_{\mathbb{R}} m(\xi', \varepsilon\eta) \, \hat f(\xi') \, \overline{\hat g(\xi')} \, \hat\varphi(\eta) \, \overline{\hat\psi(\eta)} \, d\eta \, d\xi' . $$
The left side is at most $\lVert m \rVert_{\mathcal{M}_p} \sqrt\pi \, \lVert f \rVert_p \lVert g \rVert_{p'}$. For $\varepsilon \to 0$ and almost every $\xi'$ the factor $m(\xi', \varepsilon\eta)$ tends to $m_0(\xi')$. The function $m$ is bounded, so dominated convergence applies. The limit is
$$ \int m_0 \, \hat f \, \overline{\hat g} \, d\xi' \int \hat\varphi \, \overline{\hat\psi} \, d\eta = \sqrt\pi \int T_{m_0} f \, \overline{g} \, dx' , $$
since $\int \hat\varphi \, \overline{\hat\psi} \, d\eta = \int \varphi\psi \, dt = \int e^{-t^2} \, dt$. We divide by $\sqrt\pi$:
$$ \Big| \int T_{m_0} f \, \overline{g} \, dx' \Big| \le \lVert m \rVert_{\mathcal{M}_p} \lVert f \rVert_p \lVert g \rVert_{p'} \qquad (f, g \in \mathcal{S}(\mathbb{R}^{n-1})) . $$
Schwartz functions approximate each function in $L^2 \cap L^p$ in both norms, and also each function in $L^2 \cap L^{p'}$. So the bound holds for all $f \in L^2 \cap L^p$ and $g \in L^2 \cap L^{p'}$. With @lem:hip-converse this gives $\lVert T_{m_0} f \rVert_p \le \lVert m \rVert_{\mathcal{M}_p} \lVert f \rVert_p$.
:::

::: solution exr:hkk-tubes
1. Let $U$ be the union. By the inequality of Cauchy and Schwarz and @eq:hkk-overlap
$$ (N\delta)^2 = \Big( \int_U \sum_j 1_{T_j} \, dx \Big)^2 \le |U| \sum_{j, k} |T_j \cap T_k| \le |U| \cdot C N \delta \log \frac1\delta . $$

2. A linear map changes all areas by the same factor and keeps translates. So we may take $T$ with the vertices $(-\frac12, 0)$, $(\frac12, 0)$ and $(0, 1)$. Let $w = 2^{-k}$, and let $u_j$ be the vector from the midpoint $(x_j, 0)$ of the base of the $j$-th thin triangle to its vertex. So $u_j = (-x_j, 1)$ and $1 \le |u_j| \le \frac{\sqrt5}{2}$. With $h = (1, 0)$ the thin triangle contains the parallelogram of the points
$$ V_j - tu_j + sh , \qquad \tfrac12 \le t \le 1 , \quad |s| \le \tfrac w4 . $$
Let $n_j$ be a unit vector orthogonal to $u_j$. Then $n_j = \pm |u_j| h + \beta u_j$ with $|\beta| \le \frac12$. So the parallelogram contains the points $V_j - \frac34 u_j + \tau \frac{u_j}{|u_j|} + \rho n_j$ with $|\tau| \le \frac18$ and $|\rho| \le \frac w8$. This is a rectangle of length $\frac14$ and width $\frac w4$. The dilation by $4$ makes it a tube of width $\delta = w$.

For $i \ne j$ the sine of the angle between $u_i$ and $u_j$ is $\frac{|x_i - x_j|}{|u_i| |u_j|} \ge \frac45 |i - j| w$. So for every second index the directions have distances of at least $\delta$. The first part with $N \ge \frac{1}{2\delta}$ tubes shows that the dilated union has an area of at least $\frac{c}{\log(1/\delta)} = \frac{c}{k \log 2}$. The factor $16$ of the dilation and $|T| = \frac12$ only change $c$.
:::

::: solution exr:hkk-partial-sums
Suppose that $S_N f$ converges in $L^p$ for each $f$. By @thm:omap-banach-steinhaus there is a constant $C$ with $\lVert S_N f \rVert_p \le C \lVert f \rVert_p$ for all $N$ and $f$. We show that then the indicator function of the unit disc is an $L^p$ multiplier, in contradiction to @thm:hkk-fefferman.

Let $f, g \in C_c^\infty(\mathbb{R}^2)$, and let $N$ be so large that both functions are $0$ outside of the square $[-\frac N2, \frac N2]^2$. Let $F_N$ be the periodic function that is $f(Nx)$ on $[-\frac12, \frac12]^2$, and $G_N$ in the same way for $g$. Their coefficients are $N^{-2} \hat f(\frac kN)$ and $N^{-2} \hat g(\frac kN)$. The norms are $\lVert F_N \rVert_p = N^{-2/p} \lVert f \rVert_p$ and $\lVert G_N \rVert_{p'} = N^{-2/p'} \lVert g \rVert_{p'}$. So
$$ \Big| N^{-4} \sum_{|k| \le N} \hat f \big( \tfrac kN \big) \, \overline{\hat g \big( \tfrac kN \big)} \Big| = \Big| \int_{\mathbb{T}^2} S_N F_N \, \overline{G_N} \, dx \Big| \le C N^{-2} \lVert f \rVert_p \lVert g \rVert_{p'} . $$
We multiply by $N^2$. The left side is then a Riemann sum, and for $N \to \infty$ it tends to the integral of $\hat f \, \overline{\hat g}$ over the unit disc. If $T$ is the operator with the indicator function of the disc as its symbol, this integral is $\int Tf \, \overline{g} \, dx$. So
$$ \Big| \int Tf \, \overline{g} \, dx \Big| \le C \lVert f \rVert_p \lVert g \rVert_{p'} \qquad (f, g \in C_c^\infty(\mathbb{R}^2)) . $$
As at the end of the solution of @exr:hkk-slices, density and @lem:hip-converse give $\lVert Tf \rVert_p \le C \lVert f \rVert_p$. For $p' = \infty$ we approximate a simple function $g$ by smooth functions in $L^2$ with the same bound for $|g|$.
:::

::: solution exr:hkk-box
*The extension operator.* Let $\frac{2n}{n-1} < s < \infty$. By @eq:hrs-restriction-conjecture $\lVert Eg \rVert_s \le C \lVert g \rVert_\infty$ for all bounded Borel functions $g$ on the sphere.

*The waves.* Let $\delta > 0$ be small, and let $e_1, \dots, e_N$ be a maximal set of directions with distances of at least $5\delta$. Then $N \ge c \, \delta^{-(n-1)}$. The caps $S_j = \{\xi \in S^{n-1} : |\xi - e_j| \le 2\delta\}$ are disjoint. For points $y_j \in \mathbb{R}^n$ let $g_j(\xi) = e^{-2\pi i y_j \cdot \xi} 1_{S_j}(\xi)$. Then $Eg_j(x) = E1_{S_j}(x - y_j)$. By @eq:hrs-knapp, with $2\delta$ in the place of $\delta$, we have $|Eg_j| \ge c \, \delta^{n-1}$ on
$$ P_j = \Big\{ y_j + \tau e_j + x' : |\tau| \le \frac{1}{24\delta^2} , \ x' \perp e_j , \ |x'| \le \frac{1}{24\delta} \Big\} . $$
Let $r_1, \dots, r_N$ be the functions of Rademacher in @thm:hlp-khinchin. For each $t$ the function $g = \sum_j r_j(t) g_j$ satisfies $|g| \le 1$. So $\int |\sum_j r_j(t) Eg_j|^s \, dx \le C$. We integrate over $t$, change the order and use Khinchin's inequality:
$$ c \, \delta^{(n-1)s} \int \Big( \sum_j 1_{P_j} \Big)^{s/2} dx \le \int \Big( \sum_j |Eg_j|^2 \Big)^{s/2} dx \le C . $$
The dilation by $12\delta^2$ maps $P_j$ to a tube $T_j$ of length $1$ and width $\delta$ in the direction $e_j$. Its center $12\delta^2 y_j$ is arbitrary. The integral over $x$ is $(12\delta^2)^{-n}$ times the new one. This is @eq:hkk-square-tubes.

*The set.* Let $B$ be bounded with a unit segment in every direction. For $T_j$ take the tube around the segment in the direction $e_j$. It lies in the closed $\frac\delta2$-neighborhood $B_\delta$. The sum of the measures $|T_j|$ is at least $c$. Hölder's inequality with the exponent $\frac s2 > 1$ gives
$$ c \le \int_{B_\delta} \sum_j 1_{T_j} \, dx \le |B_\delta|^{1 - 2/s} \, \big( C \, \delta^{2n - (n-1)s} \big)^{2/s} . $$
So $|B_\delta| \ge c \, \delta^\kappa$ with $\kappa = \frac{2((n-1)s - 2n)}{s - 2}$. If $N_\delta(B)$ grid cubes of side $\delta$ meet $B$, then balls of radius $(\sqrt n + 1)\delta$ around their centers cover $B_\delta$. So $N_\delta(B) \ge c \, \delta^{-n} |B_\delta| \ge c \, \delta^{\kappa - n}$, and the lower box-counting dimension is at least $n - \kappa$. For $s \to \frac{2n}{n-1}$ we have $\kappa \to 0$. The upper box-counting dimension is at most $n$. So both are $n$.
:::

::: solution exr:hkk-wolff
In this solution $c$ and $C$ depend on $c_0$ and $\theta_0$. Let $E = \bigcup T_j$, and let $A = \sum |T_j|$. Then $A \ge c$, and $N \le C\delta^{-2}$ because the directions are separated.

*Two tubes.* If $x$ and $x + h$ are in $T_j \cap T_k$, the parts of $h$ orthogonal to $e_j$ and to $e_k$ are at most $\delta$. So $|h| \sin\theta_{jk} \le C\delta$, and
$$ |T_j \cap T_k| \le \frac{C\delta^3}{\delta + \theta_{jk}} . $$

*A stem.* The inequality of Cauchy and Schwarz gives $A^2 \le |E| \sum_{j,k} |T_j \cap T_k|$. By the assumption the pairs with $\theta_{jk} \ge \theta_0$ have the sum at least $\frac{A^2}{2|E|}$. So there is one tube, the *stem* $T_0$, for which the sum over the other index is at least $\frac{A^2}{2N|E|} \ge \frac{c \, \delta^2}{|E|}$. Each term is at most $C\delta^3$. So at least $m = \frac{c}{\delta |E|}$ tubes meet the stem at an angle of at least $\theta_0$. These tubes are the *bristles*.

*Planes.* Let $e_0$ be the direction of the stem and $\ell$ its axis. Let $P_1, \dots, P_L$ be planes through $\ell$ such that each plane through $\ell$ makes an angle of at most $\delta$ with one of them, with $L \le \frac C\delta$ and angles of at least $\frac\delta2$ between them. A bristle in the direction $e$ contains a point within $\frac\delta2$ of a point $p \in \ell$. So it lies within $C\delta$ of the plane $p + \operatorname{span}(e_0, e)$, and within $C\delta$ of one $P_i$. We assign it to this $i$. Let $m_i$ be the number of the bristles of $P_i$, so $\sum m_i \ge m$.

*Away from the stem.* Let $\rho = c \, \theta_0$, and let $T_j'$ be the part of a bristle $T_j$ at a distance of at least $\rho$ from $\ell$. The part of $T_j$ within $\rho$ of $\ell$ has a length of at most $\frac{C(\rho + \delta)}{\sin\theta_0}$. So for a small $c$ and small $\delta$ we have $|T_j'| \ge \frac12 |T_j|$. A point at a distance of at least $\rho$ from $\ell$ is within $C\delta$ of at most $C$ of the planes $P_i$. Let $E_i$ be the union of the $T_j'$ for the bristles $T_j$ of $P_i$. So each point is in at most $C$ of the sets $E_i$, and $|E| \ge c \sum_i |E_i|$.

*One plane.* The directions of the bristles of $P_i$ are within $C\delta$ of a great circle, and their distances are at least $\delta$. So for fixed $j$ at most $C$ of them have $\theta_{jk} \in [r\delta, (r+1)\delta)$, for each integer $r \ge 0$. As in @eq:hkk-overlap the sum of $|T_j \cap T_k|$ over the bristles $k$ of $P_i$ is at most $C\delta^2 \log \frac1\delta$. The inequality of Cauchy and Schwarz gives
$$ (c \, m_i \delta^2)^2 \le |E_i| \cdot C m_i \delta^2 \log \frac1\delta , \qquad |E_i| \ge \frac{c \, m_i \delta^2}{\log \frac1\delta} . $$

*The end.* We add these bounds:
$$ |E| \ge \frac{c \, m \, \delta^2}{\log \frac1\delta} \ge \frac{c \, \delta}{|E| \log \frac1\delta} . $$
So $|E|^2 \ge \frac{c \, \delta}{\log(1/\delta)}$. For $\delta$ that is not small, $|E| \ge |T_1|$ is enough.

The full theorem of [@wolff1995] needs no assumption on the angles, and it holds in $\mathbb{R}^n$ and for sets $E$ that contain only a part of each tube. Its proof treats small angles by a change of scale. We do not prove this here. The result gives the dimension $\frac{n+2}{2}$, and $\frac52 = 3 - \frac12$ for $n = 3$.
:::

::: solution exr:hkk-finite-fields
Let $V$ be the space of all polynomials over $F$ in $n$ variables of degree at most $q - 1$. The monomials $x_1^{i_1} \cdots x_n^{i_n}$ with $i_1 + \dots + i_n \le q - 1$ are a basis, so $\dim V = \binom{q + n - 1}{n}$.

Suppose that $|K| < \dim V$. The conditions $P(x) = 0$ for $x \in K$ are $|K|$ linear equations for the coefficients of $P$. So there is a $P \in V$, $P \ne 0$, that vanishes on $K$. Let $d$ be its degree. Since $K$ is not empty, $1 \le d \le q - 1$. Let $P_d$ be the sum of the terms of degree $d$, so $P_d \ne 0$.

Let $b \ne 0$, and let $a$ be as in the hypothesis. The polynomial $t \mapsto P(a + tb)$ has a degree of at most $d < q$, and it is $0$ for all $q$ elements $t \in F$. So all its coefficients are $0$. The coefficient of $t^d$ is $P_d(b)$. Hence $P_d(b) = 0$ for all $b \ne 0$, and $P_d(0) = 0$ because $d \ge 1$.

But a polynomial $Q \ne 0$ whose degree in each variable is less than $q$ cannot vanish on all of $F^n$. For $n = 1$ it has fewer than $q$ zeros. For $n > 1$ we write $Q = \sum_i Q_i(x_1, \dots, x_{n-1}) x_n^i$. Some $Q_i$ is not $0$, and by induction it is not $0$ at some point $(x_1, \dots, x_{n-1})$. Then $Q$ is a nonzero polynomial in $x_n$ with fewer than $q$ zeros. This contradicts $P_d = 0$ on $F^n$.

So $|K| \ge \binom{q+n-1}{n} = \frac{q(q+1) \cdots (q + n - 1)}{n!} \ge \frac{q^n}{n!}$.
:::

::: solution exr:hkk-search
The function `Search` of `examples/N13/kakeya` has the first step $0.02$ and halves it as long as it is at least the tolerance $0.001$, so the last step is $0.00125$. The area falls from $0.280 \, |T|$ to $0.250 \, |T|$, which is $\frac{2}{k+2}$ for $k = 6$. The ratios are then about $0.862$, $0.870$, $0.823$, $0.810$, $0.705$ and $0.710$. The ratios of @exr:hkk-best-ratio are $\frac78$, $\frac67$, $\frac56$, $\frac45$, $\frac34$ and $\frac23$. They are not far from each other, and near this point the area changes little.

The search stops there, but $\frac{2}{k+2}$ is not the least area. It is the least value of the bound, which counts the ears as if they were disjoint. For $k = 3$ and the ratios $\frac23$, $\frac78$, $\frac23$ the area is $\frac{1553}{3888} |T| = 0.3994 \, |T|$, less than $\frac25 |T|$. For $k = 4$ and $\frac45$, $\frac23$, $\frac{9}{10}$, $\frac23$ it is $\frac{3731}{11250} |T| = 0.3316 \, |T|$, less than $\frac13 |T|$. For $k = 6$ and $0.856$, $0.760$, $0.945$, $0.660$, $0.894$, $0.681$ it is about $0.248 \, |T|$. For these ratios the bound is larger than $\frac{2}{k+2}$, but the common parts of the ears have more area than this difference.
:::

::: solution exr:hkk-lean
The quotient $\frac{\log k}{k}$ tends to $0$. For $k \ge 1$ we have $0 \le 1 - \frac{\log k}{k}$ and $\big( 1 - \frac{\log k}{k} \big)^k \le e^{-\log k} = \frac1k$. So the first term is between $0$ and $\frac{1}{k^2}$.

```lean
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecificLimits.Basic

open Filter Topology Real

/-- For `α = 1 - log k / k`, the bound `α ^ (2k) + 2(1 - α)` of the tree tends to 0. -/
theorem tree_bound_tendsto : Tendsto
    (fun k : ℕ => (1 - log k / k) ^ (2 * k) + 2 * (1 - (1 - log k / k))) atTop (𝓝 0) := by
  have h1 : Tendsto (fun k : ℕ => log k / k) atTop (𝓝 0) :=
    isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  have h2 : Tendsto (fun k : ℕ => (1 / (k : ℝ)) ^ 2) atTop (𝓝 0) := by
    simpa using (tendsto_one_div_atTop_nhds_zero_nat (𝕜 := ℝ)).pow 2
  have h3 : Tendsto (fun k : ℕ => (1 - log k / k) ^ (2 * k)) atTop (𝓝 0) := by
    refine squeeze_zero' (Eventually.of_forall fun k => ?_) ?_ h2
    · rw [pow_mul]
      positivity
    · filter_upwards [eventually_ge_atTop 1] with k hk
      have hk' : (0 : ℝ) < k := by exact_mod_cast hk
      have hle : log k ≤ k := (log_le_sub_one_of_pos hk').trans (by linarith)
      have hq : (0 : ℝ) ≤ 1 - log k / k := by
        rw [sub_nonneg, div_le_one hk']
        exact hle
      have he : (1 - log k / k) ^ k ≤ 1 / k := by
        calc (1 - log k / k) ^ k ≤ exp (-log k) := one_sub_div_pow_le_exp_neg hle
          _ = 1 / k := by rw [exp_neg, exp_log hk', one_div]
      calc (1 - log k / k) ^ (2 * k) = ((1 - log k / k) ^ k) ^ 2 := by rw [mul_comm, pow_mul]
        _ ≤ (1 / (k : ℝ)) ^ 2 := pow_le_pow_left₀ (pow_nonneg hq k) he 2
  simpa using h3.add (h1.const_mul 2)
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
