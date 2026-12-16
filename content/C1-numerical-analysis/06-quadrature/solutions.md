---
title: Solutions
---

## Check yourself

::: answer chk:qdr-differences
1. $\frac{h}{2} f''(\xi) \approx \frac{10^{-3}}{2} e = 1.36 \cdot 10^{-3}$.
2. At $h = 10^{-12}$ the subtraction cancels about 12 digits, and the rounding error $u e/h \approx 3 \cdot 10^{-4}$ dominates. At $h = 10^{-4}$ the truncation error $e h^{2}/6 \approx 4.5 \cdot 10^{-9}$ dominates.
3. $\operatorname{Im}(1 + 0.1i)^{3} = 0.3 - 0.001 = 0.299$, so the complex step gives $2.99 = 3 - h^{2}$, as $-\frac{h^{2}}{6} f'''(1) = -h^{2}$ predicts.
:::

::: answer chk:qdr-interpolatory
1. By symmetry $\alpha_0 = \alpha_3 = p$ and $\alpha_1 = \alpha_2 = q$, with $2p + 2q = 3$ and $9p + 5q = 9$. So $p = \frac{3}{8}$ and $q = \frac{9}{8}$.
2. The rule is exact for $f = 1$, so $\sum_j w_j = \int_a^b 1 = b - a$.
3. At most $10^{-10} \sum_j \lvert w_j \rvert$: $7.5 \cdot 10^{-10}$ for $n = 12$, and $10^{-10}$ for Simpson's rule.
:::

::: answer chk:qdr-peano
1. $K(t) = \int_0^1 (x - t)_+^{0} \, dx - (0 - t)_+^{0} = 1 - t$ for $0 < t \le 1$, with $\int_0^1 K = \frac{1}{2}$. So $E(f) = \frac{1}{2} f'(\xi)$.
2. Apply @eq:qdr-peano to $f = x^{m + 1}/(m + 1)!$, whose derivative of the order $m + 1$ is 1.
3. $E(x^{4}) = \frac{243}{5} - \frac{3}{8}(0 + 3 + 48 + 81) = -0.9$, and $-0.9/4! = -\frac{3}{80}$. So $E(f) = -\frac{3}{80} f''''(\xi)$ on $[0, 3]$.
:::

::: answer chk:qdr-euler-maclaurin
1. $B_3 = x^{3} - \frac{3}{2} x^{2} + \frac{1}{2} x + c$ from $B_3' = 3B_2$, and $\int_0^1 B_3 = c = 0$.
2. $T_1(x^{2}) - \frac{1}{3} = \frac{1}{6}$, and $\frac{B_2}{2}(f'(1) - f'(0)) = \frac{1}{12} \cdot 2 = \frac{1}{6}$.
3. The rule gives $\frac{2\pi}{n} \sum_{j} e^{2\pi i jk/n}$, a sum of roots of unity, which is 0 when $n$ does not divide $k$, like the integral. Take real parts.
:::

::: answer chk:qdr-gauss
1. The nodes $\frac{a + b}{2} + \frac{b - a}{2} x_j$ and the weights $\frac{b - a}{2} w_j$.
2. The zeros of $p_n$ lie in $(a, b)$ by Chapter 4. So the rule never evaluates $x^{-1/2} \cos x$ at 0, but it converges slowly.
3. The characteristic polynomial is $\lambda(\lambda^{2} - \frac{1}{3} - \frac{4}{15}) = \lambda(\lambda^{2} - \frac{3}{5})$, with the zeros $0$ and $\pm \sqrt{3/5}$.
:::

::: answer chk:qdr-clenshaw-curtis
1. With $b_1 = 1$: $w_0 = w_2 = \frac{1}{2}(1 - \frac{1}{3}) = \frac{1}{3}$ and $w_1 = 1 + \frac{1}{3} = \frac{4}{3}$, Simpson's weights.
2. $\frac{1 + 8 + 12 + 8 + 1}{15} = 2$.
3. For the entire function $e^{x}$, where Gauss needs about half the values. For the other two the errors are close, and Clenshaw-Curtis reuses its values when $n$ doubles.
:::

