---
title: Uses
---

## Circulant matrices

Translations of a group commute with each other, and the characters are eigenvectors of all of them at once: $\chi(x - a) = \overline{\chi(a)} \chi(x)$. So a linear map that commutes with every translation should be diagonal in the characters.

::: proposition prop:fagr-circulant (Maps that commute with translations) {lean="none: Mathlib has no circulant operators diagonalized by characters"}
Let $T$ be a linear map of the space of functions on $G$. The map $T$ commutes with all translations $(\tau_a f)(x) = f(x - a)$ if and only if there is a function $c$ on $G$ with
$$ (Tf)(x) = \sum_{y \in G} c(x - y) f(y) . $$ {#eq:fagr-circulant}
Then every character $\chi$ is an eigenvector of $T$, with the eigenvalue
$$ \lambda_\chi = \sum_{y \in G} c(y) \, \overline{\chi(y)} = |G| \, \hat c(\chi) . $$ {#eq:fagr-eigenvalue}
:::

::: proof
Let $T$ commute with translations, and let $c = T\delta_0$. Since $\delta_y = \tau_y \delta_0$, we get $(T\delta_y)(x) = c(x - y)$, and $f = \sum_y f(y) \delta_y$ gives @eq:fagr-circulant. Conversely, for $T$ as in @eq:fagr-circulant put $y = z - a$ in the sum for $(T\tau_a f)(x) = \sum_z c(x - z) f(z - a)$. It becomes $\sum_y c(x - a - y) f(y) = (Tf)(x - a)$.

For $f = \chi$ put $y = x - z$: $(T\chi)(x) = \sum_z c(z) \chi(x - z) = \chi(x) \sum_z c(z) \overline{\chi(z)}$.
:::

For $G = \mathbb{Z}/N\mathbb{Z}$ the matrix of $T$ has the entry $c(x - y)$ in row $x$ and column $y$. Each row is the row above moved one place to the right, with the last entry coming back at the front: the matrix is circulant. Its first column is $c$. In @exr:spec-circulant of A2 the numbers $c_0, \dots, c_{N-1}$ are the first row, so there $c(-j) = c_j$, and the eigenvalue at $\chi_k$ is $\sum_j c_j e^{2\pi i jk/N}$, with a plus sign.

## Signs only

On $G = (\mathbb{Z}/2\mathbb{Z})^n$ the elements are lists $x = (x_1, \dots, x_n)$ of bits. By @prop:fagr-product the characters are
$$ \chi_a(x) = (-1)^{a \cdot x} , \qquad a \cdot x = a_1 x_1 + \dots + a_n x_n , \qquad a \in (\mathbb{Z}/2\mathbb{Z})^n . $$ {#eq:fagr-walsh-character}
The $2^n \times 2^n$ matrix $W_n$ with the entries $(-1)^{a \cdot x}$ has only the entries $1$ and $-1$. The map $f \mapsto W_n f$ is the **Walsh-Hadamard transform**:
$$ (W_n f)(a) = \sum_{x} (-1)^{a \cdot x} f(x) = 2^n \hat f(\chi_a) . $$ {#eq:fagr-walsh}
@fig:fagr-walsh shows the matrix for $n = 3$.

::: figure fig:fagr-walsh {fig=n8-fagr-walsh width=0.8}
The matrix $W_3$, with the rows and columns numbered by three bits. Cells with $-1$ are shaded. The heavy lines cut it into the blocks $W_2$, $W_2$, $W_2$ and $-W_2$.
:::

::: proposition prop:fagr-walsh (The Walsh-Hadamard transform) {lean="none: Mathlib has no Walsh-Hadamard transform"}
1. $W_n$ is symmetric, and $W_n^2 = 2^n I$. So $f = 2^{-n} W_n (W_n f)$.
2. Order the lists as binary numbers, with $x_1$ as the first digit. Then $W_0 = (1)$ and
$$ W_n = \begin{pmatrix} W_{n-1} & W_{n-1} \\ W_{n-1} & -W_{n-1} \end{pmatrix} . $$ {#eq:fagr-walsh-blocks}
3. $W_n f$ can be computed with $n 2^n$ additions and subtractions and no multiplication.
:::

::: proof
1. The matrix is symmetric because $a \cdot x = x \cdot a$. The entry of $W_n^2$ at $(a, b)$ is $\sum_x \chi_a(x) \chi_b(x) = 2^n \langle \chi_a, \chi_b \rangle$, which is $2^n$ for $a = b$ and $0$ otherwise.
2. Split off the first digit: $(-1)^{a \cdot x} = (-1)^{a_1 x_1} (-1)^{a_2 x_2 + \dots + a_n x_n}$. The factor $(-1)^{a_1 x_1}$ is $-1$ only in the block with $a_1 = x_1 = 1$.
3. Let $u$ and $v$ be the first and the second half of $f$. By @eq:fagr-walsh-blocks the halves of $W_n f$ are $W_{n-1} u + W_{n-1} v$ and $W_{n-1} u - W_{n-1} v$. So the number of operations satisfies $c_n = 2c_{n-1} + 2^n$ with $c_0 = 0$, and $c_n = n 2^n$ follows by induction: $2(n - 1)2^{n-1} + 2^n = n 2^n$.
:::

::: algorithm alg:fagr-walsh (Fast Walsh-Hadamard transform)
1. input: a list $f$ of $N = 2^n$ numbers.
2. For $m = 1, 2, 4, \dots, \frac N2$: cut $f$ into blocks of length $2m$. In each block replace the entries $u, v$ at the places $k$ and $k + m$ by $u + v$ and $u - v$, for $k = 0, \dots, m - 1$.
3. output: $f$, which now holds $W_n f$.
:::

```go file=examples/N8/fft/fft.go region=walsh
for m := 1; m < N; m *= 2 {
    for s := 0; s < N; s += 2 * m {
        for k := s; k < s+m; k++ {
            f[k], f[k+m] = f[k]+f[k+m], f[k]-f[k+m]
            count += 2
        }
    }
}
return count
```

For $f = (1, 0, 1, 0, 0, 1, 1, 0)$ the three passes give $(1, 1, 1, 1, 1, -1, 1, 1)$, then $(2, 2, 0, 0, 2, 0, 0, -2)$, then $W_3 f = (4, 2, 0, -2, 0, 2, 0, 2)$.

## A random walk

A walker on $\mathbb{Z}/N\mathbb{Z}$ starts at $0$. In each step it stays with probability $\frac12$, and it moves by $1$ or by $-1$ with probability $\frac14$ each. Let $p_n(x)$ be the probability that it is at $x$ after $n$ steps. How long does it take until all places are about equally likely?

One step is $p_{n+1}(x) = \sum_y \mu(x - y) p_n(y)$ with $\mu(0) = \frac12$ and $\mu(1) = \mu(-1) = \frac14$ for $N \ge 3$. By @prop:fagr-circulant the step multiplies the coefficient of $\chi_k$ by
$$ \lambda_k = \frac12 + \frac14 \Big( e^{2\pi i k/N} + e^{-2\pi i k/N} \Big) = \frac{1 + \cos(2\pi k/N)}{2} = \cos^2 \frac{\pi k}{N} . $$ {#eq:fagr-walk-eigenvalue}
Since $\hat p_0(k) = \frac1N$, inversion gives
$$ p_n(x) = \frac1N \sum_{k=0}^{N-1} \Big( \cos \frac{\pi k}{N} \Big)^{2n} e^{2\pi i kx/N} . $$ {#eq:fagr-walk}
The term with $k = 0$ is $\frac1N$, and all others tend to $0$. The distance from the equal distribution is measured by $d_n = \frac12 \sum_x \big| p_n(x) - \frac1N \big|$, which is the largest value of $\big| p_n(S) - \frac{|S|}{N} \big|$ over all sets $S$ of places. Here $p_n(S)$ is the probability that the walker is in $S$ after $n$ steps. @fig:fagr-random-walk shows three of the distributions.

::: figure fig:fagr-random-walk {fig=n8-fagr-random-walk width=1.0}
The walk on $\mathbb{Z}/12\mathbb{Z}$ that stays with probability $\frac12$: the distribution $p_n$ after $1$, $5$ and $25$ steps. The dashed line has the height $\frac{1}{12}$. The distances $d_n$ are $0.7500$, $0.4740$ and $0.1100$.
:::

By the Cauchy-Schwarz inequality and Plancherel's identity
$$ d_n^2 \le \frac N4 \sum_x \Big| p_n(x) - \frac1N \Big|^2 = \frac14 \sum_{k=1}^{N-1} \Big( \cos \frac{\pi k}{N} \Big)^{4n} . $$ {#eq:fagr-walk-upper}
For $0 \le u < \frac{\pi}{2}$ we have $\cos u \le e^{-u^2/2}$: the function $\frac{u^2}{2} + \log \cos u$ vanishes at $0$, and its derivative $u - \tan u$ is not positive. The terms for $k$ and $N - k$ are equal, so $d_n^2 \le \frac12 \sum_{k \ge 1} e^{-2\pi^2 k^2 n/N^2}$. This is small as soon as $n$ is a large multiple of $N^2$. In the other direction, $\sum_x p_n(x) \overline{\chi_1(x)} = \lambda_1^n$ and $\sum_x \overline{\chi_1(x)} = 0$ give
$$ \Big( \cos \frac{\pi}{N} \Big)^{2n} = \Big| \sum_x \Big( p_n(x) - \frac1N \Big) \overline{\chi_1(x)} \Big| \le 2 d_n , $$ {#eq:fagr-walk-lower}
so $d_n$ is not small before $n$ is comparable with $N^2$. The mixing time, the first $n$ with $d_n \le \frac14$, is $14$ for $N = 12$, $55$ for $N = 24$ and $219$ for $N = 48$. When $N$ doubles, the time grows about four times. [@levin2017] studies such times for many chains.

The rule that the walker may stay is needed for even $N$. The walk that always moves by $1$ or $-1$ has the eigenvalues $\cos \frac{2\pi k}{N}$, and at $k = \frac N2$ this is $-1$. Its term in the sum does not tend to $0$: after an odd number of steps the walker is always at an odd place.

## The cosines of the JPEG format

A1 mentioned in Section 13.7 that the JPEG format writes a block of $8 \times 8$ pixels in a basis of cosines. This basis comes from the characters of a group with twice as many points. Let $x_0, \dots, x_{n-1}$ be the values in one row. The transform on $\mathbb{Z}/n\mathbb{Z}$ treats the row as periodic, and the jump from $x_{n-1}$ back to $x_0$ needs many waves. So first reflect the row: let $y_j = x_j$ and $y_{2n-1-j} = x_j$ for $0 \le j < n$. The plain sum over $\mathbb{Z}/2n\mathbb{Z}$ joins the terms $j$ and $2n - 1 - j$, and $e^{-2\pi i(2n - 1 - j)k/2n} = e^{\pi i(j + 1)k/n}$. So
$$ Y_k = \sum_{j=0}^{n-1} x_j \Big( e^{-\pi i jk/n} + e^{\pi i(j + 1)k/n} \Big) = 2 e^{\pi i k/2n} \sum_{j=0}^{n-1} x_j \cos \frac{\pi k (j + \frac12)}{n} . $$ {#eq:fagr-cosine}
The last sum, for $k = 0, \dots, n - 1$, is the discrete cosine transform of the row. JPEG applies it with $n = 8$ to the rows and then to the columns of a block, up to constant factors. The reflected row has no jump at its ends. For smooth pictures most coefficients with large $k$ are then small, and the format stores them with few digits.

::: check chk:fagr-uses
1. The circulant matrix with the first column $(0, 1, 0)$ acts on functions on $\mathbb{Z}/3\mathbb{Z}$. What are its eigenvalues?
2. What is $W_n f$ if $f$ is $1$ everywhere?
3. Which $k \ne 0$ has the slowest decay in @eq:fagr-walk?
:::
