---
title: Normal cones without convexity
---

Let $C \subseteq \mathbb{R}^2$ be the union of the two axes. Which vectors are normal to $C$ at $0$? A normal $v$ should satisfy $\langle v, u \rangle \le o(\lVert u \rVert)$ for $u \in C$. The points $(\pm t, 0)$ and $(0, \pm t)$ force $v = 0$. But at a point $(t, 0)$ with $t \ne 0$ the set is a line near the point, and its normals are the vertical vectors. Their limits as $t \to 0$ form a whole axis. So two cones are natural at $0$: the cone $\{ 0 \}$ from the point itself, and the union of the axes from the points nearby.

In this section and in @sec:vrnl-extremal and @sec:vrnl-coderivative we work in $\mathbb{R}^n$ with the Euclidean norm. A set $C$ is locally closed at $x \in C$ if $C \cap \overline{B}(x, r)$ is closed for some $r > 0$.

## The two cones

::: definition def:vrnl-frechet-normal-cone (Fréchet normal cone) {lean="none: Mathlib has no Fréchet normal cone of a set"}
Let $C \subseteq \mathbb{R}^n$ and $x \in C$. The **Fréchet normal cone** of $C$ at $x$ is
$$ \hat N_C(x) = \Big\{ v \in \mathbb{R}^n : \limsup_{u \to x, \ u \in C \setminus \{ x \}} \frac{\langle v, u - x \rangle}{\lVert u - x \rVert} \le 0 \Big\} . $$
:::

The upper limit $s(v)$ in the definition is a sublinear function of $v$ with $\lvert s(v) - s(w) \rvert \le \lVert v - w \rVert$, so $\hat N_C(x)$ is a closed convex cone. If $x$ is an isolated point of $C$, then $\hat N_C(x) = \mathbb{R}^n$.

::: definition def:vrnl-limiting-normal-cone (Limiting normal cone) {lean="none: Mathlib has no limiting normal cone of a set"}
Let $C \subseteq \mathbb{R}^n$ be locally closed at $x \in C$. The **limiting normal cone** $N_C(x)$ is the set of the limits $v = \lim_k v_k$ with $v_k \in \hat N_C(x_k)$, $x_k \in C$ and $x_k \to x$.
:::

The constant sequences give $\hat N_C(x) \subseteq N_C(x)$. For a closed convex set we prove below that both cones are the [[normal-cone|normal cone]] of @def:kkt-normal-cone, so the symbol $N_C$ keeps its meaning. The proofs of @sec:vrnl-extremal minimize over $C \cap \overline{B}(x, r)$, and they need this set to be compact. That is why $C$ is locally closed.

## Subgradients from normals

For $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ the epigraph $\operatorname{epi} f$ is closed exactly when $f$ is [[lower-semicontinuous-function|lower semicontinuous]] (@prop:lcvf-closure).

::: definition def:vrnl-limiting-subdifferential (Fréchet and limiting subdifferentials) {lean="none: Mathlib has no limiting subdifferential"}
Let $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ and $x \in \operatorname{dom} f$. The **Fréchet subdifferential** of $f$ at $x$, the set of its Fréchet subgradients, is
$$ \hat\partial f(x) = \Big\{ v : \liminf_{u \to x, \ u \ne x} \frac{f(u) - f(x) - \langle v, u - x \rangle}{\lVert u - x \rVert} \ge 0 \Big\} . $$
If $f$ is lower semicontinuous on a neighborhood of $x$, the **limiting subdifferential** of $f$ at $x$ is
$$ \partial_L f(x) = \{ v : (v, -1) \in N_{\operatorname{epi} f}(x, f(x)) \} . $$
:::

So $v \in \hat\partial f(x)$ exactly when $f(u) \ge f(x) + \langle v, u - x \rangle - o(\lVert u - x \rVert)$, as in @sec:vrnl-opening. Both sets depend only on $f$ near $x$. So the results below for a lower semicontinuous $f$ also hold when $f$ is lower semicontinuous only near $x$. The next lemma links the two definitions.

