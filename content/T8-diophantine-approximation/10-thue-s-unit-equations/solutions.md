---
title: Solutions
---

## Check yourself

::: answer chk:dsun-opening
1. For $(5, 4)$: $125 + 100 - 160 - 64 = 1$. For $(-9, 5)$: $-729 + 405 + 450 - 125 = 1$.
2. The exponent is $\kappa = \frac{3n+2}4 = \frac{14}4 = 3.5$, which is below $4$.
3. No. The form is $c\,G_1^2G_2$ with the two different linear forms $G_1 = x + y$ and $G_2 = 2x + 3y$, so the case $s \geq 2$ applies, and every value $m \neq 0$ is taken finitely often.
:::

::: answer chk:dsun-effective
1. The left side is $x(\theta_j - \theta_k) + y(-\theta_i\theta_j + \theta_j\theta_k + \theta_i\theta_k - \theta_j\theta_k) = (\theta_j - \theta_k)(x - \theta_iy)$, the right side.
2. $\Gamma$ equals $\frac{(\theta_j - \theta_k)\beta_i}{(\theta_i - \theta_j)\beta_k}$. Here $\theta_j \neq \theta_k$, and $\beta_i \neq 0$ because the product of all $\beta_l$ is $m \neq 0$.
3. $\kappa = 3 - \frac1{100} = 2.99$.
:::

::: answer chk:dsun-solving
1. The conjugates are $1 + 4\theta_i - 2\theta_i^2 = -27.140\ldots$, $0.00628\ldots$ and $-5.8661\ldots$. Their product is $1$. Exactly: $\operatorname{N}(\varepsilon_2)$ is the resultant of $t^3 - 9t - 2$ and $1 + 4t - 2t^2$, which is $1$.
2. $\delta\beta_j/\beta_k = 1 + \Gamma$ is real and lies in $(\frac12, \frac32)$.
3. $\lvert a\rvert \leq 2$ and $\lvert b\rvert \leq 1$ give $5 \cdot 3 = 15$ pairs, and with the sign $30$ numbers.
:::

::: answer chk:dsun-hypergeometric
1. $X_1 = \binom{4/3}{0}\binom21 - \binom{4/3}{1}\binom11z = 2 - \frac43z$. With $(1-z)^{-1/3} = 1 + \frac z3 + \dots$ we get $U_1 = 2 + \frac23z - \frac43z = 2 - \frac23z$. At $z = \frac3{128}$, $N_1 = 128$, $X_1 = \frac{63}{32}$ and $U_1 = \frac{127}{64}$, so $a_1 = 4 \cdot 128 \cdot \frac{63}{32} = 1008$ and $b_1 = 5 \cdot 128 \cdot \frac{127}{64} = 1270$.
2. By the theorem of Dirichlet there are infinitely many $p/q$ with $\lvert\sqrt[3]2 - p/q\rvert < q^{-2}$. For $\kappa < 2$ and large $q$ this is less than $c\,q^{-\kappa}$.
3. In the choice of $j$: since the determinant is not $0$, the vectors $(a_r, b_r)$ and $(a_{r+1}, b_{r+1})$ are not both proportional to $(q, p)$, so $a_jp - b_jq \neq 0$ for one of them.
:::

::: answer chk:dsun-s-unit
1. $A_1 = 10$, $B_1 = -8$, $C_1 = -2$ and $c = 3$: $10 \cdot 1 - 8 \cdot 8 = -54 = -2 \cdot 27$.
2. For $N \geq 1$ and $\Lambda$ near $1$, $F_N(\Lambda)$ is near $3N - 0.97 > 0$, so Step 2 gives nothing. For $N = 0$ the number $\Delta_0 = ab' - ba'$ is not $0$ for $P' \neq P$, so no second identity is needed, and Step 3 gives $\Lambda \geq \frac53$.
3. The solutions with $a^2 + ab + b^2 = 0$, that is $a/b$ a primitive cube root of unity. Then $x$ and $y$ are roots of unity of height $0$, and they are among the small solutions.
:::

::: answer chk:dsun-counting
1. $(\frac19, \frac89)$, $(\frac89, \frac19)$, $(9, -8)$, $(-8, 9)$, $(\frac98, -\frac18)$ and $(-\frac18, \frac98)$.
2. Part (3): a computable bound for the heights turns a finite search into a proof. In practice the bound is far too large, and de Weger's reduction brings it down first.
3. Without it, $(kx, ky)$ with $k$ a product of the primes $p_i$ is a solution when $(x, y)$ is one, since $F(kx, ky) = k^nF(x, y)$. So there would be infinitely many.
:::

