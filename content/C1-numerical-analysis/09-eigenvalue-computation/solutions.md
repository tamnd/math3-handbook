---
title: Solutions
---

## Check yourself

::: answer chk:evc-conditioning
1. For $\lambda = 1$: $x = (1, 0)^{\mathsf T}$ and $y = (1, -100)^{\mathsf T}$, so $\kappa = \sqrt{10001} \approx 100$. For $\lambda = 1.1$: $x = (100, 1)^{\mathsf T}$ and $y = (0, 1)^{\mathsf T}$, with the same $\kappa \approx 100$.
2. Since $A^{\mathsf T} = A$, a right eigenvector $x$ is also a left one, so $y = x$ and $\kappa = \lVert x \rVert^{2} / \lvert x^{\mathsf T} x \rvert = 1$.
3. By @prop:evc-jordan-perturbation at most $(4 \cdot 10^{-12})^{1/4} \approx 1.4 \cdot 10^{-3}$.
:::

::: answer chk:evc-power
1. The ratio is $3.9/4 = 0.975$, so one digit takes $\ln 10 / (-\ln 0.975) \approx 91$ steps.
2. $\tan \theta_{10} \le 2^{-10} \approx 10^{-3}$, so the angle is below $10^{-3}$ radians.
3. Its eigenvalues are $\pm i$, of the same size, so no eigenvalue is dominant. Each step turns the vector by $90°$, and the direction never settles.
:::

::: answer chk:evc-inverse
1. The eigenvector of 2, the nearest eigenvalue. The next nearest is 1, so the rate is $0.2/1.2 = \frac{1}{6}$.
2. The large error of the solve lies along the wanted eigenvector, so it changes the length of the vector and not its direction. Backward stability makes the computed step an exact step for a nearby matrix.
3. $M \tan^{2} \theta_0 = 10^{-3} < 1$, so $\tan \theta_1 \le 10 \cdot 10^{-6} = 10^{-5}$ and $\tan \theta_2 \le 10 \cdot 10^{-15} = 10^{-14}$.
:::

::: answer chk:evc-qr
1. From $A_{k - 1} = Q_k R_k$ we get $R_k = Q_k^{\mathsf T} A_{k - 1}$, so $A_k = R_k Q_k = Q_k^{\mathsf T} A_{k - 1} Q_k$.
2. The ratios $4/8$, $2/4$ and $1/2$ are all $\frac{1}{2}$, so each subdiagonal entry is halved at each step.
3. Here $\delta = 0$, so $s = 2 - 1 = 1$. The block has the eigenvalues 1 and 3, both at distance 1 from $d = 2$, and the convention $\operatorname{sign}(0) = 1$ picks 1.
:::

::: answer chk:evc-sturm
1. $d_1 = 1$, $d_2 = -2 - 1 = -3$ and $d_3 = 1 + \frac{1}{3} = \frac{4}{3}$. One pivot is negative, so one eigenvalue is negative.
2. We need $8 \cdot 2^{-m} \le 10^{-10}$, that is $2^{m} \ge 8 \cdot 10^{10}$, so $m = 37$ steps.
3. $6 - 2 \cdot 2 = 2$.
:::

::: answer chk:evc-uses
1. $C = \begin{pmatrix} 0 & -2 \\ 1 & 3 \end{pmatrix}$, and $(1, 2) C = (2, 4) = 2 \, (1, 2)$, for the root 2.
2. A general $E$ destroys the companion form. The characteristic polynomial of $C + E$ has coefficients that change by $\lVert E \rVert$ times factors that may be large, so a small $E$ is not at once a small relative change in each coefficient.
3. The eigenvalues are $\pm 1/\sqrt{3}$, with the unit eigenvectors $(1, \pm 1)^{\mathsf T}/\sqrt{2}$. Both weights are $2 \cdot \frac{1}{2} = 1$.
:::

## Exercises

::: solution exr:evc-power-steps
1. $x_1 = (1, \frac{1}{2})$, $x_2 = (1, \frac{4}{5})$ and $x_3 = (1, \frac{13}{14})$. For $x = (1, t)$ the quotient is $R = 2 + 2t/(1 + t^{2})$, which gives $2.8$, $2.9756$ and $2.99726$.
2. $\tan \angle(x, v_1) = (1 - t)/(1 + t)$, which is $1$, $\frac{1}{3}$, $\frac{1}{9}$ and $\frac{1}{27}$. Each ratio is exactly $\lambda_2 / \lambda_1 = \frac{1}{3}$: for a $2 \times 2$ matrix the bound is an equality.
3. The errors are $3 - R = (1 - t)^{2}/(1 + t^{2})$: $0.2$, $0.0244$ and $0.00274$, which fall by $\frac{1}{9}$. They equal $2 \sin^{2} \theta_k$, so @eq:evc-rayleigh-error holds with equality.
:::

