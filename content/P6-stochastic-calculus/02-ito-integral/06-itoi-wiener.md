---
title: "Wiener integrals"
---

When the integrand is a deterministic function, the integral is a Gaussian variable. These integrals came before Itô's: Paley, Wiener and Zygmund defined $\int f \, dB$ for deterministic $f$ in 1933.

Let $f \in L^2([0, \infty))$ be a Borel function. It is progressive, and $\int_0^t f^2 \, ds < \infty$, so $f \cdot B$ is defined by Section 2.5. Its bracket $\int_0^t f(s)^2 \, ds$ is bounded by $\lVert f \rVert_2^2$, so $f \cdot B \in \mathbb{H}^2$ (@prop:qvs-h2-bracket), and the **Wiener integral** $\int_0^\infty f \, dB = (f \cdot B)_\infty$ has the second moment $\lVert f \rVert_2^2$.

::: proposition prop:itoi-wiener-gaussian (Wiener integrals are Gaussian)
For $f_1, \dots, f_m \in L^2([0, \infty))$, the vector $(\int f_1 \, dB, \dots, \int f_m \, dB)$ is Gaussian with mean $0$ and the covariances
$$ \operatorname{Cov}\Bigl( \int_0^\infty f_i \, dB, \int_0^\infty f_j \, dB \Bigr) = \int_0^\infty f_i(s) f_j(s) \, ds . $$ {#eq:itoi-wiener-covariance}
So $f \mapsto \int f \, dB$ is a linear isometry from $L^2([0, \infty))$ onto a closed subspace of $L^2(\mathbb{P})$ that consists of Gaussian variables. The process $\int_0^t f \, dB$ is Gaussian with independent increments.
:::

::: proof
For step functions $f_i = \sum_k c_{ik} \mathbf{1}_{(t_k, t_{k+1}]}$ on a common partition, $\int f_i \, dB = \sum_k c_{ik} \Delta_k$ by @cor:itoi-isometry, and the increments $\Delta_k$ are independent and Gaussian (@prop:brown-increments). So the vector is Gaussian, and its covariance is @eq:itoi-wiener-covariance.

Step functions are dense in $L^2([0, \infty))$ (@thm:lsp-dense). Take step functions $f_i^n \to f_i$ in $L^2$. By the isometry, $Y_i^n = \int f_i^n \, dB \to Y_i = \int f_i \, dB$ in $L^2(\mathbb{P})$, and the covariances converge to @eq:itoi-wiener-covariance. For $u \in \mathbb{R}^m$, $|e^{ix} - e^{iy}| \le |x - y|$ gives
$$ \mathbb{E} e^{i \sum_i u_i Y_i} = \lim_n \mathbb{E} e^{i \sum_i u_i Y_i^n} = \lim_n e^{-\frac12 \sum_{i, j} u_i u_j \int f_i^n f_j^n} = e^{-\frac12 \sum_{i, j} u_i u_j \int f_i f_j} , $$
and @prop:chf-vector-uniqueness, part 1, shows that the vector is Gaussian. The image of the isometry is complete, hence closed. For disjoint intervals $(s_1, t_1], \dots, (s_r, t_r]$, the increments of $\int_0^t f \, dB$ are the integrals of the functions $f \mathbf{1}_{(s_i, t_i]}$, which are orthogonal in $L^2$. So the increments form a Gaussian vector with a diagonal covariance matrix. Its characteristic function is the product of those of the coordinates, and @prop:chf-vector-uniqueness, part 2, shows that the increments are independent.
:::

Let $(h_n)$ be an orthonormal basis of $L^2([0, 1])$. By @prop:itoi-wiener-gaussian, the variables $Z_n = \int_0^1 h_n \, dB$ are independent and $N(0, 1)$. By @thm:hilb-parseval, $\mathbf{1}_{[0, t]} = \sum_n \bigl( \int_0^t h_n \bigr) h_n$ in $L^2$, and the isometry gives
$$ B_t = \int_0^1 \mathbf{1}_{[0, t]} \, dB = \sum_n \Bigl( \int_0^t h_n(s) \, ds \Bigr) Z_n \quad \text{in } L^2(\mathbb{P}). $$ {#eq:itoi-haar-series}
With the basis $1$, $\sqrt2 \cos(k \pi s)$ ($k \ge 1$), this is Wiener's series @eq:bmc-wiener-series of P4, Chapter 10, read backward. There the $Z_n$ are given and the series builds $B$, while here $B$ is given and its coefficients are Wiener integrals. With the Haar system $1$, $\psi_{j,k}$ of @prop:hilb-haar-complete, the functions $\int_0^t \psi_{j,k}$ are tents, and the series is Lévy's construction by midpoints (@thm:brown-levy-construction) from P3. The terms with $j < n$ span the step functions $V_n$, so the partial sum over them is the polygon through the values of $B$ at the points $m 2^{-n}$ (@fig:itoi-wiener).

::: figure fig:itoi-wiener {fig=p6-itoi-wiener width=0.95}
(a) The Haar functions $\psi_{0,0}$, $\psi_{1,0}$ and $\psi_{1,1}$. (b) A Brownian path and the partial sums of @eq:itoi-haar-series over $1$ and the $\psi_{j,k}$ with $j < n$ for $n = 1$, $3$ and $6$, the polygons through the path at $2$, $8$ and $64$ equal steps.
:::

::: example ex:itoi-wiener-pair (Two integrals with variance $1/3$)
By @prop:itoi-wiener-gaussian, $\int_0^1 s \, dB_s$ is $N(0, 1/3)$. By @exr:itoi-parts, $\int_0^1 B_s \, ds = B_1 - \int_0^1 s \, dB_s = \int_0^1 (1 - s) \, dB_s$, so it is $N(0, 1/3)$ as well, and @eq:itoi-wiener-covariance gives the covariance $\int_0^1 s(1 - s) \, ds = 1/6$. The tests of `examples/P6/itointegral` confirm the three values from $20000$ paths.
:::

The step in @exr:itoi-parts works for every continuous function $f$ of finite variation on $[0, t]$. Summation by parts gives
$$ \sum_{k=0}^{n-1} f(t_k) \Delta_k = f(t) B_t - \sum_{k=0}^{n-1} B(t_{k+1}) \bigl( f(t_{k+1}) - f(t_k) \bigr) . $$
The left side tends to $\int_0^t f \, dB$ in probability by @prop:itoi-riemann, and the last sum tends to the Stieltjes integral $\int_0^t B \, df$ for every path, by @thm:bv-rs-exists. So
$$ \int_0^t f \, dB = f(t) B_t - \int_0^t B_s \, df(s) $$ {#eq:itoi-pwz}
almost surely. The right side is defined path by path, and this is how Paley, Wiener and Zygmund first defined the integral. For $f$ in $C^1$, $df(s) = f'(s) \, ds$. The formula needs $f$ of finite variation. For $f = B$, Section 2.1 showed that the sums for $\int_0^t B \, dB$ have different limits for different points in the intervals, so $\int B \, dB$ is not a Stieltjes integral.

::: example ex:itoi-ou (The Ornstein-Uhlenbeck process)
For $x \in \mathbb{R}$ let
$$ X_t = e^{-t} x + \int_0^t e^{-(t - s)} \, dB_s = e^{-t} x + e^{-t} \int_0^t e^s \, dB_s . $$ {#eq:itoi-ou}
By @prop:itoi-wiener-gaussian, $X$ is a Gaussian process with mean $e^{-t} x$. For $s \le t$,
$$ \operatorname{Cov}(X_s, X_t) = e^{-s-t} \int_0^s e^{2r} \, dr = \frac{e^{-|t - s|} (1 - e^{-2 \min(s, t)})}{2} . $$ {#eq:itoi-ou-covariance}
From $x = 1$, the mean at $t = 1$ is $e^{-1} = 0.3679$ and the variance is $(1 - e^{-2})/2 = 0.4323$ (@fig:itoi-ou). Now let $X_0$ be $N(0, 1/2)$ and independent of $B$, and replace $x$ by $X_0$. Then $X$ is Gaussian with mean $0$ and covariance $e^{-s-t}/2 + e^{-|t - s|}(1 - e^{-2s})/2 = e^{-|t - s|}/2$ for $s \le t$. This is the stationary Ornstein-Uhlenbeck process of @def:gpr-ou with $\lambda = 1$ and $\sigma^2 = 1/2$. Chapter 5 shows that $X$ solves $dX_t = -X_t \, dt + dB_t$.
:::

::: figure fig:itoi-ou {fig=p6-itoi-ou width=0.95}
Five paths of the Ornstein-Uhlenbeck process from $x = 1$ on $[0, 3]$, with the mean $e^{-t}$ and the band of two standard deviations $\pm 2 ((1 - e^{-2t})/2)^{1/2}$ around it.
:::

The formula @eq:itoi-ou gives an exact sampler. Over a step of the length $h$, $X_{t+h} = e^{-h} X_t + \int_t^{t+h} e^{-(t+h-s)} \, dB_s$, and the last term is $N(0, (1 - e^{-2h})/2)$ and independent of $\mathcal{F}_t$. The function `OUPath` of `examples/P6/itointegral` uses this step, so its samples have the right law for every step size.

::: example ex:itoi-bridge (A bridge built forward in time)
For $0 \le t < 1$ let
$$ X_t = (1 - t) \int_0^t \frac{dB_s}{1 - s} . $$
For each $t < 1$, the integrand $\mathbf{1}_{[0, t]}(s)/(1 - s)$ is in $L^2([0, \infty))$, so by @prop:itoi-wiener-gaussian $X$ is a centered Gaussian process. For $T < T' < 1$ the integrals on $[0, T]$ and on $[0, T']$ agree on $[0, T]$ by @prop:itoi-stopping, so they define one continuous process on $[0, 1)$, and the paths of $X$ are continuous there. For $s \le t < 1$, @eq:itoi-wiener-covariance gives
$$ \operatorname{Cov}(X_s, X_t) = (1 - s)(1 - t) \int_0^s \frac{dr}{(1 - r)^2} = (1 - s)(1 - t) \frac{s}{1 - s} = \min(s, t) - st , $$
the covariance of the Brownian bridge of @def:gpr-bridge. The variance $t(1 - t)$ tends to $0$ as $t \to 1$. Chapter 5 shows that $X_t \to 0$ almost surely, so that $X$ with $X_1 = 0$ is a Brownian bridge, and that $X$ solves the equation $dX_t = -X_t/(1 - t) \, dt + dB_t$. The bridge $B_t - t B_1$ of P4 uses the end value $B_1$, while $X_t$ uses only the path up to the time $t$, so $X$ is adapted.
:::

::: check chk:itoi-wiener
1. Find the law of $\int_0^2 (1 + s) \, dB_s$.
2. Are $B_1$ and $\int_0^1 (1 - 2s) \, dB_s$ independent?
:::
