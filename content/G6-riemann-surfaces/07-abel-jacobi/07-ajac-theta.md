---
title: The Riemann theta function
---

A holomorphic function on a torus $\mathbb{C}^g/\Lambda$ is constant. This section builds from the period matrix a function on $\mathbb{C}^g$ that changes only by simple factors under $\Lambda$.

## The series

::: definition def:ajac-theta (Riemann theta function)
Let $Z$ be a complex symmetric $g \times g$ matrix whose imaginary part is positive definite. The **Riemann theta function** of $Z$ is
$$ \theta(z, Z) = \sum_{n \in \mathbb{Z}^g} \exp\big( \pi i \, n^{\mathsf T} Z n + 2 \pi i \, n^{\mathsf T} z \big) \qquad (z \in \mathbb{C}^g) . $$ {#eq:ajac-theta}
:::

::: lean def:ajac-theta
:::

By @prop:ajac-symmetric and @prop:ajac-positive each period matrix of a surface of genus $g \geq 1$ is allowed. For $g = 1$, $Z = (\tau)$ and $z = 0$ we get $\theta(0, \tau) = \sum_n e^{\pi i n^2 \tau}$. The theta function of N5 (@def:gz-theta) has a real argument $t > 0$ and is the value on the imaginary axis: $\sum_n e^{- \pi n^2 t} = \theta(0, it)$. So $t$ there is $-i\tau$ here.

::: proposition prop:ajac-theta-converges (Convergence) {lean="none: this library has only the case of genus 1"}
The series @eq:ajac-theta converges absolutely and uniformly on each compact subset of $\mathbb{C}^g$. So $\theta(z, Z)$ is a holomorphic function of $z \in \mathbb{C}^g$.
:::

::: proof
Let $\lambda > 0$ be the smallest eigenvalue of $\operatorname{Im} Z$, and let $|\operatorname{Im} z_i| \leq \eta$ for all $i$. The absolute value of a term is $\exp( - \pi \, n^{\mathsf T} (\operatorname{Im} Z) \, n - 2 \pi \, n^{\mathsf T} \operatorname{Im} z )$. It is at most $\prod_{i=1}^g t(|n_i|)$ with $t(m) = e^{- \pi \lambda m^2 + 2 \pi \eta m}$, since $n^{\mathsf T} (\operatorname{Im} Z) \, n \geq \lambda \sum_i n_i^2$. The quotient $t(m + 1)/t(m) = e^{- \pi \lambda (2m + 1) + 2 \pi \eta}$ tends to $0$, so $\sum_m t(m)$ converges. The sum of the products over $n \in \mathbb{Z}^g$ is $\big( \sum_{m \in \mathbb{Z}} t(|m|) \big)^g < \infty$. This bound does not depend on $z$, and the uniform limit of holomorphic functions is holomorphic in each variable and continuous.
:::

The proof also bounds the error of a finite sum. The terms with some $|n_i| > N$ have a sum of absolute value at most
$$ 2 g \, T \Big( 1 + 2 \sum_{m=1}^N t(m) + 2T \Big)^{g-1} , \qquad T = \frac{t(N+1)}{1 - r} , \quad r = \frac{t(N+2)}{t(N+1)} , $$ {#eq:ajac-theta-tail}
if $r < 1$. Indeed, the quotients $t(m+1)/t(m)$ decrease, so $\sum_{m > N} t(m) \leq T$. There are $g$ choices for an index $i$ with $|n_i| > N$, and the factor $2$ counts the two signs of $n_i$.

::: algorithm alg:ajac-theta (Truncated theta series) {lean="none: the error bound for the truncated sum needs a Gaussian tail bound in terms of the least eigenvalue of the imaginary part of the period matrix, which Mathlib does not have"}
Input: $Z$ and $z$ as in @eq:ajac-theta, a number $\lambda > 0$ that is not larger than the smallest eigenvalue of $\operatorname{Im} Z$, and $N \geq 0$.

Output: the sum over $|n_i| \leq N$, and a bound for its distance from $\theta(z, Z)$, or $\infty$ if $N$ is too small for the bound.

1. Set $S = 0$. For each $n \in \{-N, \dots, N\}^g$ add $\exp(\pi i \, n^{\mathsf T} Z n + 2 \pi i \, n^{\mathsf T} z)$ to $S$.
2. Set $\eta = \max_i |\operatorname{Im} z_i|$ and compute $r$ from @eq:ajac-theta-tail.
3. If $r \geq 1$, return $S$ and $\infty$. If not, return $S$ and the number @eq:ajac-theta-tail.
:::

For $Z = i$, $z = 0$ and $N = 3$ the function `Theta` of the package `periodmatrix` gives $\theta(0, i) = 1 + 2 e^{-\pi} + 2 e^{-4\pi} + 2 e^{-9\pi} + \cdots = 1.0864348112\ldots$ with a bound below $10^{-21}$ for the terms that are left out. The exact value is $\pi^{1/4}/\Gamma(3/4)$. We do not prove this, but the test of the package compares the two numbers.

## The behaviour under the lattice

::: proposition prop:ajac-theta-periodicity (Quasi-periodicity)
For $m \in \mathbb{Z}^g$ and $z \in \mathbb{C}^g$, $\theta(-z, Z) = \theta(z, Z)$, $\theta(z + m, Z) = \theta(z, Z)$ and
$$ \theta(z + Zm, Z) = \exp\big( - \pi i \, m^{\mathsf T} Z m - 2 \pi i \, m^{\mathsf T} z \big) \, \theta(z, Z) . $$ {#eq:ajac-quasi-periodicity}
The function $\theta(\cdot, Z)$ is not identically $0$.
:::

::: proof
Replace $n$ by $-n$ for the first formula. The second holds since $e^{2 \pi i \, n^{\mathsf T} m} = 1$. For the third, the symmetry of $Z$ gives $n^{\mathsf T} Z n + 2 n^{\mathsf T} (z + Zm) = (n + m)^{\mathsf T} Z (n + m) + 2 (n + m)^{\mathsf T} z - m^{\mathsf T} Z m - 2 m^{\mathsf T} z$. Multiply by $\pi i$, take the exponential and sum over $n + m$ in place of $n$. For the last statement, integrate @eq:ajac-theta term by term over $z \in [0, 1]^g$. Only the term $n = 0$ remains, and the integral is $1$.
:::

::: lean prop:ajac-theta-periodicity
:::

The factor in @eq:ajac-quasi-periodicity is never $0$. So the set of the zeros of $\theta(\cdot, Z)$ is invariant under $\Lambda = \mathbb{Z}^g + Z\mathbb{Z}^g$, and it is well defined in $\mathbb{C}^g/\Lambda$.

## Genus 1

::: proposition prop:ajac-theta-zero (The zero in genus 1) {lean="none: the proof needs the argument principle on a period parallelogram, which Mathlib does not have"}
Let $\operatorname{Im} \tau > 0$. The zeros of $\theta(z, \tau)$ are the points of $\frac{1}{2}(1 + \tau) + \mathbb{Z} + \tau\mathbb{Z}$, and they are simple.
:::

::: proof
*A zero.* At $z = \frac{1}{2}(1 + \tau)$ the term with the index $n$ is $\exp(\pi i n^2 \tau + \pi i n (1 + \tau)) = (-1)^n e^{\pi i \tau n(n + 1)}$. The index $-1-n$ gives the same number with the opposite sign. So the sum is $0$.

*The number of zeros.* Let $P$ be a parallelogram with the corners $c$, $c + 1$, $c + 1 + \tau$, $c + \tau$ and no zero on its boundary. Such a $c$ exists, since $\theta$ is not identically $0$ and has only finitely many zeros in a bounded set. Let $\Theta(z) = \theta'(z, \tau)/\theta(z, \tau)$, where the prime is the derivative in $z$. By @prop:ajac-theta-periodicity, $\Theta(z + 1) = \Theta(z)$ and $\Theta(z + \tau) = \Theta(z) - 2 \pi i$. In $\int_{\partial P} \Theta \, dz$ the two sides in the direction $\tau$ cancel, and the two others give $\int_c^{c+1} (\Theta(z) - \Theta(z + \tau)) \, dz = 2 \pi i$. By the argument principle (@thm:argp-argument-principle) $\theta$ has exactly one zero in $P$, and it is simple. Each class modulo $\mathbb{Z} + \tau\mathbb{Z}$ has a point in the half-open parallelogram, so all zeros form one class.
:::

@fig:ajac-theta shows the zero for $\tau = i$. Now the function $z \mapsto \theta(z - a - \frac{1}{2}(1 + \tau), \tau)$ has its zeros at $a + \Lambda$. Let $a_1, \dots, a_n$ and $b_1, \dots, b_n$ be complex numbers with $\sum_k a_k = \sum_k b_k$. Then
$$ f(z) = \prod_{k=1}^n \frac{\theta(z - a_k - \frac{1}{2}(1 + \tau), \tau)}{\theta(z - b_k - \frac{1}{2}(1 + \tau), \tau)} $$ {#eq:ajac-theta-quotient}
is periodic under $z \mapsto z + 1$, and under $z \mapsto z + \tau$ it gets the factor $\exp(2 \pi i \sum_k (a_k - b_k)) = 1$. So $f$ is an elliptic function with the divisor $\sum_k ([a_k] - [b_k])$, if the points $[a_k]$ are different from the points $[b_k]$. This is the function of Abel's theorem in genus $1$. If a sum $\sum_k (a_k - b_k)$ is a nonzero element of $\Lambda$, we first change $a_1$ by this element.

::: figure fig:ajac-theta {fig=g6-ajac-theta width=0.72}
The function $|\theta(z, i)|$ on two horizontal lines. On the line $z = s$ (dashed) it has no zero. On the line $z = s + \frac{i}{2}$ (solid) it has a zero at $s = \frac{1}{2}$, the point $\frac{1}{2}(1 + i)$, and one at each translate of this point by an integer.
:::

## Riemann's theorem on the zeros

Let $X$ have genus $g \geq 1$, a canonical homology basis with the normalized basis $\omega_1, \dots, \omega_g$, the period matrix $Z$ and the base point $p_0$. For $e \in \mathbb{C}^g$ consider $\theta(A(p) - e, Z)$ as a function of $p \in X$. It has many values, since $A(p)$ is defined up to $\Lambda$. Its zeros and their multiplicities are well defined by @eq:ajac-quasi-periodicity. We state the following result of Riemann without proof [@riemann1857; @mumford1983].

*Riemann's vanishing theorem.* There is a $\kappa \in \mathbb{C}^g$, which depends on the homology basis and on $p_0$, with this property. For each $e \in \mathbb{C}^g$ either $\theta(A(p) - e, Z) = 0$ for all $p \in X$, or $\theta(A(p) - e, Z)$ has exactly $g$ zeros $p_1, \dots, p_g$, counted with multiplicity, and
$$ A(p_1) + \dots + A(p_g) = e + \kappa \bmod \Lambda . $$ {#eq:ajac-riemann-vanishing}

So the zeros of one function solve the inversion problem @eq:ajac-inversion for $x = e + \kappa$, except for the values $e$ of the first kind. In genus $1$ this follows from @prop:ajac-theta-zero. There $X = \mathbb{C}/\Lambda$ and $A(p) = p - p_0$, the first case does not occur, and the one zero has $A(p) = e + \frac{1}{2}(1 + \tau)$, so $\kappa = \frac{1}{2}(1 + \tau)$. @exr:ajac-riemann-zeros derives the count and @eq:ajac-riemann-vanishing for a surface that is cut open along smooth curves, if no zero lies on these curves.

::: check chk:ajac-theta
1. Compute the factor by which $\theta(z, \tau)$ changes when $z$ is replaced by $z + 1 + 2\tau$.
2. Why does the series @eq:ajac-theta diverge at $z = 0$ for $g = 1$ and real $\tau$?
3. Let $\tau = i$. Find $e$ such that $\theta(z - e, i)$ is $0$ at $z = 0$, and write down a function on $\mathbb{C}/(\mathbb{Z} + i\mathbb{Z})$ with the divisor $2[\frac{1}{2}] - 2[0]$ as a quotient of theta functions.
:::
