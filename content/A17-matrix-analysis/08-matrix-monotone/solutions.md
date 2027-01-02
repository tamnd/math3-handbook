---
title: Solutions
---

## Check yourself

::: answer chk:mmon-opening
1. The difference is $(B + I)^2 - (A + I)^2 = (B^2 - A^2) + 2(B - A) = \begin{pmatrix} 5 & 1 \\ 1 & 0 \end{pmatrix}$. Its determinant is $-1$, so one eigenvalue is negative. The matrices $A + I$ and $B + I$ are positive definite, since their eigenvalues are at least $1$.
2. We have $A(1, 1)^{\mathsf T} = 2(1, 1)^{\mathsf T}$, so $e^A(1, 1)^{\mathsf T} = e^2(1, 1)^{\mathsf T}$. The formula gives $(1, 1)^{\mathsf T} + \tfrac12(e^2 - 1) \cdot 2(1, 1)^{\mathsf T} = e^2(1, 1)^{\mathsf T}$. Also $A(1, -1)^{\mathsf T} = 0$, so both sides send $(1, -1)^{\mathsf T}$ to itself.
3. $g_{1/2}(t) = t/(\tfrac12 + \tfrac12 t) = 2t/(1 + t)$. So $b = 2$ and $s = 1$.
:::

::: answer chk:mmon-classes
1. The function $-t$ has the form $a + bt$, so it is operator convex by the last claim of @lem:mmon-rules. So is $-(-t) = t$, and so $-t$ is operator concave. It is not monotone of order $1$: $1 \le 2$, but $-1 > -2$.
2. The function $-1/u$ is operator monotone on $(-\infty, 0)$. The map $\varphi(t) = t - 1$ has $a = 1 > 0$ and sends $(-\infty, 1)$ onto $(-\infty, 0)$. So $-1/(t - 1) = 1/(1 - t)$ is operator monotone on $(-\infty, 1)$.
3. We have $t/(t + s) = 1 - s/(t + s)$. The map $\varphi(t) = t + s$ sends $(-s, \infty)$ onto $(0, \infty)$, so $1/(t + s)$ is operator convex on $(-s, \infty)$ by part 5 of @prop:mmon-examples and part 4 of @lem:mmon-rules. So is $s/(t + s)$, by part 1. Then $1 - s/(t + s)$ is operator concave.
:::

::: answer chk:mmon-derivatives
1. With $x_i = \sqrt{\lambda_i} = 1, 2, 3$ and $f[a, b] = 1/(\sqrt a + \sqrt b)$,
$$ L_f(1, 4, 9) = \begin{pmatrix} 1/2 & 1/3 & 1/4 \\ 1/3 & 1/4 & 1/5 \\ 1/4 & 1/5 & 1/6 \end{pmatrix} . $$
The upper left block has the determinant $\tfrac18 - \tfrac19 = \tfrac1{72} > 0$.
2. Here $f'(0) = 0$ and $0 \in (-1, 1)$, but $f$ is not constant. By part 2 of @cor:mmon-order-two, $t^3$ is not monotone of order $2$ on $(-1, 1)$.
3. Here $f[a, b] = a^2 + ab + b^2$, also for $a = b$. With $A = U\Lambda U^*$ and $G = U^*HU$, the entry $(i, j)$ of $L \circ G$ is $(\lambda_i^2 + \lambda_i\lambda_j + \lambda_j^2)g_{ij}$, the entry of $\Lambda^2G + \Lambda G\Lambda + G\Lambda^2$. So $Df(A)[H] = A^2H + AHA + HA^2$. The expansion $(A + tH)^3 = A^3 + t(A^2H + AHA + HA^2) + t^2(AH^2 + HAH + H^2A) + t^3H^3$ gives the same first order term.
:::

::: answer chk:mmon-jensen
1. Here $A_1^*A_1 + A_2^*A_2 = (\cos^2\theta + \sin^2\theta)I = I$, and the inequality reads
$$ \bigl(\cos^2\theta\,X_1 + \sin^2\theta\,X_2\bigr)^2 \preceq \cos^2\theta\,X_1^2 + \sin^2\theta\,X_2^2 . $$
This is @eq:mmon-convex for $t^2$ with $s = \sin^2\theta$.
2. The function $-t$ is affine, so it is operator concave, and it is not monotone of order $1$ (@chk:mmon-classes). Part 2 of @thm:mmon-concave needs $f(t) \ge 0$, and $-t < 0$ on $(0, \infty)$.
3. The function $t/(1 + t)$ is positive and operator monotone on $(0, \infty)$. Part 2 gives that $t/f(t) = 1 + t$ is operator monotone, which we know already.
:::

::: answer chk:mmon-compact
1. The function $\tfrac12(1 + t)$, since its value at $1$ must be $1$.
2. For $t > s$ we have $\sqrt t - \sqrt s = (t - s)/(\sqrt t + \sqrt s)$, and $\sqrt t + \sqrt s > 2\sqrt a$. As $t$ and $s$ tend to $a$, the quotient $1/(\sqrt t + \sqrt s)$ tends to $1/(2\sqrt a)$. So $L = 1/(2\sqrt a)$. It is smaller than $1/a$, since $2\sqrt a > a$ for $0 < a < 1$.
3. $g_{1/4}(3) = 12/10 = 1.2$, and $1 \le 1.2 \le 3$. Also $g_{1/4}(\tfrac13) = (4/3)/2 = \tfrac23$, and $\tfrac13 \le \tfrac23 \le 1$.
:::