::: answer chk:qdr-adaptive
1. About $(0.74 - 0.75)/15 \approx -6.7 \cdot 10^{-4}$; the improved value is $0.7393$.
2. So that the tolerances of the accepted intervals, $\mathit{tol} \, \lvert J \rvert/(b - a)$, add up to $\mathit{tol}$.
3. $\sin^{2}(4\pi x)$, which is zero at $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$ and has the integral $\frac{1}{2}$.
4. $5^{12} \approx 2.4 \cdot 10^{8}$.
:::

## Exercises

::: hint exr:qdr-central-sin
The predicted errors are $-0.0900 \, h^{2}$.
:::

::: solution exr:qdr-central-sin
The errors are $-9.0005 \cdot 10^{-4}$, $-9.0050 \cdot 10^{-6}$ and $-9.0050 \cdot 10^{-8}$. Since $-\frac{1}{6} \cos 1 = -0.090050$, the prediction is $-9.0050 \cdot 10^{-4}$, $-9.0050 \cdot 10^{-6}$ and $-9.0050 \cdot 10^{-8}$.
:::

::: hint exr:qdr-midpoint-degree
Test $1$, $x$ and $x^{2}$ on $[-1, 1]$. The Legendre polynomial $P_1(x) = x$ has the zero $0$.
:::

::: solution exr:qdr-midpoint-degree
1. On $[-1, 1]$ the rule is $2f(0)$. It gives $2$ and $0$ for $1$ and $x$, which are correct, and $0$ for $x^{2}$, against $\frac{2}{3}$. The degree is 1.
2. The Gauss rule with one node has the node at the zero $0$ of $P_1$ and the weight $\int_{-1}^{1} 1 = 2$, so it is $2f(0)$.
:::

::: hint exr:qdr-two-point-gauss
The odd powers give 0 on both sides by symmetry.
:::

::: solution exr:qdr-two-point-gauss
1. For $1$: $2 = \int 1$. For $x$ and $x^{3}$: both sides are 0. For $x^{2}$: $\frac{1}{3} + \frac{1}{3} = \frac{2}{3} = \int x^{2}$.
2. The rule gives $\frac{1}{9} + \frac{1}{9} = \frac{2}{9}$, and the error is $\frac{2}{5} - \frac{2}{9} = \frac{8}{45}$.
3. The rule gives $2 \cosh(1/\sqrt{3}) = 2.342696$, and $\int_{-1}^{1} e^{x} = 2 \sinh 1 = 2.350402$. The rule is too small by $7.7 \cdot 10^{-3}$.
:::

::: hint exr:qdr-second-difference-step
The numerator has three rounded values, with the coefficients $1, -2, 1$, so its error is at most $4 \varepsilon M_0$.
:::

::: solution exr:qdr-second-difference-step
1. The computed numerator is $f(x + h)(1 + \delta_+) - 2f(x)(1 + \delta_0) + f(x - h)(1 + \delta_-)$, which differs from the exact one by at most $(1 + 2 + 1) \varepsilon M_0$. Divide by $h^{2}$ and add the truncation error $\frac{h^{2}}{12} f^{(4)}(\xi)$ of @prop:qdr-central-error.
2. Let $g(h) = \frac{M_4 h^{2}}{12} + \frac{4 \varepsilon M_0}{h^{2}}$. Then $g'(h) = \frac{M_4 h}{6} - \frac{8 \varepsilon M_0}{h^{3}}$ vanishes at $h_*^{4} = 48 \varepsilon M_0/M_4$. There the two terms of $g$ are equal, and $g(h_*) = \frac{8 \varepsilon M_0}{h_*^{2}} = \frac{2}{\sqrt{3}} \sqrt{\varepsilon M_0 M_4}$, which is of the order $\sqrt{\varepsilon}$.
3. With $\varepsilon = u = 1.1 \cdot 10^{-16}$ and $M_0 = M_4 = e$: $h_* = (48u)^{1/4} \approx 2.7 \cdot 10^{-4}$, and the bound is $\frac{2}{\sqrt{3}} e \sqrt{u} \approx 3.3 \cdot 10^{-8}$. So the second difference gives about 8 digits of $f''$.
:::

