---
title: Solutions
---

## Check yourself

::: answer chk:lmm-adams
1. The Lagrange basis functions add up to 1, since they interpolate the constant 1 exactly. Integrate $\sum_j \ell_j = 1$ over the last step: in the units of $h$ the sum of the weights is the length 1 of the step.
2. $y_2 = e^{-0.1} + 0.1 \, (-\frac{3}{2} e^{-0.1} + \frac{1}{2}) = 0.819112$, against $e^{-0.2} = 0.818731$. The error is $-3.8 \cdot 10^{-4}$.
3. By @eq:lmm-milne with the factor $-\frac{1}{6}$: $-\frac{1}{6} (1.2316 - 1.2340) = 4 \cdot 10^{-4}$.
:::

::: answer chk:lmm-general
1. AB3: $\rho(\zeta) = \zeta^{3} - \zeta^{2}$, $\sigma(\zeta) = \frac{1}{12} (23 \zeta^{2} - 16 \zeta + 5)$. BDF2: $\rho(\zeta) = \zeta^{2} - \frac{4}{3} \zeta + \frac{1}{3}$, $\sigma(\zeta) = \frac{2}{3} \zeta^{2}$.
2. With $\alpha = (0, -1, 1)$ and $\beta = (-\frac{1}{2}, \frac{3}{2}, 0)$: $C_0 = 0$, $C_1 = 1 - 1 = 0$, $C_2 = \frac{3}{2} - \frac{3}{2} = 0$ and $C_3 = \frac{7}{6} - \frac{3}{4} = \frac{5}{12}$. Since $\sigma(1) = 1$, the error constant is $\frac{5}{12}$.
3. $C_0 = a - (1 + a) + 1 = 0$ for every $a$, and $C_1 = a + 2 - 2 = a$. So $a = 0$.
:::

::: answer chk:lmm-consistency
1. AB3: $\rho'(1) = 3 - 2 = 1 = \sigma(1)$. BDF2: $\rho'(1) = 2 - \frac{4}{3} = \frac{2}{3} = \sigma(1)$. Milne-Simpson: $\rho'(1) = 2$ and $\sigma(1) = \frac{1}{3} (1 + 4 + 1) = 2$. In all three, $\rho(1) = 0$.
2. Yes: $\rho(1) = 0$ and $\rho'(1) = 1 = \sigma(1)$. But $C_2 = \frac{3}{2} - 2 = -\frac{1}{2}$, so the order is 1.
3. $\rho'(1) = 2$ and $\sigma(1) = 1 + \beta_0$, so $\beta_0 = 1$. This is the trapezoidal rule over two steps.
:::

::: answer chk:lmm-zero-stability
1. The roots of $\zeta^{2} - \zeta - 1$ are $\phi = \frac{1}{2} (1 + \sqrt{5})$ and $\psi = \frac{1}{2} (1 - \sqrt{5})$, and $x_n = (\phi^{n} - \psi^{n})/\sqrt{5}$, the Fibonacci numbers.
2. $\zeta^{3} - \zeta = \zeta (\zeta - 1)(\zeta + 1)$ has the simple roots $0, \pm 1$, so yes. $\zeta^{3} - \zeta^{2} - \zeta + 1 = (\zeta - 1)^{2} (\zeta + 1)$ has the double root 1 on the circle, so no.
3. $A = \begin{bmatrix} 0 & 1 \\ -\frac{1}{3} & \frac{4}{3} \end{bmatrix}$, with the eigenvalues 1 and $\frac{1}{3}$, the roots of $\rho$.
:::

::: answer chk:lmm-equivalence
1. Convergence asks only for the start values that tend to the exact ones as $h \to 0$. The values $x_n$ do not tend to 0, but $\sqrt{h} \, x_n$ do. The growth of $x_n$ in $n = (T - t_0)/h$ is still faster than $1/\sqrt{h}$, so the error does not tend to 0.
2. Zero-stability gives the norm in which $\lVert A \rVert \le 1$, so the propagation of old errors stays bounded. Consistency gives local errors $\tau_{n + k} = o(h)$ by @eq:lmm-tau-small, so their sum over all steps tends to 0.
3. The error is $O(h^{3})$, so it falls by the factor 8 to about $10^{-6}$.
:::

::: answer chk:lmm-first-barrier
1. The explicit one has the order at most 3, and the implicit one at most 4, since 3 is odd.
2. The Adams-Moulton method with 2 steps has $\rho(\zeta) = \zeta^{2} - \zeta$, so $a = 0$. Then $\beta = (-\frac{1}{12}, \frac{2}{3}, \frac{5}{12})$, the coefficients of AM3.
3. No. For $k = 3$ the barrier is $k + 1 = 4$.
:::

