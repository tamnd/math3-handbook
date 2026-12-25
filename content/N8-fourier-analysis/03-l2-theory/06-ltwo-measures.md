---
title: Measures and positive definite sequences
---

A Fourier coefficient is an integral of $e^{-in\theta}$, and the integral can be taken against a measure instead of $f(\theta) \, d\theta / 2\pi$. The circle $\mathbb{T}$ is a compact metric space, so every finite Borel measure on it is a Radon measure (@thm:rmk-regular). A complex measure on $\mathbb{T}$ is $\mu = \nu_1 + i \nu_2$ with $\nu_1, \nu_2$ signed measures (@def:radn-signed) on the Borel sets, and $\int f \, d\mu = \int f \, d\nu_1 + i \int f \, d\nu_2$.

::: definition def:ltwo-fourier-stieltjes (Fourier-Stieltjes coefficient) {lean="none: Mathlib has no Fourier-Stieltjes coefficients of complex measures on the circle"}
Let $\mu$ be a complex measure on $\mathbb{T}$. Its **Fourier-Stieltjes coefficients** are
$$ \hat\mu(n) = \int_{\mathbb{T}} e^{-in\theta} \, d\mu(\theta) , \qquad n \in \mathbb{Z} . $$
:::

There is no factor $\frac{1}{2\pi}$. If $d\mu = f(\theta) \, d\theta / 2\pi$ with $f \in L^1(\mathbb{T})$, then $\hat\mu(n) = \hat f(n)$. The coefficients are bounded, with $|\hat\mu(n)| \le |\nu_1|(\mathbb{T}) + |\nu_2|(\mathbb{T})$, and $|\hat\mu(n)| \le \mu(\mathbb{T}) = \hat\mu(0)$ for a positive $\mu$. They need not tend to $0$. The Dirac measure $\delta_a$ has $\hat\delta_a(n) = e^{-ina}$, of modulus $1$ for every $n$, so the Riemann-Lebesgue lemma (@thm:fser-riemann-lebesgue) fails for measures. @fig:ltwo-measure shows a measure with two atoms.

::: figure fig:ltwo-measure {fig=n8-ltwo-measure width=0.95}
(a) The measure $\mu = \delta_0 + \delta_{\pi/2}$, two atoms of mass $1$. (b) The moduli $|\hat\mu(n)| = |1 + (-i)^n|$ for $|n| \le 12$. The values $2, \sqrt 2, 0, \sqrt 2$ repeat with period $4$ and do not decay.
:::

The coefficients determine the measure, as they determine an integrable function (@thm:fser-uniqueness).

::: proposition prop:ltwo-measure-unique (Uniqueness for measures) {lean="none: Mathlib has no Fourier-Stieltjes coefficients of complex measures"}
If $\mu$ is a complex measure on $\mathbb{T}$ with $\hat\mu(n) = 0$ for every $n$, then $\mu = 0$.
:::

::: proof
By linearity $\int p \, d\mu = 0$ for every trigonometric polynomial $p$. Let $f$ be continuous on $\mathbb{T}$. Its Fejér means $\sigma_N f$ converge to $f$ uniformly by part 1 of @thm:fejr-fejer, and
$$ \Big| \int f \, d\mu \Big| = \Big| \int (f - \sigma_N f) \, d\mu \Big| \le \lVert f - \sigma_N f \rVert_\infty \big( |\nu_1|(\mathbb{T}) + |\nu_2|(\mathbb{T}) \big) \to 0 . $$
For real $f$, the real and imaginary parts give $\int f \, d\nu_1 = \int f \, d\nu_2 = 0$. By the uniqueness in @thm:rmk-dual, $\nu_1 = \nu_2 = 0$.
:::

By @thm:rmk-dual, applied to the real and imaginary parts, the bounded linear functionals on $C(\mathbb{T})$ are the maps $f \mapsto \int f \, d\mu$. So the complex measures form the dual space of $C(\mathbb{T})$, and $\hat\mu(n)$ is the value of the functional at $e_{-n}$. Which sequences are the coefficients of a positive measure? The answer is a positivity condition on finite matrices.

::: definition def:ltwo-positive-definite (Positive definite sequence)
A sequence $(c_n)_{n \in \mathbb{Z}}$ of complex numbers is a **positive definite sequence** if
$$ \sum_{j, k = 0}^{N} c_{j-k} \, z_j \, \overline{z_k} \ge 0 \qquad \text{for every } N \ge 0 \text{ and all } z_0, \dots, z_N \in \mathbb{C} . $$
:::

::: lean def:ltwo-positive-definite
:::

So each Toeplitz matrix $(c_{j-k})_{j,k=0}^{N}$ is positive semidefinite. With $N = 0$ we get $c_0 \ge 0$. Since the form is real, the matrices are Hermitian, so $c_{-m} = \overline{c_m}$. The $2 \times 2$ matrix of the indices $0$ and $m$ has determinant $c_0^2 - |c_m|^2 \ge 0$, so $|c_m| \le c_0$.

