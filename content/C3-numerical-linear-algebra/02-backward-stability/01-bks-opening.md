---
title: Two ways to compute a variance
---

The four numbers $10^8 + 4$, $10^8 + 7$, $10^8 + 13$ and $10^8 + 16$ have the mean $m = 10^8 + 10$ and the deviations $-6$, $-3$, $3$ and $6$. So their sample variance is $s^2 = (36 + 9 + 9 + 36)/3 = 30$. Two textbook formulas give this value:
$$ s^2 = \frac{1}{n - 1} \sum_{i = 1}^{n} (x_i - m)^2 = \frac{1}{n - 1} \Bigl( \sum_{i = 1}^{n} x_i^2 - n m^2 \Bigr) . $$ {#eq:bks-variance}
The first formula needs two passes through the data, one for $m$ and one for the deviations. The second needs one pass, since it can add $x_i$ and $x_i^2$ at the same time. In double precision the two passes give 30. The one pass gives $29.333\ldots$, and after a shift of the data to $10^9$ it gives $-170.67$, a negative variance. C1 met this example in @sec:flp-cancellation and blamed catastrophic cancellation: $\sum x_i^2$ and $n m^2$ agree in their first 15 digits.

The formula is the same, but the algorithm is not. This chapter is about the difference. It asks which errors an algorithm makes, how to measure them, and which of them the data can explain. The answer of the second formula is not the variance of any data near $x$, since no data have a negative variance. An answer that is the exact result for data near the given data is called backward stable, and this idea is the main tool of numerical linear algebra. The first formula is not backward stable in this strict sense, but its relative error is small for these data [@chan1983].

## A third algorithm

A program that sees the data once, as a stream, cannot use the two passes. B. Welford found an update in one pass whose relative error is about $u$ times the condition number of @eq:bks-variance-kappa below [@welford1962]. Let $m_k$ be the mean of $x_1, \dots, x_k$ and $S_k = \sum_{i \le k} (x_i - m_k)^2$, so that $s^2 = S_n/(n - 1)$.

::: proposition prop:bks-welford (Welford's update)
Let $m_1 = x_1$ and $S_1 = 0$. For $k = 2, \dots, n$ let $d_k = x_k - m_{k - 1}$. Then
$$ m_k = m_{k - 1} + \frac{d_k}{k} , \qquad S_k = S_{k - 1} + d_k (x_k - m_k) = S_{k - 1} + \frac{k - 1}{k} d_k^2 . $$ {#eq:bks-welford}
:::

::: proof
The formula for $m_k$ follows from $k m_k = (k - 1) m_{k - 1} + x_k$. Then $x_k - m_k = d_k - d_k/k = \frac{k - 1}{k} d_k$, which gives the second form of $S_k$. For any number $a$ and any $k$ numbers with mean $m_k$, $\sum_{i \le k} (x_i - a)^2 = S_k + k (m_k - a)^2$, since the cross term $2 (m_k - a) \sum_{i \le k} (x_i - m_k)$ is 0. Take $a = m_{k - 1}$. The left side is $S_{k - 1} + d_k^2$, because the first $k - 1$ terms have the mean $m_{k - 1}$. So $S_k = S_{k - 1} + d_k^2 - k (d_k/k)^2 = S_{k - 1} + \frac{k - 1}{k} d_k^2$.
:::

::: lean prop:bks-welford
:::

The update works with the deviations $d_k$, which are small when the data are close to their mean. It never forms the large numbers $x_i^2$. The three algorithms are in the package `fpa`, and its test `TestVariance` reproduces the numbers above: 30, $29.333\ldots$ and $-170.67$ for one pass, 30 for two passes and for Welford's update.

::: algorithm alg:bks-variance (Welford's update for the variance)
1. $m \leftarrow 0$, $S \leftarrow 0$
2. for $k = 1, \dots, n$
3. | $d \leftarrow x_k - m$
4. | $m \leftarrow m + d/k$
5. | $S \leftarrow S + d (x_k - m)$
6. return $m$ and $s^2 = S/(n - 1)$
:::

```go file=examples/C3/fpa/fpa.go region=welford
m, s := 0.0, 0.0 // the mean and the sum of squared deviations so far
for k, xk := range x {
    d := xk - m
    m += d / float64(k+1)
    s += float64(d * (xk - m))
}
return m, s / float64(len(x)-1)
```

## The condition of the variance

How hard is the problem itself? T. Chan, G. Golub and R. LeVeque measured it by the condition number
$$ \kappa = \frac{\lVert x \rVert_2}{\sqrt{S_n}} = \sqrt{1 + \frac{n m^2}{S_n}} , $$ {#eq:bks-variance-kappa}
[@chan1983]. Since $\partial S_n / \partial x_i = 2 (x_i - m)$, the Cauchy-Schwarz inequality shows that a relative change $\varepsilon$ of the data changes $S_n$ by at most the relative amount $2 \kappa \varepsilon$ to first order. It is large when the mean is large next to the spread. For the four numbers above, $\kappa \approx 2 \cdot 10^7$. The same authors bounded the relative errors of the three algorithms, up to factors that grow with $n$, by about $\kappa^2 u$ for one pass, $\kappa u$ for Welford's update, and $u + \kappa^2 u^2$ for two passes [@chan1983]. @fig:bks-variance compares them.

::: figure fig:bks-variance {fig=c3-bks-variance width=0.95}
The relative error of the computed variance of 1000 numbers $c + z_i$, where the $z_i$ are fixed random numbers and the shift $c$ grows from 1 to $10^9$. The condition number $\kappa$ grows from about 5 to about $3.5 \cdot 10^9$. One pass follows the dashed line $\kappa^2 u$ and loses every digit from $c = 10^7$ on. Welford's update stays near the dotted line $\kappa u$, and two passes stay near $u$ up to $c = 10^7$.
:::

@fig:bks-variance shows these rates. The bound for one pass is the square of the bound that the condition number allows. So one pass loses twice as many digits as an algorithm with a small backward error would. Welford's update loses as many digits as the condition number says, and no more. The two passes lose fewer, because the first pass computes $m$ to almost full accuracy and the second works with the small deviations.

The rest of the chapter makes these words precise. @sec:bks-model fixes the model of the arithmetic and the formats of the hardware. @sec:bks-products bounds the errors of inner and matrix products. @sec:bks-stability defines forward, backward and mixed stability, and @sec:bks-backward-error computes the backward error of an approximate solution of $Ax = b$. The last two sections treat triangular systems and low precision.

::: check chk:bks-opening
1. Apply Welford's update by hand to the numbers $4$, $7$, $13$ and $16$, and check that $S_4 = 90$.
2. Compute $\kappa$ of @eq:bks-variance-kappa for the numbers $10^8 + 4$, $10^8 + 7$, $10^8 + 13$ and $10^8 + 16$.
3. Why does a shift of all the data by the same number not change $s^2$, but change $\kappa$?
:::