::: lemma lem:vrnl-epigraph-normals (Fréchet normals to an epigraph) {lean="none: Mathlib has no Fréchet normal cone of a set"}
Let $f \colon \mathbb{R}^n \to (-\infty, +\infty]$, $E = \operatorname{epi} f$ and $x \in \operatorname{dom} f$.

1. If $(v, -\lambda) \in \hat N_E(x, r)$ with $(x, r) \in E$, then $\lambda \ge 0$, and $\lambda = 0$ when $r > f(x)$.
2. $v \in \hat\partial f(x)$ exactly when $(v, -1) \in \hat N_E(x, f(x))$.
:::

::: proof
1. For $s > 0$ the point $(x, r + s)$ lies in $E$, so $-\lambda s \le o(s)$ and $\lambda \ge 0$. If $r > f(x)$, then $(x, r - s) \in E$ for small $s > 0$, so $\lambda s \le o(s)$ and $\lambda \le 0$.

2. Let $v \in \hat\partial f(x)$, and let $(u_k, r_k) \to (x, f(x))$ in $E$ with $(u_k, r_k) \ne (x, f(x))$. Then $r_k \ge f(u_k) \ge f(x) + \langle v, u_k - x \rangle - \varepsilon_k \lVert u_k - x \rVert$ with $\varepsilon_k \to 0$. So
$$ \langle v, u_k - x \rangle - (r_k - f(x)) \le \varepsilon_k \lVert u_k - x \rVert \le \varepsilon_k \lVert (u_k - x, r_k - f(x)) \rVert , $$
and $(v, -1) \in \hat N_E(x, f(x))$. Conversely, let $v \notin \hat\partial f(x)$. Then some $\varepsilon > 0$ and $u_k \to x$ with $u_k \ne x$ have $f(u_k) < r_k$, where $r_k = f(x) + \langle v, u_k - x \rangle - \varepsilon \lVert u_k - x \rVert$. The points $(u_k, r_k)$ lie in $E$ and tend to $(x, f(x))$. For them $\langle v, u_k - x \rangle - (r_k - f(x)) = \varepsilon \lVert u_k - x \rVert$, while $\lVert (u_k - x, r_k - f(x)) \rVert \le (1 + \lVert v \rVert + \varepsilon) \lVert u_k - x \rVert$. The quotient stays at least $\varepsilon / (1 + \lVert v \rVert + \varepsilon) > 0$, so $(v, -1) \notin \hat N_E(x, f(x))$.
:::

::: proposition prop:vrnl-limiting-subgradients (Limiting subgradients) {lean="none: Mathlib has no limiting subdifferential"}
Let $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ be lower semicontinuous and $x \in \operatorname{dom} f$.

1. $\partial_L f(x)$ is the set of the limits of $v_k \in \hat\partial f(x_k)$ with $x_k \to x$ and $f(x_k) \to f(x)$.
2. If $x_k \to x$, $f(x_k) \to f(x)$, $v_k \in \partial_L f(x_k)$ and $v_k \to v$, then $v \in \partial_L f(x)$. For $C$ locally closed at $x$, $N_C(x)$ is a closed cone, and $v_k \in N_C(x_k)$ with $x_k \to x$ in $C$ and $v_k \to v$ gives $v \in N_C(x)$.
3. For a closed set $C$ and $x \in C$, $\hat\partial \iota_C(x) = \hat N_C(x)$ and $\partial_L \iota_C(x) = N_C(x)$.
4. If $x$ is a local minimizer of $f$, then $0 \in \hat\partial f(x) \subseteq \partial_L f(x)$.
5. If $C$ is closed and convex, then $\hat N_C(x) = N_C(x)$ is the normal cone of @def:kkt-normal-cone. If $f$ is also convex and proper, then $\hat\partial f(x) = \partial_L f(x) = \partial f(x)$.
6. If $f$ is finite and Lipschitz with the constant $L$ near $x$, then $\lVert v \rVert \le L$ for each $v \in \partial_L f(x)$.
:::

