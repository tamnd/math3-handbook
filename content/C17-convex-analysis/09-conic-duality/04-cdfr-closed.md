---
title: When is the image of a cone closed?
---

Let $L = \mathbb{L}^3$ and $A x = (x_3 - x_1, x_2)$, as in @ex:csep-image-not-closed. The image $A(L)$ is the open half plane $u > 0$ together with the origin, and it is not closed (@fig:cdfr-closed). The kernel of $A$ is the line through $(1, 0, 1)$, and it meets $L$ in a ray on the boundary of $L$. Points of $L$ far out along this ray map close to the line $u = 0$, but no point maps onto it except the origin. This section shows that such a ray is the only thing that can go wrong, and it links the closedness of a related cone with the gap.

::: figure fig:cdfr-closed {fig=c17-cdfr-closed width=0.85}
Left: the Lorentz cone $L$ with the ray $\ker A \cap L$ on its boundary, and points $x(s) = (s, 1, \sqrt{s^2 + 1})$ of $L$, whose images tend to $(0, 1)$ as $s$ grows. Right: the image $A(L)$, the open half plane $u > 0$ with the origin. The dashed axis $u = 0$ lies in the closure of $A(L)$, and only its point $0$ lies in $A(L)$.
:::

::: proposition prop:cdfr-closed-image (A closed image) {lean="none: Mathlib has PointedCone.map but no closedness criterion for images of cones"}
Let $K \subseteq E$ be a closed convex cone and $A \colon E \to F$ linear. If $N = \ker A \cap K$ is a linear subspace, then $A(K)$ is closed.
:::

