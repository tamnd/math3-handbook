---
title: Solutions
---

## Check yourself

::: answer chk:dhol-opening
1. For $(1, \frac12)$ take $\frac{1}{1 - z}$, and for $(i, -1)$ take $\frac{1}{1 + w}$. Both are holomorphic on $\Delta^2$.
2. A line through $p$ consists of the points $p + \tau v$ with $v \ne 0$. We have $\lvert p + \tau v \rvert^2 = 1 + 2 \operatorname{Re}(\tau v_1) + \lvert \tau \rvert^2 \lvert v \rvert^2$. If $v_1 \ne 0$, this is less than 1 for some small $\tau$. If $v_1 = 0$, it is never less than 1. So the only line is $z = 1$.
3. No. For $t \to 1$ the values at $(t, 0)$ are $h(t) + h(0) = h(t)$, and they tend to $\infty$.
:::

::: answer chk:dhol-definitions
1. The branch of $\sqrt z$ on $V$ with $g(\frac12) < 0$. On the lower half of $V$ the function $f$ has the angle $\theta$ near $2\pi$, so $f(z)$ is near $-\frac{1}{\sqrt2}$ there.
2. It is an open plane set, so it is a domain of holomorphy by @prop:dhol-first. It is not connected, because the centers have the distance 3 and the sum of the radii is 2.
3. The function $\frac1w$ is holomorphic on $\Omega$ and is not bounded near $(0, 0)$.
:::

::: answer chk:dhol-hull
1. It is $\{a\}$. The functions $z_j - a_j$ are 0 at $a$, so they are 0 on the hull.
2. It is the disc $\{ (z, 0) : \lvert z \rvert \le 1 \}$. The functions $z$ and $w$ show that the hull lies in the disc, and the maximum principle for $f(\cdot, 0)$ shows that the whole disc belongs to it.
3. For $\lvert z_0 \rvert < a$ the whole disc $\{ (z_0, w) : \lvert w \rvert < 1 \}$ lies in $H$. The hull is $\{ (z_0, w) : \lvert w \rvert \le c \}$, by the maximum principle and the functions $z - z_0$ and $w$. It is compact.
:::

::: answer chk:dhol-radius
1. The polydisc with center 0 and radii $(t, 2t)$ lies in $\Delta^2$ for $2t \le 1$. So $\delta_r(0, 0) = \frac12$. For the center $(0, \frac12)$ we need $\frac12 + 2t \le 1$. So $\delta_r(0, \frac12) = \frac14$.
2. The function $h^{\lvert \nu \rvert} \partial^\nu f$ must belong to $\mathcal{O}(\Omega)$. Only then does its bound on $K$ hold at the point $a$ of the hull. For a function $h$ that is only continuous the proof says nothing about $a$.
3. No. By @cor:dhol-radius $\delta_r \ge 1$ on $\hat K_\Omega$, and for $r = (1, \ldots, 1)$ the number $\delta_r(z)$ is the distance to the complement in the norm $\max_j \lvert z_j \rvert$.
:::

::: answer chk:dhol-theorem
1. The function $f(z) = \frac{1}{1 - z}$ has the values $f(z_k) = k$.
2. In the last step there is one rational point $a$ with $D_a \subseteq C$. We need infinitely many points $z_j$ in $D_a$, so that $g$ has zeros of all orders at their limit.
3. No. On the hull $\lvert f \rvert \le \max_K \lvert f \rvert$, by the definition of the hull.
:::

::: answer chk:dhol-examples
1. Take $\Omega = \mathbb{C}^2$, $f_1 = z$ and $f_2 = zw - 1$ in @eq:dhol-by-functions.
2. The first set is one: take $f = zw - 1$ and the set where $f \ne 0$. The second set is $\mathbb{C}^2$ without a point. By @cor:hart-isolated all functions on it extend to the point, so it is not a domain of holomorphy.
3. Here $N = \Omega$. The closure of $N$ in $\mathbb{C}^2$ is the closed bidisc. It is not a subset of $\Omega$, so $N$ is not an analytic polyhedron in $\Omega$. By @ex:dhol-center it is not a domain of holomorphy either.
:::

