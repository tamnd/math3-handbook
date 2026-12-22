---
title: Learning a dictionary from data
---

So far the dictionary was given. We chose spikes for clicks, sinusoids for tones and the Haar basis for jumps. If we have many signals of one kind, for example many small pieces of pictures, we can ask for a dictionary that suits them.

Let $y_1, \dots, y_n \in \mathbb{R}^m$ be the data, and $Y$ the $m \times n$ matrix with these columns. We look for an $m \times N$ matrix $D$ with unit columns and an $N \times n$ matrix $X$ with $k$-sparse columns such that $DX$ is close to $Y$. This is **dictionary learning**:
$$ \text{minimize } \lVert Y - DX \rVert_F \quad \text{subject to} \quad \lVert d_j \rVert = 1 , \ \lVert x_i \rVert_0 \le k . $$ {#eq:sprs-learning}
Here $\lVert \cdot \rVert_F$ is the Frobenius norm, the square root of the sum of the squares of all entries. The column $x_i$ of $X$ is the *code* of $y_i$.

The problem in both unknowns is hard. With one of them fixed it splits into problems that we know. For fixed $D$ each code is a sparse approximation of one vector $y_i$. For fixed $X$ the best $D$ solves a linear least squares problem. The learning method alternates between the two.

1. *Sparse coding.* Run orthogonal matching pursuit with $k$ steps on each $y_i$. Take the new code only if its error is smaller than that of the old code.
2. *Dictionary update.* Replace $D$ by a matrix that minimizes $\lVert Y - DX \rVert_F$ for the codes $X$. If $XX^{\mathsf T}$ is invertible, it is
$$ D = Y X^{\mathsf T} (X X^{\mathsf T})^{-1} . $$ {#eq:sprs-update}
3. *Scaling.* Divide each column $d_j \ne 0$ by its norm, and multiply the row $j$ of $X$ by the same number. If $d_j = 0$, put the old column in its place and set the row $j$ of $X$ to $0$.

The formula of step 2 comes from the normal equations. The row $i$ of $Y - DX$ contains only the row $i$ of $D$, so the problem splits into $m$ least squares problems with the matrix $X^{\mathsf T}$. If $XX^{\mathsf T}$ is not invertible, some columns of $D$ are not determined, for example a column that no code uses. The program keeps the old values of these columns and solves for the others.

::: proposition prop:sprs-dictionary-learning (The error never grows)
Let $E_t = \lVert Y - DX \rVert_F$ after round $t$ of the method. Then $E_1 \ge E_2 \ge \dots \ge 0$, so the sequence $E_t$ converges.
:::

::: proof
The square of the error is $\sum_i \lVert y_i - D x_i \rVert^2$. In step 1 each term stays or becomes smaller, since the old code is kept unless the new one is better. In step 2 the old $D$ is one of the candidates, so the minimum is not larger than the error before. In step 3 the product $DX = \sum_j d_j x^{(j)}$, with $x^{(j)}$ the row $j$ of $X$, does not change. The codes stay $k$-sparse in all steps. A falling sequence of nonnegative numbers converges.
:::

The proposition promises nothing about the limit. The error can stop at a value above the minimum, and the result depends on the start. Also $D$ is never unique: a permutation of the columns, or a change of sign, together with the same change of the rows of $X$, gives the same product (@exr:sprs-symmetry).

::: algorithm alg:sprs-dictionary-learning (Dictionary learning)
The codes are the entries `x[i]`, and `errs` collects the errors after each round. The function `leastSquares` solves the normal equations for step 2.

```go file=examples/C6/sparse/learning.go region=learn
x = make([][]complex128, len(y))
for i := range x {
    x[i] = make([]complex128, len(d))
}
for range rounds {
    for i := range y { // sparse coding: a new code must be better than the old
        if z := Pursuit(d, y[i], k, 1e-9); Misfit(d, [][]complex128{z}, y[i:i+1]) < Misfit(d, x[i:i+1], y[i:i+1]) {
            x[i] = z
        }
    }
    for j, col := range leastSquares(x, y, d) { // the columns for fixed codes
        n := complex(Norm(col), 0) // unit columns, with the same product DX
        for i := range x {
            x[i][j] *= n
        }
        if real(n) > 1e-9 {
            for l := range col {
                d[j][l] = col[l] / n
            }
        }
    }
    errs = append(errs, Misfit(d, x, y))
}
return x, errs
```
:::

::: example ex:sprs-bars (Learning bars)
The data are $200$ pictures of $4 \times 4$ points, so $m = 16$. Each picture is the sum of $2$ of $8$ bars, the $4$ rows and the $4$ columns, with random signs and weights between $1$ and $2$. The method gets the pictures, $N = 8$ and $k = 2$, but not the bars.

It starts with the first $8$ pictures, scaled to norm $1$. After the first round the error is $0.512$ of the norm of $Y$. After $4$ rounds it is $0.044$, and after $9$ rounds it is below $0.001$. The $8$ learned columns are the $8$ bars, up to order and sign.

From another start, the pictures $17$ to $24$, the error stops at $0.271$. Six columns are close to bars. The other two columns are mixtures of bars, and the method does not separate them (@fig:sprs-learning).
:::

::: figure fig:sprs-learning {fig=c6-sprs-learning width=0.95}
Left: the $8$ learned columns as pictures of $4 \times 4$ points, from the first start (top) and from the second one (bottom). Right: the error $\lVert Y - DX \rVert_F$ divided by $\lVert Y \rVert_F$ after each round, solid for the first start and dashed for the second.
:::

In practice one runs the method from several starts and keeps the best result. The method with the update @eq:sprs-update is called the method of optimal directions [@engan1999]. The K-SVD method updates one column at a time, together with its row of coefficients, by a singular value decomposition [@aharonelad2006]. This update does not increase the error either.

Is the bars' dictionary recognizable at all? Two bars that cross share one of $16$ points, so their product is $\frac14$. The coherence of the bars is $\frac14$, and $\frac12(1 + 4) = 2.5$. So for the true dictionary @thm:sprs-pursuit says that the coding step finds the exact codes with $k = 2$. This is why the error can reach $0$.

::: check chk:sprs-learning
1. Why do we ask for unit columns in @eq:sprs-learning?
2. What are the best $D$ and $X$ if $N = n$ and $k = 1$?
3. Which step of the method could increase the error if we always took the new code?
:::