::: answer chk:dsun-more
1. No: $3 + (-3) = 0$ is a partial sum that is $0$.
2. $L_{1v} = X_1 + X_2 + X_3$, $L_{2v} = X_2$ and $L_{3v} = X_3$.
3. Its absolute value is $\frac{3 + \sqrt5}2 > 1$, and a root of unity has absolute value $1$.
:::

::: answer chk:dsun-abc
1. $\operatorname{rad}(1 \cdot 8 \cdot 9) = 6 < 9$.
2. $a = t^3$, $b = 1 - t^3$, $c = 1$: $\operatorname{rad}(abc) = t(1 - t^3)$ up to a constant, of degree $4$, and $\max \deg = 3 = 4 - 1$.
3. In the step from $a' = b' = 0$ to $a$ and $b$ constant. In characteristic $p$ the polynomial $t^p$ has the derivative $0$.
:::

::: answer chk:dsun-integral-points
1. Here $e_1 = 0$, $e_2 = 1$, $e_3 = -1$ and $D = (0 - 1)(0 + 1)(1 + 1) = -2$. So $d_i \in \{\pm1, \pm2\}$.
2. The points at infinity are the zeros of $x^3 - 2y^3$: the real direction $x = \sqrt[3]2\,y$ and two complex ones, three in all. So the curve has finitely many integral points, which is @thm:dsun-thue again.
3. The equation $u + v = 1$ comes from the identity $(w_1 - w_2) + (w_2 - w_3) = w_1 - w_3$, which needs three square roots. For a quadratic $f$ the curve $y^2 = f(x)$ can have infinitely many integral points, as Pell's equation shows.
:::

## Exercises

::: solution exr:dsun-six
A search gives $(1, 0)$, $(0, 1)$, $(-1, -1)$, $(2, -1)$, $(1, 3)$ and $(-3, -2)$. With $F = x^3 - 3xy^2 + y^3$,
$$ F(-y, x - y) = -y^3 + 3y(x - y)^2 + (x - y)^3 = x^3 - 3xy^2 + y^3 , $$
by expanding. The matrix of the map has the characteristic polynomial $t^2 + t + 1$, so its cube is the identity. The orbits are $(1, 0) \mapsto (0, 1) \mapsto (-1, -1)$ and $(2, -1) \mapsto (1, 3) \mapsto (-3, -2)$. The method of Section 10.3 shows that there are no other solutions.
:::

::: solution exr:dsun-two
Let $x = \pm2^a$ and $y = \pm2^b$. Both cannot be negative. If both are positive, both are less than $1$, so $a, b \leq -1$ and $2^a + 2^b \leq 1$ with equality only for $a = b = -1$. If $y < 0 < x$, then $2^a = 1 + 2^b$. For $b < 0$, $2^{a-b} = 2^{-b} + 1$ is odd and at least $3$, which is impossible. For $b > 0$ the right side is odd and at least $3$. So $b = 0$ and $a = 1$. The solutions are $(\frac12, \frac12)$, $(2, -1)$ and $(-1, 2)$.
:::

::: solution exr:dsun-ms-triple
Here $a = (t + 1)^2$, $b = -(t - 1)^2$ and $c = 4t$ are coprime, as their zeros $-1$, $1$, $0$ differ. $\operatorname{rad}(abc) = t(t - 1)(t + 1)$ has degree $3$, and $\max(\deg a, \deg b, \deg c) = 2 = 3 - 1$.
:::

::: solution exr:dsun-reducible
*Linear.* Let $F = cL^k$ with $L = ax + by$, $\gcd(a, b) = 1$. Choose $x_0, y_0$ with $ax_0 + by_0 = 1$. Then $(x_0 + tb, y_0 - ta)$ gives $L = 1$ and $F = c$ for every $t \in \mathbb{Z}$.

