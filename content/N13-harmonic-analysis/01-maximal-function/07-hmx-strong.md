---
title: Rectangles
---

A mean over a ball treats all directions alike. In many problems the variables have different scales, and then the natural sets are rectangles whose sides have different lengths. We take open rectangles $R = I_1 \times \dots \times I_n$ with bounded open intervals $I_i$, so the sides are parallel to the axes, and their lengths are arbitrary.

For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ the **strong maximal function** is
$$ M_s f(x) = \sup_{R \ni x} \frac{1}{|R|} \int_R |f(y)| \, dy . $$ {#eq:hmx-strong-maximal}
A long thin rectangle around $x$ is in no ball of comparable measure around $x$. So there is no bound like @eq:hmx-two-means, and the unit square will show that $M_s$ has no weak bound at $p = 1$.

## One coordinate at a time

An interval in each coordinate gives a rectangle. This suggests to take the mean first in $y_1$, then in $y_2$, and so on, and to use the maximal theorem on the line in each step. For a measurable $g : \mathbb{R}^n \to [0, \infty]$ let
$$ M^{(i)} g(x) = \sup_{a < x_i < b} \frac{1}{b - a} \int_a^b g(x_1, \dots, x_{i-1}, t, x_{i+1}, \dots, x_n) \, dt . $$ {#eq:hmx-coordinate}
This is the uncentred maximal function on each line parallel to the $i$-th axis.

::: theorem thm:hmx-strong (Strong maximal theorem)
Let $1 < p < \infty$ and $f \in L^p(\mathbb{R}^n)$. Then
$$ \lVert M_s f \rVert_p \le C_p^n \, \lVert f \rVert_p , \qquad C_p = 2 (2p')^{1/p} . $$ {#eq:hmx-strong-bound}
:::

::: proof
*One coordinate.* The function $M^{(i)} g$ is measurable. In fact, an interval $(a, b)$ around $x_i$ is the union of growing intervals with rational end points, so we may take rational $a < b$ only. For fixed $a < b$ the integral in @eq:hmx-coordinate is a measurable function of the other coordinates by Tonelli's theorem, and the condition $a < x_i < b$ describes a measurable set. A supremum of countably many measurable functions is measurable.

On the line the uncentred maximal function satisfies the weak bound with the constant $2$ by @eq:hmx-uncentred-line. So the cut at the height $\frac\alpha2$, as in part 3 of @thm:hmx-radon with $2$ in place of $N_n$, gives $\lVert \widetilde{M} h \rVert_p \le C_p \lVert h \rVert_p$ for $h \in L^p(\mathbb{R})$. For $h \notin L^p(\mathbb{R})$ the right side is infinite. Apply this on each line parallel to the $i$-th axis, take the $p$-th power and integrate over the other coordinates. Tonelli's theorem gives $\lVert M^{(i)} g \rVert_p \le C_p \lVert g \rVert_p$ for each measurable $g \ge 0$.

*All coordinates.* Let $x \in R = I_1 \times \dots \times I_n$. For all $y_2, \dots, y_n$,
$$ \frac{1}{|I_1|} \int_{I_1} |f(y_1, y_2, \dots, y_n)| \, dy_1 \le M^{(1)}|f|(x_1, y_2, \dots, y_n) . $$
Take the mean over $y_2 \in I_2$. The mean of the right side is at most $M^{(2)} M^{(1)} |f| (x_1, x_2, y_3, \dots, y_n)$. After $n$ steps the mean of $|f|$ over $R$ is at most $M^{(n)} \cdots M^{(1)} |f|(x)$. So
$$ M_s f \le M^{(n)} \cdots M^{(1)} |f| , $$ {#eq:hmx-iterate}
and $n$ bounds with the constant $C_p$ give the theorem. The function $M_s f$ is Borel, because $\{M_s f > \alpha\}$ is a union of open rectangles.
:::

As in Lebesgue's theorem, a bound for the maximal function gives convergence almost everywhere.

::: corollary cor:hmx-strong-differentiation (Differentiation by rectangles)
Let $1 < p \le \infty$ and let $f$ be a measurable function on $\mathbb{R}^n$ with $f \in L^p(K)$ for each compact $K$. For almost every $x$, the means of $f$ over open rectangles $R \ni x$ with sides parallel to the axes converge to $f(x)$ when the diameter of $R$ goes to $0$.
:::

::: proof
The claim for $x \in B_\rho(0)$ depends only on $f$ in $B_{\rho+1}(0)$, so we may assume $f \in L^p(\mathbb{R}^n)$ with bounded support, and then we may also assume $p < \infty$. Let $\Lambda f(x)$ be the upper limit of $\frac{1}{|R|} \int_R |f - f(x)| \, dy$ for $R \ni x$ and $\operatorname{diam} R \to 0$. For $g \in C_c(\mathbb{R}^n)$ we have $\Lambda g = 0$, so $\Lambda f \le M_s(f - g) + |f - g|$. By @thm:hmx-strong and Markov's inequality, $\{\Lambda f > 2\alpha\}$ lies in a set of measure at most $\alpha^{-p}(C_p^{np} + 1) \lVert f - g \rVert_p^p$. Such $g$ are dense in $L^p(\mathbb{R}^n)$ (@thm:lsp-dense), so $\{\Lambda f > 2\alpha\}$ is a null set for each $\alpha$.
:::

## The unit square

At $p = 1$ the iteration breaks down after the first step, since $M^{(1)}|f|$ is not integrable. The loss is real. Let $f = 1_{[0, 1]^2}$. A mean of $f$ over $I_1 \times I_2$ is the product of two means of the block $1_{[0, 1]}$, so
$$ M_s f(x_1, x_2) = m(x_1) \, m(x_2) , \qquad m = \widetilde{M} 1_{[0, 1]} . $$
By Section 1.1, $m = 1$ on $[0, 1]$, $m(t) = \frac1t$ for $t > 1$ and $m(t) = \frac{1}{1 - t}$ for $t < 0$. Also $|\{m > \beta\}| = \frac2\beta - 1$ for $0 < \beta < 1$. Let $0 < \alpha < 1$. For fixed $x_2$ with $m(x_2) > \alpha$, the set of the $x_1$ with $m(x_1) > \alpha / m(x_2)$ has the length $\frac{2 m(x_2)}{\alpha} - 1$. We integrate over the set where $m(x_2) > \alpha$, of length $\frac2\alpha - 1$:
$$ |\{M_s f > \alpha\}| = \frac2\alpha \Big( 1 + 2 \int_1^{1/\alpha} \frac{dt}{t} \Big) - \Big( \frac2\alpha - 1 \Big) = 1 + \frac4\alpha \log \frac1\alpha . $$ {#eq:hmx-square}
So $\alpha \, |\{M_s f > \alpha\}|$ grows like $4 \log \frac1\alpha$ for $\alpha \to 0$, while $\lVert f \rVert_1 = 1$. There is no weak bound of type $(1, 1)$. @fig:hmx-strong shows three of the sets. Far along an axis they become thin, but they reach as far as $\frac1\alpha$.

::: figure fig:hmx-strong {fig=n13-hmx-strong width=0.95}
The unit square and the sets where $M_s 1_{[0,1]^2}$ is above $\frac12$, $\frac14$ and $\frac18$. Their areas are $6.55$, $23.18$ and $67.54$. In each quadrant outside the square the boundary is a part of a hyperbola.
:::

The logarithm is the exact loss. Jessen, Marcinkiewicz and Zygmund proved that the means over rectangles converge almost everywhere if $|f| (\log^+ |f|)^{n-1}$ is integrable over bounded sets [@jessen1935]. In the plane one sees the reason from @thm:hmx-llogl: for such $f$ the function $M^{(1)}|f|$ is still integrable over bounded sets, and the second step can use the weak bound. We do not need the theorem later, and we do not prove it.

## All directions

What if the rectangles may also turn? For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^2)$ let $M_a f(x)$ be the supremum of the means of $|f|$ over all open rectangles in the plane that hold $x$, with sides in any direction.

::: proposition prop:hmx-all-directions (Rectangles in all directions)
For $1 \le p \le 2$ there is no constant $C$ with $\lVert M_a f \rVert_p \le C \lVert f \rVert_p$ for all $f \in L^p(\mathbb{R}^2)$. In fact $\lVert M_a f \rVert_p = \infty$ if $f$ is the indicator function of the unit disc.
:::

::: proof
Let $|x| \ge 2$. Turn the plane so that $x = (|x|, 0)$. The open rectangle $(-1, |x| + 1) \times (-1, 1)$ holds $x$ and the unit disc, and its area is $2(|x| + 2) \le 4|x|$. So $M_a f(x) \ge \frac{\pi}{4|x|}$. The integral of $|x|^{-p}$ over $\{|x| > 2\}$ is infinite for $p \le 2$, by @prop:cvar-power-integrable and scaling.
:::

The disc is an easy test, and it says nothing for $p > 2$. There the answer is still no, for each $p < \infty$. The functions that show it live on many thin rectangles that overlap in a small set. Chapter 12 builds them from Besicovitch's set. Between the axes and all directions lie many families of rectangles, and their maximal functions are a subject of its own.

::: check chk:hmx-strong
1. Find $M_s 1_{[0, 1]^2}$ and $M_c 1_{[0,1]^2}$ at the point $(4, \frac12)$, where $M_c$ is the maximal function on centred squares.
2. Is the point $(\frac52, 3)$ in the set of @fig:hmx-strong for $\alpha = \frac18$? And for $\alpha = \frac14$?
3. Where does the proof of @thm:hmx-strong use $p > 1$?
:::
