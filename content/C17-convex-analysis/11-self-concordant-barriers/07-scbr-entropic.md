---
title: Each convex set has a good barrier
---

For the orthant the logarithmic barrier comes from an integral:
$$ \int_{\mathbb{R}^n_+} e^{-\langle x, y \rangle} \, dy = \prod_{i=1}^n \int_0^\infty e^{-x_i y_i} \, dy_i = \frac{1}{x_1 \cdots x_n} \qquad (x_i > 0) . $$
The logarithm of the integral is $-\sum_i \log x_i$. The integral uses only the cone $(\mathbb{R}^n_+)^* = \mathbb{R}^n_+$ and no list of inequalities. Does the same integral give a barrier for each proper cone, and with which parameter?

In this section $K \subseteq \mathbb{R}^n$ is a proper cone (@def:cprg-proper-cone). Then $K^*$ is proper and $K^{**} = K$ (@lem:scbr-dual-cone). For $x \in \operatorname{int} K$ let
$$ F_K(x) = \int_{K^*} e^{-\langle x, y \rangle} \, dy , \qquad \phi_K(x) = \log F_K(x) . $$ {#eq:scbr-laplace}
On a space such as $\mathbb{S}^n$ we use the Lebesgue measure of an orthonormal basis. Another basis multiplies $F_K$ by a constant.

Along a line the derivatives of $\phi_K$ are moments. Fix $x \in \operatorname{int} K$ and $h \in \mathbb{R}^n$. Let $Y$ be a random vector with the density $p_x(y) = e^{-\langle x, y \rangle}/F_K(x)$ on $K^*$ and $0$ outside, and let $X = \langle h, Y \rangle$. For $g(t) = \phi_K(x + th)$ we show in the proof of @thm:scbr-entropic that
$$ g'(0) = -\mathbb{E} X , \qquad g''(0) = \operatorname{Var} X , \qquad g'''(0) = -\mathbb{E} (X - \mathbb{E} X)^3 . $$ {#eq:scbr-moments}
So self-concordance asks for $\lvert \mathbb{E} (X - \mathbb{E} X)^3 \rvert \le 2 (\operatorname{Var} X)^{3/2}$. This is false for many random variables. It is true when $X$ has a [[log-concave-function|log-concave]] density, and $p_x$ is log-concave. Two lemmas carry this over from $Y$ to $X$.

A function $G \colon \mathbb{R}^n \to [0, \infty)$ is *log-concave* if $G((1 - \theta) y + \theta z) \ge G(y)^{1 - \theta} G(z)^\theta$ for all $y, z$ and $\theta \in (0, 1)$. Equivalently, $\log G$ is concave with values in $[-\infty, \infty)$.

::: lemma lem:scbr-marginal (Marginals of log-concave functions) {lean="none: Mathlib has no Prekopa-Leindler inequality"}
Let $G \colon \mathbb{R}^n \to [0, \infty)$ be Borel and log-concave, with $G(y) \le C e^{-c \lVert y \rVert}$ for some $C, c > 0$. Let $1 \le k < n$, and write $y = (s, r)$ with $s \in \mathbb{R}^k$ and $r \in \mathbb{R}^{n - k}$.

1. The function $H(s) = \int_{\mathbb{R}^{n-k}} G(s, r) \, dr$ is finite, Borel and log-concave on $\mathbb{R}^k$.
2. If $G$ is the density of a random vector $Y$ and $h \ne 0$, then $\langle h, Y \rangle$ has a log-concave density. This also holds for $n = 1$.
:::

::: proof
*Step 1: Brunn-Minkowski on the line.* Let $\theta \in (0, 1)$, let $A, B \subseteq \mathbb{R}$ be nonempty Borel sets, and let $C$ be a Borel set that contains $(1 - \theta) a + \theta b$ for all $a \in A$, $b \in B$. We show $\lvert C \rvert \ge (1 - \theta) \lvert A \rvert + \theta \lvert B \rvert$, where $\lvert \cdot \rvert$ is the Lebesgue measure. First let $A$ and $B$ be bounded, with $\alpha = \sup A$ and $\beta = \inf B$. Let $\varepsilon > 0$, and take $a_0 \in A$, $b_0 \in B$ with $a_0 > \alpha - \varepsilon$ and $b_0 < \beta + \varepsilon$. Then $C$ contains the Borel sets $C_1 = (1 - \theta) A + \theta b_0$ and $C_2 = (1 - \theta) a_0 + \theta B$, with $\lvert C_1 \rvert = (1 - \theta) \lvert A \rvert$ and $\lvert C_2 \rvert = \theta \lvert B \rvert$. Now $C_1 \subseteq (-\infty, (1 - \theta) \alpha + \theta b_0]$ and $C_2 \subseteq [(1 - \theta) a_0 + \theta \beta, \infty)$, so $C_1 \cap C_2$ lies in an interval of length less than $\varepsilon$. Hence $\lvert C \rvert \ge \lvert C_1 \rvert + \lvert C_2 \rvert - \varepsilon$. For general $A$ and $B$, apply this to $A \cap [-N, N]$ and $B \cap [-N, N]$, and let $N \to \infty$.

*Step 2: Prékopa-Leindler on the line.* Let $f, g, m \colon \mathbb{R} \to [0, \infty)$ be Borel, with $\int f, \int g < \infty$ and
$$ m((1 - \theta) s + \theta r) \ge f(s)^{1 - \theta} g(r)^\theta \qquad \text{for all } s, r \in \mathbb{R} . $$
We show $\int m \ge (\int f)^{1 - \theta} (\int g)^\theta$. If $\int f = 0$ or $\int g = 0$, this is clear. The functions $\min(f, N)$ and $\min(g, N)$ satisfy the same hypothesis, and their integrals increase to $\int f$ and $\int g$ (@thm:mct-monotone). So we may let $f$ and $g$ be bounded, with $a = \sup f > 0$ and $b = \sup g > 0$. If we divide $f$ by $a$, $g$ by $b$ and $m$ by $a^{1 - \theta} b^\theta$, the hypothesis and the claim do not change. So let $\sup f = \sup g = 1$. For $0 < \tau < 1$ the sets $\{ f > \tau \}$ and $\{ g > \tau \}$ are nonempty. If $f(s) > \tau$ and $g(r) > \tau$, then $m((1 - \theta) s + \theta r) > \tau$. Step 1 and the layer-cake formula (@prop:fub-layer-cake) give
$$ \int m \ge \int_0^1 \lvert \{ m > \tau \} \rvert \, d\tau \ge (1 - \theta) \int_0^1 \lvert \{ f > \tau \} \rvert \, d\tau + \theta \int_0^1 \lvert \{ g > \tau \} \rvert \, d\tau = (1 - \theta) \int f + \theta \int g . $$
The last equality uses $f, g \le 1$. Finally $(1 - \theta) u + \theta v \ge u^{1 - \theta} v^\theta$ for $u, v \ge 0$, since $\log$ is concave.

*Step 3: one variable.* Let $J \colon \mathbb{R}^j \times \mathbb{R} \to [0, \infty)$ be Borel and log-concave, with $J_1(s) = \int J(s, r) \, dr < \infty$ for all $s$. Then $J_1$ is Borel by Tonelli's theorem (@thm:fub-tonelli). Let $s_0, s_1 \in \mathbb{R}^j$ and $s_\theta = (1 - \theta) s_0 + \theta s_1$. Put $f = J(s_0, \cdot)$, $g = J(s_1, \cdot)$ and $m = J(s_\theta, \cdot)$. Log-concavity of $J$ at the points $(s_0, r)$ and $(s_1, r')$ is the hypothesis of Step 2. So $J_1(s_\theta) \ge J_1(s_0)^{1 - \theta} J_1(s_1)^\theta$.

*Step 4: part 1.* By Tonelli's theorem, $H$ comes from $G$ if we integrate out the coordinates of $r$ one at a time. Each function on the way is Borel. Each of these functions is at most $C \int_{\mathbb{R}^m} e^{-c \lVert r' \rVert} \, dr'$, where $r' \in \mathbb{R}^m$ holds the coordinates that are integrated out. This is finite, since $e^{-c \lVert r' \rVert} \le \prod_i e^{-c \lvert r'_i \rvert/\sqrt m}$. Step 3, used $n - k$ times, gives part 1.