::: answer chk:dhol-reinhardt
1. Yes. The set in the plane of the logarithms is the half plane $2s + t < 0$. The series $\sum_k (z^2 w)^k$ converges exactly for $\lvert z \rvert^2 \lvert w \rvert < 1$.
2. The separation theorem gives some real $\lambda$ and says nothing about rational numbers. We can change it because only finitely many strict inequalities must stay true.
3. The step $L \subseteq \Omega$ uses that $\Omega$ is complete. Here $0 \in L$, but $0 \notin \Omega$.
:::

::: answer chk:dhol-polynomial
1. The closed disc $\lvert z \rvert \le 2$. The bounded component $\lvert z \rvert < 1$ of the complement belongs to the hull, and the polynomial $z$ gives $\lvert z \rvert \le 2$.
2. No. Its hull is the disc $\{ (\zeta, 1) : \lvert \zeta \rvert \le 1 \}$, by the polynomials $z$ and $w - 1$ and the maximum principle.
3. $M = \{ (u, 2u) : \lvert u \rvert < \frac12 \}$. This is the part of the line $v = 2u$ in $\Delta^2$.
:::

## Exercises

::: solution exr:dhol-two-points
Let $z \in \Omega$ with $z \ne a$ and $z \ne b$. There are $i$ and $j$ with $z_i \ne a_i$ and $z_j \ne b_j$. Let
$$ f(\zeta) = \frac{\zeta_i - a_i}{z_i - a_i} \cdot \frac{\zeta_j - b_j}{z_j - b_j} . $$
Then $f(a) = f(b) = 0$ and $f(z) = 1$. So $z \notin \hat K_\Omega$, and $\hat K_\Omega = K$. For a finite set take one factor for each point. The hull of a finite set is the set itself.
:::

::: solution exr:dhol-shell
Let $f \in \mathcal{O}(\Omega)$. By part 1 of @cor:hart-isolated it has an extension $F \in \mathcal{O}(B(0, 1))$. Let $\frac12 < \lvert z \rvert \le \frac34$. By @thm:hsev-maximum for the ball of radius $\frac34$ we have $\lvert f(z) \rvert = \lvert F(z) \rvert \le \max_K \lvert f \rvert$. So these points belong to the hull. By part 2 of @prop:dhol-hull the hull lies in the closed ball of radius $\frac34$. So
$$ \hat K_\Omega = \{ z : \tfrac12 < \lvert z \rvert \le \tfrac34 \} . $$
This set is not compact. By @thm:dhol-cartan-thullen the shell is not a domain of holomorphy.
:::

::: solution exr:dhol-annulus
In $\mathbb{C}$ the hull of $C$ is the closed unit disc and the hull of $A$ is the disc $\lvert z \rvert \le 2$: the function $z$ gives one inclusion and the maximum principle the other one. In $\mathbb{C} \setminus \{0\}$ there is the function $\frac1z$ too. It gives $\lvert z \rvert \ge 1$ on both hulls. So $\hat C = C$ and $\hat A = A$ in $\mathbb{C} \setminus \{0\}$.
:::

::: solution exr:dhol-ball-log
For $\lvert z \rvert = e^s$ and $\lvert w \rvert = e^t$ the condition $e^{2s} + e^{2t} < 1$ means that $s < 0$ and $t < \psi(s) = \frac12 \log(1 - e^{2s})$. We compute
$$ \psi'(s) = - \frac{e^{2s}}{1 - e^{2s}} , \qquad \psi''(s) = - \frac{2 e^{2s}}{(1 - e^{2s})^2} < 0 . $$
So $\psi$ is concave, and the set below its graph is convex. For $s = t$ we have $2 e^{2s} = 1$, so $s = t = - \frac12 \log 2 \approx -0.347$. There the slope is $- \frac{1/2}{1/2} = -1$.
:::

