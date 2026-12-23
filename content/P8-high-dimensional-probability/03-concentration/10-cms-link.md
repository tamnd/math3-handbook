---
title: The lemma of Johnson and Lindenstrauss in C5
---

## Distances and squared distances {#sec:cms-c5-link link=C5}

C5 Chapter 10 proves @cor:cms-few-dimensions with a Gaussian matrix, for data tables. There it is called the [[johnson-lindenstrauss-lemma|lemma of Johnson and Lindenstrauss]] (@thm:jll-lemma). The two statements differ in three points.

| | C5 | this chapter |
| --- | --- | --- |
| the map | $Gx/\sqrt k$ with a $k \times d$ matrix $G$ | $\sqrt{n/m} \, Px$ with a random projection $P$ |
| what is kept | the squares of the distances, up to $1 \pm \varepsilon$ | the distances, up to $1 \pm \varepsilon$ |
| the tool | the chi-squared law (@thm:jll-chi-squared) | concentration on the sphere (@thm:cms-sphere) |

In C5 the letter $n$ is the number of the points, $d$ is the dimension of the data, and $k$ is the new dimension. If the square of a ratio is in $[1 - \varepsilon, 1 + \varepsilon]$, so is the ratio itself. So the result of C5 implies @eq:cms-distances. In the other direction, distances up to $1 \pm \varepsilon$ give squares up to $1 \pm (2\varepsilon + \varepsilon^2)$.

A direct estimate of the exponential moments gives a better constant than concentration. For $10^6$ points, $\varepsilon = \frac1{10}$ and $\beta = 1$, @prop:jll-signs asks for $k = 17{,}763$ rows, and the map succeeds with a probability of at least $1 - 10^{-6}$. The matrix $G$ in @ex:cms-million has $33{,}158$ rows. The order $\varepsilon^{-2} \log N$ is the same, and it cannot be improved (@prop:jll-lower-bound). @alg:jll-gaussian and @alg:jll-signs compute the maps.

The proof by concentration has another strength. It uses only that $\lvert P_0\theta \rvert$ is a Lipschitz function of $\theta$. So it also works for functions of $\theta$ whose law nobody can compute.
