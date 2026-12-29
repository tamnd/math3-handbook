---
title: Faces of cones
---

Write a matrix of $\mathbb{S}^2$ as $\left[\begin{smallmatrix} a & b \\ b & c \end{smallmatrix}\right]$. Then $\mathbb{S}^2_+$ is the cone $a, c \ge 0$, $a c \ge b^2$ in the coordinates $(a, b, c)$ (@fig:cdfr-faces). The matrices $a E_{11}$ with $a \ge 0$ form a ray on its boundary. If a sum of two positive semidefinite matrices lies on this ray, both have the entry $0$ at $(2, 2)$, so both have a zero second row, and both lie on the ray. This property makes the ray a face. In @sec:cdfr-opening all feasible matrices lay in such a face.

::: figure fig:cdfr-faces {fig=c17-cdfr-faces width=0.6}
The cone $\mathbb{S}^2_+$ in the coordinates $(a, b, c)$, with the face $\{ a E_{11} : a \ge 0 \}$, a ray. It is exposed by $E_{22}$: it is the set of points of the cone on the plane $c = 0$.
:::

As in @sec:cprg-spectrahedra, a face of a convex set $C$ is a convex set $F \subseteq C$ such that, when a point of an open segment between $y, z \in C$ lies in $F$, then $y, z \in F$. The empty set and $C$ are faces. A face $F$ is [[exposed-face|exposed]] if $F = C \cap \{ x : \langle a, x \rangle = \beta \}$ for some $a$ and $\beta$ with $\langle a, x \rangle \le \beta$ on $C$. For a closed convex cone $K$ and a nonempty exposed face, $0 \in K$ gives $\beta \ge 0$, scaling gives $\langle a, x \rangle \le 0$ on $K$, and so $\beta = 0$. With $z = -a$, the face is $K \cap z^\perp$ with $z \in K^*$. Such a $z$ is an **exposing vector** of the face. Each set $K \cap z^\perp$ with $z \in K^*$ is a face: if $\langle z, \cdot \rangle \ge 0$ vanishes at a point of an open segment in $K$, it vanishes at both ends.

::: lemma lem:cdfr-face-facts (Rules for faces) {lean="none: Mathlib has IsFaceOf for sets, but these rules for cones are not stated in it"}
Let $C \subseteq E$ be convex.

1. A face of a face of $C$ is a face of $C$, and the intersection of faces is a face.
2. If $F$ is a face of $C$, $D \subseteq C$ is convex, and $\operatorname{ri} D$ meets $F$, then $D \subseteq F$.
3. If $C = K$ is a closed convex cone and $F$ is a nonempty face, then $F$ is a closed convex cone and $F = K \cap \operatorname{span} F$.
:::

::: proof
1. Let $G$ be a face of $F$, and $F$ a face of $C$. If a point of the open segment between $y, z \in C$ lies in $G$, it lies in $F$, so $y, z \in F$, and then $y, z \in G$. The rule for intersections follows from the definition.
2. Let $x \in \operatorname{ri} D \cap F$ and $d \in D$, $d \ne x$. For small $\varepsilon > 0$ the point $x' = x - \varepsilon (d - x)$ lies in $D$, and $x = \frac{1}{1 + \varepsilon} x' + \frac{\varepsilon}{1 + \varepsilon} d$ is a point of the open segment between $x'$ and $d$. So $d \in F$.
3. Let $x \in F$, $x \ne 0$. For $t > 1$ the point $x$ lies in the open segment between $0$ and $t x$, and for $0 < t < 1$ in the open segment between $t x$ and $2 x$. So $t x \in F$ and $0 \in F$, and $F$ is a convex cone. Let $k \in K$ with $k = f_1 - f_2$ and $f_1, f_2 \in F$. Then $\frac12 (k + f_2) = \frac12 f_1 \in F$, so $k \in F$ when $k \ne f_2$, and also when $k = f_2$. So $F = K \cap \operatorname{span} F$, which is closed.
:::

::: definition def:cdfr-minimal-face (Minimal face) {lean="none: Mathlib has IsFaceOf but no minimal face of a subset"}
Let $K$ be a closed convex cone and $S \subseteq K$ nonempty and convex. The **minimal face** $\operatorname{face}(S, K)$ is the intersection of all faces of $K$ that contain $S$.
:::

