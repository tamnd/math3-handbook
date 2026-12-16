---
title: The Glivenko-Cantelli theorem
---

The distance between the empirical distribution function and the true one is
$$ D_n = \sup_{x \in \mathbb{R}} \lvert F_n(x) - F(x) \rvert . $$
P1 Chapter 13 used $D_n$ to test a random number generator, and @fig:desc-ecdf-converge shows it shrinking. This section proves that $D_n \to 0$ almost surely, for every $F$. Then it states how fast, with a bound that holds for every $n$.

## The theorem

The supremum runs over uncountably many points, so we first check that $D_n$ is a random variable. Both $F_n$ and $F$ are continuous from the right. So for each $x$, $F_n(x) - F(x)$ is the limit of $F_n(q) - F(q)$ as $q$ decreases to $x$ through the rationals. Hence the supremum over all $x$ equals the supremum over the rationals $q$, and a supremum of countably many random variables is a random variable.

::: theorem thm:desc-glivenko-cantelli (Glivenko-Cantelli)
Let $X_1, X_2, \ldots$ be i.i.d. with the distribution function $F$, and let $F_n$ be the empirical distribution function of $X_1, \ldots, X_n$. Then
$$ \sup_{x \in \mathbb{R}} \lvert F_n(x) - F(x) \rvert \to 0 \quad \text{almost surely.} $$
:::

The statement is the **Glivenko-Cantelli theorem**. The proof needs one idea: a distribution function cannot change much between two points of a fine grid on its vertical axis. So it is enough to control $F_n$ at finitely many points, and @thm:desc-ecdf-pointwise does that. @fig:desc-glivenko-grid shows the grid.

::: figure fig:desc-glivenko-grid {fig=p2-desc-glivenko-grid width=1}
The grid of the proof for $k = 5$. The levels $\frac{j}{5}$ on the vertical axis give the points $t_j = F^{-1}(\frac{j}{5})$ on the horizontal axis. Between $t_{j-1}$ and $t_j$ the curve $F$ rises by at most $\frac15$. A step function $F_n$ that is close to $F$ at the grid points is pressed into the shaded boxes, so it is close to $F$ everywhere. Here $F_n$ comes from 40 simulated values, eight in each of the five intervals, so it stays inside the boxes.
:::

::: proof
Fix a whole number $k \ge 2$. Let $t_0 = -\infty$, $t_k = +\infty$, and $t_j = F^{-1}(\frac{j}{k})$ for $1 \le j \le k - 1$, with the quantile function of P1. We use the conventions $F(-\infty) = F_n(-\infty) = 0$ and $F(+\infty^-) = F_n(+\infty^-) = 1$.

Step 1: the grid. For $1 \le j \le k$, we show that $F(t_{j-1}) \ge \frac{j-1}{k}$ and $F(t_j^-) \le \frac{j}{k}$. The first holds because $F$ is continuous from the right, so $F(F^{-1}(u)) \ge u$. The second holds because every $x < t_j$ has $F(x) < \frac{j}{k}$, by the definition of $t_j$ as an infimum. So $F(t_j^-) - F(t_{j-1}) \le \frac1k$.

Step 2: the sandwich. Let
$$ \varepsilon_n = \max_{0 \le j \le k} \max \Bigl( \lvert F_n(t_j) - F(t_j) \rvert , \; \lvert F_n(t_j^-) - F(t_j^-) \rvert \Bigr) . $$
Take any real $x$, and let $j$ be the index with $t_{j-1} \le x < t_j$. Both $F$ and $F_n$ do not decrease, so
$$ F_n(x) \le F_n(t_j^-) \le F(t_j^-) + \varepsilon_n \le F(t_{j-1}) + \tfrac1k + \varepsilon_n \le F(x) + \tfrac1k + \varepsilon_n , $$
$$ F_n(x) \ge F_n(t_{j-1}) \ge F(t_{j-1}) - \varepsilon_n \ge F(t_j^-) - \tfrac1k - \varepsilon_n \ge F(x) - \tfrac1k - \varepsilon_n . $$
So $D_n \le \frac1k + \varepsilon_n$ for every $n$ and every outcome.

Step 3: the limit. The number $\varepsilon_n$ is the largest of at most $2k + 2$ distances, each at one fixed point. By @thm:desc-ecdf-pointwise each distance tends to 0 on an event of probability 1. On the intersection $A_k$ of these finitely many events, $\varepsilon_n \to 0$, so $\limsup_n D_n \le \frac1k$. The event $A = \bigcap_{k \ge 2} A_k$ is a countable intersection of events of probability 1, so $\mathbb{P}(A) = 1$. On $A$, $\limsup_n D_n \le \frac1k$ for every $k$, so $D_n \to 0$.
:::

