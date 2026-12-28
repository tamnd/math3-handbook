---
title: The equation x + y = 1 in S-units
---

T2 stated without proof that $x + y = 1$ has finitely many solutions in $S$-units (@thm:unth-s-unit-equation). We now prove it, with explicit identities between powers and the geometry of the height on the group of $S$-units. The proof uses no approximation theorem.

Let $K$ be a number field of degree $d$, and $S$ a finite set of nonzero primes of $\mathcal{O}_K$. We write $M_S$ for the set of the infinite places of $K$ and the places of $S$. Absolute values are normalized as in @def:dbak-height, so that the product formula holds, and $d_v$ is the local degree. For a point $P = (a : b : c)$ over $K$ put $\lVert P\rVert_v = \max(\lvert a\rvert_v, \lvert b\rvert_v, \lvert c\rvert_v)$ and $h(P) = \frac1d\sum_v\log\lVert P\rVert_v$. By the product formula $h(P)$ does not depend on the choice of the coordinates.

::: theorem thm:dsun-s-unit (The S-unit equation) {lean="none: Mathlib has the unit theorem but neither S-units nor the height of points"}
The equation $x + y = 1$ has only finitely many solutions with $x, y \in \mathcal{O}_{K,S}^{\times}$.
:::

## The height as a gauge

For $u \in \mathcal{O}_{K,S}^{\times}$ let $\ell(u) = (\log\lvert u\rvert_v)_{v \in M_S}$. All other places give $\lvert u\rvert_v = 1$.

::: lemma lem:dsun-gauge (The height is a gauge) {lean="none: Mathlib has neither S-units nor the Weil height on them"}
1. For $u \in \mathcal{O}_{K,S}^{\times}$, $h(u) = \frac{1}{2d}\sum_{v\in M_S}\lvert\ell_v(u)\rvert$.
2. For each $T$ only finitely many $u \in \mathcal{O}_{K,S}^{\times}$ have $h(u) \leq T$.
3. $\ell(u) = 0$ exactly when $u$ is a root of unity, and $\ell(\mathcal{O}_{K,S}^{\times})$ is a lattice that spans the hyperplane $H$ of the vectors with coordinate sum $0$.

So $h$ is a norm on $H$, restricted to the lattice of the $S$-units modulo the roots of unity.
:::

::: proof
(1) By the product formula $\sum_v\ell_v(u) = 0$, so the positive parts and the negative parts have the same sum, and $h(u) = \frac1d\sum_v\max(0, \ell_v(u))$ is half of the sum of the absolute values. (2) is the theorem of Northcott (@thm:dbak-northcott), as all $u$ lie in $K$. (3) If $\ell(u) = 0$, then $h(u^n) = 0$ for all $n$, and by (2) two powers of $u$ agree, so $u$ is a root of unity. The converse follows from $\lvert\zeta\rvert_v^n = 1$. By (1) and (2) the image is discrete, so it is a lattice. Its rank is the rank $r_1 + r_2 - 1 + \lvert S\rvert = \lvert M_S\rvert - 1$ of @thm:unth-s-units, which is $\dim H$.
:::

@fig:dsun-hexagon shows this for $K = \mathbb{Q}$ and $S = \{2, 3\}$. Here $\pm2^a3^b$ has the height $\frac12(\lvert a\log2 + b\log3\rvert + \lvert a\rvert\log2 + \lvert b\rvert\log3)$, and the balls of this norm are hexagons.

::: figure fig:dsun-hexagon {fig=t8-dsun-hexagon width=0.8}
The solutions of $x + y = 1$ in $\{2, 3\}$-units, with $x = \pm2^a3^b$ drawn at the point $(a, b)$, as a ring for $x < 0$. The hexagons are the sets of height $\log 2$, $\log 4$ and $\log 9$.
:::

## Identities between three powers