::: hint exr:qdr-open-two
Work on $[0, 3]$ with $h = 1$ and the nodes $1$ and $2$. For the kernel, treat the three intervals $[0, 1]$, $[1, 2]$, $[2, 3]$ separately.
:::

::: solution exr:qdr-open-two
1. On $[0, 3]$ the moment equations are $w_1 + w_2 = 3$ and $w_1 + 2w_2 = \frac{9}{2}$, so $w_1 = w_2 = \frac{3}{2}$. Scaling to width $3h$ gives $\frac{3h}{2}$.
2. The rule is exact for $1$ and $x$. For $x^{2}$ it gives $\frac{3}{2}(1 + 4) = 7.5$ against $9$. The degree is 1.
3. $K(t) = \frac{(3 - t)^{2}}{2} - \frac{3}{2} \bigl( (1 - t)_+ + (2 - t)_+ \bigr)$. On $[0, 1]$ this is $\frac{(3 - t)^{2}}{2} - \frac{3}{2}(3 - 2t) = \frac{t^{2}}{2}$. On $[1, 2]$ it is $\frac{(3 - t)^{2}}{2} - \frac{3}{2}(2 - t) = \frac{t^{2} - 3t + 3}{2}$, which is positive since $9 - 12 < 0$. On $[2, 3]$ it is $\frac{(3 - t)^{2}}{2}$. So $K \ge 0$, and by @eq:qdr-peano-mean $E(f) = \frac{E(x^{2})}{2} f''(\xi) = \frac{9 - 7.5}{2} f''(\xi) = \frac{3}{4} f''(\xi)$. On an interval of width $3h$ the kernel scales by $h^{2}$ and the integral by $h$, which gives $\frac{3h^{3}}{4} f''(\xi)$.
:::

::: hint exr:qdr-midpoint-kernel
$K(t) = \int_0^1 (x - t)_+ \, dx - (\frac{1}{2} - t)_+$.
:::

::: solution exr:qdr-midpoint-kernel
$\int_0^1 (x - t)_+ \, dx = \frac{(1 - t)^{2}}{2}$. For $t \ge \frac{1}{2}$ the second term is 0, so $K(t) = \frac{(1 - t)^{2}}{2}$. For $t < \frac{1}{2}$, $K(t) = \frac{(1 - t)^{2}}{2} - (\frac{1}{2} - t) = \frac{t^{2}}{2}$. Both pieces are positive, and $\int_0^1 K = 2 \int_0^{1/2} \frac{t^{2}}{2} \, dt = \frac{1}{24}$. Also $E(x^{2})/2 = (\frac{1}{3} - \frac{1}{4})/2 = \frac{1}{24}$. So $E(f) = \frac{1}{24} f''(\xi)$, which is positive for convex $f$: the midpoint rule is too small.
:::

::: hint exr:qdr-simpson-kernel
For $t \ge 0$ only the node $1$ gives a nonzero value of $(x - t)_+^{3}$. For the symmetry, use $(x - t)^{3} = (x - t)_+^{3} - (t - x)_+^{3}$ and the fact that $E$ is zero on cubics.
:::

