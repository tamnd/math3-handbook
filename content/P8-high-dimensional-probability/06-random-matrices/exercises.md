---
title: Exercises
---

::: exercise exr:rmn-interval {level=1}
Let $T = [0, 1]$ and $\varepsilon = \frac{1}{10}$. Compute $P(T, 2 \varepsilon)$, $N(T, \varepsilon)$ and $P(T, \varepsilon)$, and compare them with @eq:rmn-packing. How many closed balls of radius $\frac{1}{10}$ are enough?
:::

::: exercise exr:rmn-row {level=1}
Let $m = 1$, so that $A$ is one isotropic row $X^{\mathsf T}$ in $\mathbb{R}^n$ with $\lVert X \rVert_{\psi_2} \le K$. What are $s_1(A)$ and $s_n(A)$? What does @thm:rmn-two-sided say about $\lvert X \rvert$, and what does @thm:rvd-norm say if the coordinates are independent?
:::

::: exercise exr:rmn-diagonal {level=1}
Let $D$ be an $n \times n$ diagonal matrix.

1. The diagonal entries are independent random signs. Compute $\lVert D \rVert$ and compare it with @eq:rmn-upper.
2. The diagonal entries are independent with the law $N(0, 1)$. Of which order is $\lVert D \rVert$? Use @prop:sgv-gaussian-maximum.
:::

::: exercise exr:rmn-equality {level=1}
1. Find a set $T$ with two points and an $\varepsilon$ with $P(T, 2 \varepsilon) = N(T, \varepsilon) = P(T, \varepsilon) = 2$.
2. Find a set $T$ with three points and an $\varepsilon$ with $P(T, 2 \varepsilon) = 1$ and $N(T, \varepsilon) = 3$.
:::

::: exercise exr:rmn-packing {level=2}
Prove @prop:rmn-packing. Treat the case that a number is $\infty$.
:::

::: exercise exr:rmn-net-norm {level=2}
Prove both parts of @lem:rmn-net-norm. For part 2 use that a symmetric matrix $S$ has a unit eigenvector $x$ with $\lvert \langle Sx, x \rangle \rvert = \lVert S \rVert$.
:::

::: exercise exr:rmn-cube {level=2}
Let $T = \{0, 1\}^n$ with the Hamming distance $d_H$, and $V(n, r) = \sum_{j \le r} \binom nj$.

1. Prove $\frac{2^n}{V(n, r)} \le P(T, d_H, r + 1)$ and $P(T, d_H, 2s + 1) \le \frac{2^n}{V(n, s)}$ for integers $r, s \ge 0$.
2. Prove with @thm:hoeffding that $T$ has at least $e^{n/8}$ points with all distances greater than $n/4$.
:::

::: exercise exr:rmn-symmetric {level=2}
Let $S$ be a symmetric random $n \times n$ matrix. Its entries on and above the diagonal are independent, with mean $0$ and $\lVert S_{ij} \rVert_{\psi_2} \le K$. Prove that $\lVert S \rVert \le 9K (\sqrt n + t)$ with a probability of at least $1 - 2e^{-t^2}$, for every $t \ge 0$.
:::

::: exercise exr:rmn-decoupling {level=2}
Prove @lem:rmn-decoupling.

