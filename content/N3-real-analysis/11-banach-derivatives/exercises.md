---
title: Exercises
---

::: exercise exr:bder-linear-bilinear-maps {level=1}
Find the derivative of each map on $C[0, 1]$ with the max norm, and bound the remainder.

1. $L(f) = \int_0^1 x f(x) \, dx$.
2. $Q(f) = f(0) f(1)$.
3. $P(f, g) = \int_0^1 f g \, dx$ on $C[0, 1] \times C[0, 1]$.
:::

::: exercise exr:bder-cube-integral {level=1}
Let $F(f) = \int_0^1 f(x)^3 \, dx$ on $C[0, 1]$.

1. Show that $DF(f) h = 3 \int_0^1 f^2 h \, dx$, with a remainder of norm at most $(3 \lVert f \rVert_\infty + \lVert h \rVert_\infty) \lVert h \rVert_\infty^2$.
2. Show that $\lVert DF(f) - DF(g) \rVert \le 3 (\lVert f \rVert_\infty + \lVert g \rVert_\infty) \lVert f - g \rVert_\infty$, so $F$ is $C^1$.
3. Find the functions $f$ with $DF(f) = 0$.
:::

::: exercise exr:bder-gateaux-examples {level=1}
1. Let $f(x, y) = x^2 y / (x^4 + y^2)$ for $(x, y) \ne 0$, and $f(0) = 0$. Show that $\partial_v f(0) = u^2 / w$ for $v = (u, w)$ with $w \ne 0$, and $\partial_v f(0) = 0$ for $w = 0$. Is $v \mapsto \partial_v f(0)$ linear? Is $f$ continuous at $0$?
2. Let $f(x) = \lVert x \rVert_\infty = \max(|x_1|, |x_2|)$ on $\mathbb{R}^2$. Show that $f$ has the Gâteaux derivative $h \mapsto h_1$ at $(1, 0)$. At $(1, 1)$, show that the quotient $(f(a + t v) - f(a))/t$ tends to $\max(v_1, v_2)$ as $t \to 0^+$ and to $\min(v_1, v_2)$ as $t \to 0^-$. In which directions does $\partial_v f(1, 1)$ exist?
:::

::: exercise exr:bder-chain-examples {level=1}
Use the chain rule and @ex:bder-square-integral to differentiate these maps on $C[0, 1]$.

1. $f \mapsto \sin \big( \int_0^1 f^2 \big)$.
2. $f \mapsto \big( \int_0^1 f \big)^2$.
3. $f \mapsto \int_0^1 e^{f(x)} \, dx$. Use @prop:bder-superposition.
:::

::: exercise exr:bder-square-inverse {level=2}
Let $X$ be a Banach space, and write $L(X)$ for $L(X, X)$.

1. Show that $f(A) = A^2$ on $L(X)$ has $Df(A) H = AH + HA$. When is this $2AH$?
2. Show that $A \mapsto A^n$ has the derivative $H \mapsto \sum_{k = 0}^{n - 1} A^k H A^{n - 1 - k}$.
3. Differentiate the identity $A \, A^{-1} = I$ with the product rule, and find @eq:bder-inverse-derivative again. Why does this not prove that $A \mapsto A^{-1}$ is differentiable?
:::

::: exercise exr:bder-gateaux-discontinuous {level=2}
Let $f(x, y) = 1$ when $y = x^2$ and $x \ne 0$, and $f(x, y) = 0$ otherwise.

1. Show that each line through the origin meets the parabola $y = x^2$ in at most one point other than the origin.
2. Deduce that $\partial_v f(0) = 0$ for each $v$, so that $f$ has the Gâteaux derivative $0$ at the origin.
3. Show that $f$ is not continuous at the origin.
:::

::: exercise exr:bder-mean-value-bound {level=2}
1. Let $f(x, y) = \big( \tfrac12 \sin(x + y), \tfrac12 \cos(x - y) \big)$ on $\mathbb{R}^2$ with the Euclidean norm. Show that $\lVert Df(x, y) \rVert \le 1/\sqrt2$, and deduce that $f$ is a contraction of $\mathbb{R}^2$.
2. Let $f(t) = (t^2, t^3)$. Show that there is no $\xi \in (0, 1)$ with $f(1) - f(0) = f'(\xi)$, and check @thm:bder-mean-value on $[0, 1]$.
3. Let $f \colon U \to Y$ be differentiable on an open convex set $U$ with $\lVert Df(x) - I \rVert \le \frac12$, where $Y = X$. Show that $\frac12 \lVert x - x' \rVert \le \lVert f(x) - f(x') \rVert \le \frac32 \lVert x - x' \rVert$.
:::

::: exercise exr:bder-superposition-l1 {level=2}
Give $C[0, 1]$ the norm $\lVert h \rVert_1 = \int_0^1 |h|$, and let $N(f) = \sin \circ f$.

