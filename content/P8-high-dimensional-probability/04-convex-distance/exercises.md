---
title: Exercises
---

::: exercise exr:tcd-by-hand {level=1}
Let $x = (1, 1, 1)$ and $A = \{(0, 1, 1), (1, 0, 1)\}$ in $\{0, 1\}^3$.

1. Find $d_H(x, A)$, the patterns of difference, and $d_T(x, A)$.
2. Which prices attain the supremum in @eq:tcd-convex-distance?
3. Add the point $(1, 1, 0)$ to $A$. What is the convex distance now?
:::

::: exercise exr:tcd-one-point-set {level=1}
Let $X$ be uniform on $\{1, \ldots, m\}^n$ with $m \ge 2$, and let $A = \{y\}$.

1. Compute $\mathbb{P}(A) \, \mathbb{E} \, e^{d_T(X, A)^2/4}$. Check that it is less than $1$.
2. Which bound does @eq:tcd-talagrand give for $\mathbb{P}(d_H(X, y) \ge s)$? Show that this bound is above $1$ for each $s \le n$.
:::

::: exercise exr:tcd-maximum {level=1}
1. Is $f(x) = \max_i x_i$ convex on $[0, 1]^n$? Is it $1$-Lipschitz?
2. Which bound does @thm:tcd-convex give for it? For which $t$ does the bound say something?
3. Let $a_1, \ldots, a_N \in \mathbb{R}^n$ have $\lvert a_j \rvert \le 1$. Show that $f(x) = \max_j \langle a_j, x \rangle$ is convex and $1$-Lipschitz. Which part of the bound depends on $N$?
:::

::: exercise exr:tcd-hamming {level=1}
1. Let $S = \{0, 1\}^n$ and $x = 0$. Find $d_H(x, A)$ and $d_T(x, A)$ for the set $A$ of the points with exactly one $1$. Compare with @eq:tcd-compare.
2. Let $A \ne \emptyset$ be compact. Deduce from @thm:tcd-talagrand that $\mathbb{P}(A) \, \mathbb{P}(d_H(X, A) \ge s) \le e^{-s^2/(4n)}$ for $s \ge 0$. Compare the exponent with the one in @eq:cms-cube-sets for large $s$.
:::

::: exercise exr:tcd-hull {level=2}
Prove @prop:tcd-hull.

1. Show that $V(x, A)$ is compact and convex, so the minimum exists.
2. Let $v \in V(x, A)$ and let $\alpha$ be allowed in @eq:tcd-convex-distance. Show that $\min_{u \in U(x, A)} \langle \alpha, u \rangle \le \lvert v \rvert$.
3. Let $v \ne 0$ be the point of $V(x, A)$ nearest to $0$. Show with @thm:lsp-projection that $\langle v, u \rangle \ge \lvert v \rvert^2$ for all $u \in V(x, A)$, and finish the proof. What happens for $v = 0$?
:::

::: exercise exr:tcd-exponent {level=2}
Prove @lem:tcd-exponent.

1. For a fixed $r$ find the $\lambda \in [0, 1]$ for which $-\lambda \log r + \frac14 (1 - \lambda)^2$ is least.
2. Prove @eq:tcd-exponent for $r \le e^{-1/2}$.
3. Let $r = e^{-y}$ with $0 \le y \le \frac12$. Show that the claim is $h(y) \ge 0$ for $h(y) = \log(2 - e^{-y}) - y + y^2$, and that $h(0) = h'(0) = 0$ and $h'' \ge 0$.
:::

::: exercise exr:tcd-mean {level=2}
Let $Y = f(X)$ be as in @thm:tcd-convex.

1. Show that $\lvert \mathbb{E}Y - Mf \rvert \le \int_0^\infty \min(1, 4e^{-t^2/4}) \, dt < 3.21$.
2. Show that $\min(1, 4e^{-u}) \le 2e^{-u/2}$ for $u \ge 0$. Deduce from @lem:cms-median-mean that $\mathbb{P}(\lvert Y - \mathbb{E}Y \rvert \ge t) \le 2e^{-t^2/96}$ for $t \ge 0$.
:::

::: exercise exr:tcd-eigenvalue {level=2}
Let $R$ be a random symmetric $n \times n$ matrix. The entries $r_{ij}$ with $i \le j$ are independent and in $[-K, K]$, where $K > 0$. Let $\lambda_1 \ge \cdots \ge \lambda_n$ be its eigenvalues.

1. Show that $\lambda_1$ is a convex function of the entries $r_{ij}$ with $i \le j$, and that it is $\sqrt2$-Lipschitz.
2. Let $M$ be a median of $\lambda_1$. Prove $\mathbb{P}(\lvert \lambda_1 - M \rvert \ge t) \le 4e^{-t^2/(32K^2)}$ for $t \ge 0$.
3. Prove a bound of the same kind for $\lambda_1 + \cdots + \lambda_k$. How does it depend on $k$?
:::

::: exercise exr:tcd-measurable {level=2}
Prove @lem:tcd-measurable. Let $x^{(k)} \to x$ in $S$ with $d_T(x^{(k)}, A) \le a$ for all $k$.

