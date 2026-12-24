---
title: Solutions
---

## Check yourself

::: answer chk:bder-frechet
1. Expand: $\lVert a + h \rVert^2 - \lVert a \rVert^2 - 2 a \cdot h = \lVert h \rVert^2$, which is $o(\lVert h \rVert)$. The map $h \mapsto 2 a \cdot h$ is linear, so it is $Df(a)$.
2. The map $\delta$ is linear, and $|\delta(f)| \le \lVert f \rVert_\infty$, so it is bounded. By part 2 of @ex:bder-linear-bilinear, $D\delta(f) = \delta$ for each $f$.
3. By @eq:bder-inverse-derivative with $A = I$, the derivative is $H \mapsto -H$. The Neumann series $(I + H)^{-1} = I - H + H^2 - \cdots$ has the same linear term, and the rest of the series has norm at most $\lVert H \rVert^2 / (1 - \lVert H \rVert)$.
:::

::: answer chk:bder-examples
1. Expand $(f + h)^3 = f^3 + 3 f^2 h + 3 f h^2 + h^3$. So $DF(f) h = 3 \int_0^1 f^2 h$, and the remainder is at most $(3 \lVert f \rVert_\infty + \lVert h \rVert_\infty) \lVert h \rVert_\infty^2$.
2. By @prop:bder-superposition with $g = \exp$, $DN(0) h = e^0 h = h$. So $DN(0)$ is the identity of $C[0, 1]$.
3. Let $q(\gamma, \eta) = \frac12 \int_0^1 \gamma' \cdot \eta' \, dt$. It is bilinear, and $|q(\gamma, \eta)| \le \frac12 \lVert \gamma' \rVert_\infty \lVert \eta' \rVert_\infty \le \frac12 \lVert \gamma \rVert_{C^1} \lVert \eta \rVert_{C^1}$. By @eq:bder-bilinear and the chain rule, $DE(\gamma) h = q(h, \gamma) + q(\gamma, h) = \int_0^1 \gamma' \cdot h'$.
:::

::: answer chk:bder-gateaux
1. For $t \ne 0$, $f(tu, tw)/t = u w^2 / (u^2 + w^2)$, so $\partial_v f(0) = u w^2 / (u^2 + w^2)$. It is not linear: the directions $(1, 0)$ and $(0, 1)$ give $0$, but their sum $(1, 1)$ gives $\frac12$.
2. For $v \ne 0$ the quotient $\lVert t v \rVert / t = (|t|/t) \lVert v \rVert$ is $\lVert v \rVert$ for $t > 0$ and $-\lVert v \rVert$ for $t < 0$. So the limit does not exist, and the norm has no directional derivative at $0$ in any direction $v \ne 0$.
3. The quotient is $\big( (f(0) + t h(0))^2 - f(0)^2 \big)/t = 2 f(0) h(0) + t h(0)^2$, so $\partial_h \delta(f) = 2 f(0) h(0)$.
:::

::: answer chk:bder-rules
1. Let $b(x, y) = x \cdot y$ on $\mathbb{R}^n$. By @cor:bder-product-rule the function $\gamma \cdot \gamma$ has the derivative $2 \gamma \cdot \gamma'$. It is the constant $1$, so its derivative is $0$.
2. By the product rule twice, $Df(A) H = H A^2 + A H A + A^2 H$.
3. The segment from $0$ to $x$ lies in the ball, which is convex. By @thm:bder-mean-value, $\lVert f(x) - f(0) \rVert \le 2 \lVert x \rVert < 2$.
:::

