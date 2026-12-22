---
title: The end point and two weights
---

At $p = 1$ the maximal function of $f \ne 0$ is never integrable on $\mathbb{R}^n$. One reason lies at infinity, where $Mf$ falls only like $|x|^{-n}$. Is this the only reason? The next example says no.

Let $f(x) = \frac{1}{x \log^2 x}$ on $(0, \frac12)$ and $f = 0$ elsewhere. A primitive of $f$ is $\frac{1}{|\log x|}$, so $\lVert f \rVert_1 = \frac{1}{\log 2}$. By @exr:ldiff-maximal-log, $Mf(x) \ge \frac{1}{2x \, |\log x|}$ for $0 < x < \frac14$, and the integral of this function over $(0, \frac14)$ is infinite. So $Mf$ is not integrable near $0$, although $f$ is integrable. What is missing is a logarithm. The integral of $f \log f$ near $0$ behaves like that of $\frac{1}{x \, |\log x|}$, and it is infinite too.

## Integrability on a ball

Write $\log^+ t = \max(\log t, 0)$ for $t > 0$, and $0 \cdot \log^+ 0 = 0$.

::: theorem thm:hmx-llogl ($L \log L$ and the maximal function)
Let $f \in L^1(\mathbb{R}^n)$ be $0$ outside a ball $B$. Then $Mf$ is integrable on $B$ if and only if $|f| \log^+ |f|$ is integrable.
:::

