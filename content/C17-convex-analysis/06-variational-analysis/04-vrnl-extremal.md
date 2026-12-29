---
title: The extremal principle and calculus
---

Let $A$ and $B$ be the closed unit disks in $\mathbb{R}^2$ with the centers $(-1, 0)$ and $(1, 0)$. They touch at $0$, and a small push of $A$ to the left makes them disjoint. The vector $v = (1, 0)$ is normal to $A$ at $0$, and $-v$ is normal to $B$. The extremal principle says that this happens for all closed sets that a small push separates near a common point, with limiting normals in place of convex ones. The same penalty method then gives a fuzzy sum rule. From that rule we get the sum rule for limiting subgradients, a mean value inequality, and the link between $\partial_L f$ and $\partial_C f$.

We work in $\mathbb{R}^n$ as in @sec:vrnl-normals. A lower semicontinuous function attains its minimum on a nonempty compact set $K$ where it is finite somewhere. Let $m$ be the infimum on $K$ and $f(u_k) \to m$ with $u_k \in K$. By @thm:bolzano-weierstrass-rn a subsequence tends to some $u \in K$, and $f(u) \le \liminf f(u_k) = m$, so $m$ is finite and $f(u) = m$.

## Extremal points

::: definition def:vrnl-locally-extremal (Locally extremal point) {lean="none: Mathlib has no extremal pairs of sets"}
Let $A, B \subseteq \mathbb{R}^n$ be closed and $x \in A \cap B$. The point $x$ is a locally extremal point of the pair $\{ A, B \}$ if there are $r > 0$ and vectors $a_k \to 0$ with
$$ (A - a_k) \cap B \cap \overline{B}(x, r) = \varnothing \qquad \text{for all } k . $$
:::

For the two disks, $a_k = (1/k, 0)$ moves $A$ to the left, and $(A - a_k) \cap B = \varnothing$.

::: theorem thm:vrnl-extremal (Extremal principle) {lean="none: Mathlib has no limiting normal cone of a set"}
Let $A, B \subseteq \mathbb{R}^n$ be closed, and let $x$ be a locally extremal point of $\{ A, B \}$. Then there is a $v \in \mathbb{R}^n$ with
$$ \lVert v \rVert = 1 , \qquad v \in N_A(x) , \qquad -v \in N_B(x) . $$
:::

This is the **extremal principle for closed sets**. The plan of the proof has four steps. We minimize the distance between $a - a_k$ and $b$ over $a \in A$ and $b \in B$ near $x$, with a small penalty that keeps the minimizers near $x$. The minimizers do not coincide after the push, so the distance is smooth there. Fermat's rule gives Fréchet normals at the minimizers that are nearly opposite unit vectors. A limit of these gives $v$.

::: proof
Let $U = \overline{B}(x, r)$. For each $k$ put
$$ \varphi_k(a, b) = \lVert a - b - a_k \rVert + \lVert a - x \rVert^2 + \lVert b - x \rVert^2 . $$
The set $(A \cap U) \times (B \cap U)$ is compact and contains $(x, x)$, and $\varphi_k$ is continuous. Let $(y_k, z_k)$ be a minimizer. Then $\varphi_k(y_k, z_k) \le \varphi_k(x, x) = \lVert a_k \rVert$, so $\lVert y_k - x \rVert^2 \le \lVert a_k \rVert$ and $\lVert z_k - x \rVert^2 \le \lVert a_k \rVert$. Both points tend to $x$, and for large $k$ they lie in the open ball $B(x, r)$.

If $y_k - a_k = z_k$, then $z_k \in (A - a_k) \cap B \cap U$, which is empty. So $e_k = y_k - z_k - a_k \ne 0$, and the norm is $C^1$ near $e_k$ with the gradient $w_k = e_k / \lVert e_k \rVert$, a unit vector.