::: solution exr:dhol-hull-twice
1. We have $A \subseteq \hat A$, and $\lvert f \rvert \le \sup_A \lvert f \rvert$ on $\hat A$. So $\sup_{\hat A} \lvert f \rvert = \sup_A \lvert f \rvert$ for each $f$. The conditions for the hull of $\hat A$ and for the hull of $A$ are the same.
2. A larger set gives weaker conditions, so the hulls of $K$ and of $L$ lie in the hull of $K \cup L$. Each side $S_i$ is convex and compact. By part 2 of @prop:dhol-hull its hull is $S_i$. The union of the sides is the boundary of the triangle. By the maximum principle the inside of the triangle belongs to the hull of the union. So this hull is the full triangle, and it is larger than $S_1 \cup S_2 \cup S_3$.
:::

::: solution exr:dhol-two-domains
1. Let $z \in \hat K_{\Omega_1}$ and $f \in \mathcal{O}(\Omega_2)$. The restriction of $f$ to $\Omega_1$ is holomorphic, so $\lvert f(z) \rvert \le \max_K \lvert f \rvert$.
2. By part 1 the left side lies in the right side. Let $z \in \hat K_{\Omega_2} \cap \Omega_1$ and $f \in \mathcal{O}(\Omega_1)$. There are $f_k \in \mathcal{O}(\Omega_2)$ that converge to $f$ uniformly on the compact set $K \cup \{z\} \subset \Omega_1$. In $\lvert f_k(z) \rvert \le \max_K \lvert f_k \rvert$ let $k \to \infty$. We get $\lvert f(z) \rvert \le \max_K \lvert f \rvert$.
3. Let $\Omega_1 = \mathbb{C} \setminus \{0\}$, $\Omega_2 = \mathbb{C}$ and let $K$ be the unit circle. By @exr:dhol-annulus $\hat K_{\Omega_1} = K$, and $\hat K_{\Omega_2} \cap \Omega_1$ is the closed disc without 0.
:::

::: solution exr:dhol-hyperplane
Let $K \subset \Omega$ be compact and not empty, and let $m = \min_K \lvert \ell \rvert > 0$. The function $\frac1\ell$ gives $\lvert \ell \rvert \ge m$ on $\hat K_\Omega$. So the hull lies in the set of all points of the closed convex hull of $K$ with $\lvert \ell \rvert \ge m$. This set is closed and bounded, and it lies in $\Omega$. By part 3 of @prop:dhol-hull $\hat K_\Omega$ is compact.

Suppose that $V$, $W$ and $g$ show that $\Omega$ is not the domain of existence of $f = \frac1\ell$. Take $C$ and $p$ from @lem:dhol-boundary. Then $\ell(p) = 0$, because $p \notin \Omega$. The function $g$ is bounded near $p$. But $g = \frac1\ell$ on $C$, and $\frac1\ell$ is not bounded on $C$ near its boundary point $p$. This is a contradiction.
:::

::: solution exr:dhol-real-line
Use @thm:hart-figure for $n = 2$ with $D = \mathbb{C}$, $D_0 = \mathbb{C} \setminus \mathbb{R}$, $b = 0$ and $R = \infty$. The set in the theorem is
$$ \{ (z, w) \in \mathbb{C}^2 : z \notin \mathbb{R} \text{ or } \lvert w \rvert > 0 \} = \mathbb{C}^2 \setminus L , $$
and each function on it extends to $D \times \mathbb{C} = \mathbb{C}^2$. So $\mathbb{C}^2 \setminus L$ is not a domain of holomorphy. The complement of the complex line $w = 0$ is one by @exr:dhol-hyperplane, with the function $\frac1w$. The real line is too small to stop a function.
:::

::: solution exr:dhol-increasing
1. Let $z$ and $w$ be in the union. Then both are in one $\Omega_k$, and the segment between them lies in $\Omega_k$. So the union is convex and open. Use part 1 of @prop:dhol-operations.
2. Take the two bidiscs of @ex:hart-bidiscs. Both are convex, and their union $\Omega$ is connected, since both contain 0. It is a complete Reinhardt domain. The point $(1.2, 1.2)$ is not in $\Omega$, but it is in $\hat\Omega$, because $1.2^2 = 1.44 < 2$. So $\Omega$ is not logarithmically convex. By @thm:dhol-reinhardt it is not a domain of holomorphy.
:::