::: solution exr:qdr-simpson-kernel
1. For $0 \le t \le 1$, $\int_{-1}^{1} (x - t)_+^{3} \, dx = \frac{(1 - t)^{4}}{4}$, and the rule gives $\frac{1}{3}(1 - t)^{3}$. So $K(t) = \frac{1}{6} \Bigl( \frac{(1 - t)^{4}}{4} - \frac{(1 - t)^{3}}{3} \Bigr) = \frac{(1 - t)^{3}}{6} \cdot \frac{3(1 - t) - 4}{12} = -\frac{(1 - t)^{3}(1 + 3t)}{72}$.
2. Since $E$ vanishes on the cubic $(x - t)^{3}$, $E((x - t)_+^{3}) = E((t - x)_+^{3})$. The rule and the integral are unchanged by $x \mapsto -x$, so $E((t - x)_+^{3}) = E((x + t)_+^{3})$, and this is $6K(-t)$. So $K(t) = K(-t)$. Then with $s = 1 - t$, $\int_{-1}^{1} K = -\frac{2}{72} \int_0^{1} s^{3}(4 - 3s) \, ds = -\frac{2}{72} \cdot \frac{2}{5} = -\frac{1}{90}$.
:::

::: hint exr:qdr-bernoulli-small
Write out @eq:qdr-bernoulli-recurrence for $k = 1, 2, 3, 4$ in turn; each step has one new unknown.
:::

::: solution exr:qdr-bernoulli-small
1. $k = 1$: $1 + 2B_1 = 0$, so $B_1 = -\frac{1}{2}$. $k = 2$: $1 + 3B_1 + 3B_2 = 0$, so $B_2 = \frac{1}{6}$. $k = 3$: $1 + 4B_1 + 6B_2 + 4B_3 = 4B_3 = 0$, so $B_3 = 0$. $k = 4$: $1 + 5B_1 + 10B_2 + 10B_3 + 5B_4 = \frac{1}{6} + 5B_4 = 0$, so $B_4 = -\frac{1}{30}$.
2. $B_4(x) = x^{4} - 2x^{3} + x^{2} - \frac{1}{30}$, and $\int_0^1 B_4 = \frac{1}{5} - \frac{1}{2} + \frac{1}{3} - \frac{1}{30} = 0$.
3. With $B_5 = 0$, the case $k = 6$ is $1 - \frac{7}{2} + 21 \cdot \frac{1}{6} - 35 \cdot \frac{1}{30} + 7B_6 = -\frac{1}{6} + 7B_6 = 0$, so $B_6 = \frac{1}{42}$.
:::

::: hint exr:qdr-three-point-gauss
The weights at $\pm \sqrt{3/5}$ are equal by symmetry.
:::

::: solution exr:qdr-three-point-gauss
1. $5x^{3} - 3x = x(5x^{2} - 3)$, with the zeros $0$ and $\pm \sqrt{3/5}$.
2. Let $w_0$ be the weight at 0 and $w_1$ the other two. Then $w_0 + 2w_1 = 2$ and $2w_1 \cdot \frac{3}{5} = \frac{2}{3}$, so $w_1 = \frac{5}{9}$ and $w_0 = \frac{8}{9}$.
3. The rule gives $\frac{1}{9}(8 + 5e^{\sqrt{0.6}} + 5e^{-\sqrt{0.6}}) = 2.350337$, which is too small by $6.5 \cdot 10^{-5}$.
:::

::: hint exr:qdr-gauss-weights
For the node $1/\sqrt{3}$, $\ell(x) = (\sqrt{3} x + 1)/2$.
:::

::: solution exr:qdr-gauss-weights
1. $\int_{-1}^{1} \ell = 1$ and $\int_{-1}^{1} \ell^{2} = \frac{1}{4} \int (3x^{2} + 2\sqrt{3} x + 1) = \frac{1}{4}(2 + 2) = 1$.
2. $\ell_0(x) = \frac{x(x - 1)}{2}$. Then $\int_{-1}^{1} \ell_0 = \frac{1}{3}$, the weight, but $\int_{-1}^{1} \ell_0^{2} = \frac{1}{4} \int (x^{4} - 2x^{3} + x^{2}) = \frac{1}{4} \bigl( \frac{2}{5} + \frac{2}{3} \bigr) = \frac{4}{15}$. The polynomial $\ell_0^{2}$ has degree 4, and Simpson's rule is exact only up to degree 3, so the argument of @prop:qdr-gauss-weights-positive does not apply.
:::

