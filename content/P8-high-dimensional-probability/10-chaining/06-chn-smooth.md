---
title: Classes of smooth functions
---

We take a sample $\xi_1, \ldots, \xi_N$ with the law $P$ on $[0, 1]$ and use it to estimate the integral $Pf$ by $P_N f$. For one function with values in $[0, 1]$ the mean error is at most $\frac{1}{2\sqrt N}$. Can one sample serve all smooth functions at the same time? By @ex:chn-processes the scaled errors $\sqrt N (P_N f - Pf)$ satisfy @eq:chn-exponential for the distance $\lVert f - h \rVert_\infty$. So we have to count functions.

A function is $L$-Lipschitz if $\lvert f(x) - f(y) \rvert \le L \lvert x - y \rvert$ for all $x$ and $y$.

::: proposition prop:chn-lipschitz-entropy (Entropy of the Lipschitz functions) {lean="none: Mathlib has no metric entropy of a class of functions"}
Let $\mathcal{F}$ be the class of the $1$-Lipschitz functions $f : [0, 1] \to [0, 1]$. Then
$$ \log N(\mathcal{F}, \lVert \cdot \rVert_\infty, \varepsilon) \le \frac6\varepsilon \quad (\varepsilon > 0) , \qquad \log N(\mathcal{F}, \lVert \cdot \rVert_\infty, \varepsilon) \ge \frac{\log 2}{8 \varepsilon} \quad \big( 0 < \varepsilon \le \tfrac14 \big) . $$ {#eq:chn-lipschitz-entropy}
:::

The idea: on a grid with step $h$ a Lipschitz function moves by at most $h$ from one grid point to the next. If we round its values to multiples of $h$, then only three steps are possible (@fig:chn-lipschitz). So the number of rounded paths is exponential in $1/h$ and not larger.

::: figure fig:chn-lipschitz {fig=p8-chn-lipschitz width=0.9 panels=2}
(a) A $1$-Lipschitz function (thin) and its rounded path (thick) on the grid with step $\frac18$. (b) The three possible steps from each grid value. There are $40{,}503$ such paths on this grid.
:::

::: proof
*Upper bound.* For $\varepsilon > 1$ one ball is enough. Let $\varepsilon \le 1$, $m = \lceil 2/\varepsilon \rceil$, $h = 1/m$ and $x_i = ih$. For $f \in \mathcal{F}$ put $v_i = h \lfloor f(x_i)/h \rfloor$. Then $0 \le f(x_i) - v_i < h$, and $v_{i+1} - v_i$ is a multiple of $h$ of absolute value less than $2h$. So it is $-h$, $0$ or $h$. Let $\tilde f$ be the function with $\tilde f(x_i) = v_i$ that is linear between the grid points. It belongs to $\mathcal{F}$. A point $x$ has a distance of at most $h/2$ from a grid point $x_i$, so
$$ \lvert f(x) - \tilde f(x) \rvert \le \lvert f(x) - f(x_i) \rvert + \lvert f(x_i) - v_i \rvert + \lvert v_i - \tilde f(x) \rvert < \tfrac h2 + h + \tfrac h2 = 2h \le \varepsilon . $$
There are $m + 1$ values for $v_0$ and at most three for each step. Hence $N(\mathcal{F}, \lVert \cdot \rVert_\infty, \varepsilon) \le (m + 1) 3^m \le 6^m$. Since $m \le 2/\varepsilon + 1 \le 3/\varepsilon$, the logarithm is at most $3 \log 6/\varepsilon < 6/\varepsilon$.

*Lower bound.* Put a small tent or no tent on each of about $\frac{1}{4\varepsilon}$ intervals. This is @exr:chn-lipschitz-lower.
:::

::: theorem thm:chn-lipschitz-law (Uniform law for Lipschitz functions) {lean="none: it rests on thm:chn-dudley"}
Let $P$ be a law on $[0, 1]$, and let $P_N$ be the empirical measure of $N$ independent points with the law $P$. For $L > 0$ and $N \ge 1$
$$ \mathbb{E} \sup \big\{ \lvert P_N f - Pf \rvert : f : [0, 1] \to \mathbb{R} \text{ is } L\text{-Lipschitz} \big\} \le \frac{20 L}{\sqrt N} . $$ {#eq:chn-lipschitz-law}
:::

::: proof
The error $P_N f - Pf$ does not change if we add a constant to $f$, and it is multiplied by $L$ if $f$ is. So let $L = 1$ and $\min f = 0$. Then $f \le 1$, and $f$ is in the class $\mathcal{F}$ of @prop:chn-lipschitz-entropy. With $f$ also $1 - f$ is in $\mathcal{F}$, and its error is $-(P_N f - Pf)$. So the supremum of the absolute values is the supremum of $P_N f - Pf$.

The process $X_f = \sqrt N (P_N f - Pf)$ is centred and satisfies @eq:chn-exponential for $d(f, h) = \lVert f - h \rVert_\infty$. For each sample it is continuous in $f$, so its supremum is a random variable. The diameter of $\mathcal{F}$ is $1$. By @thm:chn-dudley with the factor $4 \sqrt2$
$$ \mathbb{E} \sup_{f \in \mathcal{F}} X_f \le 4 \sqrt 2 \int_0^{1/2} \sqrt{\frac6\varepsilon} \, d\varepsilon = 4 \sqrt 2 \cdot \sqrt 6 \cdot \sqrt 2 = 8 \sqrt 6 < 20 . $$
:::

The number of functions does not occur in the bound. In dimension $1$ we can compare it with an exact formula. For $f(x) = f(0) + \int_0^1 f'(t) \mathbf{1}\{t < x\} \, dt$ and the distribution functions $F$ of $P$ and $F_N$ of $P_N$ we get $P_N f - Pf = -\int_0^1 f'(t) ( F_N(t) - F(t) ) \, dt$. With the best choice $f' = \pm 1$
$$ \sup_f \lvert P_N f - Pf \rvert = \int_0^1 \lvert F_N(t) - F(t) \rvert \, dt \qquad (L = 1) . $$ {#eq:chn-kantorovich}
Its mean is at most $\frac{1}{2\sqrt N}$, because $F_N(t)$ is the mean of $N$ indicators. So the order of the theorem is right, and its constant is forty times too large. @fig:chn-rates shows the error for the uniform law.

::: figure fig:chn-rates {fig=p8-chn-rates width=0.7}
The largest error over all $1$-Lipschitz functions for samples from the uniform law on $[0, 1]$ (dots), against $N$. The solid line is $0.313/\sqrt N$, the limit of the mean, and the dashed line is the bound $\frac{1}{2\sqrt N}$. Both axes are logarithmic.
:::

::: example ex:chn-thousand (A thousand integrals from one sample)
We draw $N = 10{,}000$ uniform points once and use them for $1{,}000$ random zigzag functions with the slopes $\pm 1$. The union bound (@prop:sgv-maximum) says that the mean of the largest error is at most $\sqrt{\log(2{,}000)/(2N)} = 0.0195$. By @eq:chn-kantorovich the mean is at most $0.005$ for all $1$-Lipschitz functions together, however many we use. In one run the largest error over the $1{,}000$ functions was $0.0013$, and the value of @eq:chn-kantorovich for this sample was $0.0025$.
:::

## Higher dimensions

On the cube $[0, 1]^n$ with the Euclidean distance there are more Lipschitz functions. We fix the value at one point. Then the same rounding on a grid with about $\varepsilon^{-n}$ cells gives
$$ \log N(\mathcal{F}_n, \lVert \cdot \rVert_\infty, \varepsilon) \le C_n \varepsilon^{-n} \qquad (0 < \varepsilon \le \sqrt n) $$ {#eq:chn-cube-entropy}
for the class $\mathcal{F}_n$ of the $1$-Lipschitz functions $f$ with $f(0) = 0$. For $n \ge 2$ the integral of $\varepsilon^{-n/2}$ at $0$ is infinite. But the chain need not go to the end. If it stops at a net of radius $a$, then the last step costs at most $2a$ in the error $P_N f - Pf$, because $\lvert P_N f - P_N h \rvert \le \lVert f - h \rVert_\infty$. So
$$ \mathbb{E} \sup_{f \in \mathcal{F}_n} ( P_N f - Pf ) \le 2a + \frac{4 \sqrt 2}{\sqrt N} \int_{a/4}^{\sqrt n} \sqrt{C_n \varepsilon^{-n}} \, d\varepsilon . $$ {#eq:chn-truncated}

::: proposition prop:chn-higher-dimension (Lipschitz functions on a cube) {lean="none: it rests on thm:chn-dudley"}
Let $P$ be a law on $[0, 1]^n$, and let $E_N$ be the mean of the largest $\lvert P_N f - Pf \rvert$ over all $1$-Lipschitz functions on the cube.

1. If $n = 2$, then $E_N \le C (\log N)/\sqrt N$ for $N \ge 2$.
2. If $n \ge 3$, then $E_N \le C_n N^{-1/n}$ for $N \ge 1$. For the uniform law also $E_N \ge c_n N^{-1/n}$.
:::

Part 1 is @eq:chn-truncated with $a = 1/\sqrt N$, and part 2 with $a = N^{-1/n}$. @exr:chn-cube has the details for $n = 3$. For the lower bound take the function $f(x) = \min_i \lvert x - \xi_i \rvert$. Its mean over the sample is $0$, but most points of the cube are at a distance of about $N^{-1/n}$ from the sample. In dimension $2$ the exact order for the uniform law is $\sqrt{(\log N)/N}$, by the theorem of Miklós Ajtai, János Komlós and Gábor Tusnády on matchings [@ajtai1984]. So there the entropy integral loses a factor $\sqrt{\log N}$.

::: check chk:chn-smooth
1. Let $P$ be the law with $P(\{0\}) = P(\{1\}) = \frac12$. Compute @eq:chn-kantorovich in terms of the number of points at $0$.
2. A class has $\log N(\varepsilon) \le C \varepsilon^{-a}$. For which $a > 0$ does @thm:chn-dudley give the rate $1/\sqrt N$?
3. How many points do we need in dimension $10$ to make $N^{-1/n}$ equal to $0.1$?
:::
