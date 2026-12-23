---
title: Exercises
---

::: exercise exr:eym-iris-share {level=1}
The covariance matrix of the 150 iris flowers has the eigenvalues 4.2282, 0.2427, 0.0782 and 0.0238. Find the total variance, the share of each component and the least number of components that hold 95 percent of the variance.
:::

::: exercise exr:eym-rank-one {level=1}
Let $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$. Find its SVD, the best approximation $A_1$ of rank 1, and the errors $\lVert A - A_1 \rVert_2$ and $\lVert A - A_1 \rVert_F$.
:::

::: exercise exr:eym-double-centre {level=1}
Three points on a line sit at 0, 1 and 3. Write the matrix $D$ of their squared distances, and compute its double centring $B$ by @eq:eym-double-centre. Show that $B$ has rank 1, and find the points that classical scaling gives in dimension 1.
:::

::: exercise exr:eym-ky-fan-small {level=1 compute=true}
Let $A = X_c$ be the centred $150 \times 4$ matrix of the iris flowers. Find its singular values from the eigenvalues of @exr:eym-iris-share and $\sigma_j^2 = (n - 1) \lambda_j$. Then find the least error of an approximation of rank 1 in the 2-norm, the Frobenius norm, the nuclear norm and the Ky Fan 2-norm, and name the matrix that attains all four.
:::

::: exercise exr:eym-gauge-monotone {level=2}
Give a second proof of @prop:eym-gauge-monotone. Let $0 \le x_i \le y_i$ for all $i$. Show that $x$ lies in the convex hull of the $2^\nu$ vectors $D y$, where $D$ runs over the diagonal matrices with entries $\pm 1$. Use induction on $\nu$. Then conclude $\Phi(x) \le \Phi(y)$ from the convexity of $\Phi$.
:::

::: exercise exr:eym-ui-gauge {level=2}
This exercise fills in two details of @prop:eym-ui-gauge.

1. Let $m = 2$ and $n = 3$. For the swap $P$ of the two entries of $x \in \mathbb{R}^2$, write the orthogonal matrices $\tilde P$ and $\tilde P'$ with $\operatorname{diag}(Px) = \tilde P \operatorname{diag}(x) \tilde P'^{\mathsf T}$.
2. Let $\Phi(x) = \lvert x_1 \rvert + 2 \lvert x_2 \rvert$ on $\mathbb{R}^2$, a norm that is not symmetric. Show that $N(A) = \Phi(\sigma(A))$ is not a norm on the $2 \times 2$ matrices, using $\operatorname{diag}(1, 0)$ and $\operatorname{diag}(0, 1)$.
:::

::: exercise exr:eym-gram-trick {level=2}
Prove @prop:eym-gram-trick from the thin SVD $X_c = U \Sigma V^{\mathsf T}$. For $n = 100$ and $p = 20000$, compare the costs of the eigenvalue problems of $G$ and of $S$ to leading order.
:::

::: exercise exr:eym-two-norm-unique {level=2}
Let $A = \operatorname{diag}(2, 1)$ and $k = 1$. Show that every $B = \operatorname{diag}(b, 0)$ with $1 \le b \le 3$ is a best approximation of rank 1 in the 2-norm. Which of them is best in the Frobenius norm? Explain why this does not contradict @thm:eym-frobenius-unique.
:::

::: exercise exr:eym-standardize {level=2 compute=true}
Let $Z$ be the standardized data of $X$, with correlation matrix $R = Z^{\mathsf T} Z / (n - 1)$. Show that the eigenvalues of $R$ sum to $p$, so Kaiser's rule keeps the components with $\lambda_j > 1$. Check the sum for the penguins. Then compute the eigenvalues of the covariance matrix of the raw penguins, with the bill and flipper measures in mm and the body mass first in g and then in kg. In each case find the count of Kaiser's rule, the share of the first component and the variable with the largest loading on it. What does this say about principal components of the covariance matrix?
:::

::: exercise exr:eym-schatten-direct {level=3}
Let $1 \le p < \infty$ and $\operatorname{rank} B \le k$. Prove $\lVert A - B \rVert_{S_p}^p \ge \sum_{j > k} \sigma_j^p$ directly from @eq:eym-weyl-shift, without gauge functions. Then prove the 2-norm case of @thm:eym-mirsky-approximation in the same way. Which step of the general proof does each of these replace?
:::

::: exercise exr:eym-frobenius-unique {level=3}
1. Let $A = \operatorname{diag}(1, 1, 0)$ and $k = 1$. Show that $B = A w w^{\mathsf T}$ is a best approximation of rank 1 in the Frobenius norm for every unit vector $w$ in the span of $e_1$ and $e_2$. So @thm:eym-frobenius-unique needs $\sigma_k > \sigma_{k+1}$.
2. Show that every best approximation $B$ in the Frobenius norm satisfies $B = PA$, where $P$ is the orthogonal projector onto the column space of $B$.
:::