*Quadratic.* Let $F = cQ^k$ with $Q = ax^2 + bxy + ey^2$, $D = b^2 - 4ae > 0$ not a square. Then $a \neq 0$. Pell's equation $u^2 - Dv^2 = 1$ has infinitely many solutions (@thm:pell-existence). With $x = u - bv$ and $y = 2av$,
$$ Q(x, y) = a(u^2 - 2buv + b^2v^2) + 2abuv - 2ab^2v^2 + 4a^2ev^2 = a(u^2 - Dv^2) = a . $$
Different $v$ give different $y$, so $F = ca^k$ infinitely often.

*Cubic forms.* $(x - 2y)^3 = 1$ has the solutions $(1 + 2t, t)$. Conversely, a cubic form cannot be a constant times a power of a quadratic form, as $3$ is odd. So by @prop:dsun-thue-condition a cubic form that takes a value $m \neq 0$ infinitely often is $cL^3$.
:::

::: solution exr:dsun-catalan-small
$b = 0$ gives $2^a = 0$, and $a = 0$ gives $3^b = 2$: impossible. Let $a, b \geq 1$. Modulo $3$, $2^a \equiv -1$, so $a$ is odd. For $a = 1$ we get $b = 1$. For $a \geq 2$, modulo $4$ we get $3^b \equiv 1$, so $b = 2c$ is even, and $(3^c - 1)(3^c + 1) = 2^a$. Two powers of $2$ with the difference $2$ are $2$ and $4$, so $c = 1$, $b = 2$ and $a = 3$. The solutions are $(a, b) = (1, 1)$ and $(3, 2)$.
:::

::: solution exr:dsun-two-three-five
Let $a, b, c \geq 1$.

*$a = 1$.* Modulo $3$, $5^c \equiv 2$, so $c$ is odd. Modulo $8$, $5^c \equiv 5$, so $3^b \equiv 3$ and $b$ is odd. If $b \geq 2$, then modulo $9$, $5^c \equiv 2$, and as $5$ has order $6$ modulo $9$, $c \equiv 5 \pmod 6$. Then modulo $7$, $5^c \equiv 5^5 \equiv 3$, so $3^b \equiv 1$ and $6 \mid b$, against $b$ odd. So $b = 1$ and $c = 1$.

*$a \geq 2$.* Modulo $4$, $3^b \equiv 1$, so $b = 2\beta$ is even. Modulo $3$, $2^a \equiv 2^c$, so $a \equiv c \pmod 2$. If $c$ is odd, then $a \geq 3$ is odd, and modulo $8$ we get $1 \equiv 5$, which is false. So $c = 2\gamma$, and $(5^\gamma - 3^\beta)(5^\gamma + 3^\beta) = 2^a$. Write the factors as $2^s < 2^t$. Their sum $2 \cdot 5^\gamma$ is $2$ times an odd number, so $s = 1$, and $3^\beta + 1 = 2^{t-1}$. For odd $\beta$, $3^\beta + 1 \equiv 4 \pmod 8$, so $3^\beta + 1 = 4$ and $\beta = 1$. For even $\beta \geq 2$, $3^\beta + 1 \equiv 2 \pmod 8$, which is impossible. So $\beta = 1$, $t = 3$, $\gamma = 1$ and $a = 4$.

The solutions are $(1, 1, 1)$ and $(4, 2, 2)$: $2 + 3 = 5$ and $16 + 9 = 25$. With $a, b, c \geq 0$: $c = 0$ is impossible. For $a = 0$, modulo $4$ we need $3^b \equiv 0$, impossible. For $b = 0$, $5^c - 1 = 2^a$. For odd $c$, $5^c - 1 = 4(5^{c-1} + \dots + 1)$ with an odd sum, so $5^c - 1 = 4$ and $c = 1$. For even $c$, $5^{c/2} + 1 \equiv 2 \pmod 4$ divides $2^a$ and is larger than $2$, impossible. So only $(2, 0, 1)$, $4 + 1 = 5$, is added.
:::

::: solution exr:dsun-mod-nine
Cubes modulo $9$ are $0$, $1$ and $8$, so $2y^3 \in \{0, 2, 7\}$ modulo $9$. The differences $x^3 - 2y^3$ take the values $0, 1, 2, 3, 6, 7, 8$ modulo $9$, never $5$.
:::