::: hint exr:qdr-adaptive-hand
Use $\sqrt{0.25} = 0.5$, $\sqrt{0.125} = 0.353553$, $\sqrt{0.375} = 0.612372$, $\sqrt{0.625} = 0.790569$ and $\sqrt{0.875} = 0.935414$.
:::

::: solution exr:qdr-adaptive-hand
1. $S_1 = \frac{1}{6}(0 + 4 \cdot 0.707107 + 1) = 0.638071$. The halves give $0.225592$ and $0.430934$, so $S_2 = 0.656526$ and $\delta = 0.018455 > 15 \cdot 10^{-3}$. Split.
2. On $[0, \frac{1}{2}]$: $S_1 = 0.225592$, $S_2 = 0.232117$, $\delta = 0.006525 \le 15 \cdot 5 \cdot 10^{-4} = 0.0075$. Accept $0.232117 + 0.006525/15 = 0.232552$. On $[\frac{1}{2}, 1]$: $\delta = 2.8 \cdot 10^{-5}$, accept $0.430964$. The result is $0.663516$.
3. The error is $\frac{2}{3} - 0.663516 = 3.2 \cdot 10^{-3}$, three times the tolerance. Almost all of it comes from $[0, \frac{1}{2}]$, where the true error of $S_2$ is $3.6 \cdot 10^{-3}$ and the estimate $\delta/15$ is only $4.4 \cdot 10^{-4}$. The estimate assumes that halving the interval divides the error by 16. For $\sqrt{x}$ on $[0, h]$ the error of Simpson is a constant times $h^{3/2}$, so halving divides it only by $2^{3/2} \approx 2.8$.
:::

::: hint exr:qdr-midpoint-euler-maclaurin
The rule $T_{2n}$ uses the old nodes and the midpoints, with step $h/2$.
:::

::: solution exr:qdr-midpoint-euler-maclaurin
1. $T_{2n} = \frac{h}{2} \bigl( \frac{1}{2} f(a) + \sum_{k = 1}^{n - 1} f(a + kh) + \frac{1}{2} f(b) \bigr) + \frac{h}{2} \sum_{k = 0}^{n - 1} f(a + (k + \frac{1}{2})h) = \frac{1}{2}(T_n + M_n)$.
2. Write $\Delta_k = f^{(2k - 1)}(b) - f^{(2k - 1)}(a)$. By @thm:qdr-euler-maclaurin with the steps $h/2$ and $h$,
$$ M_n - I = 2(T_{2n} - I) - (T_n - I) = \sum_{k = 1}^{m} \frac{B_{2k}}{(2k)!} \bigl( 2 \cdot 2^{-2k} - 1 \bigr) h^{2k} \Delta_k + 2R_m(h/2) - R_m(h) . $$
The remainder is at most $C_m (b - a) \max \lvert f^{(2m)} \rvert \bigl( 2 \cdot 2^{-2m} h^{2m} + h^{2m} \bigr) \le 3 C_m (b - a) h^{2m} \max \lvert f^{(2m)} \rvert$.
3. For $k = 1$ the factor $2^{-1} - 1 = -\frac{1}{2}$ multiplies the trapezoidal coefficient $\frac{B_2}{2}$. So the leading error of $M_n$ is $-\frac{h^{2}}{24} \Delta_1$, minus half the leading error $\frac{h^{2}}{12} \Delta_1$ of $T_n$.
:::

::: hint exr:qdr-no-degree-2n
For part 2, multiply the node polynomial by a polynomial of degree less than $n$ and apply the rule.
:::

