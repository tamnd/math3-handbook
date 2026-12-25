---
title: Exercises
---

::: exercise exr:spbd-diagonal-matrix {level=1}
Let $D = \operatorname{diag}(d_1, \dots, d_n)$ with real $d_j$, not necessarily distinct. Show that the spectral measure of $x$ is $\sum_j |x_j|^2 \delta_{d_j}$. For $D = \operatorname{diag}(0, 1, 1, 3)$, describe all unit vectors $x$ with $\mu_x = \frac12 (\delta_1 + \delta_3)$, and compute $E([1, 2]) x$ for them.
:::

::: exercise exr:spbd-reflection {level=1}
Let $R$ be self-adjoint with $R^2 = I$, $R \ne \pm I$. Show that $\sigma(R) = \{-1, 1\}$ and $E(\{1\}) = \frac12 (I + R)$. For $(R u)(t) = u(-t)$ on $L^2(\mathbb{R})$, find the spectral measure of $u = \chi_{[0, 1]}$.
:::

::: exercise exr:spbd-square-root {level=1}
Let $A$ be self-adjoint with $\langle x, A x \rangle \ge 0$ for all $x$. Define $\sqrt A = f(A)$ by the Borel calculus with $f(t) = \sqrt t$ on $\sigma(A)$. Show that $\sqrt A$ is self-adjoint with $\langle x, \sqrt A x \rangle \ge 0$ and $(\sqrt A)^2 = A$, and that it is the square root of @prop:gelf-square-root. Find the spectral measure of $x$ for $\sqrt A$ in terms of $\mu_x$.
:::

::: exercise exr:spbd-multiplication-measure {level=1}
Let $g(t) = t^2$ and let $M_g$ act on $L^2[0, 1]$. Find the spectral measures of $u = 1$ and of $u(t) = t$ for $M_g$, and the projection $E([0, \frac14])$.
:::

::: exercise exr:spbd-pvm-integral {level=2}
Prove @prop:spbd-pvm-integral. First define $\int s \, dE = \sum_j c_j E(\Omega_j)$ for simple $s$ and show that it does not depend on the representation of $s$, that it is linear and multiplicative, and that $\lVert (\int s \, dE) x \rVert^2 = \int |s|^2 \, d\mu^E_x$. Then pass to uniform limits.
:::

::: exercise exr:spbd-support {level=2}
Prove @prop:spbd-support. For part 1, show that $\lambda \in \sigma(A)$ lies in the support by the hint after the proposition. Then show that a point $\lambda$ of the support is an approximate eigenvalue, using unit vectors in the ranges of $E((\lambda - \frac1n, \lambda + \frac1n))$.
:::

::: exercise exr:spbd-semicircle {level=2}
On $\ell^2(\mathbb{N})$ with $\mathbb{N} = \{1, 2, \dots\}$ let $(A u)(n) = 2 u(n) - u(n + 1) - u(n - 1)$, with $u(0) = 0$. Show that $(U u)(\theta) = \sum_n u(n) \sqrt 2 \sin n\theta$ is unitary from $\ell^2(\mathbb{N})$ onto $L^2((0, \pi), d\theta / \pi)$ and that $U A U^{-1}$ is the multiplication by $2 - 2 \cos \theta$. Deduce that the spectral measure of $\delta_1$ has the density $\frac{1}{2\pi} \sqrt{\lambda (4 - \lambda)}$ on $[0, 4]$, the semicircle law, and check its moments $1, 2, 5, 14$ for $k \le 3$ against $\langle \delta_1, A^k \delta_1 \rangle$.
:::

::: exercise exr:spbd-arcsine-moments {level=2}
Prove @eq:spbd-central-binomial by integration: substitute $\lambda = 4 \sin^2 \varphi$ and use Wallis's formula $\int_0^{\pi/2} \sin^{2k} \varphi \, d\varphi = \frac{\pi}{2} \binom{2k}{k} 4^{-k}$. Check also that the arcsine density has total mass $1$.
:::

::: exercise exr:spbd-multiplicity {level=2}
Show that $M_x$ on $L^2[0, 1]$ has the cyclic vector $1$. Show that $M_x \oplus M_x$ on $L^2[0, 1] \oplus L^2[0, 1]$ has no cyclic vector: for $(f, g)$, the vector $(\overline{g}, -\overline{f})$ is orthogonal to every $p(A)(f, g)$. Deduce that the two operators have the same spectrum and the same spectral type but are not unitarily equivalent.
:::

::: exercise exr:spbd-spectrum-supports {level=3}
Show that $\sigma(A)$ is the closure of the union of the supports of the measures $\mu_x$, $x \in \mathcal{H}$. Show that if $\mathcal{H}$ is separable, there is one $x$ whose support is all of $\sigma(A)$, and give an example where no $x$ is cyclic.
:::

::: exercise exr:spbd-cantor-singular {level=3}
Let $\mu_c$ be the Cantor measure, whose distribution function is the Cantor function $F$. Show that $\mu_c$ has no atoms, since $F$ is continuous, and that $\mu_c$ of the Cantor set is $1$, while its Lebesgue measure is $0$. Deduce that the multiplication by $x$ on $L^2(\mu_c)$ has purely singular continuous spectrum, equal to the Cantor set.
:::

