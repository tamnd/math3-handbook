---
title: Loops and their action
---

An orbit with the period $1$ is a loop. This section turns the search for the orbit into the search for a critical point of a function on a space of loops. We use Fourier sums, so that the space has a finite dimension.

## Fourier sums

For $v, w \in \mathbb{C}^n$ let $\langle v, w\rangle = \operatorname{Re}\sum_j v_j\overline{w_j}$. This is the usual inner product of $\mathbb{R}^{2n}$. A *loop* is a continuous map $x \colon \mathbb{R} \to \mathbb{C}^n$ with $x(t + 1) = x(t)$. All integrals over $t$ in this chapter go from $0$ to $1$. We write
$$ \lVert x \rVert_2 = \Bigl(\int |x(t)|^2\,dt\Bigr)^{1/2} , \qquad c_k(x) = \int e^{2\pi ikt}x(t)\,dt \in \mathbb{C}^n . $$ {#eq:nsqz-coefficients}
For $N \ge 1$ let $E_N$ be the space of the sums
$$ x(t) = \sum_{|k| \le N} x_k e^{-2\pi ikt} , \qquad x_k \in \mathbb{C}^n . $$ {#eq:nsqz-fourier-sum}
The minus sign fits the flow $e^{-2\pi it}z$ of $\pi|z|^2$: the orbits of this function have only the term $k = 1$. The real dimension of $E_N$ is $2n(2N + 1)$. The functions $e^{-2\pi ikt}$ are orthonormal in the integral, so $c_k(x) = x_k$ and
$$ \int \langle x, y\rangle\,dt = \sum_{|k| \le N}\langle x_k, y_k\rangle \qquad (x, y \in E_N) . $$ {#eq:nsqz-parseval}

Split $E_N = E_N^+ \oplus E^0 \oplus E_N^-$ into the sums with $k > 0$, the constant loops, and the sums with $k < 0$. We write $x = x^+ + x^0 + x^-$. We need a second norm, which counts the frequencies:
$$ \lVert x \rVert^2 = |x_0|^2 + 2\pi\sum_{k \ne 0}|k|\,|x_k|^2 . $$ {#eq:nsqz-norm}
It comes from the inner product $(x, y) = \langle x_0, y_0\rangle + 2\pi\sum_{k \ne 0}|k|\langle x_k, y_k\rangle$. The three parts of $E_N$ are orthogonal for this inner product and for the integral. Also $\lVert x \rVert_2 \le \lVert x \rVert$.

For a continuous loop $y$ let $P_Ny = \sum_{|k| \le N}c_k(y)e^{-2\pi ikt}$. This is the orthogonal projection on $E_N$ for the integral: $\int\langle P_Ny, w\rangle = \int\langle y, w\rangle$ for $w \in E_N$, and $\lVert P_Ny \rVert_2 \le \lVert y \rVert_2$.

## The action

Let $K \colon \mathbb{R}^{2n} \to \mathbb{R}$ be smooth. The *action* of a smooth loop $x = q + ip$ is
$$ \Phi(x) = \int_x\lambda - \int K(x(t))\,dt , \qquad \lambda = \sum_j p_j\,dq_j . $$ {#eq:nsqz-functional}
This is the functional of the principle of least action, with the signs of this volume. Let $\Phi_N$ be the restriction of $\Phi$ to $E_N$.

::: lemma lem:nsqz-action (The quadratic part and the critical points) {lean="none: planned for the Lean file of this chapter"}
1. For each smooth loop, $\int_x\lambda = \frac12\int\langle ix', x\rangle\,dt$. For $x \in E_N$ this is
$$ \int_x\lambda = \pi\sum_{|k| \le N}k\,|x_k|^2 = \tfrac12\lVert x^+ \rVert^2 - \tfrac12\lVert x^- \rVert^2 . $$ {#eq:nsqz-quadratic-part}
2. For smooth loops $x$ and $y$ we have
$$ \frac{d}{ds}\Phi(x + sy)\Big|_{s = 0} = \int\langle ix' - \nabla K(x),\ y\rangle\,dt . $$ {#eq:nsqz-first-variation}
So this derivative is $0$ for all $y$ exactly if $x' = X_K(x)$.
3. A point $x \in E_N$ is a critical point of $\Phi_N$ exactly if
$$ ix' = P_N\bigl(\nabla K(x)\bigr) . $$ {#eq:nsqz-approximate}
:::

::: proof
*Part 1.* We have $ix' = -p' + iq'$, so $\langle ix', x\rangle = \sum_j(q_j'p_j - p_j'q_j)$. Since $\int(q_jp_j)'\,dt = 0$, the integral of $-p_j'q_j$ is that of $q_j'p_j$. So $\frac12\int\langle ix', x\rangle = \sum_j\int p_jq_j'\,dt$. For $x \in E_N$ the loop $ix'$ has the coefficients $2\pi kx_k$, and @eq:nsqz-parseval gives $\frac12\sum 2\pi k|x_k|^2$.

*Part 2.* The quadratic form $\frac12\int\langle ix', x\rangle$ belongs to the bilinear form $\frac12\int\langle ix', y\rangle$. This form is symmetric. Indeed integration by parts gives $\int\langle iy', x\rangle = -\int\langle iy, x'\rangle = \int\langle y, ix'\rangle$. So its derivative in the direction $y$ is $\int\langle ix', y\rangle$. The derivative of $\int K(x + sy)$ is $\int\langle\nabla K(x), y\rangle$, since $K$ is smooth and the loops are bounded. If the result is $0$ for all $y$, take $y = ix' - \nabla K(x)$. Then $ix' = \nabla K(x)$, that is, $x' = -i\nabla K(x) = X_K(x)$.

*Part 3.* The point $x$ is critical for $\Phi_N$ if @eq:nsqz-first-variation is $0$ for all $y \in E_N$. This says that the projection $P_N(ix' - \nabla K(x))$ is $0$, and $P_N(ix') = ix'$.
:::

So a critical point of $\Phi_N$ is an *approximate orbit*: it satisfies the equation up to the Fourier terms with $|k| > N$. For $K = 0$ the function $\Phi_N$ is a quadratic form. It is positive on $E_N^+$ and negative on $E_N^-$, and both have the dimension $2nN$. This is a saddle in many dimensions, and no maximum or minimum helps us.

::: example ex:nsqz-three-loops (Three circles)
Let $n = 1$. The loops $e^{-2\pi it}$, $e^{2\pi it}$ and $e^{-4\pi it}$ run on the unit circle. Their numbers $k$ are $1$, $-1$ and $2$, and their integrals $\int_x\lambda$ are $\pi$, $-\pi$ and $2\pi$. The first runs clockwise in the plane of $(q, p)$, as an orbit of $\pi|z|^2$ does. The integral $\int p\,dq$ is the enclosed area for a clockwise loop, and a loop that goes around twice counts it twice. @fig:nsqz-fourier shows the loops.
:::

::: figure fig:nsqz-fourier {fig=g16-nsqz-fourier width=0.95}
Loops of a small and a large frequency on circles of the radius $1$, with their integrals of $p\,dq$. (a) $k = 1$. (b) $k = -1$, the other direction. (c) $k = 2$, drawn as a double curve. The dots are the points at the times $0$, $\frac18$ and $\frac14$.
:::

## The gradient

The gradient of $\Phi_N$ for the inner product of the norm @eq:nsqz-norm is the vector $\nabla\Phi_N(x) \in E_N$ with $(\nabla\Phi_N(x), y) = d\Phi_N(x)y$ for all $y \in E_N$. Put $b_k = c_k(\nabla K(x))$. By @eq:nsqz-first-variation and @eq:nsqz-parseval, $d\Phi_N(x)y = \sum\langle 2\pi kx_k - b_k, y_k\rangle$. We compare the coefficients:
$$ \nabla\Phi_N(x)_k = \operatorname{sgn}(k)\,x_k - \frac{b_k}{2\pi|k|} \quad (k \ne 0) , \qquad \nabla\Phi_N(x)_0 = -b_0 . $$ {#eq:nsqz-gradient}
The gradient is $x^+ - x^-$ plus a term from $K$ that is small for large $|k|$. This is why the norm @eq:nsqz-norm fits the problem.

## The fourth power

Near a point where $K$ vanishes to a high order, the quadratic part should win against $\int K(x)$ on $E_N^+$. For this we need a bound of $\int|x|^4$ by the norm, with a constant that does not depend on $N$. A bound of the largest value $\max|x(t)|$ does not exist. For $n = 1$ and $x_k = \frac1k$ with $1 \le k \le N$ we have $x(0) = \sum\frac1k$ and $\lVert x \rVert^2 = 2\pi\sum\frac1k$. So the quotient $x(0)/\lVert x \rVert$ is not bounded in $N$. The fourth power behaves better.

::: lemma lem:nsqz-l4 (Fourth powers) {lean="none: planned for the Lean file of this chapter"}
Let $N \ge 1$ and $x \in E_N^+$. Then
$$ \int|x(t)|^4\,dt \le \Bigl(\sum_{k = 1}^{N}k\,|x_k|^2\Bigr)^2 . $$ {#eq:nsqz-l4}
:::

::: proof
*One coordinate.* Let $n = 1$. The square $x^2$ is the sum of the terms $d_se^{-2\pi ist}$ for $2 \le s \le 2N$, with $d_s = \sum_{k + l = s}x_kx_l$. In such sums $k$ and $l$ are at least $1$ and at most $N$. The Cauchy-Schwarz inequality for the products of $1/\sqrt{kl}$ and $\sqrt{kl}\,x_kx_l$ gives
$$ |d_s|^2 \le \Bigl(\sum_{k + l = s}\frac1{kl}\Bigr)\sum_{k + l = s}kl\,|x_k|^2|x_l|^2 . $$ {#eq:nsqz-weighted-cs}
The first factor is at most $1$. Indeed $\frac1{kl} = \frac1s(\frac1k + \frac1l)$, so the sum over all $k, l \ge 1$ with $k + l = s$ is $\frac2s\bigl(1 + \frac12 + \dots + \frac1{s - 1}\bigr)$. The bracket is at most $\frac s2$: it is $1$ for $s = 2$ and $\frac32$ for $s = 3$. When $s \ge 3$ grows by $1$, the bracket grows by $\frac1s \le \frac12$. So by @eq:nsqz-parseval
$$ \int|x|^4 = \int|x^2|^2 = \sum_s|d_s|^2 \le \sum_{k, l}kl\,|x_k|^2|x_l|^2 = \Bigl(\sum_k k|x_k|^2\Bigr)^2 . $$

*Several coordinates.* Let $x = (x^1, \dots, x^n)$, where the upper index now numbers the coordinates, and let $S_j = \sum_k k|x_k^j|^2$. Then $|x|^2 = \sum_j|x^j|^2$ is a sum of continuous functions. By the triangle inequality for the norm $\lVert \cdot \rVert_2$ and by the first part,
$$ \lVert\, |x|^2\, \rVert_2 \le \sum_j\lVert\, |x^j|^2\, \rVert_2 = \sum_j\Bigl(\int|x^j|^4\Bigr)^{1/2} \le \sum_jS_j = \sum_k k|x_k|^2 . $$
The square of this is @eq:nsqz-l4.
:::

The constant $1$ in @eq:nsqz-l4 cannot be smaller, since the loop $e^{-2\pi it}$ gives $1$ on both sides. On $E_N^+$ the sum on the right is $\lVert x \rVert^2/2\pi$. The program below keeps a loop as a table of its coefficients. The test draws $10^4$ random sums for $n = 1$ and $n = 2$ and finds no quotient above $1$. It also compares @eq:nsqz-gradient with quotients of differences.

```go file=examples/G16/squeezing/squeezing.go region=loops
// Loop holds the coefficients x_k of the sum of x_k exp(-2 pi i k t):
// Loop[j][k+N] belongs to the coordinate j and to |k| <= N.
type Loop [][]complex128

// Action is the integral of p dq, the sum of pi k |x_k|^2.
func (x Loop) Action() float64 {
    s := 0.0
    for _, c := range x {
        for i, v := range c {
            k := float64(i - len(c)/2)
            s += math.Pi * k * real(v*cmplx.Conj(v))
        }
    }
    return s
}

// Fourth is the integral of |x|^4, exact for more than 4N samples.
func (x Loop) Fourth(samples int) float64 {
    s := 0.0
    for i := 0; i < samples; i++ {
        r := 0.0
        for _, v := range x.At(float64(i) / float64(samples)) {
            r += real(v * cmplx.Conj(v))
        }
        s += r * r / float64(samples)
    }
    return s
}
```

::: check chk:nsqz-loops
1. Find $\int_x\lambda$ and $\lVert x \rVert^2$ for $x(t) = 3 + 2e^{-2\pi it} + e^{2\pi it}$, with $n = 1$.
2. Compute both sides of @eq:nsqz-l4 for $x(t) = e^{-2\pi it} + e^{-4\pi it}$.
3. Find all critical points of $\Phi_N$ for $K(z) = \pi|z|^2$ and $n = 1$. What is their action?
4. Does @eq:nsqz-l4 hold on $E_N^-$, if we replace $k$ by $|k|$?
:::