::: answer chk:mmon-splitting
1. For $t \ne 1$, $k(t) = (\tfrac12(1 + t) - 1)/(t - 1) = \tfrac12$, and $c = f'(1) = \tfrac12$. So $f_1 = (1 - \tfrac12)/(1 - \tfrac12) = 1$ and $f_2 = (t/2)/(1/2) = t$. Then $f = \tfrac12 \cdot 1 + \tfrac12 \cdot t$ with $f_1 \ne f_2$, so $\tfrac12(1 + t)$ is not an extreme point of $\mathcal{K}$.
2. The function $f$ is differentiable at $1$ by @lem:mmon-quotient, and $f(1) = 1$. The quotient rule gives $h'(1) = (f(1) - 1 \cdot f'(1))/f(1)^2 = 1 - f'(1)$.
3. Let $(0, 0) = (1 - s)y + sz$ with $y, z \in [0, 1]^2$ and $0 < s < 1$. Then $0 = (1 - s)y_1 + sz_1$ with $y_1, z_1 \ge 0$, so $y_1 = z_1 = 0$. In the same way $y_2 = z_2 = 0$. So $y = z = (0, 0)$. The point $(\tfrac12, 0)$ is the midpoint of $(0, 0)$ and $(1, 0)$, so it is not extreme.
:::

