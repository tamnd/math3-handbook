---
title: A thousand points
---

Take $n = 1000$ points in $\mathbb{R}^{10000}$. Each point is the 0-1 vector of a set of $50$ coordinates, drawn uniformly at random. Two such points lie at a distance of at most $10$; in our sample every distance lies between $\sqrt{88}$ and $10$. Now draw a $300 \times 10000$ matrix $G$ of independent standard normal numbers, and map each point $x$ to $f(x) = Gx/\sqrt{300}$ in $\mathbb{R}^{300}$. The dimension falls by a factor of more than $33$. Do the distances survive? Make a guess before you read the table.

| Pair | $\lVert x - y \rVert$ | $\lVert f(x) - f(y) \rVert$ | Change |
| --- | --- | --- | --- |
| 1, 2 | $10$ | $10.7021$ | $+7.02\%$ |
| 3, 4 | $10$ | $10.6185$ | $+6.18\%$ |
| 5, 6 | $9.7980$ | $9.3526$ | $-4.55\%$ |
| 7, 8 | $9.8995$ | $9.4785$ | $-4.25\%$ |
| 9, 10 | $9.8995$ | $10.3299$ | $+4.35\%$ |
| 11, 12 | $10$ | $10.5695$ | $+5.70\%$ |
| 13, 14 | $10$ | $10.2871$ | $+2.87\%$ |
| 15, 16 | $10$ | $10.2229$ | $+2.23\%$ |
| 17, 18 | $9.8995$ | $10.6946$ | $+8.03\%$ |
| 19, 20 | $10$ | $10.7833$ | $+7.83\%$ |

All ten distances change by less than $10\%$. The points come from the generator PCG with the seed $(2026, 7)$ of Go, and the matrix from the seed $(2026, 300)$; the code is in `examples/D15/dimred`. Over all $499500$ pairs, $98.68\%$ of the distances change by less than $10\%$, and the largest change is $19.63\%$. @fig:dimr-distances shows the same run for other numbers of rows.

::: figure fig:dimr-distances {fig=d15-dimr-distances width=0.85}
The change of distances among the same $1000$ points against the number $k$ of rows, with the seed $(2026, k)$ for the matrix. Dots: the largest change over all $499500$ pairs. Circles: the change that $90\%$ of the pairs do not exceed. Curve: the exact value of this $90\%$ level for one pair.
:::

Why does this work, and how many rows make all the changes small? Each coordinate of $f(x) - f(y)$ is a normal number with mean $0$ and variance $\lVert x - y \rVert^2/300$, and the $300$ coordinates are independent. So the squared length of $f(x) - f(y)$ is a sum of $300$ independent squares with the mean $\lVert x - y \rVert^2$, and such a sum stays near its mean. @sec:dimr-jl turns this into a theorem: $k = O(\log n/\varepsilon^2)$ rows keep all squared distances within the factors $1 \pm \varepsilon$, and $k$ does not depend on the dimension. @sec:dimr-achlioptas replaces the normal numbers by random signs, and @sec:dimr-keeps computes $k$.

The second half of the chapter asks for a near point. A set $P$ of $n$ points is stored, and a query point $q$ comes. Is there a point of $P$ within the distance $r$ of $q$? A full search computes $n$ distances. A projection makes each distance cheaper, but it does not reduce their number. Locality-sensitive hashing does: it hashes the points so that near points tend to share a bucket, and it looks only into the buckets of $q$ (@sec:dimr-lsh). @sec:dimr-bit-sampling and @sec:dimr-minhash give such hashes for words of bits, for sets and for angles.

::: check chk:dimr-opening

1. The distance of the pair $1, 2$ grows by $7.02\%$. By how much does its squared distance grow?
2. Does the matrix $G$ depend on the points?
:::