::: solution exr:dhol-preimage
1. The first set is $f^{-1}(D)$ for the half plane $D = \{ \operatorname{Re} \zeta > 0 \}$, and this open plane set is a domain of holomorphy. By @prop:dhol-first the product $\Omega \times \mathbb{C}$ is a domain of holomorphy. The second set is the preimage of $\Delta$ under $(z, w) \mapsto w f(z)$. Use part 4 of @prop:dhol-operations both times.
2. Let $\Omega = H$ be the Hartogs figure @eq:dhol-figure, $D = \Delta^2$, and let $F \colon H \to \mathbb{C}^2$ be the map $F(z, w) = (z, w)$. Then $D$ is a domain of holomorphy, and $F^{-1}(D) = H$ is not one.
:::

::: solution exr:dhol-zero-set
Let $z \in \hat K_\Omega$. The functions $f_i$ are 0 on $K$, so $f_i(z) = 0$ for all $i$, and $z \in Z$. So $\hat K_\Omega \subseteq Z$. A point $z \in Z$ is in $\hat K_Z$ exactly if $\lvert f(z) \rvert \le \max_K \lvert f \rvert$ for all $f \in \mathcal{O}(\Omega)$, because only the values of $f$ on $Z$ occur. So $\hat K_Z = \hat K_\Omega \cap Z = \hat K_\Omega$. It is compact by @thm:dhol-cartan-thullen.

For $Z = \{ zw = 1 \}$ the points of $K$ are $(\zeta, \bar\zeta)$ with $\lvert \zeta \rvert = 1$. This is the circle $K_2$ of @ex:dhol-circles, and it is its own hull.
:::

::: solution exr:dhol-times-c
If $\Omega$ is a domain of holomorphy, then so is $\Omega \times \mathbb{C}$, by @prop:dhol-first. Conversely let $\Omega \times \mathbb{C}$ be one, and let $K \subset \Omega$ be compact and not empty. We find the hull $Q$ of $K \times \{0\}$ in $\Omega \times \mathbb{C}$. The function $w$ shows that $w = 0$ on $Q$. If $f \in \mathcal{O}(\Omega)$, then $(z, w) \mapsto f(z)$ is holomorphic on the product, so $z \in \hat K_\Omega$ for $(z, 0) \in Q$. If $z \in \hat K_\Omega$ and $F \in \mathcal{O}(\Omega \times \mathbb{C})$, then $F(\cdot, 0) \in \mathcal{O}(\Omega)$ and $\lvert F(z, 0) \rvert \le \max_{K \times \{0\}} \lvert F \rvert$. So $Q = \hat K_\Omega \times \{0\}$. By @thm:dhol-cartan-thullen $Q$ is compact, and so is $\hat K_\Omega$. By the same theorem $\Omega$ is a domain of holomorphy.
:::

::: solution exr:dhol-compute
1. Let $\alpha = \frac{2j}{2j + k}$, $\beta = \frac{k}{2j + k}$, $x = \lvert z \rvert^2$ and $y = \lvert w \rvert^4$. Then $\alpha + \beta = 1$. For $j, k > 0$ the inequality between the weighted means gives
$$ \Bigl( \frac x\alpha \Bigr)^\alpha \Bigl( \frac y\beta \Bigr)^\beta \le \alpha \cdot \frac x\alpha + \beta \cdot \frac y\beta = x + y \le 1 . $$
Raise this to the power $\frac{2j + k}4$. The result is $x^{j/2} y^{k/4} \le \alpha^{j/2} \beta^{k/4}$, and equality holds at $x = \alpha$, $y = \beta$ on the boundary of $E$. So the supremum over $E$ is the right side. For $j = 0$ or $k = 0$ the supremum is 1, as in the formula.

2. Let $(z, w) \in E$. There is $q < 1$ with $(\frac zq, \frac wq) \in E$, so $\lvert z^j w^k \rvert \le q^{j + k} M_{jk}$. The series converges on $E$ by comparison with $\sum q^{j + k}$. So $E$ lies in the domain of convergence $G$.