::: answer chk:lmm-practice
1. AB4 makes one evaluation per step: 4000, plus the few for the start values. The PECE pair makes two: 8000.
2. A one-step method uses only $y_n$, so any $h$ works for the next step. A multistep method uses past values on a grid with the step $h$, and a new step needs new past values.
3. By @thm:lmm-order-convergence the start errors must be $O(h^{6})$. Otherwise they limit the global error, and the method behaves as one of lower order.
:::

## Exercises

::: solution exr:lmm-ab2
With $t = t_n + sh$, the basis of the nodes $s = 0, 1$ is $\ell_0(s) = 1 - s$ and $\ell_1(s) = s$. Over the step from $s = 1$ to $s = 2$,
$$ \int_1^2 (1 - s) \, ds = -\tfrac{1}{2} , \qquad \int_1^2 s \, ds = \tfrac{3}{2} , $$
so $y_{n + 2} = y_{n + 1} + h (\frac{3}{2} f_{n + 1} - \frac{1}{2} f_n)$. By @prop:lmm-adams-coefficients, $\gamma_2 = \frac{1}{2} \int_1^2 s (s - 1) \, ds = \frac{1}{2} \big( \frac{7}{3} - \frac{3}{2} \big) = \frac{5}{12}$.
:::

::: solution exr:lmm-am-polys
AM2 is the trapezoidal method: $\rho(\zeta) = \zeta - 1$ and $\sigma(\zeta) = \frac{1}{2} (\zeta + 1)$, with $\rho'(1) = 1 = \sigma(1)$. AM3 has $\rho(\zeta) = \zeta^{2} - \zeta$ and $\sigma(\zeta) = \frac{1}{12} (5 \zeta^{2} + 8 \zeta - 1)$, with $\rho'(1) = 1$ and $\sigma(1) = \frac{12}{12} = 1$. In both, $\rho(1) = 0$.
:::

::: solution exr:lmm-consistency-three
1. $\rho(\zeta) = \zeta^{2} - 1$ and $\sigma(\zeta) = 2 \zeta^{2}$: $\rho(1) = 0$ and $\rho'(1) = 2 = \sigma(1)$, so it is consistent. The roots $\pm 1$ are simple, so it is zero-stable.
2. $\rho(\zeta) = \zeta^{3} - 1$ and $\sigma(\zeta) = 3 \zeta$: consistent, since $\rho'(1) = 3 = \sigma(1)$. The roots are the three cube roots of 1, all simple and on the circle, so it is zero-stable. Its order is 1, since $C_2 = \frac{9}{2} - 3 \ne 0$.
3. $\rho(\zeta) = (\zeta - 1)^{2}$ and $\sigma(\zeta) = \zeta - 1$: $\rho(1) = 0$ and $\rho'(1) = 0 = \sigma(1)$, so it is consistent. The double root 1 breaks the root condition, so it is not zero-stable, and by @thm:lmm-equivalence it does not converge.
:::

::: solution exr:lmm-bdf2-roots
$\rho(\zeta) = \zeta^{2} - \frac{4}{3} \zeta + \frac{1}{3} = (\zeta - 1)(\zeta - \frac{1}{3})$. On $y' = 0$, $y_n = c_1 + c_2 3^{-n}$, and $c_1 + c_2 = 1$, $c_1 + \frac{1}{3} c_2 = 1 + \varepsilon$ give $c_2 = -\frac{3}{2} \varepsilon$ and $c_1 = 1 + \frac{3}{2} \varepsilon$. So $y_n \to 1 + \frac{3}{2} \varepsilon$. The start error stays bounded, and it tends to 0 with $\varepsilon$.
:::

::: solution exr:lmm-leapfrog-order
Here $\alpha = (-1, 0, 1)$ and $\beta = (0, 2, 0)$. Then $C_0 = 0$, $C_1 = 2 - 2 = 0$, $C_2 = \frac{4}{2} - 2 = 0$ and $C_3 = \frac{8}{6} - \frac{2}{2} = \frac{1}{3}$. So the order is 2, and with $\sigma(1) = 2$ the error constant is $\frac{1}{6}$. The roots $\pm 1$ of $\rho(\zeta) = \zeta^{2} - 1$ are simple, so the method is zero-stable.
:::

