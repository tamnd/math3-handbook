---
title: The ball is not the bidisc
---

The map $z \mapsto \frac{\lvert z \rvert}{\lvert z \rvert_\infty} z$, with $0 \mapsto 0$, is a homeomorphism from $B_n$ onto $\Delta^n$. So topology does not separate the two. For $n = 1$ the Riemann mapping theorem says that all simply connected domains except $\mathbb{C}$ are biholomorphic. For $n \ge 2$ this fails already for the two simplest domains.

## Cartan's uniqueness theorem

The $m$-th iterate of $F(x) = x + x^2$ is $x + m x^2 + \cdots$. @fig:hsev-iterates shows how, for $x > 0$, the iterates leave each bounded interval.

::: figure fig:hsev-iterates {fig=n15-hsev-iterates width=0.72}
The iterates $F^m$ of $F(x) = x + x^2$ for $m = 1, 2, 4, 8$. All graphs touch the diagonal at the fixed point 0. The second derivative at 0 is $2m$. Each $x > 0$ passes the bound 1 after enough steps, because each step adds at least $x^2$.
:::

::: theorem thm:hsev-cartan (Cartan's uniqueness theorem) {lean="none: not in Mathlib"}
Let $\Omega \subset \mathbb{C}^n$ be a bounded domain and $a \in \Omega$. Let $F \colon \Omega \to \Omega$ be holomorphic with $F(a) = a$ and $F'(a) = I$. Then $F(z) = z$ for all $z \in \Omega$.
:::

This is **Cartan's uniqueness theorem**. It needs a bounded domain: the map $(z, w) \mapsto (z, w + z^2)$ of $\mathbb{C}^2$ fixes 0, has the derivative $I$ there, and is not the identity.

::: proof
The plan: the first term of $F$ after $z$ is multiplied by $m$ in the $m$-th iterate, and Cauchy's estimate does not allow this for all $m$.

We may take $a = 0$. Let $P(0, r) \subseteq \Omega$, and let $\lvert z_i \rvert \le R$ for all $z \in \Omega$ and all $i$. Near 0 collect the terms of the series of the components of $F$ by their degree. Suppose that $F$ is not the identity. By @thm:hsev-identity there is a term of degree at least 2. Let $k \ge 2$ be the smallest such degree. Then $F(z) = z + F_k(z) + O(\lvert z \rvert^{k+1})$, where $F_k \ne 0$ and the components of $F_k$ are homogeneous polynomials of degree $k$. We claim that the iterate $F^m = F \circ \cdots \circ F$ satisfies
$$ F^m(z) = z + m F_k(z) + O(\lvert z \rvert^{k+1}) \qquad \text{for each } m \ge 1 . $$ {#eq:hsev-iterates}
Suppose this for $m$, and put $y = F^m(z)$. Then $y = z + O(\lvert z \rvert^k)$. Since $F_k$ is a homogeneous polynomial of degree $k$, $F_k(y) - F_k(z) = O(\lvert z \rvert^{k-1} \lvert y - z \rvert) = O(\lvert z \rvert^{2k-1})$, and $2k - 1 \ge k + 1$. So
$$ F^{m+1}(z) = F(y) = y + F_k(y) + O(\lvert y \rvert^{k+1}) = z + (m + 1) F_k(z) + O(\lvert z \rvert^{k+1}) . $$

Let $c_\nu z^\nu$ with $\lvert \nu \rvert = k$ be a term of the $i$-th component of $F_k$. By @eq:hsev-iterates the $i$-th component of $F^m$ has the coefficient $m c_\nu$ at $z^\nu$. Indeed, a holomorphic function that is $O(\lvert z \rvert^{k+1})$ has no terms of degree at most $k$, by @eq:hsev-estimate on small polydiscs. But $F^m$ maps $P(0, r)$ into $\Omega$. So @eq:hsev-estimate gives $m \lvert c_\nu \rvert \le R / r^\nu$ for all $m$. Hence $c_\nu = 0$ for each such $\nu$ and $F_k = 0$, against the choice of $k$.
:::

A domain $\Omega \subseteq \mathbb{C}^n$ is a **circular domain** if $e^{i\theta} z \in \Omega$ for all $z \in \Omega$ and all real $\theta$. Balls and polydiscs with center 0 are circular.

::: corollary cor:hsev-circular (Maps of circular domains) {lean="none: not in Mathlib"}
Let $\Omega, D \subset \mathbb{C}^n$ be bounded circular domains that contain 0, and let $F \colon \Omega \to D$ be biholomorphic with $F(0) = 0$. Then $F(z) = F'(0) z$ for all $z \in \Omega$.
:::

::: proof
Fix $\theta$ and put $G(z) = F^{-1}\bigl( e^{-i\theta} F(e^{i\theta} z) \bigr)$. This is a holomorphic map from $\Omega$ to $\Omega$ with $G(0) = 0$ and $G'(0) = F'(0)^{-1} e^{-i\theta} F'(0) e^{i\theta} = I$. By @thm:hsev-cartan $G(z) = z$, so $F(e^{i\theta} z) = e^{i\theta} F(z)$ for all $\theta$. The series of both sides at 0 have the same coefficients, by @thm:hsev-taylor. So for each component of $F$ we get $e^{i \lvert \nu \rvert \theta} c_\nu = e^{i\theta} c_\nu$ for all $\theta$. So $c_\nu = 0$ if $\lvert \nu \rvert \ne 1$, and $F$ is linear near 0. By @thm:hsev-identity it is linear on $\Omega$.
:::

## Automorphisms

For $a \in B_n$, $a \ne 0$, let $P_a z = \frac{\langle z, a \rangle}{\lvert a \rvert^2} a$ be the orthogonal projection to the line of $a$, let $Q_a z = z - P_a z$, and let $s_a = \sqrt{1 - \lvert a \rvert^2}$. Put
$$ \varphi_a(z) = \frac{a - P_a z - s_a Q_a z}{1 - \langle z, a \rangle} , \qquad \varphi_0(z) = -z . $$ {#eq:hsev-phi}

::: proposition prop:hsev-automorphisms (Automorphisms that move a point to 0) {lean="none: not in Mathlib"}
1. For each $a \in B_n$ the map $\varphi_a$ is an automorphism of $B_n$ with $\varphi_a(a) = 0$, $\varphi_a(0) = a$ and $\varphi_a \circ \varphi_a = \mathrm{id}$. For $z \in B_n$
$$ 1 - \lvert \varphi_a(z) \rvert^2 = \frac{(1 - \lvert a \rvert^2)(1 - \lvert z \rvert^2)}{\lvert 1 - \langle z, a \rangle \rvert^2} . $$ {#eq:hsev-phi-norm}
2. For each $a \in \Delta^n$ the map $\psi_a(z) = \Bigl( \frac{a_1 - z_1}{1 - \bar a_1 z_1} , \ldots, \frac{a_n - z_n}{1 - \bar a_n z_n} \Bigr)$ is an automorphism of $\Delta^n$ with $\psi_a(a) = 0$ and $\psi_a \circ \psi_a = \mathrm{id}$.
:::

::: proof
*Part 1.* The case $a = 0$ follows from the formula, so let $a \ne 0$. For $z \in B_n$ we have $\lvert \langle z, a \rangle \rvert \le \lvert z \rvert \lvert a \rvert < 1$ by @thm:cip-cauchy-schwarz, so $\varphi_a$ is holomorphic on $B_n$. Write $t = \langle z, a \rangle$ and $c = 1 - t$. The vector $a - P_a z = (1 - t / \lvert a \rvert^2) a$ is orthogonal to $Q_a z$, and $\lvert Q_a z \rvert^2 = \lvert z \rvert^2 - \lvert t \rvert^2 / \lvert a \rvert^2$. So the numerator $N$ of @eq:hsev-phi has
$$ \lvert N \rvert^2 = \lvert a \rvert^2 - 2 \operatorname{Re} t + \frac{\lvert t \rvert^2}{\lvert a \rvert^2} + (1 - \lvert a \rvert^2) \Bigl( \lvert z \rvert^2 - \frac{\lvert t \rvert^2}{\lvert a \rvert^2} \Bigr) = \lvert a \rvert^2 - 2 \operatorname{Re} t + \lvert t \rvert^2 + (1 - \lvert a \rvert^2) \lvert z \rvert^2 . $$
Subtract this from $\lvert c \rvert^2 = 1 - 2 \operatorname{Re} t + \lvert t \rvert^2$. The result is $(1 - \lvert a \rvert^2)(1 - \lvert z \rvert^2)$, and this is @eq:hsev-phi-norm. It is positive, so $\varphi_a$ maps $B_n$ into $B_n$.

Now let $y = \varphi_a(z)$. Then $P_a y = (a - P_a z) / c$ and $Q_a y = -s_a Q_a z / c$. We have $t a = \lvert a \rvert^2 P_a z$, and therefore
$$ 1 - \langle y, a \rangle = \frac{c - \lvert a \rvert^2 + t}{c} = \frac{s_a^2}{c} , \qquad a - P_a y = \frac{c a - a + P_a z}{c} = \frac{s_a^2}{c} P_a z , \qquad - s_a Q_a y = \frac{s_a^2}{c} Q_a z . $$
So $\varphi_a(y) = P_a z + Q_a z = z$. Hence $\varphi_a$ is its own inverse. The values at $a$ and at 0 follow from the formula.

*Part 2.* Each component is the automorphism of $\Delta$ from N5, @thm:conf-disc-automorphisms, which is its own inverse.
:::

::: example ex:hsev-phi (One automorphism in coordinates)
Let $n = 2$ and $a = (\frac12, 0)$. Then $P_a(z, w) = (z, 0)$, $Q_a(z, w) = (0, w)$, $s_a = \frac{\sqrt3}{2}$, and
$$ \varphi_a(z, w) = \Bigl( \frac{1 - 2z}{2 - z} , \; \frac{-\sqrt3 \, w}{2 - z} \Bigr) . $$
The point $(0, \frac12)$ goes to $(\frac12, -\frac{\sqrt3}{4})$. Here $1 - \lvert \varphi_a \rvert^2 = 1 - \frac14 - \frac{3}{16} = \frac{9}{16}$. The right side of @eq:hsev-phi-norm is $\frac34 \cdot \frac34 = \frac{9}{16}$ too.
:::

## Poincaré's theorem

::: theorem thm:hsev-poincare (Poincaré) {lean="none: not in Mathlib"}
For $n \ge 2$ the unit ball $B_n$ and the unit polydisc $\Delta^n$ are not biholomorphic.
:::

::: proof
We make a biholomorphic map linear. Then we compare the boundaries.

Suppose that $F \colon \Delta^n \to B_n$ is biholomorphic, and let $b = F(0)$. Then $\varphi_b \circ F$ is biholomorphic from $\Delta^n$ onto $B_n$ and sends 0 to 0. By @cor:hsev-circular it is the restriction of an invertible linear map $L$, and $L(\Delta^n) = B_n$. As a map of $\mathbb{C}^n$ onto itself, $L$ is a homeomorphism. So it sends the closure of $\Delta^n$ onto the closure of $B_n$, and the boundary onto the boundary.

For $\lvert \tau \rvert \le 1$ the point $(1, \tau, 0, \ldots, 0)$ lies on the boundary of $\Delta^n$. Put $u = L e_1$ and $v = L e_2$. Then $\lvert u + \tau v \rvert = 1$ for all these $\tau$. Take $\tau = 0$, $1$ and $-1$:
$$ 1 = \tfrac12 \bigl( \lvert u + v \rvert^2 + \lvert u - v \rvert^2 \bigr) = \lvert u \rvert^2 + \lvert v \rvert^2 = 1 + \lvert v \rvert^2 . $$
So $L e_2 = 0$, and $L$ is not invertible. This is a contradiction.
:::

The proof shows what separates the domains. The boundary of the bidisc contains the flat discs $\{ (e^{i\alpha}, \tau) : \lvert \tau \rvert < 1 \}$. The ball is strictly convex, so its boundary contains no segment and no disc of a complex line. See @fig:hsev-boundary.

::: figure fig:hsev-boundary {fig=n15-hsev-boundary width=0.95 panels=2}
Left: the boundary of the bidisc in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. The thick side at the right stands for the flat discs $z = e^{i\alpha}$, $\lvert w \rvert < 1$. Right: the boundary of the ball has no straight piece.
:::

So for $n \ge 2$ there is no single model domain. Chapter 11 finds a metric that every biholomorphic map of bounded domains keeps.

::: check chk:hsev-ball
1. Where does the proof of @thm:hsev-cartan use that $\Omega$ is bounded?
2. Is $\{ (z, w) : \lvert z + 1 \rvert < 2, \lvert w \rvert < 1 \}$ a circular domain? Is $\{ 1 < \lvert z \rvert < 2 \}$ in $\mathbb{C}$ one?
3. Find an automorphism of $B_2$ that moves $(0, \frac12)$ to $(\frac12, 0)$.
4. Which step of the proof of @thm:hsev-poincare fails for $n = 1$?
:::