::: answer chk:bder-c1
1. For $x \ne 0$, $f'(x) = 2|x|$, and at $0$ the quotient $f(h)/h = |h|$ tends to $0$. So $f' = 2|x|$ is continuous, and $f$ is $C^1$. By @prop:bder-c1-strict, the strict derivative at $0$ is $f'(0) = 0$.
2. We have $(DF(f) - DF(g)) h = 2 \int_0^1 (f - g) h$, of absolute value at most $2 \lVert f - g \rVert_1 \lVert h \rVert_\infty$. For the reverse inequality let $h_n = \max(-1, \min(1, n(f - g)))$. Then $\lVert h_n \rVert_\infty \le 1$ and $|(f - g) h_n - |f - g|| \le 1/n$, so $2 \int (f - g) h_n \to 2 \lVert f - g \rVert_1$.
3. By @eq:bder-strict with $A = 0$, for $\varepsilon > 0$ there is $\delta > 0$ with $\lVert f(x) - f(x') \rVert \le \varepsilon \lVert x - x' \rVert$ for $x, x' \in B(a, \delta)$, $x \ne x'$.
:::

::: answer chk:bder-inverse
1. By @eq:bder-inverse-derivative-g, $g'(2) = 1/f'(g(2)) = 1/f'(1) = \frac14$.
2. For $a \ne 0$ the derivative $2a$ is invertible, and the local inverse is $\sqrt{y}$ for $a > 0$ and $-\sqrt{y}$ for $a < 0$. At $0$ there is none, since $f(x) = f(-x)$ and $f$ is not injective on any interval about $0$.
3. Since $F(0) = 0$, the local inverse has $G(0) = 0$, and $DG(0) = DF(0)^{-1}$. So $DG(0) c = \int_0^x c(s) \, ds$.
:::

::: answer chk:bder-implicit
1. For each $x$ the map $y \mapsto y^3 + y$ is increasing and onto $\mathbb{R}$, so there is exactly one $y = g(x)$. Since $D_2 F = 3 y^2 + 1 > 0$, @thm:bder-implicit-function at each point shows that $g$ is $C^1$, with $g'(x) = 1/(3 g(x)^2 + 1)$. So $g'(0) = 1$.
2. Here $D_2 F(0, 0) = 2y = 0$, which is not invertible. The solution set is $y = \pm x^{3/2}$ for $x \ge 0$. It has two points over each $x > 0$, so it is not a graph over the $x$-axis near $(0, 0)$.
3. With $x = 0.3473$ we get $3 x^2 - 3 = -2.638$, so $dx/dc = -1/(3x^2 - 3) = 0.379$.
:::

::: answer chk:bder-newton
1. Here $Df(A) S = AS + SA$. The step $S$ solves the Sylvester equation $AS + SA = C - A^2$, and the next iterate is $A + S$.
2. Here $r = \min(\rho, \frac18)$, and $0.1 < \frac18$. With $2\beta L = 4$ we get $\lVert x_1 - p \rVert \le 0.04$, $\lVert x_2 - p \rVert \le 0.0064$ and $\lVert x_3 - p \rVert \le 1.7 \cdot 10^{-4}$.
3. For $\lambda = 0$ the map $F(u) = Tu$ is linear with $DF(u) = T$. The step solves $T s = -T u$, so $s = -u$ and $u + s = 0$.
:::

## Exercises

::: solution exr:bder-linear-bilinear-maps
1. The map $L$ is linear, and $|L(f)| \le \lVert f \rVert_\infty \int_0^1 x \, dx = \frac12 \lVert f \rVert_\infty$. So $DL(f) = L$ with remainder $0$.
2. Expand: $Q(f + h) - Q(f) = f(0) h(1) + h(0) f(1) + h(0) h(1)$. So $DQ(f) h = f(0) h(1) + h(0) f(1)$, and the remainder $h(0) h(1)$ is at most $\lVert h \rVert_\infty^2$.
3. The map $P$ is bilinear with $|P(f, g)| \le \lVert f \rVert_\infty \lVert g \rVert_\infty$. By @eq:bder-bilinear, $DP(f, g)(h, k) = \int_0^1 (h g + f k)$, and the remainder $\int_0^1 h k$ is at most $\lVert (h, k) \rVert^2$.
:::

::: solution exr:bder-cube-integral
1. From $(f + h)^3 - f^3 - 3 f^2 h = 3 f h^2 + h^3$ the remainder is at most $(3 \lVert f \rVert_\infty + \lVert h \rVert_\infty) \lVert h \rVert_\infty^2$. The map $h \mapsto 3 \int f^2 h$ is linear with norm at most $3 \lVert f \rVert_\infty^2$.
2. We have $(DF(f) - DF(g)) h = 3 \int_0^1 (f^2 - g^2) h$, and $|f^2 - g^2| = |f + g| \, |f - g| \le (\lVert f \rVert_\infty + \lVert g \rVert_\infty) \lVert f - g \rVert_\infty$.
3. If $\int_0^1 f^2 h = 0$ for all $h$, then $h = f^2$ gives $\int_0^1 f^4 = 0$, so $f = 0$. Conversely $DF(0) = 0$. So $f = 0$ is the only critical point.
:::

::: solution exr:bder-gateaux-examples
1. For $w \ne 0$, $f(tu, tw)/t = u^2 w / (t^2 u^4 + w^2) \to u^2 / w$. For $w = 0$, $f(tu, 0) = 0$. The map $v \mapsto \partial_v f(0)$ is not linear: $(1, 1)$ gives $1$, but $(1, 0)$ and $(0, 1)$ give $0$. On the parabola $y = x^2$ with $x \ne 0$ we have $f = x^4 / (2 x^4) = \frac12$, so $f$ is not continuous at $0$.
2. Near $a = (1, 0)$, $|1 + t v_1| > |t v_2|$ and $1 + t v_1 > 0$ for small $t$, so $f(a + t v) = 1 + t v_1$, and the quotient is $v_1$. The map $v \mapsto v_1$ is linear and bounded. At $a = (1, 1)$ and small $t$, $f(a + tv) = \max(1 + t v_1, 1 + t v_2)$. This is $1 + t \max(v_1, v_2)$ for $t > 0$ and $1 + t \min(v_1, v_2)$ for $t < 0$. So $\partial_v f(1, 1)$ exists only when $v_1 = v_2$, and $f$ has no Gâteaux derivative at $(1, 1)$.
:::

::: solution exr:bder-chain-examples
1. The map is $\sin \circ F$ with $F(f) = \int_0^1 f^2$. By the chain rule and @ex:bder-square-integral its derivative is $h \mapsto 2 \cos\big( \int_0^1 f^2 \big) \int_0^1 f h$.
2. The map is $s \mapsto s^2$ after the linear map $f \mapsto \int_0^1 f$. Its derivative is $h \mapsto 2 \big( \int_0^1 f \big) \big( \int_0^1 h \big)$.
3. The map is the integral after $N(f) = e^f$. By @prop:bder-superposition, $DN(f) h = e^f h$, so the derivative is $h \mapsto \int_0^1 e^{f(x)} h(x) \, dx$.
:::

::: solution exr:bder-square-inverse
1. $(A + H)^2 - A^2 - (AH + HA) = H^2$, and $\lVert H^2 \rVert \le \lVert H \rVert^2$. The derivative is $2AH$ for the directions $H$ that commute with $A$. It is $2AH$ for all $H$ when $A$ commutes with all operators, for instance when $A = cI$.
2. By induction. The case $n = 1$ is $H \mapsto H$. For $n \ge 2$ write $A^n = A \cdot A^{n-1}$, and use the product rule for the composition: the derivative is $H A^{n-1} + A \sum_{k = 0}^{n - 2} A^k H A^{n - 2 - k}$, which is the claimed sum.
3. If $\operatorname{inv}$ is differentiable, the product rule applied to $A \operatorname{inv}(A) = I$ gives $H A^{-1} + A \, D\operatorname{inv}(A) H = 0$, so $D\operatorname{inv}(A) H = -A^{-1} H A^{-1}$. The computation assumes that the derivative exists. It finds the only candidate, but the existence needs the remainder bound of @prop:bder-inverse-operators.
:::

::: solution exr:bder-gateaux-discontinuous
1. A line through the origin is $x = 0$ or $y = mx$. The line $x = 0$ meets the parabola only at the origin. The line $y = m x$ meets it where $x^2 = m x$, at $x = 0$ and $x = m$.
2. Let $v \ne 0$. By part 1, the points $t v$ with $f(t v) = 1$ are at most one value $t_1 \ne 0$. For $0 < |t| < |t_1|$, $f(tv) = 0$, so $f(tv)/t \to 0$. The zero map is linear and bounded.
3. The points $(1/n, 1/n^2)$ tend to the origin, and $f = 1$ there, while $f(0) = 0$.
:::

::: solution exr:bder-mean-value-bound
1. Let $c = \cos(x + y)$ and $s = \sin(x - y)$. Then $Df(x, y) h = \frac12 \big( c (h_1 + h_2), \, -s (h_1 - h_2) \big)$, and
$$ |Df(x, y) h|^2 = \tfrac14 \big( c^2 (h_1 + h_2)^2 + s^2 (h_1 - h_2)^2 \big) \le \tfrac14 \big( (h_1 + h_2)^2 + (h_1 - h_2)^2 \big) = \tfrac12 |h|^2 . $$
So $\lVert Df \rVert \le 1/\sqrt2$. The plane is convex, so @thm:bder-mean-value gives $|f(p) - f(q)| \le |p - q|/\sqrt2$.
2. We have $f(1) - f(0) = (1, 1)$ and $f'(\xi) = (2\xi, 3\xi^2)$. The first coordinate forces $\xi = \frac12$, and then $3\xi^2 = \frac34 \ne 1$. The inequality holds: $|(1, 1)| = \sqrt2 \le \max_{[0, 1]} |f'| = \sqrt{13}$.
3. By @eq:bder-mean-value with $T = I$, $\lVert f(x) - f(x') - (x - x') \rVert \le \frac12 \lVert x - x' \rVert$. The triangle inequality gives both bounds.
:::

::: solution exr:bder-superposition-l1
1. If $N$ is differentiable at $0$, then $DN(0) h = \partial_h N(0)$ by @prop:bder-frechet-gateaux. Since $|\sin s - s| \le |s|^3/6$, we get $\lVert \sin(th)/t - h \rVert_1 \le t^2 \lVert h \rVert_\infty^3 / 6 \to 0$. So $\partial_h N(0) = h$.
2. The tent has base $2/n$ and height $\pi$, so $\lVert h_n \rVert_1 = \pi/n$. Since $s \ge \sin s$ for $s \ge 0$, the integrand $|\sin h_n - h_n|$ is $h_n - \sin h_n$. On each half of the tent substitute $s = h_n(x)$, with $|dx| = ds/(n\pi)$:
$$ \lVert \sin \circ h_n - h_n \rVert_1 = \frac{2}{n\pi} \int_0^\pi (s - \sin s) \, ds = \frac{2}{n\pi} \Big( \frac{\pi^2}{2} - 2 \Big) = \frac{\pi^2 - 4}{n\pi} . $$
3. The remainder of $N$ at $0$ in the direction $h_n$ is $\sin \circ h_n - h_n$. Its ratio to $\lVert h_n \rVert_1$ is $(\pi^2 - 4)/\pi^2 \approx 0.59$ for all $n$, while $\lVert h_n \rVert_1 \to 0$. So @eq:bder-frechet fails.
:::

::: solution exr:bder-strict-needed
1. $|f(x) - x| \le 2 x^2$, so $(f(x) - f(0))/x \to 1$.
2. For $x \ne 0$, $f'(x) = 1 + 4x \sin(1/x) - 2 \cos(1/x)$. At $x = 1/(2\pi n)$ this is $-1$, and at $x = 1/(2\pi n + \pi)$ it is $3$. An injective differentiable function on an interval is monotone, so its derivative has one sign. Each interval about $0$ contains points of both kinds, so $f$ is not injective there.
3. If $f$ had the strict derivative $1$ at $0$, then $|f(x) - f(x') - (x - x')| \le \frac12 |x - x'|$ near $0$, so $|f(x) - f(x')| \ge \frac12 |x - x'|$, and $f$ would be injective near $0$. This contradicts part 2. The hypothesis that fails is $C^1$: $f'$ is not continuous at $0$, since it takes the values $-1$ and $3$ arbitrarily near $0$.
:::

