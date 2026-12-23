---
title: Means over spheres
---

## A maximal function on spheres

Let $S$ be the unit sphere in $\mathbb{R}^n$ with $n \ge 2$, and let $f$ be a Borel function on $\mathbb{R}^n$. The mean of $f$ over the sphere with the center $x$ and the radius $r$ is
$$ A_r f(x) = \frac{1}{\sigma(S)} \int_S f(x - ru) \, d\sigma(u) , \qquad M_S f(x) = \sup_{r > 0} A_r |f|(x) . $$ {#eq:hos-spherical}
The function $M_S f$ is the **spherical maximal function** of $f$. The maximal function $Mf$ of Chapter 1 uses balls. In polar coordinates the mean over a ball is a mean of the means over spheres. So $Mf \le M_S f$, and a bound for $M_S$ is a stronger statement.

A sphere is a null set. So it is not clear that $M_S f$ is finite anywhere for $f \in L^p$, or that it is the same for functions that are equal almost everywhere. For small $p$ it is not finite.

::: example ex:hos-spherical (A function whose means are infinite)
Let $f(x) = |x|^{1-n} \big( \log \frac{1}{|x|} \big)^{-1}$ for $0 < |x| < \frac12$ and $f(x) = 0$ for the other $x$. In polar coordinates
$$ \int f^p \, dx = \sigma(S) \int_0^{1/2} s^{(n-1)(1-p)} \Big( \log\frac1s \Big)^{-p} \, ds . $$ {#eq:hos-singular}
For $p = \frac{n}{n-1}$ the integrand is $\frac1s (\log\frac1s)^{-p}$, and the integral is finite. So $f \in L^p$ for $1 \le p \le \frac{n}{n-1}$. Now let $x \ne 0$. The sphere with the center $x$ and the radius $|x|$ contains the point $0$ (@fig:hos-spherical). It is a surface of dimension $n - 1$, so the part of it with $|y| \le \varepsilon$ gives at least
$$ c \int_0^\varepsilon s^{1-n} \Big( \log\frac1s \Big)^{-1} s^{n-2} \, ds = c \int_0^\varepsilon \frac{ds}{s \log\frac1s} = \infty . $$
At $x = 0$ the means tend to $\infty$ for $r \to 0$. So $M_S f = \infty$ everywhere.
:::

::: figure fig:hos-spherical {fig=n13-hos-spherical width=0.9}
Left: circles with different centers $x$ and the radius $|x|$. All of them go through the singular point $0$. Right: the function of @ex:hos-spherical for $n = 2$ along a line through $0$.
:::

::: theorem thm:hos-spherical (Spherical maximal theorem) {lean="none: new; Mathlib has no spherical means"}
Let $n \ge 3$ and $\frac{n}{n-1} < p < \infty$. There is a constant $C = C(n, p)$ such that for each Borel function $f \in L^p(\mathbb{R}^n)$ the function $M_S f$ is measurable (for Lebesgue sets) and
$$ \lVert M_S f \rVert_p \le C \, \lVert f \rVert_p . $$ {#eq:hos-spherical-bound}
:::

By the example the condition on $p$ is the best possible. The proof cuts the measure $\sigma$ into frequency pieces. The piece at the frequencies of size $2^j$ is a smooth function, concentrated on a shell of thickness $2^{-j}$ and with the height $2^j$. So its maximal function has a weak bound on $L^1$ with a constant of order $2^j$. On $L^2$ the decay of $\hat\sigma$ makes the constant small, of order $2^{-j(n-2)/2}$. Interpolation gives a constant $C2^{-j\varepsilon}$ for the exponents $p$ of the theorem, and we can add the pieces.

## The frequency pieces

With $\Phi$ and $\psi$ from @eq:hlp-cutoff let
$$ \sigma^0 = \sigma * \Phi , \qquad \sigma^j = \sigma * \psi_{2^{-j}} \quad (j \ge 1) , \qquad M_j f = \sup_{r > 0} |f * (\sigma^j)_r| . $$ {#eq:hos-pieces}
The function $\sigma^j$ is smooth, and its transform is $m_0 = \hat\sigma \hat\Phi$ for $j = 0$ and $m_j(\xi) = \hat\sigma(\xi) \, \hat\psi(2^{-j}\xi)$ for $j \ge 1$. These functions are in $C_c^\infty(\mathbb{R}^n)$, so $\sigma^j$ is a Schwartz function.

::: lemma lem:hos-pieces (Bounds for one piece) {lean="none: new; Mathlib has no spherical means"}
There is a constant $C = C(n)$ such that for all $j \ge 0$
$$ M_j f \le C 2^j \, Mf \quad (f \in L^1_{\mathrm{loc}}) , \qquad \lVert M_j f \rVert_2 \le C 2^{-j(n-2)/2} \, \lVert f \rVert_2 \quad (f \in L^2) . $$ {#eq:hos-piece-bounds}
:::

::: proof
*The first bound.* We claim that $|\sigma^j(x)| \le C 2^j (1 + |x|)^{-n-1}$. Then @thm:hmx-majorant gives the bound. A ball of radius $s$ has $\sigma$ measure at most $C s^{n-1}$, by @eq:hos-surface-measure for small $s$ and by $\sigma(S) < \infty$ for the others. We use $|\psi(z)| \le C (1 + |z|)^{-n-1}$. For $|x| \le 2$ we cut $S$ into the parts with $|x - u| \le 2^{-j}$ and $2^{i-1-j} < |x - u| \le 2^{i-j}$ for $i \ge 1$:
$$ |\sigma^j(x)| \le \int_S 2^{jn} |\psi(2^j (x - u))| \, d\sigma(u) \le C 2^{jn} \sum_{i \ge 0} 2^{-i(n+1)} \, 2^{(i-j)(n-1)} = C 2^j \sum_{i \ge 0} 2^{-2i} . $$
For $|x| > 2$ all $u \in S$ have $|x - u| \ge \frac{|x|}{2}$, so $|\sigma^j(x)| \le C 2^{jn} (2^j |x|)^{-n-1} \le C |x|^{-n-1}$. For $j = 0$ the argument is the same with $\Phi$.

*The second bound for $f \in C_c(\mathbb{R}^n)$.* For $j = 0$ it follows from the first bound, as $M$ is bounded on $L^2$. Let $j \ge 1$ and $F_r = f * (\sigma^j)_r$. Then $\hat F_r(\xi) = \hat f(\xi) \, m_j(r\xi)$. We bound the supremum over $r$ by an integral over $r$ of $F_r$ and its derivative. Let $G_r = r \, \partial_r F_r$. As $m_j$ has compact support, we may differentiate the inversion formula for $F_r(x)$ under the integral, and
$$ \hat G_r(\xi) = \hat f(\xi) \, \tilde m_j(r\xi) , \qquad \tilde m_j(\xi) = \xi \cdot \nabla m_j(\xi) . $$
For $r \to 0$ we have $F_r(x) \to f(x) \int \sigma^j \, dx = f(x) \, m_j(0) = 0$. So
$$ |F_r(x)|^2 = \int_0^r \partial_\rho |F_\rho(x)|^2 \, d\rho \le 2 \int_0^\infty |F_\rho(x)| \, |G_\rho(x)| \, \frac{d\rho}{\rho} . $$ {#eq:hos-sup-to-integral}
The right side does not depend on $r$. We integrate over $x$ and use the Cauchy-Schwarz inequality:
$$ \lVert M_j f \rVert_2^2 \le 2 \Big( \int_0^\infty \lVert F_\rho \rVert_2^2 \, \frac{d\rho}{\rho} \Big)^{1/2} \Big( \int_0^\infty \lVert G_\rho \rVert_2^2 \, \frac{d\rho}{\rho} \Big)^{1/2} . $$
By Plancherel's theorem and Tonelli's theorem the first integral is
$$ \int |\hat f(\xi)|^2 \int_0^\infty |m_j(\rho\xi)|^2 \, \frac{d\rho}{\rho} \, d\xi \le \log 4 \cdot \sup |m_j|^2 \cdot \lVert f \rVert_2^2 , $$
because $m_j(\rho\xi) \ne 0$ only for $2^{j-1} \le \rho|\xi| \le 2^{j+1}$. The second integral has the same bound with $\tilde m_j$. By @thm:hos-surface-decay the functions $\hat\sigma$ and $\nabla\hat\sigma$ are at most $C 2^{-j(n-1)/2}$ for $|\xi| \ge 2^{j-1}$. The gradient of $\hat\psi(2^{-j}\xi)$ is at most $C 2^{-j}$. So
$$ \sup |m_j| \le C 2^{-j(n-1)/2} , \qquad \sup |\tilde m_j| \le C 2^j \, 2^{-j(n-1)/2} . $$
Together, $\lVert M_j f \rVert_2^2 \le C 2^{j - j(n-1)} \lVert f \rVert_2^2$. This is the second bound.

*All $f \in L^2$.* Let $f_k \in C_c(\mathbb{R}^n)$ with $f_k \to f$ in $L^2$. For fixed $x$ and $r$ we have $f_k * (\sigma^j)_r(x) \to f * (\sigma^j)_r(x)$. So $M_j f \le \liminf_k M_j f_k$, and Fatou's lemma gives the bound for $f$.
:::

The factor $2^j$ in $\tilde m_j$ is the price for the supremum. It costs half a power of $2^j$ in the $L^2$ bound, and the decay $2^{-j(n-1)/2}$ must pay for it. For $n = 2$ nothing remains.

## The proof of the theorem

::: proof (Proof of @thm:hos-spherical)
*The bound for $f \in C_c(\mathbb{R}^n)$ with $f \ge 0$ and $p \le 2$.* By @eq:hlp-telescope the sum $\sigma^0 + \dots + \sigma^J$ is $\sigma * \Phi_{2^{-J}}$. So
$$ \sum_{j=0}^J f * (\sigma^j)_r(x) = \sigma(S) \int A_r f(x - z) \, \Phi_{2^{-J} r}(z) \, dz \to \sigma(S) \, A_r f(x) \qquad (J \to \infty) , $$
because $A_r f$ is bounded and continuous. Hence $\sigma(S) \, M_S f \le \sum_{j \ge 0} M_j f$. By @lem:hos-pieces and @thm:ldiff-maximal-inequality the operator $M_j$ has the weak type $(1, 1)$ with the constant $C2^j$. On $L^2$ it has the norm $C2^{-j(n-2)/2}$. For $1 < p < 2$ we use @thm:hip-marcinkiewicz with $\frac1p = 1 - \frac\theta2$, so $1 - \theta = \frac2p - 1$. The constant is at most $C2^{j e}$ with
$$ e = (1 - \theta) - \theta \, \frac{n-2}{2} = \frac2p - 1 - (n - 2) \Big( 1 - \frac1p \Big) = \frac np - (n - 1) . $$ {#eq:hos-exponent}
This is negative exactly for $p > \frac{n}{n-1}$. For $p = 2$ the exponent is $-\frac{n-2}{2} < 0$. So the sum over $j$ converges for $\frac{n}{n-1} < p \le 2$, and $\lVert M_S f \rVert_p \le C \lVert f \rVert_p$.

*The same for $p > 2$.* The mean $A_r$ has total weight $1$. So Hölder's inequality gives $(A_r f)^{p/2} \le A_r(f^{p/2})$, and $(M_S f)^{p/2} \le M_S(f^{p/2})$. The bound on $L^2$ for $f^{p/2} \in C_c(\mathbb{R}^n)$ is the claim.

*Lower semicontinuous functions.* Let $g \ge 0$ be the limit of an increasing sequence of functions $f_k \in C_c(\mathbb{R}^n)$, $f_k \ge 0$. By monotone convergence $A_r f_k(x)$ increases to $A_r g(x)$ for all $x$ and $r$. So $M_S g = \sup_k M_S f_k$. Each $M_S f_k$ is a supremum of continuous functions of $x$, so it is measurable. Monotone convergence gives $\lVert M_S g \rVert_p \le C \lVert g \rVert_p$.

*All Borel functions.* Let $f \in L^p$ be a Borel function and let $\varepsilon > 0$. We write $|f| = \sum_i c_i 1_{E_i}$ with $c_i > 0$ and Borel sets $E_i$. As $f \in L^p$, these sets have finite measure. So there are open sets $G_i \supseteq E_i$ with $c_i |G_i \setminus E_i|^{1/p} \le 2^{-i}\varepsilon$. Then $g = \sum_i c_i 1_{G_i}$ satisfies
$$ |f| \le g \ \text{ at each point} , \qquad \lVert g \rVert_p \le \lVert f \rVert_p + \varepsilon . $$ {#eq:hos-open-majorant}
Each $1_{G_i}$ is the limit of an increasing sequence in $C_c(\mathbb{R}^n)$, and so is $g$. As $M_S f \le M_S g$, the last step gives @eq:hos-spherical-bound, once we know that $M_S f$ is measurable.

*Measurability.* Choose $f_k \in C_c(\mathbb{R}^n)$ with $\lVert f - f_k \rVert_p \le 2^{-k}$, and let $g_k$ be the majorant of $|f - f_k|$ from the last step with $\varepsilon = 2^{-k}$. The sum of the norms $\lVert M_S g_k \rVert_p \le C2^{1-k}$ is finite. So $M_S g_k(x) \to 0$ for almost every $x$. For such an $x$
$$ \sup_{r > 0} \big| A_r |f|(x) - A_r |f_k|(x) \big| \le M_S g_k(x) \to 0 . $$ {#eq:hos-uniform-r}
Hence $r \mapsto A_r |f|(x)$ is a uniform limit of continuous functions on $(0, \infty)$, so it is continuous. For almost every $x$ the supremum over $r$ is then the supremum over the rational $r > 0$, and this is a measurable function of $x$.
:::

If $f = 0$ almost everywhere, the theorem gives $M_S f = 0$ almost everywhere. So for almost every $x$ the means $A_r f(x)$ for all $r > 0$ depend only on the class of $f$ in $L^p$.

::: corollary cor:hos-spherical-limit (Spherical means for small radii) {lean="none: new; Mathlib has no spherical means"}
Let $n \ge 3$, $p > \frac{n}{n-1}$ and $f \in L^p(\mathbb{R}^n)$. Then $A_r f(x) \to f(x)$ for $r \to 0$ at almost every $x$.
:::

::: proof
For the functions $f_k$ of the last proof $A_r f_k \to f_k$ at each point. So
$$ \limsup_{r \to 0} |A_r f(x) - f(x)| \le M_S g_k(x) + |f_k(x) - f(x)| \le M_S g_k(x) + g_k(x) , $$
and for almost every $x$ the right side tends to $0$ for $k \to \infty$.
:::

In $\mathbb{R}^3$ the function $u(x, t) = t A_t f(x)$ solves the wave equation with $u = 0$ and $\partial_t u = f$ at $t = 0$, for smooth $f$. So the corollary with $p > \frac32$ says that $\frac{u(x, t)}{t} \to f(x)$ almost everywhere also for rough initial data.

In the plane each piece $M_j$ has a bound on $L^2$ that does not depend on $j$, and the sum diverges. Still, $M_S$ is bounded on $L^p(\mathbb{R}^2)$ for all $p > 2$. This is a theorem of Bourgain [@bourgain1986]. We do not prove it. By @ex:hos-spherical it fails for $p = 2$.

::: check chk:hos-spherical
1. Let $n = 3$. Compute the exponent $e$ in @eq:hos-exponent for $p = 2$ and for $p = \frac32$.
2. Where does the proof use $n \ge 3$?
3. Why does the proof not use only the $L^2$ bounds of the pieces?
:::
