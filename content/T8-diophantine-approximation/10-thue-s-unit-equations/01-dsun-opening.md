---
title: A curve with few lattice points
---

How many points with integer coordinates lie on the curve
$$ x^3 + x^2y - 2xy^2 - y^3 = 1 ? $$ {#eq:dsun-nine}
A search over the square $\lvert x\rvert, \lvert y\rvert \leq 400$ finds nine: $(1, 0)$, $(0, -1)$, $(-1, 1)$, $(-1, -1)$, $(2, -1)$, $(-1, 2)$, $(5, 4)$, $(4, -9)$ and $(-9, 5)$ (@fig:dsun-cubic). A search cannot show that there are no more points far out. This chapter proves that there are finitely many, and it gives a method that finds them all.

::: figure fig:dsun-cubic {fig=t8-dsun-cubic width=0.85}
The curve @eq:dsun-nine with its nine lattice points and its three asymptotes $x = \theta_iy$, where $\theta_1 = 1.2470$, $\theta_2 = -0.4450$ and $\theta_3 = -1.8019$ are the roots of $t^3 + t^2 - 2t - 1$.
:::

The left side of @eq:dsun-nine is $(x - \theta_1y)(x - \theta_2y)(x - \theta_3y)$. The numbers $\theta_k = 2\cos(2\pi k/7)$ generate the cubic field of discriminant $49$ of T2 (@ex:unth-real-cubic). Far out, one factor must be small, so the curve hugs its asymptotes.

Pell's equation $x^2 - 2y^2 = 1$ behaves differently (@fig:dsun-pell). It has infinitely many solutions. Up to sign there is one for each power of $3 + 2\sqrt2$ (@thm:pell-all-solutions).

## The size of a factor

On the hyperbola the small factor is of size $1/\lvert y\rvert$, and every quadratic irrational has infinitely many fractions with an error of order $1/y^2$ (@thm:cfr-error). On the cubic curve two factors are of size about $\lvert y\rvert$, so the third is of size $1/y^2$ and $\lvert\theta_i - x/y\rvert$ is of order $\lvert y\rvert^{-3}$. Liouville's bound for degree $3$ (@prop:dsie-liouville) permits errors of exactly this order. An exponent below $3$ is needed, and Thue's theorem of Section 7.6 has one.

Let $F(x, y) = a_0x^n + a_1x^{n-1}y + \dots + a_ny^n$ be a binary form with integer coefficients. For an integer $m \neq 0$ the equation $F(x, y) = m$ in integers $x, y$ is a **Thue equation** when $F$ is irreducible over $\mathbb{Q}$ and of degree $n \geq 3$.

::: theorem thm:dsun-thue (Thue's theorem on equations) {lean="none: Mathlib has no approximation theorem for algebraic numbers beyond Liouville's"}
Let $F$ be a binary form of degree $n \geq 3$ with integer coefficients that is irreducible over $\mathbb{Q}$, and let $m \neq 0$ be an integer. Then the equation $F(x, y) = m$ has only finitely many solutions in integers $x, y$.
:::

Plan of the proof:

1. Factor $F$ over $\mathbb{C}$ and take the root $\alpha_i$ with the smallest factor.
2. The other factors are of size about $\lvert y\rvert$, so this one is of order $\lvert y\rvert^{1-n}$.
3. If $\alpha_i$ is not real, $y$ is bounded.
4. If $\alpha_i$ is real, Thue's theorem forbids $x/y$ for large $\lvert y\rvert$.

::: proof
The coefficient $a_0$ is not $0$, since otherwise $y$ divides $F$. So $F(t, 1)$ is irreducible of degree $n$, and its roots $\alpha_1, \dots, \alpha_n$ are simple. Thus $F(x, y) = a_0(x - \alpha_1y)\cdots(x - \alpha_ny)$, and $\gamma = \min_{i\neq j}\lvert\alpha_i - \alpha_j\rvert$ is positive. Put $M = (\lvert m\rvert/\lvert a_0\rvert)^{1/n}$.

*Solutions with $y = 0$.* Then $a_0x^n = m$, which has at most two solutions.

*The smallest factor.* Let $(x, y)$ be a solution with $y \neq 0$, and let $i$ be an index with the smallest $\lvert x - \alpha_iy\rvert$. The product of the $n$ factors is $\lvert m\rvert/\lvert a_0\rvert$, so the smallest is at most $M$. So $\lvert x - \alpha_jy\rvert \geq \gamma\lvert y\rvert - M$ for $j \neq i$. Suppose that $\lvert y\rvert \geq 2M/\gamma$. Then each of the other $n - 1$ factors is at least $\gamma\lvert y\rvert/2$, and
$$ \lvert x - \alpha_iy\rvert \leq \frac{\lvert m\rvert}{\lvert a_0\rvert}\Bigl(\frac2{\gamma\lvert y\rvert}\Bigr)^{n-1} = \frac{c_1}{\lvert y\rvert^{n-1}} , \qquad c_1 = \frac{2^{n-1}\lvert m\rvert}{\lvert a_0\rvert\gamma^{n-1}} . $$ {#eq:dsun-small-factor}

*A root that is not real.* If $\alpha_i \notin \mathbb{R}$, then $\lvert x - \alpha_iy\rvert \geq \lvert\operatorname{Im}\alpha_i\rvert\lvert y\rvert$, since $x$ and $y$ are real. With @eq:dsun-small-factor this gives $\lvert y\rvert^n \leq c_1/\lvert\operatorname{Im}\alpha_i\rvert$.

*A real root.* Let $\alpha_i \in \mathbb{R}$. It has degree $n$, so it is irrational. Write $x/y = p/q$ in lowest terms with $q \geq 1$, so that $q \leq \lvert y\rvert$. Then @eq:dsun-small-factor gives $\lvert\alpha_i - p/q\rvert \leq c_1\lvert y\rvert^{-n} \leq c_1q^{-n}$. Take $\varepsilon = \frac{n-2}4$ in @thm:dsie-thue, with the exponent $\kappa = \frac n2 + 1 + \varepsilon = \frac{3n+2}4 < n$. If $q^{n-\kappa} > c_1$, then $\lvert\alpha_i - p/q\rvert < q^{-\kappa}$, and only finitely many fractions do this. The fractions with $q^{n-\kappa} \leq c_1$ and $\lvert\alpha_i - p/q\rvert \leq c_1$ are finite in number, too. So the fractions $x/y$ of the solutions lie in a finite set.

*Each fraction gives few solutions.* The solutions with $x/y = p/q$ are $(kp, kq)$ with an integer $k \neq 0$ and $k^nF(p, q) = m$, so at most two values of $k$ occur.

If $\lvert y\rvert < 2M/\gamma$, then $x$ is bounded too, as the smallest factor is at most $M$. This proves the theorem.
:::

The proof is not effective, because Thue's theorem on approximation gives no bound for the exceptional fractions (@sec:dsie-ineffective). Section 10.2 removes this defect.

## Reducible forms

What if $F$ is reducible, or of degree $1$ or $2$?

::: proposition prop:dsun-thue-condition (When a form takes a value infinitely often) {lean="none: Mathlib has no theorem on the integer values of binary forms"}
Let $F \neq 0$ be a binary form of positive degree with integer coefficients. The equation $F(x, y) = m$ has finitely many integer solutions for every integer $m \neq 0$, except in two cases:

1. $F$ is a constant times a power of a linear form;
2. $F$ is a constant times a power of an indefinite quadratic form that is irreducible over $\mathbb{Q}$.

In both cases there is an $m \neq 0$ with infinitely many solutions.
:::

::: proof
*The two cases.* If $F = cL^k$ with $L = ax + by$ and $\gcd(a, b) = 1$, then $L = 1$ infinitely often, by Bézout's identity. If $F = cQ^k$, then Pell's equation gives infinitely many solutions of $Q(x, y) = a$, where $a$ is the coefficient of $x^2$. @exr:dsun-reducible asks for this computation.

*All other forms.* Factor $F = c\,G_1^{e_1}\cdots G_s^{e_s}$, where $c$ is an integer and the $G_j$ are irreducible primitive forms with integer coefficients, no two proportional (@thm:pring-gauss-lemma). For a solution of $F(x, y) = m$ each $G_j(x, y)$ divides $m$. So it suffices to show that each system $G_j(x, y) = m_j$ ($j = 1, \dots, s$) with given $m_j \neq 0$ has finitely many solutions.

- Some $G_j$ has degree at least $3$. Then @thm:dsun-thue applies to $G_j$.
- $s \geq 2$. Two of the forms, $G$ and $H$, of degrees $d$ and $e$, have no common zero on the unit circle, so $\max(\lvert G\rvert, \lvert H\rvert) \geq \delta > 0$ there. At the distance $r$ from $0$ we get $r^d\delta \leq \lvert G\rvert$ or $r^e\delta \leq \lvert H\rvert$, so $r$ is bounded.
- $F = cG^k$ with a definite form $G$ of degree $2$. Then $\lvert G\rvert \geq \delta > 0$ on the circle, and again $r$ is bounded.

The forms not covered are exactly the two cases.
:::

So $xy(x + y)$ and $x^2(x^2 - 2y^2)$ take each value $m \neq 0$ only finitely often, while $(x - 2y)^3$ takes the value $1$ infinitely often.

::: example ex:dsun-nine (The nine solutions)
The equation @eq:dsun-nine has exactly the nine solutions listed above. Ljunggren stated this in 1942, and Baulin proved it with a $p$-adic method; see [@bennett2001b, Section 1], where $y$ has the opposite sign. The method of Section 10.3, with the fundamental units $\theta$ and $1 + \theta$ of @prop:unth-real-cubic, gives it too, after a direct search for small $\lvert y\rvert$. The equation is the case $n = 0$ of the family $x^3 - (n - 1)x^2y - (n + 2)xy^2 - y^3 = 1$ that Thomas studied [@thomas1990].
:::

The substitution $(x, y) \mapsto (y, -x - y)$ of order $3$ does not change the left side of @eq:dsun-nine. So the solutions come in three groups of three, such as $(5, 4) \mapsto (4, -9) \mapsto (-9, 5)$.

::: check chk:dsun-opening
1. Check that $(5, 4)$ and $(-9, 5)$ solve @eq:dsun-nine.
2. Which exponent of Thue's theorem does the proof of @thm:dsun-thue use for $n = 4$? Is it below $4$?
3. Does $(x + y)^2(2x + 3y)$ take some value $m \neq 0$ infinitely often? Say which case of the proof of @prop:dsun-thue-condition applies.
:::
