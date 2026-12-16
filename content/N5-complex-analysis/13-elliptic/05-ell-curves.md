---
title: Elliptic curves and the addition law
---

The differential equation @eq:ell-differential-equation says that the point $(\wp(z), \wp'(z))$ lies on the curve $y^2 = 4x^3 - g_2 x - g_3$. This section shows that $z \mapsto (\wp(z), \wp'(z))$ identifies the torus $\mathbb{C}/\Lambda$ with this curve. The addition of points on the torus then becomes a geometric construction with lines.

## The curve of a lattice

::: definition def:ell-elliptic-curve (Elliptic curve)
Let $g_2, g_3 \in \mathbb{C}$ with $g_2^3 - 27 g_3^2 \ne 0$. The **elliptic curve** with these invariants is the set
$$ E = \{ (x, y) \in \mathbb{C}^2 : y^2 = 4x^3 - g_2 x - g_3 \} \cup \{ O \} , $$
where $O$ is one extra point, the *point at infinity*.
:::

The condition on $g_2$ and $g_3$ says that the cubic $4x^3 - g_2 x - g_3$ has three distinct roots. Then the curve has no singular point: the two partial derivatives of $y^2 - 4x^3 + g_2 x + g_3$ are $2y$ and $-(12 x^2 - g_2)$, and they vanish together only at a multiple root of the cubic. @exr:ell-real-cubics looks at a curve where this fails.

For real $g_2$ and $g_3$ we can draw the real points. @fig:ell-cubic shows two cases. If the cubic has three real roots $e_1 > e_2 > e_3$, the real points form an oval over $[e_3, e_2]$ and an unbounded branch over $[e_1, \infty)$. If it has one real root, they form one piece.

::: figure fig:ell-cubic {fig=n5-ell-cubic width=1}
The real points of two elliptic curves. Left: $y^2 = 4x^3 - 4x$ has the roots $-1, 0, 1$, and its real points form an oval and a branch. Right: $y^2 = 4x^3 + 4x$ has one real root, and its real points form one piece. In both cases the curve is symmetric under $y \mapsto -y$.
:::