::: answer chk:mmon-loewner
1. We have $\tfrac12(1 + t) = \tfrac12 g_0 + \tfrac12 g_1$, so $\alpha = \tfrac12 u_0 + \tfrac12 u_1$ works. This $\alpha$ is $0$ at $0$, $\tfrac12$ on $(0, 1)$, and $1$ at $1$. For $g_{1/2}$ the integrator is $u_{1/2}$.
2. A finite combination $\sum_i w_ig_{\lambda_i}$ is a quotient $P/Q$ of polynomials with $Q \ne 0$. If $\sqrt t = P(t)/Q(t)$ for all $t > 0$, then $tQ(t)^2 = P(t)^2$ for all $t > 0$. Two polynomials that agree at infinitely many points are equal. If $P = 0$, this gives $Q = 0$, which is impossible. Otherwise $tQ^2$ has odd degree and $P^2$ has even degree, which is also impossible.
3. By @prop:bv-smooth-integrator, $f(t) = f(1)\int_0^1 \dfrac{t\,\alpha'(\lambda)}{\lambda + (1 - \lambda)t} \, d\lambda$.
:::

::: answer chk:mmon-interval
1. For $f(t) = t$ we have $f(0) = 0$ and $f'(0) = 1$. The integrator $\mu$ with $\mu = 0$ on $[-1, 0)$ and $\mu = 1$ on $[0, 1]$ has one jump, at $0$. By @prop:bv-step-integrator, $\int_{-1}^1 t/(1 - \kappa t) \, d\mu = t$. For $t/(1 - t/2)$ we again have $f(0) = 0$ and $f'(0) = 1$, and $\mu$ has its one jump at $\kappa = \tfrac12$.
2. The series $\log(1 + t) = t - \tfrac12 t^2 + \tfrac13 t^3 - \dots$ and @eq:mmon-series with $f'(0) = 1$ give $m_0 = 1$, $m_1 = -\tfrac12$ and $m_2 = \tfrac13$. With the integrator of @ex:mmon-interval-examples, $m_1 = \int_{-1}^0 \kappa \, d\kappa = -\tfrac12$ and $m_2 = \int_{-1}^0 \kappa^2 \, d\kappa = \tfrac13$.
3. $(-1 + i)^2 = 1 - 2i - 1 = -2i$, with the imaginary part $-2 < 0$. So $z^2$ is not a Pick function, and by the theorem stated after @eq:mmon-pick the square is not operator monotone on $(-1, 1)$. A direct reason: if it were, then @eq:mmon-series with $f'(0) = 0$ would make $t^2$ constant.
:::

::: answer chk:mmon-uses
1. $\sqrt t = \dfrac1\pi\displaystyle\int_0^\infty \frac{1}{\sqrt s}\,\frac{t}{t + s} \, ds$ for $t > 0$.
2. If $A$ and $B$ commute, then $A \mathbin{\sigma_f} B = Af(A^{-1}B) = A \cdot A^{-r}B^r = A^{1 - r}B^r$. Here we use a common orthonormal eigenbasis of $A$ and $B$ from @thm:spec-commuting.
3. The matrix $X = A^{1/2} - B^{1/2}$ is Hermitian, so $\operatorname{tr}(X^2) = \operatorname{tr}(X^*X) \ge 0$. Since $\operatorname{tr}(B^{1/2}A^{1/2}) = \operatorname{tr}(A^{1/2}B^{1/2})$,
$$ 0 \le \operatorname{tr}(X^2) = \operatorname{tr} A - 2\operatorname{tr}(A^{1/2}B^{1/2}) + \operatorname{tr} B . $$
This is the claim. The number $\operatorname{tr}(A^{1/2}B^{1/2})$ is real, since the other terms are real.
:::

## Exercises

::: solution exr:mmon-rank-one
1. For $a \ne b$, $f[a, b] = (-1/a + 1/b)/(a - b) = \bigl((a - b)/(ab)\bigr)/(a - b) = 1/(ab)$. Also $f'(a) = 1/a^2$ fits this formula. So $L_f = ww^{\mathsf T}$ with $w = (1/\lambda_1, \dots, 1/\lambda_n)$, a matrix of rank one.
2. Write $t/(1 + t) = 1 - 1/(1 + t)$. For $a \ne b$, $f[a, b] = \bigl(-1/(1 + a) + 1/(1 + b)\bigr)/(a - b) = 1/((1 + a)(1 + b))$, and $f'(a) = 1/(1 + a)^2$ fits. So $L_f = ww^{\mathsf T}$ with $w_i = 1/(1 + \lambda_i)$.

In both cases $f$ has a continuous derivative, and $z^*ww^{\mathsf T}z = \lvert w^{\mathsf T}z \rvert^2 \ge 0$ for $z \in \mathbb{C}^n$. So all Loewner matrices are positive semidefinite, of every size $n$, and @thm:mmon-loewner-matrix shows that both functions are operator monotone.

For $f(t) = 1/t$ we get $f[a, b] = -1/(ab)$, so
$$ L_f(1, 2) = -\begin{pmatrix} 1 & 1/2 \\ 1/2 & 1/4 \end{pmatrix} . $$
The diagonal entry $f'(1) = -1$ is negative. By @thm:mmon-loewner-matrix with $n = 1$, the function is not monotone of order $1$. Indeed $1 \le 2$ but $1/1 > 1/2$.
:::

::: solution exr:mmon-log-integral
For $s > 0$ put $h_s(t) = 1/(1 + s) - 1/(t + s)$. The map $\varphi(t) = t + s$ sends $(-s, \infty)$ onto $(0, \infty)$. By part 1 of @prop:mmon-examples and part 4 of @lem:mmon-rules, $-1/(t + s)$ is operator monotone on $(-s, \infty)$. So it is operator monotone on the smaller interval $(0, \infty)$, since $H_n((0, \infty)) \subseteq H_n((-s, \infty))$. By part 1 of @lem:mmon-rules, $h_s$ is operator monotone on $(0, \infty)$.

In the same way, $1/(t + s)$ is operator convex on $(0, \infty)$ by part 5 of @prop:mmon-examples and part 4 of @lem:mmon-rules. So $-h_s = 1/(t + s) - 1/(1 + s)$ is operator convex. For fixed $t$ the function $s \mapsto h_s(t)$ is continuous on $(0, \infty)$, and its integral converges to $\log t$ by @eq:mmon-log-integral. By @lem:mmon-integral, $\log t$ is operator monotone on $(0, \infty)$, and $-\log t = \int_0^\infty (-h_s(t)) \, ds$ is operator convex. So $\log t$ is operator concave.

The map $\varphi(t) = 1 + t$ has $a = 1 > 0$ and sends $(-1, \infty)$ onto $(0, \infty)$. By part 4 of @lem:mmon-rules, $\log(1 + t)$ is operator monotone on $(-1, \infty)$.
:::

::: solution exr:mmon-loewner-form
1. We have $g_{1/3}(t) = t/(\tfrac13 + \tfrac23 t) = 3t/(1 + 2t)$ and $g_{2/3}(t) = t/(\tfrac23 + \tfrac13 t) = 3t/(2 + t)$. So
$$ \tfrac12 g_{1/3}(t) + \tfrac12 g_{2/3}(t) = \frac{3t}{2}\cdot\frac{(2 + t) + (1 + 2t)}{(1 + 2t)(2 + t)} = \frac{9t(1 + t)}{2(1 + 2t)(2 + t)} = f(t) . $$
2. The functions $g_{1/3}$ and $g_{2/3}$ lie in $\mathcal{K}$ by @ex:mmon-members. By part 1 of @lem:mmon-rules, $f$ is operator monotone. It is positive, and $f(1) = \tfrac12 + \tfrac12 = 1$. So $f \in \mathcal{K}$. The integrator $\alpha = \tfrac12 u_{1/3} + \tfrac12 u_{2/3}$ is nondecreasing, with $\alpha(0) = 0$ and $\alpha(1) = 1$. The Riemann-Stieltjes sums are linear in the integrator, so $\int_0^1 h \, d\alpha = \tfrac12 h(\tfrac13) + \tfrac12 h(\tfrac23)$ for each continuous $h$, by the formula after @eq:mmon-step. With $h(\lambda) = g_\lambda(t)$ this gives @eq:mmon-loewner.
3. $f(3) = 9 \cdot 3 \cdot 4/(2 \cdot 7 \cdot 5) = 54/35 \approx 1.543$, and $1 \le 54/35 \le 3$. As $t \to \infty$, $g_{1/3}(t) \to \tfrac32$ and $g_{2/3}(t) \to 3$, so $f(t) \to \tfrac94$.
:::

::: solution exr:mmon-root-derivative
1. The matrix $A$ is diagonal, so we take $U = I$ and the points $\lambda_1 = 1$, $\lambda_2 = 4$. By @ex:mmon-loewner-examples, $f[a, b] = 1/(\sqrt a + \sqrt b)$, so $L = \begin{pmatrix} 1/2 & 1/3 \\ 1/3 & 1/4 \end{pmatrix}$. Then
$$ Df(A)[H] = L \circ H = \begin{pmatrix} 0 & 1/3 \\ 1/3 & 0 \end{pmatrix} . $$
2. Let $\alpha_1, \dots, \alpha_r$ be the distinct eigenvalues of $A$ and $P_k$ the projections of @thm:mmon-daleckii-krein. Then $A^{1/2} = \sum_k \sqrt{\alpha_k}\,P_k$, and $P_jP_k = 0$ for $j \ne k$, $P_k^2 = P_k$. So
$$ A^{1/2}X + XA^{1/2} = \sum_{k, l} \bigl(\sqrt{\alpha_k} + \sqrt{\alpha_l}\bigr)f[\alpha_k, \alpha_l]\,P_kHP_l = \sum_{k, l} P_kHP_l = H , $$
since $(\sqrt a + \sqrt b)f[a, b] = 1$ for all $a, b > 0$ and $\sum_k P_k = I$.
3. Here $A^{1/2} = \operatorname{diag}(1, 2)$. Then $A^{1/2}X = \begin{pmatrix} 0 & 1/3 \\ 2/3 & 0 \end{pmatrix}$ and $XA^{1/2} = \begin{pmatrix} 0 & 2/3 \\ 1/3 & 0 \end{pmatrix}$. Their sum is $H$.
:::

::: solution exr:mmon-exp
Let $f(t) = e^t$, and take $x \ne y$ in $J$. Put $d = x - y$ and $m = (x + y)/2$. Then $e^x - e^y = e^m(e^{d/2} - e^{-d/2}) = 2e^m\sinh(d/2)$, and so
$$ f'(x)f'(y) - f[x, y]^2 = e^{x + y} - e^{x + y}\Bigl(\frac{2\sinh(d/2)}{d}\Bigr)^2 = e^{x + y}\Bigl(1 - \Bigl(\frac{\sinh u}{u}\Bigr)^2\Bigr) , $$
with $u = \lvert d \rvert/2 > 0$. Here we use that $\sinh$ is odd, so $\sinh(d/2)/(d/2) = \sinh u/u$. The function $\sinh u - u$ is $0$ at $u = 0$ and has the derivative $\cosh u - 1 > 0$ for $u > 0$. So $\sinh u > u$ for $u > 0$, by @thm:mean-value. Thus $\sinh u/u > 1$, and the determinant is negative. By part 1 of @cor:mmon-order-two, $e^t$ is not monotone of order $2$ on $J$.
:::

::: solution exr:mmon-affine
Step 1: $f$ is concave. Let $c \in \mathbb{R}$. The restriction of $f$ to $(c, \infty)$ is operator monotone, since $H_n((c, \infty)) \subseteq H_n(\mathbb{R})$. The map $\varphi(t) = t + c$ sends $(0, \infty)$ onto $(c, \infty)$, with $a = 1 > 0$. By part 4 of @lem:mmon-rules, $t \mapsto f(t + c)$ is operator monotone on $(0, \infty)$. By part 1 of @thm:mmon-concave it is concave there, so $f$ is concave on $(c, \infty)$. Any two points $x, y$ lie in some $(c, \infty)$, so $f$ is concave on $\mathbb{R}$.

Step 2: $f$ is convex. The map $\varphi(t) = -t$ has $a = -1 < 0$. By part 4 of @lem:mmon-rules, $F(t) = -f(-t)$ is operator monotone on $\mathbb{R}$. By Step 1, $F$ is concave. So $t \mapsto f(-t) = -F(t)$ is convex. Then $f$ is convex too, since $-\bigl((1 - s)x + sy\bigr) = (1 - s)(-x) + s(-y)$.

Step 3: $f$ is affine. By Steps 1 and 2, $f((1 - s)x + sy) = (1 - s)f(x) + sf(y)$ for all $x, y$ and $s \in [0, 1]$. Put $a = f(0)$ and $b = f(1) - f(0)$. For $0 \le t \le 1$, the point $t = (1 - t) \cdot 0 + t \cdot 1$ gives $f(t) = a + bt$. For $t > 1$, the point $1 = (1 - 1/t) \cdot 0 + (1/t) \cdot t$ gives $f(1) = (1 - 1/t)f(0) + f(t)/t$, so $f(t) = f(0) + t(f(1) - f(0)) = a + bt$. For $t < 0$, put $s = 1/(1 - t) \in (0, 1)$. Then $0 = st + (1 - s) \cdot 1$, so $f(0) = sf(t) + (1 - s)f(1)$, and
$$ f(t) = \frac{f(0) - (1 - s)f(1)}{s} = (1 - t)f(0) + tf(1) = a + bt . $$
Finally $f$ is nondecreasing, since it is monotone of order $1$. So $b = f(1) - f(0) \ge 0$.
:::

::: solution exr:mmon-power-large
1. Let $f(t) = t^r$. Suppose that $f$ is operator monotone on $(0, \infty)$. By part 1 of @thm:mmon-concave it is operator concave, so it is concave. Then $f(2) \ge \tfrac12 f(1) + \tfrac12 f(3)$, that is, $f(2) - f(1) \ge f(3) - f(2)$. By @thm:mean-value, $f(2) - f(1) = f'(\xi_1)$ and $f(3) - f(2) = f'(\xi_2)$ with $1 < \xi_1 < 2 < \xi_2 < 3$. But $f'(t) = rt^{r - 1}$ is increasing for $r > 1$, so $f'(\xi_1) < f'(\xi_2)$. This is a contradiction.
2. For $0 < y < 1$,
$$ \det L_f(1, y) = f'(1)f'(y) - f[1, y]^2 = r^2y^{r - 1} - \Bigl(\frac{1 - y^r}{1 - y}\Bigr)^2 . $$
As $y \to 0$, the first term tends to $0$, since $r - 1 > 0$, and the second tends to $1$. So the determinant tends to $-1$, and it is negative for small $y > 0$. By part 1 of @cor:mmon-order-two, $t^r$ is not monotone of order $2$ on $(0, \infty)$.
3. For $r = 2$, $\det L_f(1, y) = 4y - (1 + y)^2 = -(1 - y)^2$, which is negative for every $y \ne 1$.
:::

::: solution exr:mmon-block-convex
1. In the matrix $\begin{pmatrix} I & A \\ A & A^2 \end{pmatrix}$ the corner $I$ is positive definite, and $A^2 - A^*I^{-1}A = A^2 - A^2 = 0 \succeq 0$, since $A^* = A$. By part 1 of @thm:psdm-block the block matrix is positive semidefinite. If $A \succ 0$, the corner $A$ of the second matrix is positive definite, and $A^{-1} - I^*A^{-1}I = 0$. So that block matrix is positive semidefinite too.
2. Positive semidefinite matrices form a convex cone, by @prop:psdm-cone. So
$$ (1 - s)\begin{pmatrix} I & A \\ A & A^2 \end{pmatrix} + s\begin{pmatrix} I & B \\ B & B^2 \end{pmatrix} = \begin{pmatrix} I & C \\ C & (1 - s)A^2 + sB^2 \end{pmatrix} \succeq 0 . $$
The corner $I$ is positive definite and $C$ is Hermitian, so part 1 of @thm:psdm-block gives $(1 - s)A^2 + sB^2 \succeq C^2$. If $A, B \succ 0$, then $C \succ 0$, and in the same way
$$ \begin{pmatrix} C & I \\ I & (1 - s)A^{-1} + sB^{-1} \end{pmatrix} \succeq 0 , $$
with the positive definite corner $C$. Part 1 of @thm:psdm-block gives $(1 - s)A^{-1} + sB^{-1} \succeq C^{-1}$.
3. The first inequality is @eq:mmon-convex for $t^2$ and all $A, B \in H_n$, which is part 4 of @prop:mmon-examples. The second is @eq:mmon-convex for $1/t$ on $(0, \infty)$, which is part 5. The second block matrix needs the invertible corner $A$, so it works only for positive definite matrices. The first needs only the corner $I$, so it works on all of $\mathbb{R}$.
:::

::: solution exr:mmon-dual
1. Let $f \in \mathcal{K}$ and $0 \prec A \preceq B$. By part 2 of @prop:psdm-order-rules, $B^{-1} \preceq A^{-1}$, so $f(B^{-1}) \preceq f(A^{-1})$. Both matrices are positive definite, since $f > 0$. By part 2 of @prop:psdm-order-rules again, $f(A^{-1})^{-1} \preceq f(B^{-1})^{-1}$. If $A = \sum_i a_iu_iu_i^*$, then $f(A^{-1}) = \sum_i f(1/a_i)u_iu_i^*$ and $f(A^{-1})^{-1} = \sum_i u_iu_i^*/f(1/a_i) = f^*(A)$. So $f^*(A) \preceq f^*(B)$, and $f^*$ is operator monotone. It is positive, and $f^*(1) = 1/f(1) = 1$. So $f^* \in \mathcal{K}$. Finally $f^{**}(t) = 1/f^*(1/t) = 1/(1/f(t)) = f(t)$.
2. $g_\lambda^*(t) = 1/g_\lambda(1/t) = t\bigl(\lambda + (1 - \lambda)/t\bigr) = (1 - \lambda) + \lambda t$. So the dual of $g_\lambda$ is affine. Also $(\sqrt t)^* = 1/\sqrt{1/t} = \sqrt t$.
3. $h^*(t) = 1/h(1/t) = f(1/t)/(1/t) = tf(1/t) = t/f^*(t)$.
4. Put $X = A^{-1/2}BA^{-1/2}$. Then $X^{-1} = A^{1/2}B^{-1}A^{1/2}$, and $(A^{-1})^{-1/2} = A^{1/2}$. So @eq:mmon-mean gives $A^{-1} \mathbin{\sigma_f} B^{-1} = A^{-1/2}f(X^{-1})A^{-1/2}$. Its inverse is
$$ A^{1/2}f(X^{-1})^{-1}A^{1/2} = A^{1/2}f^*(X)A^{1/2} = A \mathbin{\sigma_{f^*}} B . $$
:::

::: solution exr:mmon-means-order
1. Part 1 of @prop:mmon-means with $\lambda = \tfrac12$ gives $\bigl(\tfrac12 A^{-1} + \tfrac12 B^{-1}\bigr)^{-1} = 2(A^{-1} + B^{-1})^{-1} = 2(A : B)$.
2. For $t > 0$, $(1 - \sqrt t)^2 \ge 0$ gives $2\sqrt t \le 1 + t$. So $\sqrt t \le \tfrac12(1 + t)$, and $2t/(1 + t) = \sqrt t \cdot 2\sqrt t/(1 + t) \le \sqrt t$. The three functions $g_{1/2}$, $\sqrt t$ and $\tfrac12(1 + t)$ lie in $\mathcal{K}$ by @ex:mmon-members, and their means are $2(A : B)$, $A \mathbin{\#} B$ and $\tfrac12(A + B)$, by part 1 and the remarks after @def:mmon-mean. Part 5 of @prop:mmon-means gives @eq:psdm-means.
3. By @lem:mmon-quotient, $f$ is differentiable at $1$ and $c = k(1)$ lies in $[0, 1]$. The function $-k$ is operator monotone, so $k$ is nonincreasing. For $t > 1$ we have $k(t) \le c$ and $t - 1 > 0$. For $t < 1$ we have $k(t) \ge c$ and $t - 1 < 0$. In both cases $f(t) - 1 = (t - 1)k(t) \le (t - 1)c$. So $f(t) \le h(t) = (1 - c) + ct$, also at $t = 1$. The function $h$ is positive on $(0, \infty)$, operator monotone since $c \ge 0$, and $h(1) = 1$. So $h \in \mathcal{K}$. By part 5 of @prop:mmon-means,
$$ A \mathbin{\sigma_f} B \preceq A^{1/2}\bigl((1 - c)I + cA^{-1/2}BA^{-1/2}\bigr)A^{1/2} = (1 - c)A + cB . $$
4. For $\sqrt t$, $c = \tfrac12$, and part 3 gives $A \mathbin{\#} B \preceq \tfrac12(A + B)$ again. For $g_\lambda$, $g_\lambda'(1) = \lambda/(\lambda + (1 - \lambda))^2 = \lambda$. So part 3 gives $\bigl((1 - \lambda)A^{-1} + \lambda B^{-1}\bigr)^{-1} \preceq (1 - \lambda)A + \lambda B$.
:::

::: solution exr:mmon-lean-log
Mathlib proves that the logarithm of the continuous functional calculus is monotone on strictly positive elements. The result is `CFC.log_le_log` in the file `Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/ExpLog/Order.lean`. Its hypotheses are `a ≤ b` and that `a` is strictly positive. For matrices, `Matrix.PosDef.isStrictlyPositive` turns positive definiteness into this second hypothesis.

Two scopes are needed. The scope `MatrixOrder` gives the Loewner order on matrices, where `A ≤ B` means that `B - A` is positive semidefinite. The scope `Matrix.Norms.L2Operator` gives matrices the operator norm, and with it the structure of a C*-algebra that the continuous functional calculus needs. The scope `ComplexOrder` orders the complex numbers, which the definition of `PosDef` uses.

```lean
import Mathlib.Analysis.Matrix.Order
import Mathlib.Analysis.SpecialFunctions.ContinuousFunctionalCalculus.ExpLog.Order

open Matrix
open scoped ComplexOrder MatrixOrder Matrix.Norms.L2Operator

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- The matrix logarithm keeps the Loewner order on positive definite
matrices. The order `A ≤ B` means that `B - A` is positive semidefinite. -/
theorem matrix_log_le_log {A B : Matrix n n ℂ} (hA : A.PosDef) (hAB : A ≤ B) :
    CFC.log A ≤ CFC.log B :=
  CFC.log_le_log hAB hA.isStrictlyPositive
```

The Mathlib proof does not use the integral formula of @exr:mmon-log-integral in this form. It uses the monotonicity of the powers $t^r$ for $0 < r < 1$ and the limit $(t^r - 1)/r \to \log t$ as $r \to 0$, with a closed set of monotone functions.

This proof was checked with Lean 4 and Mathlib on our test machine.
:::

::: solution exr:mmon-power-convex
1. Let $1 < r < 2$ and $q = r - 1 \in (0, 1)$. Multiply @eq:mmon-powers for $t^q$ by $t$. The factor $t$ does not depend on $s$, so it moves into the integral over each $[\varepsilon, R]$ and into the limit:
$$ t^r = c_q\int_0^\infty s^{q - 1}\,\frac{t^2}{t + s} \, ds , \qquad \frac{t^2}{t + s} = t - s + \frac{s^2}{t + s} . $$
The identity holds since $(t - s)(t + s) + s^2 = t^2$. For fixed $s > 0$ the function $t - s$ is operator convex by the last claim of @lem:mmon-rules. The function $1/(t + s)$ is operator convex on $(0, \infty)$ by part 5 of @prop:mmon-examples and part 4 of @lem:mmon-rules. So $h_s(t) = s^{q - 1}(t - s) + s^{q + 1}/(t + s)$ is operator convex on $(0, \infty)$ by part 1 of @lem:mmon-rules. It is continuous in $s$, and its integral converges. By @lem:mmon-integral and $c_q > 0$, $t^r$ is operator convex on $(0, \infty)$.
2. Let $-1 < r < 0$ and $q = 1 + r \in (0, 1)$. Divide @eq:mmon-powers for $t^q$ by $t$:
$$ t^r = c_q\int_0^\infty \frac{s^{q - 1}}{t + s} \, ds . $$
Each $s^{q - 1}/(t + s)$ is operator convex on $(0, \infty)$, as in part 1, and continuous in $s$. By @lem:mmon-integral, $t^r$ is operator convex.
3. For $r = 0$ and $r = 1$ the function is affine. For $r = 2$ this is part 4 of @prop:mmon-examples, and for $r = -1$ it is part 5.
:::

::: solution exr:mmon-cube-not-convex
1. The entries $a_{11} = 1$ and $\det A = 2 - 1 = 1$ are positive, and $b_{11} = 1$, $\det B = 3 - 1 = 2$ are positive. So both matrices are positive definite. Put $C = \tfrac12(A + B) = \begin{pmatrix} 1 & -1 \\ -1 & 5/2 \end{pmatrix}$. Then
$$ A^2 = \begin{pmatrix} 2 & -3 \\ -3 & 5 \end{pmatrix}, \quad A^3 = \begin{pmatrix} 5 & -8 \\ -8 & 13 \end{pmatrix}, \quad B^2 = \begin{pmatrix} 2 & -4 \\ -4 & 10 \end{pmatrix}, \quad B^3 = \begin{pmatrix} 6 & -14 \\ -14 & 34 \end{pmatrix} , $$
$$ C^2 = \begin{pmatrix} 2 & -7/2 \\ -7/2 & 29/4 \end{pmatrix}, \qquad C^3 = \begin{pmatrix} 11/2 & -43/4 \\ -43/4 & 173/8 \end{pmatrix} . $$
So $\tfrac12(A^3 + B^3) = \begin{pmatrix} 11/2 & -11 \\ -11 & 47/2 \end{pmatrix}$ and $M = \begin{pmatrix} 0 & -1/4 \\ -1/4 & 15/8 \end{pmatrix}$.
2. The matrix $M$ has the determinant $-\tfrac1{16} < 0$. For $x = (15, 2)$ we get $x^{\mathsf T}Mx = 2 \cdot (-\tfrac14) \cdot 30 + \tfrac{15}{8} \cdot 4 = -\tfrac{15}{2} < 0$. So @eq:mmon-convex fails for $t^3$ with $s = \tfrac12$ and $A, B \in H_2((0, \infty))$. Thus $t^3$ is not convex of order $2$ on $(0, \infty)$. It is convex of order $1$ there, since its second derivative $6t$ is positive.
3. $\tfrac12(A^2 + B^2) = \begin{pmatrix} 2 & -7/2 \\ -7/2 & 15/2 \end{pmatrix}$, so $\tfrac12(A^2 + B^2) - C^2 = \begin{pmatrix} 0 & 0 \\ 0 & 1/4 \end{pmatrix}$. This is $\tfrac14(A - B)^2$, as in the proof of part 4 of @prop:mmon-examples with $s = \tfrac12$, since $A - B = -\operatorname{diag}(0, 1)$.
4. Let $A, B \in H_2((0, \infty))$ commute, and let $0 \le s \le 1$. By @thm:spec-commuting they have a common orthonormal eigenbasis $u_1, u_2$, with $Au_i = a_iu_i$ and $Bu_i = b_iu_i$, where $a_i, b_i > 0$. Then
$$ (1 - s)A^3 + sB^3 - \bigl((1 - s)A + sB\bigr)^3 = \sum_{i = 1}^2 \Bigl((1 - s)a_i^3 + sb_i^3 - \bigl((1 - s)a_i + sb_i\bigr)^3\Bigr)u_iu_i^* . $$
Each coefficient is at least $0$, since $t^3$ is convex on $(0, \infty)$. So the difference is positive semidefinite.
:::

::: solution exr:mmon-norm-bound
1. Write $X = \sum_i \lambda_iu_iu_i^*$ with an orthonormal eigenbasis. Then $\lVert Xx \rVert^2 = \sum_i \lambda_i^2\lvert u_i^*x \rvert^2 \le \max_i\lambda_i^2\,\lVert x \rVert^2$, with equality for the eigenvector of the largest $\lvert \lambda_i \rvert$. So $\lVert X \rVert = \max_i\lvert \lambda_i \rvert$. Also $x^*Xx = \sum_i \lambda_i\lvert u_i^*x \rvert^2$ lies between $-\lVert X \rVert\,\lVert x \rVert^2$ and $\lVert X \rVert\,\lVert x \rVert^2$, so $-\lVert X \rVert I \preceq X \preceq \lVert X \rVert I$. If $-cI \preceq X \preceq cI$, then $-c \le u_i^*Xu_i = \lambda_i \le c$ for each $i$, so $\lVert X \rVert \le c$.
2. Put $\theta = (y - x)/(y - x + h) \in (0, 1)$. A short computation gives
$$ x + h = \theta x + (1 - \theta)(y + h) , \qquad y = (1 - \theta)x + \theta(y + h) . $$
Concavity gives $\varphi(x + h) \ge \theta\varphi(x) + (1 - \theta)\varphi(y + h)$ and $\varphi(y) \ge (1 - \theta)\varphi(x) + \theta\varphi(y + h)$. The sum is $\varphi(x + h) + \varphi(y) \ge \varphi(x) + \varphi(y + h)$, which is the claim.
3. The restriction of $f$ to $(0, \infty)$ is operator monotone there, so it is continuous and concave on $(0, \infty)$ by part 1 of @thm:mmon-concave. Also $f$ is nondecreasing on $[0, \infty)$. If $\varepsilon = 0$ or $b = 0$, the claim is an equality. Let $b, \varepsilon > 0$ and $0 < \delta < b$. Part 2 with $x = \delta$, $y = b$ and $h = \varepsilon$ gives
$$ f(b + \varepsilon) - f(b) \le f(\delta + \varepsilon) - f(\delta) \le f(\delta + \varepsilon) - f(0) . $$
As $\delta \to 0$, $f(\delta + \varepsilon) \to f(\varepsilon)$ by continuity at $\varepsilon > 0$.
4. Put $\varepsilon = \lVert A - B \rVert$ and $c = f(\varepsilon) - f(0) \ge 0$. By part 1, $A - B \preceq \varepsilon I$, so $A \preceq B + \varepsilon I$, and both matrices lie in $H_n([0, \infty))$. So $f(A) \preceq f(B + \varepsilon I)$. Write $B = \sum_i b_iu_iu_i^*$. By part 3,
$$ f(B + \varepsilon I) = \sum_i f(b_i + \varepsilon)u_iu_i^* \preceq \sum_i \bigl(f(b_i) + c\bigr)u_iu_i^* = f(B) + cI . $$
So $f(A) - f(B) \preceq cI$. Since $\lVert B - A \rVert = \lVert A - B \rVert$, the same argument gives $f(B) - f(A) \preceq cI$. Part 1 gives $\lVert f(A) - f(B) \rVert \le c$.
5. The function $\sqrt t$ is operator monotone on $[0, \infty)$ by part 3 of @prop:mmon-examples, with $f(0) = 0$. The function $\log(1 + t)$ is operator monotone on $(-1, \infty)$ by @exr:mmon-log-integral, so on $[0, \infty)$, with $f(0) = 0$. Part 4 gives both inequalities.
:::

::: solution exr:mmon-gap
1. Here $f'(x) = 1 + 3x^2$ and $f[x, y] = 1 + q$ with $q = x^2 + xy + y^2$, by part 3 of @lem:mmon-divided. Then
$$ f'(x)f'(y) - f[x, y]^2 = (x - y)^2 + 9x^2y^2 - q^2 = (x - y)^2 + (3xy - q)(3xy + q) . $$
Here $3xy - q = -(x - y)^2$ and $3xy + q = x^2 + 4xy + y^2$. So the determinant is $(x - y)^2(1 - x^2 - 4xy - y^2)$.
2. We have $f' > 0$. By part 1 of @cor:mmon-order-two, $f$ is monotone of order $2$ on $(-a, a)$ if and only if the determinant of part 1 is at least $0$ for all $x, y \in (-a, a)$. Note that
$$ x^2 + 4xy + y^2 = \tfrac32(x + y)^2 - \tfrac12(x - y)^2 \le \tfrac32(x + y)^2 . $$
If $a \le 1/\sqrt6$ and $x, y \in (-a, a)$, then $\lvert x + y \rvert < 2a$, so $x^2 + 4xy + y^2 < 6a^2 \le 1$, and the determinant is at least $0$. If $a > 1/\sqrt6$, choose $b$ with $1/\sqrt6 < b < a$, and put $y = b$, $x = b - \eta$ with small $\eta > 0$. As $\eta \to 0$, the factor $1 - x^2 - 4xy - y^2$ tends to $1 - 6b^2 < 0$. So for small $\eta$ the determinant is negative, and $f$ is not monotone of order $2$.
3. The formulas of part 1 give $f[-h, 0] = f[0, h] = f[-h, h] = 1 + h^2$, $f'(\pm h) = 1 + 3h^2$ and $f'(0) = 1$. So
$$ L = \begin{pmatrix} 1 + 3h^2 & 1 + h^2 & 1 + h^2 \\ 1 + h^2 & 1 & 1 + h^2 \\ 1 + h^2 & 1 + h^2 & 1 + 3h^2 \end{pmatrix} , \qquad Lv = 2h^2\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} . $$
So $v^{\mathsf T}Lv = 2h^2(1 - 2 + 1) = 0$ and $Lv \ne 0$. Let $w = (1, 1, 1)$. Then $w^{\mathsf T}Lv = 6h^2$, and $w^{\mathsf T}Lw = 9 + 12h^2$ is the sum of all entries. For real $t$,
$$ (v + tw)^{\mathsf T}L(v + tw) = 12h^2t + (9 + 12h^2)t^2 . $$
With $t = -h^2/(9 + 12h^2)$ this is $11h^2t < 0$. So $L$ is not positive semidefinite.
4. Let $0 < a \le 1/\sqrt6$. By part 2, $f$ is monotone of order $2$ on $(-a, a)$. Take $0 < h < a$. By part 3 and @thm:mmon-loewner-matrix, $f$ is not monotone of order $3$ on $(-a, a)$. Now let $(p, q)$ be a bounded open interval, and let $\varphi(t) = -a + 2a(t - p)/(q - p)$, which sends $(p, q)$ onto $(-a, a)$. By part 4 of @lem:mmon-rules, $f \circ \varphi$ is monotone of order $2$ on $(p, q)$. If it were monotone of order $3$, the same part with the inverse map $\varphi^{-1}$ would make $f = (f \circ \varphi) \circ \varphi^{-1}$ monotone of order $3$ on $(-a, a)$. So the classes of order $2$ and $3$ differ on every bounded open interval.
:::

::: solution exr:mmon-unique
For a nondecreasing $\alpha$ with $\alpha(0) = 0$ and $\alpha(1) = 1$, the variation $V_0^1(\alpha)$ is $\alpha(1) - \alpha(0) = 1$, since the sums in its definition telescope. The Riemann-Stieltjes sums are linear in the integrand and in the integrator, so the integrals are linear in both.

1. For $\lvert u \rvert < 1$ we have $t = 1/(1 + u) > 0$ and $1/t = 1 + u$. So
$$ g_\lambda(t) = \frac{1}{\lambda/t + (1 - \lambda)} = \frac{1}{\lambda(1 + u) + 1 - \lambda} = \frac{1}{1 + \lambda u} . $$
2. Fix $u$ with $\lvert u \rvert < 1$, and put $S_N(\lambda) = \sum_{m = 0}^N (-u)^m\lambda^m$. For $0 \le \lambda \le 1$,
$$ \Bigl\lvert \frac{1}{1 + \lambda u} - S_N(\lambda) \Bigr\rvert = \frac{\lvert \lambda u \rvert^{N + 1}}{\lvert 1 + \lambda u \rvert} \le \frac{\lvert u \rvert^{N + 1}}{1 - \lvert u \rvert} . $$
Put $M_m(\alpha) = \int_0^1 \lambda^m \, d\alpha$. By part 1 of @prop:bv-rs-bound and $V_0^1(\alpha) = 1$, the integral $\int_0^1 S_N \, d\alpha = \sum_{m = 0}^N M_m(\alpha)(-u)^m$ tends to $\int_0^1 d\alpha(\lambda)/(1 + \lambda u)$ as $N \to \infty$. So, with $F(u) = \int_0^1 g_\lambda(1/(1 + u)) \, d\alpha(\lambda)$,
$$ F(u) = \sum_{m = 0}^\infty (-1)^mM_m(\alpha)\,u^m \qquad (\lvert u \rvert < 1) . $$
The same holds for $\beta$. By the hypothesis the two sums agree on $(-1, 1)$. By @cor:ps-uniqueness, $(-1)^mM_m(\alpha) = (-1)^mM_m(\beta)$ for all $m$.
3. By part 2 and linearity, $\int_0^1 p \, d\alpha = \int_0^1 p \, d\beta$ for every polynomial $p$. Let $h$ be continuous and $\varepsilon > 0$. By @thm:weierstrass-approximation there is a polynomial $p$ with $\lvert h - p \rvert < \varepsilon$ on $[0, 1]$. By part 1 of @prop:bv-rs-bound,
$$ \Bigl\lvert \int_0^1 h \, d\alpha - \int_0^1 h \, d\beta \Bigr\rvert \le \Bigl\lvert \int_0^1 (h - p) \, d\alpha \Bigr\rvert + \Bigl\lvert \int_0^1 (h - p) \, d\beta \Bigr\rvert \le 2\varepsilon . $$
Since $\varepsilon$ is arbitrary, the two integrals are equal.
4. Let $g_\mu = (1 - s)f_1 + sf_2$ with $f_1, f_2 \in \mathcal{K}$ and $0 < s < 1$. By @thm:mmon-loewner, with $f_i(1) = 1$, there are integrators $\alpha_1$ and $\alpha_2$ with $f_i(t) = \int_0^1 g_\lambda(t) \, d\alpha_i(\lambda)$. Put $\gamma = (1 - s)\alpha_1 + s\alpha_2$. It is nondecreasing, with $\gamma(0) = 0$ and $\gamma(1) = 1$, and $\int_0^1 g_\lambda(t) \, d\gamma = g_\mu(t) = \int_0^1 g_\lambda(t) \, du_\mu$ for all $t > 0$, by the formula after @eq:mmon-step. By part 3, $\int_0^1 h \, d\gamma = h(\mu)$ for every continuous $h$.

Take $h(\lambda) = (\lambda - \mu)^2$. Then $(1 - s)\int_0^1 h \, d\alpha_1 + s\int_0^1 h \, d\alpha_2 = h(\mu) = 0$. Both integrals are at least $0$ by part 2 of @prop:bv-rs-bound, so both are $0$.

Now let $h$ be any continuous function on $[0, 1]$, and let $\varepsilon > 0$. Choose $\delta > 0$ with $\lvert h(\lambda) - h(\mu) \rvert \le \varepsilon$ for $\lvert \lambda - \mu \rvert \le \delta$, and put $M = 2\max\lvert h \rvert/\delta^2$. For $\lvert \lambda - \mu \rvert > \delta$ we have $\lvert h(\lambda) - h(\mu) \rvert \le 2\max\lvert h \rvert \le M(\lambda - \mu)^2$. So
$$ -\varepsilon - M(\lambda - \mu)^2 \le h(\lambda) - h(\mu) \le \varepsilon + M(\lambda - \mu)^2 \qquad (0 \le \lambda \le 1) . $$
Integrate against $\alpha_i$ with part 2 of @prop:bv-rs-bound. Since $\int_0^1 d\alpha_i = 1$ and $\int_0^1 (\lambda - \mu)^2 \, d\alpha_i = 0$, we get $\bigl\lvert \int_0^1 h \, d\alpha_i - h(\mu) \bigr\rvert \le \varepsilon$. So $\int_0^1 h \, d\alpha_i = h(\mu)$. With $h(\lambda) = g_\lambda(t)$ this gives $f_i(t) = g_\mu(t)$ for all $t > 0$. So $f_1 = f_2 = g_\mu$, and $g_\mu$ is an extreme point of $\mathcal{K}$.
:::
