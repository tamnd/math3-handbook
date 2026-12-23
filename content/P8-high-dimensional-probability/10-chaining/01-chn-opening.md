---
title: Infinitely many variables
---

Let $(B_t)$ be a [[brownian-motion|Brownian motion]]. The maximum of a path on $[0, 1]$ has the law of $\lvert B_1 \rvert$ (@prop:brown-maximum), so
$$ \mathbb{E} \max_{0 \le t \le 1} B_t = \mathbb{E} \lvert B_1 \rvert = \sqrt{2/\pi} = 0.798 . $$ {#eq:chn-brownian-max}
Suppose that we do not know this formula, and look at the $N$ variables $B_{1/N}, B_{2/N}, \ldots, B_1$. Each of them is Gaussian with a variance of at most $1$. So @prop:sgv-maximum gives the bound $\sqrt{2 \log N}$, which is $3.72$ for $N = 1{,}000$ and $5.26$ for $N = 10^6$. It tends to $\infty$ with $N$ and says nothing about the supremum over $[0, 1]$. The true means are $0.780$ and $0.797$.

The bound uses only the variances. It would be nearly right for independent variables, but here $B_{i/N}$ and $B_{(i+1)/N}$ differ only by about $1/\sqrt N$. We now put this into the bound.

## A chain of dyadic points

Let $D_k$ be the set of the multiples of $2^{-k}$ in $[0, 1]$. Each point $s = i 2^{-k}$ with an odd $i$ gets the parent $\pi_k(s) = s - 2^{-k}$ in $D_{k-1}$, and a point of $D_{k-1}$ is its own parent. For $t \in D_m$ follow the parents down to a point of $D_0 = \{0, 1\}$: put $t_m = t$ and $t_{k-1} = \pi_k(t_k)$. Then
$$ B_t = B_{t_0} + \sum_{k=1}^m ( B_{t_k} - B_{t_{k-1}} ) \le \max(B_0, B_1) + \sum_{k=1}^m \max_{s \in D_k} ( B_s - B_{\pi_k(s)} ) . $$ {#eq:chn-dyadic}
The right side does not depend on $t$. The step $k$ has $2^{k-1}$ variables with the variance $2^{-k}$ and the variable $0$. By @prop:sgv-maximum the mean of its maximum is at most $\sqrt{2 \cdot 2^{-k} \log(2^{k-1} + 1)}$. The number of the variables grows with $k$, but it is inside a logarithm, and the variance falls much faster. Since $\mathbb{E} \max(0, B_1) = 1/\sqrt{2\pi}$, for every $m$
$$ \mathbb{E} \max_{t \in D_m} B_t \le \frac{1}{\sqrt{2\pi}} + \sum_{k=1}^\infty \sqrt{2^{1-k} \log(2^{k-1} + 1)} = 4.90 . $$ {#eq:chn-dyadic-bound}
For $m \to \infty$ monotone convergence and the continuity of the paths give the same bound for the maximum over $[0, 1]$. The number is six times too large, but it is finite. We used only two facts: the size of the increments, and the number of points that a net needs at each scale.

For a general index set the dyadic points are replaced by nets, and the numbers $2^k$ by covering numbers. What does a process need so that its increments are controlled by a distance?

::: check chk:chn-opening
1. Which points are $t_2$, $t_1$ and $t_0$ for $t = \frac58 \in D_3$?
2. The union bound for the grid $D_m$ gives $\sqrt{2 \log 2^m}$. For which $m$ is it above $4.90$?
3. Let the variables of step $k$ have the variance $1/k^2$ instead of $2^{-k}$. Does the same proof give a finite bound?
:::
