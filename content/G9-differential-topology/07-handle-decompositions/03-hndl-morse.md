---
title: From functions to handles and back
---

@thm:mrse-cell compares two sublevel sets up to homotopy. With @lem:hndl-recognition the same picture gives a diffeomorphism.

## A critical point is a handle

::: theorem thm:hndl-morse (Crossing a critical level) {lean="none: Mathlib has no Morse functions"}
Let $f$ be a Morse function on an $n$-manifold $X$ with a gradient-like field $\xi$, and let $a < c < b$. Let $f^{-1}([a, b])$ be compact, and let $f^{-1}(a)$ not meet $\partial X$. The set $f^{-1}([a, b])$ may contain components of $\partial X$ on which $f = b$, with $f \leq b$ near them, and it meets no other component of $\partial X$. Let the critical points $p_1, \dots, p_k$ in $f^{-1}([a, b])$ all lie on the level $c$. Let $\lambda_i$ be the index of $p_i$.

1. $X_b$ is diffeomorphic to $X_a$ with $k$ handles of the indices $\lambda_1, \dots, \lambda_k$. They are attached at the same time to $f^{-1}(a)$, with disjoint attaching regions. The diffeomorphism can be chosen as the identity outside a given neighbourhood of $f^{-1}([a, b])$.
2. The attaching sphere of the handle $h_i$ is the boundary $S_-(p_i)$ of the descending disc. The belt sphere goes to the boundary $S_+(p_i)$ of the ascending disc.
:::