1. Let $\delta_1, \ldots, \delta_n$ be independent of $X$ and of each other, with the values $0$ and $1$ of probability $\frac12$. Show that $\langle X, BX \rangle$ is the mean over $\delta$ of $4 \sum_{i,j} \delta_i (1 - \delta_j) b_{ij} X_i X_j$, and use Jensen's inequality.
2. Conclude that there is a set $I$ with $\mathbb{E} F(\langle X, BX \rangle) \le \mathbb{E} F\big( 4 \sum_{i \in I, j \notin I} b_{ij} X_i X_j' \big)$.
3. Add the other terms of $4 \langle X, BX' \rangle$. Show that they have the conditional mean $0$, and use Jensen's inequality again.
:::

::: exercise exr:rmn-mean-norm {level=2}
Let $A$ be as in @thm:rmn-upper. Show that $\mathbb{E} \lVert A \rVert \le 12K(\sqrt m + \sqrt n)$. Hint: $\mathbb{E} Z \le a + \int_a^\infty \mathbb{P}(Z > u) \, du$ for $Z \ge 0$ and $a \ge 0$.
:::

::: exercise exr:rmn-lower {level=3}
Let $G$ be an $m \times n$ matrix with independent entries of the law $N(0, 1)$.

1. Show that $\mathbb{E} \lVert G \rVert \ge \frac{1}{\sqrt{2\pi}} (\sqrt m + \sqrt n)$. Hint: $\sqrt m \, \lvert z \rvert \ge \sum_i \lvert z_i \rvert$ for $z \in \mathbb{R}^m$.
2. Let $G_1$ be the first row and $x = G_1/\lvert G_1 \rvert$. Find the law of $\lvert Gx \rvert^2$, and conclude that $\mathbb{E} \lVert G \rVert^2 \ge m + n - 1$.
:::

::: exercise exr:rmn-distance {level=3}
Prove @cor:rmn-distance. Compute $\mathbb{E} \operatorname{dist}(X, E)^2$, and treat the square root as in the proof of @thm:rmn-two-sided. Why is $K \ge 1$?
:::

::: exercise exr:rmn-low-rank {level=3}
Let $1 \le r \le \min(m, n)$, and let $R_r$ be the set of the real $m \times n$ matrices $X$ of rank at most $r$ with $\lVert X \rVert_F \le 1$. Prove for $0 < \varepsilon \le 1$
$$ N(R_r, \lVert \cdot \rVert_F, \varepsilon) \le \Big( \frac5\varepsilon \Big)^{(m + n) r} . $$
Hint: write $X = Y Z^{\mathsf T}$ with $\lVert Y \rVert_F \le 1$ and $Z^{\mathsf T} Z = I_r$. The proof of @eq:rmn-volume holds for every norm on $\mathbb{R}^d$.
:::

::: exercise exr:rmn-density {level=3}
Let $G$ be as in @thm:rmn-smallest and $R = \lvert G^{-1} e_1 \rvert$.

1. Find the density of $1/R$ and the density of $R$.
2. Show that $G^{-1} e_1 / R$ is uniform on $S^{n-1}$ and independent of $R$. Hint: $G$ and $GU$ have the same law for an orthogonal $U$.
3. Use $\lVert G^{-1} \rVert_F^2 = \sum_i \lvert G^{-1} e_i \rvert^2$ and the union bound to bound $\mathbb{P}(s_n(G) \le \varepsilon/\sqrt n)$. What does the random direction in the proof of @thm:rmn-smallest gain?
:::

::: exercise exr:rmn-three-groups {level=3}
Let $n$ people be in three groups of the size $n/3$, with the probability $p$ inside a group and $q < p$ between groups, also on the diagonal of the table $A$. Let $\bar A = \mathbb{E} A$.

1. Find the eigenvalues of $\bar A$. Why does @thm:rmn-davis-kahan not apply to the second one?
2. Let $E = A - \bar A$, let $h = n(p - q)/3$ and suppose $\lVert E \rVert \le h/2$. Let $Y$ be the $n \times 3$ matrix whose columns are orthonormal eigenvectors of $A$ for its three largest eigenvalues, and $\Pi$ the projection to the image of $\bar A$. Show that $\lVert Y - \Pi Y \rVert \le 2 \lVert E \rVert / h$.
3. Show that the rows of $\sqrt n \, \Pi Y$ are constant on the groups, and that the rows of different groups have a distance of at least $2$, if $\lVert E \rVert \le h/4$. How many rows of $\sqrt n \, Y$ can have a distance above $\frac12$ from the row of their group in $\sqrt n \, \Pi Y$?
:::

::: exercise exr:rmn-komlos {level=4 source=komlos1967}
Let $A$ be an $n \times n$ matrix of independent random signs. Prove that $\mathbb{P}(A \text{ is singular}) \to 0$ for $n \to \infty$.

1. A subspace of $\mathbb{R}^n$ of dimension $k$ contains at most $2^k$ vectors of signs. Use this for the first $n - L$ rows.
2. Let $a \in \mathbb{R}^n$ have at least $k \ge 1$ nonzero coordinates. Show that a row is orthogonal to $a$ with a probability of at most $\binom{k}{\lfloor k/2 \rfloor} 2^{-k}$.
3. Let $L = \lceil \log n \rceil$. Show that with a probability that tends to $1$ no nonzero vector with fewer than $n/20$ nonzero coordinates is orthogonal to the first $n - L$ rows.
:::

::: exercise exr:rmn-errors {level=2 compute=true}
The function `Network` in `examples/P8/matrices/` draws a table with two groups of $n/2$ people, and `Errors` counts the people whom the second eigenvector puts in the wrong group.

1. Take $n = 400$ and $p + q = 0.4$. Compute the mean number of errors for $20$ tables each, for $p - q = 0.20, 0.16, 0.12, 0.08$ and $0.04$.
2. Compare the second eigenvalue $n(p-q)/2$ of $\bar A$ with the norm of the noise, which is about $2 \sqrt{n \cdot 0.2 \cdot 0.8} = 16$ here. Where does the method fail?
:::

::: exercise exr:rmn-lean-net {level=2 lean=true}
Prove the main step of @eq:rmn-net-symmetric in Lean. The hypothesis `hS` gives a unit vector at which the form has the absolute value $\lVert S \rVert$. For a symmetric $S$ on a space of finite dimension it exists.

```lean
open scoped InnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (S : E →L[ℝ] E) (N : Set E) (ε M : ℝ) (hε : ε < 1 / 2)
    (hS : ∃ x, ‖x‖ = 1 ∧ |⟪S x, x⟫_ℝ| = ‖S‖)
    (hN : ∀ x, ‖x‖ = 1 → ∃ y ∈ N, ‖y‖ = 1 ∧ ‖x - y‖ ≤ ε)
    (hM : ∀ y ∈ N, |⟪S y, y⟫_ℝ| ≤ M) :
    ‖S‖ ≤ M / (1 - 2 * ε) := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain why a bound for one direction is not a bound for the norm, and how a finite set of directions and a tail repair this.
- **Discuss.** A company sorts its users into two groups with the second eigenvector of a table of contacts. Which hypotheses of @thm:rmn-communities can fail in real data, and what does the method return if there are no groups?
- **Project.** Draw $n \times n$ matrices of signs for $n$ from $2$ to $12$ and count the singular ones. Compare the share with the probability that two rows or two columns are equal or opposite.
