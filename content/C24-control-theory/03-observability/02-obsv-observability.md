---
title: States that look the same
---

A car moves on a line with the place $x_1$ and the speed $x_2$, so $x_1' = x_2$ and $x_2' = u$. A camera records the place $y = x_1$ for one second, and we know the push $u$. Can we compute the speed at the start? The derivative $y' = x_2$ gives it at once, but a measured $y$ has errors, and a derivative of measured data is not reliable. This section answers the question in general, and it gives a formula for the start that uses integrals of $y$ and no derivatives.

## Observability

In this chapter the system is
$$ x' = Ax + Bu , \qquad y = Cx + Du , $$ {#eq:obsv-system}
with real matrices $A$ of size $n \times n$, $B$ of size $n \times m$, $C$ of size $p \times n$ and $D$ of size $p \times m$. The vector $y(t) \in \mathbb{R}^p$ is the output, the part of the state that we measure, together with a direct effect of the control. Let $u$ be an admissible control on $[0, T]$ (@def:fbck-admissible). By @prop:lsys-exp-derivative the matrix $e^{A(t - s)}$ solves $\partial_t \Phi = A \Phi$ with the value $I$ at $t = s$, so it is the principal matrix of @prop:fbck-linear. The variation of constants @eq:fbck-variation then gives the solution with $x(0) = x^0$ and its output:
$$ y(t) = C e^{At} x^0 + \int_0^t C e^{A(t - s)} B u(s) \, ds + D u(t) . $$ {#eq:obsv-output}
We write $y(\cdot \,; x^0, u)$ for this function on $[0, T]$.

::: definition def:obsv-observable (Observable pair) {lean="none: no Lean tie is planned"}
The system @eq:obsv-system is observable if there is a time $T > 0$ with this property: for each admissible control $u$ on $[0, T]$ and each two starts $x^0 \ne \tilde x^0$, the outputs $y(\cdot \,; x^0, u)$ and $y(\cdot \,; \tilde x^0, u)$ differ at some point of $[0, T]$. This property is the **observability** of the system.
:::

The two starts are compared under the same control, and the condition must hold for each control. By @eq:obsv-output the difference of the two outputs is
$$ y(t; x^0, u) - y(t; \tilde x^0, u) = C e^{At} (x^0 - \tilde x^0) , $$ {#eq:obsv-difference}
and the control has gone. So observability does not depend on $B$, $D$ or $u$, only on $C$ and $A$, and we also say that the pair $(C, A)$ is observable. The difference is a continuous function, so "differ at some point" and "differ on an interval" mean the same here.

Three objects describe the starts that the output cannot tell apart. The observability matrix of the pair is the matrix of size $np \times n$
$$ \mathcal{O}(C, A) = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix} . $$ {#eq:obsv-matrix}
Its kernel $N(C, A) = \ker \mathcal{O}(C, A)$ is the **unobservable subspace** of the pair. For $T > 0$ the **observability Gramian** is the $n \times n$ matrix
$$ M_T = \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} C e^{At} \, dt . $$ {#eq:obsv-gramian}
The integrand is continuous, so $M_T$ exists, and it is symmetric. Since $(e^{At})^{\mathsf T} = e^{A^{\mathsf T} t}$,
$$ z^{\mathsf T} M_T z = \int_0^T \bigl| C e^{At} z \bigr|^2 \, dt \ge 0 \qquad \text{for all } z \in \mathbb{R}^n , $$ {#eq:obsv-gramian-form}
so $M_T$ is [[positive-semidefinite|positive semidefinite]].

## The rank test

The theorem describes $N(C, A)$ in four ways. The first way uses the powers $CA^k$, the second way uses the outputs on $[0, T]$, the third way uses the Gramian, and the fourth way uses only invariant subspaces.

::: theorem thm:obsv-kalman (Kalman rank condition for observability) {lean="none: no Lean tie is planned"}
Let $T > 0$. Then
$$ \ker M_T = \ker \mathcal{O}(C, A) = \{ z \in \mathbb{R}^n : C e^{At} z = 0 \text{ for all } t \in [0, T] \} , $$ {#eq:obsv-kernels}
and $N(C, A)$ is the largest [[invariant-subspace|invariant subspace]] of $A$ in $\ker C$: it is invariant under $A$, it lies in $\ker C$, and it contains each subspace with these two properties. In particular $N(C, A)$ does not depend on $T$. These statements are equivalent:

(a) The pair $(C, A)$ is observable.

(b) For each $T > 0$, each admissible control $u$ on $[0, T]$ and each two starts, equal outputs on $[0, T]$ imply equal starts.

(c) The matrix $\mathcal{O}(C, A)$ has the rank $n$.

(d) The Gramian $M_T$ is invertible for one $T > 0$.

(e) The Gramian $M_T$ is invertible for each $T > 0$.
:::

::: proof
Let $K_T$ be the set on the right of @eq:obsv-kernels.

Step 1: $\ker M_T = K_T$. Let $M_T z = 0$. Then $z^{\mathsf T} M_T z = 0$, and by @eq:obsv-gramian-form the continuous function $|C e^{At} z|^2$ has the integral $0$ on $[0, T]$. So it is $0$ on $[0, T]$, and $z \in K_T$. Conversely, let $z \in K_T$. For each $w \in \mathbb{R}^n$,
$$ w^{\mathsf T} M_T z = \int_0^T \bigl( C e^{At} w \bigr)^{\mathsf T} C e^{At} z \, dt = 0 , $$
so $M_T z = 0$.

Step 2: $K_T = \ker \mathcal{O}(C, A)$. Let $z \in K_T$ and put $g(t) = C e^{At} z$. By @prop:lsys-exp-derivative, $g$ has the derivatives $g^{(k)}(t) = C A^k e^{At} z$, and they are continuous. Since $g = 0$ on $[0, T]$, all derivatives vanish on $(0, T)$. Let $t \to 0$: by continuity $C A^k z = 0$ for each $k \ge 0$, and in particular for $k \le n - 1$. Conversely, let $CA^k z = 0$ for $k = 0, \dots, n - 1$. By the theorem of Cayley and Hamilton (@thm:minp-cayley-hamilton), $A^n$ is a linear combination of $I, A, \dots, A^{n-1}$. Multiply by $A$ again and again: each power $A^k$ with $k \ge n$ is such a combination too. So $C A^k z = 0$ for all $k \ge 0$, and
$$ C e^{At} z = \sum_{k=0}^{\infty} \frac{t^k}{k!} C A^k z = 0 \qquad \text{for all } t \in \mathbb{R} . $$
So $z \in K_T$. This proves @eq:obsv-kernels. The middle set does not depend on $T$, so the three sets are the same for each $T > 0$.

Step 3: the largest invariant subspace. Write $N = N(C, A)$. The first block of $\mathcal{O}(C, A)$ is $C$, so $N \subseteq \ker C$. Let $z \in N$. Step 2 showed that $CA^k z = 0$ for all $k \ge 0$. Then $C A^k (Az) = C A^{k+1} z = 0$ for all $k$, so $Az \in N$, and $N$ is invariant under $A$. Now let $V$ be a subspace with $AV \subseteq V$ and $V \subseteq \ker C$. For $z \in V$ each $A^k z$ is in $V$, so $C A^k z = 0$, and $z \in N$. So $V \subseteq N$.

Step 4: the equivalences. Let $T > 0$, let $u$ be an admissible control on $[0, T]$, and let $x^0$ and $\tilde x^0$ be two starts. By @eq:obsv-difference the outputs are equal on $[0, T]$ if and only if $x^0 - \tilde x^0 \in K_T = N$. This condition contains neither $T$ nor $u$. So (a) holds if and only if $N = 0$, and (b) holds if and only if $N = 0$. By Step 1 and Step 2, $\ker M_T = N$ for each $T > 0$, so (d) and (e) hold if and only if $N = 0$. Finally (c) says that $\ker \mathcal{O}(C, A) = N$ is $0$.
:::

So the definition with "for some $T > 0$" gives the same property as "for each $T > 0$". One time serves for all starts and all controls, and a short record is as good as a long one. The price of a short record is the size of the errors, as the next result shows.

::: example ex:obsv-car (The speed of a car from its places)
Take the car with $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Then $CA = \begin{bmatrix} 0 & 1 \end{bmatrix}$, so $\mathcal{O}(C, A) = I$ and the pair is observable. Since $A^2 = 0$, $e^{At} = I + tA$ and $C e^{At} = \begin{bmatrix} 1 & t \end{bmatrix}$. So
$$ M_T = \int_0^T \begin{bmatrix} 1 & t \\ t & t^2 \end{bmatrix} dt = \begin{bmatrix} T & T^2/2 \\ T^2/2 & T^3/3 \end{bmatrix} , $$
and $\det M_T = T^4/3 - T^4/4 = T^4/12$.
For $T = 1$,
$$ M_1 = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1/3 \end{bmatrix} , \qquad M_1^{-1} = \begin{bmatrix} 4 & -6 \\ -6 & 12 \end{bmatrix} . $$
:::

## The start from the output

The proof of @thm:obsv-kalman also gives a formula. Multiply @eq:obsv-output by $e^{A^{\mathsf T} t} C^{\mathsf T}$ and integrate: the terms with $x^0$ give $M_T x^0$. To measure errors of the output we use the space $L^2(0, T; \mathbb{R}^p)$ of the measurable functions $e : [0, T] \to \mathbb{R}^p$ with $\lVert e \rVert_2^2 = \int_0^T |e(t)|^2 \, dt < \infty$, the Lebesgue [[lp-space|space]] of N6 with the exponent $2$ and with values in $\mathbb{R}^p$.

::: proposition prop:obsv-reconstruction (Recovery of the start) {lean="none: no Lean tie is planned"}
Let $(C, A)$ be observable, let $T > 0$, and let $u$ be an admissible control on $[0, T]$. Put
$$ z(t) = y(t) - \int_0^t C e^{A(t - s)} B u(s) \, ds - D u(t) , $$
the output minus the known effect of the control. Then
$$ x^0 = M_T^{-1} \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} z(t) \, dt . $$ {#eq:obsv-recover}
Let the measured output be $y + e$ with an error $e \in L^2(0, T; \mathbb{R}^p)$ and $\lVert e \rVert_2 \le \delta$, and let $\hat x^0$ be the value of @eq:obsv-recover with $y + e$ in place of $y$. Then
$$ |\hat x^0 - x^0| \le \frac{\delta}{\sqrt{\lambda_{\min}(M_T)}} , $$ {#eq:obsv-error-bound}
where $\lambda_{\min}(M_T) > 0$ is the least eigenvalue of $M_T$. For each $\delta > 0$ there is an error $e$ with $\lVert e \rVert_2 = \delta$ for which equality holds.
:::

::: proof
By @eq:obsv-output, $z(t) = C e^{At} x^0$. So
$$ \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} z(t) \, dt = \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} C e^{At} \, dt \, x^0 = M_T x^0 , $$
and $M_T$ is invertible by @thm:obsv-kalman. This is @eq:obsv-recover.

For functions $f, g \in L^2(0, T; \mathbb{R}^p)$ put $\langle f, g \rangle = \int_0^T f(t)^{\mathsf T} g(t) \, dt$. This integral exists, because $|f^{\mathsf T} g| \le (|f|^2 + |g|^2)/2$ at each point. If $\lVert g \rVert_2 = 0$, then $g = 0$ almost everywhere, and $\langle f, g \rangle = 0$. Let $\lVert g \rVert_2 > 0$. For each real $\mu$,
$$ 0 \le \lVert f - \mu g \rVert_2^2 = \lVert f \rVert_2^2 - 2 \mu \langle f, g \rangle + \mu^2 \lVert g \rVert_2^2 , $$
and this quadratic polynomial in $\mu$ has no two real zeros, so its discriminant is $\le 0$. In both cases $|\langle f, g \rangle| \le \lVert f \rVert_2 \lVert g \rVert_2$, the inequality of Cauchy and Schwarz. With $g$ a constant unit vector it shows that each entry of $e$ is integrable, so the integrals below exist.

The formula is linear in $y$, so $w = \hat x^0 - x^0 = M_T^{-1} \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} e(t) \, dt$. Put $g(t) = C e^{At} w$. Then $\lVert g \rVert_2^2 = w^{\mathsf T} M_T w$ by @eq:obsv-gramian-form, and
$$ w^{\mathsf T} M_T w = \int_0^T w^{\mathsf T} e^{A^{\mathsf T} t} C^{\mathsf T} e(t) \, dt = \langle g, e \rangle \le \sqrt{w^{\mathsf T} M_T w} \; \delta . $$
So $w^{\mathsf T} M_T w \le \delta^2$. By the theorem of Rayleigh (@thm:rayleigh), $w^{\mathsf T} M_T w \ge \lambda_{\min}(M_T) |w|^2$, and $\lambda_{\min}(M_T) > 0$ because $M_T$ is positive semidefinite and invertible. So $|w|^2 \le \delta^2 / \lambda_{\min}(M_T)$, which is @eq:obsv-error-bound.

For the equality, write $\lambda = \lambda_{\min}(M_T)$, let $v$ be a unit eigenvector with $M_T v = \lambda v$, and put $e(t) = \delta \lambda^{-1/2} C e^{At} v$. Then $\lVert e \rVert_2^2 = \delta^2 \lambda^{-1} v^{\mathsf T} M_T v = \delta^2$, and
$$ w = M_T^{-1} \, \delta \lambda^{-1/2} M_T v = \delta \lambda^{-1/2} v , $$
so $|w| = \delta / \sqrt{\lambda}$.
:::

The worst error is itself an output of the system, from the start $\delta \lambda^{-1/2} v$. The data $y + e$ are then the exact output of the start $x^0 + \delta \lambda^{-1/2} v$. So each method that is exact for exact data makes the same error here.

::: example ex:obsv-car-error (The car with an error in the data)
Take the car of @ex:obsv-car with $T = 1$ and $u = 0$, and let the camera record $y(t) = 2t$. Then
$$ \int_0^1 \begin{bmatrix} 1 \\ t \end{bmatrix} 2t \, dt = \begin{bmatrix} 1 \\ 2/3 \end{bmatrix} , $$
and @eq:obsv-recover gives $x^0 = M_1^{-1} (1, 2/3) = (0, 2)$, the place $0$ and the speed $2$. Now let the camera add the constant error $e = 1$, with $\lVert e \rVert_2 = 1$. The integral of $\begin{bmatrix} 1 & t \end{bmatrix}^{\mathsf T}$ is $(1, 1/2)$, so the error of the result is $M_1^{-1} (1, 1/2) = (1, 0)$: the place is wrong by $1$ and the speed is right. The eigenvalues of $M_1$ are $(4 \pm \sqrt{13})/6$, so
$$ \lambda_{\min}(M_1) = \frac{4 - \sqrt{13}}{6} \approx 0.06574 , \qquad \frac{1}{\sqrt{\lambda_{\min}(M_1)}} \approx 3.900 . $$
An error of the size $1$ can move the start by up to $3.900$. The worst direction is the eigenvector $v \approx (0.4719, -0.8817)$, the place too large and the speed too small. This start gives the output $0.4719 - 0.8817 t$, which changes its sign in the record, and its norm $\sqrt{\lambda_{\min}(M_1)} \approx 0.2564$ is the least of all unit starts. @fig:obsv-error shows the bound for other lengths of the record.
:::

::: figure fig:obsv-error {fig=c24-obsv-error width=0.6}
The bound $1/\sqrt{\lambda_{\min}(M_T)}$ of @eq:obsv-error-bound for the car of @ex:obsv-car, against the length $T$ of the record. The dot marks $T = 1$ with the value $3.900$.
:::

The test needs all $n$ blocks of $\mathcal{O}(C, A)$, and the formula needs observability. Without it, the Gramian is singular and different starts give the same data.

::: example ex:obsv-speed-only (A camera that sees only the speed)
Take the same car with $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$, a meter for the speed. Then $CA = \begin{bmatrix} 0 & 0 \end{bmatrix}$, the matrix $\mathcal{O}(C, A)$ has the rank $1$, and $N(C, A)$ is the span of $e_1$. Here $C e^{At} = \begin{bmatrix} 0 & 1 \end{bmatrix}$ and
$$ M_T = \begin{bmatrix} 0 & 0 \\ 0 & T \end{bmatrix} , $$
which is singular for each $T$. Two cars with the places $0$ and $5$ and the same speed give the same output. No formula can recover the place, and @eq:obsv-recover does not exist.
:::

::: check chk:obsv-observability
1. Compute $M_2$ and $\det M_2$ for the car of @ex:obsv-car.
2. Is the pair $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$, $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ observable?
3. What is $N(C, A)$ when $C = 0$? Which part of @thm:obsv-kalman shows it at once?
:::
