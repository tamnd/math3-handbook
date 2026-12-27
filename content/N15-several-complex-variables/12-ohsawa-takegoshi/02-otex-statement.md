---
title: Green's function and the statement
---

The constant of the theorem comes from the range $D$ of the last coordinate. It is a number that measures how fast a negative subharmonic function on $D$ can go to $-\infty$ at one point.

## Green's function of a plane domain

Let $D \subset \mathbb{C}$ be a bounded domain and $a \in D$. Let $\mathcal{G}_a$ be the set of all subharmonic functions $v \le 0$ on $D$ for which $v(z) - \log \lvert z - a \rvert$ is bounded above for $z \ne a$ near $a$. We put
$$ G_D(z, a) = \sup \{ v(z) : v \in \mathcal{G}_a \} , \qquad z \in D . $$ {#eq:otex-green}
This is *Green's function* of $D$ with the pole $a$, with the sign that makes it negative.

::: proposition prop:otex-green (Green's function) {lean="none: not in Mathlib"}
Let $R = \sup_{z \in D} \lvert z - a \rvert$, let $r > 0$ with $D(a, r) \subseteq D$, and write $G = G_D(\cdot, a)$.

1. $\log \frac{\lvert z - a \rvert}{R} \le G(z)$ on $D$, and $G(z) \le \log \frac{\lvert z - a \rvert}{r}$ on $D(a, r)$.
2. $G \in \mathcal{G}_a$. Further, $G$ is harmonic on $D \setminus \{a\}$ and $G < 0$ on $D$.
3. The function $H(z) = G(z) - \log \lvert z - a \rvert$ on $D \setminus \{a\}$ extends to a harmonic function on $D$, and $\frac1R \le e^{H(a)} \le \frac1r$.
:::

::: proof
We may take $a = 0$.

*Part 1.* The function $\log(\lvert z \rvert / R)$ is in $\mathcal{G}_0$, so it is at most $G$. Let $v \in \mathcal{G}_0$, $0 < s < r$ and $0 < \varepsilon < 1$. On the set $0 < \lvert z \rvert < s$ we look at the subharmonic function
$$ v(z) - (1 - \varepsilon) \log \frac{\lvert z \rvert}{s} . $$
Its upper limit is at most 0 at each point of the circle $\lvert z \rvert = s$, and it tends to $-\infty$ at 0. By part 1 of @prop:plsh-subharmonic it is at most 0. Let $\varepsilon \to 0$ and $s \to r$. So $v(z) \le \log(\lvert z \rvert / r)$ for $0 < \lvert z \rvert < r$. The means of $v$ over small circles around 0 then tend to $-\infty$, so $v(0) = -\infty$ too.

*Part 2, a replacement.* Let $\overline{D}(b, \rho) \subset D \setminus \{0\}$, and let $-M$ be the minimum of $\log(\lvert z \rvert / R)$ on this disc. Take $v \in \mathcal{G}_0$ with $v \ge \log(\lvert z \rvert / R)$. By @eq:plsh-regular there are continuous functions $g_k$ on the circle $\lvert z - b \rvert = \rho$ that decrease to $v$. By their formula $-M \le g_k \le 0$. By @thm:harm-dirichlet-disc there are continuous $h_k$ on $\overline{D}(b, \rho)$, harmonic inside and equal to $g_k$ on the circle. By the maximum principle they decrease and lie between $-M$ and 0. Harnack's principle @thm:harm-harnack-principle for $-h_k$ says that $h = \lim h_k$ is harmonic on $D(b, \rho)$. Let $v^* = h$ on $D(b, \rho)$ and $v^* = v$ on the rest of $D$.

By part 2 of @prop:plsh-subharmonic $v \le h_k$, so $v \le v^* \le 0$. At a point $p$ of the circle the upper limit of $h$ is at most $g_k(p)$ for each $k$, so $v^*$ is upper semicontinuous. For small circles around $p$ we have $v^*(p) = v(p) \le M_v(p, \cdot) \le M_{v^*}(p, \cdot)$. So $v^* \in \mathcal{G}_0$.

*Part 2, conclusion.* The supremum in @eq:otex-green does not change if we take only the functions $v^*$, since $\max(v, \log(\lvert z \rvert/R)) \in \mathcal{G}_0$ for $v \in \mathcal{G}_0$. On $D(b, \rho)$ the functions $-v^*$ are harmonic with values in $[0, M]$. By Harnack's inequality @thm:harm-harnack
$$ \lvert v^*(z) - v^*(b) \rvert \le \frac{2s}{\rho - s} \, M \qquad \text{for } \lvert z - b \rvert \le s < \rho . $$
The supremum $G$ satisfies the same inequality, so $G$ is continuous at $b$. As $b$ was arbitrary, $G$ is continuous on $D \setminus \{0\}$, and it is subharmonic there by part 2 of @prop:plsh-calculus. By part 1 $G(0) = -\infty$ and $G(z) \to -\infty$ for $z \to 0$. So $G$ is subharmonic on $D$, and $G \in \mathcal{G}_0$. Now $G^* \in \mathcal{G}_0$ gives $G^* \le G \le G^*$. Hence $G$ is harmonic on $D(b, \rho)$. If $G$ took the value 0, it would be constant on $D$ by the maximum principle, against $G(0) = -\infty$.

*Part 3.* By part 1 $-\log R \le H \le - \log r$ on the punctured disc of radius $r$. Let $0 < s < r$, and let $w$ be the continuous function on $\overline{D}(0, s)$ that is harmonic inside and equal to $H$ on the circle. For $\varepsilon > 0$ the harmonic functions $\pm (H - w) + \varepsilon \log(\lvert z \rvert / s)$ on $0 < \lvert z \rvert < s$ have upper limits at most 0 at all boundary points. So they are at most 0, and $\varepsilon \to 0$ gives $H = w$. The bounds hold at 0 by continuity.
:::

::: definition def:otex-capacity (Capacity with respect to a point) {lean="none: not in Mathlib"}
The logarithmic **capacity with respect to a point** $a$ of a bounded domain $D \subset \mathbb{C}$ is the number
$$ c_D(a) = \exp \lim_{z \to a} \bigl( G_D(z, a) - \log \lvert z - a \rvert \bigr) > 0 . $$ {#eq:otex-capacity}
:::

A small $D$ has a large $c_D$: if $D_1 \subseteq D$, then $G_D \le G_{D_1}$ on $D_1$, so $c_D(a) \le c_{D_1}(a)$. The number does not change under translations.

::: example ex:otex-disc (Discs)
For $D = D(a, R)$ we may take $r = R$ in part 1. So $G_D(z, a) = \log(\lvert z - a \rvert / R)$ and $c_D(a) = 1/R$.

Let $D = \Delta$ and $a \in \Delta$. Put $T(z) = (z - a)/(1 - \bar a z)$, a biholomorphic map of $\Delta$ onto itself with $T(a) = 0$. The map $v \mapsto v \circ T$ sends $\mathcal{G}_0$ onto $\mathcal{G}_a$, because $\lvert T(z) \rvert / \lvert z - a \rvert$ is bounded above and below near $a$. So
$$ G_\Delta(z, a) = \log \Bigl\lvert \frac{z - a}{1 - \bar a z} \Bigr\rvert , \qquad c_\Delta(a) = \frac{1}{1 - \lvert a \rvert^2} . $$ {#eq:otex-disc-capacity}
:::

In @fig:otex-green we see level lines of $G$ on an annulus. Near the pole they are almost circles, and far away they follow the boundary.

::: figure fig:otex-green {fig=n15-otex-green width=0.6}
Level lines of Green's function on the annulus with the radii 0.1 and 1, with the pole on the positive real axis at the distance 0.316 from the center. The values are $-2, -1, -0.5, -0.2, -0.1$ (solid) and $-0.03$ (dashed).
:::

The values of $G$ need not tend to 0 at each boundary point. If we take the point $\frac12$ out of $\Delta$, then $G_D(z, 0)$ is still $\log \lvert z \rvert$, as the check below asks. We shall not use boundary values.

## The theorem

We write $z = (z', z_n)$ with $z' \in \mathbb{C}^{n-1}$. On the hyperplane $\{ z_n = 0 \}$ we use the Lebesgue measure of $\mathbb{C}^{n-1}$. For $n = 1$ this space is one point with the measure 1.

::: theorem thm:otex-extension (Ohsawa-Takegoshi theorem) {lean="none: not in Mathlib"}
Let $n \ge 1$, let $D \subset \mathbb{C}$ be a bounded domain with $0 \in D$, and let $\Omega \subseteq \mathbb{C}^{n-1} \times D$ be pseudoconvex. Let $\varphi \in \operatorname{PSH}(\Omega)$, and let $f$ be holomorphic on $\Omega' = \{ z' \in \mathbb{C}^{n-1} : (z', 0) \in \Omega \}$ with
$$ I = \int_{\Omega'} \lvert f(z') \rvert^2 e^{-\varphi(z', 0)} \, d\lambda(z') < \infty . $$
Then there is $F \in \mathcal{O}(\Omega)$ with $F(z', 0) = f(z')$ for all $z' \in \Omega'$ and
$$ \int_\Omega \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le \frac{\pi}{c_D(0)^2} \int_{\Omega'} \lvert f(z') \rvert^2 e^{-\varphi(z', 0)} \, d\lambda(z') . $$ {#eq:otex-extension}
:::

This is the **Ohsawa-Takegoshi theorem** [@ohsawatakegoshi1987] with the constant of Błocki [@blocki2013]. The original constant was larger. Four remarks explain the statement.

1. The constant depends on $D$ only. It does not depend on $n$, on $\varphi$ or on the shape of $\Omega$. For the disc $D = D(0, R)$ it is $\pi R^2$, and this is the best number, by the example of Section 12.1.
2. The set $\Omega$ can be unbounded in the directions of $z'$, and $\Omega$ and $\Omega'$ need not be connected. If $\Omega'$ is empty, then $F = 0$ is an extension.
3. We put $e^{-\varphi} = \infty$ where $\varphi = -\infty$, and $0 \cdot \infty = 0$. If $\varphi = -\infty$ on a component of $\Omega'$, then $I < \infty$ forces $f = 0$ there. If $\varphi = -\infty$ on a component of $\Omega$, then @eq:otex-extension forces $F = 0$ on it.
4. The case $I = \infty$ is left out, because every extension would satisfy the inequality. For $n \ge 2$ there is one by @thm:lvpb-hyperplane.

::: example ex:otex-ball (From a disc to a ball)
Let $\Omega = B_2$ be the unit ball in $\mathbb{C}^2$ with coordinates $(z, w)$, let $\varphi = 0$ and $f = 1$ on the slice $w = 0$, which is the disc $\Delta$. Here $D = \Delta$, and the theorem promises an extension with the square norm at most $\pi \cdot \pi = \pi^2$.

We can find the best one. Let $F$ be any extension in $A^2(B_2)$. Its mean over the rotations $w \mapsto e^{i\theta} w$ is again an extension, and by the Cauchy-Schwarz inequality its norm is not larger. This mean does not change if we rotate $w$, so its power series contains no power of $w$. Hence it is $F(z, 0) = 1$. The best extension is the constant 1 with the square norm $\lambda(B_2) = \frac{\pi^2}{2}$. The ball is thinner than $\Delta \times \Delta$ away from the slice, and this is the factor $\frac12$.
:::

::: check chk:otex-statement
1. What does @thm:otex-extension say for $n = 1$, $\varphi = 0$ and $f = 1$?
2. Let $D = \Delta \setminus \{ \frac12 \}$ and $v \in \mathcal{G}_0$ on $D$. Show that $v(z) \le \log \lvert z \rvert$, with the function $v(z) + \varepsilon \log \frac{\lvert z - 1/2 \rvert}{2} - (1 - \varepsilon) \log \lvert z \rvert$.
3. Let $\Omega \subseteq \mathbb{C}^{n-1} \times D(0, R)$, and suppose that some $F$ satisfies @eq:otex-extension. Is $F$ the only such function?
:::
