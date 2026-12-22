---
title: Discriminant analysis
---

The first way to estimate the Bayes classifier is to model each class density $f_k$ and put the estimates into @eq:clf-posterior. The simplest model makes each class a multivariate normal distribution.

## Gaussian classes

Let class $k$ have the normal density $f_k$ with mean $\mu_k$ and positive definite covariance $\Sigma_k$ (@prop:sdist-mvn-density). The constant $-\frac p2 \log 2\pi$ is the same for every class, so the Bayes classifier picks a class $k$ with the largest score
$$ \delta_k(x) = \log \pi_k - \tfrac12 \log \det \Sigma_k - \tfrac12 (x - \mu_k)^T \Sigma_k^{-1} (x - \mu_k) . $$ {#eq:clf-qda-score}

::: theorem thm:clf-lda-linear (A common covariance gives linear boundaries)
Suppose that all classes have the same covariance $\Sigma$. Then the Bayes classifier picks a class $k$ with the largest
$$ \delta_k(x) = x^T \Sigma^{-1} \mu_k - \tfrac12 \mu_k^T \Sigma^{-1} \mu_k + \log \pi_k , $$
an affine function of $x$. If $\mu_k \ne \mu_l$, the set where classes $k$ and $l$ tie is a hyperplane. For two classes the log odds are
$$ \log \frac{p_1(x)}{p_0(x)} = w^T x + c , \qquad w = \Sigma^{-1} (\mu_1 - \mu_0) , \quad c = \log \frac{\pi_1}{\pi_0} - \tfrac12 (\mu_1 + \mu_0)^T w . $$ {#eq:clf-lda-odds}
:::

::: proof
In @eq:clf-qda-score with $\Sigma_k = \Sigma$, the term $-\frac12 \log \det \Sigma$ and the term $-\frac12 x^T \Sigma^{-1} x$ of the expanded quadratic form are the same for every class. Dropping them leaves the stated $\delta_k$. The difference $\delta_k - \delta_l$ is affine with gradient $\Sigma^{-1} (\mu_k - \mu_l)$, which is not zero when $\mu_k \ne \mu_l$, so its zero set is a hyperplane. For two classes, $\log (p_1 / p_0) = \log (\pi_1 f_1) - \log (\pi_0 f_0) = \delta_1 - \delta_0$, and expanding gives $w$ and $c$.
:::

::: lean thm:clf-lda-linear
:::

With equal priors the largest $\delta_k$ belongs to the mean $\mu_k$ nearest to $x$ in the [[mahalanobis-distance|Mahalanobis distance]] of $\Sigma$. When the covariances differ, the term $-\frac12 x^T \Sigma_k^{-1} x$ no longer cancels, and the boundaries are quadratic surfaces.

## The plug-in rules

Let the training set have $n_k$ points of class $k$, with $n = \sum_k n_k$. Estimate $\pi_k$ by $\hat\pi_k = n_k / n$, $\mu_k$ by the class mean $\hat\mu_k$, and $\Sigma_k$ by the class sample covariance $\hat\Sigma_k$ with divisor $n_k - 1$. The pooled covariance is
$$ \hat\Sigma = \frac{1}{n - K} \sum_{k=1}^K (n_k - 1) \, \hat\Sigma_k . $$

::: definition def:clf-lda (Linear and quadratic discriminant analysis)
**Linear discriminant analysis** (**LDA**) is the classifier that picks the largest score @eq:clf-qda-score with $\pi_k$, $\mu_k$ and every $\Sigma_k$ replaced by $\hat\pi_k$, $\hat\mu_k$ and the pooled $\hat\Sigma$. **Quadratic discriminant analysis** (**QDA**) does the same with $\Sigma_k$ replaced by $\hat\Sigma_k$.
:::

::: lean def:clf-lda
:::

The rules use the Bayes formula as if the estimates were true. LDA estimates $Kp$ means and $p(p+1)/2$ covariance entries; QDA estimates $K p (p+1) / 2$ covariance entries. For the 10 mean measurements of the tumours, that is 55 entries for LDA and 110 for QDA.

::: algorithm alg:clf-lda (Discriminant analysis)
Input: training points $x_i \in \mathbb{R}^p$ with classes $y_i \in \{1, \dots, K\}$, each class with $n_k > p$ points not all in one hyperplane; a choice of pooled or separate covariances; a new point $x$.
1. For each class $k$, compute $\hat\pi_k$, $\hat\mu_k$ and $\hat\Sigma_k$.
2. If the covariances are pooled, replace each $\hat\Sigma_k$ by $\hat\Sigma$.
3. Factor $\hat\Sigma_k = L_k L_k^T$ by Cholesky (@thm:cholesky), so that $\log \det \hat\Sigma_k = 2 \sum_j \log (L_k)_{jj}$.
4. For the new point, solve $L_k z_k = x - \hat\mu_k$ and set $\hat\delta_k(x) = \log \hat\pi_k - \sum_j \log (L_k)_{jj} - \frac12 |z_k|^2$.
5. Return a class with the largest $\hat\delta_k(x)$. The estimated posterior is $\hat p_k(x) = e^{\hat\delta_k(x)} / \sum_l e^{\hat\delta_l(x)}$.
:::

Fitting costs $O(n p^2 + K p^3)$ operations, and each new point costs $O(K p^2)$. The condition on $n_k$ makes each $\hat\Sigma_k$ positive definite. The function `FitGaussian` of the package `classify` does steps 1 to 3, and `Predict` does steps 4 and 5.

In @fig:clf-lda-qda the covariances differ, so the Bayes boundary is a conic, and QDA follows its bend. On 2000 new points from the same law (seed 20260602), LDA makes 420 errors and QDA 360.

::: figure fig:clf-lda-qda {fig=c5-clf-lda-qda width=0.95}
Two simulated classes (seed 20260502), 100 points each: class 0 (filled) is normal with mean $(0, 0)$ and covariance $I$, class 1 (hollow) is normal with mean $(2, 1)$ and a covariance stretched along a diagonal. The straight line is the LDA boundary and the curve is the QDA boundary. LDA misplaces 38 of the 200 training points and QDA 31.
:::

On the tumours we take the 10 mean measurements and the split of @sec:clf-opening. LDA makes 9 errors on the 169 test tumours and QDA makes 10. On the training set QDA makes fewer errors, 24 against 29, since it has more parameters to fit them. With all 30 measurements, LDA makes 7 test errors and QDA 8.

## Fisher's discriminant

Fisher asked a different question, with no Gaussian model: along which direction do the classes separate best? Measure the spread inside the classes and the spread between them by the within-class and between-class matrices
$$ S_W = \sum_{k=1}^K \sum_{i : y_i = k} (x_i - \hat\mu_k)(x_i - \hat\mu_k)^T , \qquad B = \sum_{k=1}^K n_k (\hat\mu_k - \bar x)(\hat\mu_k - \bar x)^T , $$
with $\bar x$ the mean of all $n$ points. Note that $S_W = (n - K) \hat\Sigma$. The projection $w^T x$ has the within-class sum of squares $w^T S_W w$ and the between-class sum of squares $w^T B w$.

::: definition def:clf-fisher (Fisher's linear discriminant)
Let $S_W$ be positive definite. For $w \ne 0$, put $J(w) = w^T B w / w^T S_W w$. **Fisher's linear discriminant** is a direction $w_1$ that maximizes $J$. For $j > 1$, the direction $w_j$ maximizes $J$ among the $w \ne 0$ with $w^T S_W w_i = 0$ for all $i < j$. The values $w_j^T x$ are the discriminant coordinates of $x$.
:::

::: lean def:clf-fisher
:::

::: theorem thm:clf-fisher (Fisher's directions solve a generalized eigenproblem)
Let $S_W = L L^T$ be the Cholesky factorization, and let $C = L^{-1} B L^{-T}$ have eigenvalues $\lambda_1 \ge \dots \ge \lambda_p \ge 0$ with orthonormal eigenvectors $v_1, \dots, v_p$. Then $w_j = L^{-T} v_j$ satisfies
$$ B w_j = \lambda_j S_W w_j , \qquad J(w_j) = \lambda_j , $$
and $w_j$ is a $j$-th direction of @def:clf-fisher. At most $K - 1$ of the $\lambda_j$ are positive.
:::

::: proof
The map $w \mapsto v = L^T w$ is a bijection of the nonzero vectors. It gives $w^T S_W w = v^T v$ and $w^T B w = v^T C v$, so $J(w)$ is the [[rayleigh-quotient|Rayleigh quotient]] of $C$ at $v$. The matrix $C$ is symmetric and positive semidefinite, so it has the eigenvectors of the statement (@thm:spectral-real). The constraint $w^T S_W w_i = 0$ reads $v^T v_i = 0$. Write $v = \sum_i c_i v_i$. Under the constraints for $i < j$ we have $c_i = 0$ for $i < j$, and
$$ J(w) = \frac{\sum_{i \ge j} \lambda_i c_i^2}{\sum_{i \ge j} c_i^2} \le \lambda_j , $$
with equality at $v = v_j$. Since $B = L C L^T$, we get $B w_j = L C v_j = \lambda_j L v_j = \lambda_j S_W w_j$. Last, $B = \sum_k n_k d_k d_k^T$ with $d_k = \hat\mu_k - \bar x$ and $\sum_k n_k d_k = 0$, so the $d_k$ span at most $K - 1$ dimensions. Hence $C$ has rank at most $K - 1$, and so at most $K - 1$ positive eigenvalues.
:::

::: lean thm:clf-fisher
:::

The equation $B w = \lambda S_W w$ is a generalized eigenproblem, and the Cholesky factor turns it into an ordinary symmetric one. For two classes Fisher's direction is the normal of the LDA boundary.

::: proposition prop:clf-fisher-lda (Fisher and LDA agree for two classes)
Let $K = 2$ and $d = \hat\mu_1 - \hat\mu_0 \ne 0$. Then $B = (n_0 n_1 / n) \, d d^T$, and $w_1$ is a multiple of $S_W^{-1} d$, which is a multiple of the LDA normal $\hat\Sigma^{-1} (\hat\mu_1 - \hat\mu_0)$.
:::

::: proof
Since $\bar x = (n_0 \hat\mu_0 + n_1 \hat\mu_1) / n$, we have $\hat\mu_0 - \bar x = -(n_1 / n) d$ and $\hat\mu_1 - \bar x = (n_0 / n) d$. Hence $B = (n_0 n_1^2 + n_1 n_0^2) n^{-2} \, d d^T = (n_0 n_1 / n) \, d d^T$. This is not 0, so $C = L^{-1} B L^{-T}$ is positive semidefinite and nonzero, and $\lambda_1 > 0$. Then $B w_1 = (n_0 n_1 / n)(d^T w_1) \, d$, and $B w_1 = \lambda_1 S_W w_1$ with $\lambda_1 > 0$ gives $S_W w_1 \propto d$. Last, $S_W = (n - 2) \hat\Sigma$.
:::

::: lean prop:clf-fisher-lda
:::

Fisher gives a direction and no threshold; LDA adds the threshold $c$ of @eq:clf-lda-odds from the priors. On the tumours the program finds the Fisher direction and the LDA normal parallel to 15 digits.

The penguins show the use of the directions as a picture. We take the 342 penguins with bill length, bill depth, flipper length and body mass, standardized, in three species. The nonzero eigenvalues are $\lambda_1 = 15.02$ and $\lambda_2 = 2.32$, and the other two are zero up to rounding, as @thm:clf-fisher says for $K = 3$. @fig:clf-fisher plots the penguins on the two directions.

::: figure fig:clf-fisher {fig=c5-clf-fisher width=0.95}
The 342 penguins on their two discriminant coordinates: Adelie (filled), Chinstrap (hollow) and Gentoo (crosses). The first coordinate ($\lambda_1 = 15.02$) puts the Gentoo far to the left. The second ($\lambda_2 = 2.32$) puts the Chinstrap above the Adelie. LDA misplaces 4 of the 342 penguins, which are circled.
:::

We scale each direction so that the pooled variance within the species along it is 1. The first direction is then $w_1 = (-0.48, 2.05, -1.21, -1.04)$ on the standardized measurements, a bill of large depth against a long flipper and a heavy body: the Gentoo have shallow bills and long flippers. The second is $w_2 = (2.28, 0.04, -0.19, -1.37)$, a long bill on a light body, which marks the Chinstrap. LDA fitted to all 342 penguins misplaces 4: one Adelie called a Chinstrap and three Chinstraps called Adelie.

::: check chk:clf-lda
1. With three classes in the plane and a common covariance, what does the set of boundaries look like?
2. How many numbers does QDA estimate for two classes on the 10 tumour measurements, counting means, covariances and one prior?
3. Why is $J(c w) = J(w)$ for every $c \ne 0$, and what does this say about the length of $w_1$?
:::
