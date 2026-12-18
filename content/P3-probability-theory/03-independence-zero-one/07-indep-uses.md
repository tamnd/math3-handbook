---
title: Uses
---

A 0-1 law turns a question of the form "what is the probability?" into the question "is it $0$ or $1$?". Then a rough bound, or a simulation that points one way, can settle the answer. This section shows three uses: a random series, percolation and normal numbers.

## A random series

::: example ex:indep-sign-series (The harmonic series with random signs)
Let $\varepsilon_1, \varepsilon_2, \ldots$ be independent fair signs, $\pm 1$ with probability $\frac12$ each, and consider $\sum_n \varepsilon_n / n^a$. For four sequences of signs with the seeds $11$ to $14$, the program prints the partial sums at $N = 10^2, 10^3, 10^4, 10^5, 10^6$.

| seed | $a = 1$ | $a = \frac12$ |
| --- | --- | --- |
| $11$ | $1.0591$, $1.0519$, $1.0500$, $1.0468$, $1.0466$ | $1.28$, $0.56$, $0.42$, $0.88$, $0.82$ |
| $12$ | $0.4544$, $0.3579$, $0.3692$, $0.3578$, $0.3630$ | $2.65$, $0.91$, $2.23$, $0.57$, $3.52$ |
| $13$ | $0.3970$, $0.5267$, $0.5274$, $0.5110$, $0.5095$ | $2.52$, $4.05$, $4.48$, $2.34$, $2.05$ |
| $14$ | $-1.0918$, $-1.1432$, $-1.1438$, $-1.1509$, $-1.1509$ | $0.62$, $-0.67$, $-0.94$, $-1.91$, $-2.34$ |

For $a = 1$ each sequence of partial sums seems to settle, at a different value for each seed. For $a = \frac12$ the partial sums keep moving by about $1$ or more.
:::

The event $\{\sum_n \varepsilon_n / n^a \text{ converges}\}$ is a tail event of the signs, so its probability is $0$ or $1$ by @thm:indep-kolmogorov-01. The table suggests $1$ for $a = 1$ and $0$ for $a = \frac12$. Chapter 4 proves this: for independent centred terms with $\sum_n \operatorname{Var}(X_n) < \infty$ the series converges almost surely. So $\sum_n \varepsilon_n / n^a$ converges almost surely for $a > \frac12$. For $a \le \frac12$ it diverges almost surely, by the three series theorem of Chapter 4. The sum is not a tail variable, and the table shows that it depends on the sample. Its law is a subject of Chapter 4.

## Percolation

In bond percolation on the square lattice $\mathbb{Z}^2$, each edge between two neighbouring points is open with probability $p$ and closed otherwise, independently. An open cluster is a set of points joined by open edges. Broadbent and Hammersley introduced the model in 1957 for the flow of a fluid through a porous material [@broadbent1957].

::: example ex:indep-percolation (Crossing a box)
The program opens each edge of an $L \times L$ grid of points with probability $p$ and asks whether an open path joins the left side to the right side. It uses a union-find structure on the points. With seed $8$ and $400$ samples for each pair $(p, L)$, it finds these fractions of crossings:

| $p$ | $L = 10$ | $L = 40$ | $L = 160$ |
| --- | --- | --- | --- |
| $0.4$ | $0.110$ | $0.000$ | $0.000$ |
| $0.5$ | $0.527$ | $0.532$ | $0.482$ |
| $0.6$ | $0.932$ | $1.000$ | $1.000$ |

As the box grows, the crossing probability tends to $0$ for $p = 0.4$ and to $1$ for $p = 0.6$. At $p = \frac12$ it stays near $\frac12$.
:::

```go file=examples/P3/zeroone/zeroone.go region=percolation
n := l * l
parent := make([]int, n+2) // the sites, then a left and a right node
for i := range parent {
    parent[i] = i
}
union := func(a, b int) { parent[find(parent, a)] = find(parent, b) }
for y := range l {
    union(y*l, n)       // the left column joins the left node
    union(y*l+l-1, n+1) // the right column joins the right node
    for x := range l {
        if x+1 < l && rng.Float64() < p {
            union(y*l+x, y*l+x+1) // an open horizontal bond
        }
        if y+1 < l && rng.Float64() < p {
            union(y*l+x, (y+1)*l+x) // an open vertical bond
        }
    }
}
return find(parent, n) == find(parent, n+1)
```

@fig:indep-percolation draws one sample for each of the three values of $p$.

::: figure fig:indep-percolation {fig=p3-indep-percolation width=1.0 panels=3}
Bond percolation on a $60 \times 60$ grid for $p = 0.4$, $p = 0.5$ and $p = 0.6$, each with seed $7$. The open edges are drawn, and those of the largest open cluster are in the accent. For $p = 0.4$ the clusters are small. For $p = 0.6$ one cluster crosses the box and holds most of the points.
:::

The edges of $\mathbb{Z}^2$ can be listed as a sequence $e_1, e_2, \ldots$, and their states are independent bits. The event "there is an infinite open cluster" does not change when finitely many edges change. Indeed, closing finitely many edges cuts an infinite cluster into finitely many pieces, and one of them is infinite; opening finitely many edges joins finitely many clusters. So the event is a tail event of the bits, and its probability is $0$ or $1$. The probability that a fixed point lies in an infinite cluster, $\theta(p)$, can lie strictly between $0$ and $1$, since this event depends on the edges near the point.

The probability of an infinite cluster is nondecreasing in $p$, so there is a critical value $p_c$ with probability $0$ below it and $1$ above it. Theodore Harris showed in 1960 that there is no infinite cluster at $p = \frac12$, so $p_c \ge \frac12$ [@harris1960]. Harry Kesten proved in 1980 that $p_c = \frac12$ for bonds on $\mathbb{Z}^2$ [@kesten1980]. The crossing of a fixed box, as in @ex:indep-percolation, is not a tail event, and its probability lies strictly between $0$ and $1$.

## Normal numbers

Let $U$ be uniform on $[0, 1)$ with the binary digits $D_1, D_2, \ldots$, which are independent fair bits by @prop:pspace-three-models. The number $U$ is normal in base $2$ when each block of $k$ digits appears in the digits of $U$ with the frequency $2^{-k}$, for each $k$. The event that $U$ is normal in base $2$ is a tail event of the digits. A change of finitely many digits changes each count of blocks by a bounded amount, and this does not change the frequencies. So the probability of normality is $0$ or $1$.

The 0-1 law does not decide which. The strong law does: Borel showed in 1909 that almost every number is normal [@borel1909], with the argument of P1, @cor:lln-frequency and @exr:lln-borel-normal. So the probability is $1$, and yet no one knows whether $\sqrt 2$ or $\pi$ is normal in base $2$. The 0-1 law speaks about almost every sequence, and it says nothing about one given number.

::: check chk:indep-uses
1. Is the event $\{\sum_n \varepsilon_n / n \le 1\}$ a tail event of the signs? Why does its probability lie strictly between $0$ and $1$?
2. Why is the event "the point $0$ lies in an infinite open cluster" not a tail event of the edges?
3. Which σ-algebra makes the event "$U$ is normal in base $2$" a tail event: the tail σ-algebra of the digits, or that of $U$ as one random variable?
:::
