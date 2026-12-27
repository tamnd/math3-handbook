---
title: Jumps near the identity
---

For most matrices $G$ we cannot compute the factors in closed form. But if $G$ is near the identity matrix, a series gives the solution, and $\Phi$ is near the identity too. This works also for a $G$ that is not continuous. In this section $\Gamma$ is the unit circle and $G = I + \Delta$, where $\Delta$ is a bounded measurable function with values in the $N \times N$ matrices.

## The setting in $L^2$

For a matrix $A$ let $|A|$ be its norm as an operator on $\mathbb{C}^N$ with the Euclidean norm. Let $|A|_F = \big( \sum_{i,j} |A_{ij}|^2 \big)^{1/2}$ be the Frobenius norm. If we multiply each column of $B$ by $A$, we see that $|AB|_F \le |A| \, |B|_F$. We put
$$ \delta = \operatorname{ess\,sup}_{|t| = 1} |\Delta(t)| . $$ {#eq:rhpr-delta}

Let $\mathcal{H}$ be the Hilbert space of the matrix functions $F$ on the circle with
$$ \|F\|^2 = \frac{1}{2\pi} \int_0^{2\pi} |F(e^{i\theta})|_F^2 \, d\theta < \infty , \qquad F = \sum_{n \in \mathbb{Z}} F_n t^n , \qquad \|F\|^2 = \sum_{n \in \mathbb{Z}} |F_n|_F^2 . $$ {#eq:rhpr-l2}
Here $F_n$ is the matrix of the Fourier coefficients of the entries, and the last equation is Parseval's identity for the entries (@thm:ltwo-riesz-fischer). Let $\mathcal{H}_+$ be the closed subspace with $F_n = 0$ for $n < 0$, and $\mathcal{H}_-$ the one with $F_n = 0$ for $n \ge 0$. They are orthogonal to each other, and each $F \in \mathcal{H}$ is the sum of its parts
$$ P_+ F = \sum_{n \ge 0} F_n t^n \in \mathcal{H}_+ , \qquad P_- F = \sum_{n < 0} F_n t^n \in \mathcal{H}_- . $$
For Hölder continuous functions these are the operators $P_\pm = \frac12 (I \pm S)$ of Chapter 6, by @eq:plem-circle. As orthogonal projections they have the norm 1.

A function in $\mathcal{H}_+$ is the boundary value of the power series $\sum_{n \ge 0} F_n z^n$, which converges for $|z| < 1$, and one in $\mathcal{H}_-$ of the series $\sum_{n < 0} F_n z^n$ for $|z| > 1$. The functions on the circles of radius $r$ converge to $F$ in $\mathcal{H}$ for $r \to 1$, by Parseval's identity.

::: definition def:rhpr-l2-solution (Solution in the sense of L²) {lean="none: Mathlib has no Hardy spaces of matrix functions"}
A *solution in the sense of $L^2$* of the problem $\Phi^+ = G\Phi^-$ with $\Phi(\infty) = I$ is a pair of matrix functions with
$$ \Phi^+ \in \mathcal{H}_+ , \qquad \Phi^- - I \in \mathcal{H}_- , \qquad \Phi^+(t) = G(t) \, \Phi^-(t) \quad \text{for almost all } t . $$ {#eq:rhpr-l2-problem}
We write $\Phi$ also for the functions off the circle that belong to the two series.
:::

If $\Phi$ is holomorphic off the circle, continuous up to it from both sides, has the limit $I$ at $\infty$, and satisfies the jump condition, then it is such a solution. So all statements on uniqueness below hold for these functions too.

## The Neumann series

::: theorem thm:rhpr-small-norm (Jumps near the identity) {lean="none: Mathlib has the Neumann series but no Hardy projections of matrix functions"}
Let $\Delta$ be measurable with $\delta < 1$ in @eq:rhpr-delta, and $G = I + \Delta$.

1. The problem @eq:rhpr-l2-problem has exactly one solution. It satisfies
$$ \Phi^- = I - P_-(\Delta \Phi^-) , \qquad \Phi^+ = I + P_+(\Delta \Phi^-) . $$ {#eq:rhpr-small-equation}
2. $\Phi$ is near $I$:
$$ \|\Phi^+ - I\|^2 + \|\Phi^- - I\|^2 \le \frac{N \delta^2}{1 - \delta^2} . $$ {#eq:rhpr-small-bound}
3. Let $T F = -P_-(\Delta F)$. Then $\Phi^- = \sum_{k=0}^\infty T^k I$, and
$$ \Big\| \Phi^- - \sum_{k=0}^n T^k I \Big\| \le \frac{\sqrt N \, \delta^{n+1}}{\sqrt{1 - \delta^2}} \qquad (n \ge 0) . $$ {#eq:rhpr-small-error}
4. Off the circle $|\Phi(z) - I|_F \le \frac{\sqrt N \, \delta}{\sqrt{1 - \delta^2}} \cdot \frac{1}{\sqrt{|1 - |z|^2|}}$.
:::

::: proof
*Part 1.* Let $\Phi$ be a solution. Then $\Phi^+ - \Phi^- = \Delta\Phi^-$, that is,
$$ (\Phi^+ - I) - (\Phi^- - I) = \Delta \Phi^- . $$ {#eq:rhpr-small-split}
The first bracket is in $\mathcal{H}_+$ and the second one in $\mathcal{H}_-$. We apply $P_-$ and $P_+$ and get @eq:rhpr-small-equation. Conversely, if $\Phi^- \in \mathcal{H}$ satisfies the first equation of @eq:rhpr-small-equation, and $\Phi^+$ is defined by the second one, then $\Phi^- - I \in \mathcal{H}_-$, $\Phi^+ \in \mathcal{H}_+$, and the difference is $\Phi^+ - \Phi^- = \Delta\Phi^-$. So we must solve $(I - T)\Phi^- = I$ in $\mathcal{H}$, where $I$ on the right is the constant matrix function. Now
$$ \|TF\| \le \|\Delta F\| \le \delta \|F\| , $$
because $P_-$ has the norm 1. Since $\delta < 1$, the Neumann series (@prop:cmap-neumann) shows that there is exactly one solution, $\Phi^- = \sum_k T^k I$.

*Part 2.* Let $x = \|\Phi^- - I\|^2$ and $y = \|\Phi^+ - I\|^2$. The two brackets in @eq:rhpr-small-split are orthogonal, so $x + y = \|\Delta\Phi^-\|^2 \le \delta^2 \|\Phi^-\|^2$. The constant $I$ has the norm $\sqrt N$ and is orthogonal to $\mathcal{H}_-$, so
$$ \|\Phi^-\|^2 = N + x . $$ {#eq:rhpr-small-pythagoras}
Hence $(1 - \delta^2) x + y \le N\delta^2$. We divide by $1 - \delta^2 \le 1$ and get $x + y \le \frac{N\delta^2}{1 - \delta^2}$.

*Part 3.* The rest of the series after $n + 1$ terms is $\sum_{k > n} T^k I = T^{n+1} \Phi^-$. Its norm is at most $\delta^{n+1} \|\Phi^-\|$, and $\|\Phi^-\|^2 \le N + \frac{N\delta^2}{1 - \delta^2} = \frac{N}{1 - \delta^2}$.

*Part 4.* For $|z| < 1$ the inequality of Cauchy and Schwarz gives $|\sum_{n \ge 0} F_n z^n|_F \le \|F\| \big( \sum_{n \ge 0} |z|^{2n} \big)^{1/2} = \|F\| \, (1 - |z|^2)^{-1/2}$. For $|z| > 1$ and $F \in \mathcal{H}_-$ the sum is $\sum_{n \ge 1} |z|^{-2n} = \frac{1}{|z|^2 - 1}$. Now use part 2.
:::

The order of the factors matters: $\Delta$ stands on the left of $\Phi^-$ in $T$, as in $\Phi^+ = G\Phi^-$. The bound 1 for $\delta$ is the best possible. For $N = 1$ and $\Delta = \delta t$ the solution is $\Phi = 1 + \delta z$ inside and 1 outside if $\delta < 1$. For $\delta > 1$ the index of $1 + \delta t$ is 1, and there is more than one solution with $\Phi(\infty) = 1$. For $\delta = 1$ the coefficient has a zero.

::: example ex:rhpr-small-matrix (A series that stops)
Let $N = 2$ and $\Delta(t) = \begin{pmatrix} 0 & \delta t \\ \frac\delta t & 0 \end{pmatrix}$ with $0 \le \delta < 1$. The matrix has the norm $\delta$. The first step is $TI = -P_- \Delta = \begin{pmatrix} 0 & 0 \\ -\frac\delta t & 0 \end{pmatrix}$. The product $\Delta \cdot TI$ has only the entry $\delta t \cdot \big( {-\frac\delta t} \big) = -\delta^2$, a constant, so $T^2 I = 0$. The series stops, and
$$ \Phi^- = \begin{pmatrix} 1 & 0 \\ -\frac\delta t & 1 \end{pmatrix} , \qquad \Phi^+ = (I + \Delta)\Phi^- = \begin{pmatrix} 1 - \delta^2 & \delta t \\ 0 & 1 \end{pmatrix} . $$ {#eq:rhpr-small-matrix}
The sum of the squares in @eq:rhpr-small-bound is $\delta^2 + (\delta^4 + \delta^2)$, and the bound is $\frac{2\delta^2}{1 - \delta^2}$. For $\delta \to 1$ the determinant $1 - \delta^2$ of $\Phi^+$ tends to 0.
:::

::: algorithm alg:rhpr-neumann (The Neumann series on the circle)
Input: the function `delta` with values in the square matrices, the number of terms and the number of points $n$. Output: the Fourier coefficients of the partial sums of the series for $\Phi^-$. Each term needs a product at each point and one fast Fourier transform for each entry.

```go file=examples/N24/rhp/rhp.go region=neumann
size := len(delta(1))
term, sum := constant(size, n), constant(size, n)
var out [][][][]complex128
for m := 0; ; m++ {
    out = append(out, coefficients(sum))
    if m == terms-1 {
        return out
    }
    next := zero(size, n)
    for j := 0; j < n; j++ {
        d := delta(Point(j, n))
        for i := range d {
            for k := range d {
                for l := range d {
                    next[i][k][j] += d[i][l] * term[l][k][j]
                }
            }
        }
    }
    for i := range next {
        for k := range next[i] {
            c := Fourier(next[i][k])
            for j := range c { // the term is -P_-(delta * the last term)
                next[i][k][j] = Minus(c, Point(j, n))
                sum[i][k][j] += next[i][k][j]
            }
        }
    }
    term = next
}
```
:::

We test the program with one function, $G(t) = 1 + \delta \cos\theta$ for $t = e^{i\theta}$. Here the solution is known. With $r = \frac{1 - \sqrt{1 - \delta^2}}{\delta}$ we have $G(t) = \frac{\delta}{2r} (1 + rt)\big(1 + \frac rt\big)$. So $\Phi = \frac{\delta}{2r}(1 + rz)$ inside and $\Phi = \frac{1}{1 + r/z}$ outside. The table has the errors $\|\Phi^- - \sum_{k \le n} T^k 1\|$ from the program with 256 points, and the bound @eq:rhpr-small-error for $n = 0$.

| $\delta$ | 1 term | 2 terms | 3 terms | 4 terms | bound for 1 term |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 0.05019 | 0.00252 | 0.00018 | 0.00001 | 0.10050 |
| 0.3 | 0.15538 | 0.02412 | 0.00520 | 0.00125 | 0.31449 |
| 0.6 | 0.35355 | 0.12247 | 0.05568 | 0.02753 | 0.75000 |

The errors are smaller than the bounds, because the bounds use only the largest value of $|\Delta|$. For small $\delta$ the first error is about $\frac\delta2$ (@fig:rhpr-small-norm).

::: figure fig:rhpr-small-norm {fig=n24-rhpr-small-norm width=0.72}
The error of the sums with 1, 2 and 3 terms of the Neumann series for $G(t) = 1 + \delta \cos\theta$, against $\delta$. Both scales are logarithmic. For small $\delta$ the three curves are nearly straight lines with the slopes 1, 2 and 3.
:::

If $G$ is Hölder continuous and near $I$, then the partial indices of $G$ are 0 (@exr:rhpr-near-identity). So the jumps of the partial indices in @ex:rhpr-partial-indices do not happen near $I$.

The theorem is the last step of a method for problems with a large parameter $n$. One changes the unknown and moves the curves, until all jumps are of the form $I + O(\frac1n)$. Then the theorem says that the solution is $I + O(\frac1n)$, and one goes back. Percy Deift and Xin Zhou found this method in 1993 [@deiftzhou1993]. It needs the theorem on curves other than the circle. There $P_-$ is also bounded, but its norm can be larger than 1. So one asks for a smaller $\delta$.

::: check chk:rhpr-small-norm
1. Why do we use the norm $|A|$ for $\Delta$, and not the Frobenius norm?
2. Solve $\Phi^+ = (1 + \frac\delta t) \Phi^-$ with $\Phi(\infty) = 1$ for $|\delta| < 1$, and compute the first two terms of the Neumann series.
3. Let $\Delta(t)$ be 0 outside an arc of the length $\eta$, where $|\Delta| \le \delta < 1$. Show that $\|\Phi^+ - I\|$ is small for small $\eta$.
:::
