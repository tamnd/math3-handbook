---
title: The Bergman metric
---

By @thm:berg-transform a biholomorphic map $F \colon \Omega \to \Omega'$ changes the function $k_\Omega(z) = K_\Omega(z, z)$ only by a factor:
$$ \log k_\Omega = \log k_{\Omega'} \circ F + \log \lvert \det F' \rvert^2 . $$ {#eq:berg-log}
The last term is locally the real part of a holomorphic function. So all its derivatives $\partial^2 / \partial z_j \partial \bar z_k$ are 0, and the mixed second derivatives of $\log k_\Omega$ change under $F$ only by the chain rule, like a metric.

::: definition def:berg-metric (Bergman metric) {lean="none: not in Mathlib"}
Let $\Omega \subset \mathbb{C}^n$ be a nonempty bounded open set. The **Bergman metric** of $\Omega$ is given by the matrix and the length
$$ g_{j\bar k}(z) = \frac{\partial^2 \log k_\Omega}{\partial z_j \, \partial \bar z_k}(z) , \qquad \lvert v \rvert_z = \Bigl( \sum_{j,k=1}^n g_{j\bar k}(z) \, v_j \bar v_k \Bigr)^{1/2} \quad (v \in \mathbb{C}^n) . $$ {#eq:berg-metric}
:::

So $\lvert v \rvert_z^2$ is the Levi form of $\log k_\Omega$ at $z$. Since $\Omega$ is bounded, $k_\Omega > 0$. A Hermitian metric whose matrix is locally $\partial_j \bar\partial_k u$ for a real function $u$ is called a Kähler metric, and so the Bergman metric is one.

::: theorem thm:berg-metric (Positive and invariant) {lean="none: not in Mathlib"}
Let $\Omega, \Omega' \subset \mathbb{C}^n$ be bounded, open and not empty.

1. For $z \in \Omega$ and $v \in \mathbb{C}^n$
$$ \lvert v \rvert_z^2 = \frac{1}{k_\Omega(z)} \, \max \Bigl\{ \Bigl\lvert \sum_{j=1}^n v_j \frac{\partial f}{\partial z_j}(z) \Bigr\rvert^2 : f \in A^2(\Omega), \ f(z) = 0, \ \lVert f \rVert \le 1 \Bigr\} , $$ {#eq:berg-metric-max}
and this is positive for $v \ne 0$.
2. If $F \colon \Omega \to \Omega'$ is biholomorphic, then $\lvert F'(z) v \rvert_{F(z)} = \lvert v \rvert_z$ for all $z \in \Omega$ and $v \in \mathbb{C}^n$.
3. The function $G_\Omega = \det(g_{j\bar k}) / k_\Omega$ satisfies $G_\Omega = G_{\Omega'} \circ F$ for such $F$.
:::

::: proof
*Part 1.* Write $\partial_v f = \sum_j v_j \partial f / \partial z_j$. By @prop:hsev-estimates and @eq:berg-compact the functional $f \mapsto \partial_v f(z)$ is bounded on $A^2(\Omega)$. So there is $D_v \in A^2(\Omega)$ with
$$ \partial_v f(z) = (D_v, f) \qquad \text{for all } f \in A^2(\Omega) . $$ {#eq:berg-derivative}
With $f = K_w$ and the conjugate we get $D_v(w) = (K_w, D_v) = \overline{\partial_v K_w(z)}$. Since $\overline{K_\Omega(z, w)} = K_\Omega(w, z)$, this is
$$ D_v(w) = \sum_k \bar v_k \frac{\partial K_\Omega(w, z)}{\partial \bar z_k} . $$ {#eq:berg-dv}
The kernel is holomorphic in the first and antiholomorphic in the second variable. So @eq:berg-dv at $w = z$, and its derivative in $w$, give
$$ (K_z, D_v) = \sum_k \bar v_k \frac{\partial k_\Omega}{\partial \bar z_k}(z) , \qquad \lVert D_v \rVert^2 = \partial_v D_v(z) = \sum_{j,k} v_j \bar v_k \frac{\partial^2 k_\Omega}{\partial z_j \partial \bar z_k}(z) . $$
The Levi form of a logarithm is $\sum v_j \bar v_k \bigl( \frac{\partial_j \bar\partial_k k_\Omega}{k_\Omega} - \frac{\partial_j k_\Omega \, \bar\partial_k k_\Omega}{k_\Omega^2} \bigr)$. With $k_\Omega(z) = \lVert K_z \rVert^2$ we obtain
$$ \lvert v \rvert_z^2 = \frac{1}{\lVert K_z \rVert^2} \Bigl( \lVert D_v \rVert^2 - \frac{\lvert (K_z, D_v) \rvert^2}{\lVert K_z \rVert^2} \Bigr) = \frac{\lVert D_v^\perp \rVert^2}{\lVert K_z \rVert^2} , $$ {#eq:berg-perp}
where $D_v^\perp$ is the part of $D_v$ orthogonal to $K_z$. The condition $f(z) = 0$ says that $f$ is orthogonal to $K_z$. For such $f$ we have $\partial_v f(z) = (D_v^\perp, f)$, and the largest absolute value for $\lVert f \rVert \le 1$ is $\lVert D_v^\perp \rVert$.

For $v \ne 0$ the polynomial $f(\zeta) = \sum_j \bar v_j (\zeta_j - z_j)$ lies in $A^2(\Omega)$. It has $f(z) = 0$ and $\partial_v f(z) = \lvert v \rvert^2 > 0$. So the maximum is positive.

*Part 2.* Locally $\log \lvert \det F' \rvert^2 = 2 \operatorname{Re} h$ with $h$ holomorphic, so its Levi form is 0. Apply @eq:plsh-levi-map to @eq:berg-log.

*Part 3.* In matrices part 2 says $g_\Omega = {}^t F' \, (g_{\Omega'} \circ F) \, \overline{F'}$. So $\det g_\Omega = \lvert \det F' \rvert^2 \det g_{\Omega'} \circ F$. The function $k_\Omega$ has the same factor.
:::

::: example ex:berg-metric-ball (Ball and polydisc)
On $B_n$ we have $\log k = \text{const} - (n+1) \log(1 - \lvert z \rvert^2)$, and @eq:plsh-ball gives
$$ \lvert v \rvert_z^2 = (n+1) \Bigl( \frac{\lvert v \rvert^2}{1 - \lvert z \rvert^2} + \frac{\lvert \langle v, z \rangle \rvert^2}{(1 - \lvert z \rvert^2)^2} \Bigr) . $$ {#eq:berg-metric-ball}
The ball with this metric, up to a constant factor, is called complex hyperbolic space. On $\Delta^n$ we get $\lvert v \rvert_z^2 = \sum_j \frac{2 \lvert v_j \rvert^2}{(1 - \lvert z_j \rvert^2)^2}$.

For $z \ne 0$ one eigenvalue of the matrix in @eq:berg-metric-ball is $(n+1) (1 - \lvert z \rvert^2)^{-2}$, for $v$ in the direction of $z$, and the other $n - 1$ are $(n+1) (1 - \lvert z \rvert^2)^{-1}$. So the determinant is $(n+1)^n (1 - \lvert z \rvert^2)^{-n-1}$, also for $z = 0$. This has the same power of $1 - \lvert z \rvert^2$ as $k$, and $G_{B_n}$ is a constant. In the same way $G_{\Delta^n}$ is a constant:
$$ G_{B_n} = \frac{(n+1)^n \, \pi^n}{n!} , \qquad G_{\Delta^n} = 2^n \pi^n . $$ {#eq:berg-invariant}
For $n = 2$ they are $\frac92 \pi^2 = 44.4$ and $4 \pi^2 = 39.5$.
:::

This gives a second proof of @thm:hsev-poincare: for $n \ge 2$ the ball and the polydisc are not biholomorphic. By part 3 it is enough that the two numbers differ. The mean of the numbers $1, \ldots, n$ is $\frac{n+1}{2}$. They are not all equal, so their geometric mean is smaller: $n! < \bigl( \frac{n+1}{2} \bigr)^n$. Hence $G_{B_n} > G_{\Delta^n}$.

@fig:berg-metric shows the metric of the disc, $\lvert v \rvert_z = \sqrt2 \, \lvert v \rvert / (1 - \lvert z \rvert^2)$.

::: figure fig:berg-metric {fig=n15-berg-metric width=0.55}
Circles of the same radius $\frac{\log 2}{\sqrt 2} = 0.490$ in the Bergman metric of the disc, with their centers. The circle around $0$ has the Euclidean radius $\frac13$.
:::

## Distance and completeness

Let $\Omega$ be a bounded domain. The length of a piecewise $C^1$ curve $\gamma \colon [0, 1] \to \Omega$ is $\int_0^1 \lvert \gamma'(t) \rvert_{\gamma(t)} \, dt$. The distance $d_\Omega(z, w)$ is the infimum of the lengths of all such curves from $z$ to $w$. On a compact set $Q \subset \Omega$ the function $\lvert v \rvert_z$ for $\lvert v \rvert = 1$ has a positive minimum and a finite maximum. So there are $c, C > 0$ with
$$ c \, \lvert v \rvert \le \lvert v \rvert_z \le C \, \lvert v \rvert \qquad \text{for } z \in Q , \ v \in \mathbb{C}^n . $$ {#eq:berg-comparable}
Let the closed Euclidean ball $Q$ of radius $r$ around $a$ lie in $\Omega$. A curve from $a$ to $z$ stays in $Q$ or has a part of Euclidean length $r$ in $Q$. So $d_\Omega(a, z) \ge c \min(\lvert z - a \rvert, r)$, and $d_\Omega(a, z) \le C \lvert z - a \rvert$ for $z \in Q$. Hence $d_\Omega$ is a distance, and it has the same convergent sequences in $\Omega$ as the Euclidean distance. We call the metric complete if each Cauchy sequence for $d_\Omega$ converges to a point of $\Omega$.

::: lemma lem:berg-line (The map to unit vectors) {lean="none: not in Mathlib"}
Let $\Omega$ be a bounded domain and $e_z = K_z / \lVert K_z \rVert$. For $z, w \in \Omega$ there is a number $c$ with $\lvert c \rvert = 1$ and $\lVert e_z - c \, e_w \rVert \le d_\Omega(z, w)$.
:::

::: proof
Let $\gamma$ be a $C^1$ curve in $\Omega$ from $z$ to $w$, and $y(t) = K_{\gamma(t)}$. Let $D_{v}$ at the point $\gamma(t)$ be the vector of @eq:berg-derivative. For $f \in A^2(\Omega)$ with $\lVert f \rVert \le 1$ we have
$$ (y(t), f) = f(\gamma(t)) , \qquad (D_{\gamma'(t)}, f) = \sum_j \gamma_j'(t) \frac{\partial f}{\partial z_j}(\gamma(t)) = \frac{d}{dt} f(\gamma(t)) . $$
By @prop:hsev-estimates and @eq:berg-compact the first and second derivatives of all these $f$ have a common bound near the curve. So $\frac{d}{dt} f(\gamma(t))$ is continuous in $t$, uniformly in $f$. Hence $y$ is a $C^1$ curve in $A^2(\Omega)$ with $y'(t) = D_{\gamma'(t)}$.

Let $e(t) = y(t) / \lVert y(t) \rVert$. The derivative of $\lVert e \rVert^2 = 1$ gives $(e, e') = i \kappa(t)$ with a real continuous function $\kappa$. Put $x(t) = \exp\bigl( -i \int_0^t \kappa \bigr) e(t)$. Then $x'$ is, up to a factor of modulus 1, the vector $e' - i \kappa e$. This is the part of $e'$ orthogonal to $e$, so it is $D_{\gamma'}^\perp / \lVert y \rVert$. By @eq:berg-perp $\lVert x'(t) \rVert = \lvert \gamma'(t) \rvert_{\gamma(t)}$. So $\lVert x(1) - x(0) \rVert$ is at most the length of $\gamma$. For a piecewise $C^1$ curve join the parts of $x$, each with a constant factor of modulus 1. Here $x(0) = e_z$, and $x(1) = c' e_w$ with $\lvert c' \rvert = 1$. So the distance of $e_z$ from the compact set $\{ c \, e_w : \lvert c \rvert = 1 \}$ is at most the length of each curve, hence at most $d_\Omega(z, w)$. Some $c$ attains it.
:::

::: proposition prop:berg-complete (A criterion for completeness) {lean="none: not in Mathlib"}
Let $\Omega \subset \mathbb{C}^n$ be a bounded domain such that for each $f \in A^2(\Omega)$
$$ \frac{\lvert f(z) \rvert^2}{K_\Omega(z, z)} \to 0 \qquad \text{as } z \to \partial\Omega . $$ {#eq:berg-criterion}
Then the Bergman metric of $\Omega$ is complete. The condition holds if $K_\Omega(z, z) \to \infty$ as $z \to \partial\Omega$ and the bounded functions in $A^2(\Omega)$ are dense in $A^2(\Omega)$.
:::

::: proof
Let $(z_\nu)$ be a Cauchy sequence for $d_\Omega$ that does not converge in $\Omega$. A Cauchy sequence with a convergent subsequence converges, so no subsequence converges in $\Omega$. Since $\overline\Omega$ is compact, $z_\nu \to \partial\Omega$. We pass to a subsequence with $d_\Omega(z_\nu, z_{\nu+1}) \le 2^{-\nu}$. By @lem:berg-line we can choose one after the other numbers $c_\nu$ of modulus 1 such that $x_\nu = c_\nu e_{z_\nu}$ satisfies $\lVert x_\nu - x_{\nu+1} \rVert \le 2^{-\nu}$. So $(x_\nu)$ converges in $A^2(\Omega)$ to a unit vector $e$. For each $f \in A^2(\Omega)$
$$ \frac{\lvert f(z_\nu) \rvert^2}{K_\Omega(z_\nu, z_\nu)} = \lvert (e_{z_\nu}, f) \rvert^2 = \lvert (x_\nu, f) \rvert^2 \to \lvert (e, f) \rvert^2 . $$
By hypothesis the limit is 0 for each $f$. But for $f = e$ it is 1.

For the last sentence let $f \in A^2(\Omega)$ and $\varepsilon > 0$. Choose a bounded $h \in A^2(\Omega)$ with $\lVert f - h \rVert \le \varepsilon$. Then $\lvert f(z) \rvert \le \varepsilon \sqrt{K_\Omega(z, z)} + \sup \lvert h \rvert$. Divide by $\sqrt{K_\Omega(z, z)}$, and let $z \to \partial\Omega$.
:::

On the ball, the polydisc, the ellipsoid $E$ and the annulus $A$ of Section 11.3 the kernel tends to infinity at the boundary. For $A$ this is seen in @eq:berg-annulus. With $t = \lvert z \rvert^2$ all terms are positive, and one of the two series diverges at $t = 1$ and the other at $t = r^2$. The finite sums of the monomials in $A^2(\Omega)$ are bounded and dense. So the metrics of these four domains are complete.

The disc without its center has the kernel of $\Delta$, so it also has the metric of $\Delta$. The points $\frac1\nu$ with $\nu \ge 2$ are a Cauchy sequence without a limit in this domain, and the metric is not complete. Here $K(z, z) \to \frac1\pi$ at the boundary point $0$.

::: check chk:berg-metric
1. Compute the distance from $0$ to $\frac12$ in the Bergman metric of $\Delta$. You may use that the segment is the shortest curve.
2. On $B_2$ at the point $(\frac12, 0)$, compute $\lvert v \rvert_z^2$ for $v = (1, 0)$ and for $v = (0, 1)$.
3. Which function $f$ shows that @eq:berg-criterion fails for the disc without its center?
:::
