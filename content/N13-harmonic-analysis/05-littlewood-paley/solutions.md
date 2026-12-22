---
title: Solutions
---

## Check your understanding

::: answer chk:hlp-opening
1. $r(2) = r(4) = r(8) = 1$ and $r(3) = r(5) = r(6) = 2$. So $\lVert f \rVert_4^4 = 3 + 3 \cdot 4 = 15$.
2. $1 + 3 = 2 + 2$, so $r(4) = 3$. The sum no longer determines the pair.
3. At $x = 0$ all $N$ terms are $1$, and $|f_N| \le N$ everywhere. There is no bound, because $\lVert f_N \rVert_\infty / \lVert f_N \rVert_2 = \sqrt N$.
:::

::: answer chk:hlp-khinchin
1. $|3r_1 + 4r_2|$ has the values $7$ and $1$, each with the measure $\frac12$. The integral is $4$, and $\frac{5}{\sqrt2} = 3.536$ is smaller, as it must be for $A_1 = \frac{1}{\sqrt2}$.
2. By @eq:hlp-fourth-moment the condition is $\sigma^4 = \sum a_j^4$, that is, $\sum_{i \ne j} a_i^2 a_j^2 = 0$. So at most one $a_j$ is not $0$.
3. No. For $N$ equal terms $a_j = 1$ the sup is $N$, and the root of the sum of squares is $\sqrt N$.
:::

::: answer chk:hlp-decomposition
1. For $|\xi| = 2^j$ only in $\Delta_j$, with the factor $\hat\psi(1) = 1$. For $|\xi| = 3$ in $\Delta_1$ and $\Delta_2$. The factors are $\hat\psi(\frac32) = \hat\Phi(\frac32) = \frac12$ and $\hat\psi(\frac34) = 1 - \hat\Phi(\frac32) = \frac12$.
2. The product of the symbols is $0$ at every $\xi$, because the open sets $2^{i-1} < |\xi| < 2^{i+1}$ and $2^{j-1} < |\xi| < 2^{j+1}$ are disjoint.
3. $\Delta_j f(0) = \int |y|^{ib} \, 2^j \psi(2^j y) \, dy = 2^{-ijb} c(b)$ with $c(b) = \int |y|^{ib} \psi(y) \, dy$. The substitution $y = e^s$ shows that $c$ is, up to a scale, the Fourier transform of $2 \psi(e^s) e^s$. This is an integrable function of $s$ that is not $0$, so $c(b) \ne 0$ for some $b$. For this $b$ we have $|f| \le 1$, but $Sf(0) = \infty$. Since $\Delta_j f(x) = 2^{-ijb} \Delta_0 f(2^j x)$ and $\Delta_0 f$ is continuous, also $Sf(x) = \infty$ for every $x$, by the terms with $j \to -\infty$. So part 1 fails for $p = \infty$.
:::

::: answer chk:hlp-sharp
1. $S_I = \frac12 (1 + i M_a H M_{-a})$. The symbol is $\frac12 \big( 1 + i \cdot (-i) \operatorname{sgn}(\xi - a) \big)$, which is $1$ for $\xi > a$ and $0$ for $\xi < a$.
2. If the intervals leave a set of positive measure free, a function with its frequencies there has the left side $0$. For $p = 2$ there is a lower bound exactly if the intervals cover almost all of $\mathbb{R}$, and then both sides are equal with $C_2 = 1$.
3. The step from $D_j$ to $\Delta_j f + \Delta_{j+1} f$. One octave holds many intervals $[j, j+1)$, so the same piece of $f$ would stand in the list many times, and the sum of the squares would be too large.
:::

::: answer chk:hlp-vector-maximal
1. $|f_i| \le \sup_j |f_j|$ for each $i$, so $Mf_i \le M(\sup_j |f_j|)$. Take the sup over $i$.
2. @eq:hmx-weighted-strong needs an exponent larger than $1$. For $r = 1$ there is only the weak bound.
3. $\sum_j \int (M 1_{E_j})^p \, dx \le C \, \big| \bigcup_j E_j \big|$.
:::