1. Show that if $N$ is differentiable at $0$, then $DN(0) h = h$. Use the directional derivatives.
2. Let $h_n$ be the tent with $h_n(\tfrac12) = \pi$, which is linear on $[\tfrac12 - \tfrac1n, \tfrac12]$ and on $[\tfrac12, \tfrac12 + \tfrac1n]$ and zero elsewhere. Show that $\lVert h_n \rVert_1 = \pi/n$ and $\lVert \sin \circ h_n - h_n \rVert_1 = (\pi^2 - 4)/(n \pi)$.
3. Deduce that $N$ is not differentiable at $0$ for this norm.
:::

::: exercise exr:bder-strict-needed {level=2}
Let $f(x) = x + 2 x^2 \sin(1/x)$ for $x \ne 0$, and $f(0) = 0$.

1. Show that $f'(0) = 1$.
2. Show that $f'(x) < 0$ at $x = 1/(2\pi n)$ for large $n$, and deduce that $f$ is not injective on any interval about $0$.
3. Show that $f$ is not strictly differentiable at $0$. Which hypothesis of @thm:bder-inverse-function fails?
:::

::: exercise exr:bder-newton-compute {level=2 compute=true}
Use the program `newtonbvp` of @sec:bder-newton, or write your own.

1. For $\lambda = 1$ and $n = 99$, run Newton's method from $u = 0$. Print the max norms of the steps and the ratios $\lVert s_{k+1} \rVert / \lVert s_k \rVert^2$.
2. Repeat for $n = 49$ and $n = 199$, and compare $u(\tfrac12)$ with the exact value $0.140539$. How does the error change with $h$?
3. Find the upper solution for $\lambda = 1, 2, 3$ from starts $c x(1 - x)$, and record $u(\tfrac12)$. Which values of $c$ lead to it?
4. Show that the method fails to converge for $\lambda = 4$, and locate the value of $\lambda$ near $3.51$ where the two solutions meet.
:::

::: exercise exr:bder-lean {level=2 lean=true}
In Mathlib a bounded bilinear map is `IsBoundedBilinearMap 𝕜 b` for a map `b : E × F → G`, and its derivative at `p` is `h.deriv p`. State and prove in Lean that a bounded bilinear map has the derivative @eq:bder-bilinear at each point, and apply it to the product of real numbers. Use `IsBoundedBilinearMap.hasFDerivAt` and `isBoundedBilinearMap_mul`.
:::

::: lean exr:bder-lean
:::

::: exercise exr:bder-global-inverse {level=3}
Let $X$ and $Y$ be Banach spaces, let $A \in L(X, Y)$ be invertible with $\beta = \lVert A^{-1} \rVert$, and let $f \colon X \to Y$ be $C^1$ with $\lVert Df(x) - A \rVert \le 1/(2\beta)$ for all $x \in X$.

1. Show that $\varphi_y(x) = x + A^{-1}(y - f(x))$ is a contraction of $X$ for each $y \in Y$.
2. Deduce that $f$ is a bijection of $X$ onto $Y$, and that its inverse $g$ is Lipschitz with constant $2\beta$.
3. Show that $g$ is $C^1$.
4. Apply the result to $f(x) = 2x + \sin x$ on $\mathbb{R}$, and to $u \mapsto u' + \frac14 \sin u$ from $\{ u \in C^1[0, 1] : u(0) = 0 \}$ to $C[0, 1]$.
:::

::: exercise exr:bder-inverse-from-implicit {level=3}
Derive the first part of @thm:bder-inverse-function from @thm:bder-implicit-function. Apply the implicit function theorem to $F(y, x) = f(x) - y$ near $(f(a), a)$, and show that the map $g$ it gives is a local inverse of $f$. Then find $Dg$ from @eq:bder-implicit-derivative.
:::

::: exercise exr:bder-newton-schulz {level=3}
Let $X$ be a Banach space, and let $A \in L(X)$ be invertible.

1. Show that Newton's method for $f(B) = B^{-1} - A$ on the invertible operators has the step $N(B) = 2B - BAB$.
2. Let $B_{k+1} = 2B_k - B_k A B_k$. Show that $I - A B_{k+1} = (I - A B_k)^2$.
3. Deduce that $B_k \to A^{-1}$ when $\lVert I - A B_0 \rVert < 1$, and bound $\lVert I - A B_k \rVert$. Why does this method use no inverse?
:::

::: exercise exr:bder-bratu-contraction {level=3}
Let $K$ be the operator of @ex:bder-integral-equation, with $\lVert K \rVert = 1/8$, and let $T(u) = K(e^u)$ on $C[0, 1]$.