::: solution exr:bder-newton-compute
The program `newtonbvp` gives the following values; another program with the same grid gives the same digits.

1. The steps are $0.1395$, $1.045 \cdot 10^{-3}$, $6.02 \cdot 10^{-8}$ and about $10^{-16}$. The ratios $\lVert s_{k+1} \rVert / \lVert s_k \rVert^2$ are $0.054$ and $0.055$. The next ratio is meaningless, since the step is at the rounding level.
2. The values of $u(\tfrac12)$ are $0.1405449$ for $n = 49$, $0.1405406$ for $n = 99$ and $0.1405396$ for $n = 199$. The largest errors at the grid points are $5.69 \cdot 10^{-6}$, $1.42 \cdot 10^{-6}$ and $3.56 \cdot 10^{-7}$. Halving $h$ divides the error by $4$, so the error is of the order $h^2$.
3. On the grid with $n = 99$ the upper solution has $u(\tfrac12) = 4.0914$ for $\lambda = 1$, $2.8954$ for $\lambda = 2$ and $1.9751$ for $\lambda = 3$. For $\lambda = 1$ the starts $c x(1 - x)$ with $c \le 10$ lead to the lower solution, and those with $12 \le c \le 26$ lead to the upper one. For larger $c$ the method sometimes fails, for instance at $c = 28$. For $\lambda = 3$ the change happens between $c = 4$ and $c = 6$. As $\lambda$ grows the two solutions approach each other, and the starts that lead to the upper one move down.
4. For $\lambda = 4$ the iterates do not settle, and some of them grow large. From $u = 0$ the method converges for $\lambda = 3.513$, with $u(\tfrac12) = 1.164$, and fails for $\lambda = 3.514$. The two solutions meet near $\lambda = 3.5138$, where $DF$ is not invertible. For the differential equation the value is the solution of $\frac{\theta}{4} \tanh \frac{\theta}{4} = 1$ put into $\lambda = \theta^2 / (2 \cosh^2(\theta/4))$, which gives $\lambda = 3.5138$.
:::

