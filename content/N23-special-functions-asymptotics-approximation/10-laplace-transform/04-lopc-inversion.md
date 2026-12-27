---
title: Inversion on a line
---

## From the Fourier integral to a line in the plane

On a vertical line $s = c + iy$ the transform is a Fourier integral:
$$ F(c + iy) = \int_0^\infty \big( e^{-ct} f(t) \big) e^{-iyt} \, dt . $$ {#eq:lopc-on-a-line}
So the inversion of the Fourier transform gives back $e^{-ct} f(t)$, and then $f(t)$. In the variable $s$ the result is an integral over the line $\operatorname{Re} s = c$. We extend $f$ by $f(t) = 0$ for $t < 0$.

::: theorem thm:lopc-bromwich (The inversion integral) {lean="none: Mathlib has the inversion of the Mellin transform for an integrable transform, and no form for functions of bounded variation"}
Let $f$ be locally integrable on $[0, \infty)$, let $c \in \mathbb{R}$ with $\int_0^\infty |f(t)| \, e^{-ct} \, dt < \infty$, and put $f(t) = 0$ for $t < 0$. Let $t \in \mathbb{R}$, and let $f$ have [[bounded-variation]] on some interval $[t - a, t + a]$ with $a > 0$. Then
$$ \lim_{T \to \infty} \frac{1}{2\pi i} \int_{c - iT}^{c + iT} e^{st} F(s) \, ds = \frac{f(t+) + f(t-)}{2} . $$ {#eq:lopc-bromwich}
:::

The limit on the left is the **Bromwich integral**. For $t < 0$ it is 0, and for $t = 0$ it is $\frac12 f(0+)$, if $f$ has bounded variation on some interval $[0, a]$. The line must lie in the half-plane of absolute convergence, and all such lines give the same limit.

The proof writes the integral over $[c - iT, c + iT]$ as a mean of $f$ with the kernel $\frac{\sin Tv}{\pi v}$. The part away from $v = 0$ tends to 0 by the [[riemann-lebesgue-lemma]]. Near $v = 0$ bounded variation is needed.

::: proof
*The kernel.* Let $g(u) = e^{-cu} f(u)$, so $g \in L^1(\mathbb{R})$ and $g = 0$ on $(-\infty, 0)$. The function $e^{(c + iy)(t - u)} f(u)$ is integrable over $|y| \le T$ and $u \ge 0$. So we can change the order of integration (@thm:fub-fubini). Let $I_T(t)$ be the expression under the limit in @eq:lopc-bromwich. Then
$$ I_T(t) = \frac{e^{ct}}{2\pi} \int_{\mathbb{R}} g(u) \int_{-T}^{T} e^{iy(t - u)} \, dy \, du = \frac{e^{ct}}{\pi} \int_{\mathbb{R}} g(t + v) \, \frac{\sin Tv}{v} \, dv . $$ {#eq:lopc-kernel}
For $v = 0$ the quotient means $T$. We claim
$$ \frac1\pi \int_0^\infty g(t + v) \, \frac{\sin Tv}{v} \, dv \to \frac12 g(t+) \qquad (T \to \infty) . $$ {#eq:lopc-half-line}
The same claim for the function $g(t - v)$ gives the other half of the integral. Together they give $e^{ct} \cdot \frac12 (g(t+) + g(t-))$, which is @eq:lopc-bromwich.

*Far from 0.* For each $\eta > 0$ the function $\frac{g(t + v)}{v}$ is integrable over $v \ge \eta$. Its integral against $\sin Tv$ is a combination of two values of its Fourier transform, at $\pm \frac{T}{2\pi}$. It tends to 0 by @thm:ftr-riemann-lebesgue. So for each $\eta > 0$ only $0 < v < \eta$ matters.

*Reduction to a monotone function.* On $[t, t + a]$ the function $g$ has bounded variation, because $f$ has it and $e^{-cu}$ is smooth, and a product of two functions of bounded variation has bounded variation (@exr:bv-algebra). By Jordan's decomposition (@thm:bv-jordan) the real part and the imaginary part of $g(t + v)$ on $[0, a]$ are differences of two increasing functions. So it is enough to prove @eq:lopc-half-line for an increasing real function $h$ on $[0, a]$ in place of $g(t + v)$, with the integral over $[0, a]$. A change of $h$ at the point 0 changes no integral, so we may assume $h(0) = h(0+)$.

*Near 0.* Let $B = \sup \big| \int_0^x \frac{\sin w}{w} \, dw \big|$ over $x \ge 0$. It is finite, since the integral converges as $x \to \infty$. By @prop:ftr-dirichlet-integral with $x = 0$ the limit is $\frac\pi2$. We write $h = h(0) + k$ with $k$ increasing, $k(0) = 0$ and $k(v) \to 0$ as $v \to 0$. First
$$ \frac{h(0)}{\pi} \int_0^a \frac{\sin Tv}{v} \, dv = \frac{h(0)}{\pi} \int_0^{Ta} \frac{\sin w}{w} \, dw \to \frac{h(0)}{2} . $$
Let $\varepsilon > 0$, and take $\eta \in (0, a]$ with $k(\eta) \le \varepsilon$. By the second mean value theorem (@prop:bv-second-mean-value) there is a $\xi \in [0, \eta]$ with
$$ \int_0^\eta k(v) \, \frac{\sin Tv}{v} \, dv = k(\eta) \int_\xi^\eta \frac{\sin Tv}{v} \, dv = k(\eta) \int_{T\xi}^{T\eta} \frac{\sin w}{w} \, dw . $$
Its modulus is at most $2B\varepsilon$ for every $T$. The integral of $k(v) \frac{\sin Tv}{v}$ over $[\eta, a]$ tends to 0 as $T \to \infty$, by the second step. So the upper limit of $\big| \int_0^a k(v) \frac{\sin Tv}{v} \, dv \big|$ is at most $2B\varepsilon$, for each $\varepsilon > 0$. This proves @eq:lopc-half-line.
:::

The hypothesis of bounded variation is local, and the hypothesis on the size of $f$ is global. If $F$ is absolutely integrable over the line, no local hypothesis is needed. By Fourier inversion (@thm:ftr-inversion, with $y = 2\pi\xi$),
$$ f(t) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} e^{st} F(s) \, ds $$ {#eq:lopc-absolute-inversion}
for almost every $t$, and at each $t$ at which $f$ is continuous.

## At a jump

The theorem gives the mean value at a jump. How do the integrals with a finite $T$ behave near a jump? Take $f(t) = e^{-t}$ for $t \ge 0$ and $c = 0$. Then $F(s) = \frac{1}{s + 1}$, and
$$ I_T(t) = \frac{1}{2\pi} \int_{-T}^T \frac{e^{iyt}}{1 + iy} \, dy = \frac1\pi \int_0^T \frac{\cos yt + y \sin yt}{1 + y^2} \, dy . $$ {#eq:lopc-gibbs-integral}
We look at the distance $t = \frac xT$ from the jump, with a fixed $x$. In the first part of the integral $\cos \frac{yx}{T} \to 1$, and by dominated convergence it tends to $\frac1\pi \cdot \frac\pi2 = \frac12$. In the second part we put $y = Tw$. It becomes $\frac1\pi \int_0^1 \frac{T^2 w}{1 + T^2 w^2} \sin xw \, dw$. The integrand is at most $\frac{|\sin xw|}{w}$, so again we can take the limit:
$$ I_T\Big( \frac xT \Big) \to \frac12 + \frac1\pi \int_0^x \frac{\sin w}{w} \, dw \qquad (T \to \infty) . $$ {#eq:lopc-gibbs}
The right side is largest at $x = \pi$, and there it is $1.0894899$ to seven digits. The jump has the height 1. So the integral runs about 9 percent of the jump too high, at a distance $\frac\pi T$, and this does not improve with $T$. It is the Gibbs phenomenon of Fourier series (@thm:fejr-gibbs), with the same number. @fig:lopc-gibbs shows it.

::: figure fig:lopc-gibbs {fig=n23-lopc-gibbs width=0.95}
The integral $I_T(t)$ of @eq:lopc-gibbs-integral for $T = 10$, $20$ and $80$, and the function $f$ (grey), which is 0 for $t < 0$ and $e^{-t}$ for $t \ge 0$. All curves have a value close to $\frac12$ at $t = 0$. The highest points come closer to the jump as $T$ grows. Their heights tend to $1.0895$, the dashed line, and not to 1.
:::

## Residues

If $F$ has a continuation to the left of the line, we can close the path there. For $t > 0$ the factor $e^{st}$ is small in the left half-plane.

::: proposition prop:lopc-residues (Inversion by residues) {lean="none: Mathlib has no residue theorem for this contour"}
Let $f$, $c$ and $t$ be as in @thm:lopc-bromwich, with $t > 0$. Let $F$ have a meromorphic continuation, again called $F$, to an open set that contains the half-plane $\operatorname{Re} s \le c$. Suppose that there are radii $R_k \to \infty$ such that $F$ has no pole on the half circle $C_k = \{ s : |s - c| = R_k , \ \operatorname{Re} s \le c \}$ and
$$ \max_{s \in C_k} |F(s)| \to 0 \qquad (k \to \infty) . $$
Then
$$ \frac{f(t+) + f(t-)}{2} = \lim_{k \to \infty} \sum_{|a - c| < R_k} \operatorname{Res}\big( e^{st} F(s) , a \big) , $$ {#eq:lopc-residues}
where $a$ runs over the poles of $F$ with $\operatorname{Re} a < c$.
:::

::: proof
The transform converges absolutely on the line $\operatorname{Re} s = c$, so $F$ is finite and has no pole on it. The segment from $c - iR_k$ to $c + iR_k$ and the arc $C_k$ form a closed curve with the positive orientation. There are finitely many poles inside. By the residue theorem (@thm:res-residue-theorem)
$$ \frac{1}{2\pi i} \int_{c - iR_k}^{c + iR_k} e^{st} F(s) \, ds + \frac{1}{2\pi i} \int_{C_k} e^{st} F(s) \, ds = \sum_{|a - c| < R_k} \operatorname{Res}\big( e^{st} F(s) , a \big) . $$
On $C_k$ we put $s = c + iz$. Then $z$ runs over the half circle $|z| = R_k$, $\operatorname{Im} z \ge 0$, and $e^{st} = e^{ct} e^{itz}$. By the [[jordan-lemma]] (@thm:res-jordan-lemma)
$$ \Big| \int_{C_k} e^{st} F(s) \, ds \Big| \le e^{ct} \, \frac\pi t \, \max_{C_k} |F| \to 0 . $$
The first integral tends to the left side of @eq:lopc-residues by @thm:lopc-bromwich.
:::

For a rational function $F = \frac PQ$ with $\deg P < \deg Q$ every sequence of large radii will do. @fig:lopc-bromwich shows an example on the left. There
$$ f(t) = \operatorname{Res}_{s = -1} + 2 \operatorname{Re} \operatorname{Res}_{s = 2i} = -\frac{e^{-t}}{5} + \operatorname{Re} \frac{e^{2it}}{1 + 2i} = \frac{-e^{-t} + \cos 2t + 2 \sin 2t}{5} . $$
A simple pole at $a = \alpha + i\beta$ gives a term with the size $e^{\alpha t}$ and the frequency $\beta$. A pole of order $m$ gives in addition a polynomial factor of degree at most $m - 1$. So the poles with the largest real part determine $f(t)$ for large $t$.

::: figure fig:lopc-bromwich {fig=n23-lopc-bromwich width=0.9}
Left: the line $\operatorname{Re} s = c$ and two arcs $C_1$ and $C_2$ for $F(s) = \frac{s}{(s + 1)(s^2 + 4)}$. Its poles are $-1$ and $\pm 2i$ (crosses). Right: the transform $\frac{1}{\sqrt{s^2 + 1}}$ of $J_0$ has no poles but a cut from $-i$ to $i$. The line can be moved to the loop $\gamma$ around the cut.
:::

## A cut in place of poles

::: example ex:lopc-bessel-loop ($J_0$ from its transform)
Let $F(s) = \frac{1}{\sqrt{s^2 + 1}}$ for $\operatorname{Re} s > 0$, as in @ex:lopc-bessel. What is its continuation to the left? The function
$$ r(s) = s \sqrt{1 + s^{-2}} $$
with the principal root is holomorphic outside the segment $[-i, i]$, since $1 + s^{-2} \in (-\infty, 0]$ exactly for $-1 \le s^2 < 0$. It satisfies $r(s)^2 = s^2 + 1$, it is positive for $s > 0$, and it is odd. So $r(s) = \sqrt{s^2 + 1}$ for $\operatorname{Re} s > 0$, and $F = \frac1r$ is holomorphic on $\mathbb{C} \setminus [-i, i]$, with $s F(s) \to 1$ as $|s| \to \infty$.

Let $t > 0$, $c > 0$, and let $\gamma$ be a loop that goes once around the cut in the positive sense and lies to the left of the line. For large $R$ the segment from $c - iR$ to $c + iR$, closed by the arc $|s - c| = R$ on the left, can be deformed into $\gamma$ outside the cut. The arc gives 0 in the limit, by Jordan's lemma as in the proof above. The function $J_0$ is smooth, so by @thm:lopc-bromwich
$$ J_0(t) = \frac{1}{2\pi i} \oint_\gamma \frac{e^{st}}{r(s)} \, ds . $$ {#eq:lopc-bessel-loop}
Now let $\gamma$ shrink to the cut. On the right side of the cut $r(iy) = \sqrt{1 - y^2}$ for $-1 < y < 1$. On the left side it is $-\sqrt{1 - y^2}$, because $r$ is odd. The loop goes up on the right and down on the left, so both sides give the same amount. Two small circles of radius $\varepsilon$ around $\pm i$ contribute $O(\sqrt\varepsilon)$, because there $|r(s)| \ge \sqrt{\varepsilon}$ for $\varepsilon \le 1$. In the limit
$$ J_0(t) = \frac1\pi \int_{-1}^1 \frac{e^{iyt}}{\sqrt{1 - y^2}} \, dy = \frac1\pi \int_0^\pi \cos(t \cos\theta) \, d\theta . $$ {#eq:lopc-bessel-integral}
This is Bessel's integral, which Chapter 9 finds from a circle around 0. Here it is the jump of the transform across its cut.
:::

::: check chk:lopc-inversion
1. Let $f(t) = 1$ for $0 \le t < 1$ and $f(t) = 0$ for $t \ge 1$, and let $c = 1$. What is the limit in @eq:lopc-bromwich at $t = -1$, $0$, $\frac12$ and $1$?
2. Use residues to find the function with the transform $\frac{1}{s^2 (s + 1)}$.
3. Why can we not close the path to the left for $t < 0$? What do we get if we close it to the right?
:::
