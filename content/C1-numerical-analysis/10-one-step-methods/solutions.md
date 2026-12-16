---
title: Solutions
---

## Check yourself

::: answer chk:osm-ivp
1. With $y_1 = u$, $y_2 = u'$, $y_3 = u''$: $y_1' = y_2$, $y_2' = y_3$, $y_3' = -y_1 y_3$, and $y(0) = (0, 0, 1)$.
2. $f(y) = (y_2, -\sin y_1)$, and $\lvert \sin y_1 - \sin z_1 \rvert \le \lvert y_1 - z_1 \rvert$, so $\lvert f(y) - f(z) \rvert_\infty \le \lvert y - z \rvert_\infty$, and $L = 1$.
3. By @eq:osm-growth at most $e^{10} \cdot 10^{-8} \approx 2.2 \cdot 10^{-4}$.
:::

::: answer chk:osm-one-step
1. $\Phi(t, y; h) = f(t + \frac{1}{2} h, y + \frac{1}{2} h f(t, y))$ tends to $f(t, y)$ as $h \to 0$, because $f$ is continuous.
2. The error is about $C h^{3}$, so it falls by the factor 8 to about $1.25 \cdot 10^{-5}$.
3. By @lem:osm-discrete-gronwall with $h \Lambda = 0.01$: $a_{100} \le 10^{-6} (e - 1)/0.01 \approx 1.7 \cdot 10^{-4}$.
:::

::: answer chk:osm-taylor
1. $f^{[1]} = f_t + f_y f = 1 - (t - y) = 1 + y - t$, so $y_{n + 1} = y_n + h (t_n - y_n) + \frac{1}{2} h^{2} (1 + y_n - t_n)$.
2. For $f = y$ every $f^{[k]}$ equals $y$, so $\Phi = (1 + \frac{1}{2} h + \dots + h^{p - 1}/p!) \, y$, and $y_{n + 1} = y_n + h \Phi$ gives the claim.
3. $3 a_3 = 2 a_0 a_2 + a_1^{2} = 2 a_0^{4} + a_0^{4}$, so $a_3 = a_0^{4}$, and $f^{[2]}/3! = 6 y^{4}/6 = y^{4}$.
:::

::: answer chk:osm-runge-kutta
1. $c = (0, \frac{1}{2})$, $a_{21} = \frac{1}{2}$, $b = (0, 1)$: $\sum b_i = 1$ and $\sum b_i c_i = \frac{1}{2}$.
2. No. It is Euler's method, since $k_2$ gets the weight 0, and $\sum b_i c_i = 0 \ne \frac{1}{2}$.
3. $\log_2 (4.1 \cdot 10^{-6} / 2.6 \cdot 10^{-7}) = \log_2 15.8 \approx 3.98$, so order 4.
:::

::: answer chk:osm-step-control
1. By @eq:osm-half-steps with $p = 4$: about $3 \cdot 10^{-8} / 15 = 2 \cdot 10^{-9}$.
2. It is rejected, since $\mathrm{err} > 1$. Then $0.9 \cdot 32^{-1/5} = 0.9 \cdot 0.5 = 0.45$, which lies between $0.2$ and $5$, so $h_{\mathrm{new}} = 0.45 h$.
3. The last stage value is the new $y_{n + 1}$, so $k_7$ is the $k_1$ of the next step, and an accepted step needs only 6 new evaluations.
:::

::: answer chk:osm-implicit
1. Implicit Euler: $y_1 = 1 - 0.5 y_1$, so $y_1 = \frac{2}{3} = 0.667$. Trapezoid: $y_1 = 1 - 0.25 (1 + y_1)$, so $y_1 = 0.75/1.25 = 0.6$. The solution has $e^{-0.5} = 0.607$, so the errors are $0.060$ and $0.0065$.
2. The iteration $z \mapsto y_n - 1000 h z$ converges if and only if $1000 h < 1$, that is $h < 10^{-3}$.
3. $G(z) = (I - hA) z - y_n$ is affine. Newton's method replaces $G$ by its linearization, which here is $G$ itself, so $z^{(1)} = (I - hA)^{-1} y_n$ is the exact solution.
:::

