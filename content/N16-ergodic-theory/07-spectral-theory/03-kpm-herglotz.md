---
title: The spectral measure of a function
---

A measure $\sigma$ on $\mathbb{T}$ has the Fourier coefficients $\hat\sigma(n) = \int e^{2\pi i n x} \, d\sigma(x)$ for $n \in \mathbb{Z}$. Which lists of numbers are the coefficients of a measure? There is one condition. For complex numbers $c_0, \dots, c_{N-1}$
$$ \sum_{j,k=0}^{N-1} c_j \overline{c_k} \, \hat\sigma(j - k) = \int_{\mathbb{T}} \Big\lvert \sum_{j=0}^{N-1} c_j e_j \Big\rvert^2 d\sigma \ge 0 . $$ {#eq:kpm-square}
Call a list $(a(n))_{n \in \mathbb{Z}}$ of complex numbers *positive definite* if $\sum_{j,k<N} c_j \overline{c_k} \, a(j - k)$ is real and at least $0$ for each $N$ and all $c_0, \dots, c_{N-1}$. This condition is enough.

::: theorem thm:kpm-herglotz (Herglotz)
Let $(a(n))_{n \in \mathbb{Z}}$ be positive definite. Then there is exactly one measure $\sigma$ on $\mathbb{T}$ with $\hat\sigma(n) = a(n)$ for all $n \in \mathbb{Z}$. Its total mass is $a(0)$.
:::

::: proof
*Densities.* For $N \ge 1$ take $c_j = e^{-2\pi i j x}$ in the condition and divide by $N$. There are $N - \lvert n \rvert$ pairs $(j, k)$ with $j - k = n$, so
$$ g_N(x) = \sum_{\lvert n \rvert < N} \Big( 1 - \frac{\lvert n \rvert}{N} \Big) a(n) e^{-2\pi i n x} \ge 0 . $$ {#eq:kpm-fejer}
The measure $g_N m$ has the coefficients $( 1 - \frac{\lvert n \rvert}{N} ) a(n)$ for $\lvert n \rvert < N$, so its mass is $a(0)$.

*A limit.* Let $L_N(\varphi) = \int \varphi g_N \, dm$ for $\varphi \in C(\mathbb{T})$. Then $\lvert L_N(\varphi) \rvert \le a(0) \lVert \varphi \rVert_\infty$, so the functionals $L_N$ are bounded in the dual space of $C(\mathbb{T})$. This space is separable (@cor:sw-separable). By @prop:wtop-sequential there are $N_1 < N_2 < \cdots$ and a functional $L$ with $L_{N_i}(\varphi) \to L(\varphi)$ for each $\varphi$. If $\varphi \ge 0$, then $L(\varphi) \ge 0$. By @thm:rmk-riesz there is a measure $\sigma$ with $L(\varphi) = \int \varphi \, d\sigma$. With $\varphi = e_n$ we get $\hat\sigma(n) = a(n)$.

*Uniqueness.* Two measures with the same coefficients give the same integral to each trigonometric polynomial. These are uniformly dense in $C(\mathbb{T})$ (@cor:sw-trigonometric), so the measures are equal by the uniqueness in @thm:rmk-riesz.
:::

## The measure of a function

Let $U$ be a linear isometry of a Hilbert space $H$, for example the operator of a system, invertible or not. For $f \in H$ and $n \ge 0$ put $a(n) = \langle U^n f, f \rangle$ and $a(-n) = \overline{a(n)}$. Since $U$ keeps inner products, $\langle U^j f, U^k f \rangle = a(j - k)$ for all $j, k \ge 0$. So
$$ \sum_{j,k<N} c_j \overline{c_k} \, a(j - k) = \Big\lVert \sum_{j<N} c_j U^j f \Big\rVert^2 \ge 0 , $$ {#eq:kpm-positive}
and the list is positive definite. If $U$ is unitary, then $\langle U^n f, f \rangle = a(n)$ also holds for negative $n$.

::: definition def:kpm-spectral-measure (Spectral measure of a function)
The **spectral measure of a function** $f \in L^2(\mu)$ is the measure $\sigma_f$ on $\mathbb{T}$ with $\hat\sigma_f(n) = \langle U^n f, f \rangle$ for all $n \ge 0$. For a vector $f$ of a Hilbert space with an isometry $U$ we define $\sigma_f$ in the same way.
:::

The mass of $\sigma_f$ is $\lVert f \rVert^2$ (@exr:kpm-mass). If $Uf = e^{2\pi i a}f$, then $\sigma_f = \lVert f \rVert^2 \delta_a$.

::: example ex:kpm-first-measures (Four systems)
1. Let $T$ be the rotation by $\alpha$ and $f = \sum_k c_k e_k$. Then $\langle U^n f, f \rangle = \sum_k \lvert c_k \rvert^2 e^{2\pi i n k\alpha}$, and $\sigma_f = \sum_k \lvert c_k \rvert^2 \delta_{k\alpha}$. For $\alpha = \frac14$ only four points occur. The point $\frac j4$ has the mass $\sum_{k \equiv j \bmod 4} \lvert c_k \rvert^2$.
2. Let $T$ be the doubling map and $f = e_k$ with $k \ne 0$. Then $U^n f = e_{2^n k}$ is orthogonal to $f$ for $n \ge 1$, so $\sigma_f = m$.
3. Let $T$ be a Bernoulli shift and $f(x) = u(x_0)$ with $\int f \, d\mu = 0$. For $n \ge 1$ the functions $U^n f$ and $f$ are independent, so $\sigma_f = \lVert f \rVert^2 m$.
4. Let $T$ be the cat map with the matrix $A$ and $f = e_k$ with $k \ne 0$. By the proof of @thm:wmx-toral $(A^{\mathsf T})^n k \ne k$ for $n \ge 1$, so again $\sigma_f = m$.
:::

::: example ex:kpm-markov (A Markov shift)
Take the matrix with the rows $(0.9, 0.1)$ and $(0.5, 0.5)$ and $\pi = (\frac56, \frac16)$ of @ex:mps-markov. Let $f = 1_{[1]} - \frac16$. In @ex:wmx-markov we found $P^n = \Pi + 0.4^n(1 - \Pi)$, so $\hat\sigma_f(n) = \pi_1 (P^n)_{11} - \pi_1^2 = \frac{5}{36} \, 0.4^{\lvert n \rvert}$. The sum of these numbers is finite, so $\sigma_f$ has the continuous density
$$ \sum_{n \in \mathbb{Z}} \tfrac{5}{36} \, 0.4^{\lvert n \rvert} e^{-2\pi i n x} = \tfrac{5}{36} \cdot \frac{0.84}{1.16 - 0.8 \cos 2\pi x} . $$ {#eq:kpm-markov-density}
This is the sum of two geometric series. The density lies between $0.0595$ at $x = \frac12$ and $0.3241$ at $x = 0$ (@fig:kpm-spectral-measure). Low frequencies have more weight, because the shift tends to stay in its state. On the Bernoulli shift with the weights $(\frac56, \frac16)$ the same function has the constant density $\frac{5}{36}$.
:::

::: figure fig:kpm-spectral-measure {fig=n16-kpm-spectral-measure width=0.95}
The function $1_{[1]} - \frac16$ on the Markov shift. Left: the coefficients $\frac{5}{36} \, 0.4^n$. Right: the density of its spectral measure. The dashed line is the mean $\frac{5}{36}$ of the density.
:::

::: check chk:kpm-herglotz
1. Which measure has the coefficients $a(n) = 1$ for all $n$?
2. Why is no measure with $\hat\sigma(0) = 1$ and $\hat\sigma(1) = 2$ possible?
3. Find $\sigma_f$ for the doubling map and $f = e_1 + e_2$.
:::
