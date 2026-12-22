---
title: Lacunary partial sums
---

Chapter 3 showed that the partial sums $S_N f$ of a Fourier series converge to $f$ in $L^p(\mathbb{T})$ for $1 < p < \infty$. Convergence almost everywhere of all $S_N f$ is the theorem of Carleson and Hunt, which we only stated (@rem:hht-carleson). For the partial sums of order $2^j$ the square function gives a short proof.

First we need the square function on the circle. Let $f \in L^1(\mathbb{T})$ have the Fourier coefficients $c_k$. For $j \ge 0$ let
$$ \Delta_j f = \sum_{k \in \mathbb{Z}} \hat\psi(2^{-j} k) \, c_k \, e_k , \qquad V_j f = \sum_{k \in \mathbb{Z}} \hat\Phi(2^{-j} k) \, c_k \, e_k . $$ {#eq:hlp-circle-pieces}
These sums are finite, and $V_j f = c_0 + \sum_{0 \le i \le j} \Delta_i f$ by @eq:hlp-telescope. We can see $f$ as a function on $\mathbb{R}$ with period $1$. The integral $\int_{\mathbb{R}} f(x - y) \, \psi_{2^{-j}}(y) \, dy$ converges absolutely, because $f$ is integrable over each period and $\psi$ decays fast. By Fubini's theorem its Fourier coefficients are $\hat\psi(2^{-j} k) c_k$. So $\Delta_j f = f * \psi_{2^{-j}}$ and $V_j f = f * \Phi_{2^{-j}}$ with convolutions on $\mathbb{R}$, and the kernels on the circle are the kernels of the line made periodic.

::: lemma lem:hlp-circle (Square function on the circle) {lean="none: new; Mathlib has no Littlewood-Paley decomposition"}
Let $1 < p < \infty$. There is an absolute constant $C$ with
$$ \Big\lVert \Big( \sum_{j \ge 0} |\Delta_j f|^2 \Big)^{1/2} \Big\rVert_p \le C \max(p, p') \lVert f \rVert_p \qquad (f \in L^p(\mathbb{T})) . $$ {#eq:hlp-circle}
If $c_0 = 0$, then also $\lVert f \rVert_p \le C \max(p, p') \, \big\lVert \big( \sum_{j \ge 0} |\Delta_j f|^2 \big)^{1/2} \big\rVert_p$.
:::

A function of period $1$ is not in $L^p(\mathbb{R})$. We cut it off far away and use the theorem on the line. The cut changes the pieces only near the ends of the cut.

::: proof
Let $R \ge 2$ be an even integer, let $F = f 1_{(-R, R)}$ on $\mathbb{R}$, and fix $J$. For $|x| \le \frac R2$ and $0 \le j \le J$
$$ |\Delta_j f(x) - \Delta_j F(x)| \le \int_{|y| \ge R} |f(y)| \, |\psi_{2^{-j}}(x - y)| \, dy \le C_J \int_{|y| \ge R} \frac{|f(y)|}{y^2} \, dy \le \frac{C'_J}{R} \lVert f \rVert_1 , $$
since $|x - y| \ge \frac12 |y|$ there. The interval $(-\frac R2, \frac R2)$ has $R$ periods, and $(-R, R)$ has $2R$. So part 1 of @thm:hlp-littlewood-paley gives
$$ R^{1/p} \Big\lVert \Big( \sum_{j \le J} |\Delta_j f|^2 \Big)^{1/2} \Big\rVert_{L^p(\mathbb{T})} \le C \max(p, p') \, (2R)^{1/p} \lVert f \rVert_{L^p(\mathbb{T})} + R^{1/p} \, \frac{(J + 1) \, C'_J}{R} \lVert f \rVert_1 . $$
Divide by $R^{1/p}$, and let $R \to \infty$ and then $J \to \infty$. This is @eq:hlp-circle.

Let $c_0 = 0$, and let $h$ be a bounded function on $\mathbb{T}$ with $\lVert h \rVert_{p'} \le 1$. Put $\tilde\Delta_j = \Delta_{j-1} + \Delta_j + \Delta_{j+1}$ with $\Delta_{-1} = 0$. Then $\Delta_j f = \tilde\Delta_j \Delta_j f$ as on the line. By Parseval's formula and @eq:hlp-circle for $p'$
$$ \Big| \int_{\mathbb{T}} (V_J f) \, \overline h \, dx \Big| = \Big| \sum_{j=0}^J \int_{\mathbb{T}} \Delta_j f \, \overline{\tilde\Delta_j h} \, dx \Big| \le 3 C \max(p, p') \, \Big\lVert \Big( \sum_{j \ge 0} |\Delta_j f|^2 \Big)^{1/2} \Big\rVert_p . $$
By @lem:hip-converse the norm of $V_J f$ has the same bound. As $V_J f \to f$ in $L^p$, by the argument of part 2 of @prop:hlp-decomposition, the claim follows.
:::

::: theorem thm:hlp-lacunary (Partial sums of order $2^j$) {lean="none: new; Mathlib has convergence of Fourier series in L2 but not almost everywhere"}
Let $1 < p < \infty$ and $f \in L^p(\mathbb{T})$. Then $S_{2^j} f \to f$ almost everywhere for $j \to \infty$, and
$$ \Big\lVert \sup_{j \ge 0} |S_{2^j} f| \Big\rVert_p \le C_p \lVert f \rVert_p . $$ {#eq:hlp-lacunary}
:::

We compare $S_{2^j}$ with the smooth sum $V_j$, which the maximal function controls. The difference $V_j f - S_{2^j} f$ has its frequencies in one octave. So the differences for all $j$ have a finite sum of squares, and they must tend to $0$.

::: proof
*A list of partial sums.* For $N_j \ge 1$ and $f_j \in L^p(\mathbb{T})$
$$ \Big\lVert \Big( \sum_j |S_{N_j} f_j|^2 \Big)^{1/2} \Big\rVert_p \le C_p \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$ {#eq:hlp-circle-list}
By @eq:hht-modulation-circle $|S_N f|$ is at most $\frac12 |(e_N f)^\sim| + \frac12 |(e_{-N} f)^\sim| + \frac12 |c_N(f)| + \frac12 |c_{-N}(f)|$. For the first two terms we use @prop:hlp-marcinkiewicz-zygmund with the conjugate function, which is bounded on $L^p(\mathbb{T})$ by @prop:hht-conjugate. For the other two, Minkowski's inequality in $\ell^2$ gives
$$ \Big( \sum_j |c_{\pm N_j}(f_j)|^2 \Big)^{1/2} \le \int_{\mathbb{T}} \Big( \sum_j |f_j|^2 \Big)^{1/2} dx \le \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$

*The differences.* The symbol of $V_j$ is $1$ for $|k| \le 2^j$. For $2^j < |k| < 2^{j+1}$ we have $\hat\Phi(2^{-j} k) = \hat\psi(2^{-j} k)$, since $\hat\Phi(2^{1-j} k) = 0$ there. So
$$ V_j f - S_{2^j} f = \Delta_j f - S_{2^j} \Delta_j f \qquad (j \ge 0) . $$ {#eq:hlp-difference}
Let $G = \big( \sum_{j \ge 0} |V_j f - S_{2^j} f|^2 \big)^{1/2}$. By @eq:hlp-circle-list with $f_j = \Delta_j f$, and by @lem:hlp-circle, $\lVert G \rVert_p \le C_p \lVert f \rVert_p$. In particular $G < \infty$ almost everywhere, and at each point with $G < \infty$ the differences tend to $0$.

*The smooth sums.* By @thm:hmx-majorant $|V_j f| \le C Mf$, where $Mf$ is the maximal function on $\mathbb{R}$ of the function of period $1$. For $0 < x < 1$ an interval with the center $x$ and the radius $r \le 1$ lies in $(-1, 2)$. For $r > 1$ it meets at most $2r + 2 \le 4r$ periods, so the mean of $|f|$ over it is at most $2 \lVert f \rVert_1$. So $Mf \le M(f 1_{(-1, 2)}) + 2 \lVert f \rVert_1$ on $(0, 1)$, and the maximal theorem gives $\lVert Mf \rVert_{L^p(0,1)} \le C_p \lVert f \rVert_p$. Hence
$$ \sup_{j \ge 0} |S_{2^j} f| \le \sup_{j \ge 0} |V_j f| + G \le C Mf + G , $$
which proves @eq:hlp-lacunary. For trigonometric polynomials $S_{2^j} h = h$ for large $j$. They are dense in $L^p(\mathbb{T})$, so @prop:hht-maximal-principle gives the convergence almost everywhere.
:::

::: figure fig:hlp-lacunary {fig=n13-hlp-lacunary width=0.95}
The function $f(x) = -\log |2 \sin \pi x| = \sum_{k \ge 1} \frac{\cos 2\pi k x}{k}$, dashed, and its partial sums $S_4 f$, $S_{16} f$ and $S_{64} f$. At the singular point $0$ they have the values $2.0833$, $3.3807$ and $4.7439$ and grow without bound. At every other point they converge to $f$.
:::

@fig:hlp-lacunary shows partial sums at a singular point, where they must diverge. The theorem says that such points form a null set.

## Lacunary series

So far we took partial sums at the powers of $2$. Now we take a series whose frequencies grow like powers.

::: definition def:hlp-lacunary-sequence (Lacunary sequence) {lean="none: Mathlib has no name for these sequences"}
A sequence $k_1 < k_2 < \cdots$ of positive integers is a **lacunary sequence** if there is $q > 1$ with $k_{j+1} \ge q \, k_j$ for all $j$.
:::

The powers of $2$ and the Fibonacci numbers are lacunary, and the squares are not. For $f_N = \sum_{j \le N} e_{2^j}$ we found that the norms in $L^4$ and $L^2$ are comparable. This holds for all exponents, as for the Rademacher functions.

::: proposition prop:hlp-lacunary-series (Lacunary series) {lean="none: new; Mathlib has no Littlewood-Paley decomposition"}
Let $q > 1$ and $0 < p < \infty$. There are $c, C > 0$ that depend only on $p$ and $q$ such that for all finite sums $f = \sum_j a_j e_{k_j}$ with $k_{j+1} \ge q \, k_j$ for all $j$
$$ c \Big( \sum_j |a_j|^2 \Big)^{1/2} \le \lVert f \rVert_{L^p(\mathbb{T})} \le C \Big( \sum_j |a_j|^2 \Big)^{1/2} . $$ {#eq:hlp-lacunary-series}
:::

::: proof
Let $\sigma^2 = \sum |a_j|^2 = \lVert f \rVert_2^2$. Take $m$ with $q^m \ge 4$. Divide $f$ into $m$ sums, where the $i$th sum takes the $j$ with $j \equiv i$ modulo $m$. Let $f^{(i)}$ be one of them. Its frequencies grow at least by the factor $4$, so $\Delta_l f^{(i)}$ has at most one term $\hat\psi(2^{-l} k_j) \, a_j e_{k_j}$, and its modulus is constant. By @eq:hlp-sum-of-squares
$$ \sum_{l \ge 0} |\Delta_l f^{(i)}(x)|^2 = \sum_{j \equiv i} |a_j|^2 \sum_{l \ge 0} \hat\psi(2^{-l} k_j)^2 \le \sigma^2 \qquad \text{for each } x . $$

*The case $p \ge 2$.* By @lem:hlp-circle $\lVert f^{(i)} \rVert_p \le C p \, \sigma$, so $\lVert f \rVert_p \le m C p \, \sigma$. Also $\lVert f \rVert_p \ge \lVert f \rVert_2 = \sigma$.

*The case $p < 2$.* Here $\lVert f \rVert_p \le \lVert f \rVert_2 = \sigma$. As in the proof of @thm:hlp-khinchin, $\sigma^2 \le \lVert f \rVert_p^{p/2} \, \lVert f \rVert_{4-p}^{(4-p)/2}$, and the last norm is at most $C \sigma$ by the first case. So $\lVert f \rVert_p \ge c \, \sigma$.
:::

If $\sum |a_j|^2 < \infty$, then the partial sums are a Cauchy sequence in each $L^p(\mathbb{T})$ with $p < \infty$. So $f \in L^p(\mathbb{T})$ for all $p < \infty$, and @eq:hlp-lacunary-series holds for the series. For $p = \infty$ this is false: a lacunary series with a bounded sum has $\sum |a_j| < \infty$ (@exr:hlp-riesz-products).

::: check chk:hlp-lacunary
1. Where does the proof of @thm:hlp-lacunary use that the orders are powers of $2$? Does it work for $S_{3^j}$?
2. Show that the squares are not a lacunary sequence.
3. Why is $p = 1$ excluded in @thm:hlp-lacunary?
:::