::: answer chk:hlp-g-function
1. With $v = 4\pi s t$ it is $\frac{4\pi^2 s^2}{16 \pi^2 s^2} \int_0^\infty v e^{-v} \, dv = \frac14$.
2. The extension of $f_\lambda$ is $u(\lambda x, \lambda t)$. The substitution $t \mapsto \frac t\lambda$ gives $g(f_\lambda)(x) = g(f)(\lambda x)$.
3. Here $u(x, t) = \frac2\pi \arctan \frac xt$ and $\partial_t u = - \frac2\pi \frac{x}{x^2 + t^2}$. So $g(\operatorname{sgn})(x)^2 = \frac{4}{\pi^2} \int_0^\infty \frac{x^2 \, t}{(x^2 + t^2)^2} \, dt = \frac{2}{\pi^2}$ for $x \ne 0$. So $g(\operatorname{sgn}) = \frac{\sqrt2}{\pi}$ for $x \ne 0$ and $g(\operatorname{sgn})(0) = 0$.
:::

::: answer chk:hlp-norms
1. $2\pi R \le C_1 R$. So the power $R^{|\beta|}$ is correct, and $C_1 \ge 2\pi$.
2. By @eq:hlp-sign the pieces have a constant sup on an interval of length about $2^{-j}$. So $\lVert \Delta_j f \rVert_2$ has the size $2^{-j/2}$, and the sum in @eq:hlp-sobolev-pieces converges exactly for $s < \frac12$.
3. For $s = \gamma$ we know only that each term $2^{2j\gamma} \lVert \Delta_j f \rVert_2^2$ is bounded, and the sum of infinitely many bounded terms can be $\infty$.
:::

::: answer chk:hlp-lacunary
1. In @eq:hlp-difference: $V_j - S_{2^j}$ sees only one octave, and each octave belongs to only one $j$. It works for $S_{3^j}$. We compare it with $V_l$ for $2^l \le 3^j < 2^{l+1}$. The difference sees only the frequencies in $2^l \le |k| < 2^{l+1}$, and no octave holds two powers of $3$.
2. $\frac{(j+1)^2}{j^2} \to 1$, so no $q > 1$ is a lower bound for all these quotients.
3. The conjugate function and the square function are not bounded on $L^1(\mathbb{T})$. The bound @eq:hlp-lacunary is false for $p = 1$, because the norm of $S_N$ on $L^1(\mathbb{T})$ is $\lVert D_N \rVert_1$, which tends to $\infty$.
:::

::: answer chk:hlp-computing
1. For a constant only the mean is not $0$. For $(-1)^i$ only $c_{n/2}$ is not $0$, and $\frac n2 = 2^{m-1}$. So only the last piece, $j = m - 1$, is not $0$.
2. $(2^{-6})^{3/2} = 2^{-9}$, about $0.002$.
3. No. A function with $|f(x) - f(y)| \le C |x - y|^{3/2}$ has the derivative $0$ and is constant. The exponent $\frac32$ says here that $f'$ is in $C^{0,1/2}$.
:::

## Exercises

::: solution exr:hlp-three-frequencies
The frequencies $1$ and $8$ are powers of $2$, and $3$ lies in two octaves with the factors $\frac12$ (@chk:hlp-decomposition). So
$$ \Delta_0 f = \cos 2\pi x , \quad \Delta_1 f = \Delta_2 f = \tfrac12 \cos 6\pi x , \quad \Delta_3 f = \cos 16\pi x , $$
and $\Delta_j f = 0$ for $j \ge 4$. The sum of the squares is $\cos^2 2\pi x + \frac12 \cos^2 6\pi x + \cos^2 16\pi x$.
:::

::: solution exr:hlp-low-symbol
By @eq:hlp-telescope with $j = 3$ and $i \to -\infty$ it is $\hat\Phi(\frac\xi4)$, the symbol of $\Delta_{<3}$. It is $1$ for $0 < |\xi| \le 4$ and $0$ for $|\xi| \ge 8$. In between it decreases from $1$ to $0$.
:::

