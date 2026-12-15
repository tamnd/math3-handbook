---
title: Solutions
---

## Check yourself

::: answer chk:num-floating
1. $10^6$ lies in $[2^{19}, 2^{20})$, so the spacing is $2^{19 - 52} = 2^{-33} \approx 1.16 \cdot 10^{-10}$. $10^{-3}$ lies in $[2^{-10}, 2^{-9})$, since $2^{-10} \approx 9.77 \cdot 10^{-4}$, so the spacing is $2^{-62} \approx 2.17 \cdot 10^{-19}$.
2. Yes: $1 + 2^{-52} = (2^{52} + 1) \cdot 2^{-52}$. The number $1 + 3 \cdot 2^{-54} = 1 + 0.75 \cdot 2^{-52}$ lies between the neighbours $1$ and $1 + 2^{-52}$, closer to the second, so $\operatorname{fl}(1 + 3 \cdot 2^{-54}) = 1 + 2^{-52}$.
3. $2u/h = 2 \cdot 1.11 \cdot 10^{-16}/10^{-12} \approx 2.2 \cdot 10^{-4}$, close to the observed $2.7 \cdot 10^{-4}$.
:::

::: answer chk:num-bisection
1. We need $1/2^{n+1} < 10^{-9}$, that is $2^{n+1} > 10^9$. Since $2^{29} \approx 5.4 \cdot 10^8$ and $2^{30} \approx 1.07 \cdot 10^9$, the answer is $n = 29$.
2. $\lvert e_1 \rvert \le 10 \cdot 10^{-4} = 10^{-3}$, $\lvert e_2 \rvert \le 10^{-5}$ and $\lvert e_3 \rvert \le 10^{-9}$.
3. $e_{n+1}/e_n = 3^{-(2n + 1)} \to 0$, so the convergence is linear with every rate $C > 0$. It is not quadratic: $e_{n+1}/e_n^2 = 3^{n^2 - 2n - 1} \to \infty$.
:::

::: answer chk:num-fixed-point
1. $\cos$ decreases on $[0, 1]$, and $\cos 1 \approx 0.540$, so it maps $[0, 1]$ into $[0.540, 1]$. Its derivative has $\lvert -\sin x \rvert \le \sin 1 \approx 0.842$, so @prop:num-derivative-contraction gives $L = 0.85$.
2. We need $0.9^n/0.1 \le 10^{-6}$, that is $n \ge 7/\log_{10}(1/0.9) \approx 152.98$, so $n = 153$.
3. $x^2 = x$ gives $0$ and $1$. Since $g'(0) = 0$, the point 0 attracts; since $g'(1) = 2$, the point 1 repels.
:::

::: answer chk:num-newton
1. $x_{n+1} = x_n - (x_n^2 - 5)/(2 x_n) = (x_n + 5/x_n)/2$. So $x_1 = \tfrac94$ and $x_2 = \tfrac{161}{72}$.
2. $K \lvert e_3 \rvert \le (K \lvert e_0 \rvert)^8 = 0.2^8$, so $\lvert e_3 \rvert \le 0.2^8/2 \approx 1.3 \cdot 10^{-6}$.
3. $x_1 = 1 - 2/2 = 0$, and $f'(0) = 0$, so the next step is not defined. There is no real root to find.
:::

::: answer chk:num-quadrature
1. With $h = 1$, $T_2 = 0/2 + 1 + 8/2 = 5$ and $S_2 = \tfrac13 (0 + 4 + 8) = 4$. Simpson's rule is exact, since it is exact for cubics.
2. We need $h^2 \cdot 2/12 \le 10^{-4}$, that is $n \ge \sqrt{1/(6 \cdot 10^{-4})} \approx 40.8$, so $n = 41$.
3. No. $\sin'' = -\sin \le 0$ on $[0, \pi]$, so each $\int w f''$ in @lem:num-trapezoid-panel is at least 0, and $T_n(f) \le \int_0^\pi \sin$.
:::

::: answer chk:num-richardson
1. $(4 \cdot \tfrac{17}{24} - \tfrac34)/3 = \tfrac{25}{36} = S_2$.
2. With $p = 1$, @eq:num-richardson gives $2 A(h/2) - A(h)$.
3. $h = \tfrac12$, so $T_2 - h^2/16 = \tfrac{17}{24} - \tfrac1{64} = \tfrac{133}{192} \approx 0.692708$, with the error $-4.4 \cdot 10^{-4}$, against $1.5 \cdot 10^{-2}$ for $T_2$.
:::

## Exercises