::: theorem thm:ltwo-herglotz (Herglotz's theorem) {lean="none: Mathlib has no positive definite sequences and no Herglotz theorem"}
A sequence $(c_n)_{n \in \mathbb{Z}}$ is positive definite if and only if there is a finite positive Borel measure $\mu$ on $\mathbb{T}$ with $\hat\mu(n) = c_n$ for every $n$. This measure is unique, and $\mu(\mathbb{T}) = c_0$.
:::

This is **Herglotz's theorem** [@herglotz1911]. One direction is a computation. The converse builds the measure as a limit of the positive densities $p_N$ below, which are the Fejér means of the formal series $\sum c_n e_n$. The limit is a positive functional on $C(\mathbb{T})$, and @thm:rmk-riesz turns it into a measure.

::: proof
Let $\mu$ be a finite positive measure with $\hat\mu = c$. Since $e^{-i(j-k)\theta} = e^{-ij\theta} \, \overline{e^{-ik\theta}}$,
$$ \sum_{j,k=0}^{N} c_{j-k} \, z_j \, \overline{z_k} = \int_{\mathbb{T}} \Big| \sum_{j=0}^{N} z_j e^{-ij\theta} \Big|^2 d\mu(\theta) \ge 0 . $$
No Fejér means are needed in this direction.

Conversely, let $c$ be positive definite. Take $z_j = e^{ij\theta}$ and divide by $N + 1$. Each $n$ with $|n| \le N$ occurs as $j - k$ for $N + 1 - |n|$ pairs, so
$$ p_N(\theta) = \frac{1}{N+1} \sum_{j,k=0}^{N} c_{j-k} \, e^{i(j-k)\theta} = \sum_{|n| \le N} \Big( 1 - \frac{|n|}{N+1} \Big) c_n e^{in\theta} \ge 0 . $$
These are the weights of the Fejér kernel in part 2 of @prop:fejr-fejer-formula. For $f \in C(\mathbb{T})$ let $\Lambda_N f = \frac{1}{2\pi} \int_{-\pi}^{\pi} f p_N$. Then $\Lambda_N$ is positive, $\Lambda_N 1 = c_0$, and $|\Lambda_N f| \le c_0 \lVert f \rVert_\infty$. For each $n$, $\Lambda_N e_{-n} = (1 - \frac{|n|}{N+1}) c_n \to c_n$, so $\Lambda_N p$ converges for every trigonometric polynomial $p$.

Now the weak-star limit. Let $f \in C(\mathbb{T})$ and $\varepsilon > 0$. By part 1 of @thm:fejr-fejer there is a trigonometric polynomial $p$ with $\lVert f - p \rVert_\infty < \varepsilon$. Then
$$ |\Lambda_N f - \Lambda_M f| \le 2 c_0 \varepsilon + |\Lambda_N p - \Lambda_M p| , $$
which is below $(2 c_0 + 1) \varepsilon$ for large $N$ and $M$. So $\Lambda f = \lim_N \Lambda_N f$ exists, and $\Lambda_N \to \Lambda$ in the weak-star topology of the dual of $C(\mathbb{T})$ (@def:wtop-weak-star). The limit $\Lambda$ is linear and positive, and $\Lambda e_{-n} = c_n$.

On the real continuous functions, $\Lambda$ is a positive linear functional, and $\mathbb{T}$ is compact. By @thm:rmk-riesz there is a Radon measure $\mu$ with $\Lambda f = \int f \, d\mu$ for real $f$, hence for complex $f$ by linearity. Then $\mu(\mathbb{T}) = \Lambda 1 = c_0$ and $\hat\mu(n) = \Lambda e_{-n} = c_n$. If two finite positive measures have the coefficients $c_n$, their difference has zero coefficients, and @prop:ltwo-measure-unique shows that they are equal.
:::

The sequence $c_n = (1 - \frac{|n|}{4})^{+}$, equal to $0$ for $|n| \ge 4$, has $\sum_n c_n e^{in\theta} = F_3(\theta)$, the Fejér kernel of @def:fejr-fejer-kernel. Since $F_3 \ge 0$, the sequence is positive definite, with $d\mu = F_3(\theta) \, d\theta / 2\pi$ (@fig:ltwo-herglotz). Similarly the coefficients $r^{|n|}$ of the Poisson kernel give a positive definite sequence (@exr:ltwo-poisson-positive).

::: figure fig:ltwo-herglotz {fig=n8-ltwo-herglotz width=0.95}
(a) The positive definite sequence $c_n = (1 - |n|/4)^{+}$ for $|n| \le 6$. (b) Its measure has the density $F_3 \ge 0$, with $F_3(0) = 4$ and zeros at $\pm \pi/2$ and $\pi$.
:::

::: check chk:ltwo-measures
1. Compute $\hat\delta_\pi(n)$. Is the sequence $((-1)^n)$ positive definite?
2. Let $c_0 = c_1 = c_{-1} = 1$ and $c_n = 0$ otherwise. Evaluate the form of @def:ltwo-positive-definite with $N = 2$ and $z = (1, -1, 1)$. Is $c$ the sequence of coefficients of a positive measure?
3. Which measure has $\hat\mu(n) = 1$ for every $n$?
:::