::: proposition prop:cdfr-minimal-face (The minimal face) {lean="none: Mathlib has IsFaceOf but no minimal face of a subset"}
Let $S \subseteq K$ be nonempty and convex. Then $\operatorname{face}(S, K)$ is a face of $K$, and $\operatorname{ri} S \subseteq \operatorname{ri} \operatorname{face}(S, K)$. A face $F$ of $K$ with $S \subseteq F$ equals $\operatorname{face}(S, K)$ if and only if $S$ meets $\operatorname{ri} F$.
:::

::: proof
By part 1 of @lem:cdfr-face-facts, $\operatorname{face}(S, K)$ is a face. Let $x \in \operatorname{ri} S$, and let $G$ be the set of $y \in K$ with $x - \varepsilon (y - x) \in K$ for some $\varepsilon > 0$.

$G$ is convex: for $y_1, y_2 \in G$, take the smaller $\varepsilon$ of the two, and note that $x - \varepsilon (y - x)$ is affine in $y$. $G$ is a face: let $y, z \in K$ and $w = \lambda y + (1 - \lambda) z \in G$ with $0 < \lambda < 1$ and $q = x - \varepsilon (w - x) \in K$. For $\mu = 1/(1 + \varepsilon(1 - \lambda))$ we get $\mu q + (1 - \mu) z = x - \mu \varepsilon \lambda (y - x) \in K$, so $y \in G$, and $z \in G$ in the same way. $S \subseteq G$, since $x \in \operatorname{ri} S$. Each face $F'$ with $x \in F'$ contains $G$: for $y \in G$, $y \ne x$, the point $x$ lies in the open segment between $y$ and $x - \varepsilon (y - x)$. So $G = \operatorname{face}(S, K)$.

Now $x \in \operatorname{ri} G$. For $y \in G$ and $v = y - x$, the points $x + t v$ with $0 \le t \le 1$ lie in $G$ by convexity. The point $x - \varepsilon v$ lies in $K$, and it lies in $G$, since $x + \delta \varepsilon v \in G$ for $\delta \varepsilon \le 1$. Choose a basis $v_1, \dots, v_k$ of $\operatorname{span}(G - x)$ in $G - x$. The convex set $G - x$ contains the points $\pm \varepsilon_i v_i$, so it contains a ball of $\operatorname{span}(G - x)$ around $0$. So $x \in \operatorname{ri} G$.

For the last claim, if $F = \operatorname{face}(S, K)$, then $S$ meets $\operatorname{ri} F$ by what we proved. Conversely, let $S \subseteq F$ meet $\operatorname{ri} F$. Then $\operatorname{face}(S, K) \subseteq F$, and part 2 of @lem:cdfr-face-facts with $D = F$ gives $F \subseteq \operatorname{face}(S, K)$.
:::

For a subspace $L \subseteq \mathbb{R}^n$ let
$$ \mathcal{F}_L = \{ X \succeq 0 : \operatorname{range} X \subseteq L \} . $$

::: theorem thm:cdfr-faces-psd (Faces of the semidefinite cone) {lean="none: Mathlib has Matrix.PosSemidef and IsFaceOf, but not this description of the faces"}
The map $L \mapsto \mathcal{F}_L$ is a bijection from the subspaces of $\mathbb{R}^n$ onto the nonempty faces of $\mathbb{S}^n_+$. Let $Q$ be an $n \times k$ matrix whose orthonormal columns span $L$. Then $\mathcal{F}_L = \{ Q W Q^{\mathsf T} : W \in \mathbb{S}^k_+ \}$, its relative interior is the set of $X \succeq 0$ with $\operatorname{range} X = L$, and $\mathcal{F}_L = \mathbb{S}^n_+ \cap Z^\perp$ for each $Z \succeq 0$ with $\ker Z = L$. So each face of $\mathbb{S}^n_+$ is exposed.
:::

