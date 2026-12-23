---
title: Exercises
---

::: exercise exr:rvd-cube {level=1}
Let $U$ be uniform in the cube $[-1, 1]^n$, so its coordinates are independent and uniform on $[-1, 1]$.

1. Compute $\mathbb{E} \lvert U \rvert^2$, and find the number $s > 0$ for which $sU$ is isotropic.
2. Compare the length of $sU$ with the length of a corner of the cube $[-s, s]^n$. Where is almost all the volume for large $n$?
:::

::: exercise exr:rvd-diagonal {level=1}
Let $d = (1, 1, \ldots, 1) \in \mathbb{R}^n$.

1. Compute the angle between $d$ and the vector $e_1$ of the standard basis for $n = 10^4$.
2. Prove that no nonzero vector has cosines with all $e_i$ that are smaller in absolute value than $1/\sqrt n$.
:::

::: exercise exr:rvd-three-points {level=1}
Let $X$ be uniform on three points $a_1, a_2, a_3$ of the plane.

1. Let $a_1 + a_2 + a_3 = 0$. Prove that $X$ is isotropic if and only if the points are the corners of an equilateral triangle on the circle of radius $\sqrt2$. Hint: use the $3 \times 3$ matrix with the columns $(a_i, 1)/\sqrt3$.
2. Show that no law on two points of the plane with the mean $0$ is isotropic. Find an isotropic law on two points with another mean.
:::

::: exercise exr:rvd-sum-isotropic {level=1}
Let $X$ and $Y$ be independent and isotropic in $\mathbb{R}^n$, with the means $\mu$ and $\nu$.

1. Compute $\mathbb{E}[(X + Y)(X + Y)^{\mathsf T}]$.
2. Suppose that $\mu = 0$. For which $s > 0$ is $s(X + Y)$ isotropic?
3. Find $X$ and $Y$ in dimension $1$ for which $X + Y$ itself is isotropic.
:::

::: exercise exr:rvd-isotropic-proof {level=2}
Prove the three parts of @prop:rvd-isotropic. For part 1 use the formula $4 x^{\mathsf T} \Sigma y = (x + y)^{\mathsf T} \Sigma (x + y) - (x - y)^{\mathsf T} \Sigma (x - y)$ for a symmetric matrix.
:::

::: exercise exr:rvd-whitening {level=2}
Let $X$ be a random vector in $\mathbb{R}^n$ whose matrix $\Sigma = \mathbb{E}[X X^{\mathsf T}]$ is invertible.

1. Let $A$ be a real $n \times n$ matrix. Prove that $AX$ is isotropic if and only if $A = Q \Sigma^{-1/2}$ with an orthogonal matrix $Q$.
2. Let $n = 2$, $\delta = \sqrt{\det \Sigma}$ and $\tau = \sqrt{\operatorname{tr} \Sigma + 2 \delta}$. Use the Cayley-Hamilton theorem to prove $\Sigma^{1/2} = (\Sigma + \delta I) / \tau$.
3. Compute $\Sigma^{-1/2}$ for the matrix of @fig:rvd-isotropic.
:::

::: exercise exr:rvd-variance-half {level=2}
1. Use the convexity of $\log \Gamma$ to show that $(\mathbb{E} \lvert g \rvert)^2 \ge n - 1$ for $n \ge 2$. So $\operatorname{Var} \lvert g \rvert \le 1$ in every dimension.
2. Prove $\big\lvert \sqrt a - 1 - \frac{a - 1}{2} + \frac{(a-1)^2}{8} \big\rvert \le \frac12 \lvert a - 1 \rvert^3$ for $a \ge 0$. Hint: put $a = z^2$ and take out the factor $(z - 1)^3$.
3. Let $a = \lvert g \rvert^2 / n$. Show that $\mathbb{E}[(a - 1)^2] = \frac2n$ and $\mathbb{E}[(a - 1)^4] = \frac{12 n^2 + 48 n}{n^4}$. Conclude that $\operatorname{Var} \lvert g \rvert \to \frac12$.
:::

::: exercise exr:rvd-archimedes {level=2}
Let $\theta$ be uniform on the sphere $S^2$ in $\mathbb{R}^3$.