::: proof
For $k \in K$ and $n \in N$, $k + n = 2 \big( \frac12 k + \frac12 n \big) \in K$, so $K + N = K$. Let $P$ be the orthogonal projection onto $N^\perp$, and let $K' = K \cap N^\perp$, a closed convex cone. For $k \in K$, $k - P k \in N$, and $N$ is a subspace, so $P k = k - (k - P k) \in K + N = K$. Thus $P k \in K'$, and $A P k = A k$. So $A(K) = A(K')$. Also $\ker A \cap K' = N \cap N^\perp = \{ 0 \}$. By @cor:csep-closed-image, $A(K')$ is closed.
:::

The cone $K$ may contain lines, as in $K = \mathbb{R} \times \mathbb{R}_+$ with $A x = x_2$, where $N = \mathbb{R} \times \{ 0 \}$. The converse fails: for $K = \mathbb{R}^2_+$ and $A x = x_1$, $N = \{ 0 \} \times \mathbb{R}_+$ is not a subspace, but $A(K) = \mathbb{R}_+$ is closed.

Now we link closedness and duality. Let
$$ M = \{ (A x, \langle c, x \rangle + s) : x \in K , \ s \ge 0 \} \subseteq F \times \mathbb{R} , $$ {#eq:cdfr-value-cone}
the image of $K \times \mathbb{R}_+$ under $(x, s) \mapsto (A x, \langle c, x \rangle + s)$. A point $(b, t)$ lies in $M$ exactly when some feasible $x$ of (P) has $\langle c, x \rangle \le t$.

::: lemma lem:cdfr-value-closure (The closure of the value cone) {lean="none: Mathlib has no conic programs"}
A point $(b, t)$ lies in $\operatorname{cl} M$ if and only if $b \in \operatorname{cl} A(K)$ and $t \ge d$.
:::

::: proof
The adjoint of $T(x, s) = (A x, \langle c, x \rangle + s)$ is $T^*(y, \sigma) = (A^* y + \sigma c, \sigma)$, and $(K \times \mathbb{R}_+)^* = K^* \times \mathbb{R}_+$. By @thm:csep-farkas, $(b, t) \in \operatorname{cl} M$ if and only if $\langle b, y \rangle + \sigma t \ge 0$ for all $(y, \sigma)$ with $\sigma \ge 0$ and $A^* y + \sigma c \in K^*$. For $\sigma = 0$ this says $b \in \operatorname{cl} A(K)$, by @thm:csep-farkas again. For $\sigma > 0$ we may scale to $\sigma = 1$ and put $y = -y'$. Then the condition says $t \ge \langle b, y' \rangle$ for each $y'$ with $c - A^* y' \in K^*$, that is, $t \ge d$.
:::

::: theorem thm:cdfr-closed-gap (Closedness and the gap) {lean="none: Mathlib has no conic programs"}
Let (P) be feasible or weakly infeasible. Then the following are equivalent.

1. $p = d$, and (P) has a solution when $p$ is finite.
2. Each point of $\operatorname{cl} M$ of the form $(b, t)$ lies in $M$.

In detail, if $d$ is finite, then 1 and 2 say that $(b, d) \in M$. If $d = +\infty$, then 1 and 2 hold. If $d = -\infty$, they say that $\{ b \} \times \mathbb{R} \subseteq M$.
:::

::: proof
Let $R = \{ t : (b, t) \in \operatorname{cl} M \}$ and $S = \{ t : (b, t) \in M \}$. By hypothesis and the remark after @def:cdfr-weak-infeasibility, $b \in \operatorname{cl} A(K)$. So @lem:cdfr-value-closure gives $R = \{ t \in \mathbb{R} : t \ge d \}$, and 2 says $R \subseteq S$. Always $S \subseteq R$. If $d = +\infty$, then $R = \emptyset$, so 2 holds, and $p \ge d$ gives $p = d = +\infty$, so 1 holds. If $d$ is finite, then $R = [d, \infty)$. Then 2 says $d \in S$: a feasible $x$ has $\langle c, x \rangle \le d \le p$, so $x$ solves (P) and $p = d$. Conversely, 1 gives a solution $x$ with $\langle c, x \rangle = d$, so $d \in S$ and $R \subseteq S$. If $d = -\infty$, then $R = \mathbb{R}$, and $R \subseteq S$ says that for each $t$ a feasible $x$ has $\langle c, x \rangle \le t$, that is, $p = -\infty$.
:::

The hypothesis on (P) is needed. For the pair (S, S) of example 2 in the proof of @prop:cdfr-kinds, no point $(b, t)$ lies in $\operatorname{cl} M$, so 2 holds, but $p = +\infty$ and $d = -\infty$. In the opening, $d = 0$, while $S = [1, \infty)$. So $(b, 0)$ lies in $\operatorname{cl} M$ and not in $M$.

::: corollary cor:cdfr-polyhedral (No gap for polyhedral cones) {lean="none: Mathlib has no conic programs"}
Let $K$ be a polyhedral cone, and let (P) be feasible. Then $p = d$, and (P) has a solution when $p$ is finite.
:::

::: proof
By @lem:lpsx-cone-generated, $K = \{ G z : z \ge 0 \}$ for a matrix $G$. Then $M$ is generated by the vectors $(A g_i, \langle c, g_i \rangle)$ for the columns $g_i$ of $G$ and by $(0, 1)$, so it is closed by @prop:cvxs-cone-closed. Now apply @thm:cdfr-closed-gap.
:::

For a polyhedral $K$ the image $A(K)$ is closed too, so no polyhedral system is weakly infeasible. If (D) is feasible, we write it as in the proof of @thm:cdfr-conic-duality as a program of the form (P) over the polyhedral cone $K^* \times F$. The corollary for this program gives a solution of (D) when $d$ is finite. With @prop:cdfr-kinds this is the duality theorem of linear programming.

::: check chk:cdfr-closed
1. For $K = \mathbb{R}^2_+$ and $A x = x_1 - x_2$, find $\ker A \cap K$ and $A(K)$. Does @prop:cdfr-closed-image apply?
2. For @ex:cdfr-not-attained, find the sets $R$ and $S$ of the proof of @thm:cdfr-closed-gap for the pair written with (D) as the primal side.
3. Why is $\ker A \cap \mathbb{S}^n_+ = \{ 0 \}$ when some $y$ has $A^* y \succ 0$?
:::
