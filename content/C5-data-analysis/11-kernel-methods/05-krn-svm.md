---
title: Support vector machines
---

C4 derived the support vector machine for points $x_k \in \mathbb{R}^p$ (there $a_k$) with labels $y_k \in \{-1, +1\}$. Its soft margin @eq:ldual-soft-margin minimizes $\frac12 \lVert w \rVert^2 + C \sum_k \xi_k$ subject to $y_k (\langle w, x_k \rangle + \beta) \ge 1 - \xi_k$ and $\xi \ge 0$. Its dual is @eq:ldual-svm-dual with the box $0 \le \lambda_k \le C$ (@prop:ldual-svm-dual), and @alg:ldual-svm-coordinate solves the dual two multipliers at a time. This section moves the method into an RKHS and proves that the kernel enters only through the Gram matrix.

## The hinge loss

A classifier $g = f + \beta$ predicts the label of $x$ by the sign of $g(x)$. On a labelled point $(x, y)$ its *margin* is $m = y \, g(x)$: positive when the sign is right, and large when the point is far on the right side.

::: definition def:krn-hinge (Hinge loss)
The **hinge loss** of a margin $m \in \mathbb{R}$ is $\max(0, 1 - m)$.
:::

The hinge loss lies above the 0-1 loss, which is 1 for $m \le 0$ and 0 for $m > 0$, so the sum of hinge losses bounds the number of training errors. @fig:krn-hinge compares it with two other convex losses that replace the 0-1 loss.

::: figure fig:krn-hinge {fig=c5-krn-hinge width=0.95}
Four losses against the margin $m$: the 0-1 loss, the hinge loss $\max(0, 1 - m)$, the logistic loss $\log_2(1 + e^{-m})$, which is 1 at $m = 0$, and the squared loss $(1 - m)^2$, which grows again for $m > 1$. The last three lie above the 0-1 loss.
:::

The soft margin is the hinge loss in disguise. For fixed $w$ and $\beta$, the objective increases with $\xi_k$, so the best $\xi_k$ is the larger of its bounds $1 - y_k (\langle w, x_k \rangle + \beta)$ and 0, the hinge loss of the margin of $x_k$. Eliminating $\xi$, the problem @eq:ldual-soft-margin becomes the minimization of $\frac12 \lVert w \rVert^2 + C \sum_k \max(0, 1 - y_k (\langle w, x_k \rangle + \beta))$, with no constraints.

## The kernel form

In the RKHS of the linear kernel the norm of $\langle w, \cdot \rangle$ is $\lVert w \rVert$ (@sec:krn-rkhs), which suggests the general form.

