---
title: Averages and differences
---

Take the block signal $x = (3, 5, 4, 8, 13, 11, 7, 5)$. The averages of its pairs are $(4, 6, 12, 6)$, and the half differences, left minus right, are $(-1, -2, 1, 1)$. Each pair comes back as the average plus and minus the half difference: $3 = 4 - 1$ and $5 = 4 + 1$. The next two steps give

| Averages | Half differences |
| --- | --- |
| $(4, 6, 12, 6)$ | $(-1, -2, 1, 1)$ |
| $(5, 9)$ | $(-1, 3)$ |
| $(7)$ | $(-2)$ |

The eight numbers $7$, $-2$, $-1$, $3$, $-1$, $-2$, $1$, $1$ hold the whole signal. The first one is its mean.

The energy of $x$ is $478$, but the sum of the squares of the eight numbers is $70$. With another factor the step keeps the energy.

::: proposition prop:wvlt-haar-step (One step of averages and differences)
For $x \in \ell^2(\mathbb{Z})$ let
$$ a[k] = \frac{x[2k] + x[2k + 1]}{\sqrt2} , \qquad d[k] = \frac{x[2k] - x[2k + 1]}{\sqrt2} . $$ {#eq:wvlt-haar-step}
Then $\lVert a \rVert^2 + \lVert d \rVert^2 = \lVert x \rVert^2$, and
$$ x[2k] = \frac{a[k] + d[k]}{\sqrt2} , \qquad x[2k + 1] = \frac{a[k] - d[k]}{\sqrt2} . $$ {#eq:wvlt-haar-back}
The map $x \mapsto (a, d)$ is a unitary map of $\ell^2(\mathbb{Z})$ onto $\ell^2(\mathbb{Z}) \times \ell^2(\mathbb{Z})$.
:::

::: lean prop:wvlt-haar-step
:::

The matrix $\frac{1}{\sqrt2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ acts on each pair, and it is orthogonal. @exr:wvlt-haar-step asks for the details.

::: example ex:wvlt-haar (The energy of the block signal)
After $s$ steps with the factor $\frac{1}{\sqrt2}$ the averages carry the factor $2^{s/2}$ and the half differences as well. So the transform of $x$ is
$$ \sqrt8 \cdot 7 , \quad \sqrt8 \cdot (-2) , \quad 2 \cdot (-1, 3) , \quad \sqrt2 \cdot (-1, -2, 1, 1) . $$
The energies are $392$, $32$, $40$ and $14$, and their sum is $478 = \lVert x \rVert^2$. The mean holds $82$ percent of the energy. If we keep the mean and the two differences $\sqrt8 \cdot (-2)$ and $2 \cdot 3$, the energy of the error is $4 + 14 = 18$, less than $4$ percent.
:::

## The Haar functions

On the line the average over an interval is an inner product with a step function, and the half difference is one with a function that takes the values $1$ and $-1$.

::: definition def:wvlt-haar (Haar wavelet)
Let $\varphi = \mathbf{1}_{[0, 1)}$. The **Haar wavelet** is $\psi = \mathbf{1}_{[0, 1/2)} - \mathbf{1}_{[1/2, 1)}$. The Haar functions are the functions $\psi_{j, k}(x) = 2^{j/2} \psi(2^j x - k)$ with $j, k \in \mathbb{Z}$.
:::

::: lean def:wvlt-haar
:::

The function $\psi_{j, k}$ lives on the dyadic interval $[k 2^{-j}, (k + 1) 2^{-j})$. On the two halves of this interval it has the values $2^{j/2}$ and $-2^{j/2}$. N7 used the Haar functions with $j \ge 0$ on $[0, 1]$, together with the constant $1$. On the whole line the constant is not needed.

*The Haar functions are an orthonormal basis of $L^2(\mathbb{R})$.* They are orthonormal for the reason given in N7: two of them have disjoint supports, or one is constant on the support of the other. Now let $f$ vanish outside $[-2^J, 2^J)$. By @prop:hilb-haar-complete, scaled to each half of this interval, $f$ is the sum of a series of Haar functions and of a function $c \, \mathbf{1}_{[0, 2^J)} + c' \, \mathbf{1}_{[-2^J, 0)}$, with the two mean values $c$ and $c'$. The mean value over $[0, 2^{J + i})$ is $2^{-i} c$, so Haar functions of larger scales turn $c \, \mathbf{1}_{[0, 2^J)}$ into $2^{-i} c \, \mathbf{1}_{[0, 2^{J + i})}$. The norm of this rest is $2^{-i/2} \cdot |c| \, 2^{J/2}$, and it tends to $0$. The same holds on the left. Such functions $f$ are dense in $L^2(\mathbb{R})$, so the system is complete.

::: remark rem:wvlt-integral
Each $\psi_{j, k}$ has the integral $0$, but $f$ need not. This is no contradiction, because the series converges in $L^2$ and not in $L^1$. The rest $2^{-i} c \, \mathbf{1}_{[0, 2^{J + i})}$ becomes flat and long. Its norm in $L^2$ tends to $0$, while its integral stays the same.
:::

::: example ex:wvlt-jump-third (One jump)
Let $f = \mathbf{1}_{[1/3, 1)}$ on $[0, 1)$. A coefficient $\langle \psi_{j, k}, f \rangle$ is nonzero only if the jump lies inside the interval of $\psi_{j, k}$. So each scale $j \ge 0$ has one nonzero coefficient. The distance from $\frac13$ to the nearest multiple of $2^{-j}$ is $\frac13 2^{-j}$, for every $j \ge 0$, so
$$ |\langle \psi_{j, k}, f \rangle| = 2^{j/2} \cdot \tfrac13 \, 2^{-j} = \tfrac13 \, 2^{-j/2} . $$ {#eq:wvlt-jump-third}
The squares add up to $\frac19 (1 + \frac12 + \frac14 + \dots) = \frac29$. With the square $\frac49$ of the mean this is $\frac23 = \lVert f \rVert^2$.
:::

::: check chk:wvlt-opening
1. The last average of a record is $7$. What is the sum of its $8$ samples?
2. A record of $2^J$ samples is constant except for one jump. What is the largest number of nonzero differences?
3. Which coefficients $\langle \psi_{j, k}, f \rangle$ of $f = \mathbf{1}_{[0, 1)}$ are nonzero, and what is the sum of their squares?
:::