::: proof
Put $E = \operatorname{epi} f$, a closed set.

1. If $v_k \in \hat\partial f(x_k)$ with $x_k \to x$ and $f(x_k) \to f(x)$, then $(v_k, -1) \in \hat N_E(x_k, f(x_k))$ by @lem:vrnl-epigraph-normals, so $(v, -1) \in N_E(x, f(x))$. Conversely, let $(v, -1) = \lim (v_k, -\lambda_k)$ with $(v_k, -\lambda_k) \in \hat N_E(x_k, r_k)$ and $(x_k, r_k) \to (x, f(x))$ in $E$. For large $k$, $\lambda_k > 0$, so part 1 of the lemma gives $r_k = f(x_k)$. The cone property and part 2 of the lemma give $v_k / \lambda_k \in \hat\partial f(x_k)$, and $v_k / \lambda_k \to v$, $f(x_k) = r_k \to f(x)$.

2. By part 1 choose $y_k$ and $w_k \in \hat\partial f(y_k)$ with $\lVert y_k - x_k \rVert$, $\lvert f(y_k) - f(x_k) \rvert$ and $\lVert w_k - v_k \rVert$ below $1/k$. Then $y_k \to x$, $f(y_k) \to f(x)$ and $w_k \to v$, so $v \in \partial_L f(x)$ by part 1. The same diagonal choice works for $N_C$, and with $x_k = x$ it shows that $N_C(x)$ is closed. It is a cone, since each $\hat N_C(x_k)$ is one.

3. For $u \notin C$ the quotient of @def:vrnl-limiting-subdifferential for $\iota_C$ is $+\infty$, and for $u \in C$ it is $-\langle v, u - x \rangle / \lVert u - x \rVert$. So $\hat\partial \iota_C(x) = \hat N_C(x)$. By part 1, $\partial_L \iota_C(x)$ is the set of the limits of $v_k \in \hat N_C(x_k)$ with $x_k \to x$ and $\iota_C(x_k) \to 0$, that is, with $x_k \in C$. This is $N_C(x)$.

4. Near $x$, $f(u) - f(x) \ge 0 = \langle 0, u - x \rangle$, so $0 \in \hat\partial f(x)$. Constant sequences give $\hat\partial f(x) \subseteq \partial_L f(x)$.

5. Let $K$ be the normal cone of @def:kkt-normal-cone. If $v \in K$, then $\langle v, u - x \rangle \le 0$ on $C$, so $v \in \hat N_C(x)$. Let $v \in \hat N_C(x)$ and $u \in C \setminus \{ x \}$. The points $x + t (u - x)$ with $t \in (0, 1]$ lie in $C$, and their quotient in @def:vrnl-frechet-normal-cone is $\langle v, u - x \rangle / \lVert u - x \rVert$ for every $t$. So $\langle v, u - x \rangle \le 0$, and $v \in K$. If $v = \lim v_k$ with $v_k \in K(x_k)$ and $x_k \to x$, then $\langle v, u - x \rangle = \lim \langle v_k, u - x_k \rangle \le 0$ for $u \in C$. So $N_C(x) \subseteq K \subseteq \hat N_C(x) \subseteq N_C(x)$. For convex $f$ the set $E$ is closed and convex, and $(v, -1) \in K_E(x, f(x))$ means $\langle v, u - x \rangle - (r - f(x)) \le 0$ for all $(u, r) \in E$, that is, $v \in \partial f(x)$. Now @lem:vrnl-epigraph-normals and the equality of the cones of $E$ give the claim.

