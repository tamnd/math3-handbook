---
title: No stable method needs much less
---

Random matrices need about $k \log \frac Nk$ rows. Could a clever matrix do with fewer? For basis pursuit the answer is no, up to a constant factor. But if we give up stability, $2k$ numbers are enough.

## A lower bound for basis pursuit

The idea is to find many sparse vectors that are far from each other in the 1-norm. Their images must then be far from each other too, in a suitable norm on $\mathbb{R}^m$. But in $\mathbb{R}^m$ there is room only for $3^m$ such points. The proof follows [@foucartrauhut2013, Chapter 10].

::: lemma lem:cpsr-packing (Many sets with small intersections) {lean="none: the packing of k-sets with small intersections needs a counting argument with binomial coefficients and a greedy choice, which has no short proof from Mathlib"}
Let $1 \le k \le \frac N2$. There are at least $\big( \frac{N}{4k} \big)^{k/2}$ sets of $k$ indices from $\{1, \dots, N\}$ such that any two of them have fewer than $\frac k2$ indices in common.
:::

::: proof
Choose the sets one after another. After each choice, cross out all sets of size $k$ that have at least $\frac k2$ indices in common with the chosen one. Let $p = \lfloor \frac k2 \rfloor$ and $q = \lceil \frac k2 \rceil$, so $p + q = k$. A set that is crossed out has $j \ge q$ indices in the chosen set and $k - j \le p$ outside. So the number of crossed out sets is at most
$$ \sum_{j=q}^{k} \binom kj \binom{N-k}{k-j} \le 2^k \binom{N-k}{p} . $$
Here we used that $\binom{N-k}{i}$ grows with $i$ up to $\frac{N-k}{2}$, and $p \le \frac k2 \le \frac{N-k}{2}$. We can go on as long as some set is left. So the number of chosen sets is at least
$$ \frac{\binom Nk}{2^k \binom{N-k}{p}} = \frac{1}{2^k} \cdot \frac{N (N-1) \cdots (N-k+1)}{(N-k) \cdots (N-k-p+1)} \cdot \frac{p!}{k!} \ge \frac{1}{2^k} \prod_{i=0}^{q-1} \frac{N-i}{k-i} \ge \frac{1}{2^k} \Big( \frac Nk \Big)^{q} . $$
In the first inequality the last $p$ factors of the numerator are at least the $p$ factors of the denominator. Since $q \ge \frac k2$, the result is at least $\big( \frac{N}{4k} \big)^{k/2}$.
:::

