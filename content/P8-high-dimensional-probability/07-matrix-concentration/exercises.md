---
title: Exercises
---

::: exercise exr:mci-signs {level=1}
Let $S = \sum_{i \le n} \varepsilon_i e_i e_i^{\mathsf T}$. Compute $\sigma^2$ and $\lVert S \rVert$, and the bounds of @thm:mci-khinchin and @cor:mci-expectation for $\mathbb{E} \lVert S \rVert$.
:::

::: exercise exr:mci-projection {level=1}
Let $P$ be the matrix of an orthogonal projection of rank $k$, and $s \in \mathbb{R}$. Show that $e^{sP} = I + (e^s - 1)P$. What are $\operatorname{tr} e^{sP}$ and $\log(I + aP)$ for $a > -1$?
:::

::: exercise exr:mci-congruence {level=1}
Let $A \preceq B$ and $C \succeq 0$. Is $CAC \preceq CBC$? Is $C \succeq 0$ needed?
:::

::: exercise exr:mci-number {level=1}
Compute the bound of @cor:mci-expectation for $\sigma = M = 1$ and $n = 100$, and then for $n = 10^6$.
:::

::: exercise exr:mci-trace-monotone {level=2}
Prove @prop:mci-trace-monotone.
:::

::: exercise exr:mci-inverse {level=2}
Let $A$ be positive definite. Show that $\langle x, A^{-1} x \rangle = \max_y \big( 2 \langle x, y \rangle - \langle y, Ay \rangle \big)$, and conclude again that $A \preceq B$ gives $B^{-1} \preceq A^{-1}$.
:::

::: exercise exr:mci-rectangular {level=2}
Prove @cor:mci-rectangular with the matrix $X^\ast = \begin{bmatrix} 0 & X \\ X^{\mathsf T} & 0 \end{bmatrix}$. Show first that $\lambda_{\max}(X^\ast) = \lVert X \rVert$.
:::

::: exercise exr:mci-expectation {level=2}
Prove @cor:mci-expectation.

1. For $0 < \lambda < 3/M$ show that $\mathbb{E} \lambda_{\max}(S) \le \frac1\lambda (\log n + g\sigma^2)$, with $g$ from the proof of @thm:mci-bernstein. Then take $\frac1\lambda = \frac M3 + \frac{\sigma}{\sqrt{2 \log n}}$.
2. For the norm use the block matrix with the blocks $S$ and $-S$ on the diagonal.
:::

::: exercise exr:mci-commuting {level=2}
Let $A$ and $B$ be symmetric.

1. Let $AB = BA$. Show that $e^{A+B} = e^A e^B$, so @eq:mci-golden-thompson is an equality.
2. Let $e^{A+B} = e^A e^B$. Show that $AB = BA$.
:::

::: exercise exr:mci-three {level=3}
Let $A$, $B$ and $C$ be the matrices of @ex:mci-three. Show that $\operatorname{tr}(e^A e^B e^C) = \cosh s \, (2 - \sinh^2 s)$. For which $s$ is $\operatorname{tr} e^{A+B+C}$ larger than the absolute value of this number?
:::

::: exercise exr:mci-variational {level=3}
Prove @lem:mci-variational. Hint: compute $D(T \Vert P)$ for $P = e^{H + \log A}$.
:::

::: exercise exr:mci-root {level=3}
Let $0 \preceq A \preceq B$. Show that $A^{1/2} \preceq B^{1/2}$. Hint: for a positive definite $B$ show that $\lVert A^{1/2} B^{-1/2} \rVert \le 1$, and compare the eigenvalues of $A^{1/2} B^{-1/2}$ and $B^{-1/4} A^{1/2} B^{-1/4}$.
:::

::: exercise exr:mci-coupons {level=3}
Let $0 < \eta < 1$ and $N \le (1 - \eta) n \log n$ in @ex:mci-coupons, and let $Z$ be the number of coupons that do not occur.

1. Show that $\operatorname{Var} Z \le \mathbb{E} Z$, that $\mathbb{E} Z \to \infty$, and that $\mathbb{P}(Z = 0) \to 0$ for $n \to \infty$.
2. Conclude that the factor $n$ in the second line of @eq:mci-chernoff cannot be replaced by a constant.
:::

::: exercise exr:mci-khinchin {level=3}
Prove @thm:mci-khinchin, for signs and for Gaussian variables.
:::

::: exercise exr:mci-lower {level=3}
Let $S = \sum_i \varepsilon_i A_i$ and $\sigma^2 = \lVert \sum_i A_i^2 \rVert$. Show that $\mathbb{E} \lvert Sx \rvert^4 \le 3 \big( \mathbb{E} \lvert Sx \rvert^2 \big)^2$ for each $x \in \mathbb{R}^n$, and conclude that $\mathbb{E} \lVert S \rVert \ge \sigma/\sqrt3$.
:::

::: exercise exr:mci-schatten {level=4 source=buchholz2005}
Let $S = \sum_i \varepsilon_i A_i$, $V = \sum_i A_i^2$ and $p \ge 1$ an integer. Prove that
$$ \mathbb{E} \operatorname{tr} S^{2p} \le (2p - 1)^p \operatorname{tr} V^p . $$

1. Let $q \ge 1$ be odd and $W - Z = 2A$ for symmetric $W$, $Z$ and $A$. Show that $\operatorname{tr}\big( A(W^q - Z^q) \big) \le q \operatorname{tr}\big( A^2 (W^{q-1} + Z^{q-1}) \big)$.
2. Take the mean over one sign $\varepsilon_i$ first, and show that $\mathbb{E} \operatorname{tr} S^{2p} \le (2p - 1) \, \mathbb{E} \operatorname{tr}(V S^{2p-2})$.
3. Prove Hölder's inequality for the trace of a product of two positive semidefinite matrices, and finish.
4. Find a bound for $\mathbb{E} \lVert S \rVert$ of the order $\sigma \sqrt{1 + \log n}$ from this, without any exponential function.
:::

::: exercise exr:mci-families {level=2 compute=true}
The package has three lists of matrices: $e_i e_i^{\mathsf T}$ for $i \le n$ (`DiagonalFamily`), the matrices with the entry $1$ at all places with $\lvert i - j \rvert = k$ for $0 \le k < n$ (`ToeplitzFamily`), and the matrices $A_{ij}$ of @ex:mci-gaussian-full (`FullFamily`). Divide each list by its $\sigma$, so that all have the same variance. Compute the mean of $\lVert \sum_i \varepsilon_i A_i \rVert$ for $n = 8, 16, 32$, and compare it with @eq:mci-khinchin.
:::

::: exercise exr:mci-lean-congruence {level=2 lean=true}
Prove part 1 of @lem:mci-order-rules in Lean for a symmetric matrix $C$. The order on matrices in Mathlib is the one of @def:mci-loewner.

```lean
open scoped MatrixOrder

example {n : Type*} [Fintype n] (A B C : Matrix n n ℝ) (hC : C.IsSymm) (h : A ≤ B) :
    C * A * C ≤ C * B * C := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain why the proof of Hoeffding's inequality fails for matrices, and what Lieb's theorem puts in the place of $e^{a+b} = e^a e^b$.
- **Discuss.** A company fills the gaps in a table of ratings with the matrix $\hat A$ of @prop:mci-completion. People rate the films that they chose to see. Which hypothesis fails, and in which direction can the error go?
- **Project.** Replace the signs in `EdgeSum` by the values $1$ and $0$, subtract the mean, and compare the norm with @eq:mci-expectation for few and for many summands.
