---
title: Sums and point masses
---

The definition of the integral works on every measure space, not only on the line. On the set $\mathbb{N} = \{1, 2, 3, \dots\}$ with the counting measure, each point has the measure $1$. A function $a : \mathbb{N} \to [0, \infty]$ is a sequence, and the area under its graph is a row of columns of width $1$, as in @fig:lint-counting. So the integral of $a$ should be the sum of the series $\sum a_n$.

::: figure fig:lint-counting {fig=n6-lint-counting width=0.8}
The sequence $a_n = 1/n^2$ as a function on $\mathbb{N}$ with the counting measure. Each point $n$ carries the mass $1$, drawn as a column of width $1$ and height $a_n$ for $n \le 12$. The total area of all the columns is $\sum a_n = \pi^2/6 \approx 1.645$.
:::

## One formula for three cases

Recall the measure $\mu = \sum_k w_k \delta_{x_k}$ of @ex:salg-measure-examples, with points $x_k \in X$ and weights $w_k \ge 0$: it gives a set $E$ the total weight $\sum_{k : x_k \in E} w_k$ of the points in $E$.

::: proposition prop:lint-counting (Integrals against point masses)
Let $X$ carry the σ-algebra $\mathcal{P}(X)$, let $x_1, x_2, \dots \in X$, let $w_1, w_2, \dots \ge 0$, and let $\mu = \sum_k w_k \delta_{x_k}$. Then for each $f : X \to [0, \infty]$
$$ \int f \, d\mu = \sum_k w_k \, f(x_k) . $$
In particular:

1. for the counting measure on $\mathbb{N}$, $\int a \, d\mu = \sum_{n=1}^\infty a_n$;
2. for the Dirac measure $\delta_x$, $\int f \, d\delta_x = f(x)$.
:::

::: proof
For a simple $\varphi = \sum_i a_i \mathbf{1}_{A_i}$ in standard form, the sets $A_i$ are disjoint and cover $X$, so
$$ \int \varphi \, d\mu = \sum_i a_i \sum_{k : x_k \in A_i} w_k = \sum_k w_k \, \varphi(x_k) . $$
Now let $\varphi_n$ be the staircases of $f$ (@thm:mfn-simple-approx). By @thm:lint-simple-increasing, $\int f \, d\mu = \lim_n \sum_k w_k \, \varphi_n(x_k)$. The terms $b_{n,k} = w_k \varphi_n(x_k)$ are at least $0$, increase with $n$, and tend to $w_k f(x_k)$. For such terms the limit and the sum can be exchanged, since both are suprema:
$$ \lim_n \sum_k b_{n,k} = \sup_n \sup_K \sum_{k \le K} b_{n,k} = \sup_K \sup_n \sum_{k \le K} b_{n,k} = \sup_K \sum_{k \le K} w_k f(x_k) . $$
The last step uses that a finite sum of convergent sequences converges to the sum of the limits. The right side is $\sum_k w_k f(x_k)$. The counting measure on $\mathbb{N}$ is the case $x_k = k$ and $w_k = 1$, and $\delta_x$ is the case of one point with weight $1$.
:::

Every σ-algebra here is $\mathcal{P}(X)$, so each function is measurable. For a series of nonnegative terms, @thm:lint-additive is the rule $\sum (a_n + b_n) = \sum a_n + \sum b_n$, and @thm:lint-simple-increasing contains the fact that the partial sums of $\sum a_n$ reach its sum: take $\varphi_N = a \mathbf{1}_{\{1, \dots, N\}}$ when all $a_n$ are finite.

## Examples

Let $\mu = \sum_{k \ge 1} 2^{-k} \delta_k$ on $\mathbb{N}$. This is a probability, since $\sum 2^{-k} = 1$. It is the law of the number of tosses of a fair coin up to the first head. By @prop:lint-counting,
$$ \int x \, d\mu(x) = \sum_{k=1}^\infty k \, 2^{-k} = 2 , \qquad \int x^2 \, d\mu(x) = \sum_{k=1}^\infty k^2 \, 2^{-k} = 6 . $$
The first is the mean waiting time for a head. The function $x \mapsto 2^x$ has the integral $\sum_k 2^k 2^{-k} = \infty$.

A point mass and Lebesgue measure can be added. For $\mu = m + 3\delta_0$ on the Borel sets of $\mathbb{R}$, each simple function has $\int \varphi \, d\mu = \int \varphi \, dm + 3 \varphi(0)$, by @def:lint-simple-integral. The main lemma carries this to every measurable $f \ge 0$:
$$ \int f \, d(m + 3 \delta_0) = \int f \, dm + 3 f(0) . $$
For $f = \mathbf{1}_{[0, 1]}$ this is $1 + 3 = 4$. Sums, integrals over intervals and values at points are three cases of one integral. This is what lets probability treat discrete laws, laws with densities and mixtures of the two with one formula.

::: check chk:lint-examples
1. Compute $\int f \, d\mu$ for $f(n) = 1/(n(n + 1))$ and the counting measure $\mu$ on $\mathbb{N}$.
2. Compute $\int (x^2 + 1) \, d(\delta_1 + \delta_2)$.
3. Let $\mu$ be the counting measure on $\mathbb{R}$, with the σ-algebra $\mathcal{P}(\mathbb{R})$. Show that $\int f \, d\mu = \infty$ when $f > 0$ at uncountably many points.
:::