::: proof
For $X, Z \succeq 0$, $\langle Z, X \rangle = 0$ if and only if $Z X = 0$ (@prop:cdfr-slackness), that is, $\operatorname{range} X \subseteq \ker Z$. So $\mathcal{F}_L = \mathbb{S}^n_+ \cap Z^\perp$ when $\ker Z = L$, for instance for the projection $Z$ onto $L^\perp$. So $\mathcal{F}_L$ is an exposed face. If $\operatorname{range} X \subseteq L$, then $X = Q Q^{\mathsf T} X Q Q^{\mathsf T} = Q W Q^{\mathsf T}$ with $W = Q^{\mathsf T} X Q \succeq 0$. The linear map $W \mapsto Q W Q^{\mathsf T}$ is injective, so it maps $\operatorname{int} \mathbb{S}^k_+$ onto $\operatorname{ri} \mathcal{F}_L$. And $Q W Q^{\mathsf T}$ has range $L$ exactly when $W \succ 0$.

So $L$ is the range of each point of $\operatorname{ri} \mathcal{F}_L$, and the map is injective. Let $F$ be a nonempty face, $X \in \operatorname{ri} F$ and $L = \operatorname{range} X$. Then $X \in F \cap \operatorname{ri} \mathcal{F}_L$, and part 2 of @lem:cdfr-face-facts gives $\mathcal{F}_L \subseteq F$. Also $X \in \operatorname{ri} F \cap \mathcal{F}_L$, which gives $F \subseteq \mathcal{F}_L$. The empty face is $\mathbb{S}^n_+ \cap \{ \langle 0, X \rangle = 1 \}$.
:::

So the minimal face of a convex set $S \subseteq \mathbb{S}^n_+$ is $\mathcal{F}_L$, where $L$ is the range of a point of $\operatorname{ri} S$. For instance $X = \left[\begin{smallmatrix} 2 & 0 & 1 \\ 0 & 0 & 0 \\ 1 & 0 & 1 \end{smallmatrix}\right]$ has rank $2$ and range $L = \operatorname{span}(e_1, e_3)$. Its minimal face is the face $\mathcal{F}$ of @sec:cdfr-opening, with the exposing vector $E_{22}$.

::: example ex:cdfr-lorentz-faces (Faces of the Lorentz cone)
The faces of $\mathbb{L}^{n+1} = \{ (u, t) : \lVert u \rVert \le t \}$ with $n \ge 2$ are $\emptyset$, $\{ 0 \}$, the rays through the points $(w, 1)$ with $\lVert w \rVert = 1$, and the cone. A face $F \ne \mathbb{L}^{n+1}$ misses the interior, by part 2 of @lem:cdfr-face-facts. If two nonzero boundary points of $F$ are not on one ray, their midpoint is an interior point, by the strict triangle inequality. So $F$ lies in one ray, and its faces are $\emptyset$, $\{ 0 \}$ and the ray. The vector $(-w, 1)$ exposes the ray: $t - \langle w, u \rangle \ge t - \lVert u \rVert \ge 0$, with equality only for $u = t w$. The vector $(0, 1)$ exposes $\{ 0 \}$.
:::

::: lemma lem:cdfr-proper-face (Proper faces lie in exposed faces) {lean="none: Mathlib has IsFaceOf but not this lemma"}
Let $F$ be a nonempty face of a closed convex cone $K$ with $F \ne K$. Then some $z \in K^*$ has $F \subseteq K \cap z^\perp \ne K$.
:::

::: proof
By part 2 of @lem:cdfr-face-facts with $D = K$, $F$ misses $\operatorname{ri} K$. Let $x \in \operatorname{ri} F$, and work in $W = \operatorname{span} K$, where $\operatorname{ri} K$ is the interior of $K$. By @thm:cvxs-supporting there is $a \in W$, $a \ne 0$, with $\langle a, k \rangle \le \langle a, x \rangle$ for all $k \in K$. With $k = 0$ and $k = 2 x$ this gives $\langle a, x \rangle = 0$. So $z = -a \in K^*$ and $x \in K \cap z^\perp$, a face that contains $F$ by part 2 of @lem:cdfr-face-facts. If $K \cap z^\perp = K$, then $z \perp W$, and $z \in W$ gives $z = 0$.
:::