For $N \geq 0$ and $m = 2N + 1$ put
$$ \begin{aligned} A_N(a, b) &= \sum_{k=0}^{N}\binom{3N+1}{k}\binom{2N-k}{N}a^{N-k}b^k, \\ B_N(a, b) &= (-1)^NA_N(b, a), \qquad C_N(a, b) = A_N(a + b, -b) . \end{aligned} $$

::: lemma lem:dsun-syzygy (Thue's identities) {lean="none: Mathlib has no approximants of Padé"}
Let $c = a + b$.

1. $A_Na^m + B_Nb^m = C_Nc^m$.
2. The sum of the absolute values of the coefficients is at most $2\cdot32^N$ for $A_N$ and $B_N$, and at most $2\cdot64^N$ for $C_N$.
3. $A_Na^mB_{N+1}b^{m+2} - A_{N+1}a^{m+2}B_Nb^m = k_N(abc)^m(a^2 + ab + b^2)$, with $k_N = (-1)^{N+1}\binom{2N+2}{N+1}\binom{3N+1}{N} \neq 0$.
:::

For $N = 0$ the identity is $a + b = c$, for $N = 1$ it is $(2a + 4b)a^3 - (4a + 2b)b^3 = (2a - 2b)c^3$, and for $N = 2$ we have $A_2 = 6a^2 + 21ab + 21b^2$ and $C_2 = 6a^2 - 9ab + 6b^2$. The program checks (1) and (3) for $N \leq 8$.

::: proof
Let $T$ be the space of triples $(A, B, C)$ of forms of degree $N$ with $Aa^m + Bb^m = Cc^m$. Put $a = 1$ and $b = -z$. Then $(A(1, -z), C(1, -z))$ lies in the space $V$ of the proof of @prop:dsun-pade-root, with $r = N$ and the exponent $m$ in place of $\frac13$. That proof gives $\dim V \leq 1$ here too: at its end, $(1-z)^mB_1$ has degree at least $m > N$ unless $B_1 = 0$. As $B$ is determined by $A$ and $C$, $\dim T \leq 1$.

The proof of part (1) of @prop:dsun-pade-root holds for every real exponent. For the exponent $m$ and $r = N$ it gives $X_N(z) = A_N(1, -z)$ and a polynomial $U_N$ such that $X_N - (1-z)^mU_N = z^mR(z)$ with $\deg R \leq N$ and $R(0) = (-1)^N\binom{3N+1}{N}$. In homogeneous form this is an element $(A_N, B', C')$ of $T$ with $B'(1, 0) = R(0)$ and $C'(1, 0) = A_N(1, 0)$.

Two substitutions map $T$ to itself. Exchanging $a$ and $b$ exchanges the first two forms. The substitution $(a, b) \mapsto (a + b, -b)$ maps $(a, b, c)$ to $(c, -b, a)$, and as $m$ is odd it exchanges the first and the third form. Each substitution is its own inverse, so it multiplies the elements of $T$ by $\pm1$. A comparison of the coefficients of $a^N$ shows that $B' = B_N$ and $C' = C_N$. This is (1).

(2) We have $\binom{3N+1}{k} \leq 2^{3N+1}$ and $\binom{2N-k}{N} \leq 4^N$. The forms $B_N$ and $A_N$ have the same coefficients up to sign, and the substitution in $C_N$ multiplies the bound by at most $2^N$.

(3) Call the left side $M$. It is $a^mb^m$ times a form. Since $Bb^m = Cc^m - Aa^m$, it is also $\pm a^mc^m$ times a form, and in the same way $\pm b^mc^m$ times a form. So $M = (abc)^mq$ with a quadratic form $q$. The two substitutions above multiply $M$ and $(abc)^m$ by $\pm1$, so $q(b, a) = \pm q(a, b)$ and $q(a + b, -b) = \pm q(a, b)$. For $q = \alpha a^2 + \beta ab + \gamma b^2$ the second condition with the sign $+$ forces $\beta = \alpha$, and with the sign $-$ it forces $\alpha = 0$ and $\beta = 2\gamma$. With the first condition only the multiples of $a^2 + ab + b^2$ remain. At $b = 0$, $q(1, 0) = -A_{N+1}(1, 0)B_N(1, 0) = k_N$.
:::

## The proof of the theorem

The plan of the proof: each solution has a direction in a space of fixed dimension. For two large solutions with nearly the same direction, Thue's identity of a suitable degree $N$ gives a number $\Delta_N$ that is too small for the product formula, so it is $0$. By part (3) of @lem:dsun-syzygy it is not $0$ for both $N$ and $N + 1$. Finitely many narrow cones cover all directions.

::: proof
A solution $(x, y)$ gives the point $P = (a : b : c) = (x : y : 1)$ with $a + b = c$. For $v \in M_S$ let $\alpha_v$, $\beta_v$, $\gamma_v$ be the logarithms of $\lvert a\rvert_v/\lVert P\rVert_v$, $\lvert b\rvert_v/\lVert P\rVert_v$ and $\lvert c\rvert_v/\lVert P\rVert_v$. They are at most $0$, and one of them is $0$. As one of $a, b, c$ is the sum or the difference of the other two, the middle one is at least $-d_v\log 2$ at an infinite place and $0$ at a finite place. By the product formula for $abc$,
$$ \frac1d\sum_{v\in M_S}(\alpha_v + \beta_v + \gamma_v) = -3h(P), \qquad \frac1d\sum_{v\in M_S}\sigma_v \leq -3h(P) + \log2 , $$ {#eq:dsun-small-sum}
where $\sigma_v$ is the least of $\alpha_v, \beta_v, \gamma_v$. Let $\lambda(P) \in \mathbb{R}^{3\lvert M_S\rvert}$ be the vector of the numbers $\alpha_v/d$, $\beta_v/d$, $\gamma_v/d$. The sum of the absolute values of its coordinates is $3h(P)$. For $h(P) > 0$ its direction is $u(P) = \lambda(P)/(3h(P))$.

*Step 1: the number $\Delta_N$.* Let $P' = (a' : b' : c')$ be a second solution, with $h(P') = \Lambda h(P)$, $\Lambda \geq 1$, and with $\lvert u(P) - u(P')\rvert_1 \leq \varepsilon = \frac{1}{100}$, where $\lvert\cdot\rvert_1$ is the sum of the absolute values of the coordinates. Then $\rho = \lambda(P') - \Lambda\lambda(P)$ has $\lvert\rho\rvert_1 \leq 3\varepsilon\Lambda h(P)$. For $N \geq 0$ put
$$ \Delta_N = A_Na^mb' - B_Nb^ma' = A_Na^mc' - C_Nc^ma' = C_Nc^mb' - B_Nb^mc' , $$
where $A_N = A_N(a, b)$ and so on. The three expressions agree by @lem:dsun-syzygy and $a' + b' = c'$.

*Step 2: an upper bound.* At a place outside $M_S$, $\lvert\Delta_N\rvert_v \leq 1$. Let $v \in M_S$, and use the expression with the two smallest of $\alpha_v, \beta_v, \gamma_v$, say $\alpha_v = \sigma_v$ and $\beta_v$. By part (2) of @lem:dsun-syzygy, $\lvert A_N\rvert_v \leq 2^{d_v}64^{Nd_v}\lVert P\rVert_v^N$ at an infinite place and $\lvert A_N\rvert_v \leq \lVert P\rVert_v^N$ at a finite place, and the same for $B_N$ and $C_N$. With $\alpha'_v = \Lambda\alpha_v + d\rho_{\alpha,v}$ and $\beta'_v = \Lambda\beta_v + d\rho_{\beta,v}$,
$$ \log\lvert\Delta_N\rvert_v \leq e_v + (3N+1)\log\lVert P\rVert_v + \log\lVert P'\rVert_v + \max(m\sigma_v + \Lambda\beta_v, m\beta_v + \Lambda\sigma_v) + d\lvert\rho_v\rvert_1 , $$
where $e_v = (N+1)d_v\log64$ at an infinite place, $e_v = 0$ at a finite place, and $\rho_v$ collects the three coordinates of $\rho$ at $v$. As $\beta_v \leq 0$, the maximum is at most $\min(m, \Lambda)\sigma_v$. Summing over $v$ and using @eq:dsun-small-sum and $\min(m, \Lambda) \leq 2N+1$ gives
$$ \frac1d\sum_v\log\lvert\Delta_N\rvert_v \leq (N+1)\log256 + h(P)\,F_N(\Lambda), \qquad F_N(\Lambda) = 3N + 1 + \Lambda(1 + 3\varepsilon) - 3\min(m, \Lambda) . $$
If $\Delta_N \neq 0$, the left side is $0$ by the product formula. So if $h(P) > 4\log256$ and $F_N(\Lambda) \leq -\frac{N+1}{4}$, then $\Delta_N = 0$.

*Step 3: a gap.* For $N = 0$, $\Delta_0 = ab' - ba'$ is not $0$ if $P' \neq P$. For $1 \leq \Lambda < \frac53$ we have $F_0(\Lambda) = 1.03\Lambda - 2 < -\frac14$. So two different solutions with $h(P) > 4\log256$ and $\lvert u(P) - u(P')\rvert_1 \leq \varepsilon$ have $\Lambda \geq \frac53$.

*Step 4: two neighbours.* Now $F_N(\Lambda) = \max\bigl(3N + 1 - 1.97\Lambda,\ 1.03\Lambda - 3N - 2\bigr)$. A short computation shows that $F_N(\Lambda) \leq -\frac{N+1}{4}$ and $F_{N+1}(\Lambda) \leq -\frac{N+2}{4}$ for $\frac{5N+7}{3} \leq \Lambda \leq \frac{8N+5}{3}$. For $N \geq 3$ these intervals cover $[\frac{22}{3}, \infty)$. So for $\Lambda \geq \frac{22}{3}$ and $h(P) > 4\log256$ we get $\Delta_N = \Delta_{N+1} = 0$ for some $N$. Then both vectors $(A_Na^m, B_Nb^m)$ and $(A_{N+1}a^{m+2}, B_{N+1}b^{m+2})$ are multiples of $(a', b')$. By part (3) of @lem:dsun-syzygy, $a^2 + ab + b^2 = 0$. Then $a$, $b$ and $c$ differ by roots of unity, against $h(P) > 0$.

*Step 5: the cover.* The directions $u(P)$ lie on the sphere $\lvert u\rvert_1 = 1$. Cover it by finitely many cubes of diameter at most $\varepsilon$ for $\lvert\cdot\rvert_1$ (@fig:dsun-cones). Suppose that one cube holds the directions of five solutions with $4\log256 < h(P_1) \leq \dots \leq h(P_5)$. Then by Step 3 $h(P_5)/h(P_1) \geq (\frac53)^4 > \frac{22}{3}$, which Step 4 excludes. So each cube holds at most four solutions with $h(P) > 4\log256$. The other solutions have $h(x), h(y) \leq h(P) \leq 4\log256$, and by @lem:dsun-gauge there are finitely many of them.
:::

::: figure fig:dsun-cones {fig=t8-dsun-cones width=0.85}
The proof of @thm:dsun-s-unit in a plane picture. Inside the circle of radius $4\log256$ there are finitely many solutions. For two solutions in one narrow cone with heights in the ratio $\Lambda$, the identities with $2N + 1$ near $\Lambda$ exclude the second one.
:::

The proof bounds the number of the solutions but not their heights, so it is not effective.

::: check chk:dsun-s-unit
1. Check the identity of @lem:dsun-syzygy for $N = 1$ at $a = 1$, $b = 2$.
2. Why can the proof not take $\Lambda$ near $1$ with $N \geq 1$, and how does Step 3 avoid this?
3. Which solutions does part (3) of @lem:dsun-syzygy allow, and why do they not harm the proof?
:::