::: solution exr:bder-lean
The lemma `IsBoundedBilinearMap.hasFDerivAt` gives the derivative, and `IsBoundedBilinearMap.deriv_apply` says that `h.deriv p q = b (p.1, q.2) + b (q.1, p.2)`, which is @eq:bder-bilinear.

```lean
import Mathlib

theorem bilinear_hasFDerivAt {𝕜 E F G : Type*} [NontriviallyNormedField 𝕜]
    [NormedAddCommGroup E] [NormedSpace 𝕜 E] [NormedAddCommGroup F] [NormedSpace 𝕜 F]
    [NormedAddCommGroup G] [NormedSpace 𝕜 G] {b : E × F → G}
    (h : IsBoundedBilinearMap 𝕜 b) (p : E × F) :
    HasFDerivAt b (h.deriv p) p :=
  h.hasFDerivAt p

example (p : ℝ × ℝ) :
    HasFDerivAt (fun q : ℝ × ℝ => q.1 * q.2)
      ((isBoundedBilinearMap_mul (𝕜 := ℝ) (A := ℝ)).deriv p) p :=
  bilinear_hasFDerivAt isBoundedBilinearMap_mul p
```
:::

::: solution exr:bder-global-inverse
1. As in Step 2 of the proof of @thm:bder-inverse-function, $\lVert D\varphi_y(x) \rVert = \lVert A^{-1}(A - Df(x)) \rVert \le \frac12$ for all $x$. The space $X$ is convex, so $\varphi_y$ is a contraction with constant $\frac12$ by @thm:bder-mean-value.
2. The space $X$ is complete, so by @thm:cmap-banach each $\varphi_y$ has exactly one fixed point, that is, $f(x) = y$ has exactly one solution. So $f$ is a bijection. Step 3 of the proof gives $\lVert x - x' \rVert \le 2\beta \lVert f(x) - f(x') \rVert$ for all $x, x'$, so $g$ is Lipschitz with constant $2\beta$.
3. Steps 5 and 6 of the proof apply at each point, since $Df(x)$ is invertible with $\lVert Df(x)^{-1} \rVert \le 2\beta$ by @prop:bder-inverse-operators.
4. For $f(x) = 2x + \sin x$ take $A = 2$, so $\beta = \frac12$ and $|f'(x) - 2| = |\cos x| \le 1 = 1/(2\beta)$. So $f$ is a bijection of $\mathbb{R}$. For $F(u) = u' + \frac14 \sin u$ take $A u = u'$, with $\beta \le 2$ as in @ex:bder-riccati. By @prop:bder-superposition, $DF(u) h - A h = \frac14 \cos(u) h$, and $\lVert \frac14 \cos(u) h \rVert_\infty \le \frac14 \lVert h \rVert_{C^1}$. So $\lVert DF(u) - A \rVert \le \frac14 \le 1/(2\beta)$. Hence $u' + \frac14 \sin u = c$, $u(0) = 0$ has exactly one solution for each $c \in C[0, 1]$.
:::

