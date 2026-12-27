---
title: "Link: Brownian motion"
---

## Two forms of one theorem {#sec:dnkc-link-p4 link=P4}

P4 proves the theorem of Donsker for random walks, [[donsker-invariance-principle|Donsker's invariance principle]]. The path of a centered random walk, scaled by $\sqrt n$, converges to a Brownian motion on $[0, 1]$. Donsker published it in 1951 [@donsker1951]. One year later he gave the form for empirical distribution functions [@donsker1952], which is @ex:dnkc-empirical-df.

The two forms belong together. Let a random walk have the steps $E_i - 1$ with independent standard exponential $E_i$. The sums $E_1 + \cdots + E_j$, divided by the sum of all $n + 1$ terms, have the law of $n$ sorted uniform values. So the quantile process of uniform data is, up to small errors, a random walk that is tied to $0$ at the end. A Brownian motion that is tied to $0$ at the time $1$ is the bridge $B$. An exercise of P4 goes this way for the largest distance. The proof in Section 7.4 needs no order on the sample space, so it works for rectangles, half-spaces and criteria too.