::: solution exr:num-float-facts
1. $[1024, 2048) = [2^{10}, 2^{11})$, so the spacing is $2^{10 - 52} = 2^{-42} \approx 2.3 \cdot 10^{-13}$.
2. $0.375 = 3 \cdot 2^{-3}$ is one, with $m = 3 \cdot 2^{51}$ and $e = -54$. The number $0.2$ is not, since its binary expansion does not end. $10^{20} = 5^{20} \cdot 2^{20}$, and $5^{20} \approx 9.5 \cdot 10^{13}$ lies between $2^{46}$ and $2^{47}$, so $m = 5^{20} \cdot 2^6$ and $e = 14$ work: it is one. $2^{-1050}$ is not, since the smallest positive number of the definition is $2^{-1022}$; the format stores it as one of the smaller numbers with fewer digits.
:::

::: solution exr:num-contraction-check
1. $g'(x) = \tfrac12 - 1/x^2$ lies in $[-\tfrac12, \tfrac14]$ on $I$. The minimum of $g$ is $g(\sqrt 2) = \sqrt 2$ and the maximum is $g(1) = g(2) = \tfrac32$, so $g(I) \subseteq I$. A contraction with $L = \tfrac12$; the fixed point is $\sqrt 2$. This is Heron's iteration.
2. $g$ maps $I$ into $[0, \tfrac19]$, and $\lvert g' \rvert = 2x \le \tfrac23$. A contraction with $L = \tfrac23$ and the fixed point 0.
3. $g$ decreases, with $g(\tfrac32) = \tfrac53$ and $g(2) = \tfrac32$, so $g(I) \subseteq I$, and $\lvert g'(x) \rvert = 1/x^2 \le \tfrac49$. A contraction with $L = \tfrac49$; the fixed point is $(1 + \sqrt 5)/2 \approx 1.618$.
4. Not a contraction. $g$ maps $I$ into $[-\tfrac38, \tfrac38]$, but for $y = 0$ and $x = 1/n$, $\lvert g(x) - g(0) \rvert / \lvert x \rvert = 1 - 1/n^2$, which exceeds every $L < 1$ for large $n$.
:::

::: solution exr:num-trapezoid-hand
1. $T_2 = \tfrac{31}{40} = 0.775$, $T_4 = \tfrac{5323}{6800} \approx 0.782794$ and $S_4 = \tfrac{8011}{10200} \approx 0.785392$.
2. The errors are $-1.04 \cdot 10^{-2}$, $-2.60 \cdot 10^{-3}$ and $-6.0 \cdot 10^{-6}$. The bounds are $h^2/6 = \tfrac1{24} \approx 4.2 \cdot 10^{-2}$ for $T_2$, $\tfrac1{96} \approx 1.0 \cdot 10^{-2}$ for $T_4$, and $24 h^4/180 \approx 5.2 \cdot 10^{-4}$ for $S_4$.
:::

::: solution exr:num-panels
For $1/x$ on $[1, 3]$, $M_2 = 2$ and $M_4 = 24$. The trapezoidal bound is $2 h^2 \cdot 2/12 = h^2/3$, and $h^2/3 \le 10^{-8}$ with $h = 2/n$ asks for $n^2 \ge 4/(3 \cdot 10^{-8})$, that is $n \ge 11548$. The Simpson bound is $2 h^4 \cdot 24/180 = 4h^4/15$, which asks for $h \le 0.013916$, that is $n \ge 144$.
:::

::: solution exr:num-heron-newton
1. $f'(x) = -1/x^2$, so $x - (1/x - a)/(-1/x^2) = x + x - a x^2 = x(2 - ax)$.
2. $1 - a x (2 - a x) = 1 - 2ax + a^2 x^2 = (1 - ax)^2$. So $r_n = 1 - a x_n$ satisfies $r_n = r_0^{2^n}$, which tends to 0 if and only if $\lvert r_0 \rvert < 1$, that is $0 < x_0 < 2/a$. Since $e_n = -r_n/a$, $e_{n+1} = -a e_n^2$.
:::

::: solution exr:num-exactness
1. The substitution $t \mapsto t - c$ keeps the degree, so take $c = 0$. For $1$: $\int_{-h}^h 1 = 2h = \tfrac{h}{3}(1 + 4 + 1)$. For $t$: both sides are 0. For $t^2$: $\int_{-h}^h t^2 = \tfrac{2h^3}{3} = \tfrac{h}{3}(h^2 + 0 + h^2)$. Both sides are linear in the function, so the formula holds for all $q = \alpha + \beta t + \gamma t^2$.
2. For $t^3$ both sides are 0, since $t^3$ is odd. For $t^4$ the left side is $\tfrac{2h^5}{5}$ and the right side is $\tfrac{2h^5}{3}$.
:::