::: solution exr:bder-inverse-from-implicit
Let $F(y, x) = f(x) - y$ on the open set $Y \times U$. It is $C^1$, $F(f(a), a) = 0$, and $D_2 F(f(a), a) = Df(a)$ is invertible. @thm:bder-implicit-function, with the roles of $X$ and $Y$ exchanged, gives open sets $V_0 \ni f(a)$ and $W_0 \ni (f(a), a)$ and a $C^1$ map $g \colon V_0 \to X$ with $g(f(a)) = a$. For $(y, x) \in W_0$, $f(x) = y$ holds exactly when $y \in V_0$ and $x = g(y)$.

Choose open sets $V_1 \ni f(a)$ and $U_1 \ni a$ with $V_1 \times U_1 \subseteq W_0$. Let $V_2 = V_1 \cap V_0 \cap g^{-1}(U_1)$ and $U_2 = U_1 \cap f^{-1}(V_2)$. Both are open, since $f$ and $g$ are continuous, and they contain $f(a)$ and $a$. For $y \in V_2$ the pair $(y, g(y))$ lies in $W_0$, so $f(g(y)) = y$, and $g(y) \in U_2$. For $x \in U_2$ the pair $(f(x), x)$ lies in $W_0$, so $x = g(f(x))$. Hence $f$ maps $U_2$ bijectively onto $V_2$, with the inverse $g$. Here $D_1 F = -I$ and $D_2 F = Df$, so @eq:bder-implicit-derivative gives $Dg(y) = Df(g(y))^{-1}$.
:::