::: proof
*The handles.* Take disjoint Morse charts at the points $p_i$ with $\xi = (-\mathbf{x}, \mathbf{y})$, and $\varepsilon > 0$ such that each chart contains the ball $|\mathbf{x}|^2 + |\mathbf{y}|^2 \leq 3\varepsilon$ and $a < c - \varepsilon$, $c + \varepsilon < b$. In the chart of $p_i$ let
$$ h_i(x, y) = (\mathbf{x}, \mathbf{y}) = \Bigl( \sqrt{\varepsilon \bigl( 1 + \tfrac12 |y|^2 \bigr)} \; x , \ \sqrt{\varepsilon/2} \; y \Bigr) . $$ {#eq:hndl-morse-model}
On $D^{\lambda_i} \times D^{n - \lambda_i}$ we have $|\mathbf{x}|^2 + |\mathbf{y}|^2 \leq 2\varepsilon$, so $h_i$ is an embedding of a neighbourhood of this product. The value of $f$ is
$$ f(h_i(x, y)) = c - |\mathbf{x}|^2 + |\mathbf{y}|^2 = c - \varepsilon - \varepsilon \bigl( 1 + \tfrac12 |y|^2 \bigr) \bigl( |x|^2 - 1 \bigr) . $$ {#eq:hndl-morse-level}
So $f \leq c - \varepsilon$ exactly for $|x| \geq 1$. This is the condition @eq:hndl-inside for $W = X_{c - \varepsilon}$. In the handle $f \leq c + \varepsilon/2$, so the handles lie in the inside of $Y = X_{c + \varepsilon}$. @fig:hndl-cross shows this region.

*The field.* The set $K = \overline{Y \setminus Z}$ lies in $f^{-1}([c - \varepsilon, c + \varepsilon])$, so it is compact. The critical points are inner points of the handles, so $\xi f > 0$ on a neighbourhood of $K$. We take $\eta = \xi$ and $g = f$. The field $\xi$ points out of $W$ and out of $Y$, since $f$ grows. Along it $|\mathbf{y}|^2$ grows with the speed $2|\mathbf{y}|^2 > 0$, so it points out of the handles. By @lem:hndl-recognition $X_{c+\varepsilon}$ is $X_{c-\varepsilon}$ with the handles $h_1, \dots, h_k$. If $X$ has a boundary, it does not meet $K$, since $a < c - \varepsilon$ and $c + \varepsilon < b$. So we apply the lemma in $X \setminus \partial X$ or in a slightly larger manifold.

*The other levels.* By @thm:mrse-regular-interval the parts between $a$ and $c - \varepsilon$ and between $c + \varepsilon$ and $b$ are products along the flow lines of $\xi$. Hence $X_b \cong X_{c + \varepsilon}$, and there is a diffeomorphism from $X_{c-\varepsilon}$ to $X_a$ that moves $f^{-1}(c - \varepsilon)$ to $f^{-1}(a)$ along the flow lines. We use it for part 3 of @lem:hndl-side.

*Part 2.* The core of $h_i$ is $\{ \mathbf{y} = \mathbf{0}, |\mathbf{x}|^2 \leq \varepsilon \}$. By the proof of @prop:mrse-discs this is the part of $D_-(p_i)$ above the level $c - \varepsilon$, and the flow lines through its boundary end on $S_-(p_i)$. The cocore $\{ \mathbf{x} = \mathbf{0}, |\mathbf{y}|^2 \leq \varepsilon/2 \}$ is a part of $D_+(p_i)$. The diffeomorphism of @lem:hndl-recognition moves its boundary along flow lines, and these end on $S_+(p_i)$.
:::

::: figure fig:hndl-cross {fig=g9-hndl-cross width=0.9}
The region between the levels $c - \varepsilon$ and $c + \varepsilon$ near a critical point, with the handle of @eq:hndl-morse-model and flow lines of $\xi$. The horizontal axis is $\mathbf{x}$ and the vertical axis is $\mathbf{y}$. The flow lines leave the lower part and the handle and fill the rest of the region up to the level $c + \varepsilon$.
:::

## Handle decompositions

::: definition def:hndl-decomposition (Handle decomposition) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $W$ be a compact manifold with $\partial W = V \sqcup V'$, where $V$ and $V'$ are unions of components and may be empty. A **handle decomposition** of $W$ relative to $V$ consists of manifolds
$$ V \times [0, 1] \cong W_0 \subset W_1 \subset \dots \subset W_m \cong W . $$
Here $W_j$ comes from $W_{j-1}$ by attaching a handle to the *upper boundary* $\partial_+W_{j-1} = \partial W_{j-1} \setminus V$, and the diffeomorphisms are the identity on $V = V \times 0$. For $V = \emptyset$ we have $W_0 = \emptyset$ and speak of a handle decomposition of $W$.
:::

::: corollary cor:hndl-existence (Handle decompositions exist) {lean="none: Mathlib has no Morse functions"}
Let $W$ be a compact manifold with $\partial W = V \sqcup V'$ as above. Then $W$ has a handle decomposition relative to $V$. For each Morse function $f \colon W \to [0, 1]$ as in @cor:mrse-cobordism there is one with one $\lambda$-handle for each critical point of index $\lambda$, in the order of the values.
:::

::: proof
@cor:mrse-cobordism gives $f$. Let $c_1 < \dots < c_m$ be the critical values, and choose regular levels $a_0 < c_1 < a_1 < \dots < c_m < a_m$ in $(0, 1)$. By @thm:mrse-regular-interval $W_{a_0} \cong V \times [0, a_0]$ and $W_{a_m} \cong W$, by maps that are the identity on $V$. By @thm:hndl-morse $W_{a_j}$ is $W_{a_{j-1}}$ with one handle.
:::

The converse is also true.

::: proposition prop:hndl-function (From handles to a function) {lean="none: Mathlib has no Morse functions"}
Let $W$ have a handle decomposition relative to $V$ with the handles $h_1, \dots, h_m$ of the indices $\lambda_1, \dots, \lambda_m$. Then there are a Morse function $f \colon W \to [0, m + 1]$ and a gradient-like field $\xi$ for $f$ with $f^{-1}(0) = V$ and $f^{-1}(m + 1) = V'$ and the following properties. The critical points are $p_1, \dots, p_m$, with $f(p_j) = j$ and the index $\lambda_j$. The set $\{ f \leq j + \tfrac12 \}$ is $W_j$ up to a diffeomorphism. The handle that @thm:hndl-morse gives at $p_j$ has the attaching sphere and the framing of $h_j$.
:::

::: proof
*One handle on a collar.* Let $N = \partial_+W_{j-1}$, let $\varphi \colon S^{\lambda-1} \times D^{n-\lambda} \to N$ be the attaching map of $h = h_j$, and let $P = (N \times [-1, 0]) \cup_\varphi h$, glued along $N \times 0$. We write $s$ for the coordinate in $[-1, 0]$, and we use the collar $\kappa(q, s') = (q, -s')$ in @lem:hndl-side. So near the attaching region $s$ and $t$ are the coordinates of @eq:hndl-brick-coordinates, with $s = 1 - |x|^2$ and $t = |y|^2 - 1$ on the handle. Choose a smooth function $\beta \geq 0$ on $N$ with $\beta(\varphi(u, y)) = |y|^2$ and with $\beta = 1 + t$ near $C$ on the other side of $C$. Let
$$ F_0 = -|x|^2 + |y|^2 \ \text{ on } h , \qquad F_0 = s - 1 + \beta \ \text{ on } N \times [-1, 0] . $$ {#eq:hndl-glued-function}
Near $\varphi(S^{\lambda-1} \times D^{n-\lambda})$ both formulas are $s + t$. So $F_0$ is smooth on $P$ outside of the edge $C$. Its only critical point is the centre of $h$, since $\partial F_0/\partial s = 1$ on $N \times [-1, 0]$. It is nondegenerate of index $\lambda$.

*A field.* On $h$ let $\xi = (-x, y)$. Then $\xi s = 2(1 - s)$ and $\xi t = 2(1 + t)$. On $N \times [-1, 0]$ let $\xi = 2(1 - s) \, \partial/\partial s + \zeta$, where $\zeta$ is the field $y \, \partial/\partial y$ on the attaching region, and outside of it the field $2(1+t) \, \partial/\partial t$ times a function that is $1$ near $C$ and has its support near $C$. Then $\zeta\beta \geq 0$, so $\xi F_0 > 0$ outside the centre of $h$. The field $\xi$ is smooth outside of $C$. It points out of $P$ at the upper boundary outside of $C$ and into $P$ along $N \times \{-1\}$.

*Smooth boundary.* As in Step 2 of the proof of @lem:hndl-recognition, $P$ is diffeomorphic to a part $P_\delta$ of $P$ that does not meet $C$ and whose upper boundary is transverse to $\xi$. The diffeomorphism is the identity away from the upper boundary of $P$. On $P_\delta$ both $F_0$ and $\xi$ are smooth.

*Constant boundary values.* Let $(q, r)$ with $-\varepsilon \leq r \leq 0$ be coordinates near the upper boundary of $P_\delta$ such that $r = 0$ on the boundary and $\xi = \partial/\partial r$. Choose $M > \varepsilon + \max |F_0|$, and a smooth function $\mu(r)$ with $\mu' \geq 0$ that is $0$ near $-\varepsilon$ and $1$ near $0$. Replace $F_0$ there by
$$ F = (1 - \mu) F_0 + \mu \cdot (M + r) , \qquad \xi F = (1 - \mu) \, \xi F_0 + \mu + \mu' \cdot (M + r - F_0) > 0 . $$ {#eq:hndl-level-top}
Near the boundary $F = M + r$. In the same way we make $F = -M + r'$ near the lower boundary, where $r' \geq 0$ is the time along $\xi$ from the lower boundary. So $F$ is a Morse function on $P_\delta \cong P$ with one critical point, $\xi$ is gradient-like for it, and $F$ is constant on both boundaries. The descending disc of the critical point is the core together with the lines from $\varphi(u, 0)$ straight down, since $\zeta = 0$ there. So its boundary is the attaching sphere. The frame of the handle of @thm:hndl-morse is given by the coordinates $\mathbf{y}$ of the chart, as for $h$.

*All handles.* Cut a collar from $W_{j-1}$. Then $W_j$ is $W_{j-1}$ and a copy $P_j$ of $P$, glued along $\partial_+W_{j-1}$. Follow $F$ on $P_j$ by an increasing diffeomorphism of $\mathbb{R}$, so that the values go from $j - \frac12$ to $j + \frac12$, the critical value is $j$, and near both ends $F$ is a constant plus $r$. On $W_0 = V \times [0, 1]$ take a function from $0$ to $\frac12$ of the second coordinate with the same form near the upper end, and add a collar with values from $m + \frac12$ to $m + 1$ at the end. We use the flow lines of $\xi$ near the boundaries as collars. Then the functions and the fields fit together to smooth ones.
:::

::: example ex:hndl-spheres (Spheres and projective spaces)
The height on $S^n$ has two critical points, of index $0$ and $n$. So $S^n$ is a 0-handle with one $n$-handle: two balls, glued along their boundary. The function of @ex:mrse-rpn on $\mathbb{R}P^2$ has one critical point of each index $0, 1, 2$. The 1-handle must be the strip with a half turn. A disc with a plain strip has two boundary circles, and one lid does not close both. This agrees with the table of Section 7.1.

The function of @ex:mrse-torus on the torus has the indices $0, 1, 1, 2$. On $\mathbb{C}P^n$ there is a function with the indices $0, 2, 4, \dots, 2n$ (@ex:mrse-cpn). So $\mathbb{C}P^n$ has no handles of odd index in this decomposition.
:::

By @lem:hndl-core each handle attaches a cell. So $W$ is, up to homotopy, $V$ with one $\lambda$-cell for each $\lambda$-handle. In particular
$$ \chi(W) = \chi(V) + \sum_{\lambda=0}^{n} (-1)^\lambda c_\lambda , $$ {#eq:hndl-euler}
where $c_\lambda$ is the number of $\lambda$-handles.

::: check chk:hndl-morse
1. Why do we need @eq:hndl-morse-model with the factor $1 + \frac12|y|^2$, and not the product $\{ |\mathbf{x}|^2 \leq \varepsilon, |\mathbf{y}|^2 \leq \varepsilon/2 \}$?
2. Which handle comes in at a local maximum of $f$? What happens to the level set?
3. A cobordism has no handles. What is it?
4. Does the order of the handles in @cor:hndl-existence depend on $f$?
:::