::: solution exr:qdr-no-degree-2n
1. Let $q(x) = \prod_j (x - x_j)^{2}$, of degree $2n$. The rule gives $0$, since $q$ vanishes at every node. But $q \ge 0$ and it is positive except at $n$ points, so $\int \omega q > 0$.
2. Let $r(x) = \prod_j (x - x_j)$ and let $p$ have degree less than $n$. Then $rp$ has degree at most $2n - 1$, so $\int \omega rp = \sum_j w_j r(x_j) p(x_j) = 0$. So $r$ is a monic polynomial of degree $n$ orthogonal to all polynomials of lower degree, and by the uniqueness of Chapter 4 it is $p_n$. The nodes are the zeros of $p_n$, and the rule is exact on each $\ell_j$, so $w_j = \int \omega \ell_j$: the rule is the Gauss rule.
:::

::: hint exr:qdr-golub-welsch-weights
A square matrix with $PP^{T} = I$ is invertible, with the inverse $P^{T}$.
:::

::: solution exr:qdr-golub-welsch-weights
1. For $k, l < n$, $\pi_k \pi_l$ has degree at most $2n - 2$, so the rule is exact: $\sum_j w_j \pi_k(x_j) \pi_l(x_j) = \int \omega \pi_k \pi_l = \delta_{kl}$. The left side is $(PP^{T})_{kl}$.
2. $P$ is $n \times n$ and $PP^{T} = I$, so $P^{T} = P^{-1}$ and $P^{T}P = I$. The diagonal entry $j$ of $P^{T}P$ is $w_j \sum_k \pi_k(x_j)^{2}$, so it is 1.
3. $\lVert \pi(x_j) \rVert^{2} = \sum_k \pi_k(x_j)^{2} = 1/w_j$, and $\pi_0 = (\int \omega)^{-1/2}$. So $v^{(j)}_1 = \pi_0 \sqrt{w_j}$ and $(v^{(j)}_1)^{2} = w_j/\int \omega$.
:::

::: hint exr:qdr-complex-step-error
The derivatives $f^{(k)}(x)$ are real, and $i^{2j + 1} = (-1)^{j} i$.
:::

::: solution exr:qdr-complex-step-error
1. For $0 < h < r$ the Taylor series $f(x + ih) = \sum_k f^{(k)}(x) (ih)^{k}/k!$ converges, and its coefficients are real. The imaginary part comes from the odd $k = 2j + 1$: $\operatorname{Im} f(x + ih) = \sum_{j \ge 0} (-1)^{j} f^{(2j + 1)}(x) h^{2j + 1}/(2j + 1)!$. Divide by $h$.
2. The error is $\sum_{j \ge 1} (-1)^{j} f^{(2j + 1)}(x) h^{2j}/(2j + 1)!$, and each term is at most $M h^{2j}/r^{2j + 1}$ in size. The geometric sum is $\frac{M}{r} \cdot \frac{h^{2}/r^{2}}{1 - h^{2}/r^{2}} = \frac{M h^{2}}{r^{3}(1 - h^{2}/r^{2})}$.
:::

::: hint exr:qdr-compute-gauss-cc
For part 2, use $\rho = \lvert z + \sqrt{z^{2} - 1} \rvert$ at $z = i/4$, with the root chosen to give $\rho > 1$.
:::

::: solution exr:qdr-compute-gauss-cc
1. For $n = 64$ the Gauss error is about $2 \cdot 10^{-14}$, at the rounding level, and the Clenshaw-Curtis error is $9.5 \cdot 10^{-13}$. For $n = 128$ both errors are at the rounding level, a few times $10^{-16}$ to $10^{-15}$.
2. $\sqrt{z^{2} - 1} = i\sqrt{17}/4$, so $\rho = \frac{1 + \sqrt{17}}{4} \approx 1.281$. Then $\rho^{-2n}$ is $0.019$, $3.6 \cdot 10^{-4}$ and $1.3 \cdot 10^{-7}$ for $n = 8, 16, 32$, close to the Gauss errors $2.3 \cdot 10^{-2}$, $4.4 \cdot 10^{-4}$ and $1.6 \cdot 10^{-7}$. Clenshaw-Curtis also follows $\rho^{-2n}$ here, far below $\rho^{-n} = 3.6 \cdot 10^{-4}$ at $n = 32$.
:::