::: solution exr:hlp-khinchin-two
We have $\int_0^1 r_i r_j \, dt = 0$ for $i \ne j$ and $r_j^2 = 1$. So
$$ \int_0^1 \Big| \sum_j a_j r_j \Big|^2 dt = \sum_{i,j} a_i \overline{a_j} \int_0^1 r_i r_j \, dt = \sum_j |a_j|^2 . $$
:::

::: solution exr:hlp-dilation
With $z = 2y$ we get $\Delta_j f_2(x) = \int f(2x - 2y) \, 2^{jn} \psi(2^j y) \, dy = \int f(2x - z) \, 2^{(j-1)n} \psi(2^{j-1} z) \, dz$. So $\Delta_j f_2(x) = (\Delta_{j-1} f)(2x)$. The sum of the squares over all $j \in \mathbb{Z}$ does not change under a shift of $j$, so $S f_2(x) = (Sf)(2x)$.
:::

::: solution exr:hlp-fourth-moment
We have $\int F^4 = \sum a_i a_j a_k a_l \int r_i r_j r_k r_l$. The integral is $1$ if each index occurs an even number of times, and $0$ otherwise. If all four indices are equal, the terms give $\sum_j a_j^4$. If there are two different pairs, then $i$ is equal to one of the other three indices. The three cases together give $3 \sum_{i \ne k} a_i^2 a_k^2 = 3 \big( \sigma^4 - \sum_j a_j^4 \big)$. The sum is @eq:hlp-fourth-moment.

Hölder's inequality for $F^2 = |F|^{2/3} |F|^{4/3}$ with the exponents $\frac32$ and $3$ gives
$$ \sigma^2 \le \Big( \int |F| \Big)^{2/3} \Big( \int F^4 \Big)^{1/3} \le \lVert F \rVert_1^{2/3} (3 \sigma^4)^{1/3} . $$
So $\lVert F \rVert_1^{2/3} \ge 3^{-1/3} \sigma^{2/3}$, and $\lVert F \rVert_1 \ge \frac{\sigma}{\sqrt3}$. This constant $0.577$ is not far from the best one, $0.707$.
:::

::: solution exr:hlp-marcinkiewicz-zygmund
Take first a finite list $f_1, \dots, f_N$. For each $t$ the function $\sum_j r_j(t) \, Tf_j$ is $T \big( \sum_j r_j(t) f_j \big)$, because $T$ is linear. We use @eq:hlp-khinchin at the point $y$ with $a_j = Tf_j(y)$, Tonelli's theorem, the bound of $T$ for each $t$, Tonelli's theorem again, and @eq:hlp-khinchin at the point $x$:
$$ A_p^p \int \Big( \sum_j |Tf_j|^2 \Big)^{p/2} d\nu \le \int_0^1 \Big\lVert T \Big( \sum_j r_j(t) f_j \Big) \Big\rVert_p^p \, dt \le M^p \int \! \int_0^1 \Big| \sum_j r_j(t) f_j \Big|^p dt \, d\mu \le M^p B_p^p \int \Big( \sum_j |f_j|^2 \Big)^{p/2} d\mu . $$
The root of order $p$ is @eq:hlp-marcinkiewicz-zygmund for finite lists. For a sequence we apply it to the first $N$ functions, estimate the right side by the whole sequence, and let $N \to \infty$ with monotone convergence.
:::

::: solution exr:hlp-dual-square
Let $h$ be a simple function that is $0$ outside a set of finite measure, and let $\tilde\Delta_j = \Delta_{j-1} + \Delta_j + \Delta_{j+1}$. Let $m_j$ be the symbol of $\tilde\Delta_j$. It is $1$ where $\hat\psi(2^{-j}\xi) \ne 0$, so $\sum_j \hat\psi(2^{-j} \xi) \, m_j(\xi) = 1$ for $\xi \ne 0$. Since $f, h \in L^2$, Plancherel's theorem gives
$$ \int f \, \overline h \, dx = \sum_j \int \Delta_j f \, \overline{\tilde\Delta_j h} \, dx , \qquad \Big| \int f \, \overline h \, dx \Big| \le \int Sf \, \Big( \sum_j |\tilde\Delta_j h|^2 \Big)^{1/2} dx . $$
By Minkowski's inequality in $\ell^2$ the last root is at most $3 Sh$. By Hölder's inequality and the hypothesis the right side is at most $3 \lVert Sf \rVert_{p'} \lVert Sh \rVert_p \le 3K \lVert Sf \rVert_{p'} \lVert h \rVert_p$. Now use @lem:hip-converse.
:::

