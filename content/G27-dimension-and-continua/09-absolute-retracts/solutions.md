---
title: Solutions
---

## Check yourself

::: answer chk:anrs-opening
1. No. The image of a map on $[-1, 1]$ is connected, and it would contain $-1$ and $1$, but $\{ -1, 1 \}$ is not connected. Yes. Let $U = [-1, 0) \cup (0, 1]$ and $F(x) = x / |x|$.
2. Extend $g$ to a map $G \colon X \to \mathbb{R}$ by @thm:ury-tietze-unbounded, and put $F(x) = (\cos 2 \pi G(x), \sin 2 \pi G(x))$.
3. Extend the first coordinate with values in $[0, 1]$ and the second with values in $[-1, 2]$. Each closed interval works by the affine change of variable.
:::

::: answer chk:anrs-definitions
1. Yes. The map $t \mapsto t / (1 - t)$ is a homeomorphism of $[0, 1)$ onto $[0, \infty)$, so it suffices that $[0, \infty)$ is an AE, by the argument of @ex:anrs-two-retractions. A map $f \colon A \to [0, \infty)$ extends to $G \colon X \to \mathbb{R}$ by @thm:ury-tietze-unbounded, and $\max(G, 0)$ extends $f$ with values in $[0, \infty)$. The set $[0, 1)$ is not closed in $\mathbb{R}$, so G5's fact is no contradiction.
2. Let $Y' = \{ p, q \}$ be closed in $X$ and let $\delta = d(p, q) / 2$. The open balls $B(p, \delta)$ and $B(q, \delta)$ are disjoint. Their union $U$ is open, and the map that is $p$ on the first ball and $q$ on the second is continuous, since it is constant on each of two disjoint open sets. It is a retraction of $U$ onto $Y'$. With $X = [0, 1]$ and $Y' = \{ 0, 1 \}$ there is no retraction, since $[0, 1]$ is connected and $Y'$ is not.
3. The set $Y'$ is the set of the points $x$ with $r(x) = x$, and in a Hausdorff space this set is closed (@prop:htpy-retract-closed). So only closed copies can be retracts, and the definition asks only for them.
:::

::: answer chk:anrs-dugundji
1. The values lie in $\operatorname{conv} \{ -1, 1 \} = [-1, 1]$. In this case $a_x$ is $0$ or $1$, so $F(y)$ is a convex combination of $-1$ and $1$.
2. For $A = \emptyset$ the hull $\operatorname{conv} f(A)$ is empty, and no map from a nonempty $X$ takes values in it. The proof also needs points $a_x \in A$.
3. A closed set need not contain a nearest point. For $X = \mathbb{R}^2 \setminus \{ (0, 0) \}$, $A = \{ (t, 0) : t > 0 \} \cap X$ is closed in $X$, and the point $(-1, 0)$ has distance $1$ to $A$ with no point of $A$ at distance $1$.
:::

::: answer chk:anrs-ar-ae
1. Now $j(x)(z) = d(x, z) - d(q, z)$. So $j(p) = (0 - 1, \, 1 - 0) = (-1, 1)$ and $j(q) = (0, 0)$. Their distance is again $1$.
2. No. Take $X = [0, 1]$, $A = \{ 0, 1 \}$ and $f(0) = 0$, $f(1) = 1$. An extension $F \colon [0, 1] \to K$ has a connected image in $\mathbb{R}$ that contains $0$ and $1$. A connected subset of $\mathbb{R}$ is an interval, so the image contains $3/4$. But $3/4 \notin K$. So $f$ has no extension, and $K$ is not an AE, so not an AR.
3. The definition of an ANE asks only for an open set $U$ with $A \subseteq U$ and a map on $U$ that extends $f$. For $A = \emptyset$ the set $U = \emptyset$ and the empty map satisfy this.
:::

::: answer chk:anrs-examples
1. It is an open set of the AR $\mathbb{R}^2$, so it is an ANR (@prop:anrs-permanence). It is not an AR. The map $x \mapsto \tfrac32 x / |x|$ retracts the annulus onto the circle $|x| = 3/2$. If the annulus were an AR, this circle would be an AR by part 2 of @prop:anrs-permanence, against the first worked example of @sec:anrs-examples.
2. The map $r_k$ pushes the points of the open simplex of $\tau_k$ into its boundary. This needs $\sigma_k \subseteq P_{k - 1}$, so the larger simplices that contain $\tau_k$ must be gone already. A decreasing order of dimension makes sure of that.
3. Yes. The circle is an ANR, so the product $S^1 \times S^1$ is an ANR (@prop:anrs-permanence, part 3).
:::

::: answer chk:anrs-borsuk
1. Let $F \colon X \to Y$ extend $f$ and let $h \colon A \times I \to Y$ be a homotopy from $f$ to $f'$. @thm:anrs-homotopy-extension gives $H$ with $H(\cdot, 0) = F$ and $H = h$ on $A \times I$. Then $H(\cdot, 1)$ extends $f'$.
2. The map $G$ is defined only on $U$. For $x \notin N$ the points $(x, s)$ with $s > 0$ need not lie in $U$, but $(x, 0)$ lies in $Z \subseteq U$.
3. Any $\varepsilon \le 2$ works. If $|f(t) - g(t)| < 2$, then the two points are not antipodal, so the segment between them misses $0$, and $H(t, s) = \frac{(1 - s) f(t) + s g(t)}{|(1 - s) f(t) + s g(t)|}$ is a homotopy. This is @exr:anrs-close-sphere for $n = 1$.
:::