The proof uses no property of $F$ beyond those of every distribution function. When $F$ is continuous, the grid points satisfy $F(t_j) = \frac{j}{k}$ exactly, and the limits from the left are not needed; an exercise asks for this shorter proof. The jumps of a discrete law are the reason for Step 1.

The theorem is the reason that a large sample shows the shape of the law. Each summary that depends continuously on $F$ in the distance $\sup_x \lvert G(x) - F(x) \rvert$ then converges too. For example, if $F$ is continuous and strictly increasing at $F^{-1}(p)$, then the sample quantile of order $p$ converges almost surely to $F^{-1}(p)$.

## How fast: the DKW inequality

The proof gives no rate. @prop:desc-ecdf-moments says that at one point the error is of the order $\frac{1}{\sqrt n}$. A bound for the supremum came in 1956 from Aryeh Dvoretzky, Jack Kiefer and Jacob Wolfowitz, with an unknown constant [@dvoretzky1956]. Pascal Massart found the best constant in 1990 [@massart1990].

::: theorem thm:desc-dkw (The inequality of Dvoretzky, Kiefer and Wolfowitz)
Let $X_1, \ldots, X_n$ be an i.i.d. sample from any distribution function $F$. For every $\varepsilon > 0$,
$$ \mathbb{P}\Bigl( \sup_{x \in \mathbb{R}} \lvert F_n(x) - F(x) \rvert > \varepsilon \Bigr) \le 2 e^{-2 n \varepsilon^2} . $$
:::

We do not prove the theorem. Its proof is long, and Massart's constant 2 needs a fine study of the random walk behind $F_n$. Compare it with Hoeffding's inequality of P1, @thm:hoeffding. For one fixed point $x$, Hoeffding gives the same bound $2e^{-2n\varepsilon^2}$ for $\lvert F_n(x) - F(x) \rvert$. The theorem says that the supremum over all $x$ costs nothing more.

The bound gives a band around $F_n$ that holds the whole of $F$ with a chosen probability. Let $0 < \alpha < 1$ and solve $2e^{-2n\varepsilon^2} = \alpha$:
$$ \varepsilon_{n, \alpha} = \sqrt{ \frac{\ln(2 / \alpha)}{2n} } . $$
Then the event $F_n(x) - \varepsilon_{n,\alpha} \le F(x) \le F_n(x) + \varepsilon_{n,\alpha}$ for all $x$ at once has the probability at least $1 - \alpha$. The band is a confidence band for $F$, in the language of Chapter 5. It needs no assumption on $F$.

::: example ex:desc-dkw-band (A band from 100 values)
For $n = 100$ and $\alpha = 0.05$, $\varepsilon = \sqrt{\ln 40 / 200} = 0.136$. @fig:desc-dkw-band draws the band for a simulated sample of 100 waiting times with $F(x) = 1 - e^{-x}$. The true $F$ lies inside it. The package draws 20000 such samples, and in 4.8 percent of them $F$ leaves the band somewhere, close to the bound of 5 percent.
:::

::: figure fig:desc-dkw-band {fig=p2-desc-dkw-band width=1}
The empirical distribution function of 100 simulated waiting times with the rate 1, and the band $F_n \pm 0.136$, cut at 0 and 1. The true distribution function $1 - e^{-x}$, dashed, stays inside the band.
:::

The function `BandMisses` of the package makes the count. Its loop uses the sampler `Quantile` and the distance `Distance` of the P1 package `ecdf`, with `eps` the half width $\varepsilon_{n,\alpha}$:

```go file=examples/P2/describe/describe.go region=dkw
for range trials {
    xs := ecdf.Quantile(rng, n, ecdf.ExpQuantile) // a fresh sample
    if ecdf.Distance(xs, ecdf.ExpCDF) > eps {     // F leaves the band
        miss++
    }
}
```

The width $\varepsilon_{n,\alpha}$ shrinks like $\frac{1}{\sqrt n}$. To halve the band we need four times as many values. For a band of half width 0.01 at $\alpha = 0.05$ we need $n \ge \frac{\ln 40}{2 \cdot 0.0001} \approx 18445$ values. Andrey Kolmogorov found the limit law of $\sqrt{n} D_n$ for continuous $F$, in the same journal and the same year as the papers of Glivenko and Cantelli [@kolmogorov1933b]. P1 Chapter 13 used it to test samplers.

::: check chk:desc-glivenko
1. Find the half width of the DKW band at $\alpha = 0.1$ for $n = 50$ and for $n = 5000$.
2. How large must $n$ be for a band of half width 0.05 at $\alpha = 0.01$?
3. In the proof, why do we need the values $F_n(t_j^-)$ at the grid points, and not only $F_n(t_j)$?
:::