::: solution exr:hlp-gradient
We have $|\nabla f| \le \sum_l |\partial_l f|$, and by @eq:hlp-bernstein with $|\beta| = 1$ each $\lVert \partial_l f \rVert_p$ is at most $C R \lVert f \rVert_p$.

For the other direction let $\hat\theta(\xi) = \hat\psi(\frac\xi2) + \hat\psi(\xi) + \hat\psi(2\xi)$ and $\hat\theta_l(\xi) = \frac{\xi_l}{2\pi i |\xi|^2} \hat\theta(\xi)$. These functions are smooth, because $\hat\theta = 0$ near $0$, and they have compact support. So the $\theta_l$ are Schwartz functions. Since $\sum_l 2\pi i \xi_l \, \hat\theta_l(\xi) = \hat\theta(\xi)$ is $1$ on the support of $\hat\psi$, for $j = 0$ we get $\Delta_0 f = \sum_l \theta_l * \partial_l \Delta_0 f$. For all $j$ a dilation gives
$$ \Delta_j f = 2^{-j} \sum_{l=1}^n (\theta_l)_{2^{-j}} * \partial_l \Delta_j f , \qquad \lVert \Delta_j f \rVert_p \le 2^{-j} \sum_{l=1}^n \lVert \theta_l \rVert_1 \lVert \partial_l \Delta_j f \rVert_p . $$
So on one octave the operator $\nabla$ is the same as a multiplication by $2^j$, up to constants. For $\Delta_{<0} f$ only the first inequality holds.
:::

::: solution exr:hlp-sobolev-sup
By @eq:hlp-bernstein with the exponents $2$ and $\infty$, $\lVert \Delta_j f \rVert_\infty \le C 2^{jn/2} \lVert \Delta_j f \rVert_2$ for $j \ge 0$, and $\lVert \Delta_{<0} f \rVert_\infty \le C \lVert f \rVert_2$. The Cauchy-Schwarz inequality and @eq:hlp-sobolev-pieces give
$$ \sum_{j \ge 0} \lVert \Delta_j f \rVert_\infty \le C \sum_{j \ge 0} 2^{j(n/2 - s)} \cdot 2^{js} \lVert \Delta_j f \rVert_2 \le C \Big( \sum_{j \ge 0} 2^{j(n - 2s)} \Big)^{1/2} \Big( \sum_{j \ge 0} 2^{2js} \lVert \Delta_j f \rVert_2^2 \Big)^{1/2} \le C' \lVert f \rVert_{H^s} . $$
The geometric series converges for $s > \frac n2$. By @prop:hlp-decomposition $f$ is the sum of the pieces almost everywhere.
:::

::: solution exr:hlp-fs-small-p
*The parts.* Let $F \in L^1(\mathbb{R}^n)$, and let $Q_1, Q_2, \dots$ be the stopping cubes of $F$ at the height $\alpha$, with the union $\Omega$. By @eq:hmx-stopping the means of $F$ over the $Q_k$ lie in $(\alpha, 2^n \alpha]$. So $|\Omega| \le \frac1\alpha \lVert F \rVert_1$, and by @eq:hmx-stopping-outside $F \le \alpha$ almost everywhere outside $\Omega$. Let $g_j = f_j 1_{\Omega^c}$ and $b_j = f_j 1_\Omega$. As $Mf_j \le Mg_j + Mb_j$, Minkowski's inequality in $\ell^r$ shows that it is enough to prove @eq:hlp-fs-weak for the lists $(g_j)$ and $(b_j)$.

*Outside.* By the case $p = r$ of the theorem
$$ \int \sum_j (Mg_j)^r \, dx \le C \int_{\Omega^c} F^r \, dx \le C \alpha^{r-1} \lVert F \rVert_1 , $$
and Markov's inequality for the power $r$ gives @eq:hlp-fs-weak for $(g_j)$.

