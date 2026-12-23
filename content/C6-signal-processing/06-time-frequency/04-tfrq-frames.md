---
title: Frames
---

The short-time transform describes a record by more numbers than it has samples. This section studies such systems of vectors in any Hilbert space. The smallest example is in the plane: the three unit vectors
$$ \varphi_1 = (1, 0) , \qquad \varphi_2 = \Big( {-\tfrac12}, \tfrac{\sqrt3}{2} \Big) , \qquad \varphi_3 = \Big( {-\tfrac12}, -\tfrac{\sqrt3}{2} \Big) $$ {#eq:tfrq-mercedes}
at $120$ degrees. For $f = (x, y)$ the three inner products are $x$ and $-\frac x2 \pm \frac{\sqrt3}{2} y$, and the sum of their squares is $\frac32 (x^2 + y^2)$. So the three coefficients hold the energy of $f$, up to the factor $\frac32$.

::: definition def:tfrq-frame (Frame)
Let $\mathcal{H} \neq \{0\}$ be a Hilbert space and $I$ a countable set. A family $(\varphi_n)_{n \in I}$ in $\mathcal{H}$ is a **frame of a Hilbert space** if there are numbers $0 < A \le B < \infty$ with
$$ A \lVert f \rVert^2 \le \sum_{n \in I} |\langle \varphi_n, f \rangle|^2 \le B \lVert f \rVert^2 \quad \text{for all } f \in \mathcal{H} . $$ {#eq:tfrq-frame}
The numbers $A$ and $B$ are frame bounds. If $A = B$ is possible, the frame is a **tight frame**.
:::

::: lean def:tfrq-frame
:::

An orthonormal basis is a tight frame with $A = 1$. The three vectors above are a tight frame with $A = \frac32$. The table of @def:tfrq-discrete-stft, for a record of period $L$, holds the inner products $\langle \varphi_{m, k}, x \rangle$ with $\varphi_{m, k}[n] = \overline{w[n - mH]} \, e^{2\pi i k (n - mH)/N}$. With the numbers $c[n]$ of @sec:tfrq-discrete these vectors have the bounds $N \min c$ and $N \max c$. The family $e_1, \frac12 e_2, \frac13 e_3, \dots$ in $\ell^2$ is not a frame, although only $0$ is orthogonal to all of it: the coefficient of $e_n$ has the square $\frac{1}{n^2}$, so no $A > 0$ works.

## The frame operator

Let $(\varphi_n)$ be a frame with the bounds $A$, $B$. The analysis map $\Phi f = (\langle \varphi_n, f \rangle)_{n \in I}$ goes from $\mathcal{H}$ to $\ell^2(I)$, and $\lVert \Phi f \rVert \le \sqrt B \lVert f \rVert$. For $c \in \ell^2(I)$ with finitely many nonzero entries $\langle \Phi^* c, f \rangle = \langle c, \Phi f \rangle = \sum_n \overline{c_n} \langle \varphi_n, f \rangle$, so
$$ \Phi^* c = \sum_{n \in I} c_n \varphi_n , \qquad \Phi^* \Phi f = \sum_{n \in I} \langle \varphi_n, f \rangle \, \varphi_n . $$ {#eq:tfrq-frame-operator}
Since $\Phi^*$ is bounded, the first sum converges for all $c \in \ell^2(I)$, in any order. The operator $\Phi^* \Phi$ is the *frame operator*. It is self-adjoint, and @eq:tfrq-frame says that $A \lVert f \rVert^2 \le \langle f, \Phi^* \Phi f \rangle \le B \lVert f \rVert^2$.

The frame operator is invertible. By the Cauchy-Schwarz inequality $\lVert \Phi^* \Phi f \rVert \ge A \lVert f \rVert$, so it is injective and its image is closed (@thm:bop-closed-range). A vector orthogonal to the image is in the kernel of $(\Phi^* \Phi)^* = \Phi^* \Phi$, so it is $0$. Hence the image is $\mathcal{H}$, and the inverse has a norm of at most $\frac1A$.

::: theorem thm:tfrq-dual-frame (The dual frame) {lean="none: Mathlib has no frame operator with its inverse and the dual frame in a Hilbert space"}
Let $(\varphi_n)$ be a frame with the bounds $A$, $B$, and let $\tilde\varphi_n = (\Phi^* \Phi)^{-1} \varphi_n$.

1. $(\tilde\varphi_n)$ is a frame with the bounds $\frac1B$, $\frac1A$, and for all $f \in \mathcal{H}$
$$ f = \sum_{n \in I} \langle \tilde\varphi_n, f \rangle \, \varphi_n = \sum_{n \in I} \langle \varphi_n, f \rangle \, \tilde\varphi_n . $$ {#eq:tfrq-dual}
2. If $f = \sum_n c_n \varphi_n$ with $c \in \ell^2(I)$, then
$$ \sum_{n \in I} |c_n|^2 = \sum_{n \in I} |\langle \tilde\varphi_n, f \rangle|^2 + \sum_{n \in I} |c_n - \langle \tilde\varphi_n, f \rangle|^2 . $$ {#eq:tfrq-least}
:::

::: proof
Let $T = \Phi^* \Phi$. Its inverse is self-adjoint, so $\langle \tilde\varphi_n, f \rangle = \langle \varphi_n, T^{-1} f \rangle$. So the coefficients $\tilde c = (\langle \tilde\varphi_n, f \rangle)_n$ are $\tilde c = \Phi T^{-1} f$, and $\Phi^* \tilde c = T T^{-1} f = f$, which is the first sum in @eq:tfrq-dual. The second is $T^{-1} \Phi^* \Phi f = f$, with $T^{-1}$ taken into the sum.

For the bounds, $\lVert \tilde c \rVert^2 = \langle T^{-1} f, \Phi^* \Phi T^{-1} f \rangle = \langle T^{-1} f, f \rangle \le \frac1A \lVert f \rVert^2$. For the lower bound put $h = T^{-1} f$. The form $\langle u, T v \rangle$ is an inner product, so its Cauchy-Schwarz inequality gives
$$ \lVert f \rVert^4 = |\langle f, T h \rangle|^2 \le \langle f, T f \rangle \, \langle h, T h \rangle \le B \lVert f \rVert^2 \, \langle T^{-1} f, f \rangle . $$
Hence $\lVert \tilde c \rVert^2 \ge \frac1B \lVert f \rVert^2$.

In part 2, $\Phi^*(c - \tilde c) = f - f = 0$. So $\langle c - \tilde c, \Phi u \rangle = 0$ for all $u \in \mathcal{H}$, in particular for $u = T^{-1} f$, where $\Phi u = \tilde c$. So $c - \tilde c$ and $\tilde c$ are orthogonal, and @eq:tfrq-least is the theorem of Pythagoras.
:::

The family $(\tilde\varphi_n)$ is the **dual frame**. Among all coefficients that rebuild $f$, those from the dual frame have the least energy. For a tight frame $\Phi^* \Phi = A$, so $\tilde\varphi_n = \frac1A \varphi_n$ and
$$ f = \frac1A \sum_{n \in I} \langle \varphi_n, f \rangle \, \varphi_n . $$ {#eq:tfrq-tight}

::: example ex:tfrq-dual (The dual of three vectors)
Let $\varphi_1 = (1, 0)$, $\varphi_2 = (0, 1)$ and $\varphi_3 = (1, 1)$. The sum of the squares of the coefficients of $f = (x, y)$ is $x^2 + y^2 + (x + y)^2$, and the frame operator has the matrix
$$ \Phi^* \Phi = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} , \qquad (\Phi^* \Phi)^{-1} = \frac13 \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix} . $$
Its eigenvalues $1$ and $3$ are the best frame bounds. The dual frame is
$$ \tilde\varphi_1 = \Big( \frac23, -\frac13 \Big) , \qquad \tilde\varphi_2 = \Big( {-\frac13}, \frac23 \Big) , \qquad \tilde\varphi_3 = \Big( \frac13, \frac13 \Big) . $$
For $f = (2, 1)$ the dual coefficients are $1, 0, 1$, and $1 \cdot \varphi_1 + 1 \cdot \varphi_3 = (2, 1)$. Their energy is $2$. The coefficients $2, 1, 0$ rebuild $f$ too, with the energy $5 = 2 + 3$, as in @eq:tfrq-least. The best bounds of the dual frame are $\frac13$ and $1$ (@fig:tfrq-frames).
:::

::: figure fig:tfrq-frames {fig=c6-tfrq-frames width=0.9}
Left: the tight frame of three unit vectors at $120$ degrees. Right: the frame $(1, 0)$, $(0, 1)$, $(1, 1)$ (thin arrows) and its dual (thick arrows).
:::

## Solving with the frame operator

In a space of large dimension we do not want to invert $\Phi^* \Phi$. We take steps in the direction of the error.

::: algorithm alg:tfrq-frame (Solving with the frame operator)
1. input: a frame $(\varphi_n)$ with the bounds $A$, $B$, a vector $h$ and a number $K$
2. set $u = 0$
3. repeat $K$ times: replace $u$ by $u + \frac{2}{A + B} \big( h - \sum_n \langle \varphi_n, u \rangle \, \varphi_n \big)$
4. return $u$ and the numbers $\langle \varphi_n, u \rangle$
:::

```go file=examples/C6/timefreq/timefreq.go region=frame
for range K {
    r := append([]float64(nil), h...)
    for _, p := range phi {
        q := dot(p, u)
        for i := range r {
            r[i] -= q * p[i]
        }
    }
    for i := range u {
        u[i] += 2 / (a + b) * r[i]
    }
}
for n, p := range phi {
    c[n] = dot(p, u)
}
return u, c
```

::: proposition prop:tfrq-frame-algorithm (The rate) {lean="none: the rate of the frame algorithm needs the frame operator and the spectral bound of a self-adjoint operator between A and B, which Mathlib does not combine in this form"}
Let $u_K$ be the result of @alg:tfrq-frame, and let $u$ be the solution of $\Phi^* \Phi u = h$. Then
$$ \lVert u - u_K \rVert \le \Big( \frac{B - A}{B + A} \Big)^K \lVert u \rVert . $$ {#eq:tfrq-frame-rate}
:::

Each step multiplies the error by $I - \frac{2}{A + B} \Phi^* \Phi$. The numbers $\langle f, (I - \frac{2}{A + B} \Phi^* \Phi) f \rangle$ for unit vectors $f$ lie between $-\frac{B - A}{B + A}$ and $\frac{B - A}{B + A}$. @exr:tfrq-frame-algorithm completes the proof.

The algorithm has two uses. If we know the coefficients $\langle \varphi_n, f \rangle$, we take $h = \sum_n \langle \varphi_n, f \rangle \varphi_n = \Phi^* \Phi f$, and $u_K$ tends to $f$. If we know $f$, we take $h = f$. Then $u_K$ tends to $(\Phi^* \Phi)^{-1} f$, and the returned numbers tend to the dual coefficients $\langle \tilde\varphi_n, f \rangle$. For @ex:tfrq-dual the factor is $\frac{3 - 1}{3 + 1} = \frac12$. With $h = \Phi^* \Phi f = (5, 4)$ the program gives $(2.5, 2)$, $(1.5, 0.75)$, $(2.125, 1.25)$, and each error is half of the one before.

::: check chk:tfrq-frames
1. Are $(1, 0)$, $(1, 0)$, $(0, 1)$ a frame of $\mathbb{R}^2$? Is it tight?
2. A tight frame has $A = 2$. What is its dual frame?
3. For a frame with the bounds $9$ and $11$, how many steps of @alg:tfrq-frame reduce the error by the factor $10^{-6}$?
:::
