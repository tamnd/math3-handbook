---
title: From N5 to arithmetic
---

This section collects what N5 proved about lattices and the Weierstrass function, and it shows why the chord rule of Chapter 2 is addition on the torus. Nothing in it is new except the point of view.

## The lattice and its curve

A lattice $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$ is spanned by two complex numbers that are linearly independent over $\mathbb{R}$ (@def:ell-lattice). Its Weierstrass function $\wp(z) = \wp(z; \Lambda)$ is the sum of @def:ell-wp. It is even, it has the periods $\Lambda$, and its only poles are double poles at the points of $\Lambda$.

Its invariants are $g_2 = 60G_4$ and $g_3 = 140G_6$, with the Eisenstein series $G_k$ of @def:ell-eisenstein. We write $g_2(\Lambda)$ and $g_3(\Lambda)$ when the lattice matters. By @eq:ell-differential-equation,
$$ \wp'(z)^2 = 4\wp(z)^3 - g_2\wp(z) - g_3 . $$
So the point $(\wp(z), \wp'(z))$ lies on the curve
$$ E_\Lambda : \ Y^2 = 4X^3 - g_2X - g_3 , $$ {#eq:ctor-lattice-curve}
the elliptic curve of @def:ell-elliptic-curve, with the point $O$ at infinity. Its discriminant $g_2^3 - 27g_3^2$ is not $0$ by @prop:ell-distinct-roots.

The curve $E_\Lambda$ is a Weierstrass equation in the sense of Chapter 2 after one rescaling. Put $Y = 2y$ and $X = x$. Then $E_\Lambda$ becomes
$$ y^2 = x^3 - \tfrac14 g_2 x - \tfrac14 g_3 , $$
the short form $[0, 0, 0, -g_2/4, -g_3/4]$. For a short form $y^2 = x^3 + ax + b$ the discriminant of @def:glaw-discriminant is $-16(4a^3 + 27b^2)$. With $a = -g_2/4$ and $b = -g_3/4$ this is $-16(-g_2^3/16 + 27g_3^2/16) = g_2^3 - 27g_3^2$. So the two discriminants agree exactly.

The map $\Phi(z) = (\wp(z), \wp'(z))$ for $z \notin \Lambda$, with $\Phi(0) = O$, is a bijection from $\mathbb{C}/\Lambda$ onto $E_\Lambda$ (@prop:ell-torus-curve). The torus is the parallelogram with opposite sides glued (@def:ell-torus), and @fig:ctor-torus glues it in space.

::: figure fig:ctor-torus {fig=t4-ctor-torus width=0.95}
Left: a period parallelogram with sides $\omega_1$ and $\omega_2$. The two sides marked with one arrow are glued, and so are the two sides marked with two arrows. Middle: gluing the first pair gives a cylinder. Right: gluing the ends of the cylinder gives a torus in space, with the two marked circles coming from the sides of the parallelogram.
:::

## Addition is the chord rule

By @eq:ell-group-law the bijection $\Phi$ is an isomorphism of groups, $\Phi(z + w) = \Phi(z) + \Phi(w)$. Here the sum on the right is the chord and tangent law. N5 proved this through the addition theorem (@thm:ell-addition). Here is the reason in the language of Chapter 2.

Take a line $Y = mX + c$. A point $\Phi(z)$ with $z \notin \Lambda$ lies on it exactly when $h(z) = \wp'(z) - m\wp(z) - c$ vanishes. The function $h$ is elliptic, and its only poles are triple poles at the points of $\Lambda$. So it has order 3, and by @thm:ell-zeros-poles it has three zeros $z_1, z_2, z_3$ in a period parallelogram, counted with multiplicity. A double zero is a point where the line is tangent to the curve. By Abel's relation (@thm:ell-abel),
$$ z_1 + z_2 + z_3 \in \Lambda . $$ {#eq:ctor-collinear}
A vertical line $X = c$ meets $E_\Lambda$ where $\wp(z) = c$, that is, at $\Phi(z)$ and $\Phi(-z)$, and its third point is $O = \Phi(0)$. So @eq:ctor-collinear holds for every line: three points of $E_\Lambda$ on a line have $z$-values with sum in $\Lambda$.

Now compare with @def:glaw-group. For $P = \Phi(z)$ and $Q = \Phi(w)$, the third point $P * Q$ on their line is $\Phi(-z - w)$. The third point on the line through $O$ and $\Phi(u)$ is $\Phi(-u)$. Hence
$$ P + Q = O * (P * Q) = \Phi(z + w) . $$
The rescaling $Y = 2y$ maps lines to lines and fixes $O$, so the same holds on the short form. @fig:ctor-addition shows the two pictures side by side.

::: figure fig:ctor-addition {fig=t4-ctor-addition width=0.95}
Addition in two pictures, for $y^2 + y = x^3 - x$ in its lattice form. Left: the points $z_P$, $z_Q$ and $z_P + z_Q$ in the period parallelogram, with the vectors that add. Right: the real points $P$, $Q$ and the third point $P * Q$ on their chord, and $P + Q$ as the reflection of $P * Q$.
:::

The negative also matches. Since $\wp$ is even and $\wp'$ is odd, $\Phi(-z) = (\wp(z), -\wp'(z))$, the reflection of $\Phi(z)$ in the $X$-axis. This is $-P$ in Chapter 2.

## What this chapter adds

N5 started from a lattice and found a curve. The arithmetic of the earlier chapters starts from a curve, often with rational coefficients, in a general Weierstrass form. So this chapter answers four questions.

- Does every Weierstrass equation over $\mathbb{C}$ come from a lattice, and do the two j-invariants agree? Yes (@sec:ctor-uniformization).
- What do $E[n]$ and the Galois action on it look like? The torus answers at once (@sec:ctor-torsion).
- How do we find the lattice of a given curve, with many digits? By the AGM (@sec:ctor-periods).
- What do the real points and the maps between curves look like on the torus? Circles and multiplications (@sec:ctor-real, @sec:ctor-maps).

::: check chk:ctor-recall
1. Which points $z$ of $\mathbb{C}/\Lambda$ have $\Phi(z)$ on the $X$-axis?
2. Three points of $E_\Lambda$ on a line have $z$-values $z_1$, $z_2$ and $z_3$. If $z_1 = z_2 = z$, what is $z_3$, and what does the line do at $\Phi(z)$?
3. Check that the discriminant of $y^2 = x^3 - x$ is $64$, and that its lattice form $Y^2 = 4X^3 - 4X$ has $g_2^3 - 27g_3^2 = 64$.
:::