*Inside.* Let $\bar f_j$ be the mean of $|f_j|$ over $Q_k$ at the points of $Q_k$, and $0$ outside $\Omega$. Let $3Q_k$ be the cube with the same center and three times the side. We claim
$$ Mb_j(x) \le (1 + \sqrt n)^n \, M\bar f_j(x) \qquad \text{for } x \notin \bigcup_k 3Q_k . $$
Let the ball $B_\rho(x)$ meet $Q_k$, and let $s$ be the side of $Q_k$. As $x \notin 3Q_k$, we have $\rho > s$. So the diameter $\sqrt n \, s$ of $Q_k$ is less than $\sqrt n \, \rho$, and $Q_k$ lies in the ball $B'$ with the center $x$ and the radius $(1 + \sqrt n) \rho$. The functions $|f_j|$ and $\bar f_j$ have the same integral over $Q_k$. Hence
$$ \int_{B_\rho(x)} |b_j| \, dy \le \sum_{Q_k \subseteq B'} \int_{Q_k} |f_j| \, dy \le \int_{B'} \bar f_j \, dy \le |B'| \, M\bar f_j(x) , $$
and we divide by $|B_\rho(x)|$.

On $Q_k$ Minkowski's inequality for integrals bounds $\bar F = \big( \sum_j \bar f_j^{\,r} \big)^{1/r}$ by the mean of $F$ over $Q_k$, which is at most $2^n \alpha$. So $\int \bar F^r \, dx \le (2^n \alpha)^r |\Omega| \le 2^{nr} \alpha^{r-1} \lVert F \rVert_1$. As for the $g_j$, the case $p = r$ gives the weak bound for $(M\bar f_j)$, and by the claim it holds for $(Mb_j)$ outside $\bigcup 3Q_k$. This union has at most the measure $3^n |\Omega| \le \frac{3^n}{\alpha} \lVert F \rVert_1$. This proves @eq:hlp-fs-weak.

*Interpolation.* Let $1 < p < r$, let $f_1, \dots, f_N$ be such that $F \in L^p$, and let $e_j = \frac{f_j}{F}$ where $F > 0$ and $e_j = 0$ elsewhere. For $\varphi \in L^1 + L^r$ let
$$ T\varphi = \Big( \sum_{j=1}^N M(\varphi e_j)^r \Big)^{1/r} . $$
By Minkowski's inequality $T$ is sublinear. Since $\big( \sum_j |\varphi e_j|^r \big)^{1/r} \le |\varphi|$, @eq:hlp-fs-weak shows that $T$ is of weak type $(1, 1)$, and the case $p = r$ shows that $T$ is bounded on $L^r$. The constants depend only on $n$ and $r$. By @thm:hip-marcinkiewicz $\lVert T\varphi \rVert_p \le C \lVert \varphi \rVert_p$, and $\varphi = F$ gives @eq:hlp-fefferman-stein.
:::

::: solution exr:hlp-fs-one
Let $x \in [\frac{i-1}{N}, \frac iN)$. The interval with the center $x$ and the radius $\rho = \frac{|i - j| + 1}{N}$ contains $[\frac{j-1}{N}, \frac jN)$ up to end points. So $Mf_j(x) \ge \frac{1/N}{2\rho} = \frac{1}{2(|i - j| + 1)}$. Let $H_k = 1 + \frac12 + \dots + \frac1k$. Then
$$ \sum_{j=1}^N Mf_j(x) \ge \frac12 \Big( H_{N+1-i} + \sum_{m=2}^{i} \frac1m \Big) \ge \frac12 H_N > \frac12 \log N . $$
In the second step we replaced the $i - 1$ numbers $\frac12, \dots, \frac1i$ by the $i - 1$ numbers $\frac{1}{N+2-i}, \dots, \frac1N$, which are not larger.

So $\lVert \sum_j Mf_j \rVert_p \ge \frac12 \log N$, but $\lVert \sum_j |f_j| \rVert_p = 1$ for all $p$. No constant is large enough for all $N$.
:::