::: solution exr:lmm-error-constants
AB2 has $C_3 = \frac{5}{12}$ (@chk:lmm-general) and $\sigma(1) = 1$. AM2 has $\alpha = (-1, 1)$ and $\beta = (\frac{1}{2}, \frac{1}{2})$, so $C_3 = \frac{1}{6} - \frac{1}{2} \cdot \frac{1}{2} = -\frac{1}{12}$, and $\sigma(1) = 1$. The local errors have the main terms $\frac{5}{12} h^{3} y'''$ and $-\frac{1}{12} h^{3} y'''$. On the same problem the global error is, to leading order, a linear function of the main term of the local error. So the two global errors differ by the factor $-5$, and on the logarithmic scale the lines of order 2 are parallel with the factor 5 between them.
:::

::: solution exr:lmm-double-root
$\rho(\zeta) = (\zeta - 1)^{2}$ has the double root 1, so by @thm:lmm-difference-equation $x_n = a + bn$. From $x_0 = 1$ and $x_1 = 1.1$, $x_n = 1 + 0.1 n$. For the method on $y' = 0$, take $y_0 = 0$ and $y_1 = h$. The start values tend to the exact value 0, but $y_n = nh$, so at $t = T$ the value is $T - t_0$ for every $h$. The error does not tend to 0.
:::

::: solution exr:lmm-milne-stable
$\rho(\zeta) = \zeta^{2} - 1$ has the simple roots $\pm 1$, so the method is zero-stable. With $\sigma(\zeta) = \frac{1}{3} (\zeta^{2} + 4 \zeta + 1)$, look for the roots of $\rho - h \lambda \sigma$ near $\pm 1$. Put $\zeta = 1 + \delta$: to first order, $2 \delta = h \lambda \sigma(1) = 2 h \lambda$, so $\zeta_1 \approx 1 + h \lambda$. Put $\zeta = -1 + \delta$: $-2 \delta = h \lambda \sigma(-1) = -\frac{2}{3} h \lambda$, so $\zeta_2 \approx -1 + \frac{1}{3} h \lambda$. The first root follows $e^{h \lambda}$, and the second is the parasitic root of @sec:lmm-first-barrier.
:::

::: solution exr:lmm-pece2
P: $y^{P} = e^{-0.1} + 0.1 \, (-\frac{3}{2} e^{-0.1} + \frac{1}{2}) = 0.8191118$. E: $f^{P} = -0.8191118$. C: $y^{C} = e^{-0.1} + 0.05 \, (f^{P} - e^{-0.1}) = 0.8186400$. The exact value is $e^{-0.2} = 0.8187308$, so the true error is $9.08 \cdot 10^{-5}$. Milne's estimate is $-\frac{1}{6} (y^{C} - y^{P}) = -\frac{1}{6} \cdot (-4.72 \cdot 10^{-4}) = 7.86 \cdot 10^{-5}$, which is 0.87 times the true error.
:::

::: solution exr:lmm-bdf3
On the nodes $0, 1, 2, 3$, the derivatives of the basis at $s = 3$ are $\ell_0'(3) = -\frac{1}{3}$, $\ell_1'(3) = \frac{3}{2}$, $\ell_2'(3) = -3$ and $\ell_3'(3) = \frac{11}{6}$. Divide by $\frac{11}{6}$:
$$ y_{n + 3} - \tfrac{18}{11} y_{n + 2} + \tfrac{9}{11} y_{n + 1} - \tfrac{2}{11} y_n = \tfrac{6}{11} h f_{n + 3} . $$
With @eq:lmm-constants, $C_0 = C_1 = C_2 = C_3 = 0$, and $C_4 = \frac{1}{24} \cdot \frac{612}{11} - \frac{1}{6} \cdot 27 \cdot \frac{6}{11} = \frac{51}{22} - \frac{54}{22} = -\frac{3}{22}$. With $\sigma(1) = \frac{6}{11}$ the error constant is $-\frac{3}{22} \cdot \frac{11}{6} = -\frac{1}{4}$.
:::