1. Show that a function $u$ with $u = T(u)$ is $C^2$ and solves $-u'' = e^u$ with $u(0) = u(1) = 0$.
2. Let $E = \{ u : \lVert u \rVert_\infty \le 0.15 \}$. Show that $T$ maps $E$ into $E$ and is a contraction of $E$ with constant $e^{0.15}/8 < 0.15$.
3. Deduce that the problem has exactly one solution in $E$, and compare with the value $u(\tfrac12) = 0.1405$ of @sec:bder-newton.
4. Show that a solution $u$ with $u \ge 0$ and $\lVert u \rVert_\infty \le 0.15$ also satisfies $u \ge x(1 - x)/2$.
:::

::: exercise exr:bder-operator-exp {level=3}
Let $X$ be a Banach space, and let $\exp(A) = \sum_{k \ge 0} A^k / k!$ on $L(X)$. Let $P_k(A) H = \sum_{j = 0}^{k - 1} A^j H A^{k - 1 - j}$, the derivative of $A \mapsto A^k$ from @exr:bder-square-inverse.

1. Show that the series converges absolutely, with $\lVert \exp(A) \rVert \le e^{\lVert A \rVert}$.
2. Let $a = \lVert A \rVert$ and $t = \lVert H \rVert$. Expand $(A + H)^k$ and show that $\lVert (A + H)^k - A^k - P_k(A) H \rVert \le (a + t)^k - a^k - k a^{k - 1} t$. Deduce that $\exp$ is differentiable, with $D\exp(A) = \sum_{k \ge 1} P_k(A)/k!$ and a remainder of norm at most $e^{a + t} - e^a - t e^a$.
3. Show that $\lVert P_k(A) - P_k(B) \rVert \le k (k - 1) R^{k - 2} \lVert A - B \rVert$ for $\lVert A \rVert, \lVert B \rVert \le R$. Deduce that $\exp$ is $C^1$.
4. Deduce that there are open sets $U_0 \ni 0$ and $V_0 \ni I$ such that each $B \in V_0$ is $\exp(A)$ for exactly one $A \in U_0$.
5. Show that $D\exp(A) H = \exp(A) H$ when $AH = HA$. Find $2 \times 2$ matrices with $D\exp(A) H \ne \exp(A) H$.
:::

::: exercise exr:bder-lyusternik-graves {level=4 source=graves1950}
Let $X$ and $Y$ be Banach spaces, let $f \colon U \to Y$ be $C^1$ near $a$, and let $Df(a)$ have a bounded right inverse $R \in L(Y, X)$, with $Df(a) R = I$. Show that the image of each ball about $a$ contains a ball about $f(a)$, as follows.

1. Choose $r$ with $\lVert Df(x) - Df(a) \rVert \le 1/(2 \lVert R \rVert)$ on $\bar B(a, r)$. For $y$ near $f(a)$ let $x_0 = a$ and $x_{k+1} = x_k + R(y - f(x_k))$.
2. Show that $y - f(x_{k+1}) = -\big( f(x_{k+1}) - f(x_k) - Df(a)(x_{k+1} - x_k) \big)$, and deduce that $\lVert y - f(x_{k+1}) \rVert \le \frac12 \lVert y - f(x_k) \rVert$.
3. Show that $(x_k)$ is a Cauchy sequence in $\bar B(a, r)$ when $\lVert y - f(a) \rVert < r / (2 \lVert R \rVert)$, and that its limit $x$ satisfies $f(x) = y$.
4. Show that $f(x) = x_1^2 + x_2^2 - x_3$ on $\mathbb{R}^3$ maps each ball about $0$ onto a set that contains an interval about $0$, although $f$ is not injective near $0$.
:::

::: exercise exr:bder-kantorovich {level=4 source=ortega2000}
Prove @thm:bder-kantorovich. Let $\gamma = \beta L$, $q(t) = \frac12 \gamma t^2 - t + \eta$ and $t_0 = 0$, $t_{k+1} = t_k - q(t_k)/q'(t_k)$.

1. Show that $t_k$ increases to the smaller root $t^*$ of $q$.
2. Show by induction that $\lVert Df(x_k)^{-1} \rVert \le \beta / (1 - \gamma t_k) = -\beta / q'(t_k)$ and $\lVert x_{k+1} - x_k \rVert \le t_{k+1} - t_k$. Use @prop:bder-inverse-operators and the bound $\lVert f(x_{k+1}) \rVert \le \frac12 L \lVert x_{k+1} - x_k \rVert^2$. For this bound, prove first a form of @lem:bder-mean-value-curve with $\lVert \varphi'(t) \rVert \le \psi'(t)$ for a real $C^1$ function $\psi$, with the conclusion $\lVert \varphi(1) - \varphi(0) \rVert \le \psi(1) - \psi(0)$.
3. Deduce that $(x_k)$ converges to a zero of $f$ in $\bar B(x_0, t^*)$.
4. For $h = \frac12$ show that the convergence of $t_k$ is only linear, with $t^* - t_k = 2^{-k} t^*$.
:::