::: solution exr:hlp-sharp-endpoint
The function $D_0 f$ is in $L^2$ and has the transform $\hat f(\xi) 1_{\{1 \le |\xi| < 2\}}$. At $\xi = 1$ this has the limit $0$ from the left and $\hat f(1) \ne 0$ from the right. So no continuous function is equal to it almost everywhere. If $D_0 f$ were in $L^1$, its transform would be continuous. The smooth piece $\Delta_0 f = f * \psi$ is in $L^1$.

For the weak bound, $D_0$ is the sum of $S_{[1, 2)}$ and $S_{(-2, -1]}$. By @eq:hlp-interval $|D_0 f|$ is at most the sum of four terms $\frac12 |H M_{-c} f|$ with $c = \pm1, \pm2$. If $|D_0 f| > \alpha$, then $|H M_{-c} f| > \frac\alpha2$ for some $c$. So by @thm:hht-kolmogorov $|\{ |D_0 f| > \alpha \}| \le 4 \cdot \frac{18}{\alpha} \lVert f \rVert_1$ for $f \in L^1 \cap L^2$.
:::

::: solution exr:hlp-weierstrass
The series converges uniformly, so $W$ is bounded and continuous, and we can apply $\Delta_l$ to each term. The frequency $2^j$ appears only in $\Delta_j$ and has the factor $1$. So $\Delta_l W = 2^{-l\gamma} \cos(2\pi 2^l x)$ for $l \ge 1$ and $\Delta_l W = 0$ for $l \le 0$. Hence $2^{l\gamma} \lVert \Delta_l W \rVert_\infty \le 1$ for all $l$, and by @thm:hlp-holder $W \in C^{0,\gamma}$.