*Step 5: part 2.* Let $u = h/\lVert h \rVert$. If $n \ge 2$, take an orthogonal matrix $U$ with the first column $u$, so that $\langle u, U z \rangle = z_1$. The function $G \circ U$ is Borel and log-concave, and it satisfies the same bound. By the change of variables $y = U z$ with $\lvert \det U \rvert = 1$ (@thm:cvar-change-of-variables) and Tonelli's theorem, for each Borel set $E \subseteq \mathbb{R}$
$$ \mathbb{P}(\langle u, Y \rangle \in E) = \int \mathbf{1}_E(z_1) \, G(U z) \, dz = \int_E \rho(z_1) \, dz_1 , \qquad \rho(z_1) = \int_{\mathbb{R}^{n-1}} G(U(z_1, r)) \, dr . $$
By part 1 with $k = 1$, the density $\rho$ of $\langle u, Y \rangle$ is log-concave. If $n = 1$, take $\rho(t) = G(ut)$. Then $\langle h, Y \rangle$ has the density $\rho(t/\lVert h \rVert)/\lVert h \rVert$, which is log-concave.
:::

::: lemma lem:scbr-third-moment (Third moments of log-concave densities) {lean="none: Mathlib has no log-concave densities"}
Let $X$ be a random variable with a log-concave density $p$, with $\mathbb{E} \lvert X \rvert^3 < \infty$ and $\mathbb{E} X = 0$. Then
$$ \lvert \mathbb{E} X^3 \rvert \le 2 \big( \mathbb{E} X^2 \big)^{3/2} . $$
Equality holds for $X = Z - 1$, where $Z$ has the density $e^{-t}$ on $[0, \infty)$.
:::