::: solution exr:bder-newton-schulz
1. By @eq:bder-inverse-derivative, $Df(B) S = -B^{-1} S B^{-1}$. The equation $Df(B) S = -f(B)$ reads $B^{-1} S B^{-1} = B^{-1} - A$, so $S = B - BAB$ and $N(B) = B + S = 2B - BAB$.
2. $I - A(2 B_k - B_k A B_k) = I - 2 A B_k + (A B_k)^2 = (I - A B_k)^2$.
3. Let $q = \lVert I - A B_0 \rVert < 1$. By part 2, $\lVert I - A B_k \rVert \le q^{2^k}$. Then $B_k - A^{-1} = -A^{-1}(I - A B_k)$ has norm at most $\lVert A^{-1} \rVert q^{2^k} \to 0$. Each step uses only products and sums of operators, and no inverse.
:::

::: solution exr:bder-bratu-contraction
1. Let $v = e^u$, which is continuous. The function $K v$ is $C^2$ with $-(Kv)'' = v$ and zero boundary values, as one checks by writing $Kv(x) = (1 - x) \int_0^x s v(s) \, ds + x \int_x^1 (1 - s) v(s) \, ds$ and differentiating twice.
2. For $u \in E$, $\lVert T u \rVert_\infty \le \frac18 \lVert e^u \rVert_\infty \le e^{0.15}/8 = 0.1452 \le 0.15$. For $u, v \in E$, the mean value theorem gives $|e^{u(x)} - e^{v(x)}| \le e^{0.15} |u(x) - v(x)|$, so $\lVert T u - T v \rVert_\infty \le \frac{e^{0.15}}{8} \lVert u - v \rVert_\infty$.
3. The set $E$ is closed in the Banach space $C[0, 1]$, so @thm:cmap-banach gives exactly one fixed point in $E$. The grid solution with $u(\tfrac12) = 0.1405$ is consistent with this, and the exact solution has $u(\tfrac12) = 0.140539$.
4. The kernel $G$ is not negative, and $e^u \ge 1$ for $u \ge 0$. So $u = K(e^u) \ge K(1) = x(1 - x)/2$.
:::