::: solution exr:dsun-six-images
From $x + y = 1$ we get $\frac1x + \frac{x-1}x = 1$ and $\frac1y + \frac{y-1}y = 1$, with $S$-units on the left. The six values are the images of $x$ under the group of order $6$ generated by $x \mapsto 1 - x$ and $x \mapsto 1/x$. Fewer values occur when a map other than the identity fixes $x$: $1 - x = x$ gives $x = \frac12$, $1/x = x$ gives $x = -1$, $x/(x - 1) = x$ gives $x = 2$, and $1/(1 - x) = x$ or $(x - 1)/x = x$ give $x^2 - x + 1 = 0$. So the orbit $\{\frac12, 2, -1\}$ has three elements, and the orbit $\{\frac{1 \pm \sqrt{-3}}2\}$ has two, when $\sqrt{-3} \in K$.
:::

::: solution exr:dsun-golden
Let $\varphi = \frac{1 + \sqrt5}2$, and let $u'$ be the conjugate of $u$. Let $n = uu' = \pm1$ and $s = u + u' \in \mathbb{Z}$. Then $(1 - u)(1 - u') = 1 - s + n = \pm1$. For $n = 1$ we get $s \in \{1, 3\}$, and for $n = -1$, $s \in \{-1, 1\}$. The polynomial $t^2 - t + 1$ has no real root. The others give: $t^2 - 3t + 1$, the roots $\varphi^2$ and $\varphi^{-2}$; $t^2 - t - 1$, the roots $\varphi$ and $-\varphi^{-1}$; $t^2 + t - 1$, the roots $-\varphi$ and $\varphi^{-1}$. So there are six units: $\varphi^2, \varphi^{-2}, \varphi, -\varphi^{-1}, -\varphi, \varphi^{-1}$. For example, $1 - \varphi = -\varphi^{-1}$.
:::

::: solution exr:dsun-norm-two
Let $\mathfrak{p}$ have norm $2$, so $\mathcal{O}_K/\mathfrak{p} = \mathbb{F}_2$. A unit maps to a nonzero element, which is $1$. So $1 - u \in \mathfrak{p}$, and $1 - u$ is not a unit.
:::

::: solution exr:dsun-davenport
Let $n = \deg f \geq 1$ and $h = f^3 - g^2 \neq 0$. If $\deg h \geq 3n$, then $\deg h \geq \frac n2 + 1$. Otherwise $\deg g^2 = 3n$, so $\deg g = \frac{3n}2$. The polynomials $f^3$, $-g^2$ and $h$ are pairwise coprime, since a common factor of two of them divides $f$ and $g$. They are not all constant. By @thm:dsun-mason-stothers,
$$ 3n \leq \deg\operatorname{rad}(f^3g^2h) - 1 \leq n + \tfrac{3n}2 + \deg h - 1 , $$
so $\deg h \geq \frac n2 + 1$.
:::

::: solution exr:dsun-degenerate
$(2^k, -2^k, \frac12, \frac12)$ is a solution for every $k \in \mathbb{Z}$, with the partial sum $2^k - 2^k = 0$. By @thm:dsun-many there are only finitely many nondegenerate solutions, so all others have a partial sum $0$.
:::

::: solution exr:dsun-recurrence
The characteristic polynomial $t^2 - 2t + 3$ has the simple roots $\alpha, \bar\alpha = 1 \pm \sqrt{-2}$, and $u_n = (\alpha^n - \bar\alpha^n)/(2\sqrt{-2})$, so both coefficients are not $0$. The quotient $\alpha/\bar\alpha = \alpha^2/3 = \frac{-1 + 2\sqrt{-2}}3$ has the trace $-\frac23$, so it is not an algebraic integer and not a root of unity. Modulo $3$ the recurrence is $u_{n+2} \equiv 2u_{n+1}$, so $u_n \equiv 2^{n-1} \not\equiv 0$ for $n \geq 1$.
:::

::: solution exr:dsun-syzygy-two
From the definition, $A_2 = \binom70\binom42a^2 + \binom71\binom32ab + \binom72\binom22b^2 = 6a^2 + 21ab + 21b^2$, $B_2 = 21a^2 + 21ab + 6b^2$, and $C_2 = 6(a + b)^2 - 21(a + b)b + 21b^2 = 6a^2 - 9ab + 6b^2$. Multiplying $C_2$ by $(a + b)^5$ gives the coefficients $6, 21, 21, 0, 0, 21, 21, 6$ of $a^7, a^6b, \dots, b^7$. These are the coefficients of $A_2a^5 + B_2b^5$.

