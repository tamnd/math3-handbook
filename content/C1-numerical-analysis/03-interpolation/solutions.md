---
title: Solutions
---

## Check yourself

::: answer chk:itp-problem
1. $\det V = (1 - 0)(3 - 0)(3 - 1) = 6$.
2. $\ell_1(x) = \frac{(x - 0)(x - 3)}{(1 - 0)(1 - 3)} = -\frac{1}{2} x (x - 3)$, which is $0$ at $0$ and $3$ and $1$ at $1$.
3. The polynomial $q$ itself is in $\mathcal{P}_n$ and takes the given values, and the interpolant is unique.
:::

::: answer chk:itp-barycentric
1. $\ell(x) = x^2 - 1$, $w_0 = -\frac{1}{2}$, $w_1 = \frac{1}{2}$. The denominator of the second form is $1/(x^2 - 1)$ and the numerator is $\bigl( f_1 (x + 1) - f_0 (x - 1) \bigr)/(2(x^2 - 1))$, so $p(x) = \frac{1}{2} \bigl( f_0 (1 - x) + f_1 (1 + x) \bigr)$, the line.
2. About $5n$ operations: $n + 1$ differences, $n + 1$ divisions and two sums. A new node $x_{n + 1}$ divides each old $w_j$ by $x_j - x_{n + 1}$ and needs one new weight, $O(n)$ operations.
3. The weights appear in the numerator and in the denominator, so a common factor cancels.
:::

::: answer chk:itp-newton
1. $f[1, 2] = -\frac{1}{2}$, $f[2, 4] = -\frac{1}{8}$, so $f[1, 2, 4] = (-\frac{1}{8} + \frac{1}{2})/3 = \frac{1}{8}$.
2. $f[0, 1] = 1$, $f[1, 2] = 3$, $f[0, 1, 2] = 1$, so $p(x) = 1 + x + x(x - 1) = 1 + x^2$.
3. It is $0$: the interpolant is $f$ itself, whose coefficient of $x^{n}$ is $0$.
:::

