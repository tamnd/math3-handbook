---
title: Finding the ellipsoid
---

## Weights on the points

Let $p_1, \dots, p_m \in \mathbb{R}^n$ be points whose affine hull is $\mathbb{R}^n$, and let $q_i = (p_i, 1) \in \mathbb{R}^{n+1}$. The vectors $q_i$ span $\mathbb{R}^{n+1}$. For weights $\alpha_i > 0$ with $\sum_i \alpha_i = 1$ let
$$ X = \sum_i \alpha_i q_i q_i^T , \qquad \rho_i = q_i^T X^{-1} q_i , \qquad \rho = \max_i \rho_i . $$
The matrix $X$ is positive definite. Also $\sum_i \alpha_i \rho_i = \operatorname{tr}(X^{-1} X) = n + 1$, so $\rho \ge n + 1$. Let $c = \sum_i \alpha_i p_i$ and $S = \sum_i \alpha_i (p_i - c)(p_i - c)^T$. With the matrix $L$ that has the blocks $I$, $c$ in the first row and $0$, $1$ in the second,
$$ X = L \begin{pmatrix} S & 0 \\ 0 & 1 \end{pmatrix} L^T , \qquad L^{-1} (p, 1) = (p - c, 1) . $$
So $S$ is positive definite, $\det X = \det S$, and
$$ (p, 1)^T X^{-1} (p, 1) = 1 + (p - c)^T S^{-1} (p - c) . $$ {#eq:jhne-lifted}
Hence all points lie in the ellipsoid $E = \{ x : (x - c)^T S^{-1} (x - c) \le \rho - 1 \}$.

## The method

The method starts with $\alpha_i = 1/m$ and repeats one step. Let $j$ be an index with $\rho_j = \rho$. If $\rho \le (1 + \varepsilon)(n + 1)$, stop and return $E$. If not, let
$$ \varepsilon' = \frac{\rho}{n + 1} - 1 , \qquad \beta = \frac{\varepsilon'}{\rho - 1} , \qquad \alpha \leftarrow (1 - \beta) \alpha + \beta e_j . $$
The step moves weight to a point that lies far out in the present ellipsoid. Since $\varepsilon' > 0$ and $\rho - 1 = n + (n+1)\varepsilon'$, we have $0 < \beta < 1$, and the weights stay positive. Tao, Zhang and Lu describe it as the Frank-Wolfe method with Khachiyan's start, and they find this step size in Khachiyan's algorithm [@taozhanglu2017]. We call it Khachiyan's method.