::: solution exr:evc-rayleigh-vector
1. $Ax = (3, 4, 3)^{\mathsf T}$, so $R(x) = 10/3 \approx 3.3333$, with the error $2 + \sqrt{2} - \frac{10}{3} = \sqrt{2} - \frac{4}{3} \approx 0.0809$.
2. $\cos^{2} \angle(x, v) = (2 + \sqrt{2})^{2}/12$, so $\sin^{2} = (6 - 4\sqrt{2})/12 \approx 0.0286$. The bound is $2\sqrt{2} \cdot 0.0286 = \sqrt{2} - \frac{4}{3}$, the same number.
3. $x$ is orthogonal to the eigenvector $(1, 0, -1)^{\mathsf T}$ of 2. So $x$ lies in the span of the eigenvectors of $\lambda_{\max}$ and $\lambda_{\min}$, and $R(x) = \lambda_{\max} \cos^{2} \theta + \lambda_{\min} \sin^{2} \theta$, whose error is exactly $(\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta$.
:::

::: solution exr:evc-sturm-3x3
1. At $x = 0$: $d = (2, \frac{3}{2}, \frac{4}{3})$ and $\nu = 0$. At $1.5$: $(\frac{1}{2}, -\frac{3}{2}, \frac{7}{6})$ and $\nu = 1$. At $2.5$: $(-\frac{1}{2}, \frac{3}{2}, -\frac{7}{6})$ and $\nu = 2$. At $4$: $(-2, -\frac{3}{2}, -\frac{4}{3})$ and $\nu = 3$.
2. The intervals $(0, 1.5)$, $(1.5, 2.5)$ and $(2.5, 4)$ each hold one eigenvalue: $0.586$, $2$ and $3.414$.
3. At $x = 1$, $d_1 = 1$ and $d_2 = 1 - 1 = 0$. The point 1 is an eigenvalue of the leading block $T_2$, so $q_2(1) = 0$ and @thm:evc-sturm-count does not apply.
:::

::: solution exr:evc-companion-cubic
1. Here $c_0 = -5$, $c_1 = -2$ and $c_2 = 0$, so $C = \begin{pmatrix} 0 & 0 & 5 \\ 1 & 0 & 2 \\ 0 & 1 & 0 \end{pmatrix}$.
2. Expand $\det \begin{pmatrix} x & 0 & -5 \\ -1 & x & -2 \\ 0 & -1 & x \end{pmatrix}$ along the first row: $x(x^{2} - 2) - 5 \cdot 1 = x^{3} - 2x - 5$.
3. With $r = 2.09455$, $r^{2} = 4.38714$, and $(1, r, r^{2}) C = (r, r^{2}, 5 + 2r) = (2.09455, 4.38714, 9.18910)$. Since $r^{3} = 9.18910$ too, this is $r \, (1, r, r^{2})$.
:::

::: solution exr:evc-condition-triangular
1. $x = (1, 0)^{\mathsf T}$ and $y = (\delta, -1)^{\mathsf T}$, so $y^{\mathsf T} x = \delta$ and $\kappa = \sqrt{1 + \delta^{2}}/\delta \approx 1000$.
2. The eigenvalues are $1 + \frac{\delta}{2} \pm \sqrt{\delta^{2}/4 + \varepsilon}$. With $E = \varepsilon e_2 e_1^{\mathsf T}$, @eq:evc-first-order gives the change $y^{\mathsf T} E x / y^{\mathsf T} x = -\varepsilon/\delta$.
3. For $\varepsilon = 10^{-8}$ the exact change is $-9.90 \cdot 10^{-6}$ against $-10^{-5}$. For $\varepsilon = 10^{-5}$ it is $-2.70 \cdot 10^{-3}$ against $-10^{-2}$. The expansion of the square root holds only for $\varepsilon$ small compared with $\delta^{2}/4 = 2.5 \cdot 10^{-7}$; beyond that the two eigenvalues interact, and the first-order theory says nothing.
:::

::: solution exr:evc-inverse-exact
1. $A - 2I = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, so $\ell_{21} = 1$ and $u_{22} = 1 - 1 = 0$.
2. $Lz = (1, 0)^{\mathsf T}$ gives $z = (1, -1)^{\mathsf T}$, and then $y_2 = -1/\eta$ and $y_1 = 1 + 1/\eta$. So $y = \eta^{-1} (1, -1)^{\mathsf T} + (1, 0)^{\mathsf T}$. Its components along $(1, -1)^{\mathsf T}/\sqrt{2}$ and $(1, 1)^{\mathsf T}/\sqrt{2}$ are $(1 + 2/\eta)/\sqrt{2}$ and $1/\sqrt{2}$, so the tangent of the angle is $1/(1 + 2/\eta) \approx \eta/2$.
3. The small pivot multiplies the component along the wanted eigenvector by about $1/\eta$, and leaves the others of normal size. The error is large, but it lies along the eigenvector.
:::

::: solution exr:evc-power-opposite
1. $x_k$ is a multiple of $(1, (-1)^{k}, 2^{-k})^{\mathsf T}$. The even iterates tend to $(1, 1, 0)^{\mathsf T}/\sqrt{2}$ and the odd ones to $(1, -1, 0)^{\mathsf T}/\sqrt{2}$. Neither is an eigenvector, since $A$ maps each to the other.
2. $R(x_k) = (1 - 1 + \frac{1}{2} 4^{-k}) / (2 + 4^{-k}) \to 0$.
3. $A + I = \operatorname{diag}(2, 0, \frac{3}{2})$. The power method finds $e_1$ and the eigenvalue 2, that is the eigenvalue 1 of $A$, at the rate $\frac{3}{4}$.
:::

::: solution exr:evc-jacobi-rotation
1. $\tau = 0$, so $t = 1$ and $c = s = 1/\sqrt{2}$. Then $A' = \begin{pmatrix} 1 & 0 & -1/\sqrt{2} \\ 0 & 3 & 1/\sqrt{2} \\ -1/\sqrt{2} & 1/\sqrt{2} & 2 \end{pmatrix}$.
2. $\operatorname{off}(A)^{2} = 4$ and $\operatorname{off}(A')^{2} = 4 \cdot \frac{1}{2} = 2 = 4 - 2 \cdot 1$.
3. The rotation in the plane $(1, 3)$ replaces row 1 by a combination of rows 1 and 3, so the new entry $(1, 2)$ is $c \, a'_{12} - s \, a'_{32} = -s/\sqrt{2} \ne 0$.
:::

::: solution exr:evc-qr-by-hand
1. $R = Q^{\mathsf T} A = \frac{1}{\sqrt{5}} \begin{pmatrix} 5 & 4 \\ 0 & 3 \end{pmatrix}$ and $A_1 = RQ = \begin{pmatrix} 2.8 & 0.6 \\ 0.6 & 1.2 \end{pmatrix}$.
2. The Rayleigh shift is $h_{22} = 2$, and $A - 2I$ is the matrix of @ex:evc-qr-stall, so the step returns $A$. The Wilkinson shift is $1$, an eigenvalue, and one step gives $\operatorname{diag}(3, 1)$ up to rounding.
3. The step gives the entry $0.105$. The tangent of the angle of the last column falls from 1 to $0.1/1.9 \approx 0.053$, as @prop:evc-inverse-rate says, and the entry is $2 \sin\theta \cos\theta$ (@exr:evc-qr-two), which goes from 1 to $0.105$.
:::

::: solution exr:evc-jordan-3
1. $x^{3} - \varepsilon$, so the eigenvalues are $\varepsilon^{1/3}$ times the three cube roots of 1.
2. They have the size $10^{-3}$, and the bound is $(3 \cdot 10^{-9})^{1/3} \approx 1.44 \cdot 10^{-3}$.
3. Now the characteristic polynomial is $x(x^{2} - \varepsilon)$, so the eigenvalues are $0$ and $\pm \sqrt{\varepsilon} \approx \pm 3.2 \cdot 10^{-5}$. The corner entry is the worst place for a change.
:::

::: hint exr:evc-rqi-quadratic
1. Since $(A - \lambda I) v = 0$, the error is $\bigl( v^{\mathsf T} (A - \lambda I) e + e^{\mathsf T} (A - \lambda I) e \bigr) / \lVert v + e \rVert^{2}$, and the first term vanishes only if $v$ is also a left eigenvector. Try $A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$, $v = e_1$ and $e = (0, \eta)^{\mathsf T}$, where $R - 1 \approx \eta$.
2. Use $(A - \lambda I) v = 0$ and $w^{\mathsf T} (A - \lambda I) = 0$.
3. In the eigenvector basis the proof of @thm:evc-rqi-cubic gives $\tan \theta_{k + 1} \le C \lvert \lambda - \sigma_k \rvert \tan \theta_k$, and part 1 gives $\lvert \lambda - \sigma_k \rvert \le C' \sin \theta_k$.
:::

::: solution exr:evc-qr-two
1. Write $q_1 = \cos\theta_k \, v_1 + \sin\theta_k \, v_2$ for the first column of $\bar Q_k$. The second column is $\pm(-\sin\theta_k \, v_1 + \cos\theta_k \, v_2)$. By @eq:evc-qr-power the entry $(2, 1)$ of $A_k$ is $q_2^{\mathsf T} A q_1 = \pm(\lambda_2 - \lambda_1) \sin\theta_k \cos\theta_k$.
2. By @thm:evc-qr-simultaneous, $q_1$ is $A^{k} e_1$ scaled, so $\tan\theta_k = \tan\theta_0 \, (\lambda_2/\lambda_1)^{k}$. Since $\sin\theta \cos\theta = \tan\theta / (1 + \tan^{2}\theta)$, the entry falls by a factor that tends to $\lambda_2/\lambda_1$.
3. $\tan\theta_0 = 1$, so $\tan\theta_1 = \frac{1}{3}$ and $\tan\theta_2 = \frac{1}{9}$. The formula gives $2 \cdot \frac{1/3}{10/9} = 0.6$ and $2 \cdot \frac{1/9}{82/81} \approx 0.2195$, which are the entries of $A_1$ and $A_2$.
:::

::: solution exr:evc-sturm-interlacing
1. If $q_i(x) = q_{i - 1}(x) = 0$, then @eq:evc-sturm gives $b_{i - 1}^{2} q_{i - 2}(x) = 0$, so $q_{i - 2}(x) = 0$. Going down we reach $q_0(x) = 0$, but $q_0 = 1$.
2. @cor:man-interlacing gives $\mu_j \le \mu'_j \le \mu_{j + 1}$. An equality would be a common zero of $q_{i - 1}$ and $q_i$, which part 1 rules out.
3. A double eigenvalue $\mu_j = \mu_{j + 1}$ of $T_i$ would force $\mu'_j = \mu_j$, against part 2. So the eigenvalues of every $T_i$, and of $T$, are simple.
:::

::: solution exr:evc-gershgorin-sturm
1. $[1, 3]$, $[-3, 1]$, $[1, 5]$, $[-2, 2]$, $[-1, 3]$ and $[3, 5]$, with the union $[-3, 5]$.
2. At 0 the pivots are $2, -1.5, 3.67, -0.27, 4.67, 3.79$, so $\nu(0) = 2$. At $2.1$ they are $-0.1, 6.9, 0.755, -3.42, -0.81, 3.14$, so $\nu(2.1) = 3$. So $[0, 2.1]$ holds one eigenvalue, which is $1.2245$.
3. Each eigenvalue needs $\lceil \log_2 (8 \cdot 10^{12}) \rceil = 43$ steps, so at most 258 counts. Keep a list of intervals with the counts at their ends. An interval with $\nu(h) - \nu(\ell) = m \ge 2$ is split at its midpoint, and that one count serves all $m$ eigenvalues inside it, until they lie in separate intervals.
:::

::: hint exr:evc-francis
The product $(H - sI)(H - \bar s I) = H^{2} - 2 \operatorname{Re}(s) H + \lvert s \rvert^{2} I$ is real, and its first column has only three nonzero entries. Look for the result that an orthogonal $Q$ with $Q^{\mathsf T} H Q$ unreduced Hessenberg is fixed by its first column, which is now called the implicit Q theorem.
:::

::: hint exr:evc-mises
The paper treats linear systems and eigenvalues together. Note how the vector is scaled at each step and which property of the matrix is assumed.
:::

::: solution exr:evc-roots-compute
1. All twenty roots lie within $10^{-13}$ of the unit circle. These roots are well conditioned: $p'(r) = 20 r^{19}$ has size 20 at every root.
2. The Go test finds errors in the real parts of up to about $0.33$. LAPACK, through NumPy, finds errors up to about $0.04$.
3. Chapter 1 shows that the root 16 has the condition number $3.2 \cdot 10^{10}$ with respect to the coefficient of $x^{19}$, and that rounding the coefficients to double precision already moves the root 14 to $14.00055$. A backward stable method commits an error of a few units of roundoff in every coefficient, and the sum of these effects moves the middle roots by amounts up to the size found. The difference between the two programs comes from the details of balancing and shifts. The problem, not `Roots`, causes the error: $x^{20} - 1$ is solved to full accuracy by the same code.
:::