For part (3) with $N = 1$: $A_1 = 2a + 4b$, $B_1 = -4a - 2b$ and $k_1 = \binom42\binom41 = 24$. By the proof, $M = \kappa(abc)^3(a^2 + ab + b^2)$, and one value fixes $\kappa$. At $(a, b) = (1, 1)$: $M = 6 \cdot 48 - 48 \cdot (-6) = 576 = 24 \cdot 2^3 \cdot 3$. At $(1, -2)$, where $c = -1$: $M = (-6)(3)(-32) - 48 \cdot 0 = 576 = 24 \cdot 2^3 \cdot 3$ again.
:::

::: solution exr:dsun-abc-fermat
A solution with $d = \gcd(x, y)$ gives the coprime solution $(x/d, y/d, z/d)$, so let $x, y, z$ be coprime, $n \geq 4$. Then $\operatorname{rad}(x^ny^nz^n) \leq xyz < z^3$, and @eq:dsun-abc with $\varepsilon = \frac16$ gives $z^n < K z^{7/2}$ with $K = K_{1/6}$. So $z^{n - 7/2} < K$, which bounds $z$, and the coprime solutions are finitely many. As $z \geq 2$, also $2^{n - 7/2} < K$, so there is no solution for $n \geq n_0 = 4 + \log_2K$.
:::

::: solution exr:dsun-from-units
As in Section 10.2 we may take $F$ monic, with the roots $\theta_1, \dots, \theta_n$ in a field $L$ and $\beta_l = x - \theta_ly$. Since $\beta_1\cdots\beta_n = m$, each ideal $(\beta_l)$ of $\mathcal{O}_L$ divides $(m)$. Let $S$ be the set of the primes of $\mathcal{O}_L$ that divide $m\prod_{i\neq j}(\theta_i - \theta_j)$. Then all $\beta_l$ and $\theta_i - \theta_j$ are $S$-units. Take the indices $1, 2, 3$, possible as $n \geq 3$. Dividing @eq:dsun-siegel-identity by $(\theta_2 - \theta_3)\beta_1$ gives $u + v = 1$ with
$$ u = \frac{(\theta_1 - \theta_3)\beta_2}{(\theta_2 - \theta_3)\beta_1}, \qquad v = -\frac{(\theta_1 - \theta_2)\beta_3}{(\theta_2 - \theta_3)\beta_1} , $$
both $S$-units. By @thm:dsun-s-unit, $u$ takes finitely many values, and so does $\beta_2/\beta_1 = (t - \theta_2)/(t - \theta_1)$ with $t = x/y$ for $y \neq 0$. This map of $t$ is injective as $\theta_1 \neq \theta_2$, so $x/y$ lies in a finite set. As in the proof of @thm:dsun-thue, each fraction gives at most two solutions, and $y = 0$ gives at most two. With part (3) of @thm:dsun-bounds the proof gives a computable bound.
:::

::: solution exr:dsun-compute
The search finds ten equations: $1 + 1 = 2$, $1 + 2 = 3$, $1 + 3 = 4$, $1 + 8 = 9$, $2 + 9 = 11$, $3 + 8 = 11$, $1 + 11 = 12$, $11 + 16 = 27$, $1 + 32 = 33$ and $1 + 242 = 243$. By the count of Section 10.6 they give $3 + 6 \cdot 9 = 57$ pairs. The search proves only that there are at least $57$ solutions. A proof that the list is complete needs a bound for the solutions, for example by the method of de Weger.
:::

::: solution exr:dsun-lean
The theorem `Polynomial.flt` of Mathlib states Fermat's theorem for polynomials over a field $k$ in which $n \neq 0$. For $n \geq 3$ and nonzero $a$, $b$, $c$ with $a^n + b^n = c^n$, all three have `natDegree` $0$, if $a$ and $b$ are coprime. Its proof uses `Polynomial.abc`, the theorem of Mason and Stothers. The first part of its conclusion is the claim.

```lean
import Mathlib.NumberTheory.FLT.Polynomial

open Polynomial

example {a b c : ℚ[X]} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (hab : IsCoprime a b) (heq : a ^ 3 + b ^ 3 = c ^ 3) : a.natDegree = 0 := by
  exact (Polynomial.flt (k := ℚ) (by norm_num) (by norm_num) ha hb hc hab heq).1
```
:::