::: proof
Let $\sigma^2 = \mathbb{E} X^2$. Then $\sigma > 0$, since $X$ has a density. The variable $X/\sigma$ has the density $\sigma p(\sigma t)$, which is log-concave. So we may let $\sigma = 1$. We show $\mathbb{E} X^3 \le 2$. The variable $-X$ has the log-concave density $p(-t)$, so the same bound for $-X$ gives $\mathbb{E} X^3 \ge -2$.

Let $q(t) = e^{-(t + 1)}$ for $t \ge -1$ and $q(t) = 0$ for $t < -1$. This is the density of $Z - 1$. From $\mathbb{E} Z^k = k!$ we get $\int q = 1$, $\int t q = 0$, $\int t^2 q = 1$ and $\int t^3 q = 6 - 3 \cdot 2 + 3 - 1 = 2$. Let $d = p - q$. Then
$$ \int d = \int t \, d = \int t^2 d = 0 , \qquad \int t^3 d = \mathbb{E} X^3 - 2 . $$
*The signs of $d$.* For $t < -1$ we have $d = p \ge 0$. For $t \ge -1$ let $\psi(t) = \log p(t) + t + 1$, which is concave with values in $[-\infty, \infty)$. There $d > 0$ exactly where $\psi > 0$, and $d \le 0$ where $\psi \le 0$. The set $I = \{ t \ge -1 : \psi(t) > 0 \}$ is an interval, since $\psi$ is concave.

Suppose that $I$ is not bounded above, and let $b = \inf I$. Put $P_2(t) = (t + 1)(t - b)$. Then $P_2 \ge 0$ and $d \ge 0$ on $(-\infty, -1)$, $P_2 \le 0$ and $d \le 0$ on $(-1, b)$, and $P_2 > 0$ and $d > 0$ on $(b, \infty)$. So $P_2 d \ge 0$, but $\int P_2 d = 0$. Hence $P_2 d = 0$ almost everywhere, against $d > 0$ on $(b, \infty)$. So $I$ is bounded above.

Let $b = \inf I$ and $c = \sup I$, or $b = c = -1$ if $I$ is empty (@fig:scbr-moment). Then $-1 \le b \le c < \infty$, and
$$ d \ge 0 \text{ on } (-\infty, -1) , \quad d \le 0 \text{ on } (-1, b) , \quad d > 0 \text{ on } (b, c) , \quad d \le 0 \text{ on } (c, \infty) . $$
The cubic $P(t) = (t + 1)(t - b)(t - c)$ has the signs $-$, $+$, $-$, $+$ on these four intervals. So $P d \le 0$ off a finite set. Since $P(t) - t^3$ has degree at most $2$,
$$ \mathbb{E} X^3 - 2 = \int t^3 d = \int P d \le 0 . $$
If $\mathbb{E} X^3 = 2$, then $P d = 0$ almost everywhere, so $p = q$ almost everywhere. So, up to scaling and the reflection $X \mapsto -X$, the exponential case is the only case of equality.
:::