::: answer chk:osm-long-time
1. $(1 + 10^{-4})^{1000} = e^{0.09995} \approx 1.105$, an increase of about $10.5$ percent.
2. $R(z) = 1/(1 - z)$ and $\lvert R(-ih) \rvert = 1/\sqrt{1 + h^{2}} < 1$, so the energy decays.
3. $p_1 = -h$ and $q_1 = 1 - h^{2}$, so $p_1^{2} + q_1^{2} = 1 - h^{2} + h^{4} \ne 1$ for $0 < h < 1$.
:::

## Exercises

::: solution exr:osm-by-hand
1. $y_1 = 1 + 0.5 (0 - 1) = 0.5$ and $y_2 = 0.5 + 0.5 (0.5 - 0.5) = 0.5$. The solution has $y(1) = 2/e = 0.7358$, so the error is $0.236$.
2. $k_1 = f(0, 1) = -1$, $k_2 = f(0.5, 0.5) = 0$, $k_3 = f(0.5, 1) = -0.5$ and $k_4 = f(1, 0.5) = 0.5$. So $y_1 = 1 + (-1 + 0 - 1 + 0.5)/6 = 0.75$, with the error $0.0142$, about 17 times smaller than Euler's, for twice the number of evaluations.
:::

::: solution exr:osm-heun-tableau
1. $c = (0, 1)$, $a_{21} = 1$, $b = (\frac{1}{2}, \frac{1}{2})$. Then $\sum b_i = 1$ and $\sum b_i c_i = \frac{1}{2}$. The condition $\sum b_i c_i^{2} = \frac{1}{3}$ fails, since the sum is $\frac{1}{2}$; also $\sum b_i a_{ij} c_j = 0 \ne \frac{1}{6}$.
2. Let $k_2(y) = f(t + h, y + h f(t, y))$. Then $\lvert k_2(y) - k_2(z) \rvert \le L (\lvert y - z \rvert + h L \lvert y - z \rvert)$. So $\lvert \Phi(y) - \Phi(z) \rvert \le \frac{1}{2} (L + L + h L^{2}) \lvert y - z \rvert = L (1 + \frac{1}{2} h L) \lvert y - z \rvert$.
:::

::: solution exr:osm-midpoint-lte
1. One step gives $y_{n + 1} = (1 + h\lambda + \frac{1}{2} h^{2} \lambda^{2}) \, y_n$, so $\tau_{n + 1} = (e^{h\lambda} - 1 - h\lambda - \frac{1}{2} h^{2} \lambda^{2}) \, y(t_n) = (\frac{1}{6} h^{3} \lambda^{3} + O(h^{4})) \, y(t_n)$.
2. The step adds $h \cdot 3 (\frac{1}{2} h)^{2} = \frac{3}{4} h^{3}$, and the solution adds $h^{3}$, so $\tau_{n + 1} = \frac{1}{4} h^{3}$.

Both errors are $O(h^{3})$ and not $O(h^{4})$, as order exactly 2 requires.
:::

::: solution exr:osm-pendulum-system
With $y_1 = u$ and $y_2 = u'$: $y_1' = y_2$, $y_2' = -\sin y_1$, $y(0) = (1, 0)$. The Lipschitz constant is that of check 2 of @sec:osm-ivp. Along a solution, $E' = y_2 y_2' + \sin y_1 \, y_1' = -y_2 \sin y_1 + y_2 \sin y_1 = 0$.
:::

::: solution exr:osm-two-stage-order
$\sum b_i = 1$ and $\sum b_i c_i = \frac{3}{4} \cdot \frac{2}{3} = \frac{1}{2}$, so the order is at least 2. Of the conditions of order 3, $\sum b_i c_i^{2} = \frac{3}{4} \cdot \frac{4}{9} = \frac{1}{3}$ holds, but $\sum b_i a_{ij} c_j = b_2 a_{21} c_1 = 0$ fails. So the order is 2. On $y' = y$, $k_1 = y_n$, $k_2 = (1 + \frac{2}{3} h) y_n$ and $y_{n + 1} = (1 + h + \frac{1}{2} h^{2}) y_n$, which misses the term $\frac{1}{6} h^{3}$ of $e^{h}$.
:::