Fix a large $k$. Near $y_k$ every point of $A$ lies in $U$, so $y_k$ is a local minimizer of
$$ a \mapsto \lVert a - z_k - a_k \rVert + \lVert a - x \rVert^2 + \iota_A(a) . $$
By part 4 of @prop:vrnl-limiting-subgradients, $0$ is a Fréchet subgradient of this function at $y_k$. By @lem:vrnl-smooth-sum and part 3 of @prop:vrnl-limiting-subgradients,
$$ v_k = -w_k - 2 (y_k - x) \in \hat N_A(y_k) . $$
In the same way $z_k$ is a local minimizer of $b \mapsto \lVert y_k - b - a_k \rVert + \lVert b - x \rVert^2 + \iota_B(b)$. The gradient of the first term at $z_k$ is $-w_k$, so
$$ u_k = w_k - 2 (z_k - x) \in \hat N_B(z_k) . $$
The unit vectors $w_k$ have a convergent subsequence, $w_k \to w$ with $\lVert w \rVert = 1$. Put $v = -w$. Along this subsequence $v_k \to v$ with $y_k \to x$ in $A$, and $u_k \to -v$ with $z_k \to x$ in $B$. By @def:vrnl-limiting-normal-cone, $v \in N_A(x)$ and $-v \in N_B(x)$.
:::

For closed convex sets the theorem is the separation theorem. Let $A$ and $B$ be closed and convex with $x \in A \cap B$. If $x$ is locally extremal, part 5 of @prop:vrnl-limiting-subgradients turns $v$ into a vector of the convex normal cone, and
$$ \langle v, a \rangle \le \langle v, x \rangle \le \langle v, b \rangle \qquad \text{for all } a \in A, \ b \in B . $$
Conversely, if a unit vector $v$ satisfies these inequalities, then $a_k = v / k$ works. A point $a - v/k$ has $\langle v, a - v/k \rangle \le \langle v, x \rangle - 1/k < \langle v, b \rangle$, so $(A - a_k) \cap B = \varnothing$. So for convex sets, $x$ is locally extremal exactly when a hyperplane through $x$ separates $A$ and $B$. @fig:vrnl-extremal shows this for two disks.

::: figure fig:vrnl-extremal {fig=c17-vrnl-extremal width=0.8}
Left: the disks $A$ and $B$ touch at $0$. The unit normal $v = (1, 0)$ to $A$ and the normal $-v$ to $B$ point in opposite directions. Right: the shifted disk $A - a_k$ with $a_k = (0.3, 0)$ (dashed) misses $B$.
:::

The limiting cones are necessary. Let $A = \mathbb{R}^2 \setminus (0, \infty)^2$, the inward corner of @sec:vrnl-normals, and $B = [0, \infty)^2$. With $a_k = (1/k, 1/k)$ the set $A - a_k = \mathbb{R}^2 \setminus (-1/k, \infty)^2$ misses $B$, so $0$ is locally extremal. But $\hat N_A(0) = \{ 0 \}$, so no Fréchet normal works. The limiting normal $v = (1, 0) \in N_A(0)$ does, since $-v \in N_B(0) = (-\infty, 0]^2$.

The two axes $A = \mathbb{R} \times \{ 0 \}$ and $B = \{ 0 \} \times \mathbb{R}$ are not extremal at $0$. For each $a \in \mathbb{R}^2$ the set $(A - a) \cap B$ is the point $(0, -a_2)$, which lies in every ball around $0$ when $a$ is small. The cones agree with this: $N_A(0) = \{ 0 \} \times \mathbb{R}$ and $N_B(0) = \mathbb{R} \times \{ 0 \}$, so $v \in N_A(0)$ and $-v \in N_B(0)$ force $v = 0$.

## The sum rule

The sum rule for limiting subgradients rests on a fuzzy rule for Fréchet subgradients. We prove the fuzzy rule by a direct minimization, without the extremal principle.