::: solution exr:num-cube-root
1. $x - (x^3 - 2)/(3x^2) = (2x^3 + 2)/(3x^2) = \tfrac13 (2x + 2/x^2)$.
2. $x_1 = \tfrac43$, $x_2 = \tfrac{91}{72}$, $x_3 = \tfrac{1126819}{894348}$, with the errors $7.3 \cdot 10^{-2}$, $4.0 \cdot 10^{-3}$ and $1.2 \cdot 10^{-5}$. The next iterate has the error $1.2 \cdot 10^{-10}$.
3. On $(0, \infty)$, $f'(x) = 3x^2 > 0$ and $f''(x) = 6x > 0$. For $x_0 \ge \sqrt[3]{2}$, @prop:num-newton-convex on $[\sqrt[3]{2}, x_0]$ gives convergence. For $0 < x_0 < \sqrt[3]{2}$, the inequality of the arithmetic and geometric means gives $x_1 = \tfrac13 (x_0 + x_0 + 2/x_0^2) \ge \sqrt[3]{x_0 \cdot x_0 \cdot 2/x_0^2} = \sqrt[3]{2}$, and the first case applies from $x_1$ on.
:::

::: solution exr:num-richardson-difference
1. Taylor's theorem with the remainder of order 5 gives $f(x \pm h) = f \pm h f' + \tfrac{h^2}{2} f'' \pm \tfrac{h^3}{6} f''' + \tfrac{h^4}{24} f^{(4)} \pm \tfrac{h^5}{120} f^{(5)}(\xi_\pm)$, with the derivatives at $x$. In the difference the even terms cancel, and $D(h) = f'(x) + \tfrac{h^2}{6} f'''(x) + \tfrac{h^4}{240} (f^{(5)}(\xi_+) + f^{(5)}(\xi_-))$.
2. $D(0.1) = -1.0101010$, $D(0.05) = -1.0025063$, and $(4 D(0.05) - D(0.1))/3 = -0.9999747$. The errors are $1.0 \cdot 10^{-2}$, $2.5 \cdot 10^{-3}$ and $2.5 \cdot 10^{-5}$.
:::

::: solution exr:num-compute
1. The iterates are $2.1$, $2.094568121104185$, $2.094551481698199$, $2.0945514815423265$, and the fifth step changes nothing: four steps give all digits. Bisection on $[2, 3]$ needs 51 steps until the ends are neighbours.
2. $T_n$ has the error $-1/(6n^2)$ to many digits, so it needs about 41000 panels. $S_n$ needs $n = 28$, with the error $-8.2 \cdot 10^{-11}$. Its errors fall by a factor of 64 for each doubling of $n$, because $f'''(0) = f'''(1) = 0$ makes the $h^4$ term of the trapezoidal error 0. Romberg's method reaches the goal in row 5, from 33 values of $f$; the entry $R(5, 3)$ has the error $2.4 \cdot 10^{-13}$.
:::

::: solution exr:num-simpson-sharp
With $h = 1$, $S_2 = \tfrac13 (1 + 0 + 1) = \tfrac23$ and $\int_{-1}^1 x^4\,dx = \tfrac25$, so the error is $\tfrac4{15}$. The bound is $(b - a) h^4 M_4/180 = 2 \cdot 24/180 = \tfrac4{15}$.
:::

::: hint exr:num-double-root
For part 1, compute $N(x) = x - f(x)/f'(x)$ with $f' = (x - p)(2q + (x - p) q')$, and find $(N(x) - p)/(x - p)$. For part 2, do the same with the factor 2. For part 3, $f$ has no change of sign near $p$, and $\lvert f(x) \rvert \le \eta$ holds for all $x$ with $(x - p)^2 \lvert q(x) \rvert \le \eta$, an interval of half-width about $\sqrt{\eta/\lvert q(p) \rvert}$.
:::

::: hint exr:num-midpoint
On one panel $[c, d]$ with midpoint $\bar t$, use the weight $v(t) = (t - c)^2/2$ on $[c, \bar t]$ and $(t - d)^2/2$ on $[\bar t, d]$, and integrate by parts twice as in @lem:num-trapezoid-panel. For part 3, write both sides with the values at the nodes and the midpoints.
:::

::: hint exr:num-secant
For part 2, write the step as $x_{n+1} - p = (x_n - p)(x_{n-1} - p) \cdot \dfrac{f[x_{n-1}, x_n, p]}{f[x_{n-1}, x_n]}$ with the divided differences $f[x, y] = (f(y) - f(x))/(y - x)$ and $f[x, y, z] = (f[y, z] - f[x, y])/(z - x)$, and use @thm:mean-value twice. For part 3, try $d_n = \alpha^n$.
:::

::: hint exr:num-kantorovich
For part 1, $\phi$ is a convex quadratic with $\phi(0) = \eta > 0$ and a root, since $\kappa \le \tfrac12$; apply @prop:num-newton-convex to $\psi(s) = \phi(-s)$ on $[-t^*, 0]$ from $s_0 = 0$; Newton's method for $\psi$ gives the iterates $-t_n$. For part 2, $f(x_{n+1}) = f(x_{n+1}) - f(x_n) - f'(x_n)(x_{n+1} - x_n)$, and $\lvert f'(x_{n+1}) \rvert \ge (1 - \beta\gamma t_{n+1})/\beta$.
:::