::: figure fig:scbr-moment {fig=c17-scbr-moment width=0.7}
The standard normal density $p$ and the shifted exponential density $q$, both with mean $0$ and variance $1$. The signs of $p - q$ are $+$, $-$, $+$, $-$, with the changes at $-1$, $b$ and $c$. The cubic $(t + 1)(t - b)(t - c)$ has the opposite sign on each piece.
:::

::: example ex:scbr-third-moments (Third moments by hand)
Write $\kappa_3 = \mathbb{E}(X - \mathbb{E} X)^3$ and $\sigma^2 = \operatorname{Var} X$. The ratio $\kappa_3/\sigma^3$ does not change under $X \mapsto aX + b$ with $a > 0$.

1. The uniform density on $[0, 1]$: the density is symmetric about $\frac12$, so $\kappa_3 = 0$.
2. The density $e^{-t}$ on $[0, \infty)$: $\mathbb{E} X = 1$, $\sigma^2 = 1$ and $\kappa_3 = 6 - 3 \cdot 2 + 3 - 1 = 2$. This is the bound.
3. The density $2(1 - t)$ on $[0, 1]$: $\mathbb{E} X = \frac13$, $\mathbb{E} X^2 = \frac16$, $\mathbb{E} X^3 = \frac1{10}$. So $\sigma^2 = \frac1{18}$ and $\kappa_3 = \frac1{10} - \frac16 + \frac19 - \frac1{27} = \frac1{135}$. Hence $\kappa_3/\sigma^3 = \frac{18\sqrt{18}}{135} = \frac{2\sqrt2}{5} \approx 0.566$.

The test `TestThirdMoment` in `examples/C17/barriers` computes the three ratios $0$, $0.565685$ and $2$ by numerical integration.
:::

::: example ex:scbr-skewed (A density that is not log-concave)
Let $0 < \varepsilon < \frac12$ and $0 < \delta < 1$. Let $X = B + V$, where $B$ and $V$ are independent, $\mathbb{P}(B = 1) = \varepsilon = 1 - \mathbb{P}(B = 0)$, and $V$ is uniform on $[0, \delta]$. The density of $X$ is $\frac{1 - \varepsilon}{\delta}$ on $[0, \delta]$ and $\frac{\varepsilon}{\delta}$ on $[1, 1 + \delta]$, with a gap between. It is not log-concave. Expand $(B - \varepsilon + V - \frac\delta2)^3$; the cross terms have mean $0$, and $V - \frac\delta2$ is symmetric. So
$$ \sigma^2 = \varepsilon (1 - \varepsilon) + \frac{\delta^2}{12} , \qquad \kappa_3 = \varepsilon (1 - \varepsilon)(1 - 2\varepsilon) . $$
For $\varepsilon = \frac1{100}$ and $\delta \to 0$, the ratio $\kappa_3/\sigma^3$ tends to $0.98/\sqrt{0.0099} \approx 9.85 > 2$. So @lem:scbr-third-moment fails without log-concavity.
:::

::: theorem thm:scbr-entropic (A barrier from the Laplace transform) {lean="none: Mathlib has no self-concordant barriers"}
Let $K \subseteq \mathbb{R}^n$ be a proper cone. Then $F_K$ is finite and positive on $\operatorname{int} K$, and $\phi_K = \log F_K$ is a logarithmically homogeneous barrier with parameter $n$ for $K$. In particular, $\phi_K$ is an $n$-barrier on $\operatorname{int} K$ with the barrier parameter $n$.
:::

The plan of the proof has four steps.

1. $F_K$ is finite and smooth, and we may differentiate under the integral sign.
2. This gives @eq:scbr-moments, and the two lemmas give self-concordance.
3. Fatou's lemma gives closedness.
4. A change of variables gives the homogeneity, and @prop:scbr-homogeneous gives the parameter.

