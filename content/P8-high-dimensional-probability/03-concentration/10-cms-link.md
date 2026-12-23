---
title: The lemma of Johnson and Lindenstrauss in C5
---

## Distances and squared distances {#sec:cms-c5-link link=C5}

C5 Chapter 10 proves @cor:cms-few-dimensions with a Gaussian matrix, for data tables. There it is called the [[johnson-lindenstrauss-lemma|lemma of Johnson and Lindenstrauss]] (@thm:jll-lemma), and the tool is the chi-squared law (@thm:jll-chi-squared).

The map $Gx/\sqrt k$ of C5, where $G$ has $k$ rows, keeps the squares of the distances up to $1 \pm \varepsilon$. If the square of a ratio is in $[1 - \varepsilon, 1 + \varepsilon]$, so is the ratio itself. So the result of C5 implies @eq:cms-distances.

A direct estimate of the exponential moments gives a better constant than concentration. For $10^6$ points, $\varepsilon = \frac1{10}$ and $\beta = 1$, @prop:jll-signs asks for $k = 17{,}763$ rows, and the map succeeds with a probability of at least $1 - 10^{-6}$. The matrix $G$ in @ex:cms-million has $33{,}158$ rows. The order $\varepsilon^{-2} \log N$ is the same, and it cannot be improved (@prop:jll-lower-bound).