::: exercise exr:eym-torgerson {level=3}
1. Show that the points $Y = Q_r \Lambda_r^{1/2}$ of @thm:eym-torgerson have mean 0, that is $\mathbf{1}^{\mathsf T} Y = 0$.
2. Four points form a cycle in which neighbours are at distance 1 and opposite points are at distance 2. Check that this is a metric. Write $D$, compute $B$ and its eigenvalues, and conclude that no points of any $\mathbb{R}^k$ have these distances.
:::

::: exercise exr:eym-direction-stability {level=3}
Prove the second claim of @thm:eym-direction-stability. Use Weyl's theorem (@cor:man-weyl) to show $\lambda_k(S) \ge \lambda_k(\Sigma) - \lVert S - \Sigma \rVert_2$, and deduce $\delta \ge g / 2$ when $\lVert S - \Sigma \rVert_2 \le g / 2$. Then let $p = 2$ and $\Sigma = \operatorname{diag}(1, 0)$. For each $\varepsilon > 0$, find $S$ with $\lVert S - \Sigma \rVert_2 = \frac12 + \varepsilon$ whose first direction is perpendicular to that of $\Sigma$. So the condition $\lVert S - \Sigma \rVert_2 \le g / 2$ cannot be weakened.
:::

::: exercise exr:eym-mirsky-gauge {level=4 source=mirsky1960}
Prove the converse in @prop:eym-ui-gauge, as Mirsky did: for every symmetric gauge function $\Phi$ the function $A \mapsto \Phi(\sigma(A))$ satisfies the triangle inequality. Let $\Phi^D(y) = \max \{ x^{\mathsf T} y : \Phi(x) \le 1 \}$ be the dual gauge function. Show that $\Phi^D$ is a symmetric gauge function and that $\Phi(x) = \max \{ x^{\mathsf T} y : \Phi^D(y) \le 1 \}$. Then use von Neumann's trace inequality @eq:cond-trace-inequality to show
$$ \Phi(\sigma(A)) = \max \{ \operatorname{tr}(B^{\mathsf T} A) : \Phi^D(\sigma(B)) \le 1 \} , $$
a maximum of linear functions of $A$.
:::

::: exercise exr:eym-ppca {level=4 source=tipping1999}
Derive @thm:eym-ppca, following Tipping and Bishop. Write the log-likelihood of the model as $\ell = -\frac n2 \bigl( p \log 2\pi + \log \det C + \operatorname{tr}(C^{-1} S_n) \bigr)$ after $\hat \mu = \bar x$. Show that at a stationary point $S_n C^{-1} W = W$. Write the SVD $W = U L R^{\mathsf T}$, and show that each column of $U$ with $l_j > 0$ is an eigenvector of $S_n$, for an eigenvalue $\lambda$ with $l_j^2 = \lambda - \sigma^2$. Then find $\hat \sigma^2$, and show that the maximum takes the $q$ largest eigenvalues.
:::

::: exercise exr:eym-digits-tails {level=2 compute=true}
Use the package `examples/C5/pca` or your own program on the digits.

1. Find the least number of components that hold 80, 90 and 95 percent of the variance.
2. For $k = 1, \dots, 40$, compute the 2-norm, the Frobenius norm and the nuclear norm of $X_c - A_k$ from the singular values of this matrix. Compare them with the tails of the singular values of $X_c$.
3. At $k = 13$, compare the three relative errors and the error in the Ky Fan 2-norm.
:::

::: exercise exr:eym-cities-chord {level=2 compute=true}
Use the 20 cities of `cities.csv` and a sphere of radius 6371 km.

1. Square the great-circle distances, double centre, and count the positive and negative eigenvalues of $B$.
2. Do the same for the chord distances $2 \cdot 6371 \sin(\theta_{ij} / 2)$, where $\theta_{ij}$ is the angle between the cities at the centre of the Earth. Show that $B$ has rank 3, and that classical scaling in dimension 3 gives back the chord distances.
3. For the great-circle distances, what share of the positive eigenvalues do two and three dimensions hold?
:::

::: exercise exr:eym-lean-trace {level=2 lean=true}
In Lean with Mathlib, prove that the trace of a real symmetric matrix is the sum of its eigenvalues. Applied to $S$, this says that the total variance $\operatorname{tr} S$ is the sum of the variances $\lambda_j$ of the components. The lemma `Matrix.IsHermitian.trace_eq_sum_eigenvalues` states it with a coercion to the scalars, and `simpa` removes the coercion.

```lean
import Mathlib.Analysis.Matrix.Spectrum

theorem eym_trace_eq_sum_eigenvalues {n : Type*} [Fintype n] [DecidableEq n]
    (S : Matrix n n ℝ) (hS : S.IsHermitian) :
    S.trace = ∑ i, hS.eigenvalues i := by
  sorry
```
:::

::: lean exr:eym-lean-trace
:::

## Talk about it

- Kaiser's rule, parallel analysis and the share of variance give 14, 9 and 13 components for the digits. Which would you report, and what would you say about the others?
- The bootstrap says the first loading of the penguins is stable. Does a stable loading mean that it measures something real about the birds?
- Classical scaling squeezes London and Lagos onto almost one point. When is a map that distorts some distances still useful?
