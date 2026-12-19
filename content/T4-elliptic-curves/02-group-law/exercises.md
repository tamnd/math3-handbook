---
title: Exercises
---

::: exercise exr:glaw-double-three-five {level=1}
On $y^2 = x^3 - 2$ compute $2P$ for $P = (3, 5)$ with @eq:glaw-short-add. Check that it lies on the curve.
:::

::: exercise exr:glaw-37a-inverse {level=1}
On $y^2 + y = x^3 - x$ find the inverse of $(2, -3)$. Check that both points lie on the curve.
:::

::: exercise exr:glaw-delta-32a {level=1}
Compute $b_2$, $b_4$, $b_6$, $b_8$, $c_4$, $c_6$, $\Delta$ and $j$ for $y^2 = x^3 - x$. How many components does its real picture have?
:::

::: exercise exr:glaw-collinear-sum {level=1}
Show that three points $P$, $Q$, $R$ of $E(K)$ lie on one line, counted with multiplicity, exactly when $P + Q + R = O$. Deduce $P * Q = -(P + Q)$.
:::

::: exercise exr:glaw-lean-delta {level=1 lean=true}
In Mathlib a Weierstrass equation over a ring $R$ is a `WeierstrassCurve R`, and its discriminant `WeierstrassCurve.Δ` is defined as in @def:glaw-discriminant. Define the curve $y^2 = x^3 - x$ over $\mathbb{Q}$ and prove that its discriminant is 64, by unfolding the definitions and calling `norm_num`.
:::

::: exercise exr:glaw-37a-multiples {level=2}
On $y^2 + y = x^3 - x$ let $P = (0, 0)$. Starting from $2P = (1, 0)$ and $3P = (-1, -1)$ of @ex:glaw-37a-multiples, compute $4P$, $5P$ and $6P$ with @prop:glaw-formulas.
:::

::: exercise exr:glaw-xy-weierstrass {level=2}
Bring $y^2 + xy = x^3 - 1$ to the form $Y^2 = X^3 - 27c_4X - 54c_6$ by completing the square and the cube. Compute its discriminant and its j-invariant, and check that $\Delta$ changes by the factor that @prop:glaw-delta-scale predicts.
:::

::: exercise exr:glaw-j-zero-f7 {level=2}
Over $\mathbb{F}_7$ find all elliptic curves with $j = 0$ up to isomorphism over $\mathbb{F}_7$. Show that they are the curves $y^2 = x^3 + b$ with $b \in \{1, \dots, 6\}$, and count the points of each.
:::

::: exercise exr:glaw-order-f5 {level=2}
On $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$, show that $(0, 1)$ has order 9 by computing its multiples. Then find the orders of $(2, 1)$ and $(3, 4)$ without new computation.
:::

::: exercise exr:glaw-flex-order-three {level=2}
Let $E$ be an elliptic curve over $K$ and $P \in E(K)$ with $P \neq O$. Show that $P$ is a flex exactly when $3P = O$. Find the rational flexes of $y^2 = x^3 + 1$ and check the claim with @prop:glaw-e1-z6.
:::

::: exercise exr:glaw-sum-cubes-26 {level=2}
Since $26 = 3^3 + (-1)^3$, the cubic $u^3 + v^3 = 26$ has the rational point $(3, -1)$. Map it to the model of @prop:glaw-fermat-cubic, double it there, and map back. Show that 26 is the sum of the cubes of two positive rational numbers.
:::

::: exercise exr:glaw-assoc-thousand {level=2 compute=true}
Take 1000 random triples $A$, $B$, $C$ of multiples $kP$ of $P = (3, 5)$ on $y^2 = x^3 - 2$, with $-10 \le k \le 10$. Check $(A + B) + C = A + (B + C)$ with exact rational arithmetic. How many decimal digits does the $x$-coordinate of $30P$ have above and below the fraction bar?
:::

::: exercise exr:glaw-cayley-bacharach-distinct {level=3}
Let $K$ be a field with $2 \neq 0$, and let $F_1$ and $F_2$ be cubic forms over $K$ with no common factor that vanish together at nine distinct points of $\mathbb{P}^2(K)$. (a) Show that no four of the nine points lie on a line. (b) Show that no seven of them lie on a conic. In (b) pass to $\overline{K}$ and use @prop:cubc-bezout-conic. (c) Conclude that every cubic through eight of the points passes through the ninth.
:::

::: exercise exr:glaw-delta-scale {level=3}
Prove @prop:glaw-delta-scale. (a) Write each change as a shift, a shear and a scaling. (b) Compute how the $b_i$ change under each. (c) Deduce the rules for $c_4$, $c_6$ and $\Delta$ in every characteristic.
:::

::: exercise exr:glaw-j-classifies {level=3}
Complete the proof of @thm:glaw-j-classifies: for short forms with the same j-invariant and $ab \neq 0$ over an algebraically closed $K$, find $u$ with $u^4 = a/a'$ and $u^6 = b/b'$. Then show by an example that the statement fails over $\mathbb{Q}$ when $ab \neq 0$.
:::

::: exercise exr:glaw-real-circles {level=3}
Let $E$ be $y^2 = x^3 + ax + b$ over $\mathbb{R}$. Prove that $E(\mathbb{R})$ is $\mathbb{R}/\mathbb{Z}$ or $\mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$. (a) Show that the lattice $\Lambda$ of $E$ satisfies $\bar\Lambda = \Lambda$. (b) Show that the real points come from the $z$ with $\bar z - z \in \Lambda$. (c) Find this subgroup of $\mathbb{C}/\Lambda$ when $\Lambda$ is rectangular and when it is not. (d) Match the two cases with the sign of $\Delta$.
:::

::: exercise exr:glaw-poincare {level=4 source=poincare1901}
Poincaré used any rational point of a cubic as the starting point. Let $E$ be an elliptic curve over $\mathbb{Q}$ with zero $O$, and let $T \in E(\mathbb{Q})$. (a) Show that $P \oplus Q = T * (P * Q)$ makes $E(\mathbb{Q})$ an abelian group with zero $T$. (b) Show that $P \oplus Q = P + Q - T$, and that $P \mapsto P - T$ is an isomorphism from $(E(\mathbb{Q}), \oplus)$ to $(E(\mathbb{Q}), +)$. (c) Conclude that the structure of the group does not depend on the choice of zero.
:::

::: exercise exr:glaw-nagell {level=4 source=nagell1928}
Let $C$ be a nonsingular cubic with a rational point $P$ that is not a flex. (a) Show that the tangent at $P$ meets $C$ in a rational point $Q \neq P$. (b) Choose coordinates with $Q = [0 : 1 : 0]$, and show that $F = y^2L + yM + N$ with forms $L$, $M$, $N$ in $x$ and $z$ of degrees 1, 2 and 3. (c) Show that $4LF = (2Ly + M)^2 - G$ with $G = M^2 - 4LN$ of degree 4, and that $G$ vanishes at the point of $\mathbb{P}^1$ that corresponds to the line through $Q$ and $P$. (d) Let $\eta^2 = g(x)$ with a quartic $g$ that has a simple rational root $r$. Show that $x = r + 1/t$ turns it into a cubic in $t$, and bring that cubic to Weierstrass form.
:::