::: proof
*Step 1.* Let $x_0 \in \operatorname{int} K$. By @lem:scbr-dual-cone, with $K$ and $K^*$ exchanged, there is $c_0 > 0$ with $\langle x_0, y \rangle \ge c_0 \lVert y \rVert$ for $y \in K^*$. For $\lVert x - x_0 \rVert < c_0/2$ and $y \in K^*$ this gives $\langle x, y \rangle \ge \frac{c_0}{2} \lVert y \rVert$. So for each multi-index $\alpha$,
$$ \big\lvert \partial_x^\alpha e^{-\langle x, y \rangle} \big\rvert = \lvert y^\alpha \rvert e^{-\langle x, y \rangle} \le \lVert y \rVert^{\lvert \alpha \rvert} e^{-c_0 \lVert y \rVert/2} \qquad (y \in K^*) . $$
The right side is at most a constant times $e^{-c_0 \lVert y \rVert/4}$, which is integrable as in Step 4 of the proof of @lem:scbr-marginal. So $F_K(x) < \infty$. By @thm:mct-parameter-derivative, used once for each partial derivative, $F_K$ has partial derivatives of all orders, $\partial^\alpha F_K(x) = \int_{K^*} (-y)^\alpha e^{-\langle x, y \rangle} \, dy$. These are continuous by @thm:mct-parameter-continuity. Moreover $F_K > 0$, since $K^*$ has interior points and so has positive measure. Hence $\phi_K$ is $C^\infty$ on $\operatorname{int} K$.