Suppose that $G \ne E$. By @prop:hart-log-convex $G$ is a complete Reinhardt domain. If $(z, w) \in G \setminus E$, then there are points of $G$ near it with larger moduli. So $G$ contains a point $(z, w)$ with $\lvert z \rvert^2 + \lvert w \rvert^4 > 1$ and $z, w \ne 0$. Let $u = (\log \lvert z \rvert, \log \lvert w \rvert)$ and $\psi(s, t) = e^{2s} + e^{4t}$. Since $\psi(u) > 1$, there is $\sigma > 0$ such that $v = u - \sigma (1, 1)$ satisfies $\psi(v) = 1$. Let $\lambda = \nabla\psi(v)$. Both components are positive. The function $\psi$ is convex, so $\psi(v) + \lambda \cdot (y - v) \le \psi(y) < 1$ for $y \in \log \lvert E \rvert$. So $\lambda \cdot y \le \lambda \cdot v < \lambda \cdot u$, which means that
$$ \log \sup_E \lvert z \rvert^{\lambda_1} \lvert w \rvert^{\lambda_2} < \lambda \cdot u . $$
Part 1 is true for real exponents $j, k > 0$ as well, and its formula is continuous in them. So the strict inequality stays true for rational numbers near $\lambda_1$ and $\lambda_2$. Multiply by a common denominator. This gives integers $j, k > 0$ with $\frac{\lvert z^j w^k \rvert}{M_{jk}} = \kappa > 1$. By part 1 $M_{Nj, Nk} = M_{jk}^N$. So the term with the index $(Nj, Nk)$ is $\kappa^N$, and the series does not converge at $(z, w)$. This contradicts $(z, w) \in G$.

3. The program in `examples/N15/hulls/` gives these values.

| $d$ | $\lvert w \rvert = 0.88$ | $\lvert w \rvert = 0.91$ |
| --- | --- | --- |
| 10 | 0.874 | 1.143 |
| 20 | 0.767 | 1.306 |
| 40 | 0.603 | 1.705 |
| 80 | 0.364 | 2.953 |

The largest terms go to 0 on the left and grow on the right. The boundary is at $\lvert w \rvert^4 = 1 - 0.36 = 0.64$, so $\lvert w \rvert \approx 0.8944$. This lies between the two test values.
:::

::: solution exr:dhol-triangle-smooth
By @exr:hart-triangle $f(z, w) = \sum_{j \ge 0} \sum_{k \in \mathbb{Z}} c_{jk} z^j w^k$ on $T$, with normal convergence on compact subsets. By @thm:hsev-weierstrass we may differentiate term by term. For $0 < \lvert w \rvert < 1$ the point $(0, w)$ is in $T$, and
$$ \partial_z^j f(0, w) = j! \sum_{k \in \mathbb{Z}} c_{jk} w^k . $$
This is the Laurent series of a holomorphic function on $0 < \lvert w \rvert < 1$. By hypothesis the function is bounded. By @thm:laur-riemann-removable it extends to $w = 0$. So $c_{jk} = 0$ for $k < 0$. This holds for each $j \ge 0$.

