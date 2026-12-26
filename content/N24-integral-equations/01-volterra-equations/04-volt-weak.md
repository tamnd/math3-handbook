---
title: Kernels with a weak singularity
---

Many kernels of physics are not bounded near the diagonal. A typical one is $\frac{1}{\sqrt{t - s}}$. It occurs, for example, when heat flows through the end of a long bar. The last moment before $t$ then has a very large weight, but the integral of the weight is finite.

::: definition def:volt-weak (Weak singularity) {lean="none: Mathlib has no Volterra equations"}
A **Volterra kernel with a weak singularity** is a function
$$ k(t, s) = m(t, s) \, (t - s)^{\beta - 1} , \qquad 0 \le s < t \le T , $$ {#eq:volt-weak-kernel}
with $0 < \beta < 1$ and a continuous function $m$ on $\Delta$. We write $M$ for the largest value of $|m|$.
:::

The kernel is in $L^1$ on each segment: $\int_0^t |k(t, s)| \, ds \le M t^\beta / \beta$. Our main tool is an integral. For $\alpha, \beta > 0$ and $s < t$, the substitution $x = s + (t - s)\tau$ gives
$$ \int_s^t (t - x)^{\alpha - 1} (x - s)^{\beta - 1} \, dx = B(\alpha, \beta) \, (t - s)^{\alpha + \beta - 1} = \frac{\Gamma(\alpha) \Gamma(\beta)}{\Gamma(\alpha + \beta)} \, (t - s)^{\alpha + \beta - 1} $$ {#eq:volt-beta-integral}
by @prop:gz-beta-gamma. So the exponents $\alpha$ and $\beta$ add up. If we compose a weak singularity with itself, it becomes weaker, and after enough steps it is gone.

::: lemma lem:volt-weak-composition (Composition with weak singularities) {lean="none: Mathlib has no composition of kernels on a triangle"}
Let $\alpha, \beta > 0$, let $m_1$ and $m_2$ be continuous on $\Delta$, and let $a = m_1 \cdot (t - s)^{\alpha - 1}$ and $b = m_2 \cdot (t - s)^{\beta - 1}$ for $s < t$. Then $a \circ b = m_3 \cdot (t - s)^{\alpha + \beta - 1}$ with a continuous function $m_3$ on $\Delta$. The operators $A$ and $B$ with the kernels $a$ and $b$ are bounded on $L^1(0, T)$, they map $C[0, T]$ into itself, and $AB$ has the kernel $a \circ b$. Composition of three such kernels is associative.
:::

::: proof
The substitution above gives $a \circ b = m_3 \cdot (t - s)^{\alpha + \beta - 1}$ with
$$ m_3(t, s) = \int_0^1 m_1 \big( t, s + (t - s) \tau \big) \, m_2 \big( s + (t - s) \tau, s \big) \, (1 - \tau)^{\alpha - 1} \tau^{\beta - 1} \, d\tau . $$ {#eq:volt-weak-factor}
The product $m_1 m_2$ in it is uniformly continuous in $(t, s, \tau)$, and the weight is integrable. So $m_3$ is continuous on $\Delta$, up to the diagonal.

For $u \in L^1(0, T)$, Tonelli's theorem gives
$$ \int_0^T \int_0^t |a(t, s)| |u(s)| \, ds \, dt = \int_0^T |u(s)| \int_s^T |a(t, s)| \, dt \, ds \le \frac{T^\alpha \max |m_1|}{\alpha} \, \lVert u \rVert_1 . $$
So $(Au)(t)$ exists for almost every $t$, and $A$ is bounded. For $u \in C[0, T]$ put $s = t\tau$:
$$ (Au)(t) = t^\alpha \int_0^1 m_1(t, t\tau) \, u(t\tau) \, (1 - \tau)^{\alpha - 1} \, d\tau , $$
and this is continuous on $[0, T]$. If we take absolute values everywhere, then $ABu$ is finite almost everywhere, by the bound for $A$ and $B$. So Fubini's theorem allows us to change the order of the integrals, as in @lem:volt-composition. The associative law at a point $s < t$ follows in the same way, since the triple integral with absolute values is finite by @eq:volt-beta-integral.
:::

::: theorem thm:volt-weak-resolvent (Weakly singular kernels) {lean="none: Mathlib has no Volterra equations"}
Let $k$ be as in @eq:volt-weak-kernel, with $0 < \beta < 1$, and let $k_1 = k$ and $k_{n+1} = k \circ k_n$.

1. For $s < t$ and $n \ge 1$,
$$ |k_n(t, s)| \le \frac{(M \Gamma(\beta))^n}{\Gamma(n\beta)} \, (t - s)^{n\beta - 1} , $$ {#eq:volt-weak-bound}
and $k_n = m_n \cdot (t - s)^{n\beta - 1}$ with a continuous function $m_n$ on $\Delta$. So $k_n$ is continuous on $\Delta$ if $n\beta \ge 1$.
2. The series $r = \sum_{n=1}^\infty k_n$ converges for $s < t$, and $r = \rho \cdot (t - s)^{\beta - 1}$ with a continuous function $\rho$ on $\Delta$. Also $r = k + k \circ r = k + r \circ k$ for $s < t$.
3. Let $R$ be the operator with the kernel $r$. For $g \in C[0, T]$ the equation $u = g + Ku$ has exactly one solution in $C[0, T]$. For $g \in L^1(0, T)$ it has exactly one solution in $L^1(0, T)$. In both cases the solution is $u = g + Rg$.
:::

::: proof
*Part 1.* By @lem:volt-weak-composition and induction, $k_n = m_n \cdot (t-s)^{n\beta - 1}$ with $m_n$ continuous. For $n\beta > 1$ the function $(t - s)^{n\beta - 1}$ is continuous on $\Delta$, and for $n\beta = 1$ it is constant, so $k_n = m_n$ on $\{s < t\}$ and $m_n$ is its continuous extension. The bound is true for $n = 1$. If it holds for $n$, then @eq:volt-beta-integral gives
$$ |k_{n+1}(t, s)| \le M \, \frac{(M \Gamma(\beta))^n}{\Gamma(n\beta)} \cdot \frac{\Gamma(\beta) \Gamma(n\beta)}{\Gamma((n+1)\beta)} \, (t - s)^{(n+1)\beta - 1} , $$
and this is the bound for $n + 1$.

*Part 2.* Put $c_n = (M\Gamma(\beta))^n / \Gamma(n\beta)$. By @eq:volt-weak-bound, $|m_n| \le c_n$ on $\{s < t\}$, and by continuity on $\Delta$. The quotient
$$ \frac{c_{n+1}}{c_n} = M \Gamma(\beta) \, \frac{\Gamma(n\beta)}{\Gamma((n+1)\beta)} = M \, B(n\beta, \beta) = M \int_0^1 \tau^{n\beta - 1} (1 - \tau)^{\beta - 1} \, d\tau $$
tends to 0 as $n \to \infty$, by dominated convergence. So $\sum c_n x^n$ converges for every $x > 0$. The series
$$ \rho(t, s) = \sum_{n=1}^\infty m_n(t, s) \, (t - s)^{(n-1)\beta} $$
is bounded term by term by $c_n T^{(n-1)\beta}$. So it converges uniformly on $\Delta$, and $\rho$ is continuous. Multiply by $(t - s)^{\beta - 1}$ to get $r$. For fixed $s < t$ the integrals $\int_s^t |k(t, x)| |k_n(x, s)| \, dx$ are at most $c_{n+1} (t - s)^{(n+1)\beta - 1}$, and their sum is finite. So we may integrate term by term, and $k \circ r = \sum k_{n+1} = r - k$. By the associative law $k_n \circ k = k_{n+1}$, so $r \circ k = r - k$ in the same way.

*Part 3.* The kernels $k$ and $r$ satisfy the hypotheses of @lem:volt-weak-composition, with the exponent $\beta$. So $K$ and $R$ are bounded on $L^1(0, T)$ and map $C[0, T]$ into itself. Now the proof of parts 2 and 3 of @thm:volt-resolvent works without a change.
:::

::: figure fig:volt-weak {fig=n24-volt-weak width=0.72}
The iterated kernels of $k(t, s) = \frac{1}{\sqrt{\pi (t - s)}}$, as functions of $t - s$. Here $\beta = \frac12$, and $k_2 = 1$ is the first kernel that is continuous on the closed triangle. The next ones are 0 on the diagonal.
:::

## The function of Mittag-Leffler

For a constant $m$ the bound @eq:volt-weak-bound becomes an equality, and the series has a name.

::: definition def:volt-mittag-leffler (Mittag-Leffler function) {lean="none: Mathlib does not have this function"}
For $\beta > 0$ the **Mittag-Leffler function** is
$$ E_\beta(z) = \sum_{n=0}^\infty \frac{z^n}{\Gamma(n\beta + 1)} , \qquad z \in \mathbb{C} . $$ {#eq:volt-mittag-leffler}
:::

The series converges for every $z$, by the quotient of two terms as in the last proof. So $E_\beta$ is an entire function. Clearly $E_1(z) = e^z$.

::: proposition prop:volt-mittag-leffler (The equation with a power kernel) {lean="none: Mathlib does not have the function of Mittag-Leffler"}
Let $0 < \beta \le 1$ and $\lambda \in \mathbb{C}$.

1. The kernel $k(t, s) = \frac{\lambda}{\Gamma(\beta)} (t - s)^{\beta - 1}$ has the iterated kernels $k_n(t, s) = \frac{\lambda^n}{\Gamma(n\beta)} (t - s)^{n\beta - 1}$. The solution in $C[0, T]$ of
$$ u(t) = 1 + \frac{\lambda}{\Gamma(\beta)} \int_0^t (t - s)^{\beta - 1} u(s) \, ds $$ {#eq:volt-power-equation}
is $u(t) = E_\beta(\lambda t^\beta)$.
2. For every $z \in \mathbb{C}$,
$$ E_{1/2}(z) = e^{z^2} \Big( 1 + \frac{2}{\sqrt\pi} \int_0^z e^{-w^2} \, dw \Big) . $$ {#eq:volt-half}
For $\beta = \frac12$ and $\lambda = -1$ the solution of @eq:volt-power-equation is $u(t) = e^t \operatorname{erfc}(\sqrt t)$, where $\operatorname{erfc}(x) = \frac{2}{\sqrt\pi} \int_x^\infty e^{-w^2} \, dw$.
:::

::: proof
*Part 1.* The formula for $k_n$ follows by induction from @eq:volt-beta-integral with $\alpha = \beta$ and with $n\beta$ in the place of $\beta$. By @thm:volt-weak-resolvent, or by @thm:volt-resolvent for $\beta = 1$, the solution is
$$ u(t) = 1 + \sum_{n=1}^\infty \frac{\lambda^n}{\Gamma(n\beta)} \int_0^t (t - s)^{n\beta - 1} \, ds = 1 + \sum_{n=1}^\infty \frac{\lambda^n t^{n\beta}}{n\beta \, \Gamma(n\beta)} = E_\beta(\lambda t^\beta) . $$
We may integrate term by term, since the sum of the absolute values has a finite integral.

*Part 2.* The terms of $E_{1/2}(z)$ with $n = 2j$ are $z^{2j}/j!$, and their sum is $e^{z^2}$. Let $F(z) = \sum_{j=0}^\infty z^{2j+1} / \Gamma(j + \frac32)$ be the sum of the other terms. Since $(2j + 1)/\Gamma(j + \frac32) = 2/\Gamma(j + \frac12)$,
$$ F'(z) = \sum_{j=0}^\infty \frac{2 z^{2j}}{\Gamma(j + \frac12)} = \frac{2}{\sqrt\pi} + 2z \sum_{j=1}^\infty \frac{z^{2j-1}}{\Gamma(j + \frac12)} = \frac{2}{\sqrt\pi} + 2z F(z) . $$
So $(e^{-z^2} F(z))' = \frac{2}{\sqrt\pi} e^{-z^2}$. Since $F(0) = 0$, this gives $F(z) = e^{z^2} \frac{2}{\sqrt\pi} \int_0^z e^{-w^2} \, dw$, and @eq:volt-half is proved. At $z = -\sqrt t$ the bracket is $1 - \frac{2}{\sqrt\pi} \int_0^{\sqrt t} e^{-w^2} \, dw = \operatorname{erfc}(\sqrt t)$, because $\int_0^\infty e^{-w^2} \, dw = \frac{\sqrt\pi}{2}$.
:::

::: example ex:volt-erfc (A solution with a vertical tangent)
Let $u(t) = 1 - \int_0^t \frac{u(s)}{\sqrt{\pi (t - s)}} \, ds$. Since $\Gamma(\frac12) = \sqrt\pi$, the solution is $u(t) = E_{1/2}(-\sqrt t) = e^t \operatorname{erfc}(\sqrt t)$. A program gives these values.

| $t$ | 0.1 | 1 | 4 |
| --- | --- | --- | --- |
| $E_{1/2}(-t^{1/2})$ | 0.7236 | 0.4276 | 0.2554 |
| $E_{3/4}(-t^{3/4})$ | 0.8283 | 0.3931 | 0.1351 |
| $E_1(-t) = e^{-t}$ | 0.9048 | 0.3679 | 0.0183 |

Two things are new. The first terms of the series are $u(t) = 1 - \frac{2 \sqrt t}{\sqrt\pi} + t - \cdots$. So $u'(t) \to -\infty$ as $t \to 0$, though $g = 1$ has all derivatives. The singularity of the kernel makes the solution rough at 0. Also $u$ goes to 0 slowly: $u(t) \sqrt{\pi t} \to 1$ as $t \to \infty$, by the bounds for $\operatorname{erfc}$ in @prop:gmfn-erfc-bounds. For $\beta = 1$ the decrease is exponential. @fig:volt-mittag compares the three functions.
:::

::: figure fig:volt-mittag {fig=n24-volt-mittag width=0.72}
The solutions $E_\beta(-t^\beta)$ of @eq:volt-power-equation with $\lambda = -1$, for $\beta = \frac12, \frac34$ and $1$. A smaller $\beta$ gives a faster start and a slower end.
:::

::: check chk:volt-weak
1. Let $\beta = \frac13$. Which iterated kernels of @eq:volt-weak-kernel are bounded on $\{s < t\}$ for every choice of $m$?
2. Find $\lim_{t \to 0} (u(t) - 1)/t^\beta$ for the solution of @eq:volt-power-equation.
3. The formula for $k_n$ in @prop:volt-mittag-leffler holds for every $\beta > 0$. What are $k_1$ and $r$ for $\beta = 2$ and $\lambda = -1$?
:::