::: solution exr:bder-operator-exp
1. $\sum \lVert A^k \rVert / k! \le \sum \lVert A \rVert^k / k! = e^{\lVert A \rVert}$, and $L(X)$ is complete (@thm:nsp-bounded-continuous), so the series converges by @thm:nsp-absolute-series.
2. The power $(A + H)^k$ is the sum of the $2^k$ products of $k$ factors, each $A$ or $H$. The products with no $H$ give $A^k$, those with one $H$ give $P_k(A) H$, and the others have norm at most the corresponding term of $(a + t)^k$. Summing over $k$ with the weights $1/k!$ gives a remainder of norm at most $e^{a + t} - e^a - t e^a$, which is $o(t)$. The series $\sum P_k(A)/k!$ converges in $L(L(X))$, since $\lVert P_k(A) \rVert \le k a^{k - 1}$.
3. Each term $A^j H A^m - B^j H B^m$ with $j + m = k - 1$ is a telescoping sum of $j + m$ terms, each with one factor $A - B$, so its norm is at most $(k - 1) R^{k - 2} \lVert A - B \rVert \lVert H \rVert$. There are $k$ such terms. Then $\lVert D\exp(A) - D\exp(B) \rVert \le \sum_k \frac{k(k - 1)}{k!} R^{k - 2} \lVert A - B \rVert = e^R \lVert A - B \rVert$.
4. By part 2, $D\exp(0) = P_1(0) = I$, which is invertible. Apply @thm:bder-inverse-function at $0$.
5. If $AH = HA$, then $P_k(A) H = k A^{k - 1} H$, and $\sum_{k \ge 1} k A^{k - 1} H / k! = \exp(A) H$. Let $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $H = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$. Since $A^2 = 0$, only $P_1$, $P_2$ and $P_3$ contribute, and $D\exp(A) H = H + \frac12 (AH + HA) + \frac16 AHA$. Here $AH + HA = I$ and $AHA = A$, so
$$ D\exp(A) H = \begin{pmatrix} \frac12 & \frac16 \\ 1 & \frac12 \end{pmatrix} \ne \begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix} = (I + A) H = \exp(A) H . $$
:::

::: solution exr:bder-lyusternik-graves
1. Such an $r$ exists since $Df$ is continuous at $a$. Note that $\lVert R \rVert > 0$.
2. By the definition of the iteration, $Df(a)(x_{k+1} - x_k) = Df(a) R (y - f(x_k)) = y - f(x_k)$. So
$$ y - f(x_{k+1}) = y - f(x_k) - (f(x_{k+1}) - f(x_k)) = -\big( f(x_{k+1}) - f(x_k) - Df(a)(x_{k+1} - x_k) \big) . $$
If $x_k$ and $x_{k+1}$ lie in $\bar B(a, r)$, then @eq:bder-mean-value with $T = Df(a)$ gives $\lVert y - f(x_{k+1}) \rVert \le \frac{1}{2 \lVert R \rVert} \lVert x_{k+1} - x_k \rVert \le \frac12 \lVert y - f(x_k) \rVert$.
3. Let $d = \lVert y - f(a) \rVert$. By induction, $\lVert y - f(x_k) \rVert \le 2^{-k} d$ and $\lVert x_{k+1} - x_k \rVert \le \lVert R \rVert 2^{-k} d$. So $\lVert x_k - a \rVert \le 2 \lVert R \rVert d < r$, and all $x_k$ lie in the ball, which justifies the induction. The sequence is Cauchy, its limit $x$ lies in $\bar B(a, r)$, and $f(x) = \lim f(x_k) = y$ by continuity.
4. $Df(0) h = -h_3$, with the right inverse $R s = (0, 0, -s)$. So the image of each ball about $0$ contains an interval about $0$, as $f(0, 0, -s) = s$ also shows. The map is not injective near $0$: $f$ is $0$ on the whole surface $x_3 = x_1^2 + x_2^2$.
:::