::: proposition prop:cdfr-faces-exponential (Faces of the exponential cone) {lean="none: Mathlib has Real.exp but no exponential cone"}
Let $K_{\exp}$ be the exponential cone of Chapter 8. Its faces are $\emptyset$, $\{ 0 \}$, $K_{\exp}$, the rays $R_s = \{ t (s, 1, e^s) : t \ge 0 \}$ for $s \in \mathbb{R}$, the rays $R_1 = \{ (x, 0, 0) : x \le 0 \}$ and $R_2 = \{ (0, 0, z) : z \ge 0 \}$, and $F_2 = \{ (x, 0, z) : x \le 0 , \ z \ge 0 \}$. All faces are exposed except $R_2$.
:::

::: proof
Recall $K_{\exp} = \{ (x, y, z) : y > 0 , \ z \ge y e^{x/y} \} \cup F_2$, and the dual cone of @eq:cprg-exp-dual. @fig:cdfr-exponential shows a cut of the cone. We find $K_{\exp} \cap n^\perp$ for $n = (u, v, w) \in K_{\exp}^*$ with $n \ne 0$.

If $u = 0$, then $v, w \ge 0$, and $\langle n, (x, y, z) \rangle = v y + w z$ with $y, z \ge 0$ on $K_{\exp}$. For $v, w > 0$ the face is $R_1$. For $w = 0$ it is $F_2$. For $v = 0$ it is the set with $z = 0$, which is $R_1$, since $y > 0$ forces $z > 0$.

If $u < 0$, the condition $-u e^{v/u} \le e w$ gives $w > 0$. Let $\varphi(s) = u s + v + w e^s$. It has its minimum at $s^* = \log(-u/w)$, and taking logarithms shows that $\varphi(s^*) = u \log(-u/w) + v - u \ge 0$ is the condition $n \in K_{\exp}^*$. For $y > 0$ and $z \ge y e^{x/y}$, $\langle n, (x, y, z) \rangle \ge y \varphi(x/y) \ge 0$, with equality only if $z = y e^{x/y}$ and $\varphi(x/y) = 0$. On $F_2$, $u x + w z = 0$ only at $0$. So the face is $R_{s^*}$ if $\varphi(s^*) = 0$, and $\{ 0 \}$ otherwise. The vector $(-1, s - 1, e^{-s})$ gives $s^* = s$ and $\varphi(s^*) = 0$, so each $R_s$ is exposed.

So the nonempty exposed faces are $K_{\exp}$, $\{ 0 \}$, $R_s$, $R_1$ and $F_2$, and $R_2$ is not among them. Now let $F$ be a nonempty face, $F \ne K_{\exp}$. By @lem:cdfr-proper-face, $F$ lies in one of the faces $\{ 0 \}$, $R_s$, $R_1$, $F_2$, and it is a face of that face. The faces of a ray are $\emptyset$, $\{ 0 \}$ and the ray, and the faces of the quadrant $F_2$ are $\emptyset$, $\{ 0 \}$, $R_1$, $R_2$ and $F_2$. By part 1 of @lem:cdfr-face-facts, all of these are faces of $K_{\exp}$.
:::

::: figure fig:cdfr-exponential {fig=c17-cdfr-exponential width=0.6}
The exponential cone, cut by the plane $y + z = 1$, drawn in the coordinates $(x, y)$ of that plane. The face $F_2$ meets the plane in the thick ray $x \le 0$, $y = 0$, and $R_2$ meets it in the point $0$. The boundary curve leaves $0$ tangent to the line $y = 0$. So the only line that supports the cut at $0$ is $y = 0$, and it touches the whole ray. Thus no plane through $0$ touches the cone exactly along $R_2$. The dashed line touches the cut only at the point of a ray $R_s$.
:::

For a face $F$ of $K$, each $s \in K^*$ and $h \in F^\perp$ give $\langle s + h, f \rangle \ge 0$ for $f \in F$. So $K^* + F^\perp \subseteq F^*$. For $F \ne \emptyset$, part 3 of @lem:cdfr-face-facts gives $(K^* + F^\perp)^* = K \cap \operatorname{span} F = F$. So $F^* = \operatorname{cl}(K^* + F^\perp)$, by @prop:cvxs-bidual-cone.