::: theorem thm:cpsr-lower-bound (A lower bound for the measurements) {lean="none: the lower bound for the measurements needs the packing lemma and a volume argument for the images of the 1-balls, which Mathlib does not give in this form"}
Let $A$ be a real $m \times N$ matrix with $2k \le N$, and suppose that every $2k$-sparse $x \in \mathbb{R}^N$ is a solution of basis pursuit for $y = Ax$. Then
$$ m \ge \frac{1}{\log 9} \, k \log \frac{N}{4k} . $$ {#eq:cpsr-lower}
:::

::: proof
For $w$ in the range of $A$ let $\lVert w \rVert_A$ be the smallest value of $\lVert z \rVert_1$ over all $z$ with $Az = w$. This is a norm on the range (@exr:cpsr-quotient). The hypothesis says that $\lVert Ax \rVert_A = \lVert x \rVert_1$ for every $2k$-sparse $x$.

Let $T_1, \dots, T_n$ be the sets of @lem:cpsr-packing, and let $x_i$ have the entries $\frac1k$ on $T_i$ and $0$ elsewhere. Then $\lVert x_i \rVert_1 = 1$. The difference $x_i - x_j$ is $2k$-sparse, and it has more than $2 (k - \frac k2) = k$ nonzero entries of the size $\frac1k$. So
$$ \lVert A x_i \rVert_A = 1 \qquad \text{and} \qquad \lVert A x_i - A x_j \rVert_A = \lVert x_i - x_j \rVert_1 > 1 \quad (i \ne j) . $$

The range has a dimension $r \le m$. In the norm $\lVert \cdot \rVert_A$ the balls of radius $\frac12$ around the $n$ points $Ax_i$ are disjoint, and they lie in the ball of radius $\frac32$ around $0$. We compare the volumes in $\mathbb{R}^r$ and get $n \big( \frac12 \big)^r \le \big( \frac32 \big)^r$, so $n \le 3^r \le 3^m$. With the lemma,
$$ m \log 3 \ge \log n \ge \frac k2 \log \frac{N}{4k} . $$
We divide by $\log 3$.
:::

So the order $k \log \frac Nk$ in @thm:cpsr-gaussian cannot be improved. The constant $\frac{1}{\log 9} = 0.455$ is small, and for moderate $N$ a simple count is stronger. Let $4k \le N$. If every $2k$-sparse vector is the only solution, then any $4k$ columns are independent (@exr:cpsr-injective), and $m \ge 4k$. For $N = 10^6$ and $k = 10$ the theorem gives $m \ge 47$, and the count gives $m \ge 40$. For $N = 256$ and $k = 8$ they give $8$ and $32$. The logarithm is a statement about large $N$.

## Prony's method

In 1795 Prony studied the pressure of vapors and wanted to write measured values as sums of exponential functions [@prony1795]. **Prony's method** solves our problem with $2k$ numbers.

::: proposition prop:cpsr-prony (Sparse vectors from $2k$ numbers) {lean="none: Prony's method needs the Hankel matrices of the power sums as products of Vandermonde matrices with their ranks and the polynomial with the given zeros, which has no short proof from Mathlib"}
Let $t_1, \dots, t_N \in \mathbb{K}$ be distinct, let $x \in \mathbb{K}^N$ be $k$-sparse with $2k \le N$, and let
$$ y_j = \sum_{i=1}^{N} x_i t_i^{\,j} , \qquad j = 0, 1, \dots, 2k - 1 . $$ {#eq:cpsr-powers}
For $1 \le n \le k$ let $H_n$ be the $n \times n$ matrix with the entries $y_{i+j}$, $0 \le i, j < n$. Let $r = \lVert x \rVert_0 \ge 1$.

1. $H_r$ is invertible, and $H_n$ is not invertible for $r < n \le k$.
2. The system $H_r c = -(y_r, \dots, y_{2r-1})$ has one solution $c = (c_0, \dots, c_{r-1})$. The zeros of $p(z) = z^r + c_{r-1} z^{r-1} + \dots + c_0$ are the numbers $t_i$ with $x_i \ne 0$.

So $x$ is determined by the $2k$ numbers $y_0, \dots, y_{2k-1}$.
:::

The idea is that the sequence $y_j$ satisfies a difference equation, as in @sec:ztrf-difference. Let $p$ be the monic polynomial whose zeros are the $r$ numbers $t_i$ with $x_i \ne 0$. We multiply $p(t_i) = 0$ by $x_i t_i^{\,j}$ and add over $i$:
$$ y_{j+r} + c_{r-1} y_{j+r-1} + \dots + c_0 y_j = 0 , \qquad j = 0, \dots, r - 1 . $$ {#eq:cpsr-recurrence}
These are $r$ linear equations for the coefficients. When we know the zeros, the values $x_i$ come from a system with a Vandermonde matrix (@def:itp-vandermonde). @exr:cpsr-prony asks for the proof.

With $t_i = e^{-2\pi i (i-1)/N}$, where the $i$ in front of the bracket is the imaginary unit, the $2k$ numbers are the first $2k$ coefficients of the discrete Fourier transform of $x$ without the factor $\frac{1}{\sqrt N}$ (@def:cip-dft). For the running vector $16$ complex numbers are enough, instead of $64$ real ones.

::: example ex:cpsr-prony (Prony's method on four numbers)
Let $k = 2$ and $y = (5, -0.5, 2.75, -1.625)$. The system for $c$ is
$$ \begin{aligned} 5 c_0 - 0.5 c_1 &= -2.75 , \\ -0.5 c_0 + 2.75 c_1 &= 1.625 , \end{aligned} $$
with the solution $c_0 = -0.5$, $c_1 = 0.5$. The polynomial is $z^2 + 0.5 z - 0.5 = (z + 1)(z - 0.5)$. The weights satisfy $w_1 + w_2 = 5$ and $-w_1 + 0.5 w_2 = -0.5$, so $w_1 = 2$ and $w_2 = 3$. The data are
$$ y_j = 2 \cdot (-1)^j + 3 \cdot 0.5^j . $$

Now let the last number have an error of $0.01$, so $y_3 = -1.615$. The same steps give the zeros $-0.99778$ and $0.50148$ and the weights $2.0059$ and $2.9941$. Here a small error has a small effect.
:::

::: algorithm alg:cpsr-prony (Prony's method)
The numbers $t_i$ are the entries of `node`. The function `gauss` solves a linear system and reports `false` if the matrix is singular up to rounding. The program tries $n = k, k - 1, \dots$ until $H_n$ is invertible, and chooses the $r$ nodes at which $|p|$ is smallest.

```go file=examples/C6/sensing/prony.go region=prony

// Prony returns the vector x with at most k entries that are not 0 and with
// y[i] = sum over l of x[l] node[l]^i for i = 0, ..., 2k-1.
func Prony(y, node []complex128, k int) []complex128 {
    x := make([]complex128, len(node))
    for r := k; r > 0; r-- {
        h, b := make([][]complex128, r), make([]complex128, r)
        for i := range h {
            h[i], b[i] = append([]complex128(nil), y[i:i+r]...), -y[i+r]
        }
        c, ok := gauss(h, b)
        if !ok {
            continue // x has fewer than r entries that are not 0
        }
        order, size := make([]int, len(node)), make([]float64, len(node))
        for l, z := range node {
            p := complex(1, 0)
            for i := r - 1; i >= 0; i-- {
                p = p*z + c[i]
            }
            order[l], size[l] = l, cmplx.Abs(p)
        }
        sort.Slice(order, func(i, j int) bool { return size[order[i]] < size[order[j]] })
        v := make([][]complex128, r)
        for i := range v {
            v[i] = make([]complex128, r)
            for j, l := range order[:r] { // the r nodes nearest to a zero
                v[i][j] = cmplx.Pow(node[l], complex(float64(i), 0))
            }
        }
        if w, ok := gauss(v, append([]complex128(nil), y[:r]...)); ok {
            for j, l := range order[:r] {
                x[l] = w[j]
            }
        }
        break
    }
    return x
}

```
:::

With exact data the method is perfect, and with noisy data it can fail completely. We ran the program on $200$ random vectors with $8$ nonzero entries in $\mathbb{R}^{256}$ and the first $16$ Fourier coefficients. To the real and the imaginary part of each number we added a normal error with the standard deviation $s$. The table shows how often the support was right.

| $s$ | $0$ | $10^{-9}$ | $10^{-6}$ | $10^{-4}$ | $10^{-2}$ |
| --- | --- | --- | --- | --- | --- |
| right supports, of $200$ | 200 | 196 | 145 | 72 | 4 |

The reason is that some nonzero entries of $x$ are close together. In $178$ of the $200$ vectors two of them are at most $8$ places apart, counted around the circle. Then two of the numbers $t_i$ differ by less than $0.2$, and for neighbors by only $0.025$. Their powers up to the $15$th are similar, and $H_8$ is nearly singular.

So the two halves of this section do not contradict each other. The lower bound is about basis pursuit. A similar bound holds for every method with a stable error bound like @eq:cpsr-stable: it needs $m \ge c \, k \log \frac Nk$ measurements [@foucartrauhut2013, Chapter 10]. The factor $\log \frac Nk$ is the price of stability.

::: check chk:cpsr-lower
1. Where does the proof of @thm:cpsr-lower-bound use vectors with $2k$ and not only $k$ nonzero entries?
2. What are $H_1$ and $H_2$ for $x$ with one nonzero entry $x_i = 4$ and $t_i = 3$?
3. How many of the first Fourier coefficients does one need to find a vector with one nonzero entry, and how does one find its place?
:::
