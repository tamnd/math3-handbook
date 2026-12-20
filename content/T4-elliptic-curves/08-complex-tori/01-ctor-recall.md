---
title: From N5 to arithmetic
---

This section recalls N5 on lattices and $\wp$, and shows why the chord rule of Chapter 2 is addition on the torus.

## The lattice and its curve

A lattice $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$ is spanned by two complex numbers that are linearly independent over $\mathbb{R}$ (@def:ell-lattice). Its Weierstrass function $\wp(z) = \wp(z; \Lambda)$ is the sum of @def:ell-wp. It is even, it has the periods $\Lambda$, and its only poles are double poles at the points of $\Lambda$.

Its invariants are $g_2(\Lambda) = 60G_4$ and $g_3(\Lambda) = 140G_6$, with $G_k$ from @def:ell-eisenstein. By @eq:ell-differential-equation,
$$ \wp'(z)^2 = 4\wp(z)^3 - g_2\wp(z) - g_3 . $$
So the point $(\wp(z), \wp'(z))$ lies on the curve
$$ E_\Lambda : \ Y^2 = 4X^3 - g_2X - g_3 , $$ {#eq:ctor-lattice-curve}
the elliptic curve of @def:ell-elliptic-curve, with the point $O$ at infinity. Its discriminant $g_2^3 - 27g_3^2$ is not $0$ by @prop:ell-distinct-roots.

Putting $Y = 2y$ turns $E_\Lambda$ into $y^2 = x^3 + ax + b$ with $a = -g_2/4$, $b = -g_3/4$. Its discriminant $-16(4a^3 + 27b^2)$ (@def:glaw-discriminant) is $-16(-g_2^3/16 + 27g_3^2/16) = g_2^3 - 27g_3^2$.

The map $\Phi(z) = (\wp(z), \wp'(z))$ for $z \notin \Lambda$, with $\Phi(0) = O$, is a bijection from $\mathbb{C}/\Lambda$ onto $E_\Lambda$ (@prop:ell-torus-curve). The torus is the parallelogram with opposite sides glued (@def:ell-torus), and @fig:ctor-torus glues it in space.

::: figure fig:ctor-torus {fig=t4-ctor-torus width=0.95}
Left: a period parallelogram with sides $\omega_1$ and $\omega_2$. The two sides marked with one arrow are glued, and so are the two sides marked with two arrows. Middle: gluing the first pair gives a cylinder. Right: gluing the ends of the cylinder gives a torus in space, with the two marked circles coming from the sides of the parallelogram.
:::

## Addition is the chord rule

By @eq:ell-group-law, $\Phi(z + w) = \Phi(z) + \Phi(w)$ for the chord and tangent law. N5 proved this through the addition theorem (@thm:ell-addition). Here is the reason in the language of Chapter 2.

Take a line $Y = mX + c$. A point $\Phi(z)$ with $z \notin \Lambda$ lies on it exactly when $h(z) = \wp'(z) - m\wp(z) - c$ vanishes. The function $h$ is elliptic, and its only poles are triple poles at the points of $\Lambda$. So it has order 3, and by @thm:ell-zeros-poles it has three zeros $z_1, z_2, z_3$ in a period parallelogram, counted with multiplicity. A double zero is a point where the line is tangent to the curve. By Abel's relation (@thm:ell-abel),
$$ z_1 + z_2 + z_3 \in \Lambda . $$ {#eq:ctor-collinear}
A vertical line meets $E_\Lambda$ at $\Phi(z)$, $\Phi(-z)$ and $O = \Phi(0)$, so @eq:ctor-collinear holds for every line.

Now compare with @def:glaw-group. For $P = \Phi(z)$ and $Q = \Phi(w)$, the third point $P * Q$ on their line is $\Phi(-z - w)$. The third point on the line through $O$ and $\Phi(u)$ is $\Phi(-u)$. Hence
$$ P + Q = O * (P * Q) = \Phi(z + w) . $$
The changes $Y = 2y$ for the short form, and $Y = 2y + a_1x + a_3$ in general, map lines to lines and fix $O$. So the same holds on any Weierstrass form (@fig:ctor-addition).

::: figure fig:ctor-addition {fig=t4-ctor-addition width=0.95}
Addition in two pictures, for $y^2 + y = x^3 - x$ in its lattice form. Left: the points $z_P$, $z_Q$ and $z_P + z_Q$ in the period parallelogram, with the vectors that add. Right: the real points $P$, $Q$ and the third point $P * Q$ on their chord, and $P + Q$ as the reflection of $P * Q$.
:::

Since $\wp$ is even and $\wp'$ is odd, $\Phi(-z) = (\wp(z), -\wp'(z))$ is the reflection $-P$ of $P = \Phi(z)$.

What this chapter adds is the way back, from a curve to its lattice (@sec:ctor-uniformization, @sec:ctor-periods), and its use for torsion, real points and maps.

::: check chk:ctor-recall
1. Which points $z$ of $\mathbb{C}/\Lambda$ have $\Phi(z)$ on the $X$-axis?
2. Three points of $E_\Lambda$ on a line have $z$-values $z_1$, $z_2$ and $z_3$. If $z_1 = z_2 = z$, what is $z_3$, and what does the line do at $\Phi(z)$?
3. Check that the discriminant of $y^2 = x^3 - x$ is $64$, and that its lattice form $Y^2 = 4X^3 - 4X$ has $g_2^3 - 27g_3^2 = 64$.
:::
