---
title: Through a critical value
---

At a critical point of index $\lambda$ the sublevel manifold changes. Up to homotopy the change is one cell of dimension $\lambda$. We first show that homotopies of the attaching map do not matter, then we find the cell, and then we go up through all critical values.

## Cells and homotopies

Let $D = D^\lambda$ and let $\varphi \colon S^{\lambda-1} \to X$ be continuous. As in G5 we write $X \cup_\varphi D$ for the space $X$ with a [[cell-attachment|cell attached]] by $\varphi$. We write the points of $D$ as $su$ with $0 \leq s \leq 1$ and $u \in S^{\lambda-1}$. For $\lambda = 0$ the sphere is empty, and the new space is $X$ and one more point.

::: lemma lem:mrse-attach (Changing the attaching map and the space) {lean="none: Mathlib has no homotopy theorem for a single attached cell with these maps"}
1. If $\varphi_0$ and $\varphi_1 \colon S^{\lambda-1} \to X$ are homotopic, then $X \cup_{\varphi_0} D$ and $X \cup_{\varphi_1} D$ are homotopy equivalent. If $\varphi_t$ is the homotopy, one equivalence is the map $k$ with $k(x) = x$ on $X$ and
$$ k(su) = \begin{cases} 2su & \text{for } s \leq \frac12 , \\ \varphi_{2-2s}(u) & \text{for } s \geq \frac12 . \end{cases} $$ {#eq:mrse-k}
2. If $h \colon X \to Y$ is a [[homotopy-equivalence|homotopy equivalence]], then the map $H \colon X \cup_\varphi D \to Y \cup_{h\varphi} D$ that is $h$ on $X$ and the identity on the open cell is a homotopy equivalence.
:::

::: proof
For $\lambda = 0$ the new spaces are $X$ and $Y$ with one more point each, and both parts hold. Let $\lambda \geq 1$. All maps below are given by formulas on $X$ and on $D$ that agree on $S^{\lambda-1}$, so they are continuous on the quotient spaces. The homotopies are continuous by @cor:htpy-quotient-homotopy.

*Part 1.* Let $k'$ be the map in the other direction, made from the homotopy $\varphi_{1-t}$. The map $k'k$ is the identity on $X$. On the disc it is $4su$ for $s \leq \frac14$. For $\frac14 \leq s \leq \frac12$ it runs along the path $t \mapsto \varphi_t(u)$ from $\varphi_0(u)$ to $\varphi_1(u)$, and for $s \geq \frac12$ it runs back along the same path. For $\tau \in [0, 1]$ let the map $j_\tau$ run only up to the time $1 - \tau$ on this path and then back. This is a homotopy that is the identity on $X$. It ends with a map that is $4su$ for $s \leq \frac14$ and $\varphi_0(u)$ for $s \geq \frac14$. The maps $su \mapsto \min(\rho s, 1)\, u$ with $1 \leq \rho \leq 4$ join it to the identity. So $k'k \simeq \operatorname{id}$, and by symmetry $kk' \simeq \operatorname{id}$.

*Part 2, a left inverse.* Let $g \colon Y \to X$ be a homotopy inverse of $h$, and let $h_t \colon X \to X$ be a homotopy from $h_0 = gh$ to $h_1 = \operatorname{id}$. Let $G \colon Y \cup_{h\varphi} D \to X \cup_{gh\varphi} D$ be $g$ on $Y$ and the identity on the open cell. Let $k \colon X \cup_{gh\varphi} D \to X \cup_\varphi D$ be the map of part 1 for the homotopy $h_t\varphi$ from $gh\varphi$ to $\varphi$. Then $kGH$ is $gh$ on $X$, and on the disc it is @eq:mrse-k with $\varphi_t = h_t\varphi$. For $\tau \in [0, 1]$ put $q_\tau(x) = h_\tau(x)$ and
$$ q_\tau(su) = \begin{cases} \frac{2}{1+\tau} \, su & \text{for } s \leq \frac{1+\tau}{2} , \\ h_{2-2s+\tau}\varphi(u) & \text{for } s \geq \frac{1+\tau}{2} . \end{cases} $$
At $s = \frac{1+\tau}{2}$ both lines give $\varphi(u)$, and for $s = 1$ the second gives $h_\tau\varphi(u) = q_\tau(\varphi(u))$. So this is a homotopy from $q_0 = kGH$ to $q_1 = \operatorname{id}$, and $kG$ is a left homotopy inverse of $H$.

*Part 2, the end.* What we have shown holds for each homotopy equivalence $h$ and each $\varphi$. So it holds for $g$ and $h\varphi$ too: $G$ has a left homotopy inverse. Let $k'$ be the homotopy inverse of $k$. From $kGH \simeq \operatorname{id}$ we get $GH \simeq k'$, and hence $G(Hk) \simeq \operatorname{id}$. So $G$ also has a right homotopy inverse, and it is a homotopy equivalence. Then $H \simeq G'k'$, where $G'$ is a homotopy inverse of $G$, and $H$ is a homotopy equivalence.
:::

## One critical level

::: theorem thm:mrse-cell (A critical point attaches a cell) {lean="none: Mathlib has no Morse functions"}
Let $f$, $\xi$ and $a < c < b$ be as in @def:mrse-discs, and let $p_1, \dots, p_m$ be the critical points on the level $c$, with the indices $\lambda_1, \dots, \lambda_m$. Then the inclusion
$$ X_a \cup D_-(p_1) \cup \dots \cup D_-(p_m) \ \subseteq \ X_b $$ {#eq:mrse-union}
is a homotopy equivalence. So $X_b$ is homotopy equivalent to $X_a$ with one cell of dimension $\lambda_i$ for each $i$, attached along the sphere $S_-(p_i) \subseteq f^{-1}(a)$.
:::

::: proof
Choose $\varepsilon > 0$ with $a < c - \varepsilon$ and $c + \varepsilon < b$, and disjoint Morse charts at the points $p_i$ that contain the balls $|\mathbf{x}|^2 + |\mathbf{y}|^2 \leq 2\varepsilon$ and in which $\xi = (-\mathbf{x}, \mathbf{y})$. Let $e_i$ be the disc $\{ \mathbf{y} = \mathbf{0}, |\mathbf{x}|^2 \leq \varepsilon \}$ in the $i$-th chart. This is the part of $D_-(p_i)$ with $f \geq c - \varepsilon$. We compare four spaces:
$$ X_a \cup \bigcup D_-(p_i) , \qquad X_{c-\varepsilon} \cup \bigcup e_i , \qquad X_{c+\varepsilon} , \qquad X_b . $$
Each is contained in the next, and we show that each inclusion is a homotopy equivalence.

*From the second to the third: a second function.* Let $\mu \colon [0, \infty) \to \mathbb{R}$ be smooth with $\mu(0) > \varepsilon$, with $\mu(r) = 0$ for $r \geq 2\varepsilon$, and with $-1 < \mu' \leq 0$. Let $F = f$ outside the charts, and in each chart let
$$ F = f - \mu\bigl( |\mathbf{x}|^2 + 2|\mathbf{y}|^2 \bigr) = c - |\mathbf{x}|^2 + |\mathbf{y}|^2 - \mu\bigl( |\mathbf{x}|^2 + 2|\mathbf{y}|^2 \bigr) . $$
The set where $\mu \neq 0$ lies in the ball of radius $\sqrt{2\varepsilon}$, so $F$ is smooth on $X$. It has the following properties, see @fig:mrse-attach.

(i) $\{ F \leq c + \varepsilon \} = X_{c+\varepsilon}$. We have $F \leq f$. Where $F \neq f$ we have $|\mathbf{x}|^2 + 2|\mathbf{y}|^2 < 2\varepsilon$, and so $f \leq c + |\mathbf{y}|^2 < c + \varepsilon$.

(ii) $F$ and $f$ have the same critical points. As a function of $|\mathbf{x}|^2$ and $|\mathbf{y}|^2$, $F$ has the partial derivatives $-1 - \mu' < 0$ and $1 - 2\mu' \geq 1$. So $dF = \mathbf{0}$ in the chart only where $\mathbf{x} = \mathbf{0}$ and $\mathbf{y} = \mathbf{0}$.

(iii) $F^{-1}([c - \varepsilon, c + \varepsilon])$ is compact and contains no critical point. By (i) and $F \leq f$ it is a closed subset of $f^{-1}([c - \varepsilon, c + \varepsilon])$. The only critical points of $F$ there could be the $p_i$, but $F(p_i) = c - \mu(0) < c - \varepsilon$.

By (i), (iii) and @thm:mrse-regular-interval the set $\{ F \leq c - \varepsilon \}$ is a deformation retract of $X_{c+\varepsilon}$.

*A deformation in the chart.* The set $\{ F \leq c - \varepsilon \}$ is the union of $X_{c-\varepsilon}$ and of the closed sets $B_i$ of all points of the $i$-th ball with $F \leq c - \varepsilon \leq f$. On $B_i$ let
$$ r_t(\mathbf{x}, \mathbf{y}) = \begin{cases} (\mathbf{x}, t\mathbf{y}) & \text{if } |\mathbf{x}|^2 \leq \varepsilon , \\ (\mathbf{x}, s_t\mathbf{y}) & \text{if } \varepsilon \leq |\mathbf{x}|^2 , \end{cases} \qquad s_t = t + (1 - t) \sqrt{\frac{|\mathbf{x}|^2 - \varepsilon}{|\mathbf{y}|^2}} , $$
where $t$ runs from $1$ to $0$. From $f \geq c - \varepsilon$ we get $|\mathbf{x}|^2 - \varepsilon \leq |\mathbf{y}|^2$, so $s_t \in [0, 1]$. For $|\mathbf{x}|^2 = \varepsilon$ the two lines agree. Where $\mathbf{y} = \mathbf{0}$ and $|\mathbf{x}|^2 = \varepsilon$ we put $s_t\mathbf{y} = \mathbf{0}$, and this is continuous since $|s_t\mathbf{y}| \leq |\mathbf{y}|$. By (ii) $F$ becomes smaller with $|\mathbf{y}|$, so $r_t$ stays in $\{ F \leq c - \varepsilon \}$.

At the end, for $t = 0$, a point with $|\mathbf{x}|^2 \leq \varepsilon$ is in $e_i$. A point with $|\mathbf{x}|^2 \geq \varepsilon$ is on the level $f = c - \varepsilon$, since then $|s_0\mathbf{y}|^2 = |\mathbf{x}|^2 - \varepsilon$. The points of $e_i$ do not move, and the points of $B_i$ with $f = c - \varepsilon$ do not move, since there $s_t = 1$ or $\mathbf{y} = \mathbf{0}$. So $r_t$ and the identity on $X_{c-\varepsilon}$ agree where both are defined. Together they show that $X_{c-\varepsilon} \cup \bigcup e_i$ is a deformation retract of $\{ F \leq c - \varepsilon \}$, and so of $X_{c+\varepsilon}$.

*From the third to the fourth.* By @thm:mrse-regular-interval $X_{c+\varepsilon}$ is a deformation retract of $X_b$.

*From the first to the second.* Let $\iota \colon X_a \to X_{c-\varepsilon}$ be the inclusion, a homotopy equivalence by @thm:mrse-regular-interval. Let $j_i \colon S^{\lambda_i-1} \to X_a$ be the embedding with the image $S_-(p_i)$ from @prop:mrse-discs. Use @lem:mrse-attach for one cell after another. By part 2, $\iota$ extends to a homotopy equivalence between $X_a$ with cells attached by the $j_i$ and $X_{c-\varepsilon}$ with cells attached by the $\iota j_i$. The annulus $D_-(p_i) \cap X_{c-\varepsilon}$ is a homotopy in $X_{c-\varepsilon}$ from $\iota j_i$ to the boundary map of $e_i$. So part 1 of the lemma gives an equivalence to $X_{c-\varepsilon} \cup \bigcup e_i$. By @eq:mrse-k it maps the inner half of the $i$-th cell to $e_i$ and the outer half to the annulus. So the composite is a homeomorphism $D^{\lambda_i} \to D_-(p_i)$ on each cell, and the inclusion on $X_a$. So the composite is the inclusion of the first space into the second. The first space is $X_a$ with cells attached by the $j_i$, since $X_a$ is closed and the discs are compact.
:::

::: figure fig:mrse-attach {fig=g9-mrse-attach width=0.9}
The proof of @thm:mrse-cell at a saddle point. (a) The set $X_{c-\varepsilon}$ and the set $\{ F \leq c - \varepsilon \}$, which adds a strip between the two parts. Together they are a deformation retract of $X_{c+\varepsilon}$. (b) The strip shrinks along vertical segments to $X_{c-\varepsilon}$ and the segment $e$.
:::

The function $f$ itself would not do. The set $X_{c+\varepsilon}$ is large away from $p$ too, and there the flow must bring it down to $X_{c-\varepsilon}$. The function $F$ does both at the same time, since its critical value is already below $c - \varepsilon$.

## All critical levels

::: theorem thm:mrse-cw (One cell for each critical point) {lean="none: Mathlib has no Morse functions"}
Let $M$ be a manifold without boundary, and let $f \colon M \to \mathbb{R}$ be a [[proper-map|proper]] Morse function that is bounded below and has finitely many critical points. Then $M$ is homotopy equivalent to a finite CW complex with exactly $c_\lambda$ cells of dimension $\lambda$ for each $\lambda$, where $c_\lambda$ is the number of critical points of index $\lambda$. If $a$ is a regular value, then the same holds for $M_a$ and the critical points in $M_a$.

In particular each closed manifold has the homotopy type of a finite CW complex, with one cell for each critical point of any Morse function on it.
:::

::: proof
Let $v_1 < \dots < v_m$ be the critical values. Choose regular values $a_0 < v_1 < a_1 < v_2 < \dots < v_m < a_m$, where $a_0$ is smaller than all values of $f$. The sets $f^{-1}([a, b])$ are compact, since $f$ is proper. We show by induction that there is a homotopy equivalence $h \colon M_{a_j} \to K_j$ to a finite CW complex $K_j$ with the correct numbers of cells. For $j = 0$ both spaces are empty.

By @thm:mrse-cell $M_{a_{j+1}}$ is homotopy equivalent to $M_{a_j}$ with cells of dimension $\lambda_i$ attached by maps $j_i$. By @lem:mrse-attach, part 2, it is homotopy equivalent to $K_j$ with cells attached by the maps $h j_i \colon S^{\lambda_i-1} \to K_j$. By cellular approximation (@thm:cell-approximation) $h j_i$ is homotopic to a map into the skeleton of dimension $\lambda_i - 1$ of $K_j$. By part 1 of the lemma we may use this map instead. Then the new space $K_{j+1}$ is a CW complex: the boundary of the new cell lies in cells of lower dimension.

Now let $v_m < a \leq b$. Then $M_a$ is a deformation retract of $M_b$, so $K_m$ belongs to each regular value $a > v_m$. The same argument between two critical values proves the statement about $M_a$. It remains to compare $M_a$ with $M$ for $a > v_m$. If $M$ is compact, take $a$ larger than the maximum of $f$. In general let $\eta = \xi/(\xi f)$ on the open set $\{ f > v_m \}$. Along a curve of $\eta$ that starts at a point of the level $a$, $f$ grows with speed $1$. If the curve ended after a finite time $T$, it would lie in the compact set $f^{-1}([a, a + T])$, against @prop:vff-escape. So the curve exists for all times, and as in @eq:mrse-phi we get a diffeomorphism from $f^{-1}(a) \times [a, \infty)$ to $\{ f \geq a \}$ along which $f$ is the second coordinate. Hence $M_a$ is a deformation retract of $M$.
:::

No triangulation is needed for this complex, and the number of its cells is the number of critical points, which can be small. A triangulation of the torus has at least $42$ simplices, and the complex below has $4$ cells.

::: example ex:mrse-torus-cells (The cells of the ring)
For the standing ring the complex starts with a point. The two points of index $1$ attach two segments. Each of them has both ends in a connected space, so we get a bouquet of two circles. The last cell is a disc whose boundary is attached to the bouquet along some loop. The homology of the torus shows that this loop is $0$ in $H_1$. The theorem does not say which loop it is, and to find it we must follow $S_-(p)$ of the maximum down to the lower levels.
:::

::: pitfall pit:mrse-homotopy (Equal up to homotopy)
$M$ is homotopy equivalent to the complex $K$, and not homeomorphic to it. The function $|\mathbf{x}|^2$ on $\mathbb{R}^n$ has one critical point, and $K$ is a point. Even for closed $M$, where the dimensions agree, the numbers of cells do not determine $M$. The torus and the Klein bottle both have a Morse function with the numbers $1, 2, 1$.
:::

A remark on infinitely many critical points: a proper Morse function that is bounded below has finitely many in each $M_a$. The theorem gives larger and larger complexes $K_j$, and their union is a CW complex that is homotopy equivalent to $M$ [@milnor1963, Section 3]. We do not use this.

There is also a form for the function $f$ of @cor:mrse-cobordism on a manifold with $\partial X = V \sqcup V'$. The induction starts with $V \times [0, a]$ and not with the empty set. So $X$ is homotopy equivalent to $V$ with cells attached, one for each critical point.

::: check chk:mrse-cells
1. A Morse function on a closed connected surface has exactly one critical point of index $0$ and three of index $1$, and one of index $2$. Which space is $M_a$ up to homotopy, for $a$ above all points of index $1$ and below the maximum?
2. In the proof of @thm:mrse-cell, where is $\mu(0) > \varepsilon$ used, and where $\mu' > -1$?
3. What are the four spaces of the proof for $f = x^2$ on $\mathbb{R}$ and $c = 0$?
:::