::: solution exr:osm-two-stage-family
With $c_2 = a_{21} = \alpha$, the conditions are $b_1 + b_2 = 1$ and $b_2 \alpha = \frac{1}{2}$. So $\alpha \ne 0$, $b_2 = 1/(2\alpha)$ and $b_1 = 1 - 1/(2\alpha)$. For $\alpha = 1$ we get Heun's method, and for $\alpha = \frac{1}{2}$ the midpoint method. No member has order 3, because $\sum b_i a_{ij} c_j = b_2 a_{21} c_1 = 0$ since $c_1 = 0$.
:::

::: solution exr:osm-taylor-two
1. $f^{[1]} = f_t + f_y f = 1 + 2 y (t + y^{2})$, so $y_{n + 1} = y_n + h (t_n + y_n^{2}) + \frac{1}{2} h^{2} \big( 1 + 2 y_n (t_n + y_n^{2}) \big)$.
2. From $(0, 0)$: $y_1 = 0 + 0 + 0.005 \cdot 1 = 0.005$.
3. $y(0.1) = 0.005 + 5 \cdot 10^{-7} + \dots$, so the local error is about $5 \cdot 10^{-7}$, far less than $h^{3} = 10^{-3}$. The bound has the factor $y'''(\xi)/6$, and here $y''' = 2 y'^{2} + 2 y y''$ is $0$ at $t = 0$ and small on $[0, 0.1]$.
:::

::: solution exr:osm-implicit-newton
1. $z = 1 - 0.1 z^{2}$, so $0.1 z^{2} + z - 1 = 0$ and $z = (\sqrt{1.4} - 1)/0.2 = 0.9160798$.
2. With $G(z) = z - 1 + 0.1 z^{2}$ and $G'(z) = 1 + 0.2 z$: $z^{(1)} = 1 - 0.1/1.2 = 0.9166667$, and $G(z^{(1)}) = 6.94 \cdot 10^{-4}$, so $z^{(2)} = 0.9166667 - 6.94 \cdot 10^{-4}/1.18333 = 0.9160798$. The error falls from $5.9 \cdot 10^{-4}$ to below $10^{-7}$, a quadratic rate. The solution has $y(0.1) = 0.9090909$, so the local error of the method, $7.0 \cdot 10^{-3}$, is far larger than the error of the Newton iterate.
3. $\Phi(y) = f(t + h, y + h \Phi(y))$, so $\lvert \Phi(y) - \Phi(z) \rvert \le L \lvert y - z \rvert + h L \lvert \Phi(y) - \Phi(z) \rvert$, and $\lvert \Phi(y) - \Phi(z) \rvert \le L \lvert y - z \rvert / (1 - hL)$.
:::

::: solution exr:osm-discrete-gronwall
By induction. For $n = 0$ the claim is $a_0 \le a_0$. If it holds for $n$, then with $1 + h_n \Lambda \le e^{h_n \Lambda}$
$$ a_{n + 1} \le e^{h_n \Lambda} e^{\Lambda (t_n - t_0)} \Big( a_0 + \sum_{j < n} \delta_j \Big) + \delta_n \le e^{\Lambda (t_{n + 1} - t_0)} \Big( a_0 + \sum_{j \le n} \delta_j \Big) , $$
since $e^{\Lambda (t_{n + 1} - t_0)} \ge 1$. For a fixed step and $\delta_j = C h^{p + 1}$ the sum is $n C h^{p + 1} = (t_n - t_0) C h^{p}$, so $a_n \le e^{\Lambda (t_n - t_0)} (a_0 + (t_n - t_0) C h^{p})$. This is the same order $h^{p}$. The constant is a little worse than in @eq:osm-gronwall, since $(e^{x} - 1)/x \le e^{x}$.
:::

::: solution exr:osm-half-steps
Write $C = C(t_n)$. One step gives $y(t_n + h) - y_h = C h^{p + 1} + O(h^{p + 2})$. Two half steps make two local errors $C (h/2)^{p + 1} + O(h^{p + 2})$. The first is carried over the second half step, which changes it by a factor $1 + O(h)$, and $C(t_n + h/2) = C + O(h)$. So $y(t_n + h) - w = 2 C (h/2)^{p + 1} + O(h^{p + 2})$. Subtract: $w - y_h = C h^{p + 1} (1 - 2^{-p}) + O(h^{p + 2})$. Hence $y(t_n + h) - w = 2^{-p} C h^{p + 1} + O(h^{p + 2}) = (w - y_h)/(2^{p} - 1) + O(h^{p + 2})$, which is @eq:osm-half-steps, and it also shows that $w + (w - y_h)/(2^{p} - 1)$ has the local error $O(h^{p + 2})$.
:::

