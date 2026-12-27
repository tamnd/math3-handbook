---
title: Linear differential equations at infinity
---

## A series that satisfies the equation

Consider $w'' = q(x) w$ for large $x$, where $q$ tends to 1 or to $-1$. If $q$ is constant, the solutions are $e^{\pm x}$ or $e^{\pm ix}$. If $q$ has an expansion in powers of $\frac1x$, we try the same functions with a correction. We treat the two cases together. Let $\kappa$ be one of the numbers $1, -1, i, -i$, and let
$$ q(x) \sim \kappa^2 + \sum_{j=1}^{\infty} q_j x^{-j} , \qquad w = e^{\kappa x} \, x^\rho \sum_{k=0}^{\infty} a_k x^{-k} , \qquad a_0 = 1 . $$ {#eq:asxp-ansatz}
For $w = e^{\kappa x} u$ the equation $w'' = q w$ becomes $u'' + 2\kappa u' = (q - \kappa^2) u$. We put the series for $u$ into it and compare the coefficients of $x^{\rho - k - 1}$ for $k \ge 0$:
$$ 2\kappa (\rho - k) \, a_k + (\rho - k + 1)(\rho - k) \, a_{k-1} = \sum_{j=1}^{k+1} q_j a_{k+1-j} \qquad (a_{-1} = 0) . $$ {#eq:asxp-compare}
For $k = 0$ this says $2\kappa\rho = q_1$. With this value of $\rho$ the terms with $a_k$ give $-2\kappa k a_k$, so for $k \ge 1$
$$ \rho = \frac{q_1}{2\kappa} , \qquad a_k = \frac{1}{2\kappa k} \Big( (\rho - k + 1)(\rho - k) \, a_{k-1} - \sum_{j=2}^{k+1} q_j a_{k+1-j} \Big) . $$ {#eq:asxp-ode-recurrence}

All coefficients are determined. The factor $(\rho - k + 1)(\rho - k)$ grows like $k^2$, and we divide only by $k$. So $a_k$ usually grows like $\frac{k!}{(2\kappa)^k}$, and the series diverges. Henri Poincaré showed that it still describes solutions, and this was the beginning of the theory [@poincare1886].

The first correction is the power $x^\rho$, and it comes from $q_1$. It is not small.

::: pitfall pit:asxp-power (The coefficient of 1/x changes the size)
The solutions of $w'' = (1 + \frac2x) w$ do not behave like $e^{\pm x}$. Here $\rho = \pm 1$, and they behave like $x e^x$ and $\frac{e^{-x}}{x}$. In fact $w = x e^x$ is an exact solution. A term $\frac{q_2}{x^2}$ in $q$ changes only the later coefficients.
:::

The partial sums of the series satisfy the equation up to a small error.

::: lemma lem:asxp-partial-sums (Partial sums in the equation) {lean="none: Mathlib has no asymptotic expansions"}
Let $q$ be a function with the expansion in @eq:asxp-ansatz as $x \to \infty$, and let $\rho$ and $a_k$ be as in @eq:asxp-ode-recurrence. For $N \ge 1$ let $W_N(x) = e^{\kappa x} x^\rho \sum_{k=0}^{N-1} a_k x^{-k}$. Then $W_N'' - q W_N = e^{\kappa x} x^\rho g_N(x)$ with $g_N(x) = O(x^{-N-1})$ as $x \to \infty$.
:::

::: proof
We have $q(x) - \kappa^2 = \sum_{j=1}^{N} q_j x^{-j} + O(x^{-N-1})$. We put this and $W_N$ into the equation. Up to $e^{\kappa x} x^\rho \, O(x^{-N-1})$, $W_N'' - q W_N$ is then a finite sum of terms $e^{\kappa x} x^{\rho - k - 1}$ with constant coefficients. For $k < N$ the coefficient is the difference of the two sides of @eq:asxp-compare, and it is 0. The terms with $k \ge N$ are $e^{\kappa x} x^\rho \, O(x^{-N-1})$.
:::

## Solutions with this expansion

::: theorem thm:asxp-irregular (Solutions at infinity, exponential case) {lean="none: Mathlib has no asymptotic expansions of solutions"}
Let $x_0 > 0$, let $q \colon [x_0, \infty) \to \mathbb{R}$ be continuous, and let $q(x) \sim 1 + \sum_{k \ge 1} q_k x^{-k}$ as $x \to \infty$. Then $w'' = q w$ has real solutions $w_+$ and $w_-$ on $[x_0, \infty)$ with
$$ w_\pm(x) \sim e^{\pm x} x^{\pm q_1/2} \sum_{k=0}^{\infty} a_k^\pm x^{-k} , \qquad a_0^\pm = 1 , \qquad (x \to \infty) , $$ {#eq:asxp-irregular}
where $a_k^\pm$ comes from @eq:asxp-ode-recurrence with $\kappa = \pm 1$. The solution $w_-$ is unique. All solutions with the expansion of $w_+$ are the functions $w_+ + \alpha w_-$ with $\alpha \in \mathbb{R}$.
:::

The plan is as follows. We write $w = W_N + \varepsilon$ with a large $N$. The equation for $\varepsilon$ is $\varepsilon'' - \varepsilon = (q - 1) \varepsilon - G$ with a small function $G$. We solve the left side with an integral, and get an integral equation for $\varepsilon$. For $w_-$ the integral starts at infinity. For $w_+$ one part starts at infinity and the other part at a finite point. The equation is a contraction if $N$ is large. Finally we show that the solutions for different $N$ fit together.

::: proof
There are $Q > 0$ and $X_0 \ge \max(1, x_0)$ with $|q(x) - 1| \le \frac Qx$ for $x \ge X_0$. By @thm:lvar-global, applied to the system for $(w, w')$, each solution on an interval $[X, \infty)$ extends to $[x_0, \infty)$. So we may work with large $x$.

*The solution $w_-$.* Let $\kappa = -1$, $\rho = -\frac{q_1}{2}$ and $N \ge \max(1, \rho + Q)$. Let $G = W_N'' - q W_N = e^{-x} x^\rho g_N$ as in @lem:asxp-partial-sums. The function $w = W_N + \varepsilon$ is a solution exactly if $\varepsilon'' - \varepsilon = P$ with $P = (q - 1) \varepsilon - G$. If $P(t) e^{t}$ is integrable, then $\varepsilon(x) = \int_x^\infty \sinh(t - x) P(t) \, dt$ satisfies $\varepsilon'' - \varepsilon = P$. This follows by differentiation. With $\varepsilon = e^{-x} h$ it becomes
$$ h(x) = \int_x^\infty \frac{1 - e^{-2(t - x)}}{2} \, \Big( (q(t) - 1) h(t) - t^\rho g_N(t) \Big) dt . $$ {#eq:asxp-volterra}
Let $B$ be the space of continuous functions $h$ on $[X_0, \infty)$ with $\lVert h \rVert = \sup x^{N - \rho} |h(x)| < \infty$. It is complete. The factor before the bracket lies in $[0, \frac12]$. So the part of the right side with $h$ is at most
$$ \frac12 \int_x^\infty \frac Qt \, \lVert h \rVert \, t^{\rho - N} \, dt = \frac{Q}{2 (N - \rho)} \, \lVert h \rVert \, x^{\rho - N} , $$
and $\frac{Q}{2(N - \rho)} \le \frac12$. The part with $g_N$ is $O(x^{\rho - N})$, so it is in $B$. Hence the right side of @eq:asxp-volterra is a contraction of $B$ with the factor $\frac12$, and it has a fixed point $h$. This gives a solution with
$$ w(x) = e^{-x} x^\rho \Big( \sum_{k=0}^{N-1} a_k^- x^{-k} + O(x^{-N}) \Big) . $$ {#eq:asxp-one-n}

*The solution $w_+$.* Let $\kappa = 1$, $\rho = \frac{q_1}{2}$ and $N \ge \max(1, \rho + 2Q)$, and let $m = N + 1 - \rho$. Again $\varepsilon'' - \varepsilon = P$ with $P = (q - 1) \varepsilon - G$, but now $G = e^x x^\rho g_N$ grows. We take $X \ge \max(X_0, m)$ and
$$ \varepsilon(x) = - \frac12 \int_x^\infty e^{x - t} P(t) \, dt - \frac12 \int_X^x e^{t - x} P(t) \, dt . $$
Two differentiations show that $\varepsilon'' - \varepsilon = P$. With $\varepsilon = e^x h$ and $P = e^t p$, that is $p = (q - 1) h - t^\rho g_N$, we get
$$ h(x) = - \frac12 \int_x^\infty p(t) \, dt - \frac12 \int_X^x e^{-2(x - t)} p(t) \, dt . $$ {#eq:asxp-two-sided}
Suppose that $|p(t)| \le A t^{-m}$ for $t \ge X$. The first term is at most $\frac{A}{2 (N - \rho)} \, x^{\rho - N}$. The function $t^{-m} e^t$ is increasing for $t \ge m$, so in the second integral $t^{-m} e^{t} \le x^{-m} e^x$. Hence the second term is at most $\frac A2 \, x^{-m} e^{-x} \int_X^x e^t \, dt \le \frac A2 \, x^{-m}$. Since $x \ge m \ge N - \rho$, this is at most $\frac{A}{2 (N - \rho)} \, x^{\rho - N}$. Together
$$ |h(x)| \le \frac{A}{N - \rho} \, x^{\rho - N} . $$
In the space $B$ on $[X, \infty)$ the part of $p$ with $h$ has $A = Q \lVert h \rVert$. So the right side of @eq:asxp-two-sided is a contraction with the factor $\frac{Q}{N - \rho} \le \frac12$. Its fixed point gives a solution with the form @eq:asxp-one-n, with $e^x$, $\rho = \frac{q_1}2$ and $a_k^+$.

*All $N$ together.* For each large $N$ we now have two solutions $w_-^{(N)}$ and $w_+^{(N)}$. Fix one large number $M$, and let $w_\pm = w_\pm^{(M)}$. The quotient $w_+ / w_-$ tends to infinity, so the two solutions are linearly independent. By @thm:lvar-dimension every solution is $w = \alpha w_- + \beta w_+$.

- Let $w$ be a solution with $w \, e^{x} x^{q_1/2} \to 1$. Then $\beta = 0$, because $w_+ e^x x^{q_1/2}$ is not bounded, and so $\alpha = 1$. Thus $w = w_-$. In particular $w_-$ is unique, and $w_-^{(N)} = w_-$ for all large $N$. So @eq:asxp-one-n holds for $w_-$ and all large $N$. For a smaller $N$ it follows, because the additional terms are $O(x^{-N})$.
- Let $w$ be a solution with $w \, e^{-x} x^{-q_1/2} \to 1$. Then $\beta = 1$, so $w = w_+ + \alpha w_-$. This holds for $w = w_+^{(N)}$ and each large $N$. Now $w_- e^{-x} x^{-q_1/2}$ is $O(x^{-K})$ for every $K$. So $w_+$ and $w_+^{(N)}$ have the same expansion up to the error $O(x^{-N})$, and $w_+$ has the expansion for all $N$. The same is true for $w_+ + \alpha w_-$ with any $\alpha$.
:::

The solution $w_-$ is called *recessive*. It is known as soon as we know its first term. The solution $w_+$ is *dominant*, and no expansion can tell us how much of $w_-$ it contains. This has a consequence for computation. If you integrate the equation numerically from left to right, a rounding error adds a small multiple of $w_+$, and it soon hides $w_-$. The decaying solution must be computed from right to left, or from its expansion.

## Oscillating solutions

::: corollary cor:asxp-oscillating (Solutions at infinity, oscillating case) {lean="none: Mathlib has no asymptotic expansions of solutions"}
Let $x_0 > 0$, let $q \colon [x_0, \infty) \to \mathbb{R}$ be continuous, and let $q(x) \sim -1 + \sum_{k \ge 1} q_k x^{-k}$ as $x \to \infty$. Then $w'' = q w$ has exactly one complex solution $w_+$ and exactly one complex solution $w_-$ on $[x_0, \infty)$ with
$$ w_\pm(x) \sim e^{\pm ix} x^{\mp i q_1/2} \sum_{k=0}^{\infty} a_k^\pm x^{-k} , \qquad a_0^\pm = 1 , \qquad (x \to \infty) , $$ {#eq:asxp-oscillating}
where $a_k^\pm$ comes from @eq:asxp-ode-recurrence with $\kappa = \pm i$. Moreover $w_- = \overline{w_+}$.
:::

::: proof
Let $\kappa = \pm i$. Then $\rho = \frac{q_1}{2\kappa} = \mp \frac{i q_1}{2}$ and $|e^{\kappa x} x^\rho| = 1$. Let $|q(x) + 1| \le \frac Qx$ for $x \ge X_0 \ge 1$, and let $N \ge \max(1, 2Q)$. For $w = W_N + \varepsilon$ the equation is $\varepsilon'' + \varepsilon = P$ with $P = (q + 1) \varepsilon - G$ and $G = O(x^{-N-1})$. We solve the integral equation $\varepsilon(x) = \int_x^\infty \sin(t - x) P(t) \, dt$ in the space with the norm $\sup x^N |\varepsilon(x)|$. The part with $\varepsilon$ is at most $\int_x^\infty \frac Qt \lVert \varepsilon \rVert t^{-N} \, dt = \frac QN \lVert \varepsilon \rVert x^{-N}$. So we have a contraction with the factor $\frac12$, and solutions $w_\pm^{(N)}$ with an error $O(x^{-N})$ after $N$ terms.

Fix one large $N$ and write $w_\pm$ for these solutions. Let $\vartheta(x) = x - \frac{q_1}{2} \ln x$, so $w_\pm = e^{\pm i\vartheta(x)} (1 + o(1))$. Let $\alpha w_+ + \beta w_- = (\gamma + o(1)) \, e^{i \vartheta(x)}$ with constants $\alpha, \beta, \gamma$. Then $\alpha + \beta e^{-2i\vartheta(x)} \to \gamma$. Since $\vartheta$ is continuous and tends to infinity, $e^{-2i\vartheta(x)}$ takes the values 1 and $-1$ for arbitrarily large $x$. So $\alpha + \beta = \gamma = \alpha - \beta$, and hence $\beta = 0$ and $\alpha = \gamma$. With $\gamma = 0$ we see that $w_+$ and $w_-$ are linearly independent. So they span the space of complex solutions, which has dimension 2 (apply @thm:lvar-dimension to real and imaginary parts). With $\gamma = 1$ we see that $w_+$ is the only solution with its first term. In particular it does not depend on $N$, and it has the expansion for all $N$. The conjugate of $w_+$ is a solution, because $q$ is real, and it has the first term of $w_-$. So it is $w_-$, and $w_-$ is unique too.
:::

The real solutions are the combinations $A \cos(\vartheta(x) + \phi) + O(\frac1x)$ with $\vartheta(x) = x - \frac{q_1}{2} \ln x$. If $q_1 \ne 0$, the phase shift against $\cos x$ grows without bound, although $q \to -1$.

::: example ex:asxp-decaying (A decaying solution)
Let $w'' = \big( 1 - \frac{1}{4x^2} \big) w$ for $x > 0$. Here $q_2 = -\frac14$, and all other $q_j$ are 0. For $\kappa = -1$ we get $\rho = 0$ and
$$ a_k = - \frac{1}{2k} \Big( k(k - 1) + \frac14 \Big) a_{k-1} = - \frac{(k - \frac12)^2}{2k} \, a_{k-1} . $$
Hence
$$ w_-(x) \sim e^{-x} \Big( 1 - \frac{1}{8x} + \frac{9}{128 x^2} - \frac{75}{1024 x^3} + \cdots \Big) . $$
At $x = 10$ the exact factor is $e^{10} w_-(10) = 0.98813927$. The first correction gives $0.9875$, the second one $0.98820313$, and the third one $0.98812988$.

How do we know the exact factor? Let $g(x) = \int_1^\infty e^{-xu} (u^2 - 1)^{-1/2} \, du$ for $x > 0$. We may differentiate under the integral sign (@lem:gmfn-parameter), and
$$ x g'' + g' - x g = \int_1^\infty e^{-xu} \, \frac{x (u^2 - 1) - u}{\sqrt{u^2 - 1}} \, du = 0 , $$
because the integrand is the derivative of $- e^{-xu} \sqrt{u^2 - 1}$, which is 0 at $u = 1$ and at infinity.

So $w = \sqrt x \, g$ satisfies $w'' = \frac{1}{\sqrt x} (x g'' + g') - \frac{g}{4 x^{3/2}} = (1 - \frac{1}{4x^2}) w$. With $u = 1 + 2s$ we find $g(x) = e^{-x} I(2x)$ for the integral $I$ of @ex:asxp-watson. By @eq:asxp-sqrt-integral, $\sqrt{\frac{2x}{\pi}} \, g(x) \, e^{x} \to 1$. The uniqueness in @thm:asxp-irregular gives
$$ w_-(x) = \sqrt{\frac{2x}{\pi}} \, e^{-x} \, I(2x) . $$
Now @eq:asxp-sqrt-integral at $2x$ is the same series, as it must be. The function $g$ is a Bessel function, and Chapter 9 returns to it.
:::

::: check chk:asxp-ode
1. Find $\rho$, $a_1$ and $a_2$ for the decaying solution of $w'' = (1 + \frac2x) w$.
2. Let $w'' = (1 + \frac{2}{x^2}) w$. Show that the series for $\kappa = -1$ ends after two terms, and write down $w_-$.
3. Why can $w_+$ in @thm:asxp-irregular not be unique, although all its coefficients are?
:::
