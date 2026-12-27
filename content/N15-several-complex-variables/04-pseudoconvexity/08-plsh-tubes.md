---
title: Tubes and Hartogs domains
---

For two families of sets in $\mathbb{C}^n$ pseudoconvexity becomes a condition in $\mathbb{R}^n$ or in a space with one dimension less.

::: definition def:plsh-tube (Tube domain) {lean="none: not in Mathlib"}
Let $\omega \subseteq \mathbb{R}^n$ be open. The **tube domain** over $\omega$ is
$$ T_\omega = \{ z \in \mathbb{C}^n : \operatorname{Re} z \in \omega \} , \qquad \operatorname{Re} z = (\operatorname{Re} z_1, \ldots, \operatorname{Re} z_n) . $$ {#eq:plsh-tube}
:::

::: theorem thm:plsh-tube (Pseudoconvex tubes) {lean="none: not in Mathlib"}
Let $\omega \subseteq \mathbb{R}^n$ be open, connected and not empty. These statements are equivalent.

1. $\omega$ is convex.
2. $T_\omega$ is a domain of holomorphy.
3. $T_\omega$ is pseudoconvex.
:::

::: proof
If $\omega$ is convex, then $T_\omega$ is convex, and (2) follows from part 1 of @prop:dhol-operations. By @thm:plsh-holomorphy (2) implies (3).

**(3) implies (1).** Let $\omega \ne \mathbb{R}^n$. The complement of $T_\omega$ is the set of all $z$ with $\operatorname{Re} z \notin \omega$. So $d_{T_\omega}(z)$ is the distance $d_\omega(\operatorname{Re} z)$ from $\operatorname{Re} z$ to $\mathbb{R}^n \setminus \omega$. Let $u = -\log d_\omega$ on $\omega$.

*The function $u$ is convex on each segment in $\omega$.* Let $x, y \in \omega$ be the ends of a segment in $\omega$. By @thm:plsh-pseudoconvex the function $v(\sigma + i\tau) = u(x + \sigma (y - x))$ is subharmonic near the strip $0 \le \sigma \le 1$, and it is continuous. Let $\ell$ be the affine function of $\sigma$ with $\ell = v$ at $\sigma = 0$ and $\sigma = 1$. If $v > \ell$ somewhere, then $v - \ell$ has a positive maximum in the strip, at a point with $0 < \sigma < 1$. By the maximum principle $v - \ell$ is constant for $0 < \sigma < 1$. This is false, since it tends to 0 at the ends. So $v \le \ell$. We can do this for each part of the segment.

*Each segment with ends in $\omega$ lies in $\omega$.* Let $S$ be the set of all $(x, y) \in \omega \times \omega$ whose segment lies in $\omega$. It contains the pairs $(x, x)$. It is open, because a segment is compact. Let $(x_k, y_k) \in S$ tend to $(x, y) \in \omega \times \omega$. By the first part $u \le \max(u(x_k), u(y_k))$ on the segment from $x_k$ to $y_k$, and these numbers are at most some $M$. So all points of these segments have distance at least $e^{-M}$ to $\mathbb{R}^n \setminus \omega$. This goes over to the limit, and so $(x, y) \in S$. Hence $S$ is open and closed in the connected set $\omega \times \omega$, and $S = \omega \times \omega$.
:::

The second step is necessary. A function on $\omega$ can be convex on each segment in $\omega$ although $\omega$ is not convex.

::: example ex:plsh-annulus-tube (The tube over an annulus)
Let $\omega = \{ x \in \mathbb{R}^2 : 1 < \lvert x \rvert < 2 \}$. The tube $T_\omega$ is not pseudoconvex. We can see this with the discs
$$ \varphi_t(\zeta) = \Bigl( \frac32 - t^2 - t^2 \zeta^2 , \ \frac32 t \zeta \Bigr) , \qquad 0 \le t \le 1 . $$ {#eq:plsh-tube-discs}
For $\zeta = e^{i\theta}$ and $c = t \cos\theta$ the real part is $x = (\frac32 - 2c^2, \frac32 c)$, with
$$ \lvert x \rvert^2 = \frac94 - \frac{15}{4} c^2 + 4 c^4 , \qquad 0 \le c^2 \le 1 . $$
This lies between $\frac{351}{256} \approx 1.371$ (at $c^2 = \frac{15}{32}$) and $\frac52$ (at $c^2 = 1$). So all boundary circles lie in $T_\omega$, on the tube over an arc of a parabola. The disc $\varphi_0$ is the point $(\frac32, 0) \in T_\omega$. But the center $\varphi_1(0) = (\frac12, 0)$ is not in $T_\omega$, as we see in @fig:plsh-tube.
:::

::: figure fig:plsh-tube {fig=n15-plsh-tube width=0.65}
The annulus $\omega$ in the plane of the real parts. The curve is the image of the boundary circle of $\varphi_1$, an arc of a parabola. The shaded region is the image of the disc $\varphi_1$. The centers of the discs move from $(\frac32, 0)$ to $(\frac12, 0)$ and leave $\omega$.
:::

## Hartogs domains

::: definition def:plsh-hartogs-domain (Hartogs domain of a function) {lean="none: not in Mathlib"}
Let $G \subseteq \mathbb{C}^n$ be open and $v \colon G \to [-\infty, \infty)$ upper semicontinuous. The **Hartogs domain of the function** $v$ is
$$ G_v = \{ (z, w) \in G \times \mathbb{C} : \lvert w \rvert < e^{-v(z)} \} , \qquad e^{\infty} = \infty . $$ {#eq:plsh-hartogs-domain}
:::

The set $G_v$ is open, since $v$ is upper semicontinuous. Over each $z \in G$ it has a disc with center 0, or a whole plane where $v = -\infty$.

::: proposition prop:plsh-hartogs-domain (Pseudoconvex Hartogs domains) {lean="none: not in Mathlib"}
The set $G_v$ is pseudoconvex if and only if $G$ is pseudoconvex and $v \in \operatorname{PSH}(G)$.
:::

::: proof
**From $G$ and $v$ to $G_v$.** If $p$ is an exhaustion function of $G$ as in @def:plsh-pseudoconvex, then $p(z) + \lvert w \rvert^2$ is one for $G \times \mathbb{C}$. The function $v(z) + \log \lvert w \rvert$ is plurisubharmonic on $G \times \mathbb{C}$, and it is negative exactly on $G_v$. Use part 5 of @prop:plsh-operations.

**From $G_v$ to $G$ and $v$.** The set $G$ is the preimage of $G_v$ under the holomorphic map $z \mapsto (z, 0)$ on $\mathbb{C}^n$. By part 4 of @prop:plsh-operations it is pseudoconvex. Let $a \in G$ and $b \in \mathbb{C}^n$ with $a + \zeta b \in G$ for $\lvert \zeta \rvert \le 1$. By @eq:plsh-regular there are continuous functions $h_k$ on the circle that decrease to $v(a + e^{i\theta} b)$. By @cor:sw-trigonometric there is a real trigonometric polynomial $g_k$ with $h_k < g_k < h_k + \frac1k$. Let $g_k(\theta) = \operatorname{Re} f(e^{i\theta})$ with a polynomial $f$ and $f(0) \in \mathbb{R}$, as in the proof of @thm:plsh-pseudoconvex. The discs
$$ \varphi_t(\zeta) = (a + \zeta b , \ t \, e^{-f(\zeta)}) , \qquad 0 \le t \le 1 , $$
have their boundaries in $G_v$, because $e^{-g_k(\theta)} < e^{-v(a + e^{i\theta} b)}$, and $\varphi_0(\overline\Delta) \subset G_v$. By the continuity principle $\varphi_1(0) \in G_v$. This says $v(a) < f(0)$, and $f(0)$ is the mean of $g_k$. For $k \to \infty$ the means of $g_k$ tend to the mean of $v$ by monotone convergence. This is @eq:plsh-psh-mean.
:::

So each upper semicontinuous function has a set $G_v$ that is pseudoconvex exactly if the function is plurisubharmonic (for pseudoconvex $G$). For example, the ball $B_2$ is $G_v$ for $G = \Delta$ and $v(z) = -\frac12 \log(1 - \lvert z \rvert^2)$. With exchanged coordinates the Hartogs triangle has $G = \Delta \setminus \{0\}$ and $v(w) = -\log \lvert w \rvert$, which is harmonic.

::: check chk:plsh-tubes
1. For which intervals $\omega \subset \mathbb{R}$ is $T_\omega$ pseudoconvex? Compare with the result for open sets in $\mathbb{C}$.
2. In @thm:plsh-tube leave out that $\omega$ is connected. Is a pseudoconvex tube then always convex?
3. Let $\alpha > 0$. For which $\alpha$ is $\{ (z, w) : \lvert z \rvert < 1, \ \lvert w \rvert < \lvert z \rvert^{\alpha} \} \cup \{ (0, w) : \lvert w \rvert < 1 \}$ open? Is $\{ (z, w) : 0 < \lvert z \rvert < 1, \ \lvert w \rvert < \lvert z \rvert^{\alpha} \}$ pseudoconvex?
:::