::: solution exr:lmm-barrier-compute
1. `New("3/8", []string{"-1", "0", "0", "1"}, []string{"3/8", "9/8", "9/8", "3/8"})` gives the order 4 with $C_5 = -\frac{3}{80}$, and the error constant $-\frac{1}{80}$. The roots of $\zeta^{3} - 1$ are simple on the circle, so the method is zero-stable, and it is on the barrier $k + 1 = 4$.
2. The conditions $C_0 = \dots = C_p = 0$ with $\alpha_k = 1$ are a linear system, square in both cases. Solve it with `big.Rat`. The implicit 3-step method of order 6 is
$$ \alpha = (-1, -\tfrac{27}{11}, \tfrac{27}{11}, 1) , \qquad \beta = \tfrac{1}{11} (3, 27, 27, 3) , $$
with $C_7 = -\frac{3}{1540}$; the roots of $\rho$ are $1$, $-0.319$ and $-3.136$. The explicit 4-step method of order 7 is $\alpha = (-\frac{47}{3}, -64, 36, \frac{128}{3}, 1)$, $\beta = (4, 48, 72, 16, 0)$, with $C_8 = \frac{1}{70}$; the roots of $\rho$ are $1$, $-0.224$, $-1.674$ and $-41.77$. `RootCondition` returns false for both, as the barrier demands.
3. `AdamsMoulton(5)` has 4 steps, the order 5 and the error constant $-\frac{3}{160}$; the barrier for $k = 4$ is 6. `BDF(4)` has the order 4 and the error constant $-\frac{1}{5}$, and the roots of $\rho$ are $1$, $0.381$ and $0.269 \pm 0.492 i$, of size $0.561$. Both are zero-stable and below the barrier.
:::

::: hint exr:lmm-repeated-root
If $\zeta$ is a root of multiplicity $m$, then $\rho(\zeta) = \rho'(\zeta) = \dots = \rho^{(m - 1)}(\zeta) = 0$. Apply the operator $(\zeta \frac{d}{d\zeta})^{l}$ to $\zeta^{n} \rho(\zeta) = \sum_j \alpha_j \zeta^{n + j}$. For the independence, show that a combination $\sum_i q_i(n) \zeta_i^{n}$ with polynomials $q_i$ vanishes for all $n$ only when all $q_i = 0$.
:::

::: hint exr:lmm-explicit-two
Use the family of @sec:lmm-first-barrier with $\rho(\zeta) = (\zeta - 1)(\zeta - a)$. Order 3 needs $\beta_2 = \frac{5 + a}{12} = 0$, so $a = -5$, and then $\beta_1 = 4$ and $\beta_0 = 2$. For each $a$, the conditions $C_1 = C_2 = 0$ with $\beta_2 = 0$ fix $\beta_0$ and $\beta_1$, so there is one explicit method of order at least 2. Its order is 3 only for $a = -5$, and the root condition needs $-1 \le a < 1$.
:::

::: hint exr:lmm-wrong-equation
Write $\sigma(\zeta) = K \tilde{\sigma}(\zeta)$ with $K = \sigma(1)/\rho'(1)$. The method $(\rho, \tilde{\sigma})$ is consistent and zero-stable. Applied to $y' = K f$ it gives the same values as $(\rho, \sigma)$ applied to $y' = f$. Then use @thm:lmm-equivalence. For the example, $K = \frac{1}{2}$.
:::

::: hint exr:lmm-leapfrog
The method on $y' = -y$ is $y_{n + 2} + 2h y_{n + 1} - y_n = 0$, so $y_n = c_1 \zeta_1^{n} + c_2 \zeta_2^{n}$ with $\zeta_{1, 2} = -h \pm \sqrt{1 + h^{2}}$. Expand: $\zeta_1 = 1 - h + \frac{1}{2} h^{2} + O(h^{3}) = e^{-h} + O(h^{3})$ and $\zeta_2 = -(1 + h + \frac{1}{2} h^{2}) + O(h^{3})$. The start values make $c_2$ small but not 0. With $h = 0.01$ and $y_1 = e^{-h}$, the computed value at $t = 20$ is about 40, against $e^{-20} \approx 2 \cdot 10^{-9}$.
:::

::: hint exr:lmm-dahlquist
Dahlquist's paper is long. Follow the version in [@hairer1993, Section III.3]. First show that the coefficients of $r$ have one sign. Then compute the series of $z / \log \frac{1 + z}{1 - z}$ from $\log \frac{1 + z}{1 - z} = 2 (z + z^{3}/3 + z^{5}/5 + \dots)$, and prove the signs of its coefficients by an integral formula for them.
:::

::: hint exr:lmm-adams-history
Look for the tables of differences in [@bashforth1883]: Adams wrote his formulas with backward differences $\nabla^{j} f_n$, not with the values $f_{n + j}$. To compare, expand $\nabla^{j} f_n$ in the values, and compare the weights with the table in @sec:lmm-adams.
:::