::: theorem thm:jhne-khachiyan (Khachiyan's method) {lean="none: Mathlib has Matrix.det and no ellipsoids"}
Let $0 < \varepsilon \le 1$. Khachiyan's method stops after at most $8(n+1) \log m + 64(n+1)/\varepsilon$ steps. The ellipsoid $E$ that it returns contains $p_1, \dots, p_m$, and
$$ \operatorname{vol}(E) \le \Big( 1 + \frac{(n + 1)\varepsilon}{n} \Big)^{n/2} \operatorname{vol}(\mathcal{L}) $$
for the Löwner ellipsoid $\mathcal{L}$ of the hull of the points.
:::

::: proof
*The volume.* We have $\operatorname{vol}(E) = \kappa_n (\rho - 1)^{n/2} (\det S)^{1/2}$ by @thm:det-volume. Let $\{ x : |Ax - b| \le 1 \}$ be an ellipsoid around the points, with $A$ positive definite. Its volume is $\kappa_n / \det A$. Since $\sum_i \alpha_i (p_i - c) = 0$,
$$ 1 \ge \sum_i \alpha_i |A p_i - b|^2 = \operatorname{tr}(A S A) + |Ac - b|^2 \ge \operatorname{tr}(ASA) . $$
The inequality of the means for the eigenvalues of $ASA$ (@thm:spectral-real, @prop:lag-am-gm) gives $(\det A)^2 \det S \le (\operatorname{tr}(ASA)/n)^n \le n^{-n}$. So every ellipsoid around the points has volume at least $\kappa_n n^{n/2} (\det S)^{1/2}$, and $\operatorname{vol}(E) / \operatorname{vol}(\mathcal{L}) \le ((\rho - 1)/n)^{n/2}$. At the stop, $\rho - 1 \le n + (n+1)\varepsilon$.

*The gain of a step.* Let $X' = (1 - \beta) X + \beta q q^T$ with $q = q_j$. For a vector $w$, the matrix $I + ww^T$ has the eigenvalue $1 + |w|^2$ on $w$ and $1$ on $w^\perp$. With $w = t^{1/2} X^{-1/2} q$ and @thm:det-product, $\det(X + t qq^T) = (1 + t\rho) \det X$. So $\det X' = (1 - \beta)^n (1 + \beta(\rho - 1)) \det X = (1 - \beta)^n (1 + \varepsilon') \det X$. By $\log(1 - \beta) \ge -\beta/(1 - \beta)$,
$$ \log \det X' - \log \det X = \log(1 + \varepsilon') + n \log(1 - \beta) \ge \log(1 + \varepsilon') - \frac{n\beta}{1 - \beta} , $$
and $1 - \beta = n(1 + \varepsilon')/(\rho - 1)$ gives $n\beta/(1 - \beta) = \varepsilon'/(1 + \varepsilon')$. So the right side is $\log(1 + \varepsilon') - \varepsilon'/(1 + \varepsilon') = g(\varepsilon')$ with $g(\varepsilon') = \int_0^{\varepsilon'} t (1 + t)^{-2} \, dt$. So $g(\varepsilon') \ge \varepsilon'^2 / 8$ if $\varepsilon' \le 1$, and $g(\varepsilon') \ge \log 2 - 1/2 > 0.19$ if $\varepsilon' > 1$.

*The gap.* Let $D$ be the supremum of $\log \det X(\alpha^*)$ over all weights $\alpha^* \ge 0$ with the sum $1$. It is finite, since these $X(\alpha^*)$ form a compact set. For such $\alpha^*$ the matrix $Y = X^{-1/2} X(\alpha^*) X^{-1/2}$ is positive semidefinite with $\operatorname{tr} Y = \sum_i \alpha^*_i \rho_i \le \rho$. The inequality of the means for its eigenvalues gives $\det Y \le (\rho/(n+1))^{n+1}$. So the gap $\Delta = D - \log \det X$ satisfies
$$ \Delta \le (n + 1) \log(1 + \varepsilon') \le (n + 1) \varepsilon' . $$ {#eq:jhne-gap}
At the start, $X - m^{-1} q_j q_j^T$ is positive semidefinite. With $w = X^{-1/2} q_j$, the matrix $I - m^{-1} ww^T$ is positive semidefinite too, so $\rho_j = |w|^2 \le m$ and $\Delta \le (n + 1) \log m$.

*The count.* The gap never grows, and it stays at least $0$. Steps with $\varepsilon' > 1$ make it smaller by more than $0.19$, so there are at most $(n+1) \log m / 0.19 < 8(n+1) \log m$ of them. Fix $k \ge 1$ and look at the steps with $2^{-k} < \varepsilon' \le 2^{-k+1}$. At the first of them $\Delta \le (n+1) 2^{-k+1}$ by @eq:jhne-gap, and each of them makes $\Delta$ smaller by more than $2^{-2k}/8$. So there are at most $16(n+1) 2^k$ of them. Each step has $\varepsilon' > \varepsilon$, so only the $k$ with $2^k < 2/\varepsilon$ occur, and the sum of $16(n+1)2^k$ over them is less than $32(n+1) \cdot 2/\varepsilon$.
:::

If $\rho = n + 1$ exactly, then $E$ is the Löwner ellipsoid. Indeed, $\sum_i \alpha_i \rho_i = n + 1$ forces $\rho_i = n + 1$ for all $i$. Let $y_i = (nS)^{-1/2} (p_i - c)$. By @eq:jhne-lifted, $|y_i| = 1$, and the weights $n\alpha_i$ satisfy $\sum_i n\alpha_i y_i y_i^T = I$ and $\sum_i n\alpha_i y_i = 0$. So by @prop:jhne-lowner-test, $B$ is the Löwner ellipsoid of the hull of the $y_i$, and the affine map $y \mapsto c + (nS)^{1/2} y$ carries $B$ to $E$. An invertible affine map multiplies all volumes by the same factor, so it carries the Löwner ellipsoid of a set to the Löwner ellipsoid of the image. For a small $\varepsilon$ the program uses the weights $n\alpha_i$ as approximate weights of a decomposition. The bound of @thm:jhne-khachiyan is for the volume of $E$ only, and it says nothing about the distance of these weights from the weights of a decomposition.

```go file=examples/G26/john/john.go region=khachiyan
// Khachiyan starts with equal weights and moves weight to the point
// with the largest rho_i, with the step of Section 9.7, until
// rho <= (1 + eps)(n + 1). It returns the weights, the number of steps and
// the ellipsoid of the weights with R = rho - 1, which contains all points.
// The points must not lie in one hyperplane. With maxSteps >= 0 it stops
// after at most maxSteps steps.
func Khachiyan(pts [][]float64, eps float64, maxSteps int) (
    Ellipsoid, []float64, int, error) {
    m, d := len(pts), float64(len(pts[0])+1)
    alpha := make([]float64, m)
    for i := range alpha {
        alpha[i] = 1 / float64(m)
    }
    for steps := 0; ; steps++ {
        r, err := rho(pts, alpha)
        if err != nil {
            return Ellipsoid{}, nil, steps, err
        }
        j := 0
        for i := range r {
            if r[i] > r[j] {
                j = i
            }
        }
        if r[j] <= (1+eps)*d || steps == maxSteps {
            return Shape(pts, alpha, r[j]-1), alpha, steps, nil
        }
        beta := (r[j]/d - 1) / (r[j] - 1)
        for i := range alpha {
            alpha[i] *= 1 - beta
        }
        alpha[j] += beta
    }
}
```

For the four points $(0, 0)$, $(4, 0)$, $(5, 3)$, $(1, 2)$ our test machine gives the numbers below. @fig:jhne-khachiyan shows the ellipses after $0$, $2$ and $8$ steps. The area can grow in one step, as in the first step here; only $\det X$ must grow.

| steps | $\rho$ | center $c$ | area of $E$ | bound $((\rho - 1)/2)$ |
|---|---|---|---|---|
| 0 | 3.4815 | (2.5000, 1.2500) | 18.9460 | 1.2407 |
| 1 | 3.5316 | (2.5970, 1.1692) | 19.4752 | 1.2658 |
| 2 | 3.2091 | (2.7652, 1.2973) | 17.1482 | 1.1046 |
| 8 | 3.0705 | (2.8131, 1.2574) | 16.1289 | 1.0353 |

The Löwner ellipse, computed apart from the method as the conic of least area through the four points, has the area $15.5952$ and goes through all four points. So after $8$ steps the quotient is $16.1289/15.5952 \approx 1.0342$, below the bound $1.0353$. In a long run the weights tend to about $0.234$, $0.302$, $0.291$ and $0.173$, and all four $\rho_i$ tend to $3$. With $\varepsilon = 0.001$ the method stops after $42$ steps, while the bound of @thm:jhne-khachiyan is about $192{,}000$.

::: figure fig:jhne-khachiyan {fig=g26-jhne-khachiyan width=0.8}
Khachiyan's method for four points. The ellipses after $0$, $2$ and $8$ steps have the areas $18.95$, $17.15$ and $16.13$. The Löwner ellipse has the area $15.60$ and goes through all four points.
:::

::: check chk:jhne-algorithm

1. Compute $X$, $S$ and $\rho$ for the three corners of the triangle $(0, 0)$, $(1, 0)$, $(0, 1)$ with equal weights.
2. Why does the method stop at once for the corners of a square?
3. Let $m = n + 1$. Show that $\rho_i = 1/\alpha_i$, so that the method stops at once.
:::