1. Show that one can pass to a subsequence such that the set $U = U(x^{(k)}, A)$ is the same for all $k$.
2. Let $u \in U$. Find a $y \in A$ with $h(x, y)_i \le u_i$ for all $i$. Hint: choose $y^{(k)} \in A$ with $h(x^{(k)}, y^{(k)}) = u$ and use compactness.
3. Conclude that $d_T(x, A) \le a$. Give an example in which $d_T(x, A)$ is smaller than the limit of the $d_T(x^{(k)}, A)$.
:::

::: exercise exr:tcd-squares {level=3}
Prove @lem:tcd-squares.

1. Let $D$ be a right triangle with the hypotenuse from $P$ to $Q$, and let $p \in D$. Show that $\lvert P - p \rvert^2 + \lvert p - Q \rvert^2 \le \lvert P - Q \rvert^2$.
2. Let $D$ be a right triangle with two equal sides and the hypotenuse from $P$ to $Q$ of length $h$. Show that for finitely many points of $D$ there is a path from $P$ to $Q$ through all of them for which the sum of the squares of the steps is at most $h^2$. Hint: cut $D$ by the altitude from the right angle at $R$ into two triangles, join a path from $P$ to $R$ and a path from $R$ to $Q$, and leave out $R$.
3. Cut the square by a diagonal and prove the lemma.
:::

::: exercise exr:tcd-bins {level=3}
A bin holds a total weight of $1$. Let $B(x)$ be the least number of bins that hold $n$ items with the weights $x_1, \ldots, x_n \in [0, b]$, where $0 < b \le 1$.

1. Show that items with the total weight $w$ fit into at most $2w + 1$ bins.
2. Show that $B(x) \le B(y) + 1 + 2 \sum_i x_i \mathbf{1}_{x_i \ne y_i}$ for all $x, y \in [0, b]^n$.
3. Let $X_1, \ldots, X_n$ be independent with values in $[0, b]$, and let $M$ be a median of $B(X)$. Show that $\mathbb{P}(\lvert B(X) - M \rvert \ge 1 + t) \le 4 e^{-t^2/(16b^2n)}$ for $t > 0$.
4. Which bound do bounded differences give? For which $b$ is the bound of part 3 better in its order?
:::

::: exercise exr:tcd-tour-mean {level=3}
Prove @prop:tcd-tour-mean.

1. Deduce $T(x) \le 2\sqrt N$ from @lem:tcd-squares.
2. Let $X_1, \ldots, X_N$ be independent and uniform, $N \ge 2$, and let $D_i$ be the distance from $X_i$ to the nearest other point. Show that $\mathbb{P}(D_i \ge r) \ge (1 - \pi r^2)^{N-1}$ for $0 \le r \le \pi^{-1/2}$, and that $T(X) \ge \sum_i D_i$.
3. Show that $\mathbb{E}D_i \ge \frac1{2 \sqrt N}$. Hint: for $J_k = \int_0^{\pi/2} \cos^k\varphi \, d\varphi$ we have $J_{k-1}J_k = \frac\pi{2k}$.
:::

::: exercise exr:tcd-lower-tail {level=3}
This exercise finds the place of the convexity in the lower tail of @thm:tcd-convex.

1. In the proof of the lower tail, which of the two sets has to be convex? Show that the theorem holds for each $1$-Lipschitz function $f$ for which all sets $\{ f \le a \}$ are convex.
2. Let $n$ be even, let $X$ be uniform on $\{0, 1\}^n$, and let $A$ be the set of @sec:tcd-opening. The function $f(x) = -d(x, A)$ on $[0, 1]^n$ is $1$-Lipschitz. Show that $\mathbb{P}(f(X) \le Mf - n^{1/4})$ does not tend to $0$ for $n \to \infty$. Which step of the proof fails?
3. Let $f$ be concave and $1$-Lipschitz. Which set is convex now, and which level gives which tail?
:::

::: exercise exr:tcd-banach {level=3}
Let $N = \lVert \sum \varepsilon_i v_i \rVert$ and $\sigma > 0$ be as in @cor:tcd-banach.

1. Show that $\sigma$ is finite, and that it is the least Lipschitz constant of $x \mapsto \lVert \sum x_i v_i \rVert$ on $[-1, 1]^n$. Prove @cor:tcd-banach.
2. Let $a_1, \ldots, a_n$ be real numbers, $Y = \sum \varepsilon_i a_i$ and $s^2 = \sum a_i^2$. Show that $\mathbb{E}Y^4 \le 3s^4$. Deduce $s \le \sqrt3 \, \mathbb{E} \lvert Y \rvert$ with Hölder's inequality.
3. Conclude that $\sigma \le \sqrt3 \, \mathbb{E}N$ and that $(\mathbb{E}N^2)^{1/2} \le 14 \, \mathbb{E}N$. The constant depends neither on the space nor on $n$.
:::