1. Show that $\theta_1$ is uniform on $[-1, 1]$. Conclude that the part of the sphere between two parallel planes that meet it, at the distance $h$ from each other, has the area $2 \pi h$, wherever the planes are.
2. Which share of the surface of the earth is between the latitudes $30$ degrees south and $30$ degrees north? Take the earth as a ball.
3. For which $n$ is the law of $\theta_1$ on $S^{n-1}$ concentrated more at the ends of $[-1, 1]$ than in the middle?
:::

::: exercise exr:rvd-two-random {level=2}
Let $\theta$ and $\theta'$ be independent and uniform on $S^{n-1}$.

1. Show that $\mathbb{E} \langle \theta, \theta' \rangle^2 = \frac1n$.
2. Let $n \ge 3$. Show that $\frac{1}{2 \sqrt n} < \lvert \langle \theta, \theta' \rangle \rvert < \frac{2}{\sqrt n}$ with a probability of at least $0.35$.
3. For $n = 2$ the density @eq:rvd-one-coordinate is not bounded by $c_n$. Why? Compute $\mathbb{P}\big( \lvert \langle \theta, \theta' \rangle \rvert \le \frac{1}{2 \sqrt2} \big)$.
:::

::: exercise exr:rvd-basis-norm {level=3}
Let $X = \sqrt n \, e_J$ be the random vector of @ex:rvd-basis.

1. Prove that $\lVert X \rVert_{\psi_2} = \sqrt{n / \log(n + 1)}$. Hint: for a fixed $s$ the mean of $\exp(\langle X, x \rangle^2/s^2)$ is a convex function of $(x_1^2, \ldots, x_n^2)$.
2. Compare the result with the lower bound for $K$ that @eq:rvd-few-points gives for $N = n$ points.
3. Find an isotropic law on $2n$ points with the mean $0$ and the same norm.
:::

::: exercise exr:rvd-small-ball {level=3}
Let $X_1, \ldots, X_n$ be independent, and let each $X_i$ have a density that is at most $M$.

1. Show that $\mathbb{E} e^{-\lambda X_i^2} \le M \sqrt{\pi / \lambda}$ for $\lambda > 0$.
2. Prove that $\mathbb{P}(\lvert X \rvert \le t \sqrt n) \le (C M t)^n$ for all $t > 0$, with $C = \sqrt{2 \pi e}$. Compare this for the standard Gaussian vector and $t = 0.1$ with the bound from @eq:rvd-norm-tail.
3. Show with @ex:rvd-sparse that the bounded densities are needed.
:::

::: exercise exr:rvd-ball {level=3}
Let $U$ be uniform in the unit ball of $\mathbb{R}^n$ and $X = \sqrt{n + 2} \; U$.

1. Show that $X$ is isotropic.
2. Show that $\lVert X \rVert_{\psi_2} \le \sqrt8$ for every $n$. Hint: @alg:rvd-sphere and @thm:rvd-sphere.
:::

::: exercise exr:rvd-five-cycle {level=3}
Let the graph be the cycle with $5$ vertices and the weights $1$.

1. Let $u_k = (\cos \frac{4 \pi k}{5}, \sin \frac{4 \pi k}{5})$ for $k = 0, \ldots, 4$. Compute the sum over the edges in @eq:rvd-cut for these vectors.
2. Prove that this is the maximum $M_v$. Hint: write $\sum \langle u_i, u_j \rangle$ over the edges with the adjacency matrix, and use its least eigenvalue $2 \cos \frac{4\pi}{5}$.
3. Compute the mean value of the rounded cut, the largest cut $M$, and the two ratios to $M_v$. Show that the rounding finds a largest cut almost surely.
:::

::: exercise exr:rvd-psd-grothendieck {level=3}
Let $A = (a_{ij})$ be a positive semidefinite $N \times N$ matrix with $\sum a_{ij} s_i s_j \le 1$ for all $s \in \{-1, 1\}^N$.

1. Let $B$ be another positive semidefinite $N \times N$ matrix. Show that $\sum a_{ij} b_{ij} \ge 0$.
2. Prove that $\sum a_{ij} \langle u_i, u_j \rangle \le \frac\pi2$ for all unit vectors $u_1, \ldots, u_N$ in a real Hilbert space. Hint: the arcsine has a power series with positive coefficients; use @eq:rvd-tensor-power.
3. Prove the same bound for $\big\lvert \sum a_{ij} \langle u_i, v_j \rangle \big\rvert$ with two families of unit vectors.
:::

::: exercise exr:rvd-frame {level=3}
Let $u_1, \ldots, u_N \in \mathbb{R}^n$ with $\sum u_i u_i^{\mathsf T} = A I_n$ and $A > 0$.

1. Write a formula that gives $x$ from the numbers $\langle x, u_i \rangle$, and show that $N \ge n$.
2. The numbers are measured with errors: $b_i = \langle x, u_i \rangle + z_i$ with independent $z_i$ with the mean $0$ and the variance $\sigma^2$. Put the $b_i$ in your formula and compute the mean of the squared error. What does it say for unit vectors $u_i$?
3. The number $\langle x, u_j \rangle$ is lost. Prove that $\lvert u_j \rvert^2 \le A$, and that the other numbers determine $x$ if and only if $\lvert u_j \rvert^2 < A$.
:::

::: exercise exr:rvd-total-variation {level=4 source=diaconisfreedman1987}
Let $f_n$ be the density of the first $k$ coordinates of $\sqrt n \, \theta$ and $\varphi_k$ the density of a standard Gaussian vector in $\mathbb{R}^k$. This exercise proves that $\int \lvert f_n - \varphi_k \rvert \, dx \le 40k/n$ for $1 \le k < n$.

1. Show that it is enough to take $n \ge 20 k$, and that the integral is at most $2 (\sup f_n / \varphi_k - 1)$.
2. Let $h(s) = \frac{n - k - 2}{2} \log(1 - \frac sn) + \frac s2$ for $0 \le s < n$ and $s_0 = k + 2$. Show that $h$ has its maximum at $s_0$, and that $h(s) - h(s_0) \ge - \frac{(s - s_0)^2}{n}$ for $0 \le s \le \frac n2$.
3. Let $S = \lvert x \rvert^2$ under the law $\varphi_k$. Show that $\sup f_n / \varphi_k = 1 / \mathbb{E} e^{h(S) - h(s_0)}$, where $e^{h(s)} = 0$ for $s \ge n$. Finish with $\mathbb{E}[(S - k - 2)^2] = 2k + 4$ and Chebyshev's inequality.
4. Let $X_1, X_2, \ldots$ be a sequence for which each vector $(X_1, \ldots, X_n)$ has a law that is invariant under rotations. Use the bound to describe the law of $(X_1, \ldots, X_k)$, and compare with the paper.
:::

::: exercise exr:rvd-greedy {level=2 compute=true}
The function `Greedy` in `examples/P8/vectors/` draws unit vectors one after the other. It keeps a vector if its products with all vectors kept before have an absolute value below $\varepsilon$.

1. Take $n = 50$ and $\varepsilon = 0.3$, and run it with $1{,}000$, $10{,}000$ and $100{,}000$ tries. How does the number of kept vectors grow?
2. Compare the numbers with @prop:rvd-almost-orthogonal. Where does its proof lose most?
3. Explain why at most one vector is kept in dimension $1$, and guess what happens for $n = 50$ and $\varepsilon = 0.1$. Test the guess.
:::

::: exercise exr:rvd-lean-trace {level=2 lean=true}
Prove part 2 of @prop:rvd-isotropic in Lean. The hypothesis `hiso` says that the matrix of the second moments is the identity matrix. Useful names are `EuclideanSpace.real_norm_sq_eq`, `integral_finsetSum` and `Matrix.trace_one`.

```lean
open MeasureTheory

example {Ω : Type*} {mΩ : MeasurableSpace Ω} {P : Measure Ω} {n : ℕ}
    {X : Ω → EuclideanSpace ℝ (Fin n)}
    (hint : ∀ i, Integrable (fun ω ↦ X ω i * X ω i) P)
    (hiso : (Matrix.of fun i j ↦ ∫ ω, X ω i * X ω j ∂P) = (1 : Matrix (Fin n) (Fin n) ℝ)) :
    ∫ ω, ‖X ω‖ ^ 2 ∂P = n := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain why the length of a Gaussian vector in dimension $1{,}000$ is almost constant, although each coordinate is random and the density is largest at the origin.
- **Discuss.** A program compares people by the Euclidean distance of $500$ measurements. When does @thm:rvd-norm say that this distance has no information, and which hypothesis would real data violate?
- **Project.** For a graph with $20$ vertices, look for the vector value in @eq:rvd-cut: move the $u_i$ one at a time to the best place. Round the result with $100$ Gaussian vectors, and compare the best cut with the largest cut from a full search.
