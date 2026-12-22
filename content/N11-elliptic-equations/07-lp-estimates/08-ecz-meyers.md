---
title: "A little more than L²"
---

## A gain for free

Now let the coefficients be only bounded and measurable, and let $u \in H^1(U)$ be a weak solution of $-\operatorname{div}(A \nabla u) = f$. Freezing is useless: $A$ need not be close to a constant on any ball. The definition gives $\nabla u \in L^2$, and no more. Is this the end?

It is not. Two inequalities of Chapters 2 and 4 combine. Caccioppoli's inequality bounds the mean of $|\nabla u|^2$ over a ball by the mean of $|u - m|^2$ over a larger ball. The Sobolev-Poincaré inequality bounds this by a mean of $|\nabla u|^s$ with an exponent $s < 2$. So the mean with the *larger* exponent is bounded by the mean with the *smaller* one. Hölder's inequality goes the other way, for every function. So this is a **reverse Hölder inequality**. Few functions satisfy it on all balls, and they are better than they look.

::: example ex:ecz-reverse-power (Powers)
Let $g(x) = |x|^{-a}$ on $\mathbb{R}^n$ with $a > 0$, and let $q > 1$. If $aq < n$, then for all balls $B_r$ around $0$
$$ \Big( \frac{1}{|B_r|} \int_{B_r} g^q \, dx \Big)^{1/q} = \Big( \frac{n}{n - aq} \Big)^{1/q} r^{-a} = \Big( \frac{n}{n - aq} \Big)^{1/q} \, \frac{n - a}{n} \cdot \frac{1}{|B_r|} \int_{B_r} g \, dx . $$ {#eq:ecz-reverse-power}
For other balls there is such a bound too (@exr:ecz-reverse-power). The function is not in $L^{n/a}(B_1)$, but it is in $L^\sigma(B_1)$ for all exponents $\sigma < \frac na$, and $q$ is less than $\frac na$. There is always some room. If the exponent $q$ moves up to $\frac na$, the constant goes to infinity.
:::

**Gehring's lemma** says that there is room for a general function too.

::: lemma lem:ecz-gehring (Gehring's lemma)
Let $q > 1$ and $M \ge 1$. There are $\varepsilon_0 > 0$ and $C$ that depend only on $n$, $q$ and $M$ with the following property. Let $g, h \in L^q(B_1)$ be nonnegative, and for each ball $B_{2r}(x) \subset B_1$ let
$$ \frac{1}{|B_r|} \int_{B_r(x)} g^q \, dy \le M \Big( \frac{1}{|B_{2r}|} \int_{B_{2r}(x)} g \, dy \Big)^q + \frac{1}{|B_{2r}|} \int_{B_{2r}(x)} h^q \, dy . $$ {#eq:ecz-reverse}
Then for $0 < \varepsilon \le \varepsilon_0$
$$ \lVert g \rVert_{L^{q+\varepsilon}(B_{1/2})} \le C \big( \lVert g \rVert_{L^q(B_1)} + \lVert h \rVert_{L^{q+\varepsilon}(B_1)} \big) . $$ {#eq:ecz-gehring}
:::

::: proof
Let $\frac12 \le \rho < \sigma \le \frac34$ and $R = \sigma - \rho$. Let $\lambda_0 = \big( \frac{20}{R} \big)^{n/q} \big( \frac{1}{|B_1|} \int_{B_1} g^q \, dx \big)^{1/q}$. For $x \in B_\rho$ and $\frac{R}{20} \le r \le \frac R2$ the mean of $g^q$ over $B_r(x)$ is at most $\lambda_0^q$. We write $\{ g > \lambda \}$ for the set of points of $B_1$ with this property.

*Step 1: a comparison of level sets.* We show that for $\lambda > \lambda_0$
$$ \int_{B_\rho \cap \{ g > \lambda \}} g^q \, dx \le C \lambda^{q-1} \int_{B_\sigma \cap \{ g > \eta\lambda \}} g \, dx + C \int_{B_\sigma \cap \{ h > \lambda/8 \}} h^q \, dx , \qquad \eta = \frac{1}{4 M^{1/q}} . $$ {#eq:ecz-levels}
Let $x \in B_\rho$ be a Lebesgue point of $g^q$ with $g(x) > \lambda$. The mean of $g^q$ over $B_r(x)$ is continuous in $r$, it is above $\lambda^q$ for small $r$, and it is below $\lambda^q$ for $r = \frac{R}{20}$. Let $r_x$ be the largest $r \le \frac{R}{20}$ for which it is equal to $\lambda^q$. For $r_x \le r \le \frac R2$ the mean is at most $\lambda^q$. By Vitali's lemma (@thm:ldiff-vitali-lemma) there are countably many disjoint balls $B_{2 r_k}(x_k)$ of this kind with $r_k = r_{x_k}$, such that the balls $B_{10 r_k}(x_k)$ cover almost all of $B_\rho \cap \{ g > \lambda \}$. Since $10 r_k \le \frac R2$,
$$ \int_{B_\rho \cap \{ g > \lambda \}} g^q \, dx \le \sum_k \int_{B_{10 r_k}(x_k)} g^q \, dx \le \sum_k |B_{10 r_k}| \, \lambda^q = 5^n \sum_k |B_{2 r_k}| \, \lambda^q . $$ {#eq:ecz-vitali-sum}
Let $D_k = B_{2 r_k}(x_k)$. It lies in $B_\sigma$. The mean of $g^q$ over $B_{r_k}(x_k)$ is $\lambda^q$. So @eq:ecz-reverse gives
$$ \lambda \le M^{1/q} \, \frac{1}{|D_k|} \int_{D_k} g \, dx + \Big( \frac{1}{|D_k|} \int_{D_k} h^q \, dx \Big)^{1/q} . $$
If the last term is at most $\frac\lambda4$, split the integral of $g$ at the height $\eta\lambda$. The part with $g \le \eta\lambda$ gives at most $M^{1/q} \eta \lambda = \frac\lambda4$. So $\frac\lambda2 |D_k| \le M^{1/q} \int_{D_k \cap \{ g > \eta\lambda \}} g \, dx$. If the last term is above $\frac\lambda4$, then $\big( \frac\lambda4 \big)^q |D_k| \le \int_{D_k} h^q \, dx$, and the part with $h \le \frac\lambda8$ gives at most half of the left side. In both cases
$$ |D_k| \, \lambda^q \le C \lambda^{q-1} \int_{D_k \cap \{ g > \eta\lambda \}} g \, dx + C \int_{D_k \cap \{ h > \lambda/8 \}} h^q \, dx . $$
The $D_k$ are disjoint subsets of $B_\sigma$. Sum over $k$ and use @eq:ecz-vitali-sum.

*Step 2: integration over the levels.* Let $N > \lambda_0$, $g_N = \min(g, N)$ and $0 < \varepsilon \le 1$. Since $g_N^\varepsilon \le \lambda_0^\varepsilon + \int_{\lambda_0}^{N} \varepsilon \lambda^{\varepsilon-1} \, 1_{\{ g > \lambda \}} \, d\lambda$,
$$ \int_{B_\rho} g^q g_N^\varepsilon \, dx \le \lambda_0^\varepsilon \int_{B_1} g^q \, dx + \varepsilon \int_{\lambda_0}^N \lambda^{\varepsilon-1} \int_{B_\rho \cap \{ g > \lambda \}} g^q \, dx \, d\lambda . $$
Insert @eq:ecz-levels and change the order of the integrals. The part with $g$ becomes at most
$$ C \varepsilon \int_{B_\sigma} g \int_0^{\min(g/\eta, N)} \lambda^{q + \varepsilon - 2} \, d\lambda \, dx \le \frac{C \varepsilon}{q - 1} \int_{B_\sigma} g \, \Big( \frac{g_N}{\eta} \Big)^{q + \varepsilon - 1} dx \le C_1 \varepsilon \int_{B_\sigma} g^q g_N^\varepsilon \, dx . $$
Here $C_1$ depends only on $n$, $q$ and $M$. The part with $h$ is at most $C \int_{B_1} h^{q+\varepsilon} \, dx$.

*Step 3: absorbing.* Let $\varepsilon_0 = \min \big( 1, \frac{1}{2 C_1} \big)$ and $\varepsilon \le \varepsilon_0$. The function $H(\rho) = \int_{B_\rho} g^q g_N^\varepsilon \, dx$ is finite and satisfies
$$ H(\rho) \le \frac12 H(\sigma) + C (\sigma - \rho)^{-n/q} \Big( \int_{B_1} g^q \, dx \Big)^{1 + \varepsilon/q} + C \int_{B_1} h^{q+\varepsilon} \, dx $$
for $N$ large enough. Here we used $\sigma - \rho < 1$ and $\varepsilon \le 1$, so that the exponent does not depend on $\varepsilon$. If $N$ is not large enough for a pair $\rho$, $\sigma$, that is $N \le \lambda_0$, then $g_N \le \lambda_0$ and the inequality is true without the first term. By @lem:esc-absorb $H(\frac12)$ is bounded by the last two terms with $\sigma - \rho$ replaced by $1$. The bound does not depend on $N$. Let $N \to \infty$ and take the root of the order $q + \varepsilon$.
:::

## Meyers' theorem

::: theorem thm:ecz-meyers (Meyers' theorem)
There are $p_0 > 2$ and $C$ that depend only on $n$, $a_0$ and $a_1$ with the following property. Let $A$ satisfy @eq:ewk-elliptic on a ball $B_R = B_R(x_0)$, let $2 \le p \le p_0$ and $f \in L^p(B_R)$, and let $u \in H^1(B_R)$ be a weak solution of $-\operatorname{div}(A \nabla u) = f$ in $B_R$. Then $\nabla u \in L^p(B_{R/2})$ and
$$ \Big( \frac{1}{|B_{R/2}|} \int_{B_{R/2}} |\nabla u|^p \, dx \Big)^{1/p} \le C \Big( \frac{1}{|B_R|} \int_{B_R} |\nabla u|^2 \, dx \Big)^{1/2} + C R \, \Big( \frac{1}{|B_R|} \int_{B_R} |f|^p \, dx \Big)^{1/p} . $$ {#eq:ecz-meyers}
:::

The gain $p_0 - 2$ in **Meyers' theorem** can be small, but it does not depend on $u$ or on the pattern of $A$.

::: proof
Let $\tilde u(x) = \frac1R u(x_0 + Rx)$ and $\tilde f(x) = R f(x_0 + Rx)$. Then $\nabla \tilde u(x) = \nabla u(x_0 + Rx)$, and we can assume that $B_R = B_1$.

Let $B_{2r}(x) \subset B_1$, and let $m$ be the mean of $u$ over $B_{2r}(x)$. By @prop:edq-caccioppoli with the radii $r$ and $2r$
$$ \int_{B_r(x)} |\nabla u|^2 \, dy \le \frac{C}{r^2} \int_{B_{2r}(x)} |u - m|^2 \, dy + r^2 \int_{B_{2r}(x)} f^2 \, dy . $$
Let $s = \frac{2n}{n+2}$. Then $1 \le s < 2$, $s < n$ and $s^* = 2$. By @cor:esm-sobolev-poincare
$$ \frac{C}{r^2} \int_{B_{2r}(x)} |u - m|^2 \, dy \le \frac{C}{r^2} \Big( \int_{B_{2r}(x)} |\nabla u|^s \, dy \Big)^{2/s} . $$
Divide by $|B_r|$. Since $\frac{2n}{s} = n + 2$, the powers of $r$ cancel. Since $r \le 1$ we can also drop the factor $r^2$, and we can take $M \ge 1$. So
$$ \frac{1}{|B_r|} \int_{B_r(x)} |\nabla u|^2 \, dy \le M \Big( \frac{1}{|B_{2r}|} \int_{B_{2r}(x)} |\nabla u|^s \, dy \Big)^{2/s} + \frac{2^n}{|B_{2r}|} \int_{B_{2r}(x)} f^2 \, dy . $$ {#eq:ecz-meyers-reverse}
This is @eq:ecz-reverse for $g = |\nabla u|^s$, $q = \frac2s > 1$ and $h = (2^n f^2)^{1/q}$. By @lem:ecz-gehring $g \in L^{q+\varepsilon}(B_{1/2})$ for $\varepsilon \le \varepsilon_0$, if $h \in L^{q + \varepsilon}(B_1)$. With $p = s(q + \varepsilon) = 2 + s\varepsilon$ these are the conditions $\nabla u \in L^p$ and $f \in L^p$. The estimate @eq:ecz-gehring to the power $\frac1s$ is @eq:ecz-meyers, with $p_0 = 2 + s\varepsilon_0$. For $p = 2$ the estimate is trivial.
:::

In the plane a gain, however small, is a big one. The space $W^{1,2}$ contains functions that are not bounded, and $W^{1,p}$ with $p > 2$ contains only continuous functions.

::: corollary cor:ecz-plane (Continuity in the plane)
Let $n = 2$, and let $u$ be a weak solution as in @thm:ecz-meyers with $f \in L^{p_0}(B_R)$. After a change on a null set $u$ is Hölder continuous on $\bar B_{R/2}$ with the exponent $\gamma = 1 - \frac{2}{p_0}$, which depends only on $a_0$ and $a_1$.
:::

::: proof
By @thm:ecz-meyers $u \in W^{1,p_0}(B_{R/2})$. Now use @thm:esm-embedding with $k = 1$.
:::

For $n \ge 3$ the gain is not enough, because $p_0$ need not be above $n$. This is the subject of Chapter 9.

## How large is the gain?

::: example ex:ecz-radial (The exponent of a singular solution)
In the plane let $A$ have the eigenvalue $a_1$ in the direction of $x$ and the eigenvalue $a_0$ in the direction orthogonal to $x$. In polar coordinates $-\operatorname{div}(A \nabla u) = 0$ is
$$ \frac{a_1}{r} \, \partial_r (r \, \partial_r u) + \frac{a_0}{r^2} \, \partial_{\theta\theta} u = 0 . $$
The function $u = r^\alpha \cos\theta$ satisfies this for $a_1 \alpha^2 = a_0$, so for $\alpha = \sqrt{a_0 / a_1}$. It is a weak solution in $B_1$ (@exr:ecz-corner-coefficients treats the point $0$ in a similar case). Its gradient has the size $r^{\alpha - 1}$. So
$$ \nabla u \in L^p(B_1) \iff (1 - \alpha) \, p < 2 \iff p < \frac{2}{1 - \sqrt{a_0/a_1}} . $$ {#eq:ecz-meyers-limit}
For $a_0 = 1$ and $a_1 = 4$ we get $u = r^{1/2} \cos\theta$, and the limit is $p = 4$. When $\frac{a_1}{a_0} \to \infty$, the limit goes to $2$. When $\frac{a_1}{a_0} \to 1$, it goes to infinity.
:::

@fig:ecz-gehring shows the limit. In the plane no other coefficients are worse: for a symmetric matrix the solutions of $\operatorname{div}(A \nabla u) = 0$ have a gradient in $L^p$ on smaller balls for all $p$ below the number in @eq:ecz-meyers-limit. This follows from Astala's theorem on quasiconformal maps [@astala1994], which we state without proof. For $n \ge 3$ the best exponent is not known.

::: figure fig:ecz-gehring {fig=n11-ecz-gehring width=0.95}
(a) The two sides of the reverse Hölder inequality for $g = |x|^{-1/2}$ in the plane: the constant in @eq:ecz-reverse-power against $q$. It is finite for $q < 4$, and there is room above each such $q$. (b) The exponent $2 / (1 - \sqrt{a_0/a_1})$ of @ex:ecz-radial against the ratio $a_1/a_0$, with the point $(4, 4)$.
:::

::: check chk:ecz-meyers
1. Which direction of @eq:ecz-reverse does Hölder's inequality give for every $g$?
2. Compute $s$ and $q$ in the proof of @thm:ecz-meyers for $n = 2$ and $n = 3$.
3. Let $g = |x|^{-a}$ with $n = 2$ and $a = \frac12$. Compute the constant in @eq:ecz-reverse-power for $q = 2$ and $q = 3$.
4. For which ratio $\frac{a_1}{a_0}$ is the limit in @eq:ecz-meyers-limit equal to $3$?
:::