::: exercise exr:spbd-rank-one {level=3}
Let $B_c u = x u + c \langle 1, u \rangle 1$ on $L^2[0, 1]$ with real $c \ne 0$, as in @ex:spbd-rank-one. Show that $B_c$ is self-adjoint and has no eigenvalue in $[0, 1]$. Show that it has exactly one eigenvalue outside $[0, 1]$, given by the formula of @ex:spbd-rank-one for both signs of $c$, and that the spectral measure of $1$ has an atom of mass $\lambda (\lambda - 1) / c^2$ there.
:::

::: exercise exr:spbd-normal-parts {level=3}
Prove @thm:spbd-normal without @thm:gelf-functional-calculus, from the self-adjoint parts $B = \frac12 (T + T^*)$ and $C = \frac{1}{2i} (T - T^*)$, which commute. Show that each $E_B(\Omega)$ commutes with each $E_C(\Omega')$. Partition $\sigma(B)$ and $\sigma(C)$ into Borel sets $\Omega_i$ and $\Omega'_j$ of small diameter, pick $(s_i, t_j) \in \Omega_i \times \Omega'_j$, and show that the sums $\sum_{i, j} f(s_i, t_j) E_B(\Omega_i) E_C(\Omega'_j)$ converge in norm for every $f \in C(\sigma(B) \times \sigma(C))$. Then apply the remark after @thm:spbd-borel-calculus.
:::

::: exercise exr:spbd-powers {level=3}
Let $A$ be self-adjoint with $\sigma(A) \subseteq [0, 1]$. Show that $A^n \to E(\{1\})$ strongly, and that the convergence is in norm if and only if $1$ is not a limit point of $\sigma(A)$. What are the limits for $M_x$ on $L^2[0, 1]$ and for a projection?
:::

::: exercise exr:spbd-von-neumann {level=4 source=vonneumann1930}
Von Neumann proved the spectral theorem for an unbounded self-adjoint $A$ through its Cayley transform $V = (A - i)(A + i)^{-1}$. By @prop:sadj-cayley, $V$ is unitary, $1 - V$ is injective with range $D(A)$, and $A = i (1 + V)(1 - V)^{-1}$. Let $F$ be the projection-valued measure of $V$, and let $E(\Omega) = F(\{ z \in \mathbb{T} \setminus \{1\} : i (1 + z)/(1 - z) \in \Omega \})$. Show that $F(\{1\}) = 0$, that $E$ is a projection-valued measure on $\mathbb{R}$, and that for $x \in D(A)$, $\langle x, A x \rangle = \int \lambda \, d\mu^E_x(\lambda)$.
:::

::: exercise exr:spbd-riesz-monotone {level=4 source=riesznagy1955}
Riesz built the spectral projections without measures. Let $A$ be self-adjoint. Show first that a decreasing sequence of self-adjoint operators $S_1 \ge S_2 \ge \dots \ge 0$ converges strongly. For $t \in \mathbb{R}$ choose polynomials $p_n$ that decrease to $\chi_{(-\infty, t]}$ on $\sigma(A)$ and let $E(t)$ be the strong limit of $p_n(A)$. Show that $E(t)$ is a projection that does not depend on the choice, and that it increases and is continuous from the right in $t$. Finally show that $A$ is the norm limit of the sums $\sum_j \lambda_j (E(t_j) - E(t_{j-1}))$ as the mesh tends to $0$.
:::

::: exercise exr:spbd-moments-compute {level=2 compute=true}
Compute the vectors $v_k = A^k\delta_0$ for $k \le 30$, where $A$ is the matrix of $-\Delta$ on the window $\{-31, \dots, 31\}$, by applying $A$ once per step, once in 64-bit integers and once in floating point. Check that the integer values satisfy $v_k(0) = \binom{2k}{k}$. Find the first $k$ at which some entry of the floating point vector is wrong, and explain why this $k$ does not depend on the order in which each step adds its three terms.
:::

::: exercise exr:spbd-lean-real-spectrum {level=2 lean=true}
In Mathlib, `IsSelfAdjoint.mem_spectrum_eq_re` says that a point $z$ of the spectrum of a self-adjoint element of a C*-algebra satisfies $z = \operatorname{Re} z$. State this in Lean for $A$ in the bounded operators `H →L[ℂ] H` on a complex Hilbert space, and deduce that the imaginary part of every point of the spectrum is $0$.
:::

## Talk about it

- A matrix is diagonal in a basis of eigenvectors. Explain to a classmate in what sense $M_x$ and $-\Delta$ are diagonal, using the projections $E(\Omega)$, the multiplication form and the sums of @eq:spbd-riemann.
- Discuss why the Borel calculus needs strong convergence in part 3 of @thm:spbd-borel-calculus, and what goes wrong in operator norm.
- The spectrum of $M_x \oplus M_x$ equals that of $M_x$. Discuss which data, beyond the spectrum, determine a self-adjoint operator up to unitary equivalence.
- Project: run the Lanczos process for the matrix of $-\Delta$ on $\{-n, \dots, n\}$ with a random unit vector, and watch how the Gauss nodes fill $[0, 4]$ as $N$ grows.