::: lemma lem:vrnl-fuzzy-sum (Fuzzy sum rule) {lean="none: Mathlib has no Fréchet subdifferential"}
Let $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ be lower semicontinuous, $x \in \operatorname{dom} f$, and let $g \colon \mathbb{R}^n \to \mathbb{R}$ be Lipschitz with the constant $L$ on $\overline{B}(x, \delta_0)$. Let $v \in \hat\partial (f + g)(x)$ and $\varepsilon > 0$. Then there are $u, w \in B(x, \varepsilon)$, $v_1 \in \hat\partial f(u)$ and $v_2 \in \hat\partial g(w)$ with $\lvert f(u) - f(x) \rvert < \varepsilon$ and $\lVert v_1 + v_2 - v \rVert < \varepsilon$.
:::

::: proof
Put $F(u) = f(u) - \langle v, u - x \rangle$, so $0 \in \hat\partial (F + g)(x)$ by @lem:vrnl-smooth-sum, and put $s = F(x) + g(x)$. Let $\eta = \varepsilon / 5$. Choose $\delta \in (0, \delta_0]$ with $\delta (1 + L + \lVert v \rVert + \eta) < \varepsilon$ and
$$ F(u) + g(u) \ge s - \eta \lVert u - x \rVert \qquad \text{for } u \in \overline{B}(x, \delta) . $$
Put $c = 4 \eta / \delta$. For $j = 1, 2, \ldots$ let $(u_j, w_j)$ minimize the lower semicontinuous function
$$ \Phi_j(u, w) = F(u) + g(w) + j \lVert u - w \rVert^2 + c \lVert u - x \rVert^2 $$
on $\overline{B}(x, \delta)^2$. Put $\rho_j = \lVert u_j - x \rVert$ and $t_j = \lVert u_j - w_j \rVert$. From $\Phi_j(u_j, w_j) \le \Phi_j(x, x) = s$ and $g(w_j) \ge g(u_j) - L t_j$ we get
$$ j t_j^2 - L t_j + c \rho_j^2 - \eta \rho_j \le 0 . $$ {#eq:vrnl-fuzzy}
As $j t^2 - L t \ge -L^2 / (4 j)$, @eq:vrnl-fuzzy gives $\rho_j (c \rho_j - \eta) \le L^2 / (4 j)$. If $\rho_j \ge \delta / 2$, then $c \rho_j - \eta \ge \eta$ and $\rho_j \le L^2 / (4 j \eta)$, which fails for large $j$. So $\rho_j < \delta / 2$ for large $j$. Also @eq:vrnl-fuzzy gives $j t_j^2 \le L t_j + \eta \rho_j \le (2 L + \eta) \delta$, so $t_j \to 0$. Fix $j$ so large that $\rho_j < \delta / 2$ and $t_j < \delta / 2$. Then $u_j$ and $w_j$ are interior points of $\overline{B}(x, \delta)$.

The point $u_j$ is a local minimizer of $u \mapsto F(u) + j \lVert u - w_j \rVert^2 + c \lVert u - x \rVert^2$, and $w_j$ is a local minimizer of $w \mapsto g(w) + j \lVert u_j - w \rVert^2$. Fermat's rule and @lem:vrnl-smooth-sum give
$$ v_1 = v - 2 j (u_j - w_j) - 2 c (u_j - x) \in \hat\partial f(u_j) , \qquad v_2 = 2 j (u_j - w_j) \in \hat\partial g(w_j) . $$
Then $\lVert v_1 + v_2 - v \rVert = 2 c \rho_j < c \delta = 4 \eta < \varepsilon$. For the values, $F(u_j) \le s - g(w_j) \le F(x) + L \lVert w_j - x \rVert \le F(x) + L \delta$, and $F(u_j) \ge s - \eta \rho_j - g(u_j) \ge F(x) - (L + \eta) \delta$. Since $f(u_j) = F(u_j) + \langle v, u_j - x \rangle$, we get $\lvert f(u_j) - f(x) \rvert \le (L + \eta + \lVert v \rVert) \delta < \varepsilon$. Take $u = u_j$ and $w = w_j$, both in $B(x, \delta) \subseteq B(x, \varepsilon)$.
:::

::: theorem thm:vrnl-sum-rule (Sum rule for limiting subgradients) {lean="none: Mathlib has no limiting subdifferential"}
Let $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ be lower semicontinuous, $x \in \operatorname{dom} f$, and let $g \colon \mathbb{R}^n \to \mathbb{R}$ be Lipschitz near $x$. Then
$$ \partial_L (f + g)(x) \subseteq \partial_L f(x) + \partial_L g(x) . $$
:::

::: proof
The function $f + g$ is lower semicontinuous near $x$, since $g$ is continuous there. Let $g$ be $L$-Lipschitz on $\overline{B}(x, 2 \delta_0)$. Let $v \in \partial_L (f + g)(x)$. By part 1 of @prop:vrnl-limiting-subgradients there are $x_k \to x$ and $v^k \in \hat\partial (f + g)(x_k)$ with $v^k \to v$ and $(f + g)(x_k) \to (f + g)(x)$. As $g$ is continuous, $f(x_k) \to f(x)$. For large $k$, $g$ is $L$-Lipschitz on $\overline{B}(x_k, \delta_0)$, and @lem:vrnl-fuzzy-sum with $\varepsilon = 1/k$ gives $u_k, w_k \in B(x_k, 1/k)$, $v_1^k \in \hat\partial f(u_k)$ and $v_2^k \in \hat\partial g(w_k)$ with $\lvert f(u_k) - f(x_k) \rvert < 1/k$ and $\lVert v_1^k + v_2^k - v^k \rVert < 1/k$.

The proof of part 6 of @prop:vrnl-limiting-subgradients gives $\lVert v_2^k \rVert \le L$. So a subsequence has $v_2^k \to v_2$. As $w_k \to x$ and $g(w_k) \to g(x)$, part 1 gives $v_2 \in \partial_L g(x)$. Along the subsequence $v_1^k \to v - v_2$, $u_k \to x$ and $f(u_k) \to f(x)$, so $v - v_2 \in \partial_L f(x)$.
:::

The bound $\lVert v_2^k \rVert \le L$ is the place where we use the Lipschitz property of $g$. Without it, $v_1^k$ and $v_2^k$ could grow in opposite directions, and their directions would tend to horizontal normals of the epigraphs. By @sec:vrnl-normals, a Lipschitz function has no such normals. The rule fails for $f = \sqrt{\lvert \cdot \rvert}$ and $g = -\sqrt{\lvert \cdot \rvert}$ on $\mathbb{R}$, where $g$ is continuous but not Lipschitz. Here $f + g = 0$ has $\partial_L (f + g)(0) = \{ 0 \}$, while $\partial_L g(0) = \varnothing$ by @sec:vrnl-normals.

For proper lower semicontinuous convex $f$ and a finite convex $g$, the function $g$ is locally Lipschitz by @thm:lcvf-lipschitz. Then part 5 of @prop:vrnl-limiting-subgradients turns the theorem into $\partial (f + g)(x) \subseteq \partial f(x) + \partial g(x)$, the hard half of @thm:cvsd-sum-rule.

## Limiting and Clarke subgradients

::: lemma lem:vrnl-mean-value (Mean value inequality) {lean="none: Mathlib has no limiting subdifferential"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be Lipschitz with the constant $L$ on an open set $W$ that contains the segment $[a, b]$, with $a \ne b$. Put $d = b - a$.

1. For each $\varepsilon > 0$ there are $c$ with $\operatorname{dist}(c, [a, b]) < \varepsilon$ and $\xi \in \hat\partial f(c)$ with $\langle \xi, d \rangle \ge f(b) - f(a) - \varepsilon$.
2. There are $c \in [a, b]$ and $\xi \in \partial_L f(c)$ with $\langle \xi, d \rangle \ge f(b) - f(a)$.
:::

::: proof
1. Put $r = f(b) - f(a)$, $\ell(u) = -r \langle d, u - a \rangle / \lVert d \rVert^2$ and $S = [a, b]$. At $a + \tau d$ the function $f + \ell$ takes the value $g(\tau) = f(a + \tau d) - r \tau$, and $g(0) = g(1) = f(a)$. The continuous $g$ attains its minimum on $[0, 1]$, and since $g(0) = g(1)$, at some $\tau^* < 1$. So $u^* = a + \tau^* d \ne b$ is a global minimizer of $\iota_S + (f + \ell)$, and $0 \in \hat\partial (\iota_S + f + \ell)(u^*)$. The function $f + \ell$ is Lipschitz near $u^*$. Let $\varepsilon' > 0$ be below $\varepsilon$, $\varepsilon / \lVert d \rVert$ and $\lVert b - u^* \rVert$. @lem:vrnl-fuzzy-sum with $\iota_S$ and $f + \ell$ gives $u, c \in B(u^*, \varepsilon')$, $\zeta \in \hat\partial \iota_S(u)$ and $\xi' \in \hat\partial (f + \ell)(c)$ with $\lvert \iota_S(u) \rvert < \varepsilon'$ and $\lVert \zeta + \xi' \rVert < \varepsilon'$. So $u \in S$, and $u \ne b$. By part 3 of @prop:vrnl-limiting-subgradients, $\zeta \in \hat N_S(u)$, and part 5 gives $\langle \zeta, u' - u \rangle \le 0$ for $u' \in S$. The point $u + t d$ lies in $S$ for small $t > 0$, so $\langle \zeta, d \rangle \le 0$. By @lem:vrnl-smooth-sum, $\xi = \xi' + r d / \lVert d \rVert^2 \in \hat\partial f(c)$. Then
$$ \langle \xi, d \rangle - r = \langle \xi', d \rangle = \langle \xi' + \zeta, d \rangle - \langle \zeta, d \rangle \ge - \varepsilon' \lVert d \rVert > - \varepsilon . $$
Also $\operatorname{dist}(c, S) \le \lVert c - u^* \rVert < \varepsilon$.

2. The set $S$ is compact, so some $\rho > 0$ has $B(u, 2 \rho) \subseteq W$ for all $u \in S$. Part 1 with $\varepsilon = 1/k < \rho$ gives $c_k$ and $\xi_k \in \hat\partial f(c_k)$ with $\langle \xi_k, d \rangle \ge r - 1/k$. The function $f$ is $L$-Lipschitz on $B(c_k, \rho)$, so $\lVert \xi_k \rVert \le L$ by the proof of part 6 of @prop:vrnl-limiting-subgradients. A subsequence has $c_k \to c \in S$ and $\xi_k \to \xi$. As $f$ is continuous, $f(c_k) \to f(c)$, and part 1 of that proposition gives $\xi \in \partial_L f(c)$ with $\langle \xi, d \rangle \ge r$.
:::

::: theorem thm:vrnl-clarke-hull (Clarke subgradients from limiting ones) {lean="none: Mathlib has no limiting or Clarke subdifferential"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be Lipschitz near $x$. Then $\partial_L f(x)$ is nonempty and compact,
$$ f^\circ(x; v) = \max_{\xi \in \partial_L f(x)} \langle v, \xi \rangle \qquad \text{for all } v \in \mathbb{R}^n , $$
and $\partial_C f(x) = \operatorname{conv} \partial_L f(x)$.
:::

::: proof
Let $f$ be $L$-Lipschitz on $B(x, 2 \rho)$. The set $\partial_L f(x)$ is closed by part 2 of @prop:vrnl-limiting-subgradients and bounded by part 6, so it is compact.

First, $\partial_L f(x) \subseteq \partial_C f(x)$. Let $y \in B(x, \rho)$ and $\xi \in \hat\partial f(y)$. For each $v$, the definition of $\hat\partial f(y)$ gives $\langle v, \xi \rangle \le \liminf_{t \downarrow 0} (f(y + t v) - f(y))/t \le f^\circ(y; v)$. So $\hat\partial f(y) \subseteq \partial_C f(y)$. Each $\xi \in \partial_L f(x)$ is a limit of such $\xi_k \in \hat\partial f(y_k)$ with $y_k \to x$, so $\xi \in \partial_C f(x)$ by part 4 of @prop:vrnl-clarke-properties. Then part 3 of that proposition gives $\langle v, \xi \rangle \le f^\circ(x; v)$ for $\xi \in \partial_L f(x)$.

Next, fix $v \ne 0$. Choose $y_k \to x$ and $t_k \downarrow 0$ with $(f(y_k + t_k v) - f(y_k))/t_k \to f^\circ(x; v)$. Part 2 of @lem:vrnl-mean-value on $[y_k, y_k + t_k v]$ gives $c_k$ on this segment and $\xi_k \in \partial_L f(c_k)$ with $t_k \langle v, \xi_k \rangle \ge f(y_k + t_k v) - f(y_k)$. Then $c_k \to x$, and $\lVert \xi_k \rVert \le L$ for large $k$ by part 6 of @prop:vrnl-limiting-subgradients. A subsequence has $\xi_k \to \xi$, and $\xi \in \partial_L f(x)$ by part 2 of that proposition, as $f$ is continuous. So $\langle v, \xi \rangle \ge f^\circ(x; v)$. This shows that $\partial_L f(x) \ne \varnothing$ and gives the formula for $v \ne 0$. For $v = 0$ both sides are $0$.

Last, $K = \operatorname{conv} \partial_L f(x)$ is compact. By @thm:cvxs-caratheodory it is the image of the compact set $\Delta_n \times \partial_L f(x)^{n+1}$ under a continuous map, where $\Delta_n$ is the set of weights $\lambda \in \mathbb{R}^{n+1}_+$ with sum $1$. Also $K \subseteq \partial_C f(x)$, as $\partial_C f(x)$ is convex. Let $\xi \in \partial_C f(x) \setminus K$. By @thm:cvxs-separation some $a$ has $\langle a, \xi \rangle > \max_K \langle a, \cdot \rangle = f^\circ(x; a)$. This contradicts $\xi \in \partial_C f(x)$. So $\partial_C f(x) = K$.
:::

For the opening function $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$, @sec:vrnl-opening found $\partial_L f(0) = [-1, 1] \times \{ -1, 1 \}$. Its convex hull is $[-1, 1]^2 = \partial_C f(0)$, and the maximum of $\xi_1 v_1 + \xi_2 v_2$ over $\partial_L f(0)$ is $\lvert v_1 \rvert + \lvert v_2 \rvert = f^\circ(0; v)$. The hull loses the information that $\xi_2 = \pm 1$, and with it the fact that $0$ is not a local minimizer. Without the Lipschitz property the theorem fails: for $f = -\sqrt{\lvert \cdot \rvert}$ we have $\partial_L f(0) = \varnothing$.

::: check chk:vrnl-extremal
1. Let $A = \{ x \in \mathbb{R}^2 : x_2 \le 0 \}$ and $B = \{ x : x_2 \ge x_1^2 \}$. Show that $0$ is a locally extremal point of $\{ A, B \}$, and find the vector $v$ of @thm:vrnl-extremal.
2. Let $f = \iota_{[0, \infty)}$ and $g(x) = \lvert x \rvert$ on $\mathbb{R}$. Compute both sides of @thm:vrnl-sum-rule at $0$.
3. Why does $\varphi_k$ in the proof of @thm:vrnl-extremal contain the terms $\lVert a - x \rVert^2 + \lVert b - x \rVert^2$?
:::