::: proposition prop:ell-torus-curve (The torus is a curve)
Let $E$ be the elliptic curve with the invariants $g_2, g_3$ of $\Lambda$. The map
$$ \Phi(z) = (\wp(z), \wp'(z)) \quad (z \notin \Lambda), \qquad \Phi(0) = O $$ {#eq:ell-phi}
is well defined on $\mathbb{C}/\Lambda$ and is a bijection from $\mathbb{C}/\Lambda$ onto $E$.
:::

::: proof
The map is well defined because $\wp$ and $\wp'$ are elliptic, and its values lie on $E$ by @thm:ell-differential-equation. The discriminant is not $0$ by @prop:ell-distinct-roots.

Onto: let $(x, y) \in E$. The function $\wp - x$ has order $2$, so by @thm:ell-zeros-poles it has a zero $z$. Since $\wp$ is even, $-z$ is a zero too. Now $\wp'(z)^2 = 4x^3 - g_2 x - g_3 = y^2$, so $y = \wp'(z)$ or $y = -\wp'(z) = \wp'(-z)$. So $(x, y) = \Phi(z)$ or $(x, y) = \Phi(-z)$.

One to one: only the lattice points go to $O$. Let $\Phi(z) = \Phi(w)$ with $z, w \notin \Lambda$. Then $z$ and $w$ are zeros of $\wp - \wp(z)$. This function has order $2$, and its zeros are $z$ and $-z$, so $w \equiv z$ or $w \equiv -z$. In the second case $\wp'(z) = \wp'(w) = \wp'(-z) = -\wp'(z)$, so $\wp'(z) = 0$, and $z$ is a half period by @prop:ell-distinct-roots. Then $-z \equiv z$, and again $w \equiv z$.
:::

For a rectangular lattice with $\omega_1 > 0$ and $\omega_2 \in i\mathbb{R}$, @fig:ell-wp-real shows where the real points come from. On the real axis $\wp$ takes the values in $[e_1, \infty)$, and $\Phi$ maps the circle $\mathbb{R}/\mathbb{Z}\omega_1$ onto the branch. On the line $\frac{\omega_2}{2} + \mathbb{R}$, $\wp$ takes the values in $[e_3, e_2]$, and $\Phi$ maps this second circle onto the oval. So the two real pieces of the curve are two of the circles of @fig:ell-torus.

## The addition theorem

The torus $\mathbb{C}/\Lambda$ is a group under addition. The map $\Phi$ carries this addition to the curve. The next theorem gives the coordinates of $\Phi(z + w)$ in terms of those of $\Phi(z)$ and $\Phi(w)$.

::: theorem thm:ell-addition (The addition theorem)
For $z, w \in \mathbb{C}$ with $z, w, z + w \notin \Lambda$ and $\wp(z) \ne \wp(w)$,
$$ \wp(z + w) = -\wp(z) - \wp(w) + \frac14 \left( \frac{\wp'(z) - \wp'(w)}{\wp(z) - \wp(w)} \right)^2 . $$ {#eq:ell-addition}
:::

::: proof
Let $m = \frac{\wp'(z) - \wp'(w)}{\wp(z) - \wp(w)}$ and $b = \wp'(z) - m \wp(z)$. The line $y = m x + b$ passes through $\Phi(z)$ and $\Phi(w)$. The function
$$ f(u) = \wp'(u) - m \wp(u) - b $$
is elliptic of order $3$, with a triple pole at each lattice point and no other pole. It vanishes at $z$ and $w$. By @thm:ell-zeros-poles it has a third zero $u$ in a fundamental parallelogram, counted with multiplicity. By @thm:ell-abel the sum of the three zeros is congruent to the sum of the three poles, which is $0$. So $u \equiv -(z + w)$, and the point $\Phi(-(z + w))$ also lies on the line.

Now take $x = \wp(u)$ for a zero $u$ of $f$. Then $(m x + b)^2 = \wp'(u)^2 = 4x^3 - g_2 x - g_3$, so $x$ is a root of
$$ q(x) = 4x^3 - g_2 x - g_3 - (m x + b)^2 = 4x^3 - m^2 x^2 - (g_2 + 2mb) x - g_3 - b^2 . $$
So $\wp(z)$, $\wp(w)$ and $\wp(z + w)$ are roots of $q$. Suppose first that these three numbers are distinct. Then they are all the roots of $q$, and their sum is $\frac{m^2}{4}$, which is @eq:ell-addition.

To remove this assumption, fix $z$ and let $w$ vary. Both sides of @eq:ell-addition are meromorphic functions of $w$ on $\mathbb{C}$. The three numbers are distinct unless $w \equiv \pm z$, $w \equiv -2z$, $2w \equiv -z$ or $w \equiv 0$, since $\wp(a) = \wp(c)$ only for $a \equiv \pm c$. These $w$ form a discrete set. So the two sides agree outside a discrete set, and by the identity theorem (@thm:cif-identity) they agree wherever both are defined.
:::

The limit $w \to z$ in @eq:ell-addition gives the *duplication formula*. The quotient in the formula tends to $\wp''(z)/\wp'(z)$, so
$$ \wp(2z) = -2 \wp(z) + \frac14 \left( \frac{\wp''(z)}{\wp'(z)} \right)^2 , $$ {#eq:ell-duplication}
and with @eq:ell-wp-second this is a rational function of $\wp(z)$. @exr:ell-duplication writes it out.

## The group law on the curve

The proof of @thm:ell-addition contains a geometric rule. Three points $\Phi(z_1)$, $\Phi(z_2)$, $\Phi(z_3)$ on a line satisfy $z_1 + z_2 + z_3 \equiv 0$. The point $\Phi(-z)$ is the reflection of $\Phi(z)$ in the $x$-axis, since $\wp$ is even and $\wp'$ is odd. So we define a sum on $E$ by the *chord construction*: to add $P$ and $Q$, draw the line through them, take its third point $R$ on the curve, and reflect $R$ to get $P + Q$. @fig:ell-addition shows the construction.

::: figure fig:ell-addition {fig=n5-ell-addition width=0.6}
The chord construction on $y^2 = 4x^3 - 4x + 4$. The line through $P$ and $Q$ meets the curve in a third point $R$. The reflection of $R$ in the $x$-axis is $P + Q$.
:::

Some cases need care. If $P = Q$, the line is the tangent at $P$. If $Q$ is the reflection of $P$, the line is vertical, and its third point is $O$, so $P + Q = O$. The point $O$ is the neutral element, and the negative of $(x, y)$ is $(x, -y)$.

By @prop:ell-torus-curve and the proof of @thm:ell-addition, the chord construction satisfies
$$ \Phi(z + w) = \Phi(z) + \Phi(w) . $$ {#eq:ell-group-law}
So the chord construction makes $E$ an abelian group, and $\Phi$ is an isomorphism of groups. The associative law is the hard part of a direct algebraic proof. Here it comes from the associative law in $\mathbb{C}$. @exr:ell-group-law asks for the algebraic proof in one case.

The formulas of the chord construction use only the field operations. So for $g_2$ and $g_3$ in a field $K$, the points of $E$ with coordinates in $K$ form a subgroup. For $K = \mathbb{Q}$ this group is the subject of a large part of number theory. The points with $y = 0$ are the three points $\Phi(\frac{\omega_1}{2})$, $\Phi(\frac{\omega_1 + \omega_2}{2})$, $\Phi(\frac{\omega_2}{2})$, and they have order $2$ in the group.

::: check chk:ell-curves
On the curve $y^2 = 4x^3 - 4x + 4$ of @fig:ell-addition: (a) check that $g_2^3 - 27 g_3^2 \ne 0$; (b) use the chord construction to add $P = (0, 2)$ and $Q = (1, 2)$; (c) find the points $P \ne O$ with real coordinates and $P + P = O$.
:::