::: solution exr:osm-arenstorf-work
A run of the package on a Linux server gave these numbers.

1. RK4 with $20{,}000$ steps ($80{,}000$ evaluations) closes the orbit only to $0.46$, and with $40{,}000$ steps ($160{,}000$ evaluations) to $0.023$. The ratio $20$ is close to $2^{4} = 16$. For $10^{-6}$ the error must fall by another $23{,}000 \approx 12.3^{4}$, so about $490{,}000$ steps, or $2 \cdot 10^{6}$ evaluations, are needed.
2. `DoPri` with $\mathrm{tol} = 10^{-8}$ needs $2{,}113$ evaluations for the error $1.5 \cdot 10^{-4}$; with $10^{-10}$, $4{,}771$ evaluations for $3.3 \cdot 10^{-6}$; with $10^{-11}$, $7{,}561$ evaluations for $3.6 \cdot 10^{-7}$.
3. For six digits the adaptive pair needs about $7{,}600$ evaluations and fixed step RK4 about $2 \cdot 10^{6}$, some 260 times more. The fixed step must be small enough for the passes near the moon everywhere. Note also that the global error is about 30,000 times the tolerance here, as @pit:osm-tolerance warns: the orbit is sensitive to small changes near the moon.
:::

::: hint exr:osm-order-three
The four conditions of order 3 with $c = (0, \frac{1}{2}, 1)$ give $b = (\frac{1}{6}, \frac{2}{3}, \frac{1}{6})$ from the three conditions on $\sum b_i c_i^{k}$, then $b_3 a_{32} c_2 = \frac{1}{6}$ gives $a_{32} = 2$, and $c_3 = a_{31} + a_{32}$ gives $a_{31} = -1$. The method is unique. For $f$ independent of $y$, the weights $\frac{1}{6}, \frac{2}{3}, \frac{1}{6}$ at $0, \frac{1}{2}, 1$ are Simpson's rule.
:::

::: hint exr:osm-stage-barrier
On $y' = y$, show by induction over $i$ that $k_i = P_i(h) y_n$ with a polynomial $P_i$ of degree at most $i - 1$. Then $y_{n + 1} = P(h) y_n$ with $\deg P \le s$, and $e^{h} - P(h)$ has a term $h^{s + 1}/(s + 1)!$ that $P$ cannot cancel. For order $s$ the polynomial must agree with $e^{h}$ up to $h^{s}$.
:::

::: hint exr:osm-trapezoid-energy
Write the step as $y_{n + 1} - y_n = \frac{1}{2} h A (y_n + y_{n + 1})$, and multiply on the left by $(y_n + y_{n + 1})^{\mathsf T}$ (in part 2 by $(y_n + y_{n + 1})^{\mathsf T} S$). For part 3 use $\lvert R(-ih) \rvert$ from @sec:osm-long-time.
:::

::: hint exr:osm-step-formula
Solve $C h_{\mathrm{new}}^{q + 1} = 1$ with $C = \mathrm{err}/h^{q + 1}$. Under the exact model the next $\mathrm{err}$ is $0.9^{q + 1}$, which is $0.59$ for $q = 4$. With $\mathrm{err}/h \approx C h^{q}$ the exponent becomes $1/q$.
:::

::: hint exr:osm-rooted-trees
The weight of a tree is a sum over all labels of its vertices. The root carries $b_i$, and each edge from a vertex $j$ up to a vertex $k$ carries $a_{jk}$. Summing over the label of a leaf gives a factor $c_j$. See [@butcher1963] and [@hairer1993, Section II.2]. There are 9 trees with 5 vertices.
:::

::: hint exr:osm-dormand-prince
Use fractions in a computer algebra system or in Python. The paper [@dormand1980] lists the extra conditions of order 5 that $b$ satisfies, and explains why the coefficients minimize the error of the order 5 method.
:::
