---
title: The lemma of Johnson and Lindenstrauss in C5
---

## Distances and squared distances {#sec:cms-c5-link link=C5}

C5 Chapter 10 proves @cor:cms-few-dimensions with a Gaussian matrix, for data tables. There it is called the [[johnson-lindenstrauss-lemma|lemma of Johnson and Lindenstrauss]] (@thm:jll-lemma), and the tool is the chi-squared law (@thm:jll-chi-squared).

The map $Gx/\sqrt k$ of C5, where $G$ has $k$ rows, keeps the squares of the distances up to $1 \pm \varepsilon$. If the square of a ratio is in $[1 - \varepsilon, 1 + \varepsilon]$, so is the ratio itself. So the result of C5 implies @eq:cms-distances.

A direct estimate of the exponential moments gives a better constant than concentration. For the points of @ex:cms-million, @prop:jll-signs with $\beta = 1$ asks for only $k = 17{,}763$ rows. The order $\varepsilon^{-2} \log N$ is the same, and it cannot be improved (@prop:jll-lower-bound).