::: definition def:cdfr-nice (Facially exposed and nice cones) {lean="none: Mathlib has IsFaceOf but no nice cones"}
A closed convex cone $K$ is **facially exposed** if each face of $K$ is exposed. It is **nice** if $K^* + F^\perp$ is closed for each face $F$ of $K$, that is, if $F^* = K^* + F^\perp$ for each nonempty face $F$.
:::

::: proposition prop:cdfr-psd-nice (The semidefinite cone is nice) {lean="none: Mathlib has Matrix.PosSemidef but no nice cones"}
For each subspace $L$ with $Q$ as in @thm:cdfr-faces-psd, $\mathbb{S}^n_+ + \mathcal{F}_L^\perp = \{ Y \in \mathbb{S}^n : Q^{\mathsf T} Y Q \succeq 0 \} = \mathcal{F}_L^*$. So $\mathbb{S}^n_+$ is nice.
:::

::: proof
By @thm:cdfr-faces-psd, $\operatorname{span} \mathcal{F}_L = \{ Q W Q^{\mathsf T} : W \in \mathbb{S}^k \}$, so $H \in \mathcal{F}_L^\perp$ if and only if $Q^{\mathsf T} H Q = 0$. Hence $Q^{\mathsf T}(S + H) Q = Q^{\mathsf T} S Q \succeq 0$ for $S \succeq 0$ and $H \in \mathcal{F}_L^\perp$. Conversely, let $Q^{\mathsf T} Y Q \succeq 0$, and let $[Q \ P]$ be an orthogonal matrix. In this basis $Y = \left[\begin{smallmatrix} Y_1 & Y_2 \\ Y_2^{\mathsf T} & Y_3 \end{smallmatrix}\right]$ with $Y_1 = Q^{\mathsf T} Y Q \succeq 0$. Then $S = \left[\begin{smallmatrix} Y_1 & 0 \\ 0 & 0 \end{smallmatrix}\right] \succeq 0$, and $H = Y - S$ has the block $0$ at the place of $Y_1$, so $H \in \mathcal{F}_L^\perp$. The set $\{ Y : Q^{\mathsf T} Y Q \succeq 0 \}$ is closed.
:::

::: proposition prop:cdfr-nice-exposed (Nice cones are facially exposed) {lean="none: Mathlib has IsFaceOf but no nice cones"}
Each nice cone is facially exposed.
:::

::: proof
The empty face is exposed by $a = 0$ and $\beta = 1$. Let $F$ be a nonempty face, $D = K^* \cap F^\perp$ and $z \in \operatorname{ri} D$. For $x \in K \cap z^\perp$ and $z' \in D$, the point $z - \varepsilon (z' - z)$ lies in $D$ for small $\varepsilon > 0$, so $0 \le \langle z - \varepsilon(z' - z), x \rangle = -\varepsilon \langle z', x \rangle \le 0$. So $G = K \cap z^\perp = K \cap D^\perp$, an exposed face that contains $F$. Suppose $F \ne G$. Then $F$ is a face of the closed convex cone $G$, and @lem:cdfr-proper-face gives $w \in G^*$ with $F \subseteq w^\perp$ and $\langle w, g \rangle > 0$ for some $g \in G$. Since $K$ is nice, $w = v + h$ with $v \in K^*$ and $h \in G^\perp$. For $f \in F$, $\langle v, f \rangle = \langle w, f \rangle - \langle h, f \rangle = 0$, so $v \in D$, and $v \perp G$. Then $\langle w, g \rangle = \langle v, g \rangle + \langle h, g \rangle = 0$, which is false. So $F = G$.
:::

By @prop:cdfr-faces-exponential, the exponential cone is not facially exposed, so it is not nice. The converse of @prop:cdfr-nice-exposed holds in $\mathbb{R}^3$, but not in $\mathbb{R}^4$ (@exr:cdfr-roshchina).

::: check chk:cdfr-faces
1. Find the minimal face in $\mathbb{S}^3_+$ of the matrix with rows $(1, 1, 0)$, $(1, 1, 0)$, $(0, 0, 0)$, and an exposing vector of it.
2. Which face of $K_{\exp}$ does $n = (0, 1, 1)$ expose?
3. Why is $\mathbb{R}^2_+$ facially exposed? Give an exposing vector for each face.
:::