*Step 2.* Fix $x \in \operatorname{int} K$ and $h \ne 0$ (for $h = 0$ there is nothing to show), and let $f(t) = F_K(x + th)$. By Step 1, $f^{(k)}(0) = \int_{K^*} (-\langle h, y \rangle)^k e^{-\langle x, y \rangle} \, dy$. With $X$ as before @eq:scbr-moments and $m_k = \mathbb{E} X^k$, this reads $f^{(k)}(0)/f(0) = (-1)^k m_k$. For $g = \log f$,
$$ g' = \frac{f'}{f} , \qquad g'' = \frac{f''}{f} - \Big( \frac{f'}{f} \Big)^2 , \qquad g''' = \frac{f'''}{f} - 3 \frac{f'' f'}{f^2} + 2 \Big( \frac{f'}{f} \Big)^3 . $$
At $t = 0$ this gives $g' = -m_1$, $g'' = m_2 - m_1^2$ and $g''' = -(m_3 - 3 m_1 m_2 + 2 m_1^3)$, which is @eq:scbr-moments. The density $p_x$ of $Y$ is Borel and log-concave, since $K^*$ is closed and convex and $\log p_x$ is affine on $K^*$. By Step 1 there is $c > 0$ with $p_x(y) \le F_K(x)^{-1} e^{-c \lVert y \rVert}$. By @lem:scbr-marginal, $X$ has a log-concave density, and so has $X - \mathbb{E} X$. Also $\mathbb{E} \lvert X \rvert^3 \le \lVert h \rVert^3 \mathbb{E} \lVert Y \rVert^3 < \infty$. @lem:scbr-third-moment gives $\lvert g'''(0) \rvert \le 2 g''(0)^{3/2}$, and $g''(0) = \operatorname{Var} X \ge 0$. Each point of a line through $\operatorname{int} K$ can play the role of $x$. So $\phi_K$ is convex and self-concordant (@def:ipm-self-concordant).

*Step 3.* Let $x_k \in \operatorname{int} K$ tend to $\bar x \in \partial K$. Then $\bar x \in K \setminus \operatorname{int} K$. By @lem:scbr-dual-cone there is $y_0 \in K^* \setminus \{ 0 \}$ with $\langle \bar x, y_0 \rangle \le 0$, and so $\langle \bar x, y_0 \rangle = 0$. Take a ball $B(e, \rho) \subseteq K^*$. For $\tau \ge 0$ and $z \in B(e, \rho)$ the point $\tau y_0 + z$ lies in $K^*$, and $\langle \bar x, \tau y_0 + z \rangle \le M = \lVert \bar x \rVert (\lVert e \rVert + \rho)$. The balls $B(e + \tau_j y_0, \rho)$ with $\tau_j = 2 j \rho/\lVert y_0 \rVert$, $j = 0, 1, 2, \dots$, are disjoint and lie in $K^*$. So Fatou's lemma (@thm:mct-fatou) gives
$$ \liminf_{k \to \infty} F_K(x_k) \ge \int_{K^*} e^{-\langle \bar x, y \rangle} \, dy \ge \sum_{j \ge 0} e^{-M} \lvert B(e, \rho) \rvert = \infty . $$
So $\phi_K(x_k) \to \infty$, and $\phi_K$ is closed (@sec:scbr-functions).

*Step 4.* For $t > 0$ the map $y \mapsto ty$ carries $K^*$ onto itself and has determinant $t^n$. By @thm:cvar-change-of-variables,
$$ F_K(tx) = \int_{K^*} e^{-\langle x, ty \rangle} \, dy = t^{-n} \int_{K^*} e^{-\langle x, z \rangle} \, dz = t^{-n} F_K(x) . $$
So $\phi_K(tx) = \phi_K(x) - n \log t$, and $\phi_K$ is a logarithmically homogeneous barrier with parameter $n$ (@def:scbr-log-homogeneous). By @prop:scbr-homogeneous it is an $n$-barrier with $\lambda(x) = \sqrt n$, so no smaller parameter works.
:::

The proof uses only one property of the density $p_x$: its marginals are log-concave. The constant $2$ of self-concordance is the constant of @lem:scbr-third-moment, and the exponential density reaches it. For $K = \mathbb{R}_+$ we get $\phi_K = -\log x$, where $p_x$ is exponential, and the constant is attained.

**Two names.** The function $\phi_K$ has a geometric form. Since $e^{-a} = \int_a^\infty e^{-\tau} \, d\tau$, Tonelli's theorem and Step 4 give
$$ F_K(x) = \int_0^\infty e^{-\tau} \, \big\lvert \{ y \in K^* : \langle x, y \rangle \le \tau \} \big\rvert \, d\tau = \int_0^\infty e^{-\tau} \tau^n \, d\tau \cdot V(x) = n! \, V(x) , $$
with $V(x) = \lvert \{ y \in K^* : \langle x, y \rangle \le 1 \} \rvert$. The one-sided [[polar-set|polar]] of $K - x$ (@def:csep-polar) is $\{ s : \langle s, z - x \rangle \le 1 \text{ for } z \in K \}$. Since $K$ is a cone, $s$ is in it exactly when $-s \in K^*$ and $\langle -s, x \rangle \le 1$. So $(K - x)^\circ = -\{ y \in K^* : \langle x, y \rangle \le 1 \}$, and
$$ \phi_K(x) = \log n! + \log \big\lvert (K - x)^\circ \big\rvert . $$
For a convex set $Q$ with interior points and no line, the function $x \mapsto \log \lvert (Q - x)^\circ \rvert$ on $\operatorname{int} Q$ is the **universal barrier** of $Q$. Nesterov and Nemirovski showed that $C \log \lvert (Q - x)^\circ \rvert$, with an absolute constant $C$, is a barrier with parameter $O(n)$ [@nemirovski1996, Section 16.2.1]. @thm:scbr-entropic says that on a cone it is an $n$-barrier. Bubeck and Eldan give this as a new result, and they report the identity above as a result of Güler [@bubeckeldan2015, Section 2.1]. We did not open the paper of Güler.

The cone $K^*$ is proper, so @thm:scbr-entropic applies to it as well: $\phi_{K^*}(s) = \log \int_K e^{-\langle s, y \rangle} \, dy$ is a logarithmically homogeneous barrier with parameter $n$ for $K^*$. Its conjugate barrier $(\phi_{K^*})_*$ (@thm:scbr-conjugate) is a logarithmically homogeneous barrier with parameter $n$ for $K^{**} = K$. It is the **entropic barrier** of $K$. Let $p$ be the density on $K$ of the form $e^{-\langle s, y \rangle}/F_{K^*}(s)$ with mean $x$. The mean is $-\phi_{K^*}'(s)$ by @eq:scbr-moments, so $s$ is the maximizer in $(\phi_{K^*})_*(x)$. Hence
$$ (\phi_{K^*})_*(x) = -\langle s, x \rangle - \log F_{K^*}(s) = \int p \log p . $$
This is minus the entropy of $p$, hence the name. Bubeck and Eldan show the same for convex bodies [@bubeckeldan2015, Section 3].

::: example ex:scbr-entropic-cones (The function $\phi_K$ for three cones)
1. $K = \mathbb{R}^n_+$: the opening computation gives $\phi_K(x) = -\sum_i \log x_i$, with $\nu = n$.
2. $K = \mathbb{S}^n_+$, a cone in a space of dimension $N = n(n+1)/2$. For an invertible $A$, the linear map $L_A(Z) = A Z A^{\mathsf T}$ on $\mathbb{S}^n$ has $\lvert \det L_A \rvert = \lvert \det A \rvert^{n+1}$. For diagonal $A$ this holds since $L_A$ multiplies $Z_{ij}$ by $a_i a_j$, and each $a_i$ occurs $n + 1$ times in $\prod_{i \le j} a_i a_j$. An orthogonal $A$ keeps $\operatorname{tr}(Z^2)$, so $\lvert \det L_A \rvert = 1$. The general case follows from $A = U D V$ with $U, V$ orthogonal and $D$ diagonal, and $L_{AB} = L_A L_B$. Now let $X = A A^{\mathsf T}$ be positive definite. The substitution $Y = L_{A^{-\mathsf T}}(Z)$ maps $\mathbb{S}^n_+$ onto itself, with $\operatorname{tr}(XY) = \operatorname{tr}(Z)$. So $F_K(X) = (\det X)^{-(n+1)/2} F_K(I)$, and
$$ \phi_K(X) = -\tfrac{n+1}{2} \log \det X + \phi_K(I) . $$
This is $\frac{n+1}{2}$ times the barrier of @prop:scbr-standard-cones, with $\nu = \frac{n+1}{2} n = N$. For $\mathbb{S}^2_+$ we get $-\frac32 \log \det X$ plus a constant, with $\nu = 3$.
3. $K = \mathbb{L}^3$, which is self-dual. Integrate first over the last coordinate: $\int_{\lVert y \rVert}^\infty e^{-t\sigma} \, d\sigma = e^{-t \lVert y \rVert}/t$. Rotate so that $x = (a, 0)$ with $a = \lVert x \rVert < t$, and use polar coordinates (@thm:cvar-polar):
$$ F_K(x, t) = \frac1t \int_{\mathbb{R}^2} e^{-t \lVert y \rVert - \langle x, y \rangle} \, dy = \frac1t \int_0^{2\pi} \!\! \int_0^\infty e^{-\varrho (t + a \cos \alpha)} \varrho \, d\varrho \, d\alpha = \frac1t \int_0^{2\pi} \frac{d\alpha}{(t + a \cos \alpha)^2} . $$
The substitution $u = \tan(\alpha/2)$ gives $\int_0^{2\pi} \frac{d\alpha}{t + a \cos \alpha} = \int_{\mathbb{R}} \frac{2 \, du}{(t + a) + (t - a) u^2} = \frac{2\pi}{\sqrt{t^2 - a^2}}$. The derivative in $t$ (@thm:mct-parameter-derivative) gives $\int_0^{2\pi} \frac{d\alpha}{(t + a \cos \alpha)^2} = \frac{2\pi t}{(t^2 - a^2)^{3/2}}$. So
$$ F_K(x, t) = \frac{2\pi}{(t^2 - \lVert x \rVert^2)^{3/2}} , \qquad \phi_K(x, t) = -\tfrac32 \log (t^2 - \lVert x \rVert^2) + \log 2\pi . $$
This has $\nu = 3$, while $-\log(t^2 - \lVert x \rVert^2)$ has $\nu = 2$. So $\phi_K$ is good, but it is not always the best.
:::

Without the hypothesis that $K$ is proper, the construction fails. For the half-plane $K = \{ x_1 \ge 0 \}$ in $\mathbb{R}^2$, the dual cone $K^* = \{ (\tau, 0) : \tau \ge 0 \}$ is a ray. It has measure $0$, so $F_K = 0$ and $\phi_K = -\infty$. Yet $-\log x_1$ is a $1$-barrier on the open half-plane. The integral does not find it.

Now we pass from cones to general sets. A closed convex set $C$ *contains no line* if there are no $x$ and $d \ne 0$ with $x + \tau d \in C$ for all $\tau \in \mathbb{R}$.

::: corollary cor:scbr-all-domains (A barrier for each convex set) {lean="none: Mathlib has no self-concordant barriers"}
Let $C \subseteq \mathbb{R}^n$ be a closed convex set with interior points that contains no line. Then $\operatorname{int} C$ has an $(n+1)$-barrier.
:::

::: proof
Let $K$ be the closure of $K_0 = \{ (t x, t) : x \in C , \ t > 0 \}$ in $\mathbb{R}^{n+1}$. The set $K_0$ is a convex cone: $t(x, 1) + t'(x', 1) = (t + t') (z, 1)$ with $z = \frac{t x + t' x'}{t + t'} \in C$. So $K$ is a closed convex cone. The map $(x, t) \mapsto (t x, t)$ is a homeomorphism of $\mathbb{R}^n \times (0, \infty)$ onto itself. So $\{ (t x, t) : x \in \operatorname{int} C , \ t > 0 \}$ is open, and it lies in $K$. Hence $K$ has interior points, and $(x, 1) \in \operatorname{int} K$ for $x \in \operatorname{int} C$.

*The points of $K$.* Let $(t_k x_k, t_k) \to (w, t)$ with $x_k \in C$. If $t > 0$, then $x_k \to w/t$, and $w/t \in C$ since $C$ is closed. If $t = 0$, then $w$ is a direction of recession, that is, $w$ is in the [[recession-cone|recession cone]] of $C$. Indeed, let $x \in C$ and $\tau \ge 0$. For $k$ so large that $\tau t_k \le 1$, the point $(1 - \tau t_k) x + \tau t_k x_k$ lies in $C$. It tends to $x + \tau w$, so $x + \tau w \in C$.

*$K$ is pointed.* Let $(w, t)$ and $(-w, -t)$ lie in $K$. Both last coordinates are $\ge 0$, so $t = 0$. Then $w$ and $-w$ are directions of recession, so for $x \in C$ the whole line $x + \tau w$ lies in $C$. Hence $w = 0$, and $K$ is a proper cone.

*The interior.* If $(x, 1) \in \operatorname{int} K$, then $(x + v, 1) \in K$ for all small $v$, so $x + v \in C$ by the description of the points of $K$ with $t = 1$. So $x \in \operatorname{int} C$. With the first paragraph, $\{ x : (x, 1) \in \operatorname{int} K \} = \operatorname{int} C$.

By @thm:scbr-entropic, $\phi_K$ is an $(n+1)$-barrier on $\operatorname{int} K \subseteq \mathbb{R}^{n+1}$. The affine map $A(x) = (x, 1)$ meets $\operatorname{int} K$, and $A^{-1}(\operatorname{int} K) = \operatorname{int} C$. By @prop:scbr-barrier-rules, part 2, $\phi_K \circ A$ is an $(n+1)$-barrier on $\operatorname{int} C$.
:::

For the square $(0, 1)^2$ the corollary gives $\nu \le 3$. The logarithmic barrier has the parameter $2$ (@exr:scbr-box), which is best by @sec:scbr-lower-bounds. For a polytope with $m$ facets the logarithmic barrier is an $m$-barrier, and $m$ can be much larger than $n + 1$.

Sharper results are known; we state them without proof. Bubeck and Eldan prove that the entropic barrier of a convex body in $\mathbb{R}^n$ is a $(1 + \varepsilon_n) n$-barrier, with $\varepsilon_n \le 100 \sqrt{\log(n)/n}$ for $n \ge 80$ [@bubeckeldan2015, Theorem 1]. Lee and Yue prove that the universal barrier of each proper convex domain in $\mathbb{R}^n$, in their terms, is an $n$-barrier [@leeyue2021]. Chewi proves that the entropic barrier of each convex body in $\mathbb{R}^n$ is an $n$-barrier [@chewi2023]. By @sec:scbr-lower-bounds the value $n$ cannot be improved for the cube. These barriers are integrals in high dimension, and their gradients and Hessians are hard to compute. In practice we use the explicit barriers of @sec:scbr-cones and the rules of @sec:scbr-parameter.

::: check chk:scbr-entropic
1. Compute $F_K$ for $K = \mathbb{R}_+$ and for $K = \mathbb{R}^2_+$ directly from @eq:scbr-laplace.
2. For the density $e^{-t}$ on $[0, \infty)$, which interval $I$ appears in the proof of @lem:scbr-third-moment?
3. The cone of @cor:scbr-all-domains for $C = [0, \infty)$ is a cone in $\mathbb{R}^2$. Which cone is it, and which barrier on $(0, \infty)$ does the proof give?
:::
