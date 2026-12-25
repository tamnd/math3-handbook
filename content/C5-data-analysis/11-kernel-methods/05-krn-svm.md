---
title: Support vector machines
---

C4 derived the support vector machine for points $x_i \in \mathbb{R}^p$ (there $a_i$) with labels $y_i \in \{-1, +1\}$. Its soft margin @eq:ldual-soft-margin minimizes $\frac12 \lVert w \rVert^2 + C \sum_i \xi_i$ subject to $y_i (\langle w, x_i \rangle + \beta) \ge 1 - \xi_i$ and $\xi \ge 0$. Its dual is @eq:ldual-svm-dual with the box $0 \le \lambda_i \le C$ (@prop:ldual-svm-dual), and @alg:ldual-svm-coordinate solves the dual two multipliers at a time. This section moves the method into an RKHS and proves that the kernel enters only through the Gram matrix.

## The hinge loss

A classifier $g = f + \beta$ predicts the label of $x$ by the sign of $g(x)$. On a labelled point $(x, y)$ its *margin* is $m = y \, g(x)$: positive when the sign is right, and large when the point is far on the right side.

::: definition def:krn-hinge (Hinge loss)
The **hinge loss** of a margin $m \in \mathbb{R}$ is $\max(0, 1 - m)$.
:::

::: lean def:krn-hinge
:::

The hinge loss lies above the 0-1 loss, which is 1 for $m \le 0$ and 0 for $m > 0$, so the sum of hinge losses bounds the number of training errors. @fig:krn-hinge compares it with two other convex losses that replace the 0-1 loss.

::: figure fig:krn-hinge {fig=c5-krn-hinge width=0.95}
Four losses against the margin $m$: the 0-1 loss, the hinge loss $\max(0, 1 - m)$, the logistic loss $\log_2(1 + e^{-m})$, which is 1 at $m = 0$, and the squared loss $(1 - m)^2$, which grows again for $m > 1$. The last three lie above the 0-1 loss.
:::

The soft margin is the hinge loss in disguise. For fixed $w$ and $\beta$, the objective increases with $\xi_i$, so the best $\xi_i$ is the larger of its bounds $1 - y_i (\langle w, x_i \rangle + \beta)$ and 0, the hinge loss of the margin of $x_i$. Eliminating $\xi$, the problem @eq:ldual-soft-margin becomes the minimization of $\frac12 \lVert w \rVert^2 + C \sum_i \max(0, 1 - y_i (\langle w, x_i \rangle + \beta))$, with no constraints.

## The kernel form

In the RKHS of the linear kernel the norm of $\langle w, \cdot \rangle$ is $\lVert w \rVert$ (@sec:krn-rkhs), which suggests the general form.