6. Let $y$ be near $x$, so that $f$ is $L$-Lipschitz on a ball around $y$, and let $v \in \hat\partial f(y)$ with $v \ne 0$. Put $u = y + t v / \lVert v \rVert$. For each $\varepsilon > 0$ and small $t > 0$, the definition gives $f(u) - f(y) - t \lVert v \rVert \ge -\varepsilon t$, and $f(u) - f(y) \le L t$. So $\lVert v \rVert \le L + \varepsilon$ for each $\varepsilon$, that is, $\lVert v \rVert \le L$. Part 1 carries the bound to $\partial_L f(x)$.
:::

The normals $(v, -\lambda)$ of the epigraph with $\lambda > 0$ give subgradients. The horizontal normals $(v, 0)$ do not. They arise as limits of $(v_k, -\lambda_k)$ with $\lambda_k \to 0$, and also from points $(x_k, r_k)$ above the graph, where all Fréchet normals are horizontal. For $f(x) = -\sqrt{\lvert x \rvert}$ on $\mathbb{R}$ the normals at $(t, f(t))$ point in the directions of $(f'(t), -1)$, and these tend to $(\mp 1, 0)$ as $t \to 0^\pm$. So $N_{\operatorname{epi} f}(0, 0) = \mathbb{R} \times \{ 0 \}$ and $\partial_L f(0) = \varnothing$. A function $f$ that is $L$-Lipschitz near $x$ has no horizontal normal $(v, 0) \ne 0$ at $(x, f(x))$. Points above the graph are interior points of the epigraph. At a point $(y, f(y))$ of the graph, the points $(y + t w, f(y) + L t \lVert w \rVert)$ of the epigraph force a Fréchet normal $(v, 0)$ to have $\langle v, w \rangle \le 0$ for all $w$, so $v = 0$. For normals $(v_k, -\lambda_k)$ with $\lambda_k > 0$, part 6 gives $\lVert v_k \rVert \le L \lambda_k$, so $\lambda_k \to 0$ forces $v_k \to 0$.

::: lemma lem:vrnl-smooth-sum (Adding a smooth function) {lean="none: Mathlib has no limiting subdifferential"}
Let $h \colon \mathbb{R}^n \to (-\infty, +\infty]$, $y \in \operatorname{dom} h$, and let $\psi \colon \mathbb{R}^n \to \mathbb{R}$ be differentiable at $y$. Then $\hat\partial (\psi + h)(y) = \nabla \psi(y) + \hat\partial h(y)$. If $\psi$ is $C^1$ near $y$ and $h$ is lower semicontinuous, then $\partial_L (\psi + h)(y) = \nabla \psi(y) + \partial_L h(y)$.
:::

::: proof
Since $\psi(u) = \psi(y) + \langle \nabla \psi(y), u - y \rangle + o(\lVert u - y \rVert)$, the quotient for $\psi + h$ and $v$ differs from the quotient for $h$ and $v - \nabla \psi(y)$ by a term that tends to $0$. This gives the first claim. For the second, $\psi$ is continuous, so $(\psi + h)(y_k) \to (\psi + h)(y)$ exactly when $h(y_k) \to h(y)$. Also $\nabla \psi(y_k) \to \nabla \psi(y)$, and part 1 of @prop:vrnl-limiting-subgradients gives the claim.
:::

## Examples in the plane

Normal cones are local, so at a point where $C$ is a half plane or a line nearby, both cones are those of the half plane or of the line.

The union of the axes at $0$: we saw $\hat N_C(0) = \{ 0 \}$. At $(t, 0)$ with $t \ne 0$ the cone is $\{ 0 \} \times \mathbb{R}$, and at $(0, t)$ it is $\mathbb{R} \times \{ 0 \}$. So $N_C(0) = C$, a cone that is not convex.

The inward corner $C = \mathbb{R}^2 \setminus (0, \infty)^2$ at $0$ (@fig:vrnl-normals). The set contains the four rays $\mathbb{R}_+ (\pm 1, 0)$ and $\mathbb{R}_+ (0, \pm 1)$, so a Fréchet normal $v$ has $\pm v_1 \le 0$ and $\pm v_2 \le 0$, and $\hat N_C(0) = \{ 0 \}$. At $(t, 0)$ with $t > 0$ the set is the half plane $x_2 \le 0$ nearby, with the cone $\mathbb{R}_+ (0, 1)$. At $(0, t)$ with $t > 0$ the cone is $\mathbb{R}_+ (1, 0)$. Points inside $C$ give $\{ 0 \}$. So $N_C(0) = \mathbb{R}_+ (1, 0) \cup \mathbb{R}_+ (0, 1)$.

::: figure fig:vrnl-normals {fig=c17-vrnl-normals width=0.8}
The inward corner $C = \mathbb{R}^2 \setminus (0, \infty)^2$ (tinted). The two arrows at $0$ are the limiting normals $(1, 0)$ and $(0, 1)$, limits of the normals at the boundary points to the right and above. The open quadrant between them contains no normal, and the Fréchet normal cone at $0$ is $\{ 0 \}$.
:::

The set $C = \{ x : x_2 \ge -\lvert x_1 \rvert \}$ at $0$. It contains the directions $(\pm 1, 0)$, $(0, 1)$ and $(1, -1)$, so $\hat N_C(0) = \{ 0 \}$. Near $(t, -t)$ with $t > 0$ it is the half plane $x_1 + x_2 \ge 0$, with the cone $\mathbb{R}_+ (-1, -1)$. Near $(t, t)$ with $t < 0$ it is $x_1 - x_2 \le 0$, with the cone $\mathbb{R}_+ (1, -1)$. So $N_C(0) = \mathbb{R}_+ (-1, -1) \cup \mathbb{R}_+ (1, -1)$. This set is the epigraph of $-\lvert x \rvert$, and @exr:vrnl-minus-abs reads off $\partial_L (-\lvert \cdot \rvert)(0)$.

The graph $G$ of $\lvert x \rvert$ at $0$. The set has the two directions $(1, 1)$ and $(-1, 1)$ at $0$, so $\hat N_G(0) = \{ v : v_2 \le -\lvert v_1 \rvert \}$. Near $(t, t)$ with $t > 0$ it is a line with the normals $\mathbb{R} (1, -1)$, and near $(t, -t)$ with $t < 0$ the normals are $\mathbb{R} (1, 1)$. So
$$ N_G(0) = \{ v : v_2 \le -\lvert v_1 \rvert \} \cup \mathbb{R} (1, -1) \cup \mathbb{R} (1, 1) . $$

Part 1 of @prop:vrnl-limiting-subgradients needs $f(x_k) \to f(x)$. Let $f(x) = 0$ for $x \le 0$ and $f(x) = 1 - x$ for $x > 0$, a lower semicontinuous function. The slopes $-1 \in \hat\partial f(1/k)$ have $1/k \to 0$, but $f(1/k) \to 1 \ne f(0)$. The Fréchet subgradients at $0$ form $[0, \infty)$, and at $x < 0$ they are $\{ 0 \}$, so $\partial_L f(0) = [0, \infty)$. The slope $-1$ belongs to a far part of the graph, and $(-1, -1)$ is not normal to $\operatorname{epi} f$ at $(0, 0)$.

::: check chk:vrnl-normals
1. Find $\hat N_C(0)$ and $N_C(0)$ for the closed quadrant $C = [0, \infty)^2$, and compare with @def:kkt-normal-cone.
2. Let $f(x) = \sqrt{\lvert x \rvert}$ on $\mathbb{R}$. Show that $\hat\partial f(0) = \mathbb{R}$.
3. Why is $(-1, -1)$ not in $N_{\operatorname{epi} f}(0, 0)$ for the function $f$ of the last example?
:::
