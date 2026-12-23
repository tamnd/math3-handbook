---
title: The way out of sound coding
---

A sound coder wants as many coefficients as samples, blocks that overlap smoothly, and exact reconstruction. The theorem of Balian and Low forbids this for exponentials. It says nothing about cosines, and with cosines it is possible.

We work with sequences on $\mathbb{Z}$. Let $N \ge 1$. The blocks have the length $2N$ and the hop $N$, so each sample lies in two blocks. Let the window $w[0], \dots, w[2N - 1]$ be real with
$$ w[2N - 1 - n] = w[n] , \qquad w[n]^2 + w[n + N]^2 = 1 \quad (0 \le n < N) . $$ {#eq:tfrq-pb}
The first condition is a symmetry. The second is the overlap-add condition with $v = w$. The *sine window* $w[n] = \sin \frac{\pi (n + 1/2)}{2N}$ satisfies both (@exr:tfrq-sine-window). The vectors are
$$ \varphi_{m, k}[mN + n] = w[n] \, c_k[n] , \qquad c_k[n] = \sqrt{\frac2N} \, \cos \Big( \frac\pi N \Big( n + \frac12 + \frac N2 \Big) \Big( k + \frac12 \Big) \Big) , $$ {#eq:tfrq-mdct}
for $0 \le n < 2N$, and $0$ at all other places. Here $m \in \mathbb{Z}$ is the number of the block and $0 \le k < N$. A block of $2N$ samples has only $N$ frequencies.

::: theorem thm:tfrq-mdct (Windowed cosines) {lean="none: the orthonormal basis of windowed cosines needs the Princen-Bradley condition and the time domain aliasing cancellation, which has no short proof from Mathlib"}
If $w$ satisfies @eq:tfrq-pb, the vectors $\varphi_{m, k}$, $m \in \mathbb{Z}$, $0 \le k < N$, are an orthonormal basis of $\ell^2(\mathbb{Z})$.
:::

::: proof
We show that each block returns its samples plus a mirror image, and that the mirror images of neighboring blocks cancel.

*Step 1: the kernel.* For an integer $r$ that is not a multiple of $2N$ the sum $\sum_{k=0}^{N-1} \cos \frac{\pi r (k + 1/2)}{N}$ is $\frac{\sin \pi r}{2 \sin(\pi r/2N)} = 0$. For $r = 0$ and $r = 4N$ it is $N$, and for $r = 2N$ it is $-N$. The product of two cosines is half the sum of two cosines, so with $r = n - n'$ and $r = n + n' + 1 + N$ we obtain
$$ \sum_{k=0}^{N-1} c_k[n] \, c_k[n'] = \delta_{n', n} - \delta_{n', N - 1 - n} + \delta_{n', 3N - 1 - n} , \qquad 0 \le n, n' < 2N . $$ {#eq:tfrq-mdct-kernel}
Here $\delta_{a, b}$ is $1$ for $a = b$ and $0$ otherwise. The second term needs $n < N$ and the third needs $n \ge N$, so at most one of them is not $0$. For odd $N$ it can meet the first term at $n' = n$, and then the two values add.

*Step 2: one block.* Let $x$ have finitely many nonzero values, and let $z_m = \sum_k \langle \varphi_{m, k}, x \rangle \, \varphi_{m, k}$. For $0 \le j < N$, @eq:tfrq-mdct-kernel gives in the first half of block $m$, and in the second half of block $m - 1$,
$$ \begin{aligned} z_m[mN + j] &= w[j]^2 \, x[mN + j] - w[j] \, w[N - 1 - j] \, x[mN + N - 1 - j] , \\ z_{m-1}[mN + j] &= w[N + j]^2 \, x[mN + j] + w[N + j] \, w[2N - 1 - j] \, x[mN + N - 1 - j] . \end{aligned} $$ {#eq:tfrq-mirror}

*Step 3: cancellation.* By the symmetry of $w$, $w[N + j] = w[N - 1 - j]$ and $w[2N - 1 - j] = w[j]$. So the two mirror terms cancel in the sum. By the second condition in @eq:tfrq-pb the rest is $x[mN + j]$. The other blocks are $0$ at this place, so
$$ x = \sum_{m, k} \langle \varphi_{m, k}, x \rangle \, \varphi_{m, k} , \qquad \lVert x \rVert^2 = \sum_{m, k} |\langle \varphi_{m, k}, x \rangle|^2 . $$ {#eq:tfrq-mdct-parseval}
The second formula is the inner product of the first with $x$. The finite sequences are dense in $\ell^2(\mathbb{Z})$, so it holds for all $x \in \ell^2(\mathbb{Z})$, and the vectors are a tight frame with $A = 1$.

*Step 4: the norms.* With $\cos^2 \alpha = \frac12 (1 + \cos 2\alpha)$,
$$ \lVert \varphi_{m, k} \rVert^2 = \frac1N \sum_{n=0}^{2N-1} w[n]^2 + \frac1N \sum_{n=0}^{2N-1} w[n]^2 \cos \Big( \frac{2\pi}{N} \Big( n + \frac12 + \frac N2 \Big) \Big( k + \frac12 \Big) \Big) . $$
The first sum is $N$ by @eq:tfrq-pb. The angles at $n$ and at $2N - 1 - n$ add up to $6\pi (k + \frac12) = 6\pi k + 3\pi$, so their cosines are opposite, and the second sum is $0$. So all norms are $1$. Now @eq:tfrq-mdct-parseval for $x = \varphi_{m, k}$ reads $1 = 1 + \sum |\langle \varphi_{m', k'}, \varphi_{m, k} \rangle|^2$, with the sum over all other pairs. So the vectors are orthonormal, and by @eq:tfrq-mdct-parseval they are complete.
:::

The map from $x$ to the numbers $y_m[k] = \langle \varphi_{m, k}, x \rangle$ is the **modified discrete cosine transform**. @fig:tfrq-mdct shows three of the vectors.

::: figure fig:tfrq-mdct {fig=c6-tfrq-mdct width=0.9}
The vectors $\varphi_{0, 2}$, $\varphi_{1, 3}$ and $\varphi_{2, 1}$ of the sine window for $N = 16$, from three neighboring blocks (top to bottom). The thin lines are the windows. The vectors overlap, but each pair is orthogonal.
:::

::: algorithm alg:tfrq-mdct (Cosine transform with overlap)
1. input: a record $x$ of length $MN$, continued by zeros, and a window $w$ of length $2N$ with @eq:tfrq-pb
2. for each block $m = -1, \dots, M - 1$ and each $k = 0, \dots, N - 1$
3. set $y_m[k] = \sum_{n=0}^{2N-1} w[n] \, c_k[n] \, x[mN + n]$
4. the way back: set $x = 0$, and for each block add $w[n] \sum_k y_m[k] \, c_k[n]$ to $x[mN + n]$ for $0 \le n < 2N$
:::

```go file=examples/C6/timefreq/timefreq.go region=mdct
M := len(x) / N
y := make([][]float64, M+1)
for m := range y {
    y[m] = make([]float64, N)
    for n := range 2 * N {
        p := (m-1)*N + n
        if p < 0 || p >= len(x) {
            continue
        }
        for k := range N {
            y[m][k] += w[n] * cosine(N, n, k) * x[p]
        }
    }
}
return y
```

As it stands the program needs $2N^2$ products for each block. A fast cosine transform reduces this to a multiple of $N \log_2 N$.

::: example ex:tfrq-mdct (The block signal in cosines)
Let $x = (3, 5, 4, 8, 13, 11, 7, 5)$ and $N = 4$, with the sine window. The first half of $w$ is $0.1951, 0.5556, 0.8315, 0.9808$. There are three blocks, since the first and the last half need a partner:

| $m$ | $y_m[0], \ y_m[1], \ y_m[2], \ y_m[3]$ | energy |
| --- | --- | --- |
| $-1$ | $-7.072, \ -3.130, \ 0.617, \ 0.889$ | $60.98$ |
| $0$ | $-20.038, \ -0.519, \ 3.074, \ -0.295$ | $411.33$ |
| $1$ | $-0.890, \ 1.528, \ -0.156, \ -1.594$ | $5.69$ |

The energies add up to $478 = \lVert x \rVert^2$. The largest coefficient holds $84.0$ percent of it, and the two largest hold $94.5$ percent. By @eq:tfrq-mirror block $0$ returns the samples $x[0], \dots, x[3]$ mixed with their mirror image, and block $-1$ removes the mirror image.

The box window $w = \frac{1}{\sqrt2}$ satisfies @eq:tfrq-pb as well. With it the two largest coefficients hold only $81.7$ percent. The box cuts the record at the ends of each block, and the jumps spread the energy over many frequencies.
:::

A coder keeps the large coefficients, rounds them, and drops the small ones. By Parseval's identity the energy of the error is the energy of the changes in the coefficients. The same construction works on the line: smooth windows and cosines give orthonormal bases of $L^2(\mathbb{R})$ with good windows in time and frequency [@mallat2009, Chapter 8]. The theorem of Balian and Low is not violated. A cosine is a sum of two exponentials, so each vector has two boxes in the plane, at $\xi$ and at $-\xi$.

::: check chk:tfrq-mdct
1. Which values can $w[n]$ take for $N = 1$?
2. How many coefficients does the transform give for a record of $M$ blocks of $N$ samples?
3. A coder drops all coefficients of @ex:tfrq-mdct except the two largest. What is the norm of the error of the record?
:::