So the Laurent series is a power series that converges on $T$. Let $0 < c < c' < 1$. The point $(c, c')$ is in $T$. By @lem:hart-abel the series converges normally on compact subsets of $\{ \lvert z \rvert < c, \lvert w \rvert < c' \}$. These bidiscs fill $\Delta^2$. The sum is the extension of $f$.

The set $\Delta^2$ is connected and is not contained in $T$. So $V = \Delta^2$ and $W = T$ show that $T$ is not the domain of existence of $f$.
:::

::: solution exr:dhol-powers
1. This is part 2 for $p = 1$ and $q = 2$.

2. On the set $K$ we have $z^q w^p = \zeta^{pq} \bar\zeta^{pq} = 1$ and $\lvert z \rvert = \lvert w \rvert = 1$. So on $\hat K$ we have $z^q w^p = 1$, $\lvert z \rvert \le 1$ and $\lvert w \rvert \le 1$. It follows that $\lvert z \rvert = \lvert w \rvert = 1$. Let $(z, w)$ be such a point. Choose $\alpha$ with $\alpha^p = z$. Then $(w \alpha^q)^p = w^p z^q = 1$. So $w \alpha^q$ is a $p$-th root of unity. For the $p$-th roots of unity $\eta$ the map $\eta \mapsto \eta^q$ is a bijection, because $p$ and $q$ have no common divisor larger than 1. So there is $\eta$ with $\eta^p = 1$ and $\eta^q = (w \alpha^q)^{-1}$. Let $\zeta = \alpha \eta$. Then $\lvert \zeta \rvert = 1$, $\zeta^p = z$ and $w \zeta^q = w \alpha^q \eta^q = 1$. So $w = \bar\zeta^q$, and $(z, w) \in K$.

3. The hull is $D = \{ (t^p, t^q) : \lvert t \rvert \le 1 \}$. For a polynomial $P$ the function $t \mapsto P(t^p, t^q)$ satisfies the maximum principle on the disc. So $D$ lies in the hull. On $K$, and so on the hull, $z^q - w^p = 0$ and $\lvert z \rvert \le 1$. Let $(z, w)$ be a point with these properties. If $z = 0$, then $w = 0$ and we take $t = 0$. Otherwise choose $\alpha$ with $\alpha^p = z$. Then $(w \alpha^{-q})^p = w^p z^{-q} = 1$. As in part 2 there is $\eta$ with $\eta^p = 1$ and $\eta^q = w \alpha^{-q}$. For $t = \alpha\eta$ we get $t^p = z$, $t^q = w$ and $\lvert t \rvert \le 1$.
:::

::: solution exr:dhol-tube
Write $z = x + iy$ with $x, y \in \mathbb{R}^2$, and let $q(z)$ be the left side of @eq:dhol-tube. Then
$$ \operatorname{Re} q(z) = x_1 + x_2 - \frac\varepsilon2 \lvert x \rvert^2 + \frac\varepsilon2 \lvert y \rvert^2 . $$
On $\Theta$ we have $0 \le x_j \le 1$, so $x_1 + x_2 \ge \lvert x \rvert^2 \ge \frac\varepsilon2 \lvert x \rvert^2$.

1. For $z \in M_\lambda$ this gives $\frac\varepsilon2 \lvert y \rvert^2 \le \lambda (1 - \frac\varepsilon2) \le 1$, so $\lvert y \rvert^2 \le \frac2\varepsilon$. The boundary of $\Theta$ consists of $L$ and of the side $x_1 + x_2 = 1$. On this side $\lvert x \rvert^2 < 1$ except at the corners $e_1$ and $e_2$, which are in $L$. At the other points $\operatorname{Re} q(z) > 1 - \frac\varepsilon2$, so $z \notin M_\lambda$. This proves the second claim. For $\lambda = 0$ we have $0 = \operatorname{Re} q(z) \ge (1 - \frac\varepsilon2) \lvert x \rvert^2 + \frac\varepsilon2 \lvert y \rvert^2$, so $z = 0$.

2. The set $M_\lambda$ is closed, and by part 1 it is bounded, so it is compact. Let $F \in \mathcal{O}(T_\omega)$, and let $m$ be the maximum of $\lvert F \rvert$ on $M_\lambda$. The points of $M_\lambda$ with $\operatorname{Re} z \in L$ belong to $K$. Suppose that $\lvert F \rvert < m$ at all of them. Then the compact set $E = \{ z \in M_\lambda : \lvert F(z) \rvert = m \}$ contains only points with $\operatorname{Re} z$ in the interior of $\Theta$. Let $a \in E$ be a point where $\operatorname{Re} z_1$ is least. We have $\frac{\partial q}{\partial z_2}(a) = 1 - \varepsilon a_2 \ne 0$, since its real part is positive. By the implicit function theorem in @thm:hsev-inverse there is a holomorphic function $\varphi$ near $a_1$ with $\varphi(a_1) = a_2$ and $q(\zeta, \varphi(\zeta)) = q(a)$. For $\zeta$ near $a_1$ the point $(\zeta, \varphi(\zeta))$ has its real part in $\Theta$, so it is in $M_\lambda$. The modulus of $F(\zeta, \varphi(\zeta))$ has a local maximum at $a_1$, so by @thm:cif-maximum-modulus this function is constant near $a_1$. But then $E$ contains points with a smaller $\operatorname{Re} z_1$, a contradiction. So $\max_{M_\lambda} \lvert F \rvert \le \max_K \lvert F \rvert$ for all $F$, and $M_\lambda$ lies in the hull of $K$.

3. Let $r = (1, 1)$ and $\delta = \delta_r$ for the open set $T_\omega$. Let $\Lambda$ be the set of all $\lambda \in [0, 1]$ with $M_\lambda \subset T_\omega$. By part 1 $0 \in \Lambda$. We show that $\Lambda$ is open and closed in $[0, 1]$.

*Open.* Otherwise there are $\lambda \in \Lambda$, numbers $\lambda_k \to \lambda$ and points $z_k \in M_{\lambda_k} \setminus T_\omega$. By part 1 they are bounded. A subsequence converges to a point $z$, and $z \in M_\lambda$. The complement of $T_\omega$ is closed, so $z \notin T_\omega$, a contradiction.

*Closed.* Let $\lambda_k \in \Lambda$ and $\lambda_k \to \lambda$. Let $z \in M_\lambda$. If $\operatorname{Re} z \in L$, then $z \in T_\omega$. Otherwise $\operatorname{Re} z$ is in the interior of $\Theta$. The function $q(z_1, \cdot)$ is not constant near $z_2$, so it is open there (@thm:argp-open-mapping). So there are points $z_k \to z$ with $q(z_k) = \lambda_k (1 - \frac\varepsilon2)$ for large $k$, and $z_k \in M_{\lambda_k}$. The set $K$ is a compact subset of $T_\omega$, so $\delta(K) > 0$. By part 2 and @cor:dhol-radius $\delta(z_k) \ge \delta(K)$. For large $k$ the point $z$ lies in the polydisc $P(z_k, \delta(K) r) \subseteq T_\omega$. So $z \in T_\omega$ and $\lambda \in \Lambda$.

Since $[0, 1]$ is connected, $\Lambda = [0, 1]$.

4. Let $x$ be in the interior of $\Theta$. Put $\lambda = \bigl( x_1 + x_2 - \frac\varepsilon2 \lvert x \rvert^2 \bigr) / (1 - \frac\varepsilon2)$. Since $x_1 + x_2 < 1$, we have $0 \le \lambda \le 1$ if $\varepsilon$ is small. So $x \in M_\lambda \subset T_\omega$, which means that $x \in \omega$. By part 2 and @cor:dhol-radius we know more: $\delta(x) \ge \delta(K)$. The real parts of the points of $P(z, tr)$ are the points of the open square with center $\operatorname{Re} z$ and side $2t$. So $\delta(z)$ depends only on $\operatorname{Re} z$, and $\delta(K)$ is the minimum of $\delta$ on $L$. This number $t_0 > 0$ does not depend on $\varepsilon$. So for each $x$ in the interior of $\Theta$ the open square with center $x$ and side $2 t_0$ lies in $\omega$. These squares cover the closed triangle $\Theta$. So $\Theta \subseteq \omega$.
:::

::: solution exr:dhol-sheets
This example and its steps are ours.

1. In each of the three sets $\theta$ runs through an interval of length at most $\frac{7\pi}4 < 2\pi$, so $\theta$ is a continuous function on the set. Each $A_i$ is the product of a sector of the ring $1 < \lvert z \rvert < 2$ and of a disc or a ring in the $w$-plane, so it is connected. The set $A_0$ meets $A_1$ and $A_2$. So $\Omega$ is connected. On $A_0 \cap A_1$ the two values of $\theta$ lie in $(-\pi, 0)$ and $(-\frac{7\pi}4, 0)$. They differ by a multiple of $2\pi$ and by less than $2\pi$, so they are equal. The same is true on $A_0 \cap A_2$, for the intervals $(-\pi, 0)$ and $(-\pi, \frac{3\pi}4)$. The sets $A_1$ and $A_2$ are disjoint, since $\lvert w \rvert < 1$ on one and $\lvert w \rvert > 2$ on the other. So $f$ is well defined. On each $A_i$ it is a branch of $\sqrt z$, so it is holomorphic.

2. Let $D$ be the sector $1 < \rho < 2$, $-\pi < \theta < \frac{3\pi}4$, and let $D_0 \subset D$ be the part with $\theta < 0$. Then
$$ A_0 \cup A_2 = \{ (z, w) \in D \times \mathbb{C} : \lvert w \rvert < 3 , \ z \in D_0 \text{ or } \lvert w \rvert > 2 \} . $$
By @thm:hart-figure with $b = 2$ and $R = 3$ each holomorphic function on this set extends to $D \times D(0, 3) = V$.

3. Let $U$ be the set where $\frac\pi4 < \theta < \frac{3\pi}4$ and $\lvert w \rvert < 1$. It lies in $V$. The same points have the angle $\theta - 2\pi$ in $(-\frac{7\pi}4, -\frac{5\pi}4)$, so $U \subset A_1$. By @thm:hsev-identity $\tilde f = \rho^{1/2} e^{i\theta/2}$ on the domain $V$, with $\theta$ in $(-\pi, \frac{3\pi}4)$. On $U \subset A_1$ we have $f = \rho^{1/2} e^{i(\theta - 2\pi)/2} = -\tilde f$.

4. Suppose that $\Omega'$ is such a set, and let $f' \in \mathcal{O}(\Omega')$ be an extension of $f$. *Case $V \subseteq \Omega'$.* Then $f' = f = \tilde f$ on $A_0$, so $f' = \tilde f$ on $V$ by @thm:hsev-identity. On $U$ this gives $f = f' = \tilde f = -f$. But $f$ has no zeros. *Case $V \not\subseteq \Omega'$.* Let $W = A_0 \cup A_2$. Each $h \in \mathcal{O}(\Omega')$ restricts to a function on $\Omega$, and by part 2 there is a function in $\mathcal{O}(V)$ that agrees with $h$ on $W$. So $\Omega'$ is not a domain of holomorphy. Both cases are impossible.

The functions on $\Omega$ need a larger space that is not a subset of $\mathbb{C}^2$. We take one copy of $\Omega$ and one copy of $V$ and glue them along $A_0 \cup A_2$ only. Over the points of $U$ the new space has two sheets. All functions on $\Omega$ extend to it, and $f$ has different values on the two sheets. A plane analogue is the surface of $\sqrt z$.
:::

::: solution exr:dhol-lean
If $z$ is not in the closed convex hull, then a complex linear function $f$ has $\operatorname{Re} f(w) < u < \operatorname{Re} f(z)$ for all $w \in K$. We apply the hypothesis to $e^f$.

```lean
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

theorem mem_closure_convexHull_of_norm_le {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℂ E] {K : Set E} {z : E}
    (hz : ∀ f : E → ℂ, Differentiable ℂ f → ∃ w ∈ K, ‖f z‖ ≤ ‖f w‖) :
    z ∈ closure (convexHull ℝ K) := by
  by_contra h
  obtain ⟨f, u, h1, h2⟩ := RCLike.geometric_hahn_banach_closed_point (𝕜 := ℂ)
    (convex_convexHull ℝ K).closure isClosed_closure h
  obtain ⟨w, hw, hle⟩ := hz (fun x => Complex.exp (f x)) f.differentiable.cexp
  have h3 : (f w).re < u := h1 w (subset_closure (subset_convexHull ℝ K hw))
  have h4 : u < (f z).re := h2
  rw [Complex.norm_exp, Complex.norm_exp, Real.exp_le_exp] at hle
  linarith
```

The library writes closed sets and strict inequalities in the same way as @cor:hahn-closed-convex. No dimension is needed, and $K$ need not be compact.
:::
