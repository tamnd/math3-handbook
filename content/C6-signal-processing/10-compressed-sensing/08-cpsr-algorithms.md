---
title: Fast methods and Fourier data
---

In practice $N$ can be many millions. Then we cannot store a matrix with normal entries, and the simplex method takes too long. We look at matrices with fast products, at two methods that use only products with $A$ and $A^*$, and at the scanner from the beginning of the chapter.

## Rows of the Fourier matrix

The scanner chooses frequencies, so its matrix consists of rows of the Fourier matrix. A product with it costs one fast Fourier transform.

::: proposition prop:cpsr-fourier (Random frequencies, stated) {lean="none: the book states this result without a proof, and its proof needs chaining bounds for random processes that Mathlib does not have"}
There is a constant $C$ with the following property. Let $0 < \delta < 1$ and $m \ge C \delta^{-2} k (\log N)^4$. Choose $m$ frequencies $j_1, \dots, j_m$ from $\{0, \dots, N - 1\}$, independently and with equal probabilities, and let $A$ have the entries $\frac{1}{\sqrt m} e^{-2\pi i j_l n/N}$ for $1 \le l \le m$ and $0 \le n < N$. Then $\delta_k \le \delta$ with probability at least $1 - N^{-(\log N)^3}$.
:::

A proof is in [@foucartrauhut2013, Chapter 12], and @exr:cpsr-fourier reports on it. The rows are independent, but the entries in one row are not. So the tail bound for one vector is weaker than @lem:cpsr-concentration, and the union bound over a net loses too much. The proof needs a finer choice of nets [@rudelsonvershynin2008]. For a fixed $\delta$ and a probability near $1$, Haviv and Regev lowered the power from $4$ to $3$ [@havivregev2016]. The smallest possible power is not known.

## Splitting