One direction adds up the weak bound over all heights. The weak bound for @eq:hmx-cut-bound uses only the part of $f$ above $\frac\alpha2$, and this is what makes the sum converge. The other direction needs the weak bound in reverse: the set where $Mf$ is large cannot be too small. On stopping cubes the mean of $|f|$ is not only above $\alpha$, but also at most $2^n \alpha$, and this gives
$$ \int_{\{|f| > \alpha\}} |f| \, dx \le 2^n \alpha \, |\{M_d f > \alpha\}| \qquad (f \in L^1(\mathbb{R}^n), \; \alpha > 0) . $$ {#eq:hmx-reverse}
@exr:hmx-llogl-converse proves this reverse inequality.

::: proof
*If $|f| \log^+ |f|$ is integrable.* For Lebesgue measure the cut at $\frac\alpha2$ and the constant $3^n$ of N6 give $|\{Mf > \alpha\}| \le \frac{2 \cdot 3^n}{\alpha} \int_{\{|f| > \alpha/2\}} |f| \, dx$. For heights below $1$ we use $|B|$ in place of this bound. So by @prop:fub-layer-cake and Tonelli's theorem
$$ \begin{aligned} \int_B Mf \, dx &\le |B| + \int_1^\infty |\{Mf > \alpha\}| \, d\alpha \le |B| + 2 \cdot 3^n \int |f| \int_{\{1 < \alpha < 2|f|\}} \frac{d\alpha}{\alpha} \, dx \\ &= |B| + 2 \cdot 3^n \int |f| \log^+(2|f|) \, dx . \end{aligned} $$ {#eq:hmx-llogl-bound}
Since $\log^+(2t) \le \log 2 + \log^+ t$, the last integral is finite.

*If $Mf$ is integrable on $B$.* We may assume that $B = B_R(0)$. The reverse inequality speaks about $M_d f$ on all of $\mathbb{R}^n$, so we first bound $M_d f$ by $Mf$, and then $Mf$ outside $B$ by $Mf$ inside $B$.

A dyadic cube $Q \ni x$ of side $\ell$ lies in the closed ball with center $x$ and radius $\ell \sqrt n$. So $M_d f \le c Mf$ with $c = \max(1, \omega_n n^{n/2})$.

For $|x| > 2R$ a ball $B_r(x)$ that meets $B$ has $r > R$, so $Mf(x) \le \beta_0 := \frac{\lVert f \rVert_1}{\omega_n R^n}$. For $R < |x| \le 2R$ let $x^* = R^2 x / |x|^2$, a point of $B$. The points $y$ with $|y - x^*| \le |y - x|$ form a half-space. It holds $B$, since its boundary meets the line through $0$ and $x$ at the distance $\frac12 \big( |x| + \frac{R^2}{|x|} \big) \ge R$ from $0$, on the side of $x$. So $B_r(x) \cap B \subseteq B_r(x^*) \cap B$ for each $r$, and $Mf(x) \le Mf(x^*)$.

The map $y \mapsto R^2 y / |y|^2$ takes the points $x^*$ back to $x$. Its derivative at $y$ is $\frac{R^2}{|y|^2}$ times a reflection, so the absolute value of its determinant is $\big( \frac{R}{|y|} \big)^{2n}$. This is at most $4^n$, as $|x^*| \ge \frac R2$. By @thm:cvar-change-of-variables, for $\beta \ge \beta_0$
$$ |\{Mf > \beta\}| \le (1 + 4^n) \, |\{x \in B : Mf(x) > \beta\}| . $$ {#eq:hmx-inside-outside}
The sphere $|x| = R$ has measure $0$ and does not count.

Now let $\alpha_0 = \max(1, c\beta_0)$. By Tonelli's theorem and @eq:hmx-reverse
$$ \begin{aligned} \int |f| \log^+ \frac{|f|}{\alpha_0} \, dx &= \int_{\alpha_0}^\infty \frac1\alpha \int_{\{|f| > \alpha\}} |f| \, dx \, d\alpha \le 2^n \int_{\alpha_0}^\infty |\{M_d f > \alpha\}| \, d\alpha \\ &\le 2^n \int_{\alpha_0}^\infty \Big| \Big\{ Mf > \frac\alpha c \Big\} \Big| \, d\alpha \le 2^n c \, (1 + 4^n) \int_B Mf \, dx . \end{aligned} $$ {#eq:hmx-llogl-converse}
In the last step we put $\alpha = c\beta$ and used @eq:hmx-inside-outside. The right side is finite. Since $\log^+ t \le \log^+ \frac{t}{\alpha_0} + \log \alpha_0$, the function $|f| \log^+ |f|$ is integrable.
:::

So a function on a bounded set has an integrable maximal function there exactly if it is better than integrable by one logarithm. Chapter 8 meets the same question for the Hilbert transform, and there cancellation can take the place of the logarithm.

## A bound with a weight

A weight is a function $w \ge 0$ in $L^1_{\mathrm{loc}}(\mathbb{R}^n)$. We write $w(E) = \int_E w \, dx$. When is $M$ bounded on the space $L^p$ of the measure $w \, dx$? Chapter 9 answers this question. For the moment we allow a different weight on the right side, and then no condition on $w$ is needed.

::: theorem thm:hmx-weighted (Fefferman-Stein inequality)
There is a constant $C$ that depends only on $n$ such that for each weight $w$, each measurable $f$ and each $\alpha > 0$
$$ w(\{Mf > \alpha\}) \le \frac{C}{\alpha} \int |f| \, Mw \, dx , $$ {#eq:hmx-weighted-weak}
and for $1 < p < \infty$
$$ \int (Mf)^p \, w \, dx \le 2^p C p' \int |f|^p \, Mw \, dx . $$ {#eq:hmx-weighted-strong}
:::

::: proof
If $w = 0$ almost everywhere, there is nothing to prove. Otherwise $Mw(x) > 0$ for each $x$. The function $Mw$ is lower semicontinuous, since it is a supremum of the continuous functions $x \mapsto |B_r|^{-1} \int_{B_r(x)} w$. So it has a positive minimum on each compact set. We may assume that the right side is finite, and then $f$ is integrable over each bounded set.

*The weak bound.* Suppose first that $f \in L^1(\mathbb{R}^n)$. Let $Q_j$ be the stopping cubes of $f$ at the height $\alpha$. By @prop:hmx-compare the set $\{M_c f > 4^n \alpha\}$ lies in the union of the cubes $2Q_j$. Let $y \in Q_j$. The cube $2Q_j$ lies in the closed ball with center $y$ and radius $\frac32 \sqrt n \, \ell(Q_j)$, so with $c = \omega_n \big( \frac{3\sqrt n}{4} \big)^n$
$$ \frac{w(2Q_j)}{|2Q_j|} \le c \, Mw(y) \qquad (y \in Q_j) . $$ {#eq:hmx-weight-mean}
The mean of $|f|$ over $Q_j$ is above $\alpha$. We write $w(2Q_j)$ as a constant times $|Q_j|$, replace $|Q_j|$ by $\frac1\alpha \int_{Q_j} |f|$, and take the constant into the integral:
$$ w(2Q_j) = 2^n |Q_j| \, \frac{w(2Q_j)}{|2Q_j|} \le \frac{2^n}{\alpha} \int_{Q_j} |f(y)| \, \frac{w(2Q_j)}{|2Q_j|} \, dy \le \frac{2^n c}{\alpha} \int_{Q_j} |f| \, Mw \, dy . $$ {#eq:hmx-weight-cube}
The $Q_j$ are disjoint, so $w(\{M_c f > 4^n \alpha\}) \le \frac{2^n c}{\alpha} \int |f| \, Mw \, dx$. By @eq:hmx-balls-cubes, $Mf \le \frac{2^n}{\omega_n} M_c f$. This gives @eq:hmx-weighted-weak with $C = \frac{16^n c}{\omega_n} = (12 \sqrt n)^n$.

For a general $f$ with a finite right side let $f_i = |f| \, 1_{B_i(0)}$, which is in $L^1$. Then $Mf_i$ grows to $Mf$, and monotone convergence gives the bound for $f$.

*The strong bound.* Cut $f$ at the height $\frac\alpha2$ as in the proof of @thm:hmx-radon. Then
$$ w(\{Mf > \alpha\}) \le \frac{2C}{\alpha} \int_{\{|f| > \alpha/2\}} |f| \, Mw \, dx . $$
Multiply by $p \alpha^{p-1}$, integrate over $\alpha$, and use @eq:hmx-layer-cake for the measure $w \, dx$ and Tonelli's theorem. The inner integral is again $\int_0^{2|f|} \alpha^{p-2} \, d\alpha = \frac{(2|f|)^{p-1}}{p - 1}$, and the result is @eq:hmx-weighted-strong.
:::

@fig:hmx-weights shows a weight and its maximal function. The step from $w$ to $Mw$ is the price for the cube $2Q_j$, which can hold mass of $w$ that $Q_j$ does not hold.

::: figure fig:hmx-weights {fig=n13-hmx-weights width=0.95}
The weight $w$ with the value $1$ on $[0, 1]$ and $2$ on $[2, 2.5]$, shaded, and $Mw$. In the gap at $x = 1.75$ the weight is $0$ and $Mw$ is $\frac{2}{3}$. The interval with center $x$ and radius $\frac34$ gives this mean.
:::

If $Mw \le C_1 w$ almost everywhere, then @thm:hmx-weighted gives bounds with the same weight on both sides. Such weights form the class $A_1$ of Chapter 9. An example is $|x|^{-a}$ with $0 \le a < n$. For $w = |x|^{-a}$ and $x \ne 0$ a ball of radius $r \le \frac{|x|}{2}$ around $x$ has a mean of at most $2^a |x|^{-a}$. A larger ball lies in $B_{3r}(0)$, and its mean is at most $\frac{1}{\omega_n r^n} \cdot \frac{n \omega_n}{n - a} (3r)^{n-a} \le \frac{n \, 3^{n-a} 2^a}{n - a} |x|^{-a}$, by @prop:cvar-power-integrable and scaling.

::: check chk:hmx-endpoint
1. Is $M(|x|^{-1/2} 1_{[-1, 1]})$ integrable on $[-1, 1]$? Use @thm:hmx-llogl.
2. Find $Mw$ for $w = 1$. What does @thm:hmx-weighted say then?
3. In the proof of @thm:hmx-weighted, which property of the stopping cubes makes the sum over $j$ possible? Why is it not enough to know $w(Q_j)$?
:::