::: exercise exr:tcd-constant {level=3}
Let $\kappa > \frac14$. This exercise shows that $\mathbb{P}(A) \, \mathbb{E} \, e^{\kappa d_T(X, A)^2} \le 1$ is false for some product and some set $A$. We may take $\kappa < \frac12$, because the left side grows with $\kappa$.

Choose $p \in (0, 1)$ with $\kappa' = \kappa(1 - p) > \frac14$. Let $X_1, \ldots, X_n$ be independent and $1$ with the probability $p$, and $0$ otherwise. Let $s_n = \sqrt{np(1-p)}$ and $a, b > 0$, and let $A$ be the set of the points of $\{0, 1\}^n$ with at most $np - as_n$ ones.

1. Let $x$ have at least $np + bs_n$ ones. Show with @eq:tcd-levels that $d_T(x, A)^2 \ge \frac{(a + b)^2s_n^2}{np + bs_n}$.
2. Show that $\liminf_{n \to \infty} \mathbb{P}(A) \, \mathbb{E} \, e^{\kappa d_T(X, A)^2} \ge \Phi(-a) \, \Phi(-b) \, e^{\kappa'(a + b)^2}$.
3. Take $b = \frac{2\kappa'a}{1 - 2\kappa'}$ and let $a \to \infty$.
:::

::: exercise exr:tcd-passage {level=4 source=kesten1993}
Give each edge $e$ between neighbors of the lattice $\mathbb{Z}^d$, $d \ge 2$, a random time $X_e \in [0, 1]$, independently. The time of a path is the sum of the times of its edges. Let $T_n$ be the least time of a path from $0$ to the point $(n, 0, \ldots, 0)$. This is the first passage time, and the method is from [@talagrand1995].

1. Suppose that $X_e \ge \delta > 0$ for all $e$. Show that a path with the least time exists, and that it has at most $n/\delta$ edges. So $T_n$ depends only on finitely many edges.
2. Let $\pi(x)$ be a path with the least time for the values $x$. Show that $-T_n$ satisfies @eq:tcd-weights with $\alpha_e(x) = 1$ for $e \in \pi(x)$ and $0$ otherwise. Prove $\mathbb{P}(\lvert T_n - M \rvert \ge t) \le 4e^{-\delta t^2/(4n)}$ for a median $M$ and $t \ge 0$.
3. Now consider only the paths in a finite box that contains $0$ and $(n, 0, \ldots, 0)$, and drop the hypothesis $X_e \ge \delta$. Suppose that for a constant $C$ there is, with a probability of at least $\frac34$, a path with the least time that has at most $Cn$ edges. Let $\eta$ be the probability that there is none. Show that $\mathbb{P}(T_n \le M - t) \le 2e^{-t^2/(4Cn)} + \eta$ and $\mathbb{P}(T_n \ge M + t) \le 4e^{-t^2/(4Cn)}$ for $t > 0$.
:::

::: exercise exr:tcd-random-set {level=2 compute=true}
Let $A$ be a set of $m$ random points of $\{0, 1\}^{10}$, for $m = 10$, $50$, $100$ and $300$.

1. Compute $d_T(x, A)$ for all $1{,}024$ points $x$ with @alg:tcd-least-norm. Find the largest convex distance and the largest Hamming distance.
2. Compute $\mathbb{P}(A) \, \mathbb{E} \, e^{d_T(X, A)^2/4}$ for the uniform law. Repeat it for independent bits that are $1$ with the probability $\frac1{10}$.
3. Compare the products with $1$. For which sets is @thm:tcd-talagrand nearly sharp?
:::

::: exercise exr:tcd-lean-patterns {level=2 lean=true}
Prove in Lean that the pattern of difference of $x$ and $y$ has the squared length $d_H(x, y)$, and that no prices $\alpha$ with $\sum \alpha_i^2 = 1$ make $\{y\}$ more expensive than $\sqrt{d_H(x, y)}$. Together these are @ex:tcd-one-point. Useful names are `hammingDist`, `Finset.card_filter` and `Finset.sum_mul_sq_le_sq_mul_sq`.

```lean
theorem pattern_sq {n : ℕ} {β : Type*} [DecidableEq β] (x y : Fin n → β) :
    ∑ i, (if x i ≠ y i then (1 : ℝ) else 0) ^ 2 = hammingDist x y := by
  sorry

example {n : ℕ} {β : Type*} [DecidableEq β] (x y : Fin n → β) (α : Fin n → ℝ)
    (h : ∑ i, α i ^ 2 = 1) :
    (∑ i, α i * if x i ≠ y i then (1 : ℝ) else 0) ^ 2 ≤ hammingDist x y := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain the convex distance as a game: one player sets the prices of the coordinates, and the other one chooses a point of $A$. Play it for @ex:tcd-two-points.
- **Discuss.** A delivery service plans one tour each day through about $200$ addresses. Which hypotheses of @thm:tcd-tour hold for real addresses, and which conclusion about the length of the tours do you trust?
- **Project.** Choose a function of $n$ random inputs that interests you, such as the size of a largest matching or the length of a longest common subsequence. Look for weights as in @eq:tcd-weights, and compare the bound with a simulation.
