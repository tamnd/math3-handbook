---
title: Solutions
---

## Check yourself

::: answer chk:otex-opening
1. The constant extension gives $C = \lambda(D) = 4\pi$. For $F = f(z') g(z_n)$ the constant is $\lVert g \rVert^2$, and its least value is $1 / K_D(0, 0)$. A function in $A^2(D)$ extends over the point 1. So $K_D$ is the kernel of the disc $D(1, 2)$, and $K_D(0, 0) = \frac{1}{\pi} \cdot \frac{4}{(4 - 1)^2} = \frac{4}{9\pi}$. This gives $C = \frac94 \pi$. No smaller $C$ works: for almost all $z'$ we have $\lvert f(z') \rvert^2 \le K_D(0, 0) \int_D \lvert F(z', \cdot) \rvert^2 \, d\lambda$, and we integrate over $z'$.
2. If the integral of $\lvert F \rvert^2$ is finite, then $F(z', \cdot) \in A^2(\mathbb{C})$ for almost all $z'$. By @eq:hsev-l2-mean on large discs this space is $\{0\}$. So $f = F(\cdot, 0) = 0$. For $f \ne 0$ no extension has a finite norm.
:::

::: answer chk:otex-statement
1. There is $F \in \mathcal{O}(D)$ with $F(0) = 1$ and $\int_D \lvert F \rvert^2 \, d\lambda \le \pi / c_D(0)^2$.
2. Let $V$ be the given function on $D \setminus \{0\}$. It is subharmonic there. At $\frac12$ it tends to $-\infty$, since $v \le 0$. At 0 it is at most a constant plus $\varepsilon \log \lvert z \rvert$, so it tends to $-\infty$ too. At the circle $\lvert z \rvert = 1$ its upper limits are at most 0, because $\lvert z - \frac12 \rvert \le \frac32$. So $V \le 0$ by the maximum principle, and $\varepsilon \to 0$ gives $v \le \log \lvert z \rvert$ for $z \ne 0$. At 0 the value of $v$ is $-\infty$, as in part 1 of @prop:otex-green.
3. In general no. On the ball of @ex:otex-ball the functions $1 + \varepsilon w$ with small $\varepsilon$ also have a square norm less than $\pi^2$. If the bound is the least possible norm, then $F$ is unique, because the extensions form a closed affine subspace.
:::

::: answer chk:otex-functions
1. $s(2) = 1 + e^{-2} = 1.13534$. So $h(2) = -0.1269$ and $g(2) = -0.1269 + \log(1 - e^{-2}) = -0.2723$.
2. $h(t) \to \infty$ and $s'(t) \to 0$. The proof uses only the values for $t \ge t_0$, and there all functions are bounded on each bounded interval.
3. $h_T$ is constant for $t \ge T + 1$, so the integrand is a positive constant there. For $h$ the integrand is $s(t)$, which tends to $\infty$. So the integral is infinite too.
:::

::: answer chk:otex-two-weights
1. The integral of $\lvert \alpha \rvert_\varphi^2 e^{-\varphi}$ is finite, and $L^2(\Omega, \varphi) = L^2(\Omega, \varphi - \psi)$. A third place is $N < \infty$, which allows us to subtract $N$.
2. The square $\lvert \alpha + u \, \bar\partial \psi \rvert_\varphi^2$ then has the mixed term $2 \operatorname{Re} \langle \alpha, u \, \bar\partial \psi \rangle_\varphi$. We can bound it only with a loss, and then the constant is not sharp.
3. $u = \chi - P \chi$, where $P$ is the orthogonal projection of $L^2(\Omega, \varphi)$ onto its holomorphic functions.
:::

::: answer chk:otex-proof
1. On $S$ we have $G = -\infty$ and $t = \infty$, so $\Phi = -\infty$ there. @thm:otex-two-weight needs a smooth weight.
2. $h_T$ is constant for large $t$. So the weight in @eq:otex-left contains the full factor $e^t$, which is at least $C \lvert z_n \rvert^{-2}$.
3. In the second factor of $E_T$: the change of variables from $\zeta$ to $\omega$ gives $\lvert \zeta'(0) \rvert^2 = c_D(0)^{-2}$.
4. The least number is $\pi^n$, the volume. The corollary needs $R \ge 2 \sqrt n$ and gives $(4 \pi n)^n$. The steps of its proof with $D = \Delta$ give $\pi^n$.
:::

::: answer chk:otex-suita
1. We defined $G_D$ as a supremum. The proof of the theorem uses $G \le 0$ and the behavior at the pole, but no boundary values.
2. Yes. As in the check question on $\Delta \setminus \{ \frac12 \}$, the point that we take out changes neither Green's function nor the kernel. So both sides are the same as for $\Delta$.
3. Let $T(z) = r/z$. This is a biholomorphic map of $A$ onto itself, and $v \mapsto v \circ T$ sends $\mathcal{G}_{T(a)}$ onto $\mathcal{G}_a$. So $G_A(z, a) = G_A(T(z), T(a))$ and $c_A(a) = \lvert T'(a) \rvert \, c_A(r/a)$ with $\lvert T'(a) \rvert = r / \lvert a \rvert^2$.
:::

::: answer chk:otex-siu
1. The number is $\frac2m \lfloor \frac m2 \rfloor$. This gives $0, 1, \frac23, 1$.
2. $E_0(\varphi) = \Omega$, since $\nu \ge 0$. The set $\{ \nu(\varphi, x) > 0 \}$ need not be analytic: in @ex:otex-dense it contains all $a_j$, but it is not $\Delta$.
3. In @eq:otex-siu-sets. The loss in the Lelong numbers is $\frac{2n}{m}$, and it must tend to 0. The constants in @eq:otex-demailly do not change a Lelong number, but the radius $r$ of the ball enters with the factor $\frac{2n}{m}$.
:::

::: answer chk:otex-multiplier
1. $(z_1^2)$. By the integrals of @ex:otex-phi-m in $z_1$ and Tonelli's theorem $z_1^2$ is in the ideal. If $f$ is in the ideal, then $f(\cdot, z_2)$ is divisible by $z_1^2$ for almost all $z_2$ near 0, and then for all.
2. $\log(\lvert z_1 \rvert^2 + \lvert z_2 \rvert^2)$ has the integrable $e^{-\varphi} = \lvert z \rvert^{-2}$. For $2 \log \lvert z_1 \rvert$ the function $e^{-\varphi} = \lvert z_1 \rvert^{-2}$ is not integrable.
3. It forces the germ of $u$ at $x$ into $\mathfrak{m}_x^{k+1}$. So $F$ and $f$ have the same Taylor polynomial of degree $k$ at $x$.
:::

::: answer chk:otex-variation
1. With $C r^2$ the mean of $\log N$ is at most $\log(C/\pi)$. This number does not tend to 0 for $r \to 0$, and the inequality for the means has an error.
2. $\Omega_t$ is the disc with the radius $e^{\operatorname{Re} t}$. So the value is $-\log \pi - 2 \operatorname{Re} t$, a harmonic function.
3. It is $-\log(\pi (1 + \lvert t \rvert^2))$. By @eq:plsh-levi-chi or by hand $\partial_t \bar\partial_t$ of it is $-(1 + \lvert t \rvert^2)^{-2} < 0$. So it is not subharmonic, and by @thm:otex-berndtsson $\Omega$ is not pseudoconvex.
:::

## Exercises

::: solution exr:otex-disc-two
Here $D = D(0, 2)$, so $c_D(0) = \frac12$ by @ex:otex-disc, and the constant is $4 \pi$. Let $\Omega = \Delta^{n-1} \times D(0, 2)$ and $f = 1$. By @ex:otex-product each extension $F$ has $\int_\Omega \lvert F \rvert^2 \, d\lambda \ge 4 \pi \int_{\Omega'} \lvert f \rvert^2 \, d\lambda$. So no smaller number works.
:::

::: solution exr:otex-capacity-disc
The map $T(z) = (z - b) / R$ sends $D$ onto $\Delta$. The functions $v$ in the set $\mathcal{G}_{T(a)}$ of $\Delta$ and the functions $v \circ T$ in the set $\mathcal{G}_a$ of $D$ correspond to each other. So $G_D(z, a) = G_\Delta(T(z), T(a))$. Since $\lvert T(z) - T(a) \rvert = \lvert z - a \rvert / R$, @eq:otex-disc-capacity gives
$$ c_D(a) = \frac1R \, c_\Delta \Bigl( \frac{a - b}{R} \Bigr) = \frac{1}{R} \cdot \frac{1}{1 - \lvert a - b \rvert^2 / R^2} = \frac{R}{R^2 - \lvert a - b \rvert^2} . $$
For $b = \frac12$ and $R = 1$ we get $c_D(0) = \frac43$ and $\pi / c_D(0)^2 = \frac{9}{16} \pi$. This is less than $\lambda(D) = \pi$. So the constant extension is not the best one here.
:::

::: solution exr:otex-lelong-three
By @ex:otex-lelong the first number is the order of $z^2 w$ at 0, which is 3. For the second function let $\lvert z \rvert^2 + \lvert w \rvert^2 \le r^2$ with $r \le 1$. The maximum of $\lvert z \rvert^2 + \lvert w \rvert^4$ is $r^2$, so $S(r) = 2 \log r$, and the number is 2. The third function has the value 0 at 0, so its number is 0.

At a point $(0, w)$ with $w \ne 0$ the order of $z^2 w$ is 2. At $(z, 0)$ with $z \ne 0$ it is 1. At points with $z w \ne 0$ it is 0. So $E_1 = \{ z w = 0 \}$, $E_2 = \{ z = 0 \}$ and $E_3 = \{ 0 \}$. All three are analytic, as @thm:otex-siu says.
:::

::: solution exr:otex-three-log
For $x \ne 0$ the function $\lvert z \rvert^{-3}$ is bounded near $x$, so the ideal is $\mathcal{O}_x$. At 0 a germ $f \not\equiv 0$ of order $k$ satisfies $c \lvert z \rvert^k \le \lvert f \rvert \le C \lvert z \rvert^k$ with $c > 0$. In polar coordinates
$$ \int_{\lvert z \rvert < s} \lvert z \rvert^{2k - 3} \, d\lambda = 2 \pi \int_0^s \varrho^{2k - 2} \, d\varrho $$
is finite exactly for $k \ge 1$. So $\mathcal{I}(3 \log \lvert z \rvert)_0 = (z)$. This agrees with the number $\lfloor \frac32 \rfloor = 1$ of Section 12.8.
:::

::: solution exr:otex-conformal
Let $v$ be in the set $\mathcal{G}_{\Phi(a)}$ of $D'$. By part 5 of @prop:plsh-calculus $v \circ \Phi$ is subharmonic, and it is at most 0. For $z \ne a$ near $a$
$$ v(\Phi(z)) - \log \lvert z - a \rvert = \bigl( v(\Phi(z)) - \log \lvert \Phi(z) - \Phi(a) \rvert \bigr) + \log \Bigl\lvert \frac{\Phi(z) - \Phi(a)}{z - a} \Bigr\rvert . $$
The first term is bounded above. The second tends to $\log \lvert \Phi'(a) \rvert$, and $\Phi'(a) \ne 0$. So $v \circ \Phi \in \mathcal{G}_a$. The inverse map gives the other direction. Hence $G_D(z, a) = G_{D'}(\Phi(z), \Phi(a))$. We subtract $\log \lvert z - a \rvert$ and let $z \to a$. The same splitting gives $c_D(a) = c_{D'}(\Phi(a)) \, \lvert \Phi'(a) \rvert$.

By @thm:berg-transform $K_D(a, a) = \lvert \Phi'(a) \rvert^2 \, K_{D'}(\Phi(a), \Phi(a))$. So the quotient $c^2 / (\pi K)$ is the same at $a$ and at $\Phi(a)$. If $D$ is simply connected, then @thm:rmt-riemann-mapping gives a biholomorphic map from $D$ onto $\Delta$. By @ex:otex-disc-equality the quotient is 1 on $\Delta$.
:::

::: solution exr:otex-ellipsoid
The slice $w = 0$ is $\Delta$. The set $\Omega$ and the function 1 do not change under the rotations $w \mapsto e^{i\theta} w$. As in @ex:otex-ball the mean of an extension over these rotations is an extension with a norm that is not larger, and it contains no power of $w$. So the best extension is 1, and its square norm is $\lambda(\Omega)$. For fixed $z$ the variable $w$ runs through a disc with the area $\pi (1 - \lvert z \rvert^2)^{1/m}$. With $x = \lvert z \rvert^2$
$$ \lambda(\Omega) = \pi^2 \int_0^1 (1 - x)^{1/m} \, dx = \frac{m}{m + 1} \, \pi^2 . $$
On $\Omega$ we have $\lvert w \rvert < 1$, so we take $D = \Delta$. The bound of the theorem is $\pi \int_\Delta d\lambda = \pi^2$. The quotient is $\frac{m}{m+1}$, and it tends to 1 for $m \to \infty$. Then the domains grow to $\Delta^2$, where the bound is an equality.
:::

::: solution exr:otex-ball-center
Two points of $B_n$ have a distance less than 2, and 2 is the least possible $R$. So the bound is $(4 \pi)^n$. By @ex:otex-centers the least possible number is the volume $\lambda(B_n) = \pi^n / n!$. The quotient is $4^n \, n!$. A factor $4^n$ comes from the crude choice of $R$, since the discs $D(0, 1)$ are enough here. The factor $n!$ comes from the shape: the ball is much smaller than the polydisc $\Delta^n$.
:::

::: solution exr:otex-codimension
*Statement.* Let $\Omega' = \{ x \in \mathbb{C}^{n-k} : (x, 0) \in \Omega \}$ and $\varphi \in \operatorname{PSH}(\Omega)$. Let $f \in \mathcal{O}(\Omega')$, and let $\lvert f \rvert^2 e^{-\varphi(x, 0)}$ have a finite integral over $\Omega'$. Then there is $F \in \mathcal{O}(\Omega)$ with $F(x, 0) = f(x)$ and
$$ \int_\Omega \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le \prod_{j=1}^k \frac{\pi}{c_{D_j}(0)^2} \int_{\Omega'} \lvert f(x) \rvert^2 e^{-\varphi(x, 0)} \, d\lambda(x) . $$

*Proof.* For $0 \le i \le k$ let $\Omega^{(i)}$ be the set of all $y \in \mathbb{C}^{n-k+i}$ with $(y, 0) \in \Omega$, and $\varphi^{(i)}(y) = \varphi(y, 0)$. By part 4 of @prop:plsh-operations $\Omega^{(i)}$ is pseudoconvex, and by part 5 of @prop:plsh-calculus $\varphi^{(i)}$ is plurisubharmonic. Further $\Omega^{(i)} \subseteq \mathbb{C}^{n-k+i-1} \times D_i$, and the slice of $\Omega^{(i)}$, where the last coordinate is 0, is $\Omega^{(i-1)}$. We apply @thm:otex-extension for $i = 1, \ldots, k$. Step $i$ costs the factor $\pi / c_{D_i}(0)^2$.

*The constant.* For discs $D_j = D(0, R_j)$ it is $\prod \pi R_j^2$, and this is the best number. Let $E = D_1 \times \cdots \times D_k$ and $\Omega = \Delta^{n-k} \times E$. For an extension $F$ with a finite norm @eq:hsev-l2-mean on the polydisc $E$ gives $\lvert f(x) \rvert^2 \prod \pi R_j^2 \le \int_E \lvert F(x, \cdot) \rvert^2 \, d\lambda$ for almost all $x$. We integrate over $x$.
:::

::: solution exr:otex-monomial
Let $f \in \mathcal{I}(\varphi)_0$, and let $f = \sum c_{ij} z^i w^j$ on a small bidisc $P$ around 0 on which $\lvert f \rvert^2 e^{-\varphi}$ is integrable. The weight depends only on $\lvert z \rvert$ and $\lvert w \rvert$. Different monomials are orthogonal on each torus, so by Parseval's formula in the angles
$$ \int_P \lvert f \rvert^2 e^{-\varphi} \, d\lambda = \sum_{i,j} \lvert c_{ij} \rvert^2 \int_P \lvert z^i w^j \rvert^2 e^{-\varphi} \, d\lambda . $$
So each monomial with $c_{ij} \ne 0$ is in the ideal.

*Which monomials?* With $x = \lvert z \rvert^2$ and $y = \lvert w \rvert^2$ we ask for the integral of $x^i y^j / (x^a + y^b)$ near 0 in the quadrant. Let $Q = (0, 1)^2$ and $\delta(x, y) = (2^{-1/a} x, 2^{-1/b} y)$. The map $\delta$ divides $x^a + y^b$ by 2. So the integral over $\delta^k(Q \setminus \delta(Q))$ is
$$ 2^{-k \kappa} \int_{Q \setminus \delta(Q)} \frac{x^i y^j}{x^a + y^b} \, dx \, dy , \qquad \kappa = \frac{i + 1}{a} + \frac{j + 1}{b} - 1 . $$
On $Q \setminus \delta(Q)$ the denominator is at least $\frac12$, so the last integral is finite and positive. These sets for $k \ge m$ cover $\delta^m(Q)$. Hence $z^i w^j \in \mathcal{I}(\varphi)_0$ if and only if $\kappa > 0$.

*Generators.* Let $N$ be the set of all $(i, j)$ with $\kappa > 0$. If $(i, j) \in N$, then $(i + 1, j)$ and $(i, j + 1)$ are in $N$. Choose $i_0$ with $(i_0, 0) \in N$, and for $i < i_0$ let $j_i$ be the least $j$ with $(i, j) \in N$. We collect the terms of $f$:
$$ f = \sum_{i < i_0} z^i w^{j_i} f_i(w) + z^{i_0} f_{i_0}(z, w) $$
with convergent series $f_i$. So the monomials with $\kappa > 0$ generate the ideal. For $a = 2$ and $b = 3$ the pair $(0, 0)$ has $\frac12 + \frac13 < 1$, but $(1, 0)$ and $(0, 1)$ are in $N$. So the ideal is $\mathfrak{m}_0$.
:::

::: solution exr:otex-max-ideal
Since $\varphi \ge \varphi_j$, we have $\lvert f \rvert^2 e^{-\varphi} \le \lvert f \rvert^2 e^{-\varphi_j}$. So $\mathcal{I}(\varphi_j) \subseteq \mathcal{I}(\varphi)$ for $j = 1, 2$, and the sum of the two ideals is contained in the ideal $\mathcal{I}(\varphi)_x$ at each $x$.

For the example we look at the point 0. The germ $z$ is in $\mathcal{I}(2 \log \lvert z \rvert)_0$. If $f$ is not divisible by $z$, then $f(0, w) \not\equiv 0$. So near 0 there are points $(0, w)$ with $f(0, w) \ne 0$, and $\lvert f \rvert^2 / \lvert z \rvert^2$ is not integrable near them. Hence the two ideals are $(z)$ and $(w)$, and their sum is $\mathfrak{m}_0$. But for the maximum
$$ e^{-\varphi} = \frac{1}{\max(\lvert z \rvert^2, \lvert w \rvert^2)} \le \frac{2}{\lvert z \rvert^2 + \lvert w \rvert^2} , $$
and in polar coordinates of $\mathbb{C}^2$ this has the finite integral $2 \int_0^s \varrho^{-2} \, 2 \pi^2 \varrho^3 \, d\varrho$ over a ball. So $\mathcal{I}(\varphi)_0 = \mathcal{O}_0$, and there is no equality.
:::

::: solution exr:otex-product-integral
The numbers $a_j / A$ are positive with the sum 1. By the inequality between the weighted geometric and arithmetic mean
$$ \prod_{j=1}^N \lvert z - z_j \rvert^{-a_j} = \prod_{j=1}^N \bigl( \lvert z - z_j \rvert^{-A} \bigr)^{a_j / A} \le \sum_{j=1}^N \frac{a_j}{A} \, \lvert z - z_j \rvert^{-A} . $$
So it is enough to show the bound for one factor $\lvert z - \zeta \rvert^{-A}$ with $\zeta \in \mathbb{C}$. The discs $\Delta$ and $\Delta' = D(\zeta, 1)$ have the same area, so $\Delta \setminus \Delta'$ and $\Delta' \setminus \Delta$ have the same area too. On the first set $\lvert z - \zeta \rvert^{-A} \le 1$, and on the second set it is at least 1. Hence
$$ \int_\Delta \lvert z - \zeta \rvert^{-A} \, d\lambda \le \int_{\Delta'} \lvert z - \zeta \rvert^{-A} \, d\lambda = 2 \pi \int_0^1 \varrho^{1 - A} \, d\varrho = \frac{2 \pi}{2 - A} . $$
If all $z_j$ are 0, both sides are equal. This is the step with Jensen's inequality in the proof of @lem:otex-one, for a measure at finitely many points.
:::

::: solution exr:otex-line-restriction
Let $S(r)$ and $S_L(r)$ be the maxima of $\varphi$ over $\lvert z - x \rvert \le r$ in $\mathbb{C}^n$ and in $L$. Then $S_L(r) \le S(r)$. For $r < 1$ the number $\log r$ is negative, so $S_L(r) / \log r \ge S(r) / \log r$. The limit $r \to 0$ gives the claim.

For $f = z^2 - w^3$ the number at 0 is 2. On the line of all $(\alpha \tau, \beta \tau)$ with $(\alpha, \beta) \ne 0$ we have $f = \alpha^2 \tau^2 - \beta^3 \tau^3$. The order at $\tau = 0$ is 2 for $\alpha \ne 0$, and 3 for $\alpha = 0$. So the inequality is strict only for the line $z = 0$, the tangent of the cusp.
:::

::: solution exr:otex-constants
*Part 1.* The proof of @lem:otex-ode uses no formula for $s$ up to its last step. Here $h'' = ((s')^2 - s s'') / s^2 > 0$ and $g' = s''/s' - s'/s = -h'' s / s'$. So
$$ 1 - \frac{(g')^2}{h''} = \frac{s s''}{(s')^2} , \qquad e^{2g - h + t} = \frac{(s')^2}{s^2} \cdot s \, e^t = \frac{(s')^2 e^t}{s} . $$
The product is $s'' e^t$. It is 1 for all $t$ if and only if $s'' = e^{-t}$, and this means $s = e^{-t} + A t + B$. Then $s' = A - e^{-t}$ and $s'' + s' = A$.

*Part 2.* In the proof of @lem:otex-tail the integral is at most $1/q$. For $\eta \to 0$ the lower bound of $q$ tends to
$$ \lvert h'(T) \rvert \, e^{h(T) - 2 g(T)} = \frac{s'}{s} \cdot \frac1s \cdot \frac{s^2}{(s')^2} = \frac{1}{s'(T)} . $$
So for each $\varepsilon > 0$ there are functions with an integral at most $s'(T) + \varepsilon = A - e^{-T} + \varepsilon$. For $T \to \infty$ the bound becomes $A$, and $A$ is then a factor of the constant in @eq:otex-extension.

*Part 3.* From $s'(t) = A - e^{-t} > 0$ for all $t > 0$ we get $A \ge 1$ for $t \to 0$. Let $A = 1$. Since $s$ is positive, its limit $1 + B$ at 0 is at least 0. So $B \ge -1$. Further
$$ (s')^2 - s s'' = (1 - e^{-t})^2 - (e^{-t} + t + B) \, e^{-t} = 1 - (2 + B + t) \, e^{-t} $$
is positive for all $t > 0$. For $t \to 0$ this gives $1 - (2 + B) \ge 0$, so $B \le -1$. Hence $B = -1$. This is the function $s$ of @eq:otex-hg.
:::

::: solution exr:otex-annulus-numbers
The program uses the product @eq:otex-annulus-capacity and the series @eq:berg-annulus with $t = \lvert a \rvert^2$.

```go file=examples/N15/extension/extension.go region=annulus
// Capacity2 is the square of the logarithmic capacity of the annulus
// r < |z| < 1 with respect to a point with |a| = x.
func Capacity2(r, x float64) float64 {
    q, y := r*r, x*x
    num, den := 1.0, 1-y
    for p := q; p > 1e-18*y; p *= q {
        num *= (1 - p) * (1 - p)
        den *= (1 - p*y) * (1 - p/y)
    }
    c := math.Exp(math.Log(x)*math.Log(x)/-math.Log(r)) * num / den
    return c * c
}

// PiKernel is π times the Bergman kernel of the annulus at such a point.
func PiKernel(r, x float64) float64 {
    q, y := r*r, x*x
    sum := -1 / (2 * math.Log(r))
    for k := 1.0; ; k++ {
        term := k / (1 - math.Pow(q, k)) * (math.Pow(y, k) + math.Pow(q/y, k))
        if sum += term; term < 1e-17*sum {
            return sum / y
        }
    }
}
```

For $r = 0.2$ and $\lvert a \rvert = \sqrt r$ it gives $c_A(a)^2 = 4.76261$ and $\pi K_A(a, a) = 4.76297$, so the quotient is $0.99992$.

*The limit.* Let $\lvert a \rvert^2 = r$ and $q = r^2$. The exponential in @eq:otex-annulus-capacity is $\exp \bigl( \frac14 \log \frac1r \bigr) = r^{-1/4}$, and the product in the numerator is at most 1. The factors of $P(r)$ are $1 - r$, $1 - r^{2k+1}$ and $1 - r^{2k-1}$ for $k \ge 1$, so
$$ P(r) = \prod_{k=0}^\infty (1 - r^{2k+1})^2 \ge \Bigl( 1 - \sum_{k=0}^\infty r^{2k+1} \Bigr)^2 = \Bigl( 1 - \frac{r}{1 - r^2} \Bigr)^2 . $$
For $r \le \frac14$ this is at least $(\frac{11}{15})^2 > \frac12$. So $c_A(a)^2 \le 4 r^{-1/2}$. In @eq:berg-annulus all terms are positive, and the first one gives $\pi K_A(a, a) \ge \frac{1}{2 r \log(1/r)}$. Together
$$ \frac{c_A(a)^2}{\pi K_A(a, a)} \le 8 \sqrt r \, \log \frac1r \to 0 \qquad \text{for } r \to 0 . $$
For $r = 10^{-6}$ the program gives a quotient of about $0.0276$.
:::

::: solution exr:otex-lean
In Lean `log` and division have values for all real numbers, so the three functions are defined on $\mathbb{R}$. The identity needs $t > 0$. We follow the proof of @lem:otex-ode. The lemma `two_weights` first computes the two derivatives, then the exponential factor, and it uses $h'' > 0$ because of the division by `deriv (deriv h) t`.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

open Real

/-- The function `s`, with `s'' = exp (-t)`. -/
noncomputable def s (t : ℝ) : ℝ := t + exp (-t) - 1
noncomputable def h (t : ℝ) : ℝ := -log (s t)
noncomputable def g (t : ℝ) : ℝ := h t + log (1 - exp (-t))

theorem s_pos {t : ℝ} (ht : 0 < t) : 0 < s t := by
  have := add_one_lt_exp (neg_ne_zero.mpr ht.ne')
  unfold s; linarith

theorem one_sub_pos {t : ℝ} (ht : 0 < t) : 0 < 1 - exp (-t) := by
  have : exp (-t) < 1 := by simpa using ht
  linarith

theorem hasDerivAt_e (t : ℝ) : HasDerivAt (fun x => exp (-x)) (-exp (-t)) t := by
  simpa using (hasDerivAt_neg t).exp

theorem hasDerivAt_s (t : ℝ) : HasDerivAt s (1 - exp (-t)) t := by
  rw [sub_eq_add_neg]
  exact ((hasDerivAt_id' t).add (hasDerivAt_e t)).sub_const 1

theorem hasDerivAt_h {t : ℝ} (ht : 0 < t) : HasDerivAt h (-((1 - exp (-t)) / s t)) t :=
  ((hasDerivAt_s t).log (s_pos ht).ne').neg

theorem two_weights {t : ℝ} (ht : 0 < t) :
    (1 - deriv g t ^ 2 / deriv (deriv h) t) * exp (2 * g t - h t + t) = 1 := by
  have hs := s_pos ht
  have hu := one_sub_pos ht
  have hu' : HasDerivAt (fun x => 1 - exp (-x)) (exp (-t)) t := by
    simpa using (hasDerivAt_e t).const_sub 1
  -- the derivatives of `g` and of `h'`
  have hg : deriv g t = -((1 - exp (-t)) / s t) + exp (-t) / (1 - exp (-t)) :=
    ((hasDerivAt_h ht).add (hu'.log hu.ne')).deriv
  have hh : deriv (deriv h) t
      = -((exp (-t) * s t - (1 - exp (-t)) * (1 - exp (-t))) / s t ^ 2) := by
    have heq : deriv h =ᶠ[nhds t] fun x => -((1 - exp (-x)) / s x) := by
      filter_upwards [eventually_gt_nhds ht] with x hx using (hasDerivAt_h hx).deriv
    rw [heq.deriv_eq]
    exact ((hu'.div (hasDerivAt_s t) hs.ne').neg).deriv
  -- the exponential factor
  have he : exp (2 * g t - h t + t) = (1 - exp (-t)) ^ 2 / (s t * exp (-t)) := by
    have : 2 * g t - h t + t
        = log (1 - exp (-t)) + log (1 - exp (-t)) - log (s t) - (-t) := by
      unfold g h; ring
    rw [this, exp_sub, exp_sub, exp_add, exp_log hu, exp_log hs]
    field_simp
  -- `h'' > 0`, from `1 + t < exp t`
  have hn : 0 < (1 - exp (-t)) ^ 2 - exp (-t) * s t := by
    have h1 := add_one_lt_exp ht.ne'
    have h2 : exp t * exp (-t) = 1 := by rw [← exp_add]; simp
    have h3 := mul_lt_mul_of_pos_right h1 (exp_pos (-t))
    unfold s; nlinarith
  rw [hg, hh, he]
  have hpos := exp_pos (-t)
  generalize exp (-t) = e at *
  generalize s t = S at *
  rw [show -((1 - e) / S) + e / (1 - e) = -((1 - e) ^ 2 - e * S) / (S * (1 - e)) by
      field_simp; ring,
    show -((e * S - (1 - e) * (1 - e)) / S ^ 2) = ((1 - e) ^ 2 - e * S) / S ^ 2 by ring]
  generalize hD : (1 - e) ^ 2 - e * S = D at *
  have h1 := hs.ne'
  have h2 := hu.ne'
  have h3 := hpos.ne'
  have h4 := hn.ne'
  field_simp
  linear_combination hD
```

The step `heq.deriv_eq` is needed because `deriv h` is known only for positive numbers. The formula for it holds in a neighborhood of $t$, and this is enough for the second derivative.
:::

::: solution exr:otex-prekopa
*The domain.* Let $\Omega$ be the set of all $(z, \tau) \in \mathbb{C}^n \times \mathbb{C}$ with $z_j \ne 0$ for all $j$ and $\operatorname{Re} \tau \in I$. It is an intersection of preimages of plane open sets under coordinate functions, so it is pseudoconvex by @prop:plsh-operations. Let
$$ \Phi(z, \tau) = \varphi(\log \lvert z_1 \rvert, \ldots, \log \lvert z_n \rvert, \operatorname{Re} \tau) + 2 \sum_{j=1}^n \log \lvert z_j \rvert . $$
The convex function $\varphi$ is continuous, and it is the supremum of all affine functions below it. For an affine function the first term is $\sum p_j \log \lvert z_j \rvert + p_0 \operatorname{Re} \tau + C$, which is locally the real part of a holomorphic function. So $\Phi$ is plurisubharmonic by part 2 of @prop:plsh-calculus.

*The slices.* All slices are $\Omega_\tau = (\mathbb{C} \setminus \{0\})^n$. With $z_j = e^{x_j + i \theta_j}$ the Lebesgue measure is $\prod e^{2 x_j} \, dx_j \, d\theta_j$. The factor cancels against the second term of $\Phi$. So
$$ \int_{\Omega_\tau} e^{-\Phi(z, \tau)} \, d\lambda(z) = (2\pi)^n J(\operatorname{Re} \tau) . $$

*The extension.* Let $v(\tau) = - \log J(\operatorname{Re} \tau)$, with values in $[-\infty, \infty)$. By @thm:mct-fatou $J$ is lower semicontinuous, so $v$ is upper semicontinuous. We show the inequality of @lem:otex-area-means at $\tau_0$. If $v(\tau_0) = -\infty$, it holds. So let $J(\operatorname{Re} \tau_0) < \infty$, and let $r > 0$ be so small that $\operatorname{Re} \tau \in I$ on $\overline{D}(\tau_0, r)$. We apply @thm:otex-extension to the part of $\Omega$ over $D(\tau_0, r)$, with $\tau - \tau_0$ as the last coordinate and $f = 1$. The result is $F$ with $F(z, \tau_0) = 1$ and
$$ \int \lvert F \rvert^2 e^{-\Phi} \, d\lambda \le \pi r^2 \, (2\pi)^n J(\operatorname{Re} \tau_0) . $$

*A mean over rotations.* The domain and $\Phi$ do not change under $z_j \mapsto e^{i\theta_j} z_j$. So the mean of $F$ over all these rotations satisfies the same bound, by the Cauchy-Schwarz inequality, and it is 1 on the slice. This mean is holomorphic and depends only on $\lvert z_1 \rvert, \ldots, \lvert z_n \rvert$ and $\tau$. A holomorphic function of one variable that depends only on the absolute value is constant. Hence the mean is a function $F_0(\tau)$ with $F_0(\tau_0) = 1$, and
$$ \frac{1}{\pi r^2} \int_{D(\tau_0, r)} \lvert F_0(\tau) \rvert^2 J(\operatorname{Re} \tau) \, d\lambda(\tau) \le J(\operatorname{Re} \tau_0) . $$

*Logarithms.* We take the logarithm and use Jensen's inequality, as in Step 4 of the proof of @thm:otex-berndtsson. The function $F_0$ is holomorphic on the open disc only, so we first show that the logarithms are integrable. The function $\varphi$ is continuous, so $\varphi(x, \operatorname{Re} \tau) \le C$ for $x \in [0, 1]^n$ and $\tau \in \overline{D}(\tau_0, r)$. Hence $J(\operatorname{Re} \tau) \ge e^{-C}$ on the disc, and $\lvert F_0 \rvert^2$ is integrable. As in Step 4, $\log \lvert F_0 \rvert^2$ is integrable. So is $\log J$, because
$$ -C \le \log J \le \lvert F_0 \rvert^2 J - \log \lvert F_0 \rvert^2 . $$
As in Step 4 the mean of $\log \lvert F_0 \rvert^2$ over the disc is at least $\log \lvert F_0(\tau_0) \rvert^2 = 0$. So the mean of $\log J(\operatorname{Re} \tau)$ is at most $\log J(\operatorname{Re} \tau_0)$, and this is the inequality for $v$. By @lem:otex-area-means $v$ is subharmonic.

*Convexity.* If $v = -\infty$ everywhere, then $J = \infty$ on $I$. Otherwise the mollified functions $v_\varepsilon$ are smooth, subharmonic and depend only on $t = \operatorname{Re} \tau$. For such a function $4 \, \partial \bar\partial v_\varepsilon$ is the second derivative in $t$. So $v_\varepsilon$ is convex in $t$, and it decreases to $v$ by part 6 of @prop:plsh-subharmonic. Hence $-\log J$ is a limit of convex functions, and it is convex. If it had the value $-\infty$ at one point of $I$, then by convexity it would be $-\infty$ on all of $I$. So $J$ is finite on $I$.
:::

::: solution exr:otex-openness
*Part 1.* On a small punctured disc let $\psi = \varphi - \nu \log \lvert z \rvert$. This is subharmonic there, because $\log \lvert z \rvert$ is harmonic. By part 2 of @lem:otex-lelong $\psi$ is bounded above near 0. Let $\psi(0)$ be the upper limit of $\psi(z)$ for $z \to 0$. Then $\psi$ is upper semicontinuous.

Let $\overline{D}(0, s)$ be a small disc. Let $h$ be continuous on it, harmonic inside, and $h \ge \psi$ on the circle. For $\varepsilon > 0$ the function $\psi - h + \varepsilon \log(\lvert z \rvert / s)$ is subharmonic for $0 < \lvert z \rvert < s$. It tends to $-\infty$ at 0, and its upper limits on the circle are at most 0. So it is at most 0, and $\varepsilon \to 0$ gives $\psi \le h$ for $z \ne 0$. Then $\psi(0) \le h(0)$, the mean of $h$ over the circle. By @eq:plsh-regular we can let $h$ decrease to $\psi$ on the circle. So $\psi(0)$ is at most the mean of $\psi$, and $\psi$ is subharmonic near 0.

By the maximum principle the maximum of $\varphi$ or $\psi$ over $\lvert z \rvert \le r$ is also the maximum over the circle. So $S_\psi(r) = S_\varphi(r) - \nu \log r$, and we divide by $\log r$. This gives $\nu(\psi, 0) = \nu - \nu = 0$.

*Part 2.* We have $0 \le \nu - 2k < 2$. Choose $p > 1$ with $p \, (\nu - 2k) < 2$, and let $\frac1p + \frac1{p'} = 1$. By Hölder's inequality on a small disc
$$ \int \lvert z^k \rvert^2 e^{-\varphi} \, d\lambda = \int \lvert z \rvert^{-(\nu - 2k)} e^{-\psi} \, d\lambda \le \Bigl( \int \lvert z \rvert^{-p(\nu - 2k)} \, d\lambda \Bigr)^{1/p} \Bigl( \int e^{-p' \psi} \, d\lambda \Bigr)^{1/p'} . $$
The first integral is finite by the choice of $p$. The function $p' \psi$ has the Lelong number 0, so the second one is finite by @lem:otex-one. Hence $z^k \in \mathcal{I}(\varphi)_0$.

Now let $f$ have order $j < k$ at 0. Near 0 we have $\lvert f \rvert^2 \ge c \lvert z \rvert^{2j}$ and $e^{-\varphi} \ge c \lvert z \rvert^{-\nu}$ with $c > 0$. Since $2j - \nu \le 2k - 2 - \nu \le -2$, the product is not integrable. So $\mathcal{I}(\varphi)_0$ consists of the germs of order at least $k$, and $z^k$ generates it.

*Part 3.* The function $(1 + \varepsilon) \varphi$ has the Lelong number $(1 + \varepsilon) \nu$. Since $\nu/2 < k + 1$, also $(1 + \varepsilon) \nu / 2 < k + 1$ for small $\varepsilon$. So $\lfloor (1 + \varepsilon) \nu / 2 \rfloor = k$, and by part 2 the two ideals are equal.
:::

::: solution exr:otex-sublevel
*Part 1.* The set $\Omega \times \mathbb{C}$ is pseudoconvex, and $G(z) + \operatorname{Re} \tau$ is plurisubharmonic on it. By part 5 of @prop:plsh-operations the set $\hat\Omega$ of all $(z, \tau)$ with $G(z) + \operatorname{Re} \tau < 0$ is pseudoconvex. For $\operatorname{Re} \tau = \sigma \ge 0$ its slice is $\Omega_\sigma$, and for $\operatorname{Re} \tau < 0$ it is $\Omega$. From the bound of $G$ near $a$ we get $G(a) = -\infty$, so $(a, \tau) \in \hat\Omega$ for all $\tau$. By @thm:otex-berndtsson for the weight 0 the logarithm of the kernel of the slice at $a$ is a subharmonic function of $\tau \in \mathbb{C}$. It depends only on $\operatorname{Re} \tau$. It is not $-\infty$, since the constant 1 is square integrable on the bounded set $\Omega$. As in @exr:otex-prekopa it is a convex function of $\operatorname{Re} \tau$, and on $[0, \infty)$ it is $\kappa$.

*Part 2.* Let $G(z) \le \log \lvert z - a \rvert + C$ on $B(a, \varrho)$. If $e^{-C-\sigma} \le \varrho$, then $\Omega_\sigma$ contains the ball $B(a, e^{-C-\sigma})$. By part 5 of @thm:berg-kernel the kernel of $\Omega_\sigma$ at $a$ is at most the kernel of this ball at its center, which is 1 divided by the volume. So
$$ \kappa(\sigma) \le \log \frac{n!}{\pi^n} + 2n (C + \sigma) \qquad \text{for large } \sigma . $$
On each bounded interval $\kappa$ is bounded above, because it is convex on $\mathbb{R}$ as a function of $\operatorname{Re} \tau$. So $\kappa(\sigma) - 2n\sigma$ is bounded above on $[0, \infty)$, and it is convex. If a convex function increases from $\sigma_1$ to $\sigma_2 > \sigma_1$, then beyond $\sigma_2$ it lies above the line through these two points, and it tends to $\infty$. So this function does not increase.

*Part 3.* Since $G < 0$, we have $\Omega_0 = \Omega$. The constant 1 gives $K_{\Omega_\sigma}(a, a) \ge 1/\lambda(\Omega_\sigma)$. By part 2
$$ \log K_\Omega(a, a) = \kappa(0) \ge \kappa(\sigma) - 2 n \sigma \ge - \log \lambda(\Omega_\sigma) - 2 n \sigma . $$

*Part 4.* By @prop:otex-green $G$ satisfies the hypothesis, and $G \ge \log(\lvert z - a \rvert / R)$ gives $\Omega_\sigma \subseteq D(a, R e^{-\sigma})$. Let $H$ be the harmonic function of part 3 of that proposition, with $e^{H(a)} = c = c_\Omega(a)$. Then $\Omega_\sigma$ is the set of all $z$ with $\lvert z - a \rvert \, e^{H(z)} < e^{-\sigma}$, and $H(z)$ is close to $H(a)$ on it for large $\sigma$. So for each $\varepsilon > 0$ and large $\sigma$ the set $\Omega_\sigma$ lies between the discs around $a$ with the radii $(1 \pm \varepsilon) e^{-\sigma} / c$. Hence $e^{2\sigma} \lambda(\Omega_\sigma) \to \pi / c^2$. Part 3 becomes $K_\Omega(a, a) \ge c^2 / \pi$. This is Suita's inequality of @cor:otex-suita again.
:::