Basis pursuit asks for a small 1-norm and for $Ax = y$. ADMM (@def:prox-admm) treats the two demands in turn. We write the problem with two copies of the unknown, $x$ and $z$:
$$ \text{minimize } \lVert z \rVert_1 \quad \text{subject to} \quad Ax = y , \ \ x - z = 0 . $$
One step with the parameter $\rho > 0$ projects on the solutions of $Ax = y$, applies soft thresholding, and corrects the multiplier $u$:
$$ \begin{aligned} x_{n+1} &= v + A^{\mathsf T} (A A^{\mathsf T})^{-1} (y - Av) , \qquad v = z_n - u_n , \\ z_{n+1} &= S_{1/\rho} (x_{n+1} + u_n) , \\ u_{n+1} &= u_n + x_{n+1} - z_{n+1} . \end{aligned} $$ {#eq:cpsr-splitting}

::: algorithm alg:cpsr-basis-pursuit (Basis pursuit by splitting)
The matrix is a list of its columns, and its rows must be independent. The program computes the triangular factor of $AA^{\mathsf T}$ once and uses it in every step.

```go file=examples/C6/sensing/splitting.go region=splitting

// Splitting runs n steps of the method of multipliers for basis pursuit. The
// rows of A must be independent.
func Splitting(a [][]float64, y []float64, rho float64, n int) []float64 {
    l := factor(a) // A A^T = L L^T
    z, u := make([]float64, len(a)), make([]float64, len(a))
    for range n {
        v := make([]float64, len(a))
        for j := range v {
            v[j] = z[j] - u[j]
        }
        r := Image(a, v)
        for i := range r {
            r[i] = y[i] - r[i]
        }
        w := solve(l, r)
        for j := range v {
            x := v[j] + Dot(a[j], w) // the point of Ax = y next to v
            z[j] = sparse.Soft(x+u[j], 1/rho)
            u[j] += x - z[j]
        }
    }
    return z
}

```
:::

By @thm:prox-admm-convergence, $x_n - z_n \to 0$ and $\lVert z_n \rVert_1$ tends to the smallest 1-norm. So if basis pursuit has only one solution, then $z_n$ tends to it. The factor costs about $m^2 N$ operations, and each step costs about $4mN$. On the first $20$ pairs of @ex:cpsr-rows with $m = 64$ and with $\rho = 1$, $200$ steps find $13$ of the vectors up to $10^{-6}$ in each entry, and $1000$ steps find all $20$. The simplex method, which we used for the counts, is exact after finitely many steps, but one step changes a whole table with $m$ rows and $N$ columns.

## Iterative hard thresholding

If we know $k$, there is a simpler method. **Iterative hard thresholding** makes a gradient step for $\frac12 \lVert Ax - y \rVert^2$ and then keeps only the $k$ largest entries. Let $H_k(u)$ be the vector that agrees with $u$ in the $k$ entries of largest size and is $0$ elsewhere. If several choices are possible, we take one of them. The method starts with $x_0 = 0$ and sets
$$ x_{n+1} = H_k \big( x_n + A^* (y - A x_n) \big) . $$ {#eq:cpsr-hard}

::: algorithm alg:cpsr-hard-thresholding (Iterative hard thresholding)
The function `Hard` is $H_k$, and `Dot(a[j], r)` is the entry $j$ of $A^{\mathsf T} r$.

```go file=examples/C6/sensing/sensing.go region=threshold

// Threshold runs n steps of iterative hard thresholding for y = Ax, where x
// has at most k entries that are not 0.
func Threshold(a [][]float64, y []float64, k, n int) []float64 {
    x := make([]float64, len(a))
    for range n {
        r := Image(a, x)
        for i := range r {
            r[i] = y[i] - r[i]
        }
        u := make([]float64, len(a))
        for j := range a {
            u[j] = x[j] + Dot(a[j], r)
        }
        x = Hard(u, k)
    }
    return x
}

```
:::

::: theorem thm:cpsr-hard-thresholding (The error of iterative hard thresholding) {lean="none: the error of iterative hard thresholding needs the best k-term approximation as an operator and the bound for products of sparse vectors, which the Lean files do not state"}
Let $3k \le N$, let $x \in \mathbb{K}^N$ be $k$-sparse, and let $y = Ax + e$. Then the vectors in @eq:cpsr-hard satisfy
$$ \lVert x_{n+1} - x \rVert \le 2 \delta_{3k} \lVert x_n - x \rVert + 2 \sqrt{1 + \delta_{2k}} \, \lVert e \rVert . $$ {#eq:cpsr-hard-error}
If $\delta_{3k} < \frac12$ and $e = 0$, then $x_n \to x$.
:::

::: proof
Let $u = x_n + A^* (y - A x_n)$, so $x_{n+1} = H_k(u)$. Among all $k$-sparse vectors $x_{n+1}$ is a closest one to $u$, and $x$ is $k$-sparse. So $\lVert x_{n+1} - u \rVert^2 \le \lVert x - u \rVert^2$. We write $x_{n+1} - u = v - (u - x)$ with $v = x_{n+1} - x$ and expand the square:
$$ \lVert v \rVert^2 \le 2 \operatorname{Re} \langle v, u - x \rangle . $$ {#eq:cpsr-hard-step}
With $w = x_n - x$ we have $y - A x_n = e - Aw$ and $u - x = w - A^* A w + A^* e$. Therefore
$$ \langle v, u - x \rangle = \langle v, w \rangle - \langle Av, Aw \rangle + \langle Av, e \rangle . $$
The supports of $x$, $x_n$ and $x_{n+1}$ have together at most $3k$ elements, and they contain the supports of $v$ and $w$. By @lem:cpsr-disjoint the first two terms differ by at most $\delta_{3k} \lVert v \rVert \lVert w \rVert$. Since $v$ is $2k$-sparse, the last one is at most $\sqrt{1 + \delta_{2k}} \, \lVert v \rVert \lVert e \rVert$. We put this into @eq:cpsr-hard-step and divide by $\lVert v \rVert$. If $v = 0$, there is nothing to show.
:::

For $\delta_{3k} \le \frac14$ each step halves the error, and $20$ steps gain a factor of a million. With an error $e$ in the data the error after $n$ steps is at most $2^{-n} \lVert x - x_0 \rVert + 4 \sqrt{1 + \delta_{2k}} \, \lVert e \rVert$.

::: example ex:cpsr-hard (Thresholding against basis pursuit)
We run $300$ steps for $k = 8$ and $N = 256$, on $200$ random pairs for each $m$.

| $m$ | 64 | 96 | 128 | 160 | 192 |
| --- | --- | --- | --- | --- | --- |
| vectors found, of $200$ | 5 | 118 | 197 | 199 | 200 |

Basis pursuit finds all $200$ vectors with $64$ rows. The simple method needs about three times as many. Its theorem does not explain the good results either. For $m = 160$ a random search as in @fig:cpsr-isometry finds $\delta_8 \ge 0.70$, so $2\delta_{24} > 1$.
:::

## A border in the experiments

@fig:cpsr-transition shows an experiment with basis pursuit for $N = 128$ and many pairs $(m, k)$. Below a curve nearly all random vectors are found, and above it nearly none. The region between them is narrow. This is the **phase transition of sparse recovery**. For $m = 64$ all $20$ vectors come back for the tested $k \le 16$, and $1$ of $20$ for $k = 32$. If $m$, $N$ and $k$ grow in fixed proportions, the region becomes narrower, and for normal matrices one can compute the limit curve [@donohotanner2009]. In our experiments the simple formula $m = k \log \frac{eN}{k}$ is close to the border. It is a rule from experiments with random vectors, and much better than the bounds that we proved for all vectors.

::: figure fig:cpsr-transition {fig=c6-cpsr-transition width=0.7}
The share of $20$ random vectors in $\mathbb{R}^{128}$ with $k$ nonzero entries that basis pursuit finds from $m$ random measurements. Dark cells mean that all were found. The curve is $m = k \log \frac{eN}{k}$.
:::

## The phantom again

We return to @fig:cpsr-scan. The unknown is a picture $f$ with $128 \times 128 = 16\,384$ values. The values themselves are not sparse, but the picture is constant on large regions: only $1004$ of the points differ from the point to the right or the point below. So the vector of the differences is sparse, and its 1-norm, with the two differences at a point taken together as a vector of the plane, is the total variation of @sec:imgp-total-variation. The method is
$$ \text{minimize } \operatorname{TV}(g) \quad \text{subject to} \quad \hat g(\kappa) = \hat f(\kappa) \ \text{ for the measured frequencies } \kappa . $$ {#eq:cpsr-tv}
ADMM solves it. The projection on the constraint and the least squares problem for the differences are both simple in the frequencies, and the thresholding acts on the differences at each point. We ran $1500$ steps.

| lines | measured share of the frequencies | error with $0$ for the others | error of @eq:cpsr-tv |
| --- | --- | --- | --- |
| 16 | 12.5 percent | 37.6 percent | 1.8 percent |
| 17 | 14.0 percent | 35.6 percent | below $10^{-9}$ percent |

What do our theorems say about this picture? Nothing directly. The frequencies lie on lines and are not random. The sparse vector consists of differences, and these must fit together to a picture. And $m = 2049$ measurements for about $1000$ jumps is far from the numbers in the proofs. The theory explains why such a method can work, and for which matrices it must work. That it works for this scan is an observation. An experiment of the same kind, with $22$ lines, stands at the beginning of the paper of Candès, Romberg and Tao [@candesrombergtao2006], and scanners in hospitals use the idea with other sets of frequencies [@lustig2007].

::: check chk:cpsr-algorithms
1. Which vector does iterative hard thresholding return after one step if $A$ is an orthogonal matrix?
2. Suppose that $\delta_{3k} = 0.1$ and $e = 0$. After how many steps is the error at most $10^{-6} \lVert x \rVert$?
3. Why must a set of measured frequencies contain the frequency $0$ for @eq:cpsr-tv to have only one solution?
:::