::: answer chk:itp-error
1. Here $\lvert \ell(x) \rvert = \lvert (x - x_0)(x - x_1) \rvert \le h^2/4$, so the error is at most $\lVert f'' \rVert_\infty h^2/8$.
2. With $n = 2$, $h = \pi/4$ and $\lVert \sin''' \rVert_\infty = 1$, the bound is $\frac{1}{3!} \cdot \frac{2! \, h^3}{4} = \frac{h^3}{12} \approx 0.040$.
3. For $f \in \mathcal{P}_{n + 1}$ with leading coefficient $c$, $f - p_n$ is in $\mathcal{P}_{n + 1}$, vanishes at the nodes and has leading coefficient $c$, so it equals $c \, \ell$. Since $f^{(n + 1)} = (n + 1)! \, c$, any $\xi$ works.
:::

::: answer chk:itp-runge
1. $\lambda_n(x) = \sum_j \lvert \ell_j(x) \rvert \ge \bigl\lvert \sum_j \ell_j(x) \bigr\rvert = 1$.
2. The points are $1, 0, -1$ and the weights are proportional to $\frac{1}{2}, -1, \frac{1}{2}$. So $p(x) = \Bigl( \frac{f_0}{2(x - 1)} - \frac{f_1}{x} + \frac{f_2}{2(x + 1)} \Bigr) \Big/ \Bigl( \frac{1}{2(x - 1)} - \frac{1}{x} + \frac{1}{2(x + 1)} \Bigr)$.
3. By the Go example $\Lambda_{40} \approx 3.31$, so the factor $1 + \Lambda_{40}$ is at most about $4.3$.
:::

::: answer chk:itp-hermite
1. By @eq:itp-hermite-error with $f^{(4)} = 24$, $x^4 - p(x) = x^2 (x - 1)^2$, so $p(x) = 2x^3 - x^2$.
2. The error at $\frac{1}{2}$ is $\frac{1}{16}$. The formula gives $\frac{24}{4!} \ell(\frac{1}{2})^2 = \frac{1}{16}$, the same value, since $f^{(4)}$ is constant.
3. There are $3(n + 1)$ conditions, and $p \in \mathcal{P}_{3n + 2}$.
:::

::: answer chk:itp-splines
1. The line $s(x) = x$. The right sides $6(d_i - d_{i - 1})$ are $0$, so all $M_i = 0$.
2. Yes. At $x = 1$ both pieces have the value $1$, the slope $3$ and the second derivative $6$.
3. The natural spline has $s''(a) = 0 \ne f''(a)$, so $s \ne f$.
:::

## Exercises

::: hint exr:itp-three-forms
The weights of the nodes $0, 1, 2, 3$ are $-\frac{1}{6}, \frac{1}{2}, -\frac{1}{2}, \frac{1}{6}$.
:::

::: solution exr:itp-three-forms
1. $a_0 = 1$, and the other rows give $a_1 + a_2 + a_3 = -1$, $2a_1 + 4a_2 + 8a_3 = 2$, $3a_1 + 9a_2 + 27a_3 = 3$. So $p(x) = 1 - 5x + 5x^2 - x^3$.
2. Lagrange: $p(x) = -\frac{1}{6}(x - 1)(x - 2)(x - 3) - \frac{3}{2} x (x - 1)(x - 3) + \frac{2}{3} x (x - 1)(x - 2)$, since $f_1 = 0$. Newton: the table has the first differences $-1, 3, 1$, then $2, -1$, then $-1$, so $p(x) = 1 - x + 2x(x - 1) - x(x - 1)(x - 2)$.
3. All three give $p(1.5) = 1.375$: for example $1 - 1.5 + 1.5 + 0.375$ in Newton's form.
:::

::: hint exr:itp-weights-three
$w_j = 1/\prod_{k \ne j} (x_j - x_k)$.
:::

::: solution exr:itp-weights-three
1. $w_0 = 1/((-1)(-3)) = \frac{1}{3}$, $w_1 = 1/((1)(-2)) = -\frac{1}{2}$, $w_2 = 1/((3)(2)) = \frac{1}{6}$.
2. At $x = 1$ the terms $w_j/(1 - x_j)$ are $\frac{1}{6}, -\frac{1}{2}, -\frac{1}{6}$. The numerator is $\frac{3}{6} - \frac{1}{2} - \frac{3}{6} = -\frac{1}{2}$ and the denominator is $-\frac{1}{2}$, so $p(1) = 1$.
3. $p(x) = 1 + bx + cx^2$ with $-b + c = 2$ and $2b + 4c = 2$ gives $p(x) = x^2 - x + 1$, and $p(1) = 1$.
:::

::: hint exr:itp-table-power
For part 3, show $f[j, \dots, j + k] = 2^{j}/k!$ by induction on $k$.
:::

::: solution exr:itp-table-power
1. The columns are $1, 2, 4, 8$; then $1, 2, 4$; then $\frac{1}{2}, 1$; then $\frac{1}{6}$.
2. $p(1.5) = 1 + 1.5 + \frac{1}{2} \cdot 1.5 \cdot 0.5 + \frac{1}{6} \cdot 1.5 \cdot 0.5 \cdot (-0.5) = 2.8125$, against $\sqrt{8} = 2.8284$.
3. For $k = 0$ it is $2^{j}$. By @eq:itp-divided-rec, $f[j, \dots, j + k] = \bigl( 2^{j + 1} - 2^{j} \bigr)/((k - 1)! \, k) = 2^{j}/k!$. Take $j = 0$.
:::

::: hint exr:itp-lebesgue-small
For three points, $\lambda_2$ is even, so look at $[0, 1]$, where only $\ell_0$ changes sign.
:::

::: solution exr:itp-lebesgue-small
1. $\ell_0 = (b - x)/(b - a)$ and $\ell_1 = (x - a)/(b - a)$ are nonnegative on $[a, b]$ with sum $1$.
2. $\ell_0 = \frac{1}{2} x (x - 1)$, $\ell_1 = 1 - x^2$, $\ell_2 = \frac{1}{2} x (x + 1)$. On $[0, 1]$, $\lambda_2(x) = \frac{1}{2} x(1 - x) + 1 - x^2 + \frac{1}{2} x (x + 1) = 1 + x - x^2$. By symmetry $\lambda_2(x) = 1 + \lvert x \rvert - x^2$, with the largest value $\frac{5}{4}$ at $x = \pm \frac{1}{2}$.
:::

::: hint exr:itp-vandermonde-columns
After the operations, column $j \ge 1$ of row $i$ holds $x_i^{j - 1}(x_i - x_0)$.
:::

::: solution exr:itp-vandermonde-columns
Going from right to left, column $j - 1$ is still unchanged when column $j$ uses it, and the operations do not change the determinant. Row $0$ becomes $(1, 0, \dots, 0)$, so the determinant equals that of the rows $i = 1, \dots, n$ with the entries $x_i^{j - 1}(x_i - x_0)$, $j = 1, \dots, n$. Take the factor $x_i - x_0$ out of each row. What remains is the Vandermonde determinant of $x_1, \dots, x_n$, so $\det V = \prod_{i \ge 1} (x_i - x_0) \det V(x_1, \dots, x_n)$, and induction gives the product formula.
:::

::: hint exr:itp-sin-five
$\lvert \sin^{(5)} \rvert = \lvert \cos \rvert \le 1$. Compare $n! / 4 = 6$ with the largest value of $\lvert t (t - 1)(t - 2)(t - 3)(t - 4) \rvert$ on $[0, 4]$.
:::

::: solution exr:itp-sin-five
1. With $n = 4$ and $h = \pi/8$, the bound is $\frac{1}{5!} \cdot \frac{4! \, h^5}{4} = \frac{h^5}{20} \approx 4.7 \cdot 10^{-4}$.
2. The largest value of $\lvert t (t - 1) \cdots (t - 4) \rvert$ on $[0, 4]$ is about $3.63$, not $6$, so the true size of $\lvert \ell \rvert$ gives $3.63 h^5/120 \approx 2.8 \cdot 10^{-4}$. The rest of the gap comes from $\lvert \cos \xi \rvert < 1$.
:::

::: hint exr:itp-powers
The interpolant of a polynomial of degree at most $n$ is the polynomial itself.
:::

::: solution exr:itp-powers
1. The interpolant of $x^{m}$, $m \le n$, is $x^{m}$, and its coefficient of $x^{n}$ is $1$ for $m = n$ and $0$ for $m < n$.
2. Since $\ell(x) = x^{n + 1} - (x_0 + \dots + x_n) x^{n} + \dots$, the polynomial $q = x^{n + 1} - \ell$ is in $\mathcal{P}_n$ with $q(x_i) = x_i^{n + 1}$. So $q$ is the interpolant, and its coefficient of $x^{n}$ is $x_0 + \dots + x_n$.
:::

::: hint exr:itp-cheb-first
$T_{n + 1}$ has leading coefficient $2^{n}$, and $T_{n + 1}'(\cos \theta) = (n + 1) \sin((n + 1)\theta)/\sin \theta$.
:::

::: solution exr:itp-cheb-first
1. $T_{n + 1}(\cos \theta) = \cos (n + 1) \theta$ vanishes at the $n + 1$ distinct points $x_j$, and its leading coefficient is $2^{n}$, so $\ell = 2^{-n} T_{n + 1}$, and $\lvert T_{n + 1} \rvert \le 1$ on $[-1, 1]$.
2. $\ell'(x_j) = 2^{-n} (n + 1) \sin((n + 1)\theta_j)/\sin \theta_j$ and $\sin((2j + 1)\pi/2) = (-1)^{j}$. So $w_j = 1/\ell'(x_j) = \frac{2^{n}}{n + 1} (-1)^{j} \sin \theta_j$.
:::

::: hint exr:itp-spline-three
By symmetry $s(x) = s(2 - x)$; the one unknown is $M_1$.
:::

::: solution exr:itp-spline-three
1. Here $h = 1$, $d_0 = 1$, $d_1 = -1$, and @eq:itp-spline-system reads $4 M_1 = -12$, so $M_1 = -3$. By @eq:itp-spline-piece, $s(x) = \frac{1}{2}(3x - x^3)$ on $[0, 1]$ and $s(x) = s(2 - x)$ on $[1, 2]$.
2. $s'' = -3x$ on $[0, 1]$, so $\int_0^2 s''^2 = 2 \int_0^1 9 x^2 \, dx = 6$. The quadratic is $2x - x^2$ with second derivative $-2$, and $\int_0^2 4 \, dx = 8 > 6$.
:::

::: hint exr:itp-hermite-recip
The table on $0, 0, 1, 1$ starts with $f[0, 0] = -1$, $f[0, 1] = -\frac{1}{2}$, $f[1, 1] = -\frac{1}{4}$.
:::

::: solution exr:itp-hermite-recip
1. The next column is $\frac{1}{2}, \frac{1}{4}$ and the last entry is $-\frac{1}{4}$, so $p(x) = 1 - x + \frac{1}{2} x^2 - \frac{1}{4} x^2 (x - 1)$.
2. $p(\frac{1}{2}) = \frac{21}{32}$ and $f(\frac{1}{2}) = \frac{2}{3}$, so the error is $\frac{1}{96}$. With $f^{(4)}(x) = 24 (1 + x)^{-5}$ and $\ell(\frac{1}{2})^2 = \frac{1}{16}$, @eq:itp-hermite-error gives $(1 + \xi)^{-5}/16$, which lies between $\frac{1}{512}$ and $\frac{1}{16}$.
3. $(1 + \xi)^{-5} = \frac{1}{6}$, so $\xi = 6^{1/5} - 1 \approx 0.431$.
:::

::: hint exr:itp-abs-rate
For even $n$ the point $0$ is a node, so sample densely in the two gaps next to $0$. Fit a line to $\log$ error against $\log n$.
:::

::: solution exr:itp-abs-rate
1. The products $n \lVert f - p_n \rVert_\infty$ are $0.59688$, $0.59692$, $0.59693$ for $n = 100, 200, 500$ and $0.59693$ for $n = 1000$. So $\alpha = 1$ and $C \approx 0.597$.
2. The error is largest in the gaps next to $0$, at about $0.4$ of the gap. Away from $0$ the function is analytic, and the error there is much smaller. The kink at $0$ limits the rate to $1/n$.
:::

::: hint exr:itp-holladay-clamped
Follow the proof of @thm:itp-holladay. Which factor of the boundary term vanishes now?
:::

::: solution exr:itp-holladay-clamped
Put $e = g - s$. As in the proof of @thm:itp-holladay it is enough that $\int_a^b s'' e'' = 0$. Integration by parts gives $\bigl[ s'' e' \bigr]_a^b - \sum_i c_i \bigl( e(x_{i + 1}) - e(x_i) \bigr)$. Now $e'(a) = e'(b) = 0$ because $g$ and $s$ have the same end slopes, and $e(x_i) = 0$. Equality forces $e'' = 0$, so $e$ is linear and vanishes at the knots; hence $e = 0$.
:::

::: hint exr:itp-lebesgue-lower
Take $h = 1$. Then $\lvert \ell'(x_j) \rvert = j! \, (n - j)!$, and $\lvert \ell(\frac{1}{2}) \rvert = (2n)!/(2 \cdot 4^{n} \, n!)$.
:::

::: solution exr:itp-lebesgue-lower
The constant $\Lambda_n$ does not change under $x \mapsto a + hx$, so take $h = 1$. First $\lvert \ell(\frac{1}{2}) \rvert = \frac{1}{2} \prod_{k = 1}^{n} \frac{2k - 1}{2} = (2n)!/(2 \cdot 4^{n} \, n!)$. By @eq:itp-lj-from-ell, $\lvert \ell_j(\frac{1}{2}) \rvert = \lvert \ell(\frac{1}{2}) \rvert / (\lvert \frac{1}{2} - j \rvert \, j! \, (n - j)!)$, and $\lvert \frac{1}{2} - j \rvert \le n$. Summing with $\sum_j \frac{1}{j! (n - j)!} = \frac{2^{n}}{n!}$ gives
$$ \Lambda_n \ge \lambda_n(\tfrac{1}{2}) \ge \binom{2n}{n} \frac{2^{n}}{2n \cdot 4^{n}} \ge \frac{2^{n}}{2n (2n + 1)} \ge \frac{2^{n}}{8 n^2} . $$
:::

::: hint exr:itp-derivative-node
Write $f(x) - p_n(x) = f[x_0, \dots, x_n, x] \, \ell(x)$ for $x$ not a node, divide by $x - x_k$ and let $x \to x_k$.
:::

::: solution exr:itp-derivative-node
Since $f(x_k) = p_n(x_k)$, $f'(x_k) - p_n'(x_k) = \lim_{x \to x_k} (f(x) - p_n(x))/(x - x_k)$. By the proof of @thm:itp-error, $f(x) - p_n(x) = g(x) \, \ell(x)$ with $g(x) = f^{(n + 1)}(\xi_x)/(n + 1)!$ for some $\xi_x \in [a, b]$. Also $\ell(x)/(x - x_k) \to \ell'(x_k) \ne 0$. So $g(x)$ has a limit $L$, and $L$ lies between the least and the largest value of $f^{(n + 1)}/(n + 1)!$ on $[a, b]$. By the intermediate value theorem $L = f^{(n + 1)}(\xi)/(n + 1)!$ for some $\xi \in [a, b]$.
:::

::: hint exr:itp-clamped-system
The end rows have $2h_0 > h_0$ and $2h_{n - 1} > h_{n - 1}$. For part 2, use uniqueness.
:::

::: solution exr:itp-clamped-system
1. In the first row the diagonal entry $2h_0$ exceeds $h_0$, in the last row $2h_{n - 1}$ exceeds $h_{n - 1}$, and the interior rows are those of @prop:itp-spline-system. The argument with the largest $\lvert M_i \rvert$ of that proof shows that the matrix is nonsingular, so the $M_i$ and the spline exist and are unique.
2. A cubic $f$ is in $C^2$, is a cubic on each piece, takes the values $y_i$ and has the end slopes $\alpha, \beta$. So it is a clamped spline for the data, and by part 1 it is $s$.
:::
