---
title: The transform of a record
---

A computer has a record $x[n]$ of numbers, and it cuts out pieces at regular steps. In this section all sequences are complex and are indexed by $n \in \mathbb{Z}$. A record of $L$ numbers is continued by zeros or, when we say so, with the period $L$.

::: definition def:tfrq-discrete-stft (Short-time transform of a record)
Let $w[0], \dots, w[N-1]$ be a window, and let $1 \le H \le N$. The short-time transform of $x$ with the hop $H$ is the table
$$ X_m[k] = \sum_{n = 0}^{N - 1} x[n + mH] \, w[n] \, e^{-2\pi i k n / N} , \qquad m \in \mathbb{Z}, \quad 0 \le k < N . $$ {#eq:tfrq-discrete-stft}
:::

::: lean def:tfrq-discrete-stft
:::

The numbers $x[n + mH] \, w[n]$, $0 \le n < N$, are the $m$th piece. The row $X_m$ is its discrete transform. One fast transform for each piece computes the table with a multiple of $N \log_2 N$ operations for each hop.

::: example ex:tfrq-block-frames (Pieces of the block signal)
Take $x = (3, 5, 4, 8, 13, 11, 7, 5)$ with the period $8$, $N = 4$, $H = 2$ and the Hann window $w = (0, \frac12, 1, \frac12)$. The four pieces and their transforms are

| $m$ | $x[n + 2m] \, w[n]$ | $X_m[0], \ X_m[1], \ X_m[2], \ X_m[3]$ |
| --- | --- | --- |
| $0$ | $0, \ 2.5, \ 4, \ 4$ | $10.5, \ -4 + 1.5i, \ -2.5, \ -4 - 1.5i$ |
| $1$ | $0, \ 4, \ 13, \ 5.5$ | $22.5, \ -13 + 1.5i, \ 3.5, \ -13 - 1.5i$ |
| $2$ | $0, \ 5.5, \ 7, \ 2.5$ | $15, \ -7 - 3i, \ -1, \ -7 + 3i$ |
| $3$ | $0, \ 2.5, \ 3, \ 2.5$ | $8, \ -3, \ -2, \ -3$ |

The inverse transform of each row gives back the piece. Now add the pieces at their places. At $n = 3$ the pieces $0$ and $1$ give $4 + 4 = 8 = x[3]$. At $n = 4$ the pieces $1$ and $2$ give $13 + 0 = x[4]$. The whole record comes back, because the moved windows add up to $1$ at each place.
:::

## Adding the pieces

We allow a second window $v$ for the way back, as in @thm:tfrq-orthogonality.

::: proposition prop:tfrq-overlap-add (Overlap-add) {lean="none: the overlap-add reconstruction is a bookkeeping of finite sums of windowed records with no short proof from Mathlib"}
Let $w$ and $v$ be windows of length $N$, continued by zeros, and let $x_m[n] = \frac1N \sum_{k=0}^{N-1} X_m[k] \, e^{2\pi i k n/N}$ for $0 \le n < N$, continued by zeros. If there is a constant $C \ne 0$ with
$$ \sum_{m \in \mathbb{Z}} w[n - mH] \, v[n - mH] = C \quad \text{for all } n \in \mathbb{Z} , $$ {#eq:tfrq-cola}
then $x[n] = \frac1C \sum_{m \in \mathbb{Z}} v[n - mH] \, x_m[n - mH]$ for all $n$.
:::

@exr:tfrq-overlap-add asks for the proof. The inverse discrete transform gives $x_m[j] = x[j + mH] \, w[j]$, and then the sum @eq:tfrq-cola appears as a factor of $x[n]$. The condition @eq:tfrq-cola is the **constant overlap-add** condition. Its left side has the period $H$, so we check it for $H$ values of $n$. If the sum $c[n]$ is not constant but never $0$, we divide by $c[n]$ in place of $C$.

::: example ex:tfrq-hann (The Hann window)
Let $4 \mid N$ and $H = \frac N4$. With $\theta = \frac{2\pi n}{N}$ the four windows over the place $n$ have the values $\frac12 - \frac12 \cos(\theta + \frac{j\pi}{2})$, $j = 0, 1, 2, 3$. The four cosines cancel in pairs, so the sum is $2$. For the squares,
$$ \Big( \frac12 - \frac12 \cos\alpha \Big)^2 = \frac38 - \frac12 \cos\alpha + \frac18 \cos 2\alpha . $$ {#eq:tfrq-hann-square}
For $\alpha = \theta + \frac{j\pi}{2}$ both cosines cancel in pairs, and the sum is $4 \cdot \frac38 = \frac32$. So we can rebuild with $v = 1$ and $C = 2$, or with $v = w$ and $C = \frac32$ (@fig:tfrq-overlap).
:::

::: figure fig:tfrq-overlap {fig=c6-tfrq-overlap width=0.95}
Hann windows of length $N = 64$ at the hop $16$. The thick line is their sum. It is $2$ wherever four windows overlap. The dashed line is the sum of the squares, $\frac32$.
:::

The choice $v = w$ has an advantage when a program changes the table before the way back. A changed table need not be the table of any record.

## The nearest record

Let the record have the period $L$, with $H \mid L$ and $N \le L$, so there are $M = \frac LH$ pieces. Write $\Phi x$ for the table of $x$. The map $\Phi \colon \mathbb{C}^L \to \mathbb{C}^{M \times N}$ is linear, and both spaces have the standard inner product. For $H < N$ the table has $MN > L$ entries, so most tables are not of the form $\Phi x$.

Let $c[n] = \sum_m |w[n - mH]|^2$, where the indices are read modulo $L$, and suppose $c[n] > 0$ for all $n$. By Parseval's identity for each piece, $\lVert \Phi x \rVert^2 = N \sum_n c[n] \, |x[n]|^2$. So $\Phi^* \Phi$ is the multiplication by $N c[n]$. For a table $Z$ the record $x$ with the smallest $\lVert \Phi x - Z \rVert$ solves the normal equations $\Phi^* \Phi x = \Phi^* Z$, so
$$ x[n] = \frac{1}{N c[n]} \, (\Phi^* Z)[n] = \frac{1}{c[n]} \sum_{m} \overline{w[n - mH]} \, z_m[n - mH] , $$ {#eq:tfrq-nearest}
where $z_m$ is the inverse discrete transform of the row $Z_m$. This is the overlap-add with $v = \overline w$. We write $x = \Phi^+ Z$. Then $\Phi \Phi^+$ is the orthogonal projection onto the space of the tables of records.

Now suppose that we know only the moduli $A_m[k] \ge 0$ of a table. A program that draws or changes a spectrogram has no phases for the result. We look for a record $x$ with a small error
$$ d(x) = \Big( \sum_{m, k} \big( A_m[k] - |(\Phi x)_m[k]| \big)^2 \Big)^{1/2} . $$ {#eq:tfrq-gl-error}

::: algorithm alg:tfrq-griffin-lim (Griffin and Lim)
1. input: moduli $A_m[k]$, a window $w$ and a hop $H$ with all $c[n] > 0$, a first record $x$ and a number $K$
2. repeat $K$ times:
3. compute the table $Y = \Phi x$
4. set $Z_m[k] = A_m[k] \, \frac{Y_m[k]}{|Y_m[k]|}$, and $Z_m[k] = A_m[k]$ if $Y_m[k] = 0$
5. set $x = \Phi^+ Z$ by @eq:tfrq-nearest
6. return $x$
:::

The **Griffin-Lim algorithm** keeps the given moduli and takes the phases of the last table. In the program `Analyze` computes $\Phi$ and `Synthesize` computes $\Phi^+$. For a real first record, a real window and moduli with $A_m[N - k] = A_m[k]$, such as those of a real record, all steps stay real. So the program drops the small imaginary parts that rounding leaves.

```go file=examples/C6/timefreq/timefreq.go region=griffinlim
for i := 0; ; i++ {
    Y, s := Analyze(x, w, H), 0.0
    for m := range Y {
        for k, y := range Y[m] {
            r := cmplx.Abs(y)
            s += (A[m][k] - r) * (A[m][k] - r)
            if r == 0 {
                y, r = 1, 1
            }
            Y[m][k] = y * complex(A[m][k]/r, 0)
        }
    }
    d = append(d, math.Sqrt(s))
    if i == K {
        return x, d
    }
    x = realPart(Synthesize(Y, w, w, H))
}
```

::: proposition prop:tfrq-griffin-lim (The error never grows) {lean="none: the monotone error of the Griffin-Lim algorithm needs the projections onto the consistent spectrograms and the set of given magnitudes, which is not a convex set, and has no short proof from Mathlib"}
Let $x_0, x_1, x_2, \dots$ be the records of @alg:tfrq-griffin-lim, and let $Y_i = \Phi x_i$. Then $d(x_{i+1}) \le d(x_i)$ for all $i$, and $\sum_{i \ge 0} \lVert Y_{i+1} - Y_i \rVert^2 \le d(x_0)^2$.
:::

::: proof
Let $Z_i$ be the table of step 4 for $Y_i$. For a complex number $y$ and $A \ge 0$, the distance from $y$ to the circle of radius $A$ is $|A - |y||$, and step 4 takes a point of the circle at this distance. So $\lVert Z_i - Y_i \rVert = d(x_i)$, and $\lVert Z - Y_i \rVert \ge d(x_i)$ for each table $Z$ with the moduli $A$.

Next, $Y_{i+1} = \Phi \Phi^+ Z_i$ is the orthogonal projection of $Z_i$ onto the image of $\Phi$, and $Y_i$ lies in this image. By Pythagoras,
$$ d(x_i)^2 = \lVert Z_i - Y_i \rVert^2 = \lVert Z_i - Y_{i+1} \rVert^2 + \lVert Y_{i+1} - Y_i \rVert^2 \ge d(x_{i+1})^2 + \lVert Y_{i+1} - Y_i \rVert^2 , $$ {#eq:tfrq-gl-step}
because $Z_i$ has the moduli $A$. Both claims follow, the second by adding @eq:tfrq-gl-step over $i$.
:::

The steps tend to $0$, but the error need not. @fig:tfrq-griffin-lim shows four runs for the record $x[n] = \cos \frac{\pi n^2}{64}$ of period $64$, with a Hann window of length $16$ and the hop $4$. Two runs go on falling and approach $x$ or $-x$. The other two stop at a wrong record, although the error zero is possible. The records $x$ and $-x$ have the same moduli, so the sign can never be found. To find a vector from the moduli of linear measurements is the problem of phase retrieval, which C4 names at the end of its Section 12.6.

::: figure fig:tfrq-griffin-lim {fig=c6-tfrq-griffin-lim width=0.85}
The relative error $d(x_i)/\lVert A \rVert$ of the Griffin-Lim algorithm over $100$ steps, on a logarithmic scale, for four random first records. No curve ever rises. Two of them stay near $0.14$ and $0.25$.
:::

::: check chk:tfrq-discrete
1. A record of $8$ samples has the period $8$. How many numbers does its table have for $N = 4$ and $H = 1$?
2. Does the box window $w[n] = 1$, $0 \le n < N$, satisfy @eq:tfrq-cola with $v = w$ and $H = N$? Why is it still a poor choice when the table is changed?
3. Why is $d(x) = 0$ for the wrong sign $-x$?
:::