::: definition def:krn-soft-svm (Soft-margin support vector machine)
Let $k$ be a positive definite kernel on $\mathcal{X}$ with the RKHS $\mathcal{H}$, let $(x_k, y_k)$, $k = 1, \dots, n$, be labelled points with $y_k \in \{-1, +1\}$, and let $C > 0$. The **soft-margin support vector machine** minimizes
$$ \frac12 \lVert f \rVert_{\mathcal{H}}^2 + C \sum_{k = 1}^n \max\big(0, \, 1 - y_k (f(x_k) + \beta)\big) $$ {#eq:krn-soft-svm}
over $f \in \mathcal{H}$ and $\beta \in \mathbb{R}$, and it classifies $x$ by the sign of $f(x) + \beta$.
:::

::: theorem thm:krn-svm-dual (The kernel dual)
In @def:krn-soft-svm, let both labels occur, and let $K$ be the Gram matrix of the points.

1. The problem @eq:krn-soft-svm has a minimizer $(f^*, \beta^*)$, and $f^*$ is unique.
2. The dual problem
$$ \text{maximize } \sum_k \lambda_k - \frac12 \sum_{k, l} \lambda_k \lambda_l \, y_k y_l \, K_{kl} \quad \text{subject to} \quad 0 \le \lambda_k \le C , \quad \sum_k \lambda_k y_k = 0 $$ {#eq:krn-svm-dual}
has a maximizer, its value equals the minimum of @eq:krn-soft-svm, and for every maximizer $\lambda^*$
$$ f^*(x) + \beta^* = \sum_{k = 1}^n \lambda^*_k y_k \, k(x, x_k) + \beta^* . $$
:::

::: proof
*Points with the same Gram matrix.* By the spectral theorem $K = \sum_j \mu_j u_j u_j^{\mathsf T}$ with $\mu_j \ge 0$. Let $a_k \in \mathbb{R}^n$ have the entries $\sqrt{\mu_j} \, u_{jk}$. Then $\langle a_k, a_l \rangle = K_{kl}$.

*Reduction to C4.* The objective has the form @eq:krn-penalized with an offset and $\Omega(t) = t^2 / 2$, so by @thm:krn-representer we may take $f = \sum_l c_l k(\cdot, x_l)$. Put $w = \sum_l c_l a_l$. By @eq:krn-finite, $f(x_k) = (K c)_k = \langle w, a_k \rangle$ and $\lVert f \rVert_{\mathcal{H}}^2 = c^{\mathsf T} K c = \lVert w \rVert^2$. So on these $f$ the objective equals that of the soft margin problem for the points $a_k$, with $\xi$ eliminated, at $w$ in the span of the $a_k$. A vector $w$ outside the span is the sum of its projection on the span and a part orthogonal to all $a_k$. That part changes no $\langle w, a_k \rangle$ and only adds to $\lVert w \rVert^2$. So the two problems have the same minimum, and a minimizer $w^*$ in $\mathbb{R}^n$ lies in the span and gives a minimizer $f^*$.

*Existence.* The point $w = 0$, $\beta = 0$, $\xi_k = 2$ is feasible with value $2 C n$. On the feasible points with value at most $2 C n$ we have $\lVert w \rVert^2 \le 4 C n$ and $0 \le \xi_k \le 2 n$. A point with $y_k = 1$ gives $\beta \ge 1 - \xi_k - \langle w, a_k \rangle$, and a point with $y_l = -1$ gives $\beta \le \xi_l - 1 - \langle w, a_l \rangle$. So this set is closed and bounded, and the continuous objective has a minimum on it. The objective is strictly convex in $w$, so $w^*$ is unique, and so is $f^*$.

*Duality.* The same point has strict inequalities $y_k (\langle w, a_k \rangle + \beta) = 0 > 1 - \xi_k = -1$ and $\xi_k > 0$, so it satisfies Slater's condition. By @thm:ldual-strong-duality the dual has a maximizer and the same value. The dual of the soft margin problem is @eq:ldual-svm-dual with the box, and $\lVert \sum_k \lambda_k y_k a_k \rVert^2 = \sum_{k, l} \lambda_k \lambda_l y_k y_l K_{kl}$ turns it into @eq:krn-svm-dual. For a maximizer $\lambda^*$, the minimizer $(w^*, \beta^*, \xi^*)$ minimizes the Lagrangian at $\lambda^*$ (@thm:kkt-convex-slater). The Lagrangian is $\frac12 \lVert w \rVert^2 - \sum_k \lambda^*_k y_k \langle w, a_k \rangle$ plus terms free of $w$, so $w^* = \sum_k \lambda^*_k y_k a_k$. Then $f^*(x) = \sum_k \lambda^*_k y_k k(x, x_k)$, which is the claim.
:::

The decision function needs $k(x, x_k)$ for the points with $\lambda^*_k > 0$, the [[support-vector|support vectors]]. The complementary slackness of C4 tells which they are.

::: proposition prop:krn-support-vectors (Support vectors and the KKT conditions)
Let $(f^*, \beta^*)$ and $\lambda^*$ be as in @thm:krn-svm-dual, and let $m_k = y_k (f^*(x_k) + \beta^*)$. Then
$$ \lambda^*_k = 0 \Rightarrow m_k \ge 1 , \qquad 0 < \lambda^*_k < C \Rightarrow m_k = 1 , \qquad \lambda^*_k = C \Rightarrow m_k \le 1 . $$
So a point with $m_k > 1$ has $\lambda^*_k = 0$, a point with $m_k < 1$ has $\lambda^*_k = C$, and $\beta^* = y_k - f^*(x_k)$ for each $k$ with $0 < \lambda^*_k < C$.
:::

::: proof
Let $\eta_k \ge 0$ be the multiplier of $\xi_k \ge 0$. As in C4, stationarity in $\xi_k$ gives $\lambda^*_k + \eta^*_k = C$, and by @thm:kkt-convex-slater complementary slackness gives $\lambda^*_k (1 - \xi^*_k - m_k) = 0$ and $\eta^*_k \xi^*_k = 0$. If $\lambda^*_k < C$, then $\eta^*_k > 0$, so $\xi^*_k = 0$ and feasibility gives $m_k \ge 1$. If $\lambda^*_k > 0$, then $m_k = 1 - \xi^*_k \le 1$. Both hold when $0 < \lambda^*_k < C$, so $m_k = 1$, and then $f^*(x_k) + \beta^* = y_k$ since $y_k^2 = 1$.
:::

## Sequential minimal optimization

Write $G_k = 1 - y_k \sum_l \lambda_l y_l K_{kl}$, the partial derivative of the dual objective in $\lambda_k$. Then $f(x_k) = y_k (1 - G_k)$, and $m_k \ge 1$ reads $y_k \beta \ge G_k$. Sort the conditions of @prop:krn-support-vectors by the sign of $y_k$. They hold for some $\beta$ exactly when $\beta \ge y_k G_k$ for $k$ in
$$ I_{\mathrm{up}} = \{k : y_k = 1, \lambda_k < C\} \cup \{k : y_k = -1, \lambda_k > 0\} , $$
and $\beta \le y_k G_k$ for $k$ in $I_{\mathrm{low}}$, the same set with $C$ and $0$ exchanged. These are the indices where $\lambda_k$ can move by $+y_k t$, or by $-y_k t$, for a small $t > 0$. So a feasible $\lambda$ satisfies the KKT conditions exactly when $\max_{I_{\mathrm{up}}} y_k G_k \le \min_{I_{\mathrm{low}}} y_k G_k$.

The method of Platt changes two multipliers at a time [@platt1998]. Move $\lambda_i$ by $y_i t$ and $\lambda_j$ by $-y_j t$, which keeps $\sum_k \lambda_k y_k$. The dual objective changes along this line with the slope $y_i G_i - y_j G_j$ at $t = 0$ and the second derivative $-(K_{ii} + K_{jj} - 2 K_{ij})$. Where C4 took all pairs in turn, we take the pair that violates the condition most, with $i$ the index of the largest $y_k G_k$ in $I_{\mathrm{up}}$ and $j$ that of the least in $I_{\mathrm{low}}$.

::: algorithm alg:krn-svm-smo (SMO for the kernel dual)
Input: the Gram matrix $K$, the labels $y$, the bound $C$, a tolerance $\tau > 0$.
1. $\lambda \leftarrow 0$, $G \leftarrow \mathbf{1}$
2. repeat:
3. $\quad i \leftarrow \arg\max_{k \in I_{\mathrm{up}}} y_k G_k$, $\; j \leftarrow \arg\min_{k \in I_{\mathrm{low}}} y_k G_k$, $\; \delta \leftarrow y_i G_i - y_j G_j$
4. $\quad$ if $\delta \le \tau$: stop
5. $\quad t \leftarrow \delta / (K_{ii} + K_{jj} - 2 K_{ij})$, or $+\infty$ when the denominator is 0, cut so that $\lambda_i + y_i t$ and $\lambda_j - y_j t$ lie in $[0, C]$
6. $\quad \lambda_i \leftarrow \lambda_i + y_i t$, $\; \lambda_j \leftarrow \lambda_j - y_j t$, $\; G_k \leftarrow G_k - t \, y_k (K_{ki} - K_{kj})$ for all $k$
7. $\beta \leftarrow$ the mean of $y_k G_k$ over the $k$ with $0 < \lambda_k < C$, or the midpoint of the two bounds when there is none
:::

```go file=examples/C5/kernel/smo.go region=krn-svm-smo
for ; steps < maxSteps; steps++ {
    i, j := -1, -1
    for k := 0; k < n; k++ {
        if up(y[k], lam[k], C) && (i < 0 || y[k]*G[k] > y[i]*G[i]) {
            i = k
        }
        if low(y[k], lam[k], C) && (j < 0 || y[k]*G[k] < y[j]*G[j]) {
            j = k
        }
    }
    gap := y[i]*G[i] - y[j]*G[j]
    if gap <= tol {
        break
    }
    t := math.Inf(1)
    if a := K[i][i] + K[j][j] - 2*K[i][j]; a > 0 {
        t = gap / a
    }
    if y[i] > 0 {
        t = math.Min(t, C-lam[i])
    } else {
        t = math.Min(t, lam[i])
    }
    if y[j] > 0 {
        t = math.Min(t, lam[j])
    } else {
        t = math.Min(t, C-lam[j])
    }
    lam[i] += y[i] * t
    lam[j] -= y[j] * t
    for k := 0; k < n; k++ {
        G[k] -= t * y[k] * (K[k][i] - K[k][j])
    }
}
```

Each step costs $O(n)$ operations and raises the dual objective. The program never forms $w$; it keeps $G$ in its place.

## Three examples

@fig:krn-svm runs the method with the linear kernel and $C = 1$ on 40 simulated points in two overlapping clouds (seed 20261226). It finds $w = (1.1726, 0.8966)$ and $\beta = -2.9080$, a strip of width $2 / \lVert w \rVert = 1.355$, and 8 support vectors. Three have $0 < \lambda_k < C$ and lie on the edges of the strip; of the 5 with $\lambda_k = C$, 4 lie inside the strip and 1 on the wrong side.

::: figure fig:krn-svm {fig=c5-krn-svm width=0.95}
The soft-margin support vector machine with the linear kernel and $C = 1$ on 40 simulated points: 20 with label $-1$ around $(0, 0)$ (hollow) and 20 with label $+1$ around $(2.5, 2.5)$ (filled). The solid line is $\langle w, x \rangle + \beta = 0$ and the dashed lines are the levels $\pm 1$, a strip of width 1.355. The 8 support vectors are circled.
:::

@fig:krn-svm-rings returns to the rings with the Gaussian kernel of width 1 and $C = 10$. SMO stops when $\delta \le 10^{-9}$, and the KKT conditions hold to $10^{-6}$ when they are checked afresh from $K$. There are 23 support vectors, none with $\lambda_k = C$, so the classifier separates the training rings. It makes no error on the 300 test points, against 104 errors for the linear kernel in @sec:krn-opening.

::: figure fig:krn-svm-rings {fig=c5-krn-svm-rings width=0.95}
The Gaussian kernel support vector machine on the simulated rings, with width 1 and $C = 10$. The solid curve is the boundary $f(x) + \beta = 0$, at distance 1.75 to 2 from the centre. The dashed curves are the levels $\pm 1$. The 23 support vectors are circled.
:::

The tumours of Chapter 5 are 569 breast tumours, 212 malignant and 357 benign, measured from images [@street1993]. As Chapter 5 does, we use the 10 measurements whose names end in `_mean`, and we give malignant tumours the label $+1$. A random split (seed 20261111) puts 400 tumours in the training set and 169, of which 59 are malignant, in the test set. Each measurement is standardized by the mean and standard deviation of the training set (@def:dmx-standardized).

@fig:krn-tumours shows the test errors for 25 pairs of the width and the penalty. The best pair, $\sigma = 2$ and $C = 1$, makes 5 errors: 3 malignant tumours called benign and 2 benign tumours called malignant. It has 118 support vectors, 69 of them at $C$. The linear kernel with $C = 1$ makes 11 errors. With $\sigma = 0.5$ and $C = 0.1$ every test tumour is called benign: at a new point each $k(x, x_k)$ is small, so $|f(x)|$ stays below $|\beta|$ and the negative offset $\beta$ decides the sign. A pair read off the test set is optimistic; @exr:krn-tumour-cv chooses it by cross-validation.

::: figure fig:krn-tumours {fig=c5-krn-tumours width=0.95}
Test errors of the Gaussian kernel support vector machine on the 169 test tumours, for the widths $\sigma = 0.5, 1, 2, 4, 8$ (rows) and the penalties $C = 0.1, 1, 10, 100, 1000$ (columns). Darker cells have fewer errors. The least, 5 errors, is at $\sigma = 2$ and $C = 1$. The cell at $\sigma = 0.5$ and $C = 0.1$ calls all 59 malignant tumours benign.
:::

::: check chk:krn-svm
1. Find the hinge loss of the margins $-1$, $0.5$ and $2$.
2. In @fig:krn-svm, which points would change the solution if they moved a little?
3. Why does @alg:krn-svm-smo keep the equation $\sum_k \lambda_k y_k = 0$ at every step?
:::
