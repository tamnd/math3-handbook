---
title: Uncertainty on finite groups
---

On a finite group the natural size of a function is the number of points where it is not $0$. For $f : \mathbb{Z}/N\mathbb{Z} \to \mathbb{C}$ let $\operatorname{supp} f = \{ j : f(j) \ne 0 \}$. We use the transform of @def:fagr-fourier,
$$ \hat f(k) = \frac1N \sum_{j=0}^{N-1} f(j) \, e^{-2\pi i jk/N} , \qquad f(j) = \sum_{k=0}^{N-1} \hat f(k) \, e^{2\pi i jk/N} . $$ {#eq:uncp-dft}
A constant factor in front of the transform does not change its support, so the results of this section hold for each normalization.

::: theorem thm:uncp-donoho-stark (Donoho-Stark inequality) {lean="none: Mathlib has no Donoho-Stark inequality"}
Let $f : \mathbb{Z}/N\mathbb{Z} \to \mathbb{C}$ with $f \ne 0$. Then
$$ |\operatorname{supp} f| \cdot |\operatorname{supp} \hat f| \ge N . $$ {#eq:uncp-donoho-stark}
:::

::: proof
By the triangle inequality in @eq:uncp-dft,
$$ \max |f| \le |\operatorname{supp} \hat f| \, \max |\hat f| , \qquad \max |\hat f| \le \frac1N |\operatorname{supp} f| \, \max |f| . $$
Insert the second bound in the first and divide by $\max |f| > 0$.
:::

::: proposition prop:uncp-subgroups (Subgroups give equality) {lean="none: a computation of supports on a cyclic group; Mathlib has no supports of transforms on finite groups"}
Let $d$ be a divisor of $N$, let $H = \{0, d, 2d, \dots, N - d\}$, and let $a, m \in \mathbb{Z}/N\mathbb{Z}$. The function $f(j) = e^{2\pi i jm/N} \, \mathbf{1}_H(j - a)$ has $|\operatorname{supp} f| = \frac Nd$ and $|\operatorname{supp} \hat f| = d$.
:::

::: proof
For $a = m = 0$, $\hat f(k) = \frac1N \sum_{l=0}^{N/d - 1} e^{-2\pi i lk/(N/d)}$. This geometric sum is $\frac Nd$ if $\frac Nd$ divides $k$, and $0$ otherwise. So $\hat f$ is $\frac1d$ on the $d$ multiples of $\frac Nd$. A translation of $f$ multiplies $\hat f$ by a function of modulus $1$, and the factor $e^{2\pi i jm/N}$ translates $\hat f$ by $m$. Neither changes the size of a support.
:::

@fig:uncp-finite shows three functions on $\mathbb{Z}/12\mathbb{Z}$. For the subgroup $\{0, 3, 6, 9\}$ the product is $4 \cdot 3 = 12$. For $\{0, 1\}$ it is $2 \cdot 11 = 22$, since $1 + e^{-2\pi i k/12} = 0$ only for $k = 6$. For $\{0, 1, 2\}$ it is $3 \cdot 10 = 30$, with the zeros $k = 4$ and $k = 8$.

::: figure fig:uncp-finite {fig=n8-uncp-finite width=0.95}
The supports of $f$ (upper row) and of $\hat f$ (lower row) on $\mathbb{Z}/12\mathbb{Z}$, for the indicators of $\{0, 3, 6, 9\}$, $\{0, 1\}$ and $\{0, 1, 2\}$. Filled dots are the points of the support. The products are $12$, $22$ and $30$.
:::

If $N = p$ is prime, the only subgroups are $\{0\}$ and the whole group, and more is true. Tao proved in 2005 that every $f \ne 0$ on $\mathbb{Z}/p\mathbb{Z}$ satisfies $|\operatorname{supp} f| + |\operatorname{supp} \hat f| \ge p + 1$ [@tao2005]. The proof uses a theorem of Chebotarev on the minors of the matrix $(e^{2\pi i jk/p})$, and we do not give it. For composite $N$ the statement is false: on $\mathbb{Z}/12\mathbb{Z}$ the subgroup above has $4 + 3 = 7 < 13$.

## Recovering a sparse signal

Suppose that we know $\hat f$ except at $m$ lost frequencies, and that $f$ has at most $n$ nonzero values, at unknown places. If $2nm < N$, then $f$ is determined. Let $f_1$ and $f_2$ both fit, and let $u = f_1 - f_2$. Then $|\operatorname{supp} u| \le 2n$ and $|\operatorname{supp} \hat u| \le m$. So $u \ne 0$ would give $2nm \ge N$. Donoho and Stark used this to explain why a signal with few spikes can be restored from incomplete data [@donohostark1989]. The argument shows that $f$ is unique, but it gives no fast way to find it.

::: algorithm alg:uncp-supports (Supports on $\mathbb{Z}/N\mathbb{Z}$)
1. input: the values $f(0), \dots, f(N - 1)$ and a tolerance $\tau > 0$
2. compute $\hat f(k)$ for $k = 0, \dots, N - 1$ by @eq:uncp-dft
3. return the sets $\{ j : |f(j)| > \tau \}$ and $\{ k : |\hat f(k)| > \tau \}$
:::

```go file=examples/N8/uncertainty/uncertainty.go region=supports
n := len(f)
for k := range f {
    var c complex128
    for j, y := range f {
        c += y * cmplx.Exp(complex(0, -2*math.Pi*float64(j*k%n)/float64(n)))
    }
    if cmplx.Abs(f[k]) > tau {
        s = append(s, k)
    }
    if cmplx.Abs(c)/float64(n) > tau {
        t = append(t, k)
    }
}
return s, t
```

Rounding errors turn a $0$ into a small nonzero number, so the tolerance is needed. With $\tau = 10^{-9}$ the program finds the supports of @fig:uncp-finite. For $N = 7$ it runs through all $2^7 - 1$ indicator functions of nonempty sets. The least sum of the two sizes is $8 = p + 1$.

::: check chk:uncp-finite
1. Which $f$ on $\mathbb{Z}/N\mathbb{Z}$ have $|\operatorname{supp} f| = 1$? What is $\operatorname{supp} \hat f$?
2. Can a function on $\mathbb{Z}/12\mathbb{Z}$ have supports of the sizes $3$ and $3$?
3. A signal of length $1000$ has at most $10$ nonzero values. How many frequencies may be lost?
:::