Let $W \in C^{0,\beta}$ with $\gamma < \beta < 1$. By the same theorem $2^{-l\gamma} = \lVert \Delta_l W \rVert_\infty \le C 2^{-l\beta}$ for all $l \ge 1$, which is false for large $l$. For $\beta \ge 1$ a bounded function in $C^{0,\beta}$ is in $C^{0,\beta'}$ for each $\beta' < 1$, so this case is excluded too.

@thm:fwrk-nowhere with $a = 2^{-\gamma}$ and $b = 2$ applies, because $ab = 2^{1 - \gamma} > 1$. It says that $W$ has a derivative at no point. Our result bounds the modulus of continuity on the whole line, and says nothing about a single point.
:::

::: solution exr:hlp-riesz-products
Let $k_{j+1} \ge q k_j$. Take $m$ such that $Q = q^m$ satisfies $\frac{1}{Q - 1} < 1 - \frac1q$. Divide the indices into $m$ classes modulo $m$. In a class each frequency is at least $Q$ times the one before. We prove $\sum_{j \in A} |a_j| \le 2 \lVert f \rVert_\infty$ for each class $A$. Then the whole sum is at most $2m \lVert f \rVert_\infty$.

Let $J$ be a finite part of $A$. For $j \in J$ let $\varepsilon_j = \frac{a_j}{|a_j|}$, or $\varepsilon_j = 1$ if $a_j = 0$. Let
$$ P = \prod_{j \in J} \big( 1 + \operatorname{Re}(\varepsilon_j e_{k_j}) \big) = \prod_{j \in J} \Big( 1 + \tfrac12 \varepsilon_j e_{k_j} + \tfrac12 \overline{\varepsilon_j} e_{-k_j} \Big) \ge 0 . $$
The product is a sum of exponentials with the frequencies $\sum_j \delta_j k_j$, where $\delta_j \in \{-1, 0, 1\}$. Let $k_i$ be the largest frequency with $\delta_i \ne 0$. The other terms have at most the sum $k_i \big( \frac1Q + \frac{1}{Q^2} + \cdots \big) = \frac{k_i}{Q - 1} < k_i$. So the frequency of the product has the sign of $\delta_i$ and a modulus between $k_i \big( 1 - \frac{1}{Q-1} \big)$ and $k_i \big( 1 + \frac{1}{Q-1} \big)$. By the choice of $m$ these bounds lie strictly between $\frac{k_i}{q}$ and $q k_i$. We draw two conclusions.

- Only $\delta = 0$ gives the frequency $0$. So $\int_{\mathbb{T}} P \, dx = 1$.
- Among all numbers $k_1, k_2, \dots$ only $k_i$ lies in that range. If the product has the frequency $k_i$, then the other terms have the sum $0$, and by the same argument they are all $0$. So the coefficient of $P$ at $k_j$ is $\frac12 \varepsilon_j$ for $j \in J$, and it is $0$ at all $k_j$ with $j \notin J$.

Parseval's formula gives
$$ \frac12 \sum_{j \in J} |a_j| = \frac12 \sum_{j \in J} a_j \overline{\varepsilon_j} = \int_{\mathbb{T}} f P \, dx \le \lVert f \rVert_\infty \int_{\mathbb{T}} P \, dx = \lVert f \rVert_\infty , $$
since $P$ is real. Let $J$ grow to $A$.
:::

::: solution exr:hlp-best-constant
This is the proof of Latała and Oleszkiewicz [@latalaoleszkiewicz1994]. We may add terms with $a_j = 0$, so let $N \ge 2$. Write $E$ for the mean over the $2^N$ sign vectors $\varepsilon$. The vector $(r_1, \dots, r_N)$ takes each of them on a set of measure $2^{-N}$, so $E \varphi = \int_0^1 |\sum a_j r_j| \, dt$ and $E \varphi^2 = \sigma^2$.

*One inequality.* The coordinate $j$ of $\sum_i \varepsilon^i$ is $(N - 2) \varepsilon_j$. By the triangle inequality
$$ \sum_{i=1}^N \varphi(\varepsilon^i) \ge \Big| \sum_{j=1}^N a_j (N - 2) \varepsilon_j \Big| = (N - 2) \, \varphi(\varepsilon) . $$
Let $L\varphi(\varepsilon) = \frac12 \sum_i \big( \varphi(\varepsilon) - \varphi(\varepsilon^i) \big)$. We have proved that $L\varphi \le \varphi$. Since $\varphi \ge 0$, also $E(\varphi \, L\varphi) \le E \varphi^2$.

*The expansion.* For $A \subseteq \{1, \dots, N\}$ let $w_A(\varepsilon) = \prod_{i \in A} \varepsilon_i$. These $2^N$ functions are orthonormal for $E$, so $\varphi = \sum_A c_A w_A$ with $c_A = E(\varphi w_A)$. A change of the sign $i$ changes $w_A$ to $-w_A$ if $i \in A$, and does not change it otherwise. So $L w_A = |A| \, w_A$. We have $\varphi(-\varepsilon) = \varphi(\varepsilon)$, so $c_A = 0$ if $|A|$ is odd. The smallest $|A|$ other than $0$ is therefore $2$, and
$$ E \varphi^2 \ge E(\varphi \, L\varphi) = \sum_A |A| \, c_A^2 \ge 2 \sum_{A \ne \varnothing} c_A^2 = 2 \big( E\varphi^2 - (E\varphi)^2 \big) . $$
Hence $(E\varphi)^2 \ge \frac12 E\varphi^2$, which is $\lVert F \rVert_1 \ge \frac{1}{\sqrt2} \sigma$. For $a = (1, 1)$ the function $|r_1 + r_2|$ has the mean $1$ and $\sigma = \sqrt2$. So no larger constant is possible.

Haagerup found the best constants for all $p$ and real coefficients [@haagerup1981]. His proof is long, and we do not give it.
:::

::: solution exr:hlp-arbitrary-intervals
*Part 1.* Let $\theta$ be a Schwartz function on $\mathbb{R}$ with $\hat\theta = 1$ on $[0, 1]$. Let $T_j f(x) = \int f(x - y) \, \theta(y) \, e^{2\pi i j y} \, dy$. The symbol $\hat\theta(\xi - j)$ is $1$ on $I_j$, so $S_{I_j} f = S_{I_j} T_j f$. Fix $x$, and write $y = z + m$ with $z \in [0, 1)$ and $m \in \mathbb{Z}$. As $e^{2\pi i j m} = 1$,
$$ T_j f(x) = \int_0^1 h(z) \, e^{2\pi i j z} \, dz , \qquad h(z) = \sum_{m \in \mathbb{Z}} f(x - z - m) \, \theta(z + m) . $$
So the numbers $T_j f(x)$, $j \in \mathbb{Z}$, are the Fourier coefficients of one function on $\mathbb{T}$. Bessel's inequality, the Cauchy-Schwarz inequality for the sum over $m$ and $\sum_m |\theta(z + m)| \le C$ give
$$ \sum_{j \in \mathbb{Z}} |T_j f(x)|^2 \le \int_0^1 |h(z)|^2 \, dz \le C \int_{\mathbb{R}} |f(x - y)|^2 \, |\theta(y)| \, dy \le C' M(|f|^2)(x) , $$
where the last step is @thm:hmx-majorant. For $p > 2$ the maximal theorem in $L^{p/2}$ bounds the norm of $\big( \sum_j |T_j f|^2 \big)^{1/2}$ in $L^p$ by $C_p \lVert f \rVert_p$. Now @lem:hlp-intervals for the functions $T_j f$ with $|j| \le J$, and then $J \to \infty$, give @eq:hlp-rubio. For $p = 2$ use Plancherel's theorem.

*Part 2.* Let $\hat f = 1_{[0, N)}$. Then $|f(x)| = \big| \frac{\sin \pi N x}{\pi x} \big|$ and $\lVert f \rVert_p = N^{1 - 1/p} \lVert \kappa \rVert_p$ with $\kappa(x) = \frac{\sin \pi x}{\pi x}$, which is in $L^p$ for $p > 1$. For $0 \le j < N$ we have $|S_{I_j} f| = |\kappa|$, and the other $S_{I_j} f$ are $0$. So the left side of @eq:hlp-rubio is $N^{1/2} \lVert \kappa \rVert_p$. The inequality for all $N$ needs $\frac12 \le 1 - \frac1p$, that is, $p \ge 2$.

For intervals of different lengths there is no common period, and the function $h$ is missing. Rubio de Francia divides each interval into pieces whose lengths decrease like powers of $2$ towards its ends, and proves a bound for the smooth operators by a different method [@rubiodefrancia1985]. We do not give this part.
:::

::: solution exr:hlp-compute
With $n = 2^{16}$ points and the range $3 \le j \le 10$ of @ex:hlp-exponents the program finds

| Function | Exponent | Standard error |
|---|---|---|
| $\lvert \sin \pi x \rvert^{3/4}$ | $0.7499$ | $0.0003$ |
| $\lvert \sin \pi x \rvert^{3/2}$ | $1.5014$ | $0.0006$ |
| $\sum_{j=1}^{15} 2^{-j/4} \cos(2\pi 2^j x)$ | $0.2500$ | $0.0000$ |

For the second function the exponent says more. The function is in $C^{0,\gamma}$ for every $\gamma < 1$, and the Hölder classes with $\gamma < 1$ cannot distinguish it from a smooth function. The slope $-\frac32$ of its pieces can. It shows that $f'$ is in $C^{0,1/2}$, because by @exr:hlp-gradient the pieces of $f'$ have the size $2^j \cdot 2^{-3j/2}$.
:::

::: solution exr:hlp-lean
In the code `pw k l` is the sum of the powers $a^k$ over the list.

```lean
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Ring.Rat

def S : List ℚ → ℚ → ℚ
  | [], u => u ^ 4
  | a :: l, u => S l (u + a) + S l (u - a)

def pw (k : ℕ) : List ℚ → ℚ
  | [] => 0
  | a :: l => a ^ k + pw k l

theorem fourth (l : List ℚ) (u : ℚ) :
    S l u = 2 ^ l.length * (u ^ 4 + 6 * u ^ 2 * pw 2 l + 3 * pw 2 l ^ 2 - 2 * pw 4 l) := by
  induction l generalizing u with
  | nil => simp [S, pw]
  | cons a l ih =>
    simp only [S, pw, ih, List.length_cons]
    ring
```

The step replaces $S(u)$ by $S(u + a) + S(u - a)$ for the shorter list. So we need the formula at $u + a$ and at $u - a$, and not only at $0$. The odd powers of $u$ cancel in the sum.

The code was checked with Lean 4.36.0 and Mathlib.
:::