::: definition def:krn-soft-svm (Soft-margin support vector machine)
Let $k$ be a positive definite kernel on $\mathcal{X}$ with the RKHS $\mathcal{H}$, let $(x_i, y_i)$, $i = 1, \dots, n$, be labelled points with $y_i \in \{-1, +1\}$, and let $C > 0$. The **soft-margin support vector machine** minimizes
$$ \frac12 \lVert f \rVert_{\mathcal{H}}^2 + C \sum_{i = 1}^n \max\big(0, \, 1 - y_i (f(x_i) + \beta)\big) $$ {#eq:krn-soft-svm}
over $f \in \mathcal{H}$ and $\beta \in \mathbb{R}$, and it classifies $x$ by the sign of $f(x) + \beta$.
:::

::: lean def:krn-soft-svm
:::

::: theorem thm:krn-svm-dual (The kernel dual) {lean="none: this library has weak duality and the uniqueness of the minimizer, but not strong duality"}
In @def:krn-soft-svm, let both labels occur, and let $K$ be the Gram matrix of the points.

1. The problem @eq:krn-soft-svm has a minimizer $(f^*, \beta^*)$, and $f^*$ is unique.
2. The dual problem
$$ \text{maximize } \sum_i \lambda_i - \frac12 \sum_{i, l} \lambda_i \lambda_l \, y_i y_l \, K_{il} \quad \text{subject to} \quad 0 \le \lambda_i \le C , \quad \sum_i \lambda_i y_i = 0 $$ {#eq:krn-svm-dual}
has a maximizer, its value equals the minimum of @eq:krn-soft-svm, and for every maximizer $\lambda^*$
$$ f^*(x) + \beta^* = \sum_{i = 1}^n \lambda^*_i y_i \, k(x, x_i) + \beta^* . $$
:::

::: proof
*Points with the same Gram matrix.* By the spectral theorem $K = \sum_j \mu_j u_j u_j^{\mathsf T}$ with $\mu_j \ge 0$. Let $a_i \in \mathbb{R}^n$ have the entries $\sqrt{\mu_j} \, u_{ji}$. Then $\langle a_i, a_l \rangle = K_{il}$.

*Reduction to C4.* The objective has the form @eq:krn-penalized with an offset and $\Omega(t) = t^2 / 2$, so by @thm:krn-representer we may take $f = \sum_l c_l k(\cdot, x_l)$. Put $w = \sum_l c_l a_l$. By @eq:krn-finite, $f(x_i) = (K c)_i = \langle w, a_i \rangle$ and $\lVert f \rVert_{\mathcal{H}}^2 = c^{\mathsf T} K c = \lVert w \rVert^2$. So on these $f$ the objective equals that of the soft margin problem for the points $a_i$, with $\xi$ eliminated, at $w$ in the span of the $a_i$. A vector $w$ outside the span is the sum of its projection on the span and a part orthogonal to all $a_i$. That part changes no $\langle w, a_i \rangle$ and only adds to $\lVert w \rVert^2$. So the two problems have the same minimum, and a minimizer $w^*$ in $\mathbb{R}^n$ lies in the span and gives a minimizer $f^*$.

*Existence.* The point $w = 0$, $\beta = 0$, $\xi_i = 2$ is feasible with value $2 C n$. On the feasible points with value at most $2 C n$ we have $\lVert w \rVert^2 \le 4 C n$ and $0 \le \xi_i \le 2 n$. A point with $y_i = 1$ gives $\beta \ge 1 - \xi_i - \langle w, a_i \rangle$, and a point with $y_l = -1$ gives $\beta \le \xi_l - 1 - \langle w, a_l \rangle$. So this set is closed and bounded, and the continuous objective has a minimum on it. The objective is strictly convex in $w$, so $w^*$ is unique, and so is $f^*$ among the minimizers in the span $S$ of the $k(\cdot, x_i)$. Since $\Omega(t) = t^2 / 2$ is strictly increasing for $t \ge 0$, part 2 of @thm:krn-representer puts every minimizer in $S$, so $f^*$ is unique.

*Duality.* The same point has strict inequalities $y_i (\langle w, a_i \rangle + \beta) = 0 > 1 - \xi_i = -1$ and $\xi_i > 0$, so it satisfies Slater's condition. By @thm:ldual-strong-duality the dual has a maximizer and the same value. The dual of the soft margin problem is @eq:ldual-svm-dual with the box, and $\lVert \sum_i \lambda_i y_i a_i \rVert^2 = \sum_{i, l} \lambda_i \lambda_l y_i y_l K_{il}$ turns it into @eq:krn-svm-dual. For a maximizer $\lambda^*$, the minimizer $(w^*, \beta^*, \xi^*)$ minimizes the Lagrangian at $\lambda^*$ (@thm:kkt-convex-slater). The Lagrangian is $\frac12 \lVert w \rVert^2 - \sum_i \lambda^*_i y_i \langle w, a_i \rangle$ plus terms free of $w$, so $w^* = \sum_i \lambda^*_i y_i a_i$. Then $f^*(x) = \sum_i \lambda^*_i y_i k(x, x_i)$, which is the claim.
:::

The decision function needs $k(x, x_i)$ for the points with $\lambda^*_i > 0$, the [[support-vector|support vectors]]. The complementary slackness of C4 tells which they are.

::: proposition prop:krn-support-vectors (Support vectors and the KKT conditions)
Let $(f^*, \beta^*)$ and $\lambda^*$ be as in @thm:krn-svm-dual, and let $m_i = y_i (f^*(x_i) + \beta^*)$. Then
$$ \lambda^*_i = 0 \Rightarrow m_i \ge 1 , \qquad 0 < \lambda^*_i < C \Rightarrow m_i = 1 , \qquad \lambda^*_i = C \Rightarrow m_i \le 1 . $$
So a point with $m_i > 1$ has $\lambda^*_i = 0$, a point with $m_i < 1$ has $\lambda^*_i = C$, and $\beta^* = y_i - f^*(x_i)$ for each $i$ with $0 < \lambda^*_i < C$.
:::

::: proof
Let $\eta_i \ge 0$ be the multiplier of $\xi_i \ge 0$. As in C4, stationarity in $\xi_i$ gives $\lambda^*_i + \eta^*_i = C$, and by @thm:kkt-convex-slater complementary slackness gives $\lambda^*_i (1 - \xi^*_i - m_i) = 0$ and $\eta^*_i \xi^*_i = 0$. If $\lambda^*_i < C$, then $\eta^*_i > 0$, so $\xi^*_i = 0$ and feasibility gives $m_i \ge 1$. If $\lambda^*_i > 0$, then $m_i = 1 - \xi^*_i \le 1$. Both hold when $0 < \lambda^*_i < C$, so $m_i = 1$, and then $f^*(x_i) + \beta^* = y_i$ since $y_i^2 = 1$.
:::

::: lean prop:krn-support-vectors
:::

## Sequential minimal optimization

Write $G_i = 1 - y_i \sum_l \lambda_l y_l K_{il}$, the partial derivative of the dual objective in $\lambda_i$. Then $f(x_i) = y_i (1 - G_i)$, and $m_i \ge 1$ reads $y_i \beta \ge G_i$. Sort the conditions of @prop:krn-support-vectors by the sign of $y_i$. They hold for some $\beta$ exactly when $\beta \ge y_i G_i$ for $i$ in
$$ I_{\mathrm{up}} = \{i : y_i = 1, \lambda_i < C\} \cup \{i : y_i = -1, \lambda_i > 0\} , $$
and $\beta \le y_i G_i$ for $i$ in $I_{\mathrm{low}}$, the same set with $C$ and $0$ exchanged. These are the indices where $\lambda_i$ can move by $+y_i t$, or by $-y_i t$, for a small $t > 0$. So a feasible $\lambda$ satisfies the KKT conditions exactly when $\max_{I_{\mathrm{up}}} y_i G_i \le \min_{I_{\mathrm{low}}} y_i G_i$.

The method of Platt changes two multipliers at a time [@platt1998]. Move $\lambda_r$ by $y_r t$ and $\lambda_s$ by $-y_s t$, which keeps $\sum_i \lambda_i y_i$. The dual objective changes along this line with the slope $y_r G_r - y_s G_s$ at $t = 0$ and the second derivative $-(K_{rr} + K_{ss} - 2 K_{rs})$. Where C4 took all pairs in turn, we take the pair that violates the condition most, with $r$ the index of the largest $y_i G_i$ in $I_{\mathrm{up}}$ and $s$ that of the least in $I_{\mathrm{low}}$.

::: algorithm alg:krn-svm-smo (SMO for the kernel dual)
Input: the Gram matrix $K$, the labels $y$, the bound $C$, a tolerance $\tau > 0$.
1. $\lambda \leftarrow 0$, $G \leftarrow \mathbf{1}$
2. repeat:
3. $\quad r \leftarrow \arg\max_{i \in I_{\mathrm{up}}} y_i G_i$, $\; s \leftarrow \arg\min_{i \in I_{\mathrm{low}}} y_i G_i$, $\; \delta \leftarrow y_r G_r - y_s G_s$
4. $\quad$ if $\delta \le \tau$: stop
5. $\quad t \leftarrow \delta / (K_{rr} + K_{ss} - 2 K_{rs})$, or $+\infty$ when the denominator is 0, cut so that $\lambda_r + y_r t$ and $\lambda_s - y_s t$ lie in $[0, C]$
6. $\quad \lambda_r \leftarrow \lambda_r + y_r t$, $\; \lambda_s \leftarrow \lambda_s - y_s t$, $\; G_i \leftarrow G_i - t \, y_i (K_{ir} - K_{is})$ for all $i$
7. $\beta \leftarrow$ the mean of $y_i G_i$ over the $i$ with $0 < \lambda_i < C$, or the midpoint of the two bounds when there is none
:::

The function `SMO` of the package `kernel` follows the algorithm. Its step 6 reads:

```go file=examples/C5/kernel/smo.go region=krn-svm-smo
lam[r] += y[r] * t
lam[s] -= y[s] * t
for i := 0; i < n; i++ {
    G[i] -= t * y[i] * (K[i][r] - K[i][s])
}
```

Each step costs $O(n)$ operations and raises the dual objective. The program never forms $w$; it keeps $G$ in its place.

## Three examples

@fig:krn-svm runs the method with the linear kernel and $C = 1$ on 40 simulated points in two overlapping clouds (seed 20261226). It finds $w = (1.1726, 0.8966)$, $\beta = -2.9080$ and 8 support vectors. Three have $0 < \lambda_i < C$ and lie on the edges of the strip; of the 5 with $\lambda_i = C$, 4 lie inside the strip and 1 on the wrong side.

::: figure fig:krn-svm {fig=c5-krn-svm width=0.95}
The soft-margin support vector machine with the linear kernel and $C = 1$ on 40 simulated points: 20 with label $-1$ around $(0, 0)$ (hollow) and 20 with label $+1$ around $(2.5, 2.5)$ (filled). The solid line is $\langle w, x \rangle + \beta = 0$ and the dashed lines are the levels $\pm 1$, a strip of width $2 / \lVert w \rVert = 1.355$. The 8 support vectors are circled. One filled point that is not circled lies a little outside the strip, with margin 1.216.
:::

@fig:krn-svm-rings returns to the rings with the Gaussian kernel of width 1 and $C = 10$. SMO stops when $\delta \le 10^{-9}$, and the KKT conditions hold to $10^{-6}$ when they are checked afresh from $K$. There are 23 support vectors, none with $\lambda_i = C$, so the classifier separates the training rings. It makes no error on the 300 test points, against 104 errors for the linear kernel in @sec:krn-opening.

::: figure fig:krn-svm-rings {fig=c5-krn-svm-rings width=0.95}
The Gaussian kernel support vector machine on the simulated rings, with width 1 and $C = 10$. The solid curve is the boundary $f(x) + \beta = 0$, at distance 1.75 to 2 from the centre. The dashed curves are the levels $\pm 1$: the level $+1$ along the outer edge of the inner ring, and the level $-1$ close inside the outer ring and again in arcs outside it. The 23 support vectors are circled.
:::

The tumours of Chapter 5 are 569 breast tumours, 212 malignant and 357 benign, measured from images [@street1993]. As Chapter 5 does, we use the 10 measurements whose names end in `_mean`, and we give malignant tumours the label $+1$. A random split (seed 20261111) puts 400 tumours in the training set and 169, of which 59 are malignant, in the test set. Each measurement is standardized by the mean and standard deviation of the training set (@def:dmx-standardized).

@fig:krn-tumours shows the test errors for 25 pairs of the width and the penalty. The best pair, $\sigma = 2$ and $C = 1$, makes 5 errors: 3 malignant tumours called benign and 2 benign tumours called malignant. It has 118 support vectors, 69 of them at $C$. The linear kernel with $C = 1$ makes 11 errors. A pair read off the test set is optimistic; @exr:krn-tumour-cv chooses it by cross-validation.

::: figure fig:krn-tumours {fig=c5-krn-tumours width=0.95}
Test errors of the Gaussian kernel support vector machine on the 169 test tumours, for the widths $\sigma = 0.5, 1, 2, 4, 8$ (rows) and the penalties $C = 0.1, 1, 10, 100, 1000$ (columns). Darker cells have fewer errors. The least, 5 errors, is at $\sigma = 2$ and $C = 1$. The cell at $\sigma = 0.5$ and $C = 0.1$ calls all 59 malignant tumours benign.
:::

::: check chk:krn-svm
1. Find the hinge loss of the margins $-1$, $0.5$ and $2$.
2. In @fig:krn-svm, which points would change the solution if they moved a little?
3. Why does @alg:krn-svm-smo keep the equation $\sum_i \lambda_i y_i = 0$ at every step?
:::