::: solution exr:bder-kantorovich
1. Here $q'(t) = \gamma t - 1 < 0$ for $t < 1/\gamma$, $q(0) = \eta \ge 0$, and $t^* \le 1/\gamma$. Let $0 \le t_k \le t^*$, with $t_k < 1/\gamma$. Then $q(t_k) \ge 0$, so $t_{k+1} \ge t_k$. By convexity $0 = q(t^*) \ge q(t_k) + q'(t_k)(t^* - t_k)$, and division by $q'(t_k) < 0$ gives $t_{k+1} \le t^*$. So $(t_k)$ increases and is bounded by $t^*$. Its limit $s$ satisfies $q(s) = 0$ by continuity and $s \le t^*$, so $s = t^*$. (For $h = \frac12$ the bound $t_k < 1/\gamma$ holds since $t_k < t^*$, by part 4.)
2. For $k = 0$ both bounds hold, since $\lVert x_1 - x_0 \rVert = \eta = t_1$. Assume them up to $k$. Then $\lVert x_{k+1} - x_0 \rVert \le t_{k+1} < t^*$ and $\lVert Df(x_{k+1}) - Df(x_0) \rVert \le L t_{k+1}$, so by @prop:bder-inverse-operators $\lVert Df(x_{k+1})^{-1} \rVert \le \beta/(1 - \gamma t_{k+1})$. Since $f(x_k) + Df(x_k)(x_{k+1} - x_k) = 0$, the stronger mean value bound gives $\lVert f(x_{k+1}) \rVert \le \frac12 L (t_{k+1} - t_k)^2$. For the quadratic $q$ the same Taylor step is exact: $q(t_{k+1}) = \frac12 \gamma (t_{k+1} - t_k)^2$. So
$$ \lVert x_{k+2} - x_{k+1} \rVert \le \frac{\beta}{1 - \gamma t_{k+1}} \cdot \frac{L}{2} (t_{k+1} - t_k)^2 = \frac{q(t_{k+1})}{-q'(t_{k+1})} = t_{k+2} - t_{k+1} . $$
For the stronger mean value bound, apply the argument of @lem:bder-mean-value-curve to the set of $t$ with $\lVert \varphi(s) - \varphi(0) \rVert \le \psi(s) - \psi(0) + \varepsilon s + \varepsilon$ for $s \le t$, with $\varphi(t) = f(x + t d) - t Df(x) d$ and $\psi(t) = \frac12 L t^2 \lVert d \rVert^2$.
3. The bound $\lVert x_{k+1} - x_k \rVert \le t_{k+1} - t_k$ makes $(x_k)$ a Cauchy sequence, since $(t_k)$ converges. Its limit $p$ satisfies $\lVert p - x_0 \rVert \le t^*$, and $\lVert f(x_{k+1}) \rVert \le \frac12 L (t_{k+1} - t_k)^2 \to 0$ gives $f(p) = 0$.
4. For $h = \frac12$, $q(t) = \frac{\gamma}{2} (t - 1/\gamma)^2$, with the double root $t^* = 1/\gamma$. The Newton step for a square is $t_{k+1} - t^* = \frac12 (t_k - t^*)$, so $t^* - t_k = 2^{-k} t^*$.
:::
